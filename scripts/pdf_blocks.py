"""Font-aware PDF -> structured blocks extractor.

The OWASP GenAI reports are designed documents: headings are set in larger or
bold fonts, running headers/footers repeat on every page, and some layouts
carry invisible (white) watermark text. Plain ``pdftotext`` output interleaves
all of this with the body text. This module uses pdfplumber's per-character
font information to rebuild a clean, ordered list of blocks::

    {"type": "heading", "level": 1-4, "text": ..., "page": n}
    {"type": "para",    "text": ..., "page": n}
    {"type": "bullet",  "text": ..., "page": n}

which the report-specific parsers in ``extract_data.py`` turn into YAML.
"""

from __future__ import annotations

import collections
import re
import statistics
from dataclasses import dataclass, field
from pathlib import Path

import pdfplumber

BULLET_CHARS = "\u2022\u25cf\u25aa\u25a0\u25e6\u25cb\u2023\u2219\u00b7\u2043\u2013\u2014-*"
BULLET_RE = re.compile(r"^\s*([\u2022\u25cf\u25aa\u25a0\u25e6\u25cb\u2023\u2219\u00b7\u2043\uf0b7\uf0a7\uf076\uf0d8\uf0fc\u2713\u2714\u2756\u27a2\u27a4\u25ba\u21e4\u2610\u25a1\u274f\u2794]|o\s|-\s|\u2013\s)\s*")
NUMBERED_RE = re.compile(r"^\s*(\d{1,2}|[a-z]|[ivx]{1,4})[\.\)]\s+\S")
PAGE_NUM_RE = re.compile(r"^\s*(page\s*)?\d{1,3}(\s*(of|/)\s*\d{1,3})?\s*$", re.I)


@dataclass
class Line:
    text: str
    page: int
    top: float
    bottom: float
    x0: float
    size: float
    bold: bool
    x1: float = 0.0
    italic: bool = False
    bullet: bool = False
    page_height: float = 792.0


@dataclass
class Block:
    type: str
    text: str
    page: int
    level: int = 0
    size: float = 0.0
    bold: bool = False

    def as_dict(self) -> dict:
        d = {"type": self.type, "text": self.text, "page": self.page}
        if self.type == "heading":
            d["level"] = self.level
        return d


def _is_invisible(ch: dict) -> bool:
    color = ch.get("non_stroking_color")
    if color is None:
        return False
    try:
        vals = list(color) if isinstance(color, (list, tuple)) else [color]
    except TypeError:
        return False
    if not vals or not all(isinstance(v, (int, float)) for v in vals):
        return False
    if len(vals) == 1:  # gray
        return vals[0] >= 0.97
    if len(vals) == 3:  # rgb
        return min(vals) >= 0.97
    if len(vals) == 4:  # cmyk -> white when all ~0
        return max(vals) <= 0.03
    return False


def _font_flags(fontname: str) -> tuple[bool, bool]:
    f = fontname.lower()
    bold = any(k in f for k in ("bold", "black", "heavy", "semibold", "demi", "extrabold"))
    italic = any(k in f for k in ("italic", "oblique"))
    return bold, italic


def _clean_text(s: str) -> str:
    replacements = {
        "\u00ad": "",  # soft hyphen
        "\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl",
        "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
        "\u00a0": " ", "\t": " ",
    }
    for old, new in replacements.items():
        s = s.replace(old, new)
    # U+FFFF marks glyphs the PDF could not map (mostly the "fi" ligature)
    s = re.sub("(?<=[a-z])\uffff(?=[a-z])", "fi", s)
    s = s.replace("\uffff", "")
    s = re.sub("[\uf000-\uf0ff]", "\u2022", s)  # private-use symbol-font bullets
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def extract_lines(pdf_path: Path) -> list[Line]:
    lines: list[Line] = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        for pno, page in enumerate(pdf.pages, start=1):
            try:
                visible = page.filter(lambda o: o.get("object_type") != "char" or not _is_invisible(o))
                raw_lines = visible.extract_text_lines(return_chars=True, strip=True, x_tolerance=1.5, y_tolerance=3)
            except Exception:  # pragma: no cover - malformed page
                continue
            for rl in raw_lines:
                chars = [c for c in rl["chars"] if c["text"].strip()]
                if not chars:
                    continue
                text = _clean_text(rl["text"])
                if not text:
                    continue
                sizes = collections.Counter(round(c["size"], 1) for c in chars)
                size = sizes.most_common(1)[0][0]
                bold_n = sum(1 for c in chars if _font_flags(c["fontname"])[0])
                ital_n = sum(1 for c in chars if _font_flags(c["fontname"])[1])
                lines.append(
                    Line(
                        text=text,
                        page=pno,
                        top=rl["top"],
                        bottom=rl["bottom"],
                        x0=rl["x0"],
                        x1=rl["x1"],
                        size=size,
                        bold=bold_n >= 0.8 * len(chars),
                        italic=ital_n >= 0.8 * len(chars),
                        page_height=float(page.height),
                    )
                )
    return lines


def _norm_for_repeat(text: str) -> str:
    return re.sub(r"\d+", "#", text.lower()).strip()


def drop_running_heads(lines: list[Line]) -> list[Line]:
    """Remove page numbers and headers/footers that repeat across pages."""
    pages = {l.page for l in lines}
    n_pages = max(1, len(pages))
    margin_counts: collections.Counter = collections.Counter()
    for l in lines:
        rel = l.top / l.page_height
        if rel < 0.11 or rel > 0.88:
            margin_counts[_norm_for_repeat(l.text)] += 1
    repeated = {t for t, c in margin_counts.items() if c >= max(3, 0.25 * n_pages)}
    out = []
    for l in lines:
        rel = l.top / l.page_height
        in_margin = rel < 0.11 or rel > 0.88
        if in_margin and (_norm_for_repeat(l.text) in repeated or PAGE_NUM_RE.match(l.text)):
            continue
        out.append(l)
    return out


def attach_orphan_bullets(lines: list[Line]) -> list[Line]:
    """Some PDFs place the bullet glyph on its own baseline: merge it into its text line."""
    out: list[Line] = []
    by_page: dict[int, list[Line]] = collections.defaultdict(list)
    for l in lines:
        by_page[l.page].append(l)
    for pno in sorted(by_page):
        pl = by_page[pno]
        orphans = [l for l in pl if l.text in ("\u2022", "\u25cf", "\u25aa", "\u25a0", "\u25e6", "\u25cb", "-", "\u2013", "o", "\u27a2", "\u27a4", "\u25ba", "\u2713", "\u2714", "\u2756", "\u21e4", "\u2610", "\u25a1")]
        keep = [l for l in pl if l not in orphans]
        for o in orphans:
            cands = [k for k in keep if k.x0 > o.x0 and abs(k.top - o.top) <= max(8.0, o.size)]
            if cands:
                tgt = min(cands, key=lambda k: abs(k.top - o.top))
                tgt.bullet = True
        out.extend(keep)
    return out


def body_font_size(lines: list[Line]) -> float:
    weights: collections.Counter = collections.Counter()
    for l in lines:
        weights[l.size] += len(l.text)
    return weights.most_common(1)[0][0] if weights else 11.0


def lines_to_blocks(lines: list[Line]) -> list[Block]:
    if not lines:
        return []
    body = body_font_size(lines)
    heading_sizes = sorted({l.size for l in lines if l.size >= body + 1.4}, reverse=True)
    # Keep at most three size tiers for headings (level 1..3); bold body-size lines become level 4.
    size_level = {s: min(i + 1, 3) for i, s in enumerate(heading_sizes)}

    # Right/left text edges per page, used to spot "short" last lines of paragraphs
    # in layouts that do not leave vertical space between list items.
    edges: dict[int, tuple[float, float]] = {}
    per_page: dict[int, list[Line]] = collections.defaultdict(list)
    for l in lines:
        if abs(l.size - body) < 0.6 and len(l.text) > 20:
            per_page[l.page].append(l)
    for pno, pl in per_page.items():
        rights = sorted(x.x1 for x in pl)
        lefts = sorted(x.x0 for x in pl)
        edges[pno] = (lefts[len(lefts) // 10], rights[int(len(rights) * 0.9)])

    def ends_short(line: Line) -> bool:
        if line.page not in edges:
            return False
        left, right = edges[line.page]
        width = max(right - left, 1.0)
        return line.x1 < right - 0.15 * width and not line.text.endswith("-")

    blocks: list[Block] = []
    prev: Line | None = None
    for l in lines:
        text = l.text
        is_bullet = l.bullet or bool(BULLET_RE.match(text))
        if BULLET_RE.match(text):
            text = BULLET_RE.sub("", text, count=1).strip()
            if not text:
                prev = l
                continue

        if l.size in size_level and len(text) < 160:
            kind, level = "heading", size_level[l.size]
        elif l.bold and l.size >= body - 0.6 and len(text) < 140 and not is_bullet and not text.endswith((",", ";")):
            kind, level = "heading", 4
        elif is_bullet:
            kind, level = "bullet", 0
        else:
            kind, level = "para", 0

        last = blocks[-1] if blocks else None
        if last is None or prev is None:
            same_flow = False
        elif prev.page != l.page:
            # a paragraph only continues onto the next page mid-sentence
            same_flow = not last.text.rstrip().endswith((".", ":", "?", "!")) or text[:1].islower()
        else:
            gap = l.top - prev.bottom
            # multi-line headings are set with looser leading than body text
            same_flow = gap < max(l.size, 4) * (1.6 if kind == "heading" else 0.9)
            if same_flow and ends_short(prev) and re.match(r"[A-Z0-9\"(]", text):
                same_flow = False

        if last and kind == "heading" and last.type == "heading" and last.level == level and same_flow and last.page == l.page:
            last.text = f"{last.text} {text}"
        elif last and kind == "para" and last.type in ("para", "bullet") and same_flow and not NUMBERED_RE.match(text):
            last.text = _join(last.text, text)
        else:
            blocks.append(Block(type=kind, text=text, page=l.page, level=level, size=l.size, bold=l.bold))
        prev = l
    return _merge_false_headings(blocks)


def _merge_false_headings(blocks: list[Block]) -> list[Block]:
    """A bold lead-in line (e.g. "4. At run time, validate both ... high-") that
    continues in regular weight is a paragraph, not a heading."""
    out: list[Block] = []
    i = 0
    while i < len(blocks):
        b = blocks[i]
        nxt = blocks[i + 1] if i + 1 < len(blocks) else None
        if (
            b.type == "heading"
            and b.level == 4
            and nxt is not None
            and nxt.type == "para"
            and not b.text.rstrip().endswith((".", ":", "?", "!"))
            and (nxt.text[:1].islower() or b.text.rstrip().endswith(("-", ",")))
        ):
            out.append(Block(type="para", text=_join(b.text, nxt.text), page=b.page))
            i += 2
            continue
        out.append(b)
        i += 1
    return out


def _join(a: str, b: str) -> str:
    if a.endswith("-") and b[:1].islower():
        return a + b
    return f"{a} {b}"


def pdf_to_blocks(pdf_path: Path) -> list[dict]:
    lines = extract_lines(pdf_path)
    lines = drop_running_heads(lines)
    lines = attach_orphan_bullets(lines)
    return [b.as_dict() for b in lines_to_blocks(lines)]


def blocks_to_markdown(blocks: list[dict]) -> str:
    out = []
    for b in blocks:
        if b["type"] == "heading":
            out.append("\n" + "#" * b["level"] + " " + b["text"] + "\n")
        elif b["type"] == "bullet":
            out.append("- " + b["text"])
        else:
            out.append("\n" + b["text"] + "\n")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"


if __name__ == "__main__":  # pragma: no cover - manual debugging helper
    import json
    import sys

    blocks = pdf_to_blocks(Path(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == "--json":
        print(json.dumps(blocks, indent=1, ensure_ascii=False))
    else:
        print(blocks_to_markdown(blocks))
