"""Turn the OWASP GenAI PDF reports into structured YAML data.

    python scripts/extract_data.py                 # all reports in the catalog
    python scripts/extract_data.py --only llm-top10-2025

Input : pdfs/<id>.pdf           (see scripts/fetch_reports.py)
        repos/<id>/             (Markdown projects such as the MCP Top 10)
Cache : build/blocks/<id>.json  (font-aware text blocks, see pdf_blocks.py)
Output: data/<id>.yml

Two report shapes are handled:

* ``top10``  - ranked risk lists (LLM Top 10, Agentic Top 10, DSGAI). Each entry is
  split into sections (description, examples, mitigations, scenarios, ...).
* ``guide``  - everything else. Chapters are summarised into a digest of key
  points that the site renders as cards / checklists.

Reports with ``source: markdown`` in the catalog are OWASP projects published
as Markdown pages in a GitHub repository; md_source.py parses them into the
same entry/section structure.

A few reports carry extra tables that are pulled out with pdfplumber's table
finder (agentic threat taxonomy, ASI mapping matrix, incident tracker).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

import pdfplumber
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import md_source  # noqa: E402
from pdf_blocks import pdf_to_blocks  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "sources" / "catalog.yml"
PDF_DIR = ROOT / "pdfs"
REPO_DIR = ROOT / "repos"
CACHE_DIR = ROOT / "build" / "blocks"
DATA_DIR = ROOT / "data"

BOILERPLATE = re.compile(
    r"^(table of contents?|licen[cs]e( and usage)?|acknowledge?ments?|contributors|"
    r"(owasp )?(genai security project |top 10 for llm project |gen ai security project )?(project )?sponsors?:?|"
    r"project supporters|supporters|revision history|team|core team|document contributors|"
    r"references?|reference links|glossary|abbreviations|appendix [a-e]? ?[-–:]? ?abbreviations|"
    r"how to contribute|about (the )?owasp|disclaimer|contents)\b",
    re.I,
)
TERMINAL = re.compile(
    r"^(appendix|acknowledg|owasp genai security project sponsors|project sponsors|"
    r"project supporters|glossary|abbreviations|core team|contributors|owasp top 10 for llm project sponsors)",
    re.I,
)
SECTION_ALIASES: list[tuple[str, re.Pattern]] = [
    ("description", re.compile(r"^(description|how the (attack|violation|risk|failure|leak)[\w ]*?(unfolds|materializes|occurs)|overview)\b", re.I)),
    ("types", re.compile(r"^types of\b", re.I)),
    ("examples", re.compile(r"^(common (examples|risk)|examples of (the )?(vulnerab|risk))", re.I)),
    ("attacker", re.compile(r"^attacker capabilit", re.I)),
    ("impact", re.compile(r"^impact\b", re.I)),
    ("mitigations", re.compile(r"^(prevention|mitigation)", re.I)),
    ("scenarios", re.compile(r"^(example attack scenario|illustrative scenario|attack scenario|example scenario)", re.I)),
    ("cves", re.compile(r"^known (cves|exploits)", re.I)),
    ("references", re.compile(r"^(reference links|references)\b", re.I)),
    ("frameworks", re.compile(r"^related frameworks", re.I)),
]
SECTION_TITLES = {
    "description": "Description",
    "types": "Types",
    "examples": "Common Examples",
    "attacker": "Attacker Capabilities",
    "impact": "Impact",
    "mitigations": "Prevention & Mitigation",
    "scenarios": "Example Attack Scenarios",
    "cves": "Known CVEs / Exploits",
    "references": "References",
    "frameworks": "Related Frameworks & Taxonomies",
}
TIER_RE = re.compile(r"^tier\s*(\d)\b\s*[:\-–]?\s*(.*)$", re.I)
NUM_PREFIX = re.compile(r"^\s*(?:\d{1,2}|[a-z])[\.\)]\s+")
LABEL_RE = re.compile(r"^([^:]{2,90}?):\s+(.{8,})$", re.S)
PAGE_SUFFIX = re.compile(r"(\s*\.(\s*\.)+)?\s+\d{1,3}$")

XREF_PATTERNS = {
    "llm": re.compile(r"\bLLM(\d{2})(?::(20\d\d))?\b"),
    "asi": re.compile(r"\bASI\s?(\d{2})\b"),
    "dsgai": re.compile(r"\bDSGAI(\d{2})\b"),
    "mcp": re.compile(r"\bMCP(\d{1,2})(?::(20\d\d))?\b"),
    "ast": re.compile(r"\bAST(\d{2})\b"),
    "atlas": re.compile(r"\bAML\.T\d{4}(?:\.\d{3})?\b"),
    "cve": re.compile(r"\bCVE-\d{4}-\d{4,7}\b"),
}


# ----------------------------------------------------------------------------- helpers
def load_catalog() -> dict:
    return yaml.safe_load(CATALOG.read_text(encoding="utf-8"))


def get_blocks(rep: dict, refresh: bool = False) -> list[dict]:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache = CACHE_DIR / f"{rep['id']}.json"
    pdf = PDF_DIR / f"{rep['id']}.pdf"
    if cache.exists() and not refresh and cache.stat().st_mtime >= pdf.stat().st_mtime:
        return json.loads(cache.read_text(encoding="utf-8"))
    blocks = pdf_to_blocks(pdf)
    cache.write_text(json.dumps(blocks, ensure_ascii=False, indent=0), encoding="utf-8")
    return blocks


def tidy(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\b(\w+-\w+)- (\w)", r"\1-\2", text)  # "LLM-to- SQL" -> "LLM-to-SQL"
    text = re.sub(r"\b(\w+)- (to|in|the|of)-(\w)", r"\1-\2-\3", text)  # "LLM- to-SQL"
    text = re.sub(r"\b(LLM|Multi|Cross|Inter|Non|Human|Pre|Post|Re|Real|Third|Zero|Self|Over|Under|Agent|Tool|Data|Model)- (\w)", r"\1-\2", text)
    text = re.sub(r"(\w)- ([A-Z])", r"\1-\2", text)  # "Fine- Tuning" -> "Fine-Tuning"
    text = text.replace(" ,", ",").replace(" .", ".")
    return text


def sentences(text: str, limit: int) -> str:
    """Shorten to whole sentences within ``limit`` characters."""
    text = tidy(text)
    if len(text) <= limit:
        return text
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", text)
    out = ""
    for p in parts:
        if len(out) + len(p) + 1 > limit:
            break
        out = f"{out} {p}".strip()
    if not out:
        cut = text[:limit].rsplit(" ", 1)[0]
        out = cut.rstrip(",;:") + "…"
    return out


def split_label(text: str) -> tuple[str | None, str]:
    text = tidy(NUM_PREFIX.sub("", text, count=1))
    m = LABEL_RE.match(text)
    if m and len(m.group(1).split()) <= 12 and not m.group(1).lower().startswith(("http", "e.g", "i.e")):
        return m.group(1).strip(), m.group(2).strip()
    m = re.match(r"^(Scenario\s*#?\s*\d+)\s*[:\-–—]\s*(.+)$", text)
    if m:
        return m.group(1), m.group(2)
    return None, text


def xrefs(text: str, self_id: str | None = None) -> dict:
    found: dict[str, list[str]] = {}
    for key, pat in XREF_PATTERNS.items():
        vals = []
        for m in pat.finditer(text):
            if key == "llm":
                year = m.group(2) or ""
                vals.append(f"LLM{m.group(1)}" + (f":{year}" if year else ""))
            elif key == "asi":
                vals.append(f"ASI{m.group(1)}")
            elif key == "dsgai":
                vals.append(f"DSGAI{m.group(1)}")
            elif key == "mcp":
                vals.append(f"MCP{int(m.group(1)):02d}:{m.group(2) or '2025'}")
            elif key == "ast":
                vals.append(f"AST{m.group(1)}")
            else:
                vals.append(m.group(0))
        vals = sorted({v for v in vals if v != self_id})
        if vals:
            found[key] = vals
    return found


def content_region(blocks: list[dict]) -> tuple[int, int]:
    """Index range of the body: skip title/licence pages and the table of contents."""
    start = 0
    for i, b in enumerate(blocks):
        if b["type"] == "heading" and re.match(r"^table of contents?\b", b["text"], re.I):
            toc_level = b["level"]
            j = i + 1
            while j < len(blocks):
                bj = blocks[j]
                if (
                    bj["type"] == "heading"
                    and bj["level"] <= max(toc_level, 2)
                    and not PAGE_SUFFIX.search(bj["text"])
                    and bj["page"] > b["page"]
                ):
                    break
                j += 1
            start = j
            break
    else:
        # no TOC: skip the cover page
        while start < len(blocks) and blocks[start]["page"] <= 1:
            start += 1
    return start, len(blocks)


def toc_titles(blocks: list[dict], id_pattern: re.Pattern) -> dict[str, str]:
    """Clean entry titles from the table of contents ("LLM01:2025 Prompt Injection ..... 3").

    TOC lines are often merged into one long block, so scan for every
    "<ID> <title> <page>" run inside the first blocks of the document."""
    titles: dict[str, str] = {}
    toc_entry = re.compile(
        r"(?:" + id_pattern.pattern + r")\s*[:\u2014\u2013-]?\s*(?P<title>[^\d]+?)\s*(?:\.\s*)*\s(?P<page>\d{1,3})(?=\s|$)"
    )
    for b in blocks[:150]:
        for m in toc_entry.finditer(b["text"]):
            title = tidy(m.group("title")).strip(" :\u2014\u2013-")
            if title and m.group(1) not in titles and len(title) < 120:
                titles[m.group(1)] = title
    return titles


def best_title(toc: str | None, heading: str) -> str:
    heading = tidy(heading)
    if not toc:
        return heading
    norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())  # noqa: E731
    if norm(toc).startswith(norm(heading)) or len(heading) < 4:
        return toc
    if norm(heading).startswith(norm(toc)):
        return heading
    return toc


# ----------------------------------------------------------------------------- top 10
def match_section(text: str) -> tuple[str | None, str]:
    """Return (section key, remainder) if ``text`` starts or ends with a known section name."""
    for key, pat in SECTION_ALIASES:
        if pat.match(text):
            return key, ""
    # entry heading merged with the following section name,
    # e.g. "DSGAI01 - Sensitive Data Leakage How the attack unfolds"
    m = re.search(r"\s(How the [\w ]+?(?:unfolds|materializes|occurs)|Description)$", text)
    if m:
        return "description", text[: m.start()].strip()
    return None, text


def new_section(key: str, title: str | None = None) -> dict:
    return {"key": key, "title": title or SECTION_TITLES.get(key, key.title()), "intro": [], "items": []}


def parse_entry_body(body: list[dict], entry_level: int) -> list[dict]:
    sections: list[dict] = []
    cur: dict | None = None
    item: dict | None = None
    item_from_heading = False
    tier: str | None = None
    section_level: int | None = None

    def ensure_section() -> dict:
        nonlocal cur
        if cur is None:
            cur = new_section("description")
            sections.append(cur)
        return cur

    for b in body:
        text = tidy(b["text"])
        if not text:
            continue
        if b["type"] == "heading":
            key, _ = match_section(text)
            if key and section_level is None:
                section_level = b["level"]
            if key and (b["level"] <= (section_level or b["level"])) and (cur is None or key != cur["key"] or b["level"] <= entry_level + 1):
                cur = new_section(key)
                sections.append(cur)
                item, item_from_heading, tier = None, False, None
                continue
            tm = TIER_RE.match(text)
            if tm:
                tier = f"Tier {tm.group(1)}" + (f" – {tm.group(2).strip(' ()')}" if tm.group(2) else "")
                ensure_section()
                item, item_from_heading = None, False
                continue
            sec = ensure_section()
            label, rest = split_label(text)
            item = {"title": label or NUM_PREFIX.sub("", text).strip(), "text": rest if label else ""}
            if tier:
                item["tier"] = tier
            sec["items"].append(item)
            item_from_heading = True
            continue

        sec = ensure_section()
        if sec["key"] == "description":
            if b["type"] == "bullet":
                if sec["intro"] and isinstance(sec["intro"][-1], list):
                    sec["intro"][-1].append(text)
                else:
                    sec["intro"].append([text])
            else:
                if item_from_heading and item is not None:
                    item["text"] = f"{item['text']} {text}".strip()
                else:
                    sec["intro"].append(text)
            continue

        numbered = bool(NUM_PREFIX.match(text))
        if b["type"] == "bullet" and item_from_heading and item is not None:
            item.setdefault("bullets", []).append(text)
        elif b["type"] == "para" and not numbered and item_from_heading and item is not None:
            item["text"] = f"{item['text']} {text}".strip()
        elif b["type"] == "para" and not numbered and not sec["items"]:
            sec["intro"].append(text)
        else:
            label, rest = split_label(text)
            item = {"text": rest}
            if label:
                item["title"] = label
            if tier:
                item["tier"] = tier
            sec["items"].append(item)
            item_from_heading = False

    # flatten description intro into paragraphs / bullet lists
    for s in sections:
        s["intro"] = [x if isinstance(x, str) else {"bullets": x} for x in s["intro"]]
        for it in s["items"]:
            for k in ("title", "text"):
                if k in it and not it[k]:
                    del it[k]
    # Layouts without list markers (LLM Top 10 v1.1) leave list items as plain
    # paragraphs: promote them to items, keeping a lead-in sentence as intro.
    for s in sections:
        if s["key"] in ("description", "attacker") or s["items"]:
            continue
        paras = [p for p in s["intro"] if isinstance(p, str)]
        if len(paras) >= 2 or s["key"] in ("references", "frameworks", "cves"):
            keep = []
            if paras and (paras[0].rstrip().endswith(":") or re.search(r"\bfollowing\b", paras[0][-160:], re.I)):
                keep = [paras.pop(0)]
            s["intro"] = keep
            for p in paras:
                label, rest = split_label(p)
                s["items"].append({"title": label, "text": rest} if label else {"text": rest})
    # merge duplicate section keys (e.g. split "Description" blocks)
    merged: list[dict] = []
    for s in sections:
        if merged and merged[-1]["key"] == s["key"]:
            merged[-1]["intro"] += s["intro"]
            merged[-1]["items"] += s["items"]
        elif s["intro"] or s["items"]:
            merged.append(s)
    return merged


def extract_top10(rep: dict, blocks: list[dict]) -> dict:
    id_pat = re.compile(rep["id_pattern"])
    start, end = content_region(blocks)
    titles = toc_titles(blocks, id_pat)

    # candidate entry headings
    cands: list[tuple[int, str]] = []
    for i in range(start, end):
        b = blocks[i]
        if b["type"] != "heading" or PAGE_SUFFIX.search(b["text"]) and len(b["text"]) < 60 and not re.search(r"[a-z]", b["text"][-12:]):
            continue
        m = id_pat.match(b["text"])
        if m:
            cands.append((i, m.group(1)))

    # choose, per id, the candidate that owns the most blocks
    best: dict[str, tuple[int, int]] = {}
    for k, (idx, num) in enumerate(cands):
        nxt = cands[k + 1][0] if k + 1 < len(cands) else end
        size = nxt - idx
        if num not in best or size > best[num][1]:
            best[num] = (idx, size)
    starts = sorted((idx, num) for num, (idx, _) in best.items())

    entries = []
    for k, (idx, num) in enumerate(starts):
        head = blocks[idx]
        level = head["level"]
        stop = starts[k + 1][0] if k + 1 < len(starts) else end
        for j in range(idx + 1, stop):
            bj = blocks[j]
            if bj["type"] == "heading" and bj["level"] <= level and TERMINAL.match(bj["text"]):
                stop = j
                break
        heading_text = tidy(head["text"])
        sec_key, heading_rest = match_section(heading_text)
        body = blocks[idx + 1 : stop]
        if sec_key:
            heading_text = heading_rest
            body = [{"type": "heading", "level": level + 1, "text": SECTION_TITLES[sec_key], "page": head["page"]}] + body
        raw_title = id_pat.sub("", heading_text, count=1).strip(" :—–-")
        title = best_title(titles.get(num), raw_title)
        sections = parse_entry_body(body, level)
        entry_id = rep["id_format"].format(n=num)
        full_text = " ".join(b["text"] for b in body)
        desc = next((s for s in sections if s["key"] == "description"), None)
        first_para = ""
        if desc:
            first_para = next((p for p in desc["intro"] if isinstance(p, str)), "")
            if not first_para and desc["items"]:
                first_para = desc["items"][0].get("text", "")
        entries.append(
            {
                "id": entry_id,
                "num": int(num),
                "title": title,
                "summary": sentences(first_para, 320),
                "pages": [head["page"], blocks[stop - 1]["page"] if stop > idx + 1 else head["page"]],
                "xrefs": xrefs(full_text, self_id=None),
                "sections": sections,
            }
        )
    intro = extract_guide(rep, blocks, body=blocks[start : starts[0][0]])["chapters"] if starts else []
    intro = [c for c in intro if not re.search(r"at a glance|^owasp top 10 for llm applications$", c["title"], re.I)]
    return {"intro": intro, "entries": entries}


# ----------------------------------------------------------------------------- guides
def extract_guide(rep: dict, blocks: list[dict], body: list[dict] | None = None) -> dict:
    if body is None:
        start, end = content_region(blocks)
        body = blocks[start:end]
    headings = [b for b in body if b["type"] == "heading" and not BOILERPLATE.match(b["text"])]
    level_counts: dict[int, int] = {}
    for h in headings:
        level_counts[h["level"]] = level_counts.get(h["level"], 0) + 1
    chapter_level = min((lv for lv, c in level_counts.items() if c >= 2), default=2)

    chapters: list[dict] = []
    cur: dict | None = None
    sub: dict | None = None
    skipping = False

    def start_chapter(title: str, page: int) -> dict:
        ch = {"title": title, "page": page, "paras": [], "points": [], "sections": []}
        chapters.append(ch)
        return ch

    for b in body:
        text = tidy(b["text"])
        if not text:
            continue
        if b["type"] == "heading" and b["level"] <= chapter_level:
            if BOILERPLATE.match(text):
                skipping, cur, sub = True, None, None
                continue
            if cur is not None and not cur["paras"] and not cur["points"] and not cur["sections"] and cur["page"] == b["page"] \
                    and len(cur["title"]) + len(text) < 120:
                cur["title"] = f"{cur['title']} {text}"  # heading split over two lines
                continue
            skipping = False
            cur, sub = start_chapter(text, b["page"]), None
            continue
        if skipping:
            continue
        if cur is None:
            cur = start_chapter("Introduction", b["page"])
        if b["type"] == "heading":
            if BOILERPLATE.match(text) and b["level"] <= chapter_level + 1:
                sub = {"title": text, "paras": [], "points": [], "skip": True}
                continue
            if sub is not None and not sub["paras"] and not sub["points"] and b["level"] > chapter_level + 1 and not sub.get("skip"):
                sub["title"] = f"{sub['title']} — {text}" if len(sub["title"]) < 60 else sub["title"]
                continue
            if b["level"] > chapter_level + 1 and sub is not None and not sub.get("skip"):
                # deeper heading: keep as a labelled point of the current sub-section
                sub["points"].append({"label": text, "text": ""})
                continue
            sub = {"title": text, "paras": [], "points": []}
            cur["sections"].append(sub)
            continue
        target = sub if sub is not None else cur
        if target.get("skip"):
            continue
        is_point = b["type"] == "bullet" or bool(NUM_PREFIX.match(text))
        if is_point:
            label, rest = split_label(text)
            target["points"].append({"label": label, "text": rest} if label else {"text": rest})
        elif target["points"] and target["points"][-1].get("label") and not target["points"][-1].get("text"):
            target["points"][-1]["text"] = text
        else:
            target["paras"].append(text)

    out = []
    for ch in chapters:
        if not (ch["paras"] or ch["points"] or ch["sections"]):
            continue
        sections = []
        for s in ch["sections"]:
            if s.get("skip") or not (s["paras"] or s["points"]):
                continue
            sections.append(
                {
                    "title": s["title"],
                    "summary": sentences(" ".join(s["paras"][:2]), 520) if s["paras"] else "",
                    "points": _trim_points(s["points"], 14),
                }
            )
        out.append(
            {
                "title": ch["title"],
                "page": ch["page"],
                "summary": sentences(" ".join(ch["paras"][:3]), 900) if ch["paras"] else "",
                "points": _trim_points(ch["points"], 16),
                "sections": sections[:40],
            }
        )
    return {"chapters": out}


def _trim_points(points: list[dict], limit: int) -> list[dict]:
    out = []
    for p in points[:limit]:
        q = {}
        if p.get("label"):
            q["label"] = p["label"]
        if p.get("text"):
            q["text"] = sentences(p["text"], 420)
        if q:
            out.append(q)
    return out


# ----------------------------------------------------------------------------- tables
def _cell(text: str | None) -> str:
    """One table cell as a line: a hyphen at a wrapped line end joins the word."""
    text = re.sub(r"(\w)-\n(\w)", r"\1-\2", text or "")
    return tidy(text.replace("\n", " "))


def _cells(row: list) -> list[str]:
    return [c for c in (_cell(x) for x in row if x is not None) if c]


def extract_agentic_threats(pdf: Path) -> list[dict]:
    """T1..T17 threat taxonomy table from 'Agentic AI - Threats and Mitigations'."""
    threats: dict[str, dict] = {}
    with pdfplumber.open(str(pdf)) as doc:
        for page in doc.pages[10:30]:
            for table in page.extract_tables():
                for row in table:
                    cells = _cells(row)
                    if len(cells) >= 4 and re.fullmatch(r"T\d{1,2}", cells[0]):
                        threats[cells[0]] = {
                            "id": cells[0],
                            "name": re.sub(r"(\w)- (\w)", r"\1-\2", cells[1]),
                            "description": cells[2],
                            "mitigations": cells[3],
                        }
    return sorted(threats.values(), key=lambda t: int(t["id"][1:]))


def extract_agentic_navigator(blocks: list[dict]) -> list[dict]:
    """The 'Agentic Threat Decision Path' steps and the threats each step surfaces."""
    steps: list[dict] = []
    cur = None
    for b in blocks:
        if b["type"] != "heading":
            continue
        m = re.search(r"Step\s*(\d+)\s*:\s*(.+?\?)", b["text"])
        if m:
            cur = {"step": int(m.group(1)), "question": tidy(m.group(2)), "threats": []}
            steps.append(cur)
            continue
        if cur and b["level"] >= 4:
            t = tidy(re.sub(r"^[^\w]+", "", b["text"]))
            if re.search(r"threats?\b", t, re.I) and len(t.split()) <= 8 and not re.match(r"^T\d", t):
                cur.setdefault("category", t)
                continue
            if 2 <= len(t.split()) <= 9 and not t.endswith((".", ":")) and t not in cur["threats"]:
                cur["threats"].append(t)
        if b["level"] <= 2 and steps and not re.search(r"Step", b["text"]):
            if cur and cur["step"] >= 6:
                cur = None
    return steps


def extract_asi_mapping(pdf: Path) -> list[dict]:
    rows: list[dict] = []
    with pdfplumber.open(str(pdf)) as doc:
        for page in doc.pages[36:44]:
            for table in page.extract_tables():
                for row in table:
                    cells = _cells(row)
                    if not cells:
                        continue
                    m = re.match(r"ASI\s?(\d{2})\s*[–\-]\s*(.+)", cells[0])
                    if m and len(cells) >= 3:
                        rows.append(
                            {
                                "id": f"ASI{m.group(1)}",
                                "title": re.sub(r"(\w)- (\w)", r"\1-\2", m.group(2)),
                                "llm": cells[1] if len(cells) > 1 else "",
                                "threats": cells[2] if len(cells) > 2 else "",
                                "aivss": cells[3] if len(cells) > 3 else "",
                            }
                        )
                    elif rows and not re.match(r"ASI", cells[0]) and len(cells) <= 3 and "ASI ID" not in cells[0]:
                        # continuation row split over a page break
                        tail = rows[-1]
                        for key, val in zip(("llm", "threats", "aivss"), cells):
                            tail[key] = f"{tail[key]} {val}".strip()
    for r in rows:
        r["llm_ids"] = sorted({f"LLM{a}" for a in re.findall(r"LLM(\d{2})", r["llm"])})
        r["threat_ids"] = sorted({f"T{a}" for a in re.findall(r"\bT(\d{1,2})\b", r["threats"])}, key=lambda t: int(t[1:]))
    return rows


def extract_incidents(pdf: Path) -> list[dict]:
    incidents: list[dict] = []
    month = re.compile(r"^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? ?(\d{4})$")
    with pdfplumber.open(str(pdf)) as doc:
        for page in doc.pages[40:56]:
            for table in page.extract_tables():
                for row in table:
                    cells = [_cell(c) for c in row]
                    if len(cells) < 4 or not month.match(cells[0] or ""):
                        continue
                    mapping = cells[3]
                    links = cells[4] if len(cells) > 4 else ""
                    incidents.append(
                        {
                            "date": cells[0],
                            "name": re.sub(r"(\w)- (\w)", r"\1-\2", cells[1]),
                            "impact": cells[2],
                            "asi": sorted({f"ASI{a}" for a in re.findall(r"ASI\s?(\d{2})", mapping)}),
                            "sources": [s.strip() for s in links.split("•") if s.strip()],
                        }
                    )
    return incidents


def extract_checklists(guide: dict) -> list[dict]:
    """Chapters/sections that are checklists become explicit checklist groups."""
    groups = []
    for ch in guide["chapters"]:
        if re.search(r"checklist|minimum bar", ch["title"], re.I):
            if ch["sections"]:
                for s in ch["sections"]:
                    if s["points"]:
                        groups.append({"group": s["title"], "items": [p.get("text") or p.get("label") for p in s["points"]]})
            # numbered group headings rendered as paragraphs + bullets (MCP minimum bar)
            if ch["points"] and not ch["sections"]:
                groups.append({"group": ch["title"], "items": [p.get("text") or p.get("label") for p in ch["points"]]})
    return groups


# ----------------------------------------------------------------------------- main
def build_report(rep: dict, refresh: bool) -> dict:
    if rep.get("source") == "markdown":
        return build_markdown_report(rep)
    pdf = PDF_DIR / f"{rep['id']}.pdf"
    blocks = get_blocks(rep, refresh)
    with pdfplumber.open(str(pdf)) as doc:
        n_pages = len(doc.pages)
    meta = {k: rep[k] for k in ("id", "kind", "family", "title", "short", "version", "page", "pdf") if k in rep}
    meta["published"] = str(rep.get("published", ""))
    meta["pages"] = n_pages
    meta["words"] = sum(len(b["text"].split()) for b in blocks)
    meta["extracted"] = dt.date.today().isoformat()
    meta["license"] = "CC BY-SA 4.0"
    data: dict = {"meta": meta}

    if rep["kind"] == "top10":
        data.update(extract_top10(rep, blocks))
    else:
        data.update(extract_guide(rep, blocks))
        checklists = extract_checklists(data)
        if checklists:
            data["checklists"] = checklists

    if rep["id"] == "agentic-threats-mitigations":
        data["threats"] = extract_agentic_threats(pdf)
        data["navigator"] = extract_agentic_navigator(blocks)
    if rep["id"] == "agentic-top10-2026":
        data["mapping"] = extract_asi_mapping(pdf)
        data["incidents"] = extract_incidents(pdf)
    if rep["id"] == "mcp-secure-server-dev":
        data["checklists"] = extract_mcp_minimum_bar(blocks)
    return data


def source_path(rep: dict) -> Path:
    if rep.get("source") == "markdown":
        return REPO_DIR / rep["id"]
    return PDF_DIR / f"{rep['id']}.pdf"


# ----------------------------------------------------------------------------- Markdown projects
def _git(repo: Path, *args: str) -> str:
    try:
        out = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def _norm_title(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower().replace("&", "and"))


def _section_text(sections: list[dict]) -> str:
    parts = []
    for s in sections:
        for p in s["intro"] + s.get("outro", []):
            parts.append(p if isinstance(p, str) else " ".join(p["bullets"]))
        for it in s["items"]:
            parts += [it.get("title", ""), it.get("text", "")] + it.get("bullets", [])
    return " ".join(p for p in parts if p)


def _md_sections(text: str) -> dict[str, list[str]]:
    """'## Heading' -> lines, for a project's index page."""
    out: dict[str, list[str]] = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r"^#{1,3}\s+(.*?)\s*$", line)
        if m:
            cur = m.group(1).strip()
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return out


def extract_roadmap(lines: list[str]) -> list[dict]:
    phases: list[dict] = []
    for line in lines:
        m = re.match(r"^Phase\s+(\d+)\s*[–—-]\s*(.+?)\s*$", line.strip())
        if m:
            name = m.group(2)
            current = bool(re.search(r"we are here", name, re.I))
            name = re.sub(r"\s*[-–—]\s*we are here.*$", "", name, flags=re.I).strip()
            phases.append({"phase": int(m.group(1)), "name": name, "text": "", "current": current})
        elif phases and line.strip() and not line.startswith("#"):
            phases[-1]["text"] = f"{phases[-1]['text']} {line.strip()}".strip()
    for p in phases:
        p["text"] = md_source.plain(p["text"])
    return phases


def extract_control(path: Path, rep: dict, rel_path: str) -> dict:
    """A 'recommended control' page: summary and its risk-coverage table."""
    text = path.read_text(encoding="utf-8")
    m = md_source.FRONT_RE.match(text)
    front = (yaml.safe_load(m.group(1)) or {}) if m else {}
    secs = _md_sections(text[m.end():] if m else text)
    overview = secs.get("Overview", [])
    para = []
    for line in overview:
        if not line.strip():
            if para:
                break
            continue
        para.append(line)
    coverage, gaps = [], []
    cov_lines = secs.get("Risk Coverage", [])
    for row in md_source.parse_table(cov_lines):
        mm = re.search(r"MCP(\d{2})", row[0])
        if mm and len(row) >= 3:
            coverage.append({"id": f"MCP{mm.group(1)}:2025", "mitigation": md_source.plain(row[1]), "mechanism": md_source.plain(row[2])})
    for line in cov_lines:
        mm = re.match(r"^\s*[-*]\s*\*\*MCP(\d{2})\*\*:\s*(.+)$", line)
        if mm:
            note = md_source.plain(mm.group(2))
            note = re.split(r"\s[-–—]\s", note, maxsplit=1)[-1]
            gaps.append({"id": f"MCP{mm.group(1)}:2025", "note": note[:1].upper() + note[1:]})
    return {
        "title": re.sub(r"^Recommended Control:\s*", "", str(front.get("title", path.stem))),
        "summary": sentences(md_source.plain(" ".join(para)), 420),
        "source": f"{rep['repo']}/blob/{rep.get('branch', 'main')}/{quote(rel_path)}",
        "coverage": coverage,
        "not_addressed": gaps,
    }


def _markdown_meta(rep: dict, root: Path, entries: list[dict], list_version: str = "") -> dict:
    meta = {k: rep[k] for k in ("id", "kind", "family", "title", "short", "version", "page", "repo") if k in rep}
    meta.update({
        "published": str(rep.get("published", "")),
        "source": "markdown",
        "snapshot": _git(root, "log", "-1", "--format=%cs"),
        "commit": _git(root, "rev-parse", "--short", "HEAD"),
        "list_version": list_version or str(rep.get("version", "")),
        "words": sum(len(_section_text(e["sections"]).split()) for e in entries),
        "extracted": dt.date.today().isoformat(),
        "license": rep.get("license", "CC BY-SA 4.0"),
    })
    return meta


def build_ast_report(rep: dict) -> dict:
    """The OWASP Agentic Skills Top 10: one Markdown page per risk (astNN.md) plus an index table."""
    root = REPO_DIR / rep["id"]
    blob = f"{rep['repo']}/blob/{rep.get('branch', 'main')}/"
    index = (root / "index.md").read_text(encoding="utf-8")
    table = {}
    for row in md_source.parse_table(index.splitlines()):
        m = re.match(r"\[?(AST\d{2})\b", row[0])
        if m and len(row) >= 5:
            table[m.group(1)] = row
    entries = []
    for f in sorted(root.glob("ast[0-9][0-9].md")):
        text = f.read_text(encoding="utf-8")
        page = md_source.parse_page(f)
        m = re.match(r"\s*AST(\d{2})\s*[—–-]\s*(.+)", str(page["front"].get("title", "")))
        if not m:
            continue
        eid = f"AST{m.group(1)}"
        desc = next((s for s in page["sections"] if s["key"] == "description"), None)
        first = next((p for p in (desc["intro"] if desc else []) if isinstance(p, str)), "")
        sev = re.search(r"\*\*Severity\*\*:\s*([A-Za-z]+)", text)
        entry = {
            "id": eid,
            "num": int(m.group(1)),
            "title": m.group(2).strip(),
            "summary": sentences(first, 420),
            "severity": sev.group(1).capitalize() if sev else "",
            "source": blob + quote(f.relative_to(root).as_posix()),
            "xrefs": xrefs(_section_text(page["sections"]), eid),
            "sections": page["sections"],
        }
        row = table.get(eid)
        if row:
            entry["key_mitigation"] = md_source.plain(row[3])
            entry["evidence_short"] = md_source.plain(row[4])
        entries.append(entry)
    secs = _md_sections(index)
    about = [md_source.plain(p) for p in "\n".join(secs.get("Overview", [])).split("\n\n")
             if p.strip() and not p.lstrip().startswith(("|", "<", "-", "#", "!"))][:3]
    intro = [{"title": "About the Agentic Skills Top 10", "summary": " ".join(about), "sections": []}] if about else []
    return {"meta": _markdown_meta(rep, root, entries), "intro": intro, "entries": entries}


def build_markdown_report(rep: dict) -> dict:
    """A Top 10 published as Markdown pages in an OWASP project repository."""
    if rep.get("layout") == "ast":
        return build_ast_report(rep)
    root = REPO_DIR / rep["id"]
    src = root / rep.get("repo_dir", "")
    branch = rep.get("branch", "main")
    blob = f"{rep['repo']}/blob/{branch}/"
    index = (root / "index.md").read_text(encoding="utf-8") if (root / "index.md").exists() else ""
    tab = (root / "tab_top10.md").read_text(encoding="utf-8") if (root / "tab_top10.md").exists() else ""

    titles = {f"MCP{m.group(1)}:{m.group(2)}": m.group(3).strip()
              for m in re.finditer(r"^\*\s*MCP(\d{2}):(\d{4})\s*-\s*\[\s*([^\]]+?)\s*\]", index, re.M)}
    overview = {}
    for row in md_source.parse_table(index.splitlines()):
        m = re.match(r"MCP(\d{2})\b", row[0])
        if m and len(row) > 1:
            overview[f"MCP{m.group(1)}:2025"] = md_source.plain(row[1])
    tab_titles = {f"MCP{int(m.group(1)):02d}:{m.group(2)}": m.group(3).strip()
                  for m in re.finditer(r"^##\s*MCP0?(\d{1,2}):(\d{4})\s*[–—-]\s*\[([^\]]+)\]", tab, re.M)}

    entries = []
    for f in sorted(src.glob("MCP[0-9][0-9]-*.md")):
        page = md_source.parse_page(f)
        m = re.match(r"\s*MCP(\d{2}):(\d{4})\s*[-–—]\s*(.+)", str(page["front"].get("title", "")))
        if not m:
            continue
        eid = f"MCP{m.group(1)}:{m.group(2)}"
        title = titles.get(eid) or m.group(3).strip()
        desc = next((s for s in page["sections"] if s["key"] == "description"), None)
        first = next((p for p in (desc["intro"] if desc else []) if isinstance(p, str)), "")
        entry = {
            "id": eid,
            "num": int(m.group(1)),
            "title": title,
            "summary": overview[eid] if len(overview.get(eid, "")) >= 120 else sentences(first, 420),
            "source": blob + quote(f.relative_to(root).as_posix()),
            "xrefs": xrefs(_section_text(page["sections"]), eid),
            "sections": page["sections"],
        }
        other = tab_titles.get(eid)
        if other and _norm_title(other) != _norm_title(title):
            entry["also_listed_as"] = other
        entries.append(entry)

    secs = _md_sections(index)
    about = [md_source.plain(p) for p in "\n".join(secs.get("About the MCP Top 10", [])).split("\n\n") if p.strip()]
    roadmap = extract_roadmap(secs.get("Road Map", []) + secs.get("Next Phase", []))
    version = re.search(r"version\s*\[?v?([\d.]+)\]?", tab)
    controls = [extract_control(f, rep, f.relative_to(root).as_posix())
                for f in sorted((src / "recommended-controls").glob("*.md"))]

    words = sum(len(_section_text(e["sections"]).split()) for e in entries)
    meta = {k: rep[k] for k in ("id", "kind", "family", "title", "short", "version", "page", "repo") if k in rep}
    meta.update({
        "published": str(rep.get("published", "")),
        "source": "markdown",
        "snapshot": _git(root, "log", "-1", "--format=%cs"),
        "commit": _git(root, "rev-parse", "--short", "HEAD"),
        "list_version": version.group(1) if version else "",
        "words": words,
        "extracted": dt.date.today().isoformat(),
        "license": rep.get("license", "CC BY-SA 4.0"),
    })
    intro = []
    if about:
        intro.append({"title": "About the MCP Top 10", "summary": " ".join(about), "sections": []})
    return {"meta": meta, "intro": intro, "roadmap": roadmap, "entries": entries, "controls": controls}


def extract_mcp_minimum_bar(blocks: list[dict]) -> list[dict]:
    groups: list[dict] = []
    on = False
    for b in blocks:
        if b["type"] == "heading" and re.search(r"minimum bar", b["text"], re.I) and not PAGE_SUFFIX.search(b["text"]):
            on = True
            continue
        if on and b["type"] == "heading" and b["level"] <= 2:
            break
        if not on:
            continue
        text = tidy(b["text"])
        if b["type"] in ("para", "heading") and NUM_PREFIX.match(text):
            groups.append({"group": NUM_PREFIX.sub("", text), "items": []})
        elif b["type"] == "bullet" and groups:
            groups[-1]["items"].append(text)
    return groups


class _Dumper(yaml.SafeDumper):
    pass


def _str_presenter(dumper, value):
    style = "|" if "\n" in value else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", value, style=style)


_Dumper.add_representer(str, _str_presenter)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="*", help="report ids to extract")
    ap.add_argument("--refresh", action="store_true", help="ignore the block cache")
    args = ap.parse_args()
    DATA_DIR.mkdir(exist_ok=True)
    cat = load_catalog()
    reports = [r for r in cat["reports"] if not args.only or r["id"] in args.only]
    missing = [r["id"] for r in reports if not source_path(r).exists()]
    if missing:
        print("Missing sources (run scripts/fetch_reports.py first): " + ", ".join(missing), file=sys.stderr)
        return 1
    for rep in reports:
        data = build_report(rep, args.refresh)
        out = DATA_DIR / f"{rep['id']}.yml"
        publisher = rep.get("publisher", "OWASP GenAI Security Project")
        header = (
            f"# Extracted from \"{rep['title']}\" - {publisher}\n"
            f"# Source: {rep['page']}\n"
            "# License: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)\n"
            "# Generated by scripts/extract_data.py - do not edit by hand.\n"
        )
        out.write_text(header + yaml.dump(data, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
        n = len(data.get("entries", data.get("chapters", [])))
        print(f"{rep['id']:<32} {rep['kind']:<6} -> {n:>3} {'entries' if rep['kind'] == 'top10' else 'chapters'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
