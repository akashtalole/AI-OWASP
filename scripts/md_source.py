"""Read OWASP project pages written in Markdown (``www-project-*`` Jekyll repos).

Some OWASP AI projects - the MCP Top 10 among them - are published as Markdown
pages in a GitHub repository rather than as PDF reports. This module turns one
such page into the same section structure that ``extract_data.py`` produces
from the PDFs::

    {"key": "mitigations", "title": "How to Prevent", "intro": [...],
     "items": [{"title": ..., "text": ..., "bullets": [...]}], "outro": [...]}

The pages are hand-written and not uniform (numbered groups with or without
bullets, plain lines used as list items, short sub-lists such as "Track:
Versions, Hashes, ..."), so the parser normalises those layouts rather than
rendering the Markdown as-is.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

FRONT_RE = re.compile(r"\A\s*---\s*\n(.*?)\n---\s*\n", re.S)
HEADING_RE = re.compile(r"^(#{1,6})\s*(.*?)\s*#*\s*$")
BULLET_RE = re.compile(r"^(\s*)[-*+](?:\s+|(?=[A-Z\"“]))(.*)$")
NUM_RE = re.compile(r"^(\s*)(\d{1,2})[.)]\s+(.*)$")
LINK_ITEM_RE = re.compile(r"^\[([^\]]+)\]\((\S+?)\)\s*(?:[—–-]+\s*(.*))?$")
CODE_TAG_RE = re.compile(r"^(bash|sh|shell|sql|python|json|yaml|powershell|console)$", re.I)
SQL_RE = re.compile(r"^(SELECT|INSERT|UPDATE|DELETE|DROP)\b.*[;*]", re.I)

# heading text -> section key (first match wins)
SECTION_RULES = [
    ("description", re.compile(r"^description\b")),
    ("unique", re.compile(r"^why it.?s unique")),
    ("evidence", re.compile(r"^real-world evidence")),
    ("impact", re.compile(r"^impact\b")),
    ("checklist", re.compile(r"^(how to detect|is the application)")),
    ("detection", re.compile(r"^detection\b")),
    ("mitigations", re.compile(r"^(how to prevent|prevention|preventive|mitigation)")),
    ("remediation", re.compile(r"^(immediate )?remediation\b")),
    ("scenarios", re.compile(r"^(example )?attack scenarios")),
    ("frameworks", re.compile(r"^owasp mapping")),
    ("references", re.compile(r"^references?\b|^reference materials")),
]
# Headings whose whole section is dropped (tables, cross-links and platform notes with no place in the schema).
SKIP_HEADING = re.compile(r"^(make (your )?suggestions?\b|maestro|cross-references|related risks|platform-specific)", re.I)
# Sub-headings that only introduce a code sample; the heading is dropped and the list continues.
CODE_HEADING = re.compile(r"^code example\b", re.I)
FENCE = re.compile(r"^\s*(```|~~~)")
PROSE = {"description", "unique"}


# ----------------------------------------------------------------------------- inline text
def plain(text: str) -> str:
    """Inline Markdown -> plain text. Code spans are kept with their backticks."""
    codes: list[str] = []

    def keep(m: re.Match) -> str:
        codes.append(m.group(0))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`[^`\n]+`", keep, text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(
        r"\[([^\]]+)\]\((\S+?)\)",
        lambda m: m.group(1) if m.group(1).strip() == m.group(2) else f"{m.group(1)} ({m.group(2)})",
        text,
    )
    text = re.sub(r"(\*\*|__)(.+?)\1", r"\2", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])", r"\1", text)
    text = re.sub(r"(?<![\w_])_(?!\s)([^_\n]+?)(?<!\s)_(?![\w_])", r"\1", text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)
    return re.sub(r"\s+", " ", text).strip()


def url_title(url: str) -> str:
    """A readable title for a reference given only as a bare URL."""
    m = re.search(r"genai\.owasp\.org/llmrisk/llm(\d{2})(20\d\d)", url)
    if m:
        return f"OWASP Top 10 for LLM Applications - LLM{m.group(1)}:{m.group(2)}"
    m = re.search(r"atlas\.mitre\.org/techniques/(AML\.T\d{4}(?:\.\d{3})?)", url)
    if m:
        return f"MITRE ATLAS technique {m.group(1)}"
    return re.sub(r"^https?://(www\.)?", "", url).rstrip("/")


def words(text: str) -> int:
    return sum(1 for w in text.split() if re.search(r"[A-Za-z0-9]", w))


def label_split(text: str) -> tuple[str | None, str]:
    """'Data exposure: Sensitive data ...' -> ('Data exposure', 'Sensitive data ...')."""
    m = re.match(r"^([^:]{2,60}?):\s+(.{8,})$", text)
    if m and words(m.group(1)) <= 6 and not re.search(r"https?|e\.g|i\.e", m.group(1)):
        return m.group(1).strip(), m.group(2).strip()
    return None, text


def head_title(text: str) -> str:
    return plain(text).rstrip(":").strip()


# ----------------------------------------------------------------------------- tokens
@dataclass
class Tok:
    kind: str  # blank | bullet | num | text | sub
    indent: int = 0
    text: str = ""
    level: int = 0


def tokenize(lines: list[str]) -> list[Tok]:
    toks = []
    fenced = False
    for raw in lines:
        if FENCE.match(raw):
            fenced = not fenced
            continue
        if fenced:
            continue
        line = raw.replace("\t", "    ").rstrip()
        if not line.strip():
            toks.append(Tok("blank"))
            continue
        m = HEADING_RE.match(line)
        if m and line.lstrip().startswith("#"):
            if not CODE_HEADING.match(head_title(m.group(2))):
                toks.append(Tok("sub", 0, m.group(2), len(m.group(1))))
            continue
        m = NUM_RE.match(line)
        if m:
            toks.append(Tok("num", len(m.group(1)), m.group(3)))
            continue
        m = BULLET_RE.match(line)
        if m:
            toks.append(Tok("bullet", len(m.group(1)), m.group(2)))
            continue
        toks.append(Tok("text", len(line) - len(line.lstrip()), line.strip()))
    return toks


def _short(t: Tok) -> bool:
    return words(plain(t.text)) <= 4


def take_entry(toks: list[Tok], i: int) -> tuple[str, list[str], int]:
    """One list entry plus its sub-list.

    A sub-list is made of the following lines that are indented deeper, or -
    when the entry ends with ':' - same-level short bullets ("Track:" followed
    by "Versions", "Hashes", ...). Short sub-lists are folded into the entry
    ("Track: Versions, Hashes, ..."); longer ones are returned as children.
    """
    head = toks[i]
    text = plain(head.text)
    kids: list[Tok] = []
    j = i + 1
    while j < len(toks):
        t = toks[j]
        if t.kind in ("blank", "sub", "num"):
            break
        deeper = t.indent > head.indent
        same_short = text.endswith(":") and t.kind == "bullet" and t.indent == head.indent and _short(t)
        if not (deeper or same_short):
            break
        kids.append(t)
        j += 1
    if not kids:
        return text, [], j
    foldable = text.endswith(":") and all(_short(k) for k in kids[:-1]) and (_short(kids[-1]) or kids[-1].kind == "text")
    if foldable:
        return f"{text} {', '.join(plain(k.text).rstrip(',;.') for k in kids)}", [], j
    return text, [plain(k.text).rstrip(",;") for k in kids], j


# ----------------------------------------------------------------------------- sections
def split_page(body: str) -> list[tuple[str | None, str, list[str]]]:
    """Split a page body into (section key, heading, lines). Unknown headings
    stay inside the current section as sub-headings."""
    out: list[tuple[str | None, str, list[str]]] = [(None, "", [])]
    fenced = False
    for line in body.splitlines():
        if FENCE.match(line):
            fenced = not fenced
        m = HEADING_RE.match(line) if not fenced else None
        if m and line.startswith("#"):
            title = head_title(m.group(2))
            if SKIP_HEADING.match(title):
                out.append((None, title, []))
                continue
            key = next((k for k, pat in SECTION_RULES if pat.match(title.lower())), None)
            if key:
                out.append((key, title, []))
                continue
        out[-1][2].append(line)
    return [s for s in out if s[0]]


def _new(key: str, title: str) -> dict:
    return {"key": key, "title": title, "intro": [], "items": [], "outro": []}


def parse_prose(sec: dict, toks: list[Tok]) -> None:
    """Description: paragraphs and bullet lists in order; sub-headings become items."""
    para: list[str] = []
    bullets: list[str] = []
    item: dict | None = None

    def flush() -> None:
        nonlocal para, bullets
        if para:
            text = plain(" ".join(para))
            if item is None:
                sec["intro"].append(text)
            else:
                item["text"] = f"{item.get('text', '')} {text}".strip()
        if bullets:
            if item is None:
                sec["intro"].append({"bullets": bullets})
            else:
                item.setdefault("bullets", []).extend(bullets)
        para, bullets = [], []

    for t in toks:
        if t.kind == "blank":
            flush()
        elif t.kind == "sub":
            flush()
            item = {"title": head_title(t.text)}
            sec["items"].append(item)
        elif t.kind in ("bullet", "num"):
            if para:
                flush()
            bullets.append(plain(t.text).rstrip(",;"))
        else:
            if bullets:
                flush()
            para.append(t.text)
    flush()


def parse_list(sec: dict, toks: list[Tok]) -> None:
    """Impact / checklist / detection / mitigation / remediation sections."""
    has_list = any(t.kind in ("bullet", "num", "sub") for t in toks)
    group: dict | None = None
    para: list[str] = []
    gap = False

    def flush() -> None:
        nonlocal para
        if para:
            text = plain(" ".join(para))
            (sec["outro"] if sec["items"] else sec["intro"]).append(text)
        para = []

    def add_item(text: str, kids: list[str]) -> None:
        title, body = label_split(text)
        it: dict = {"title": title, "text": body} if title else {"text": text}
        if kids:
            if not title and not text.endswith(".") and words(text) <= 10:
                it = {"title": text.rstrip(":")}
            it["bullets"] = kids
        sec["items"].append(it)

    i = 0
    while i < len(toks):
        t = toks[i]
        if t.kind == "blank":
            flush()
            gap = True
            i += 1
            continue
        if t.kind in ("num", "sub"):
            flush()
            text = plain(t.text) if t.kind == "num" else head_title(t.text)
            if t.kind == "num" and (text.endswith(".") or words(text) > 12):
                group = {"text": text, "bullets": []}
            else:
                group = {"title": text.rstrip(":"), "bullets": []}
            sec["items"].append(group)
            gap = False
            i += 1
            continue
        if group is not None:
            text, kids, i = take_entry(toks, i)
            group["bullets"].append(text + ("" if not kids else ": " + "; ".join(kids)))
            gap = False
            continue
        if t.kind == "bullet":
            flush()
            text, kids, i = take_entry(toks, i)
            add_item(text, kids)
            gap = False
            continue
        # plain text line outside a group
        if not has_list:
            if not sec["items"] and t.text.rstrip().endswith(":"):
                sec["intro"].append(plain(t.text))
            else:
                add_item(plain(t.text), [])
        elif sec["items"] and not gap and not sec["outro"]:
            add_item(plain(t.text), [])
        else:
            para.append(t.text)
        gap = False
        i += 1
    flush()
    for it in sec["items"]:
        if "bullets" in it and not it["bullets"]:
            del it["bullets"]


def parse_scenarios(sec: dict, toks: list[Tok]) -> None:
    item: dict | None = None
    code_next = False

    def add_text(text: str) -> None:
        target = item if item is not None else None
        if target is None:
            sec["intro"].append(text)
        else:
            target["text"] = f"{target.get('text', '')} {text}".strip()

    for t in toks:
        if t.kind == "blank":
            continue
        if t.kind == "sub":
            item = {"title": head_title(t.text), "text": ""}
            sec["items"].append(item)
            continue
        raw = t.text.strip()
        if CODE_TAG_RE.match(raw):
            code_next = True
            continue
        if code_next or SQL_RE.match(raw):
            add_text(f"`{raw}`")
            code_next = False
            continue
        text = plain(raw)
        if t.kind in ("bullet", "num") or re.match(r"^mitigation\s*:", text, re.I):
            if item is not None:
                item.setdefault("bullets", []).append(text)
            else:
                sec["intro"].append(text)
        else:
            add_text(text)


def parse_references(sec: dict, toks: list[Tok]) -> None:
    for t in toks:
        if t.kind not in ("bullet", "num"):
            continue
        m = LINK_ITEM_RE.match(t.text.strip())
        if m:
            title, url, note = plain(m.group(1)), m.group(2), plain(m.group(3) or "")
            if title == url:
                title = url_title(url)
            it = {"title": title, "url": url}
            if note:
                it["text"] = note
            sec["items"].append(it)
        else:
            sec["items"].append({"text": plain(t.text)})


def parse_page(path: Path) -> dict:
    """Front matter + sections of one Markdown page."""
    text = path.read_text(encoding="utf-8")
    m = FRONT_RE.match(text)
    front = (yaml.safe_load(m.group(1)) or {}) if m else {}
    body = text[m.end():] if m else text
    sections: dict[str, dict] = {}
    order: list[str] = []
    for key, title, lines in split_page(body):
        toks = tokenize(lines)
        sec = _new(key, title)
        if key in PROSE:
            parse_prose(sec, toks)
        elif key == "scenarios":
            parse_scenarios(sec, toks)
        elif key == "references":
            parse_references(sec, toks)
        else:
            parse_list(sec, toks)
        if key in sections:  # e.g. two "Detection ..." headings: append
            prev = sections[key]
            prev["items"] += sec["items"]
            prev["outro"] += sec["intro"] + sec["outro"]
        else:
            sections[key] = sec
            order.append(key)
    # Pages without a prevention section use "Remediation" for their controls.
    if "mitigations" not in sections and "remediation" in sections:
        sections["remediation"]["key"] = "mitigations"
        sections["mitigations"] = sections.pop("remediation")
        order[order.index("remediation")] = "mitigations"
    out = []
    for key in order:
        sec = sections[key]
        if not sec["outro"]:
            del sec["outro"]
        if sec["intro"] or sec["items"] or sec.get("outro"):
            out.append(sec)
    return {"front": front, "sections": out}


def parse_table(lines: list[str]) -> list[list[str]]:
    """Rows of a pipe table (header and separator dropped)."""
    rows = [ln for ln in lines if ln.strip().startswith("|")]
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    return [c for c in cells[1:] if not all(re.fullmatch(r":?-{2,}:?", x or "--") for x in c)]
