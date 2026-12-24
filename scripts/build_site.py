"""Generate the MkDocs pages of the visual guide from data/*.yml.

    python scripts/build_site.py

Reads  : sources/catalog.yml, data/<report-id>.yml
Writes : docs/**.md (generated pages) and the `nav:` block of mkdocs.yml

Hand-written files (docs/assets/**, docs/about.md) are left alone.
"""

from __future__ import annotations

import collections
import html
import os
import re
import shutil
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DATA = ROOT / "data"
CATALOG = yaml.safe_load((ROOT / "sources" / "catalog.yml").read_text(encoding="utf-8"))
MKDOCS_YML = ROOT / "mkdocs.yml"
# "related" held the old related-projects page (now projects.md); listed so a rebuild removes it.
GENERATED_DIRS = ["llm", "agentic", "mcp", "data-security", "governance", "red-teaming", "related", "cloud"]
GENERATED_FILES = ["index.md", "landscape.md", "library.md", "cheatsheet.md", "crosswalk.md", "sdlc.md", "cheat-sheets.md", "projects.md", "monitoring.md"]

FAMILY_DIR = {
    "llm": "llm",
    "agentic": "agentic",
    "mcp": "mcp",
    "data": "data-security",
    "governance": "governance",
    "redteam": "red-teaming",
}
TOP10_DIR = {
    "llm-top10-2026": "llm/2026",
    "llm-top10-2025": "llm/2025",
    "llm-top10-2023": "llm/2023",
    "agentic-top10-2026": "agentic/top10",
    "data-security-risks-2026": "data-security/dsgai",
    "mcp-top10-2025": "mcp/top10",
    "agentic-skills-top10-2026": "agentic/skills",
}
LLM_REF_YEAR = {"llm-top10-2026": "2026", "llm-top10-2023": "2023"}  # default for unqualified "LLM0x"
SECTION_ICON = {
    "description": ":material-text-box-outline:",
    "types": ":material-shape-outline:",
    "examples": ":material-alert-outline:",
    "attacker": ":material-incognito:",
    "impact": ":material-flash-alert-outline:",
    "mitigations": ":material-shield-check-outline:",
    "scenarios": ":material-sword-cross:",
    "cves": ":material-bug-outline:",
    "references": ":material-book-open-variant:",
    "frameworks": ":material-sitemap-outline:",
    "checklist": ":material-clipboard-check-outline:",
    "detection": ":material-radar:",
    "remediation": ":material-fire-extinguisher:",
    "evidence": ":material-newspaper-variant-outline:",
}
TAB_LABEL = {
    "types": "Types",
    "examples": "Examples",
    "attacker": "Attacker",
    "impact": "Impact",
    "mitigations": "Mitigations",
    "scenarios": "Scenarios",
    "cves": "CVEs",
    "frameworks": "Frameworks",
    "references": "References",
    "checklist": "Am I vulnerable?",
    "detection": "Detection",
    "remediation": "Response",
    "evidence": "Evidence",
}
TAB_ORDER = ["types", "examples", "attacker", "impact", "evidence", "checklist", "mitigations", "detection", "remediation",
             "scenarios", "cves", "frameworks", "references"]
RELATION_STYLE = {
    "same": ("carried over", "-->"),
    "renamed": ("renamed", "-->"),
    "expanded": ("expanded", "==>"),
    "merged": ("folded into", "-.->"),
    "new": ("new", "-->"),
}

REPORTS = {r["id"]: r for r in CATALOG["reports"]}
# The guide is served under <site>/guide/; the interactive explorer sits at the site root.
_SITE_URL = re.search(r"^site_url:\s*(\S+)", MKDOCS_YML.read_text(encoding="utf-8"), re.M).group(1)
EXPLORER_URL = re.sub(r"guide/?$", "", _SITE_URL.rstrip("/") + "/")
FAMILIES = CATALOG["families"]


# ============================================================================ utilities
def load(rid: str) -> dict:
    return yaml.safe_load((DATA / f"{rid}.yml").read_text(encoding="utf-8"))


DATASETS = {rid: load(rid) for rid in REPORTS if (DATA / f"{rid}.yml").exists()}


def guide_path(rid: str) -> str:
    rep = REPORTS[rid]
    return f"{FAMILY_DIR[rep['family']]}/{rid}.md"


def report_path(rid: str) -> str:
    return f"{TOP10_DIR[rid]}/index.md" if rid in TOP10_DIR else guide_path(rid)


def entry_slug(entry: dict) -> str:
    return re.sub(r"[^a-z0-9]", "", entry["id"].split(":")[0].lower())


def entry_path(rid: str, entry: dict) -> str:
    return f"{TOP10_DIR[rid]}/{entry_slug(entry)}.md"


# global index: canonical id -> (title, path, report id)
INDEX: dict[str, tuple[str, str, str]] = {}
for _rid, _d in DATASETS.items():
    for _e in _d.get("entries", []):
        INDEX[_e["id"]] = (_e["title"], entry_path(_rid, _e), _rid)


def rel(src: str, dst: str) -> str:
    """Relative link from page ``src`` to page ``dst`` (both relative to docs/)."""
    if "#" in dst:
        dst, frag = dst.split("#", 1)
        return rel(src, dst) + "#" + frag
    return os.path.relpath(dst, os.path.dirname(src) or ".").replace(os.sep, "/")


URL_RE = re.compile(r"(https?://[^\s)\]>]+)")
ID_RE = re.compile(r"\b(?:LLM(\d{2})(?::(20\d\d))?|ASI\s?(\d{2})|DSGAI(\d{2})|MCP(\d{2})(?::2025)?|AST(\d{2}))\b")


def canonical(token: str, context: str | None) -> str | None:
    m = ID_RE.fullmatch(token)
    if not m:
        return None
    if m.group(1):
        year = m.group(2) or LLM_REF_YEAR.get(context or "", "2025")
        return f"LLM{m.group(1)}:{year}"
    if m.group(3):
        return f"ASI{m.group(3)}"
    if m.group(5):
        return f"MCP{m.group(5)}:2025"
    if m.group(6):
        return f"AST{m.group(6)}"
    return f"DSGAI{m.group(4)}"


def esc(text: str, heading: bool = False) -> str:
    """Escape Markdown/HTML-significant characters in extracted prose.

    Headings keep a leading "1." as-is: it cannot start a list there and a
    backslash would leak into the table of contents."""
    if text.count("`") % 2:
        text = text.replace("`", "\\`")
    parts = re.split(r"((?<!\\)`[^`]+`)", text)  # leave code spans as they are
    for i in range(0, len(parts), 2):
        part = parts[i].replace("<", "&lt;").replace(">", "&gt;")
        parts[i] = re.sub(r"([*_\[\]])", r"\\\1", part)
    text = "".join(parts)
    if not heading:
        text = re.sub(r"^(#+|\d+[.)]|[-+])(\s)", r"\\\1\2", text)
    return text


def fmt(text: str, page: str, context: str | None = None) -> str:
    """Escape prose, keep URLs intact and turn risk ids into links."""
    if not text:
        return ""
    out = []
    for i, part in enumerate(URL_RE.split(text)):
        if i % 2:  # URL
            out.append(f"<{part.rstrip('.,;')}>" + part[len(part.rstrip('.,;')):])
            continue
        part = esc(part)

        def link(m: re.Match) -> str:
            cid = canonical(m.group(0), context)
            if cid and cid in INDEX and INDEX[cid][1] != page:
                return f"[{m.group(0)}]({rel(page, INDEX[cid][1])} \"{INDEX[cid][0]}\")"
            return m.group(0)

        out.append(ID_RE.sub(link, part))
    return "".join(out)


def hesc(text: str) -> str:
    """Text for a raw HTML block (no Markdown processing there): HTML-escape, inline code as <code>."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(text, quote=False))


def mm(text: str, limit: int = 48) -> str:
    """Make text safe for a quoted Mermaid label."""
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) > limit:
        text = text[: limit - 1].rsplit(" ", 1)[0] + "…"
    return text.replace('"', "#quot;").replace("&", "and").replace("<", "").replace(">", "")


def indent(text: str, n: int = 4) -> str:
    pad = " " * n
    return "\n".join(pad + line if line.strip() else "" for line in text.splitlines())


def write(path: str, content: str) -> None:
    dest = DOCS / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content.rstrip() + "\n", encoding="utf-8")


def front(title: str, description: str = "", **extra) -> str:
    meta = {"title": title}
    if description:
        meta["description"] = re.sub(r"\s+", " ", description)[:300]
    meta.update(extra)
    return "---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000) + "---\n\n"


def fam_color(family: str) -> str:
    return FAMILIES[family]["color"]


def count_items(entry: dict, key: str) -> int:
    return sum(len(s["items"]) for s in entry["sections"] if s["key"] == key)


def is_markdown(rid: str) -> bool:
    return REPORTS[rid].get("source") == "markdown"


def source_note(rid: str, pages: list[int] | None = None, url: str | None = None) -> str:
    rep = REPORTS[rid]
    if is_markdown(rid):
        meta = DATASETS[rid]["meta"]
        src = url or rep["repo"]
        return (
            f'!!! quote "Source"\n'
            f"    Converted from **[{rep['title']}]({rep['page']})** "
            f"([Markdown source]({src}), snapshot {meta.get('snapshot', '')}) — OWASP Foundation, licensed "
            f"[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). "
            f"The project is {rep.get('status', 'still changing')}; consult the original for the current text.\n"
        )
    where = f", pages {pages[0]}–{pages[1]}" if pages and pages[0] != pages[1] else (f", page {pages[0]}" if pages else "")
    pdf = rep["pdf"] + (f"#page={pages[0]}" if pages else "")
    return (
        f'!!! quote "Source"\n'
        f"    Extracted from **[{rep['title']}]({rep['page']})**{where} "
        f"([PDF]({pdf})) — OWASP GenAI Security Project, licensed "
        f"[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). "
        f"Text was extracted automatically; consult the original for figures and tables.\n"
    )


def size_label(rid: str) -> str:
    meta = DATASETS[rid]["meta"]
    return f"{meta['pages']} pages" if meta.get("pages") else "web project"


def report_meta_row(rid: str) -> str:
    rep, meta = REPORTS[rid], DATASETS[rid]["meta"]
    fam = rep["family"]
    if is_markdown(rid):
        return (
            f'<div class="meta-row" style="--accent:{fam_color(fam)}">'
            f'<span class="pill">{FAMILIES[fam]["title"]}</span>'
            f'<span class="pill pill--ghost">v{rep["version"]}</span>'
            f'<span class="pill pill--ghost">Published {rep["published"]}</span>'
            f'<span class="pill pill--ghost">Snapshot {meta.get("snapshot", "")}</span>'
            f'<span class="pill pill--ghost">{meta["words"]:,} words</span>'
            f"</div>\n\n"
            f'[:material-open-in-new: Project page]({rep["page"]}){{ .md-button .md-button--primary }} '
            f'[:material-github: Source on GitHub]({rep["repo"]}){{ .md-button }}\n\n'
        )
    return (
        f'<div class="meta-row" style="--accent:{fam_color(fam)}">'
        f'<span class="pill">{FAMILIES[fam]["title"]}</span>'
        f'<span class="pill pill--ghost">v{rep["version"]}</span>'
        f'<span class="pill pill--ghost">Published {rep["published"]}</span>'
        f'<span class="pill pill--ghost">{meta["pages"]} pages</span>'
        f'<span class="pill pill--ghost">{meta["words"]:,} words</span>'
        f"</div>\n\n"
        f'[:material-file-pdf-box: Download PDF]({rep["pdf"]}){{ .md-button .md-button--primary }} '
        f'[:material-open-in-new: Report page]({rep["page"]}){{ .md-button }}\n\n'
    )


def clip(text: str, limit: int) -> str:
    """Shorten to whole sentences, or else whole words, within ``limit`` characters."""
    if len(text) <= limit:
        return text
    out = ""
    for sent in re.split(r"(?<=[.!?])\s+", text):
        if len(out) + len(sent) + 1 > limit:
            break
        out = f"{out} {sent}".strip()
    return out or text[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def bar(value: int, maximum: int, color: str) -> str:
    pct = 0 if not maximum else round(100 * value / maximum)
    return f'<span class="bar-num">{value}</span><span class="bar"><span style="width:{pct}%;background:{color}"></span></span>'


def css_timeline(items: list[tuple[str, str, str]]) -> str:
    """Vertical timeline. items = (date label, markdown body, accent colour)."""
    out = '<div class="timeline" markdown>\n'
    for date, body, color in items:
        out += (
            f'<div class="tl-item" style="--accent:{color}" markdown>\n'
            f'<div class="tl-date">{date}</div>\n'
            f'<div class="tl-body" markdown="span">{body}</div>\n</div>\n'
        )
    return out + "</div>\n\n"


# ============================================================================ top 10 pages
def render_item(item: dict, page: str, ctx: str, numbered: int | None = None, lead: str | None = None) -> str:
    title = item.get("title")
    text = item.get("text", "")
    if lead is None:
        lead = f"{numbered}. " if numbered is not None else "- "
    body = ""
    if item.get("url"):
        label = esc(title or item["url"])
        body = f"[{label}]({item['url']})" + (f" — {fmt(text, page, ctx)}" if text else "")
    elif title and text:
        body = f"**{fmt(title, page, ctx)}** — {fmt(text, page, ctx)}"
    elif title:
        body = f"**{fmt(title, page, ctx)}**"
    else:
        body = fmt(text, page, ctx)
    out = lead + body
    for b in item.get("bullets", []):
        out += "\n    - " + fmt(b, page, ctx)
    return out


def render_intro(intro: list, page: str, ctx: str) -> str:
    parts = []
    for p in intro:
        if isinstance(p, str):
            parts.append(fmt(p, page, ctx))
        else:
            parts.append("\n".join("- " + fmt(b, page, ctx) for b in p["bullets"]))
    return "\n\n".join(parts)


def render_section_body(sec: dict, page: str, ctx: str) -> str:
    out = []
    if sec["intro"]:
        out.append(render_intro(sec["intro"], page, ctx))
    items = sec["items"]
    if sec["key"] == "scenarios":
        for i, it in enumerate(items, 1):
            title = it.get("title") or f"Scenario #{i}"
            if not re.match(r"scenario", title, re.I):
                title = f"Scenario #{i}: {title}"
            text = fmt(it.get("text", ""), page, ctx)
            bullets = "\n".join("- " + fmt(b, page, ctx) for b in it.get("bullets", []))
            body = "\n\n".join(x for x in (text, bullets) if x)  # a list needs a blank line before it
            title_safe = title.replace('"', "'")
            out.append(f'??? example "{title_safe}"\n' + indent(body or "_(no description)_"))
    elif sec["key"] == "mitigations" and any(it.get("tier") for it in items):
        groups: dict[str, list] = collections.OrderedDict()
        for it in items:
            groups.setdefault(it.get("tier") or "General", []).append(it)
        for tier, its in groups.items():
            kind = {"Tier 1": "success", "Tier 2": "info", "Tier 3": "abstract"}.get(tier[:6], "tip")
            body = "\n".join(render_item(it, page, ctx, n) for n, it in enumerate(its, 1))
            out.append(f'!!! {kind} "{tier}"\n' + indent(body))
    elif sec["key"] in ("references", "frameworks", "cves"):
        out.append("\n".join(render_item(it, page, ctx) for it in items))
    elif sec["key"] == "checklist":
        out.append("\n".join(render_item(it, page, ctx, lead="- [ ] ") for it in items))
    else:
        out.append("\n".join(render_item(it, page, ctx, n) for n, it in enumerate(items, 1)))
    if sec.get("outro"):
        out.append(render_intro(sec["outro"], page, ctx))
    return "\n\n".join(o for o in out if o)


def related_chips(entry: dict, page: str, ctx: str) -> str:
    chips = []
    seen = set()
    for key in ("llm", "asi", "dsgai", "mcp", "ast"):
        for raw in entry.get("xrefs", {}).get(key, []):
            cid = canonical(raw, ctx)
            if not cid or cid == entry["id"] or cid in seen or cid not in INDEX:
                continue
            seen.add(cid)
            title, path, rid = INDEX[cid]
            fam = REPORTS[rid]["family"]
            chips.append(f'[{cid} · {esc(title)}]({rel(page, path)}){{ .chip .chip--{fam} }}')
    out = []
    if chips:
        out.append(" ".join(chips))
    atlas = entry.get("xrefs", {}).get("atlas", [])
    if atlas:
        out.append(
            ":material-map-marker-path: **MITRE ATLAS:** "
            + " ".join(f"[`{a}`](https://atlas.mitre.org/techniques/{a.replace('AML.', 'AML.')})" for a in atlas)
        )
    cves = entry.get("xrefs", {}).get("cve", [])
    if cves:
        out.append(":material-bug-outline: **CVEs:** " + " ".join(f"[`{c}`](https://nvd.nist.gov/vuln/detail/{c})" for c in cves))
    return "\n\n".join(out)


THREATS = {t["id"]: t["name"] for t in DATASETS.get("agentic-threats-mitigations", {}).get("threats", [])}


def ref_chip(cid: str, page: str) -> str:
    """Chip for a risk id or an agentic threat id (T1..T17)."""
    if re.fullmatch(r"T\d{1,2}", cid):
        name = THREATS.get(cid, cid)
        return f'[{cid} · {esc(name)}]({rel(page, "agentic/threat-taxonomy.md")}#{cid.lower()}){{ .chip .chip--agentic }}'
    if cid in INDEX:
        title, path, rid = INDEX[cid]
        return f'[{cid.split(":")[0] if cid.startswith("MCP") else cid} · {esc(title)}]({rel(page, path)}){{ .chip .chip--{REPORTS[rid]["family"]} }}'
    return f"`{cid}`"


def editorial_related(entry: dict, page: str) -> str:
    ids = CATALOG.get("mcp_related", {}).get(entry["id"], [])
    if not ids:
        return ""
    return (
        "**Closest entries in the other lists**\n\n"
        + " ".join(ref_chip(c, page) for c in ids)
        + "\n\n<small>:material-pencil-outline: Editorial mapping by this guide, not part of the OWASP source. "
        "See the [crosswalk](" + rel(page, "crosswalk.md") + ").</small>"
    )


def build_entry_page(rid: str, data: dict, idx: int) -> None:
    entries = data["entries"]
    e = entries[idx]
    page = entry_path(rid, e)
    rep = REPORTS[rid]
    fam = rep["family"]
    color = fam_color(fam)
    prev_e = entries[idx - 1] if idx > 0 else None
    next_e = entries[idx + 1] if idx + 1 < len(entries) else None

    stats = []
    for key, label in (("examples", "examples"), ("checklist", "checks"), ("mitigations", "mitigations"), ("scenarios", "scenarios"), ("cves", "CVEs")):
        n = count_items(e, key)
        if n:
            stats.append(f'<span class="stat"><b>{n}</b> {label}</span>')

    md = front(f"{e['id']} {e['title']}", e["summary"])
    md += f"# {e['id']} {esc(e['title'])}\n\n"
    md += (
        f'<div class="risk-hero" style="--accent:{color}">\n'
        f'<div class="risk-hero__rank">#{e["num"]}</div>\n'
        f'<div class="risk-hero__body">\n'
        f'<div class="risk-hero__list">{esc(rep["short"])}'
        + (f' · <span class="sev sev--{e["severity"].lower()}">{esc(e["severity"])}</span>' if e.get("severity") else "") + "</div>\n"
        f'<p>{hesc(e["summary"])}</p>\n'
        + (f'<p class="risk-hero__key"><b>Key mitigation:</b> {hesc(e["key_mitigation"])}</p>\n' if e.get("key_mitigation") else "") + ''
        f'<div class="risk-hero__stats">{"".join(stats)}</div>\n'
        f"</div>\n</div>\n\n"
    )
    if e.get("also_listed_as"):
        md += (
            f'!!! note "Also listed as “{esc(e["also_listed_as"])}”"\n'
            f"    The project's [Top10 tab]({rep['page']}) still shows this entry under its earlier name, "
            f"**{esc(e['also_listed_as'])}**. The entry page and the project index use the current name, "
            f"**{esc(e['title'])}**, which this guide follows.\n\n"
        )

    secs = {s["key"]: s for s in e["sections"]}
    desc = secs.get("description")
    if desc:
        md += "## :material-text-box-outline: Description\n\n" + render_section_body(desc, page, rid) + "\n\n"
    uniq = secs.get("unique")
    if uniq:
        md += f"## :material-star-four-points-outline: {esc(uniq['title'], heading=True)}\n\n" + render_section_body(uniq, page, rid) + "\n\n"

    tabs = [secs[k] for k in TAB_ORDER if k in secs]
    others = [s for s in e["sections"] if s["key"] not in TAB_ORDER and s["key"] not in ("description", "unique")]
    if tabs:
        md += "## :material-view-dashboard-outline: Breakdown\n\n"
        for s in tabs:
            n = len(s["items"])
            label = f'{SECTION_ICON.get(s["key"], "")} {TAB_LABEL.get(s["key"], s["title"])}' + (f" ({n})" if n else "")
            md += f'=== "{label}"\n\n' + indent(render_section_body(s, page, rid)) + "\n\n"
    for s in others:
        md += f"## {s['title']}\n\n" + render_section_body(s, page, rid) + "\n\n"

    md += entry_extras(e, page)
    chips = related_chips(e, page, rid)
    editorial = editorial_related(e, page)
    if chips or editorial:
        md += "## :material-link-variant: Related risks across OWASP lists\n\n"
        if chips:
            md += ("**Cited in the entry**\n\n" if editorial else "") + chips + "\n\n"
        if editorial:
            md += editorial + "\n\n"

    nav = []
    if prev_e:
        nav.append(f"[:material-arrow-left: {prev_e['id']} {esc(prev_e['title'])}]({rel(page, entry_path(rid, prev_e))}){{ .md-button }}")
    nav.append(f"[:material-view-grid-outline: All {esc(rep['short'])}](index.md){{ .md-button }}")
    if next_e:
        nav.append(f"[{next_e['id']} {esc(next_e['title'])} :material-arrow-right:]({rel(page, entry_path(rid, next_e))}){{ .md-button }}")
    md += '<div class="page-nav" markdown>\n' + " ".join(nav) + "\n</div>\n\n"
    md += source_note(rid, e.get("pages"), e.get("source"))
    write(page, md)


def top10_grid(rid: str, page: str, data: dict) -> str:
    fam = REPORTS[rid]["family"]
    out = ['<div class="grid cards risk-grid" markdown>\n']
    for e in data["entries"]:
        p = rel(page, entry_path(rid, e))
        out.append(
            f"-   <span class=\"rank\" style=\"--accent:{fam_color(fam)}\">{e['num']:02d}</span> "
            f"__[{esc(e['title'])}]({p})__\n\n"
            f"    <small class=\"risk-id\">{e['id']}</small>\n\n"
            f"    ---\n\n"
            f"    {esc(clip(e['summary'], 230))}\n"
        )
    out.append("</div>\n")
    return "\n".join(out)


def top10_matrix(rid: str, page: str, data: dict) -> str:
    color = fam_color(REPORTS[rid]["family"])
    keys = [k for k in ("examples", "checklist", "mitigations", "detection", "scenarios", "cves")
            if any(count_items(e, k) for e in data["entries"])]
    maxes = {k: max(count_items(e, k) for e in data["entries"]) for k in keys}
    labels = {"cves": "CVEs", "checklist": "Checks"}
    head = "| # | Risk | " + " | ".join(labels.get(k, k.title()) for k in keys) + " |\n"
    head += "|---|---|" + "---|" * len(keys) + "\n"
    rows = []
    for e in data["entries"]:
        cells = [bar(count_items(e, k), maxes[k], color) for k in keys]
        rows.append(f"| {e['num']} | [{e['id'].split(':')[0]} {esc(e['title'])}]({rel(page, entry_path(rid, e))}) | " + " | ".join(cells) + " |")
    return head + "\n".join(rows) + "\n"


def build_top10_index(rid: str) -> None:
    data = DATASETS[rid]
    rep = REPORTS[rid]
    page = f"{TOP10_DIR[rid]}/index.md"
    md = front(rep["title"], FAMILIES[rep["family"]]["blurb"])
    md += f"# {esc(rep['title'])}\n\n" + report_meta_row(rid)

    for ch in data.get("intro", [])[:4]:
        blocks = [(ch["title"], ch["summary"])] + [(s_["title"], s_["summary"]) for s_ in ch.get("sections", [])]
        for title, summary in blocks:
            if summary and not re.search(r"^(steve|ads|rock|john|keren|ron)\b", title, re.I):
                md += f'??? info "{title.replace(chr(34), chr(39))}"\n' + indent(fmt(summary, page, rid)) + "\n\n"

    if data.get("roadmap"):
        md += roadmap(data["roadmap"])
    renamed = [e for e in data["entries"] if e.get("also_listed_as")]
    if renamed:
        md += '!!! note "Naming differences between the project pages"\n'
        for e in renamed:
            md += (f"    - **{e['id'].split(':')[0]}** is **{esc(e['title'])}** on its entry page and the project index; "
                   f"the [Top10 tab]({rep['page']}) still calls it **{esc(e['also_listed_as'])}**.\n")
        md += "\n"

    md += "## :material-view-grid-outline: The list at a glance\n\n" + top10_grid(rid, page, data) + "\n"
    md += "## :material-chart-bar: Depth of guidance per risk\n\n"
    md += "Number of items the source gives for each risk (bars are relative to the largest value in the column).\n\n"
    md += top10_matrix(rid, page, data) + "\n"
    if rid == "mcp-top10-2025":
        md += mcp_zone_diagram(page, data) + mcp_controls(page, data)

    md += source_note(rid)
    write(page, md)
    for i in range(len(data["entries"])):
        build_entry_page(rid, data, i)


def roadmap(phases: list[dict]) -> str:
    cur = next((p["phase"] for p in phases if p.get("current")), 0)
    out = '## :material-progress-check: Project status\n\n<div class="roadmap">\n'
    for p in phases:
        state = "done" if p["phase"] < cur else ("current" if p["phase"] == cur else "todo")
        badge = '<em>we are here</em>' if state == "current" else ""
        out += (f'<div class="rm-step rm-step--{state}"><b>{p["phase"]}</b><strong>{esc(p["name"])}</strong>'
                f'<span>{esc(p["text"])}</span>{badge}</div>\n')
    return out + "</div>\n\n"


def mcp_zone_diagram(page: str, data: dict) -> str:
    zones = CATALOG.get("mcp_zones", [])
    if not zones:
        return ""
    titles = {e["id"]: e for e in data["entries"]}

    def zone(z: dict) -> str:
        risks = "\n".join(
            f'[**{cid.split(":")[0]}** {esc(titles[cid]["title"])}]({entry_slug(titles[cid])}.md){{ .zone__risk }}'
            for cid in z["ids"] if cid in titles
        )
        return f'<div class="zone" markdown>\n<div class="zone__title">{esc(z["zone"])}</div>\n\n{risks}\n\n</div>\n'

    md = "## :material-map-marker-radius-outline: Where each risk sits\n\n"
    md += ("Where in an MCP deployment each risk takes effect, following a request from the agent to the server. "
           "<small>(Editorial placement by this guide, not part of the OWASP source.)</small>\n\n")
    md += f'<div class="zone-map" style="--accent:{fam_color("mcp")}" markdown>\n'
    flow = [z for z in zones if z.get("lane", "flow") == "flow"]
    cross = [z for z in zones if z.get("lane") == "cross"]
    md += '<div class="zone-row zone-row--flow" markdown>\n' + "".join(zone(z) for z in flow) + "</div>\n"
    if cross:
        md += '<div class="zone-lane">across the whole deployment</div>\n'
        md += '<div class="zone-row zone-row--cross" markdown>\n' + "".join(zone(z) for z in cross) + "</div>\n"
    return md + "</div>\n\n"


def mcp_controls(page: str, data: dict) -> str:
    controls = data.get("controls", [])
    if not controls:
        return ""
    md = "## :material-shield-lock-outline: Recommended controls in the project repository\n\n"
    md += (
        "The project repository also holds community-contributed *recommended controls*. Each maps itself "
        "onto the Top 10; the matrix shows that self-reported coverage. They are not part of the ranked "
        "list, and each is tied to a specific open-source implementation.\n\n"
        '<span class="dot dot--strong"></span> addressed &nbsp; <span class="dot dot--gap"></span> stated as not addressed'
        " &nbsp; <small>(hover a dot for the mechanism)</small>\n\n"
    )
    head = "| Risk | " + " | ".join(f"[{esc(c['title'])}]({c['source']})" for c in controls) + " |\n"
    head += "|---|" + "---|" * len(controls) + "\n"
    rows = ""
    for e in data["entries"]:
        cells = []
        for c in controls:
            cov = next((x for x in c["coverage"] if x["id"] == e["id"]), None)
            gap = next((x for x in c["not_addressed"] if x["id"] == e["id"]), None)
            if cov:
                tip = html.escape(f"{cov['mechanism']}: {cov['mitigation']}", quote=True)
                cells.append(f'<span class="dot dot--strong" title="{tip}"></span>')
            elif gap:
                cells.append(f'<span class="dot dot--gap" title="{html.escape(gap["note"], quote=True)}"></span>')
            else:
                cells.append("")
        rows += f"| [{e['id'].split(':')[0]} {esc(e['title'])}]({rel(page, entry_path('mcp-top10-2025', e))}) | " + " | ".join(cells) + " |\n"
    md += head + rows + "\n"
    md += '<div class="grid cards" markdown>\n\n'
    for c in controls:
        n = len(c["coverage"])
        md += (f"-   :material-shield-check-outline:{{ .lg .middle }} __[{esc(c['title'])}]({c['source']})__\n\n"
               f"    ---\n\n    {esc(c['summary'])}\n\n    <small>Self-reported coverage: {n} of {len(data['entries'])} risks.</small>\n\n")
    return md + "</div>\n\n"


# ============================================================================ guide pages
def render_points(points: list[dict], page: str, ctx: str) -> str:
    lines = []
    for p in points:
        label, text = p.get("label"), p.get("text", "")
        if label and text:
            lines.append(f"- **{fmt(label, page, ctx)}** — {fmt(text, page, ctx)}")
        elif label:
            lines.append(f"- **{fmt(label, page, ctx)}**")
        else:
            lines.append(f"- {fmt(text, page, ctx)}")
    return "\n".join(lines)


def anchor(title: str) -> str:
    a = re.sub(r"[^\w\- ]", "", title.lower()).strip()
    return re.sub(r"[\s]+", "-", a)


def build_guide(rid: str) -> None:
    data = DATASETS[rid]
    rep = REPORTS[rid]
    page = guide_path(rid)
    chapters = data["chapters"]
    first = next((c["summary"] for c in chapters if c["summary"]), "")
    md = front(rep["title"], first)
    md += f"# {esc(rep['title'])}\n\n" + report_meta_row(rid)
    if first:
        md += f'!!! abstract "In one paragraph"\n{indent(fmt(first, page, rid))}\n\n'

    # chapter map
    md += "## :material-map-outline: Chapter map\n\n```mermaid\nflowchart LR\n"
    md += f'  R(["{mm(rep["short"], 34)}"])\n'
    for i, ch in enumerate(chapters):
        md += f'  R --> C{i}["{mm(ch["title"], 44)}"]\n'
    md += f"  style R fill:{fam_color(rep['family'])}22,stroke:{fam_color(rep['family'])},stroke-width:2px\n```\n\n"

    extras = build_guide_extras(rid, page)
    if extras:
        md += extras

    if data.get("checklists"):
        md += "## :material-clipboard-check-outline: Checklist\n\n"
        md += "Use these as a working checklist (ticks are not saved).\n\n"
        for g in data["checklists"]:
            md += f"### {esc(g['group'], heading=True)}\n\n" + "\n".join(f"- [ ] {fmt(i, page, rid)}" for i in g["items"] if i) + "\n\n"

    md += "## :material-book-open-page-variant-outline: Chapter digest\n\n"
    for ch in chapters:
        md += f"### {esc(ch['title'], heading=True)}\n\n"
        if ch["summary"]:
            md += fmt(ch["summary"], page, rid) + "\n\n"
        if ch["points"]:
            md += render_points(ch["points"], page, rid) + "\n\n"
        for s in ch["sections"]:
            body = ""
            if s["summary"]:
                body += fmt(s["summary"], page, rid) + "\n\n"
            if s["points"]:
                body += render_points(s["points"], page, rid) + "\n"
            if not body.strip():
                continue
            title = s["title"].replace('"', "'")
            md += f'??? note "{title}"\n' + indent(body) + "\n\n"
        md += f"<small>:material-file-document-outline: [Read this chapter in the PDF (p. {ch['page']})]({rep['pdf']}#page={ch['page']})</small>\n\n"
    md += source_note(rid)
    write(page, md)


def build_guide_extras(rid: str, page: str) -> str:
    data = DATASETS[rid]
    out = ""
    if rid == "agentic-threats-mitigations" and data.get("threats"):
        out += "## :material-shield-bug-outline: Agentic threat taxonomy (T1–T17)\n\n"
        out += f"See the [interactive taxonomy page]({rel(page, 'agentic/threat-taxonomy.md')}) for the decision path and mappings.\n\n"
        out += '<div class="grid cards" markdown>\n\n'
        for t in data["threats"]:
            out += f"-   **{t['id']} — {esc(t['name'])}**\n\n    ---\n\n    {esc(t['description'])}\n\n"
        out += "</div>\n\n"
    return out


# ============================================================================ special pages
def build_threat_taxonomy() -> None:
    data = DATASETS.get("agentic-threats-mitigations")
    asi = DATASETS.get("agentic-top10-2026")
    if not data or not data.get("threats"):
        return
    page = "agentic/threat-taxonomy.md"
    md = front("Agentic Threat Taxonomy (T1–T17)", "The 17 agentic AI threats, their mitigations and how they map to the Agentic Top 10.")
    md += "# :material-shield-bug-outline: Agentic Threat Taxonomy (T1–T17)\n\n"
    md += (
        f"The [Agentic AI – Threats and Mitigations]({rel(page, guide_path('agentic-threats-mitigations'))}) report "
        "defines a reference taxonomy of threats specific to autonomous agents. The Agentic Top 10 (ASI01–ASI10) "
        "was later built on top of it.\n\n"
    )
    nav = data.get("navigator") or []
    if nav:
        md += "## :material-sign-direction: Threat decision path\n\nWalk the questions top to bottom; each *yes* brings a group of threats into scope.\n\n"
        md += "```mermaid\nflowchart TD\n"
        for i, st in enumerate(nav):
            md += f'  S{i}{{"{mm("Step " + str(st["step"]) + ": " + st["question"], 70)}"}}\n'
            if st["threats"]:
                label = "<br/>".join(mm(t, 40) for t in st["threats"][:6])
                md += f'  S{i} -- yes --> T{i}["{label}"]\n'
                md += f"  style T{i} fill:#fff0f6,stroke:#d6336c\n"
            if i + 1 < len(nav):
                md += f"  S{i} -- next --> S{i + 1}\n"
        md += "```\n\n"
    md += "## :material-format-list-numbered: Threats and mitigations\n\n"
    for t in data["threats"]:
        md += f"### {t['id']} — {esc(t['name'])} {{ #{t['id'].lower()} }}\n\n"
        md += f"{esc(t['description'])}\n\n"
        md += f'!!! success "Mitigations"\n    {esc(t["mitigations"])}\n\n'
        if asi and asi.get("mapping"):
            hits = [m for m in asi["mapping"] if t["id"] in m.get("threat_ids", [])]
            if hits:
                md += "Mapped in the Agentic Top 10 to: " + " ".join(
                    f'[{m["id"]} · {esc(INDEX[m["id"]][0])}]({rel(page, INDEX[m["id"]][1])}){{ .chip .chip--agentic }}'
                    for m in hits if m["id"] in INDEX
                ) + "\n\n"
    md += source_note("agentic-threats-mitigations")
    write(page, md)


def build_incidents() -> None:
    asi = DATASETS.get("agentic-top10-2026")
    if not asi or not asi.get("incidents"):
        return
    inc = asi["incidents"]
    page = "agentic/incidents.md"
    md = front("Agentic Exploits & Incidents Tracker", "Real-world agentic AI exploits and incidents mapped to the OWASP Agentic Top 10.")
    md += "# :material-timeline-alert-outline: Agentic Exploits & Incidents\n\n"
    md += (
        f"{len(inc)} real-world exploits and incidents collected in Appendix D of the "
        f"[OWASP Top 10 for Agentic Applications 2026]({rel(page, 'agentic/top10/index.md')}), "
        "each mapped to the ASI risks it demonstrates.\n\n"
    )
    counts = collections.Counter(a for i in inc for a in i["asi"])
    mx = max(counts.values()) if counts else 1
    md += "## :material-chart-bar: Which risks show up most?\n\n| Risk | Incidents |\n|---|---|\n"
    for aid in sorted(counts, key=lambda a: (-counts[a], a)):
        title, path, _ = INDEX.get(aid, (aid, "", ""))
        link = f"[{aid} {esc(title)}]({rel(page, path)})" if path else aid
        md += f"| {link} | {bar(counts[aid], mx, fam_color('agentic'))} |\n"
    md += "\n## :material-timeline-outline: Timeline\n\n"
    items = []
    for i in inc:
        chips = " ".join(f"[{a}]({rel(page, INDEX[a][1])}){{ .chip .chip--agentic }}" for a in i["asi"] if a in INDEX)
        items.append((i["date"], f"**{esc(i['name'])}** — {esc(i['impact'])}<br>{chips}", fam_color("agentic")))
    md += css_timeline(items)
    md += "## :material-table: All incidents\n\n| Date | Exploit / incident | Impact | ASI mapping | Sources |\n|---|---|---|---|---|\n"
    for i in inc:
        maps = " ".join(f"[{a}]({rel(page, INDEX[a][1])})" for a in i["asi"] if a in INDEX)
        md += f"| {i['date']} | **{esc(i['name'])}** | {esc(i['impact']).replace('|', '/')} | {maps} | {esc(', '.join(i['sources']))} |\n"
    md += "\n" + source_note("agentic-top10-2026")
    write(page, md)


def matrix_table(rows: list[str], cols: list[str], cell, row_label, col_label) -> str:
    head = "| | " + " | ".join(col_label(c) for c in cols) + " |\n|---|" + "---|" * len(cols) + "\n"
    body = ""
    for r in rows:
        body += f"| {row_label(r)} | " + " | ".join(cell(r, c) for c in cols) + " |\n"
    return head + body


def build_crosswalk() -> None:
    page = "crosswalk.md"
    md = front("Crosswalk between the OWASP AI lists", "How the LLM, Agentic, MCP and Data Security risk lists reference each other.")
    md += "# :material-vector-intersection: Crosswalk between the lists\n\n"
    md += (
        "The OWASP GenAI lists are designed to be used together. The matrices below show where one list "
        "points at another — either through an explicit mapping table in a report, or because an entry's "
        "text cites the other risk by ID.\n\n"
        '<span class="dot dot--strong"></span> explicit mapping table &nbsp; '
        '<span class="dot"></span> cited in the entry text\n\n'
    )
    asi = DATASETS.get("agentic-top10-2026", {})
    llm25 = [f"LLM{n:02d}:2025" for n in range(1, 11)]
    asis = [f"ASI{n:02d}" for n in range(1, 11)]
    mapping = {m["id"]: m for m in asi.get("mapping", [])}
    asi_entries = {e["id"]: e for e in asi.get("entries", [])}

    def short(cid: str) -> str:
        return cid.split(":")[0]

    def link(cid: str) -> str:
        if cid in INDEX:
            return f'[{short(cid)}]({rel(page, INDEX[cid][1])} "{INDEX[cid][0]}")'
        return short(cid)

    def asi_llm(r: str, c: str) -> str:
        strong = short(c) in mapping.get(r, {}).get("llm_ids", [])
        e = asi_entries.get(r, {})
        cited = any(canonical(x, "agentic-top10-2026") == c for x in e.get("xrefs", {}).get("llm", []))
        return '<span class="dot dot--strong"></span>' if strong else ('<span class="dot"></span>' if cited else "")

    md += "## Agentic Top 10 ↔ LLM Top 10 (2025)\n\n"
    md += matrix_table(asis, llm25, asi_llm, link, link) + "\n"

    threats = [f"T{n}" for n in range(1, 18)]
    tdata = {t["id"]: t for t in DATASETS.get("agentic-threats-mitigations", {}).get("threats", [])}

    def asi_t(r: str, c: str) -> str:
        return '<span class="dot dot--strong"></span>' if c in mapping.get(r, {}).get("threat_ids", []) else ""

    def tlink(t: str) -> str:
        name = tdata.get(t, {}).get("name", t)
        return f'[{t}](agentic/threat-taxonomy.md#{t.lower()} "{name}")'

    if mapping:
        md += "## Agentic Top 10 ↔ Agentic threat taxonomy (T1–T17)\n\n"
        md += matrix_table(asis, threats, asi_t, link, tlink) + "\n"

    ds = DATASETS.get("data-security-risks-2026", {})
    dsg = [e["id"] for e in ds.get("entries", [])]
    ds_entries = {e["id"]: e for e in ds.get("entries", [])}

    def ds_cell(r: str, c: str) -> str:
        e = ds_entries.get(r, {})
        refs = {canonical(x, "data-security-risks-2026") for k in ("llm", "asi") for x in e.get("xrefs", {}).get(k, [])}
        return '<span class="dot"></span>' if c in refs else ""

    if dsg:
        md += "## Data Security risks (DSGAI) → LLM & Agentic Top 10\n\n"
        md += "Citations of LLM (2025) and ASI identifiers inside each DSGAI entry.\n\n"
        md += matrix_table(dsg, llm25 + asis, ds_cell, link, link) + "\n"

    mcp = DATASETS.get("mcp-top10-2025", {})
    mrel = CATALOG.get("mcp_related", {})
    if mcp.get("entries") and mrel:
        m_entries = {e["id"]: e for e in mcp["entries"]}
        mids = list(m_entries)

        def mark(r: str, cid: str, label: str) -> str:
            e = m_entries[r]
            cited = {canonical(x, "mcp-top10-2025") for k in ("llm", "asi", "dsgai") for x in e.get("xrefs", {}).get(k, [])}
            dot = '<span class="dot"></span>' if cid in cited else '<span class="dot dot--editorial"></span>'
            return f"{dot} {label}"

        def cell(r: str, kind: str) -> str:
            ids = list(dict.fromkeys(mrel.get(r, []) + [
                canonical(x, "mcp-top10-2025") for k in ("llm", "asi", "dsgai")
                for x in m_entries[r].get("xrefs", {}).get(k, [])]))
            if kind == "T":
                picked = [x for x in ids if re.fullmatch(r"T\d{1,2}", x)]
                return "<br>".join(mark(r, t, tlink(t)) for t in picked) or "—"
            picked = [x for x in ids if x and x.startswith(kind)]
            return "<br>".join(mark(r, x, link(x)) for x in picked) or "—"

        md += "## MCP Top 10 → the other lists\n\n"
        md += (
            "The MCP Top 10 entries seldom cite the other lists by ID, so most links here are this guide's own "
            "mapping to the closest entries.\n\n"
            '<span class="dot"></span> cited in the entry text &nbsp; '
            '<span class="dot dot--editorial"></span> editorial mapping (not from OWASP)\n\n'
        )
        md += "| MCP risk | LLM Top 10 (2025) | Agentic Top 10 | Agentic threats | Data security |\n|---|---|---|---|---|\n"
        for r in mids:
            md += (f"| {link(r)} {esc(m_entries[r]['title'])} | {cell(r, 'LLM')} | {cell(r, 'ASI')} | "
                   f"{cell(r, 'T')} | {cell(r, 'DSGAI')} |\n")
        md += "\n<small>Editorial mapping, kept in `sources/catalog.yml` (`mcp_related`).</small>\n\n"

    ast = DATASETS.get("agentic-skills-top10-2026", {})
    if ast.get("entries"):
        md += "## Agentic Skills Top 10 → other lists\n\n"
        md += "IDs each entry cites in its own *OWASP Mapping* section (unqualified LLM IDs are read as the 2025 edition), plus the OWASP severity.\n\n"
        md += "| Skills risk | Severity | Cites |\n|---|---|---|\n"
        for e in ast["entries"]:
            cited = []
            for k in ("llm", "asi", "mcp", "dsgai", "ast"):
                for raw in e.get("xrefs", {}).get(k, []):
                    cid = canonical(raw, "agentic-skills-top10-2026")
                    if cid and cid in INDEX and cid != e["id"] and cid not in cited:
                        cited.append(cid)
            md += f"| {link(e['id'])} {esc(e['title'])} | {esc(e.get('severity', ''))} | " + (", ".join(link(c) for c in cited) or "—") + " |\n"
        md += "\n"

    if mapping:
        md += "## Mapping table from the Agentic Top 10 (Appendix A)\n\n| ASI | LLM Top 10 (2025) | Agentic threats (T&M) | AIVSS core risk |\n|---|---|---|---|\n"
        for m in asi["mapping"]:
            md += f"| {link(m['id'])} {esc(m['title'])} | {esc(m['llm'])} | {esc(m['threats'])} | {esc(m['aivss'])} |\n"
        md += "\n" + source_note("agentic-top10-2026")
    write(page, md)


def build_llm_evolution() -> None:
    page = "llm/evolution.md"
    evo = CATALOG.get("llm_evolution", [])
    md = front("How the LLM Top 10 evolved (2023 → 2025 → 2026)", "Rank moves, renames and merges across three editions of the OWASP Top 10 for LLM Applications.")
    md += "# :material-transit-connection-variant: How the LLM Top 10 evolved\n\n"
    md += (
        "Three editions, side by side. Solid arrows carry an entry forward, thick arrows mark an entry whose "
        "scope was expanded, dotted arrows show a 2023 entry that was folded into a broader 2025 entry. "
        "Every link cites the report text that states it.\n\n"
    )
    years = ["2023", "2025", "2026"]
    md += "```mermaid\nflowchart LR\n"
    for y in years:
        md += f'  subgraph Y{y}["{y}"]\n    direction TB\n'
        for n in range(1, 11):
            cid = f"LLM{n:02d}:{y}"
            title = INDEX.get(cid, (cid,))[0]
            md += f'    {cid.replace(":", "_")}["{n:02d} {mm(title, 34)}"]\n'
        md += "  end\n"
    for link in evo:
        if not link.get("from"):
            continue
        arrow = RELATION_STYLE[link["relation"]][1]
        md += f"  {link['from'].replace(':', '_')} {arrow} {link['to'].replace(':', '_')}\n"
    new_nodes = [lk["to"].replace(":", "_") for lk in evo if lk["relation"] == "new"]
    for n in new_nodes:
        md += f"  style {n} fill:#ebfbee,stroke:#2f9e44\n"
    md += "```\n\n"

    md += "## Edition-to-edition changes\n\n| From | To | Change | Evidence |\n|---|---|---|---|\n"
    for lk in evo:
        frm = lk.get("from")
        frm_md = f"[{frm} {esc(INDEX[frm][0])}]({rel(page, INDEX[frm][1])})" if frm in INDEX else "—"
        to = lk["to"]
        to_md = f"[{to} {esc(INDEX[to][0])}]({rel(page, INDEX[to][1])})" if to in INDEX else to
        md += f"| {frm_md} | {to_md} | {RELATION_STYLE[lk['relation']][0]} | {esc(lk.get('note', 'same title'))} |\n"
    md += "\n## Rank by edition\n\n| Rank | 2023 (v1.1) | 2025 | 2026 |\n|---|---|---|---|\n"
    for n in range(1, 11):
        cells = []
        for y in years:
            cid = f"LLM{n:02d}:{y}"
            cells.append(f"[{esc(INDEX[cid][0])}]({rel(page, INDEX[cid][1])})" if cid in INDEX else "")
        md += f"| {n} | " + " | ".join(cells) + " |\n"
    write(page, md)


def build_cheatsheet() -> None:
    page = "cheatsheet.md"
    md = front("Cheat sheet: every OWASP AI Top 10 on one page", "All OWASP GenAI risk lists side by side.")
    md += "# :material-table-large: Cheat sheet — all the lists on one page\n\n"
    cols = [("llm-top10-2026", "LLM 2026"), ("llm-top10-2025", "LLM 2025"), ("agentic-top10-2026", "Agentic 2026"), ("llm-top10-2023", "LLM 2023")]
    md += "| # | " + " | ".join(c[1] for c in cols) + " |\n|---|" + "---|" * len(cols) + "\n"
    for n in range(1, 11):
        cells = []
        for rid, _ in cols:
            e = next((x for x in DATASETS[rid]["entries"] if x["num"] == n), None)
            cells.append(f"[{e['id'].split(':')[0]} {esc(e['title'])}]({rel(page, entry_path(rid, e))})" if e else "")
        md += f"| **{n}** | " + " | ".join(cells) + " |\n"
    ds = DATASETS.get("data-security-risks-2026")
    if ds:
        md += "\n## GenAI Data Security risks (DSGAI 2026)\n\n"
        md += '<div class="grid cards compact" markdown>\n\n'
        for e in ds["entries"]:
            md += f"-   [{e['id']} {esc(e['title'])}]({rel(page, entry_path('data-security-risks-2026', e))})\n"
        md += "\n</div>\n\n"
    ast = DATASETS.get("agentic-skills-top10-2026")
    if ast:
        md += "## OWASP Agentic Skills Top 10 (2026)\n\n"
        md += '<div class="grid cards compact" markdown>\n\n'
        for e in ast["entries"]:
            md += f"-   [{e['id']} {esc(e['title'])}]({rel(page, entry_path('agentic-skills-top10-2026', e))}) <small>{esc(e.get('severity', ''))}</small>\n"
        md += "\n</div>\n\n"
    mcp = DATASETS.get("mcp-top10-2025")
    if mcp:
        md += "## OWASP MCP Top 10 (2025, beta)\n\n"
        md += '<div class="grid cards compact" markdown>\n\n'
        for e in mcp["entries"]:
            md += f"-   [{e['id'].split(':')[0]} {esc(e['title'])}]({rel(page, entry_path('mcp-top10-2025', e))})\n"
        md += "\n</div>\n\n"
    ml = CATALOG.get("ml_top10")
    if ml:
        md += "## OWASP Machine Learning Security Top 10 (2023)\n\n| ID | Risk |\n|---|---|\n"
        for e in ml["entries"]:
            md += f"| {e['id']} | [{e['title']}]({e['url']}) |\n"
        md += f"\n<small>Source: [OWASP ML Security Top 10]({ml['source']}) (web project, not part of the PDF extraction).</small>\n"
    write(page, md)


def build_family_hub(fam: str) -> None:
    info = FAMILIES[fam]
    d = FAMILY_DIR[fam]
    page = f"{d}/index.md"
    reps = [r for r in CATALOG["reports"] if r["family"] == fam]
    md = front(info["title"], info["blurb"])
    md += f'# :{info["icon"].replace("/", "-")}: {info["title"]}\n\n'
    md += f'<p class="lead" style="--accent:{info["color"]}">{info["blurb"]}</p>\n\n'
    md += '<div class="grid cards" markdown>\n\n'
    for r in reps:
        kind = "Top 10 list" if r["kind"] == "top10" else "Guide"
        n = len(DATASETS[r["id"]].get("entries", [])) or len(DATASETS[r["id"]].get("chapters", []))
        unit = "risks" if r["kind"] == "top10" else "chapters"
        md += (
            f"-   :{info['icon'].replace('/', '-')}:{{ .lg .middle }} __[{esc(r['title'])}]({rel(page, report_path(r['id']))})__\n\n"
            f"    ---\n\n    {kind} · v{r['version']} · {r['published']} · {size_label(r['id'])} · {n} {unit}\n\n"
        )
        first = ""
        data = DATASETS[r["id"]]
        if data.get("entries"):
            first = ", ".join(e["id"].split(":")[0] for e in data["entries"][:3]) + " …"
        elif data.get("chapters"):
            first = next((c["summary"] for c in data["chapters"] if c["summary"]), "")
            first = esc(first[:180].rsplit(" ", 1)[0] + "…") if len(first) > 180 else esc(first)
        if first:
            md += f"    {first}\n\n"
    if fam == "governance" and CROSSWALK:
        md += (
            f"-   :material-clipboard-check-outline:{{ .lg .middle }} __[AI GRC programme]({rel(page, 'governance/grc.md')})__\n\n"
            "    ---\n\n    Ten steps from inventory to audit evidence, with the OWASP sources and tools for each.\n\n"
            f"-   :material-scale-balance:{{ .lg .middle }} __[Framework crosswalk]({rel(page, 'governance/frameworks.md')})__\n\n"
            "    ---\n\n    OWASP risks mapped to NIST AI RMF, ISO/IEC 42001, the EU AI Act, SOC 2 and 20 more frameworks.\n\n"
            f"-   :material-gavel:{{ .lg .middle }} __[Regulations]({rel(page, 'governance/regulations.md')})__\n\n"
            "    ---\n\n    What 22 laws, regulations and standards ask of agentic AI, by jurisdiction.\n\n"
            f"-   :material-stairs-up:{{ .lg .middle }} __[AI maturity assessment]({rel(page, 'governance/maturity.md')})__\n\n"
            "    ---\n\n    The OWASP AIMA worksheets: 24 practices in 8 domains, scored from level 1 to 3.\n\n"
            f"-   :material-table-alert:{{ .lg .middle }} __[AI risk register]({rel(page, 'governance/risk-register.md')})__\n\n"
            "    ---\n\n    How to rate, treat and report the risks of each AI system, linked to OWASP risks.\n\n"
        )
    if fam == "agentic":
        md += (
            f"-   :material-shield-bug-outline:{{ .lg .middle }} __[Threat taxonomy T1–T17]({rel(page, 'agentic/threat-taxonomy.md')})__\n\n"
            "    ---\n\n    The 17 agentic threats with a decision path and ASI mapping.\n\n"
            f"-   :material-timeline-alert-outline:{{ .lg .middle }} __[Exploits & incidents]({rel(page, 'agentic/incidents.md')})__\n\n"
            "    ---\n\n    Real-world agentic incidents mapped to ASI risks, as a timeline.\n\n"
            + (f"-   :material-gauge:{{ .lg .middle }} __[AIVSS scoring]({rel(page, 'agentic/aivss.md')})__\n\n"
               "    ---\n\n    Rate agentic vulnerabilities with OWASP AIVSS v1.0: CVSS v4.0 plus five agentic metrics.\n\n" if AIVSS else "")
        )
    if fam == "llm":
        md += (
            f"-   :material-transit-connection-variant:{{ .lg .middle }} __[Evolution 2023 → 2026]({rel(page, 'llm/evolution.md')})__\n\n"
            "    ---\n\n    How entries were renamed, merged, expanded and re-ranked.\n\n"
        )
    md += "</div>\n\n"
    md += FAMILY_DIAGRAMS.get(fam, "")
    write(page, md)


FAMILY_DIAGRAMS = {
    "mcp": (
        "## Where MCP risk lives\n\n```mermaid\nflowchart LR\n"
        '  U(["User"]) --> H["MCP host / client<br/>(IDE, assistant, agent)"]\n'
        '  H -- "JSON-RPC (STDIO or Streamable HTTP)" --> S["MCP server"]\n'
        '  S --> T["Tools"] & R["Resources"] & P["Prompts"]\n'
        '  T --> X[("Downstream APIs,<br/>data and systems")]\n'
        '  subgraph build ["You build it: Secure MCP Server Development"]\n    S\n    T\n    R\n    P\n  end\n'
        '  subgraph use ["You connect to it: Using Third-Party MCP Servers"]\n    H\n  end\n'
        "  style build fill:#e6fcf5,stroke:#0ca678\n  style use fill:#fff9db,stroke:#f08c00\n```\n"
    ),
    "data": (
        "## Data security across the GenAI pipeline\n\n```mermaid\nflowchart LR\n"
        '  A["Collection and<br/>classification"] --> B["Training and<br/>fine-tuning"] --> C["RAG, vector stores<br/>and memory"] --> D["Inference,<br/>prompts and outputs"] --> E["Agents, tools<br/>and telemetry"]\n'
        '  A -.- G["Governance, lifecycle<br/>and compliance"]\n  E -.- G\n'
        "```\n"
    ),
}


def build_home() -> None:
    page = "index.md"
    total_pages = sum(d["meta"].get("pages", 0) for d in DATASETS.values())
    total_words = sum(d["meta"]["words"] for d in DATASETS.values())
    n_risks = sum(len(d.get("entries", [])) for d in DATASETS.values())
    n_mit = sum(count_items(e, "mitigations") for d in DATASETS.values() for e in d.get("entries", []))
    n_scen = sum(count_items(e, "scenarios") for d in DATASETS.values() for e in d.get("entries", []))
    md = front("OWASP AI Security — Visual Guide", "A visual, searchable guide to every OWASP GenAI Security Project report: LLM Top 10, Agentic Top 10, MCP, AI data security, governance and red teaming.")
    md += (
        '<div class="hero" markdown>\n\n'
        "# OWASP AI Security, visualised\n\n"
        "Every OWASP GenAI Security Project report — **LLM Top 10, Agentic AI, MCP, AI Data Security, "
        "Governance and Red Teaming** — extracted from the official PDF reports and the OWASP MCP Top 10 "
        "project into one navigable, searchable guide.\n\n"
        f"[:material-view-dashboard-variant-outline: Open the interactive explorer]({EXPLORER_URL}){{ .md-button .md-button--primary }} "
        "[:material-rocket-launch: LLM Top 10 2026](llm/2026/index.md){ .md-button } "
        "[:material-robot-outline: Agentic Top 10](agentic/top10/index.md){ .md-button } "
        "[:material-table-large: Cheat sheet](cheatsheet.md){ .md-button }\n\n"
        "</div>\n\n"
    )
    md += '<div class="stat-grid">\n'
    for value, label in ((len(DATASETS), "sources extracted"), (f"{total_pages:,}", "PDF pages processed"), (n_risks, "ranked risks"), (n_mit, "mitigations"), (n_scen, "attack scenarios"), (f"{total_words // 1000}k", "words of guidance")):
        md += f'<div class="stat-tile"><b>{value}</b><span>{label}</span></div>\n'
    md += "</div>\n\n"

    md += "## :material-compass-outline: Find the right guidance\n\n"
    md += "```mermaid\nflowchart LR\n"
    md += '  Q{{"What are you<br/>securing?"}}\n'
    choices = (
        ("L", "llm", "An app that calls an LLM", "LLM Top 10 2026", "llm/2026/"),
        ("A", "agentic", "An agent with tools and memory", "Agentic Top 10 2026", "agentic/top10/"),
        ("M", "mcp", "Tools exposed over MCP", "MCP Top 10 and MCP guides", "mcp/top10/"),
        ("D", "data", "Training data, RAG, memory, logs", "Data Security Risks 2026", "data-security/dsgai/"),
        ("G", "governance", "An AI programme or policy", "Governance checklist and IR guide", "governance/"),
        ("R", "redteam", "Proving it holds up", "Red teaming guide and manual", "red-teaming/"),
    )
    for node, fam, q, target, href in choices:
        md += f'  Q -->|"{q}"| {node}["{target}"]\n'
        md += f'  click {node} "{href}" "{target}"\n'
        md += f"  style {node} fill:{fam_color(fam)}22,stroke:{fam_color(fam)},stroke-width:2px\n"
    md += "```\n\n"

    md += "## :material-view-grid-plus-outline: Explore by area\n\n" + '<div class="grid cards" markdown>\n\n'
    for fam, info in FAMILIES.items():
        reps = [r for r in CATALOG["reports"] if r["family"] == fam]
        md += (
            f"-   :{info['icon'].replace('/', '-')}:{{ .lg .middle style=\"color:{info['color']}\" }} __[{info['title']}]({FAMILY_DIR[fam]}/index.md)__\n\n"
            f"    ---\n\n    {info['blurb']}\n\n"
            + "".join(f"    - [{esc(r['short'])}]({report_path(r['id'])})\n" for r in reps)
            + "\n"
        )
    md += (
        "-   :material-cloud-lock-outline:{ .lg .middle } __[Azure and AWS](cloud/index.md)__\n\n"
        "    ---\n\n    The OWASP LLM, Agentic and MCP risks mapped to Azure and AWS services, from the vendors' own guidance.\n\n"
        "-   :material-sign-direction:{ .lg .middle } __[SDLC wayfinder](sdlc.md)__\n\n"
        "    ---\n\n    OWASP projects for each stage of the SDLC, with the AI security resources beside them.\n\n"
        "-   :material-file-document-check-outline:{ .lg .middle } __[OWASP Cheat Sheets for AI](cheat-sheets.md)__\n\n"
        "    ---\n\n    AI agent, prompt injection, MCP and RAG cheat sheets, and the sheets behind each control family.\n\n"
        "-   :material-radar:{ .lg .middle } __[AI security monitoring](monitoring.md)__\n\n"
        "    ---\n\n    OWASP-mapped detections for LLM and agent telemetry, tested against an attack range, with a console and CLI.\n\n"
        "-   :material-puzzle-outline:{ .lg .middle } __[OWASP AI projects](projects.md)__\n\n"
        "    ---\n\n    Every OWASP project about AI: Top 10 lists, standards, guides, tools and training labs, and the GenAI initiatives.\n\n"
        "</div>\n\n"
    )

    md += "## :material-calendar-clock: Publication timeline\n\n"
    items = []
    for r in sorted(CATALOG["reports"], key=lambda r: str(r["published"]), reverse=True):
        fam = r["family"]
        items.append((str(r["published"])[:7], f"[{esc(r['title'])}]({report_path(r['id'])}) <small>{FAMILIES[fam]['title']}</small>", fam_color(fam)))
    md += css_timeline(items)
    md += (
        '!!! info "About this guide"\n'
        "    This site is generated from the official PDF reports and project pages by an open extraction pipeline "
        "([how it works](about.md)). It is an unofficial companion — always refer to the "
        "[OWASP GenAI Security Project](https://genai.owasp.org/) for the authoritative text. "
        "All extracted content is © OWASP Foundation contributors, licensed CC BY-SA 4.0.\n"
    )
    write(page, md)


def build_landscape() -> None:
    page = "landscape.md"
    md = front("The OWASP GenAI landscape", "How the OWASP GenAI Security Project reports relate to each other.")
    md += "# :material-earth: The OWASP GenAI landscape\n\n"
    md += "All reports covered by this guide, grouped by area. Click a box to open it.\n\n"
    fams = list(FAMILIES.items())
    for row in (fams[:3], fams[3:]):
        md += "```mermaid\nflowchart TB\n"
        for fam, info in row:
            md += f'  subgraph G_{fam}["{mm(info["title"], 30)}"]\n    direction TB\n'
            ids = []
            for r in [r for r in CATALOG["reports"] if r["family"] == fam]:
                nid = "R_" + r["id"].replace("-", "_")
                ids.append(nid)
                md += f'    {nid}("{mm(r["short"], 30)}")\n'
            if len(ids) > 1:
                md += "    " + " ~~~ ".join(ids) + "\n"
            md += "  end\n"
            md += f"  style G_{fam} fill:{info['color']}12,stroke:{info['color']},stroke-width:2px\n"
            for nid, r in zip(ids, [r for r in CATALOG["reports"] if r["family"] == fam]):
                md += f'  click {nid} "../{report_path(r["id"]).replace("index.md", "").replace(".md", "/")}"\n'
                md += f"  style {nid} fill:#ffffff,stroke:{info['color']}\n"
        md += "```\n\n"
    md += "## How the lists build on each other\n\n```mermaid\nflowchart LR\n"
    md += '  LLM["LLM Top 10<br/>model as a component"] --> AG["Agentic Top 10<br/>model as an actor"]\n'
    md += '  TM["Agentic Threats and Mitigations<br/>T1 to T17"] --> AG\n'
    md += '  AG --> SA["Securing Agentic Apps"]\n  AG --> MCP["MCP Top 10<br/>and MCP guides"]\n'
    md += '  LLM --> DS["Data Security Risks<br/>DSGAI01 to 21"]\n  AG --> DS\n  DS --> BP["Data Security<br/>Best Practices v2"]\n'
    md += '  LLM & AG --> RT["Red Teaming<br/>guide and manual"]\n  LLM & AG --> IR["Incident Response"]\n'
    md += '  GOV["Governance checklist"] --> LLM\n'
    md += "```\n\n"
    md += (
        '!!! tip "Rule of thumb from the 2026 LLM report"\n'
        "    The LLM Top 10 owns the risk while the model is a *component* in your application. "
        "Once the model becomes an *actor* — with tools, memory and downstream consequences — "
        "pair it with the Agentic Top 10.\n\n"
    )
    md += f"See the [crosswalk matrices](crosswalk.md) for entry-level mappings.\n"
    write(page, md)


def build_library() -> None:
    page = "library.md"
    md = front("Report library", "Every OWASP report processed for this guide, with links to the originals.")
    md += "# :material-bookshelf: Report library\n\n"
    md += "| Report | Area | Type | Version | Published | Pages | Original |\n|---|---|---|---|---|---|---|\n"
    for r in sorted(CATALOG["reports"], key=lambda r: str(r["published"]), reverse=True):
        meta = DATASETS[r["id"]]["meta"]
        original = (f"[:material-github: source]({r['repo']}) · [page]({r['page']})" if is_markdown(r["id"])
                    else f"[:material-file-pdf-box: PDF]({r['pdf']}) · [page]({r['page']})")
        md += (
            f"| [{esc(r['title'])}]({report_path(r['id'])}) | {FAMILIES[r['family']]['title']} | "
            f"{'Top 10' if r['kind'] == 'top10' else 'Guide'} | {r['version']} | {r['published']} | {meta.get('pages') or '—'} | "
            f"{original} |\n"
        )
    md += ("\nAll sources © OWASP Foundation contributors, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). "
           "The MCP Top 10 is published as Markdown pages on GitHub rather than as a PDF, so it has no page count.\n")
    write(page, md)


def build_projects() -> None:
    """All OWASP projects about AI (data/projects.yml), grouped, plus the GenAI Security Project's initiatives."""
    data, cfg = _yaml(DATA / "projects.yml"), _yaml(ROOT / "sources" / "projects.yml")
    if not data:
        return
    page = "projects.md"
    items = data["projects"]
    by_slug = {p["slug"]: p for p in items}
    genai = data["genai"]
    inits = {i["term"]: i for i in genai["initiatives"]}
    tiers, topics, focus = cfg["tiers"], cfg["topics"], cfg["focus"]

    def tier(p: dict) -> str:
        return f'<span class="tier tier--{p["tier"]}" title="OWASP project tier: {html.escape(tiers[p["tier"]]["desc"])}">{tiers[p["tier"]]["name"]}</span>'

    def reports(ids: list[str]) -> str:
        reps = {r["id"]: r for r in CATALOG["reports"]}
        return " · ".join(f"[{esc(reps[i]['short'])}]({rel(page, report_path(i))})" for i in ids if i in reps)

    def pick(ref: str) -> str:
        if ref.startswith("genai:"):
            i = inits[ref[6:]]
            return f"[{esc(i['name'])}]({i['url']}) <small>(GenAI initiative)</small>"
        p = by_slug[ref]
        return f"[{esc(p['name'])}](#{ref})"

    n_core = sum(1 for p in items if p["focus"] == "core")
    md = front("OWASP AI projects",
               f"All {len(items)} OWASP projects about AI security: Top 10 lists, standards, guides, tools and training labs, "
               "plus the OWASP GenAI Security Project's initiatives and resources.")
    md += "# :material-puzzle-outline: OWASP AI projects\n\n"
    md += (f'<p class="lead">Every project in the <a href="{data["registry"]["index"]}">OWASP project registry</a> that is about AI: '
           f"{len(items)} of its {data['registry_total']} projects, from flagship programmes to new incubator tools. "
           "The OWASP GenAI Security Project, which publishes most of the reports in this guide, has its initiatives and resources listed below.</p>\n\n")
    md += f"[:material-view-dashboard-variant-outline: Filter and search them in the explorer]({EXPLORER_URL}projects.html){{ .md-button .md-button--primary }}\n\n"
    tiles = [(len(items), "OWASP AI projects"), (n_core, "about securing AI")]
    tiles += [(sum(1 for p in items if p["tier"] == t), tiers[t]["name"]) for t in ("flagship", "production", "lab", "incubator")]
    tiles += [(len(genai["initiatives"]), "GenAI initiatives"), (len(genai["resources"]), "GenAI resources")]
    md += '<div class="stat-grid">\n' + "".join(f"<div class=\"stat-tile\"><b>{n}</b><span>{esc(t)}</span></div>\n" for n, t in tiles) + "</div>\n\n"

    md += "## Where to start\n\n| If you are working on | Start with |\n|---|---|\n"
    for row in cfg.get("start", []):
        md += f"| {esc(row['need'])} | " + " · ".join(pick(x) for x in row["picks"]) + " |\n"
    md += "\n<small>Editorial picks for this guide.</small>\n\n"

    md += "## Projects by type\n\n"
    for g in cfg["groups"]:
        mine = [p for p in items if p["group"] == g["id"]]
        if not mine:
            continue
        order = list(tiers)
        mine.sort(key=lambda p: (order.index(p["tier"]), not p["featured"], p["name"].lower()))
        md += f"### {esc(g['name'])} ({len(mine)})\n\n{esc(g['desc'])}\n\n" + '<div class="grid cards" markdown>\n\n'
        for p in mine:
            md += f'-   <span id="{p["slug"]}"></span>__[{esc(p["name"])}]({p["url"]})__ {tier(p)}\n\n    ---\n\n'
            if p["desc_src"] == "none":
                md += f"    *{esc(p['desc'])}*\n\n"
            else:
                md += f"    {esc(p['desc'])}"
                if p["desc_src"] == "editorial":
                    md += (' <span class="tag tag--ed" title="owasp.org has no description for this project; '
                           'summarised for this guide from its README or website">editorial summary</span>')
                md += "\n\n"
            links = [f"[:material-github: GitHub]({p['github']})"] if p["github"] else []
            links += [f"[:material-web: Website]({p['website']})"] if p["website"] else []
            links += [f"[:material-book-open-variant: Docs]({p['docs']})"] if p["docs"] and p["docs"] not in (p["github"], p["website"]) else []
            if links:
                md += "    " + " · ".join(links) + "\n\n"
            inside = reports(p["reports"])
            if p.get("guide"):
                gp = p["guide"]
                target = gp["page"] + (f"#{gp['anchor']}" if gp.get("anchor") else "")
                inside = " · ".join(x for x in [inside, f"[{esc(gp['label'])}]({rel(page, target)})"] if x)
            if inside:
                md += f"    **In this guide:** {inside}\n\n"
            tags = [topics[t] for t in p["topics"]] + [focus[p["focus"]]["name"]]
            md += f"    <small>{esc(' · '.join(tags))}</small>\n\n"
        md += "</div>\n\n"

    md += "## OWASP GenAI Security Project\n\n"
    md += (f"The [GenAI Security Project]({cfg['genai']['site']}) is an OWASP flagship that organises its work in initiatives. "
           f"Each resource on [its site]({cfg['genai']['resources_page']}) is tagged with the initiative that produced it; "
           "the counts below are English resources only.\n\n")
    md += '<div class="grid cards" markdown>\n\n'
    for i in genai["initiatives"]:
        md += f"-   __[{esc(i['name'])}]({i['url']})__\n\n    ---\n\n    {esc(i['blurb'])}\n\n"
        md += f"    {i['resources']} resource{'s' if i['resources'] != 1 else ''}"
        md += (f" · **In this guide:** {reports(i['reports'])}\n\n" if i["reports"] else "\n\n")
    md += "</div>\n\n<small>Initiative descriptions are editorial; resources and their initiative tags come from genai.owasp.org.</small>\n\n"

    md += "### All GenAI Security Project resources\n\n"
    md += "| Published | Resource | Type | Initiative | In this guide |\n|---|---|---|---|---|\n"
    for r in genai["resources"]:
        ini = ", ".join(esc(inits[t]["name"]) for t in r["initiatives"] if t in inits) or "Project-wide"
        here = f"[Guide page]({rel(page, report_path(r['report']))})" if r["report"] else ""
        md += f"| {r['date']} | [{esc(r['title'])}]({r['url']}) | {r['type']} | {ini} | {here} |\n"
    if genai["translations"]:
        md += f"\nPlus {genai['translations']} translations of these resources, listed on the GenAI Security Project site.\n"
    md += "\n"

    ml = CATALOG.get("ml_top10")
    if ml:
        md += "## Machine Learning Security Top 10 (2023)\n\n"
        md += ("The ML Security Top 10 is published as web pages rather than a report, so this guide links to it rather than extracting it. "
               "The explorer's catalog lists the entries alongside the other risk lists.\n\n")
        md += '<div class="grid cards compact" markdown>\n\n'
        for e in ml["entries"]:
            md += f"-   **{e['id'].split(':')[0]}** [{esc(e['title'])}]({e['url']})\n"
        md += "\n</div>\n\n"

    md += ("<small>Project names, tiers, descriptions and links come from the OWASP project registry and genai.owasp.org "
           f"(© OWASP Foundation contributors, CC BY-SA 4.0), retrieved {data['extracted']}. Which projects count as AI-related, the "
           "grouping, topics and summaries marked *editorial* are this guide's, kept in `sources/projects.yml`.</small>\n")
    write(page, md)


# ============================================================================ cheat sheets, cloud, SDLC
def _yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8")) if path.exists() else {}


CHEATS = _yaml(DATA / "cheatsheets.yml").get("sheets", [])
CLOUD = _yaml(DATA / "cloud.yml")
CLOUD_CFG = _yaml(ROOT / "sources" / "cloud.yml")
EXPLORER_MODEL = _yaml(ROOT / "sources" / "explorer.yml")
WAYFINDER = _yaml(ROOT / "sources" / "wayfinder.yml")
SERVICES = {
    "azure": {**{k: v for k, v in CLOUD.get("azure", {}).get("mcp", {}).get("services", {}).items()}, **CLOUD_CFG.get("azure_services", {})},
    "aws": CLOUD_CFG.get("aws_services", {}),
}
EVO_PREV = {e["to"]: e["from"] for e in CATALOG.get("llm_evolution", []) if e.get("from") and e["to"].endswith(":2026")}
RISK_COMPS = {rid: spec[: spec.index("|")] for rid, spec in EXPLORER_MODEL.get("risks", {}).items() if "|" in spec}
CLOUD_NAME = {"azure": "Azure", "aws": "AWS"}
OFFICIAL = '<span class="tag tag--off">official</span>'
EDITORIAL = '<span class="tag tag--ed">editorial</span>'


def svc(cloud: str, sid: str) -> str:
    sv = SERVICES[cloud].get(sid)
    return f"[{esc(sv['name'])}]({sv['url']}){{ .svc .svc--{cloud} }}" if sv else sid


def cheats_for(e: dict, limit: int = 5) -> list[tuple[dict, str]]:
    out, seen = [], set()
    for sh in CHEATS:
        cites = {canonical(c, None) for c in sh["cites"] if ID_RE.fullmatch(c)}
        if e["id"] in cites:
            out.append((sh, f"cites {e['id'].split(':')[0]}")); seen.add(sh["id"])
    comps = set(RISK_COMPS.get(e["id"], []))
    for sh in CHEATS:
        if sh["ai"] and sh["id"] not in seen and comps & set(sh["comps"]):
            out.append((sh, "AI cheat sheet for the same components")); seen.add(sh["id"])
    return out[:limit]


def cloud_for(e: dict, page: str) -> list[tuple[str, bool, str]]:
    rows: list[tuple[str, bool, str]] = []
    rid = e["id"]
    if rid.startswith("MCP"):
        az = next((x for x in CLOUD.get("azure", {}).get("mcp", {}).get("risks", []) if x["id"] == rid), None)
        if az:
            lvl = CLOUD["azure"]["mcp"]["levels"][az["coverage"]]["label"]
            rows.append(("azure", True, f'<span class="covl covl--{az["coverage"]}">{lvl} coverage</span> ' + " ".join(svc("azure", i) for i in az["services"])
                         + f" — [Microsoft guide]({az['url']})"))
        aw = CLOUD_CFG.get("aws_mcp", {}).get(rid)
        if aw:
            rows.append(("aws", False, " ".join(svc("aws", i) for i in aw["services"]) + f"<br><small>{esc(aw['note'])}</small>"))
    l25 = rid if rid.endswith(":2025") and rid.startswith("LLM") else EVO_PREV.get(rid)
    if l25:
        via = f" <small>(via {l25})</small>" if l25 != rid else ""
        caps = [c for c in CLOUD.get("azure", {}).get("capabilities", []) if l25 in c["owasp"]]
        if caps:
            rows.append(("azure", True, " · ".join(f"[{c['num']}. {esc(c['title'])}]({c['url']})" for c in caps) + via
                         + "<br><small>Microsoft Zero Trust AI defense capability families.</small>"))
        prac = {p["id"]: p for p in CLOUD.get("aws", {}).get("practices", [])}
        ids = [m["practice"] for m in CLOUD.get("aws", {}).get("mapping", {}).get(l25, []) if m["practice"] in prac]
        ai_first = [i for i in ids if prac[i]["kind"] == "AI-specific"] + [i for i in ids if prac[i]["kind"] != "AI-specific"]
        if ids:
            rows.append(("aws", True, " · ".join(f"[{i} {esc(prac[i]['title'])}]({prac[i]['url']})" for i in ai_first[:5])
                         + (" · …" if len(ids) > 5 else "") + via + f"<br><small>{len(ids)} AWS Prescriptive Guidance practices mapped to {l25}.</small>"))
    ag = CLOUD_CFG.get("agents", {}).get(rid)
    if ag:
        rows.append(("azure", False, " ".join(svc("azure", i) for i in ag["azure"])))
        rows.append(("aws", False, " ".join(svc("aws", i) for i in ag["aws"])))
    return rows


def entry_extras(e: dict, page: str) -> str:
    md = ""
    rows = cloud_for(e, page)
    if rows:
        md += "## :material-cloud-outline: On Azure and AWS\n\n"
        for cloud, official, body in rows:
            md += f"- **{CLOUD_NAME[cloud]}** {OFFICIAL if official else EDITORIAL} — {body}\n"
        md += f"\nOfficial = the vendor's own mapping; editorial = this guide's closest services. See [cloud mappings]({rel(page, 'cloud/index.md')}).\n\n"
    md += aivss_md(e["id"], page)
    md += compliance_md(e["id"], page)
    cs = cheats_for(e)
    if cs:
        md += "## :material-file-document-check-outline: OWASP Cheat Sheets\n\n"
        md += "\n".join(f"- [{esc(sh['title'])}]({sh['url']}) <small>({why})</small>" for sh, why in cs) + "\n\n"
    return md


def build_cloud() -> None:
    if not CLOUD:
        return
    srcs = CLOUD["sources"]
    # ---------- hub with the three matrices
    page = "cloud/index.md"
    md = front("OWASP AI risks on Azure and AWS", "Azure and AWS services for the OWASP LLM, Agentic and MCP Top 10 risks, from the vendors' own guidance.")
    md += "# :material-cloud-lock-outline: OWASP AI risks on Azure and AWS\n\n"
    md += ('<p class="lead" style="--accent:#0078d4">Which Azure and AWS services address each OWASP risk for models and AI apps, agents and MCP servers. '
           "Vendor mappings are used as published and marked official; where a vendor publishes none, this guide's closest services are marked editorial.</p>\n\n")
    md += f"[:material-view-dashboard-variant-outline: Open the interactive cloud view]({EXPLORER_URL}cloud.html){{ .md-button .md-button--primary }} "
    md += f"[Azure details](azure.md){{ .md-button }} [AWS details](aws.md){{ .md-button }}\n\n"
    md += '<div class="grid cards" markdown>\n\n'
    for k, v in srcs.items():
        md += f"-   **[{esc(v['title'])}]({v['url']})**\n\n    ---\n\n    {esc(v['publisher'])} · {esc(v['license'])} · maps to {esc(v['covers'])} {OFFICIAL}\n\n"
    md += "</div>\n\n"
    md += "## MCP Top 10\n\n| Risk | Azure coverage " + OFFICIAL + " | Azure services | AWS services " + EDITORIAL + " |\n|---|---|---|---|\n"
    for a in CLOUD["azure"]["mcp"]["risks"]:
        aw = CLOUD_CFG["aws_mcp"].get(a["id"], {"services": []})
        lvl = CLOUD["azure"]["mcp"]["levels"][a["coverage"]]["label"]
        link = f"[{a['id'].split(':')[0]} {esc(a['title'])}]({rel(page, INDEX[a['id']][1])})" if a["id"] in INDEX else esc(a["title"])
        md += f'| {link} | <span class="covl covl--{a["coverage"]}">{lvl}</span> | ' + " ".join(svc("azure", i) for i in a["services"]) + " | " + " ".join(svc("aws", i) for i in aw["services"]) + " |\n"
    md += "\nAzure coverage levels (Microsoft): " + "; ".join(f"**{v['label']}** — {esc(v['definition'])}" for v in CLOUD["azure"]["mcp"]["levels"].values()) + "\n\n"
    md += "## LLM Top 10 (2025): models and AI apps\n\n| Risk | Microsoft AI defense capability families " + OFFICIAL + " | AWS Prescriptive Guidance practices " + OFFICIAL + " |\n|---|---|---|\n"
    prac = {p["id"]: p for p in CLOUD["aws"]["practices"]}
    for n in range(1, 11):
        rid = f"LLM{n:02d}:2025"
        caps = [c for c in CLOUD["azure"]["capabilities"] if rid in c["owasp"]]
        ids = [m["practice"] for m in CLOUD["aws"]["mapping"].get(rid, [])]
        ai = [i for i in ids if i in prac and prac[i]["kind"] == "AI-specific"]
        link = f"[{rid.split(':')[0]} {esc(INDEX[rid][0])}]({rel(page, INDEX[rid][1])})" if rid in INDEX else rid
        md += (f"| {link} | " + "<br>".join(f"[{c['num']}. {esc(c['title'])}]({c['url']})" + (" **(primary)**" if rid in c["primary"] else "") for c in caps)
               + f" | {len(ids)} practices; AI-specific: " + (", ".join(f"[{i}]({prac[i]['url']} \"{esc(prac[i]['title'])}\")" for i in ai) or "—") + " |\n")
    md += "\n## Agentic Top 10: agents on Foundry Agent Service and Bedrock AgentCore\n\n| Risk | Azure " + EDITORIAL + " | AWS " + EDITORIAL + " |\n|---|---|---|\n"
    for rid, m in CLOUD_CFG["agents"].items():
        link = f"[{rid} {esc(INDEX[rid][0])}]({rel(page, INDEX[rid][1])})" if rid in INDEX else rid
        md += f"| {link} | " + " ".join(svc("azure", i) for i in m["azure"]) + " | " + " ".join(svc("aws", i) for i in m["aws"]) + " |\n"
    md += ("\n!!! info \"Provenance\"\n    Official rows come from Microsoft's MCP Azure Security Guide (MIT) and Zero Trust AI defense catalog (CC BY 4.0) and from AWS Prescriptive Guidance "
           "(CC BY-SA 4.0); excerpts and links only. Editorial rows are this guide's mapping in `sources/cloud.yml`. Products change often; check the vendor documentation.\n")
    write(page, md)

    # ---------- Azure detail
    page = "cloud/azure.md"
    md = front("Azure: OWASP AI security controls", "Microsoft's MCP Azure Security Guide and Zero Trust AI defense capabilities, mapped to the OWASP lists.")
    md += "# :material-microsoft-azure: Azure\n\n"
    md += f"[:material-view-dashboard-variant-outline: Interactive view]({EXPLORER_URL}cloud.html?cloud=azure){{ .md-button .md-button--primary }} [Back to the overview](index.md){{ .md-button }}\n\n"
    md += f"## MCP Top 10 — from Microsoft's [MCP Azure Security Guide]({srcs['azure-mcp']['url']}) {OFFICIAL}\n\n"
    for a in CLOUD["azure"]["mcp"]["risks"]:
        lvl = CLOUD["azure"]["mcp"]["levels"][a["coverage"]]["label"]
        md += f"### {esc(a['id'].split(':')[0], heading=True)} {esc(a['title'], heading=True)}\n\n"
        md += f'<span class="covl covl--{a["coverage"]}">{lvl} coverage</span> {esc(a["summary"])}\n\n'
        md += "".join(f"- {esc(t)}\n" for t in a["takeaways"]) + "\n"
        if a["solution"]:
            md += "| Control | Service | Status |\n|---|---|---|\n" + "".join(
                f"| {esc(r['control'])} | {svc('azure', r['service']) if r['service'] else ''} | " + (f"[{esc(r['status'])}]({r['source']})" if r["source"] else esc(r["status"])) + " |\n" for r in a["solution"]) + "\n"
        cw = a["crosswalk"]
        links = [f"[{x}]({rel(page, INDEX[x][1])})" for x in cw["llm2025"] + cw["llm2026"] + cw["asi"] if x in INDEX]
        md += f"Microsoft crosswalk: {', '.join(links) or '—'} · [Microsoft guide page]({a['url']})"
        if a["id"] in INDEX:
            md += f" · [OWASP entry]({rel(page, INDEX[a['id']][1])})"
        md += "\n\n"
    md += f"## AI defense capability families — Microsoft [Zero Trust catalog]({srcs['azure-ai']['url']}) {OFFICIAL}\n\n"
    for c in CLOUD["azure"]["capabilities"]:
        md += f"### {c['num']}. {esc(c['title'], heading=True)}\n\n{esc(c['defends'])}\n\n"
        md += "".join(f"- **{esc(t)}** — {esc(x)}\n" for t, x in c["core"]) + "\n"
        md += "**Technologies:** " + " · ".join(esc(t["name"]) for t in c["tech"]) + "\n\n"
        links = [f"[{x}]({rel(page, INDEX[x][1])})" for x in c["owasp"] if x in INDEX]
        md += f"**OWASP LLM Top 10 (2025):** {', '.join(links) or '—'} — {esc(c['owasp_note'])} [Source]({c['url']})\n\n"
    write(page, md)

    # ---------- AWS detail
    page = "cloud/aws.md"
    aws = CLOUD["aws"]
    md = front("AWS: OWASP AI security controls", "AWS Prescriptive Guidance 'Security for agentic AI on AWS' practices mapped to the OWASP lists, with Bedrock AgentCore controls.")
    md += "# :material-aws: AWS\n\n"
    md += f"[:material-view-dashboard-variant-outline: Interactive view]({EXPLORER_URL}cloud.html?cloud=aws){{ .md-button .md-button--primary }} [Back to the overview](index.md){{ .md-button }}\n\n"
    md += f"## Security for agentic AI on AWS — [AWS Prescriptive Guidance]({srcs['aws-ai']['url']}) {OFFICIAL}\n\n"
    for a in aws["areas"]:
        md += f"### {a['num']}. {esc(a['title'], heading=True)}\n\n"
        for p_ in [x for x in aws["practices"] if x["area"] == a["num"]]:
            maps = sorted(k for k, v in aws["mapping"].items() if any(m["practice"] == p_["id"] for m in v))
            md += (f"- **[{p_['id']} {esc(p_['title'])}]({p_['url']})** <small>({p_['kind']})</small> — {esc(p_['summary'])}"
                   + (f" <small>Services: {esc(', '.join(p_['services']))}.</small>" if p_["services"] else "")
                   + (f" <small>OWASP: {', '.join(x.split(':')[0] for x in maps)}.</small>" if maps else "") + "\n")
        md += "\n"
    md += f"## Mapping to the OWASP LLM Top 10 (2025) — [AWS]({aws['mapping_url']}) {OFFICIAL}\n\n| Risk | AWS practices |\n|---|---|\n"
    for rid, ms in aws["mapping"].items():
        link = f"[{rid.split(':')[0]} {esc(INDEX[rid][0])}]({rel(page, INDEX[rid][1])})" if rid in INDEX else rid
        md += f"| {link} | " + ", ".join(m["practice"] for m in ms) + " |\n"
    md += f"\n## MCP Top 10 on AWS {EDITORIAL}\n\nAWS has not published an MCP Top 10 mapping; these are the closest AWS services.\n\n| Risk | AWS services | Approach |\n|---|---|---|\n"
    for rid, m in CLOUD_CFG["aws_mcp"].items():
        link = f"[{rid.split(':')[0]} {esc(INDEX[rid][0])}]({rel(page, INDEX[rid][1])})" if rid in INDEX else rid
        md += f"| {link} | " + " ".join(svc("aws", i) for i in m["services"]) + f" | {esc(m['note'])} |\n"
    write(page, md)


def wayfinder_link(item: dict, page: str) -> str:
    if "report" in item:
        rep = REPORTS[item["report"]]
        return f"[{esc(rep['short'])}]({rel(page, report_path(item['report']))})"
    if "sheet" in item:
        sh = next((x for x in CHEATS if x["id"] == item["sheet"]), None)
        return f"[{esc(sh['title'])} cheat sheet]({sh['url']})" if sh else item["sheet"]
    if "page" in item:
        if item["page"].startswith("guide/"):
            target = item["page"][len("guide/"):].rstrip("/")
            target = target + ".md" if (DOCS / f"{target}.md").exists() or target in ("crosswalk", "cheatsheet") else target + "/index.md"
            return f"[{esc(item['name'])}]({rel(page, target)})"
        return f"[{esc(item['name'])}]({EXPLORER_URL}{item['page']})"
    return f"[{esc(item['name'])}]({item['url']})"


# ---------------------------------------------------------------------------- SDLC use cases (AI-generated code)
USECASES = _yaml(ROOT / "sources" / "sdlc_usecases.yml")
PROJECT_NAMES = {p["slug"]: p["name"] for p in _yaml(DATA / "projects.yml").get("projects", [])}
CS_BASE = "https://cheatsheetseries.owasp.org/cheatsheets/"
STAGE_LETTER = {"requirements": "R", "design": "D", "implementation": "I", "verification": "V", "policy": "P",
                "operation": "O", "culture": "C", "training": "T", "metrics": "M"}


def uc_ref(ref: str) -> dict:
    """A reference from sources/sdlc_usecases.yml -> {kind, label, and url (external) or path (guide page) or page (explorer)}."""
    kind, _, rest = ref.partition(":")
    target, _, label = rest.partition("|")
    if kind == "cs":
        file, _, anchor = target.partition("#")
        sheet = next((x for x in CHEATS if x["id"] == file), None)
        title = sheet["title"] if sheet else file.replace("_", " ")
        if not label:
            m = re.match(r"(?:section-)?(\d+)-", anchor)
            label = f"{title} §{m.group(1)}" if m else (f"{title}: {anchor.replace('-', ' ')}" if anchor else title)
        return {"kind": "sheet", "label": label, "url": f"{CS_BASE}{file}_Cheat_Sheet.html" + (f"#{anchor}" if anchor else "")}
    if kind == "report":
        rep = REPORTS.get(target)
        return {"kind": "guide", "label": label or (rep["short"] if rep else target), "path": report_path(target) if rep else ""}
    if kind == "project":
        return {"kind": "project", "label": label or PROJECT_NAMES.get(target, target), "url": f"https://owasp.org/projects/{target}"}
    if kind == "page":
        return {"kind": "page", "label": label, "page": target}
    if kind == "url":
        return {"kind": "url", "label": label, "url": target}
    return {"kind": "bad", "label": ref}


def incidents_by_name() -> dict:
    return {i["name"]: i for i in (DATASETS.get("agentic-top10-2026") or {}).get("incidents", [])}


def usecase_problems() -> list[str]:
    """Check sources/sdlc_usecases.yml against the wayfinder, the risk index, the reports and the projects."""
    if not USECASES:
        return []
    errs = []
    stages = {st["id"] for st in WAYFINDER.get("stages", [])}
    ctls, incs = USECASES["controls"], incidents_by_name()
    for cid, c in ctls.items():
        if c["stage"] not in stages:
            errs.append(f"control {cid}: unknown stage {c['stage']}")
        errs += [f"control {cid}: unknown risk {r}" for r in c.get("risks", []) if r not in INDEX]
        for ref in c.get("refs", []):
            r = uc_ref(ref)
            if r["kind"] == "bad" or (r["kind"] == "guide" and not r["path"]) or \
               (r["kind"] == "project" and ref.split(":", 1)[1] not in PROJECT_NAMES) or (r["kind"] in ("page", "url") and not r["label"]):
                errs.append(f"control {cid}: bad reference {ref}")
    used = set()
    for uc in USECASES["usecases"]:
        used |= set(uc["controls"])
        errs += [f"use case {uc['id']}: unknown control {c}" for c in uc["controls"] if c not in ctls]
        if uc.get("board") and uc["board"] not in {x["id"] for x in EXPLORER_MODEL.get("scenarios", [])}:
            errs.append(f"use case {uc['id']}: unknown explorer scenario {uc['board']}")
    errs += [f"control {c} is not used by any use case" for c in ctls if c not in used]
    ucs = {u["id"] for u in USECASES["usecases"]}
    for sc in USECASES["scenarios"]:
        errs += [f"scenario {sc['id']}: unknown use case {u}" for u in sc["usecases"] if u not in ucs]
        errs += [f"scenario {sc['id']}: unknown control {c}" for c in sc["stopped_by"] if c not in ctls]
        errs += [f"scenario {sc['id']}: unknown risk {r}" for r in sc.get("risks", []) if r not in INDEX]
        if sc.get("incident") and sc["incident"] not in incs:
            errs.append(f"scenario {sc['id']}: incident {sc['incident']!r} is not in the Agentic Top 10 tracker")
    return errs


def build_usecases_md(page: str) -> str:
    """The AI-generated-code use cases as a guide section: controls by stage once, then use cases and scenarios."""
    if not USECASES:
        return ""
    ctls, ucs = USECASES["controls"], USECASES["usecases"]
    stages = [st for st in WAYFINDER["stages"] if any(c["stage"] == st["id"] for c in ctls.values())]
    incs = incidents_by_name()

    def ref_md(ref: str) -> str:
        r = uc_ref(ref)
        if r["kind"] == "guide":
            return f"[{esc(r['label'])}]({rel(page, r['path'])})"
        if r["kind"] == "page":
            return wayfinder_link({"page": r["page"], "name": r["label"]}, page)
        return f"[{esc(r['label'])}]({r['url']})"

    def risks_md(ids: list[str]) -> str:
        return " ".join(f"[{i.split(':')[0]}]({rel(page, INDEX[i][1])} \"{esc(INDEX[i][0])}\")" for i in ids if i in INDEX)

    md = "## :material-robot-outline: Secure AI-generated code, end to end\n\n" + esc(USECASES["intro"]) + "\n\n"
    md += f"[:material-view-dashboard-variant-outline: Explore the use cases interactively]({EXPLORER_URL}sdlc.html?view=code){{ .md-button .md-button--primary }}\n\n"
    md += "### Use cases\n\n| Use case | The agent… | Controls |\n|---|---|---|\n"
    for uc in ucs:
        md += f"| [**{esc(uc['name'])}**](#uc-{uc['id']}) | {esc(', '.join(uc['can']))} | {len(uc['controls'])} |\n"
    md += "\n### Controls by stage\n\nEach control lists the use cases that need it, the OWASP risks it reduces and where the advice comes from.\n\n"
    for st in stages:
        mine = [(cid, c) for cid, c in ctls.items() if c["stage"] == st["id"]]
        md += f"#### {esc(st['name'], heading=True)}\n\n"
        for n, (cid, c) in enumerate(mine, 1):
            who = [u["short"] for u in ucs if cid in u["controls"]]
            md += (f'<span id="ctl-{cid}"></span>**{STAGE_LETTER.get(st["id"], "")}{n}. {esc(c["title"])}.** {esc(c["do"])}\n'
                   f"<br><small>Use cases: {esc(', '.join(who))}" + (f" · Risks: {risks_md(c.get('risks', []))}" if c.get("risks") else "")
                   + f" · Sources: {' · '.join(ref_md(r) for r in c.get('refs', []))}</small>\n\n")
    md += "### The use cases\n\n"
    for uc in ucs:
        md += f'<span id="uc-{uc["id"]}"></span>\n\n#### {esc(uc["name"], heading=True)}\n\n{esc(uc["summary"])}\n\n'
        md += f"**The agent:** {esc(', '.join(uc['can']))}.\n\n"
        for st in stages:
            mine = [cid for cid in uc["controls"] if ctls[cid]["stage"] == st["id"]]
            if mine:
                md += f"- **{esc(st['name'])}:** " + " · ".join(f"[{esc(ctls[c]['title'])}](#ctl-{c})" for c in mine) + "\n"
        scen = [sc for sc in USECASES["scenarios"] if uc["id"] in sc["usecases"]]
        if scen:
            md += "\nWhat goes wrong: " + " · ".join(f"[{esc(sc['title'])}](#sc-{sc['id']})" for sc in scen) + "\n"
        if uc.get("board"):
            md += f"\n[Board]({EXPLORER_URL}board.html?sc={uc['board']}) · [Threat-model it]({EXPLORER_URL}assess.html?sc={uc['board']})\n"
        md += "\n"
    md += "### What goes wrong, and which stage stops it\n\n"
    md += "Each scenario lists the controls that stop or catch it. More than one stage should catch every one of them.\n\n"
    md += "| Scenario | Caught at | Stages |\n|---|---|:-:|\n"
    for sc in USECASES["scenarios"]:
        hits = [(st["name"], sum(1 for c in sc["stopped_by"] if ctls[c]["stage"] == st["id"])) for st in stages]
        hits = [(n, k) for n, k in hits if k]
        md += (f"| [{esc(sc['title'])}](#sc-{sc['id']}) | " + " · ".join(f"{esc(n)} {'●' * k}" for n, k in hits) + f" | {len(hits)} |\n")
    md += "\n<small>● one control at that stage stops or catches the scenario, across all use cases.</small>\n\n"
    for sc in USECASES["scenarios"]:
        md += f'<span id="sc-{sc["id"]}"></span>\n\n#### {esc(sc["title"], heading=True)}\n\n{esc(sc["story"])}\n\n'
        inc = incs.get(sc.get("incident", ""))
        if inc:
            impact = inc["impact"].rstrip() + ("" if inc["impact"].rstrip().endswith((".", "!", "?")) else ".")
            md += (f"**Real case:** [{esc(inc['name'])}]({rel(page, 'agentic/incidents.md')}) ({inc['date']}): {esc(impact)}"
                   + (f" *{esc(sc['incident_note'])}*" if sc.get("incident_note") else "") + "\n\n")
        if sc.get("evidence"):
            md += f"**Evidence:** {esc(sc['evidence'])}\n\n"
        md += (f"**Use cases:** {esc(', '.join(u['short'] for u in ucs if u['id'] in sc['usecases']))} · **Risks:** {risks_md(sc.get('risks', []))}\n\n"
               "**Stopped by:** " + " · ".join(f"[{esc(ctls[c]['title'])}](#ctl-{c}) <small>({esc(next(st['name'] for st in stages if st['id'] == ctls[c]['stage']))})</small>"
                                               for c in sc["stopped_by"]) + "\n\n")
    md += ("<small>Use cases, controls and scenarios are this guide's editorial synthesis (`sources/sdlc_usecases.yml`) of the OWASP "
           "Secure Coding with AI and AI Agent Security cheat sheets, the Agentic Top 10, Agentic Skills Top 10, MCP Top 10 and LLM Top 10. "
           "Real cases come from the Agentic Top 10 incident tracker.</small>\n")
    return md


def build_sdlc() -> None:
    if not WAYFINDER:
        return
    page = "sdlc.md"
    md = front("SDLC wayfinder for AI security", "OWASP projects mapped to the software development life cycle, with the OWASP AI security resources "
               "for each stage, and use cases for securing AI-generated code end to end.")
    md += "# :material-sign-direction: SDLC wayfinder\n\n"
    md += (f'<p class="lead" style="--accent:#1f3c88">OWASP\'s <a href="{WAYFINDER["source"]}">Application Security Wayfinder</a> maps its projects to the stages of the SDLC '
           f'(from the <a href="{WAYFINDER["integration_standards"]}">Integration Standards Project</a>). Each stage below lists those projects and, beside them, '
           "the OWASP AI security resources that belong there.</p>\n\n")
    md += f"[:material-view-dashboard-variant-outline: Open the interactive wayfinder]({EXPLORER_URL}sdlc.html){{ .md-button .md-button--primary }}\n\n"
    if USECASES:
        md += ('!!! tip "Securing code written by AI agents"\n    Six use cases, from an IDE assistant to autonomous agents and CI bots, with the controls '
               "for each stage and the failures they stop: [jump to the use cases](#secure-ai-generated-code-end-to-end).\n\n")
    md += "```mermaid\nflowchart LR\n  R[Requirements] --> D[Design] --> I[Implementation] --> V[Verification] --> P[Policy gap evaluation]\n"
    md += "  P -. after N iterations .-> R\n  O[Operation] -. iterate .-> R\n  C((OpenCRE.org)) --- R & D & I & V\n"
    md += "  T[Training and education] --- C\n  M[Metrics] --- C\n  click C \"https://www.opencre.org/\"\n"
    for n in "RDIVP":
        md += f"  style {n} fill:#1f3c88,color:#fff,stroke:none\n"
    md += "```\n\n"
    for st in WAYFINDER["stages"]:
        md += f"## {esc(st['name'], heading=True)}\n\n" + '<div class="grid cards" markdown>\n\n'
        for g in st["appsec"]:
            md += f"-   **{esc(g['label'])}** <small>OWASP AppSec</small>\n\n    ---\n\n    " + " · ".join(f"[{esc(p_['name'])}]({p_['url']})" for p_ in g["projects"]) + "\n\n"
        if st["ai"]:
            md += "-   **AI security** <small>editorial</small>\n\n    ---\n\n    " + " · ".join(wayfinder_link(i, page) for i in st["ai"]) + "\n\n"
        md += "</div>\n\n"
    md += "<small>AppSec placement follows the Wayfinder on owasp.org/projects; the AI layer is this guide's editorial placement (`sources/wayfinder.yml`).</small>\n\n"
    problems = usecase_problems()
    if problems:
        raise SystemExit("sources/sdlc_usecases.yml problems:\n  " + "\n  ".join(problems))
    md += build_usecases_md(page)
    write(page, md)


def build_monitoring() -> None:
    """AI security monitoring: the telemetry, the detections, the test bench and the CLI (sources/monitoring.yml)."""
    import monitoring as mon
    M = mon.load()
    b = mon.bench(M)
    page = "monitoring.md"
    rules = M["rules"]
    sev_order = {s: i for i, s in enumerate(M["severities"])}

    def risks_md(ids):
        return " ".join(f"[{i.split(':')[0]}]({rel(page, INDEX[i][1])} \"{esc(INDEX[i][0])}\")" for i in ids if i in INDEX)

    md = front("AI security monitoring", f"{len(rules)} OWASP-mapped detections for LLM, agent and MCP telemetry, the events they need, "
               "and a test bench of attacks they catch, with a browser console and a command-line runner.")
    md += "# :material-radar: AI security monitoring\n\n"
    md += ('<p class="lead">Prevention fails sometimes; monitoring is how you find out. This page lists the telemetry an AI system should emit, '
           f"{len(rules)} detections over it mapped to the OWASP AI risk lists, and {len(b['attacks'])} attacks they are tested against.</p>\n\n")
    md += (f"[:material-view-dashboard-variant-outline: Design and test your own monitor]({EXPLORER_URL}monitor.html){{ .md-button .md-button--primary }} "
           f"[:material-download: aimon.py command-line runner]({EXPLORER_URL}downloads/aimon/aimon.py){{ .md-button }}\n\n")
    md += ("```mermaid\nflowchart LR\n  A[Your AI system<br>prompts, model calls, tools,<br>retrieval, memory, agents] --> B[OpenTelemetry<br>GenAI spans + aimon events]\n"
           f"  B --> C[aimon detections<br>{len(rules)} rules]\n  C --> D[Alerts<br>OWASP risk ids]\n  D --> E[Runbook, webhook, SIEM]\n"
           "  F[Attack range<br>simulated day] -.tests.-> C\n```\n\n")
    md += "## How it works\n\n"
    md += ("- **Detections are data.** Each rule names the events it watches and the conditions that must hold: a pattern, an allowlist, a threshold over a time window, "
           "or a sequence (a high-risk action shortly after injected content in the same session). Rules live in `sources/monitoring.yml`.\n"
           "- **One rule language, two engines.** The explorer runs the rules in the browser; `aimon.py` runs the same rules from the command line, in CI or on a live log. "
           "Every build replays the test bench through both and requires identical alerts.\n"
           f"- **Tested, not assumed.** The build replays {len(b['attacks'])} attacks into a simulated day of {len(b['events'])} events. It fails if an attack is missed, if a rule never fires, "
           "or if normal traffic raises an alert.\n"
           "- **Incidents, not just alerts.** Each detection belongs to an attack phase (entry, execution, privilege, persistence, evasion, exfiltration, impact). "
           "Alerts are grouped by session into incidents, scored by severity plus the number of phases they span, so a multi-step attack outranks a stray signal.\n"
           "- **Write your own.** The explorer has a builder for your own detections; they run in both engines like the built-in ones.\n\n")

    md += "## What to log\n\nThe events the detections read, and where they come from in the "
    md += "[OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai) (still in development).\n\n"
    md += "| Event | Fields | OpenTelemetry source | Detections |\n|---|---|---|---|\n"
    for t, e in M["events"].items():
        n = sum(1 for r in rules if t in r["types"] or (r.get("after") and t in r["after"]["types"]))
        md += f"| **{esc(e['label'])}** `{t}` | {' '.join('`' + f + '`' for f in e['fields'])} | {esc(e['otel'])} | {n} |\n"
    md += ("\nRuntime events (shell commands, outbound requests, package installs, file changes) come from the agent's pre-execution hook or sandbox. "
           "Send them as spans with an `aimon.type` attribute and `aimon.<field>` attributes, or as JSON lines.\n\n")

    md += "## Detections\n\n"
    for cat, name in M["categories"].items():
        rs = sorted((r for r in rules if r["cat"] == cat), key=lambda r: sev_order[r["severity"]])
        md += f"### {esc(name, heading=True)}\n\n| Severity | Detection | Watches | OWASP risks | Fires when |\n|---|---|---|---|---|\n"
        for r in rs:
            watches = ", ".join(M["events"][t]["label"] for t in r["types"])
            extra = (" (volume in a time window)" if r.get("threshold") else "") + (" (after injected content)" if r.get("after") else "")
            md += (f'| <span class="sev sev--{r["severity"]}">{r["severity"]}</span> | **{esc(r["name"])}**<br><small>`{r["id"]}` · {M["phases"][r["phase"]]["name"]}</small> | '
                   f"{esc(watches)}{extra} | {risks_md(r['risks'])} | {esc(r['why'])} |\n")
        md += "\n"

    md += "## The attack range\n\n"
    md += (f"Each attack below is replayed into a simulated day of normal traffic. All {len(b['attacks'])} are caught, and normal traffic raises no alerts. "
           "The explorer lets you replay them against your own selection of detections.\n\n")
    md += "| # | Attack | Detections that fire | Attack chain |\n|---|---|---|---|\n"
    names = {r["id"]: r["name"] for r in rules}
    chains = {i["session"]: i["chain"] for i in mon.load_aimon().incidents(b["alerts"])}
    for i, a in enumerate(b["attacks"], 1):
        chain = " › ".join(M["phases"][ph]["name"] for ph in chains.get(a["session"], []))
        md += f"| {i} | **{esc(a['name'])}**<br><small>{esc(a['story'])}</small> | {esc(' · '.join(names[x] for x in a['fired']))} | {chain} |\n"

    unob = M.get("unobservable", {})
    if unob:
        md += "\n## What runtime monitoring cannot see\n\n"
        md += ("Every other risk in the LLM, Agentic, Agentic Skills, MCP and GenAI Data Security lists has at least one detection. "
               "These are decided before anything runs, so they are covered by preventive controls and reviews instead:\n\n")
        for rid, why in unob.items():
            md += f"- [{rid} {esc(INDEX[rid][0])}]({rel(page, INDEX[rid][1])}): {esc(why)}\n"
    md += "\n## Run it yourself\n\n"
    md += ("1. Design your monitor in the [explorer](" + EXPLORER_URL + "monitor.html): pick your system's components, the detections and their thresholds.\n"
           "2. Download `monitor-config.json`, and the standalone monitor page or `aimon.py`.\n"
           "3. Run it on your telemetry:\n\n")
    md += ("```bash\n# a saved trace, in CI: exit code 2 on a high or critical alert\npython aimon.py run --config monitor-config.json traces.jsonl --fail-on high --summary\n\n"
           "# incidents: alerts grouped by session, scored, with their attack chain\npython aimon.py run --config monitor-config.json traces.jsonl --incidents\n\n"
           "# a live log, with alerts posted to a webhook\npython aimon.py run --config monitor-config.json --follow /var/log/agent/events.jsonl --webhook https://hooks.example.com/aimon\n```\n\n")
    md += ("<small>Detections, thresholds, attacks and their OWASP mapping are this guide's editorial work (`sources/monitoring.yml`). They are a starting point to tune for your "
           "system, not a guarantee. Attack stories draw on the OWASP risk lists and the [Agentic Top 10 incident tracker](agentic/incidents.md).</small>\n")
    write(page, md)


# ---------------------------------------------------------------------------- GRC
CROSSWALK = _yaml(DATA / "crosswalk.yml")
REGULATIONS = _yaml(DATA / "regulations.yml")
GRC_CFG = _yaml(ROOT / "sources" / "grc.yml")
AIMA = _yaml(DATA / "aima.yml")
AIVSS = _yaml(DATA / "aivss.yml")
AIVSS_SRC = _yaml(ROOT / "sources" / "aivss.yml")
AIVSS_EX = {e["asi"]: e for e in AIVSS.get("examples", [])}
CW_FW = {f["id"]: f for f in CROSSWALK.get("frameworks", [])}
CW_LISTS = [("llm-top10-2026", "LLM 2026"), ("agentic-top10-2026", "Agentic 2026"), ("agentic-skills-top10-2026", "Skills 2026"), ("data-security-risks-2026", "Data 2026")]


def _cw_ids(rid: str, fid: str, page: str, limit: int = 6) -> str:
    seen, out = [], []
    for m in CROSSWALK["risks"].get(rid, {}).get("mappings", []):
        if m["f"] == fid and m["c"] not in seen:
            seen.append(m["c"])
            label = f"`{m['c']}`"
            out.append(f"[{label}]({m['u']})" if m.get("u") else label)
    return " ".join(out[:limit]) + (f" +{len(out) - limit}" if len(out) > limit else "")


def compliance_md(rid: str, page: str) -> str:
    r = CROSSWALK.get("risks", {}).get(rid)
    if not r:
        return ""
    fws = {m["f"] for m in r["mappings"]}
    md = "## :material-scale-balance: Compliance frameworks\n\n"
    md += f"| Framework | Controls |\n|---|---|\n"
    for fid in GRC_CFG["crosswalk"]["headline"]:
        ids = _cw_ids(rid, fid, page)
        if ids:
            md += f"| [{esc(CW_FW[fid]['name'])}]({CW_FW[fid]['url']}) | {ids} |\n"
    md += (f"\n{len(r['mappings'])} mappings to {len(fws)} frameworks in the [OWASP GenAI Security crosswalk]({CROSSWALK['source']['site']}) "
           f"{CROSSWALK['version']}, most of them unreviewed proposals. [Every framework, with CSV export]({EXPLORER_URL}grc.html?tab=frameworks&risk={rid}) · "
           f"[how the frameworks compare]({rel(page, 'governance/frameworks.md')}).\n\n")
    return md


def _grc_ref(r: str, page: str) -> str:
    kind, _, rest = r.partition(":")
    target, _, label = rest.partition("|")
    if kind == "report":
        return f"[{esc(REPORTS[target]['short'])}]({rel(page, report_path(target))})"
    if kind == "risk":
        return f"[{target.split(':')[0]} {esc(INDEX[target][0])}]({rel(page, INDEX[target][1])})"
    if kind == "tab":
        return f"[{esc(label)}]({EXPLORER_URL}grc.html?tab={target})"
    if kind == "page":
        return wayfinder_link({"page": target, "name": label}, page)
    return f"[{esc(label)}]({target})"




def _band(score: float) -> str:
    return "None" if score == 0 else "Low" if score < 4 else "Medium" if score < 7 else "High" if score < 9 else "Critical"


def aivss_md(rid: str, page: str) -> str:
    ex = AIVSS_EX.get(rid)
    if not ex:
        return ""
    x = AIVSS["effect_classes"]
    r = ex["expected"]
    md = "## :material-gauge: AIVSS severity\n\n"
    md += (f"The [OWASP AIVSS v{AIVSS['version']}]({rel(page, 'agentic/aivss.md')}) reference example for {rid} is *{esc(ex['title'])}*: "
           f"{esc(ex['summary'])}\n\n")
    md += "| CVSS v4.0 | Agentic metrics | Effect Class | AIVSS |\n|---|---|---|---|\n"
    md += (f"| {r['cvss_score']:.1f} {_band(r['cvss_score'])} ({r['nomenclature']})<br><small>`{ex['cvss_vector']}`</small> | `{ex['aivss_vector']}` | "
           f"{r['class']} {x[r['class']]} | **{r['aivss']:.1f} {r['band']}** |\n\n")
    md += f"[:material-calculator-variant-outline: Score a finding like it]({EXPLORER_URL}aivss.html?ex={rid}) · [How AIVSS works]({rel(page, 'agentic/aivss.md')})\n\n"
    return md


def build_aivss_page() -> None:
    if not AIVSS:
        return
    A, C, page = AIVSS, AIVSS_SRC, "agentic/aivss.md"
    md = front("OWASP AIVSS: scoring agentic AI vulnerabilities",
               "How OWASP AIVSS v1.0 rates agentic AI vulnerabilities beside CVSS v4.0: five agentic metrics, the Effect Class ladder, Lookup Tables U and AIVSS, BOD 26-04 timelines and the ten ASI reference examples.")
    md += "# :material-gauge: OWASP AIVSS: scoring agentic AI vulnerabilities\n\n"
    md += (f'<p class="lead" style="--accent:#7048e8">The [{esc(A["name"])}]({C["site"]}) v{A["version"]}, published {A["published"]}, rates the cybersecurity severity '
           "of vulnerabilities in agentic AI systems: software that plans, uses tools, keeps memory and takes multi-step actions. It keeps the CVSS v4.0 score unchanged "
           "and publishes an AIVSS score beside it, never lower, from five agentic properties that CVSS does not measure.</p>\n\n")
    md += (f"[:material-calculator-variant-outline: Score a finding]({EXPLORER_URL}aivss.html){{ .md-button .md-button--primary }} "
           f"[Specification]({C['spec_doc']}){{ .md-button }} [Official calculator]({C['calculator']}){{ .md-button }} [Learning game]({C['game']}){{ .md-button }}\n\n")
    md += ("## How a score is produced\n\n"
           "1. **Record one exploit path**: how an attacker reaches the vulnerability and what it lets them do. A finding with several paths is scored per path and reported at the highest.\n"
           "2. **Score the path with CVSS v4.0**, using the unmodified FIRST algorithm. Exploitation evidence (CISA KEV, reported or observed exploitation, a public proof of concept) "
           "sets CVSS Exploit Maturity. Report the score with the FIRST name for the groups assessed: CVSS-B, CVSS-BT, CVSS-BE or CVSS-BTE.\n"
           "3. **Assign the five agentic metrics** below, recording **X** where the evidence cannot settle one.\n"
           "4. **Read the Effect Class** from the ordered ladder: A2 Substantial, A1 Present, AX Insufficient evidence, A0 None.\n"
           "5. **Read AIVSS** from Lookup Table AIVSS by the CVSS band and the Effect Class, and the informative Agentic Uplift U (0 to 10) from Lookup Table U. "
           "No arithmetic is done on the labels.\n"
           "6. **Map the finding** to a risk of the [OWASP Top 10 for Agentic Applications](top10/index.md) (ASI01 to ASI10), or to a CSA MAESTRO threat outside that list.\n"
           "7. Optionally, at **Conformance Level 2**, pair the severity with a remediation timeline from CERT/CC SSVC as CISA BOD 26-04 applies it.\n\n")
    md += "## The five agentic metrics\n\n"
    for m in A["metrics"]:
        role = "enters Lookup Table U only" if m["role"] == "uplift" else "sets the Effect Class"
        md += f"### {m['id']} · {esc(m['name'], heading=True)}\n\n{esc(m['summary'])} *It {role}.*\n\n| Value | Meaning |\n|---|---|\n"
        md += "".join(f"| **{v['v']}** {esc(v['label'])} | {esc(v['desc'])} |\n" for v in m["values"]) + "\n"
    names = {m["id"]: {v["v"]: v["label"] for v in m["values"]} for m in A["metrics"]}

    def clause(c: str) -> str:
        return " and ".join(f"{k} {' or '.join(names[k][v] for v in vs.split('|'))}" for k, _, vs in (t.strip().partition(":") for t in c.split("+")))
    md += "## The Effect Class ladder\n\nRules are read in order and the first that applies wins. A rule applies when its own metrics are known, so an unknown never lowers the class.\n\n"
    md += "| Effect Class | Applies when | What it means |\n|---|---|---|\n"
    for st in C["ladder"]:
        cond = "; or ".join(clause(c) for c in st["any"]) or "No rule above applies"
        md += f"| **{st['class']}** {A['effect_classes'][st['class']]} | {esc(cond)} | {esc(C['class_notes'][st['class']])} |\n"
    tu = A["table_u"]
    md += ("\n## Lookup Table U (Table 11)\n\nThe Agentic Uplift U, from 0 to 10, reads the Effect Class against ES. It is informative: no decision uses it.\n\n"
           "| Effect Class | ES None or narrow | ES Managed | ES Wide |\n|---|---:|---:|---:|\n")
    for key, label in (("A0", "A0 or AX"), ("A1", "A1"), ("A2_not_RH", "A2, RH not Demonstrated"), ("A2_RH", "A2 with RH Demonstrated")):
        md += f"| {label} | {tu[key]['N']} | {tu[key]['M']} | {tu[key]['W']} |\n"
    ta = A["table_aivss"]
    md += ("\n## Lookup Table AIVSS (Table 12)\n\nAIVSS reads the qualitative band of the CVSS score against the Effect Class. A0 and AX keep the CVSS score; "
           "A1 and A2 take the higher of the cell and the CVSS score, so AIVSS is never lower than CVSS.\n\n"
           "| CVSS band | A0 or AX | A1 | A2 |\n|---|---:|---:|---:|\n")
    for b in ("None", "Low", "Medium", "High", "Critical"):
        md += f"| {b} | = CVSS score | {ta[b]['A1']:.1f} | {ta[b]['A2']:.1f} |\n"
    md += ("\nWhen the CVSS score is within 0.2 of a band edge (0.0, 3.9/4.0, 6.9/7.0, 8.9/9.0), the report also gives `boundary_adjacent_aivss`: the AIVSS the same class "
           "would receive just across the edge.\n\n")
    md += ("## Missing evidence\n\nRecord **X** for a metric the evidence cannot settle. The report then gives the Effect Class at its observed minimum (each X read at its least severe value: "
           + ", ".join(f"{k}:{v}" for k, v in C["x_min"].items()) + ") and its maximum (" + ", ".join(f"{k}:{v}" for k, v in C["x_max"].items()) + "), with the AIVSS "
           "range they produce. When the two classes differ the result is provisional and is triaged at the maximum; when only ES is X, the class is firm and only U is a range. "
           "Every X needs a date to reassess. Missing evidence is never read as low risk.\n\n")
    tl = A["timelines"]
    md += (f"## Remediation timelines (Conformance Level 2)\n\nAIVSS pairs severity with a timeline from the [CERT/CC SSVC]({tl['ssvc']}) decision model as "
           f"[CISA BOD 26-04]({tl['directive']}) applies it. For a finding without a CVE the table is an analogy, with KEV set to No. "
           "As an experimental, uncalibrated overlay, an A2 finding moves one tier sooner, never past 3 days; forensic triage stays a CISA determination.\n\n"
           "| In CISA KEV | Publicly exposed | Automatable | Technical impact | Timeline |\n|---|---|---|---|---|\n")
    yn = lambda b: "Yes" if b else "No"
    for row in sorted(tl["bod"], key=lambda r: (tl["urgency"].index(r["timeline"]), r["kev"], r["exposed"], r["automatable"], r["impact"])):
        md += f"| {yn(row['kev'])} | {yn(row['exposed'])} | {yn(row['automatable'])} | {row['impact'].title()} | {tl['labels'][row['timeline']]} |\n"
    md += ("\n## The ten ASI reference examples\n\nThe AIVSS project publishes one worked example per Agentic Top 10 risk with its calculator. The explorer's calculator reproduces each "
           "of them exactly; open one to change it.\n\n| Risk | Example | CVSS v4.0 | Effect Class | U | AIVSS | Timeline, with overlay |\n|---|---|---:|---|---:|---|---|\n")
    for ex in A["examples"]:
        r = ex["expected"]
        link = f"[{ex['asi']}]({rel(page, INDEX[ex['asi']][1])})" if ex["asi"] in INDEX else ex["asi"]
        md += (f"| {link} | [{esc(ex['title'])}]({EXPLORER_URL}aivss.html?ex={ex['asi']}) | {r['cvss_score']:.1f} | {r['class']} {A['effect_classes'][r['class']]} | {r['u']} | "
               f"**{r['aivss']:.1f}** {r['band']} | {r['aivss_timeline']} |\n")
    md += "\n??? note \"The vectors of each example\"\n\n    | Risk | CVSS v4.0 vector | AIVSS vector |\n    |---|---|---|\n"
    md += "".join(f"    | {ex['asi']} | `{ex['cvss_vector']}` | `{ex['aivss_vector']}` |\n" for ex in A["examples"]) + "\n"
    md += ("\n## AIVSS in this guide and the explorer\n\n"
           f"- Each [Agentic Top 10](top10/index.md) risk page shows its reference example and links to the calculator with it loaded.\n"
           f"- The [calculator]({EXPLORER_URL}aivss.html) scores a finding, explains which rule and table cell produced the score, and adds it to the "
           f"[GRC risk register]({EXPLORER_URL}grc.html?tab=register), where the register entry keeps the vectors and score.\n"
           f"- The [AI risk register guide]({rel(page, 'governance/risk-register.md')}) explains how to rate, treat and report the risk once it is scored.\n\n")
    md += (f"<small>Source: [{esc(A['name'])}]({C['site']}) v{A['version']} and its reference calculator aivss-calc {A['calculator_version']} "
           f"([repository]({C['repo']}), Apache-2.0), from which the metric definitions, both lookup tables, the BOD 26-04 table and the examples are read. "
           "The Effect Class ladder is transcribed and checked against every example. CVSS v4.0 scoring follows the FIRST / Red Hat reference implementation (BSD-2-Clause); "
           "CVSS is owned by FIRST.Org, Inc. The specification is the source of truth, and the tables are baseline settings the project will calibrate.</small>\n")
    write(page, md)

def build_maturity_page() -> None:
    if not AIMA:
        return
    G, page = GRC_CFG, "governance/maturity.md"
    n_p = sum(len(d["practices"]) for d in AIMA["domains"])
    md = front("OWASP AI Maturity Assessment (AIMA)", f"The {n_p} practices of the OWASP AI Maturity Assessment, with their objectives and the self-assessment questions for each maturity level.")
    md += "# :material-stairs-up: OWASP AI Maturity Assessment (AIMA)\n\n"
    md += (f'<p class="lead" style="--accent:#f08c00">The [{esc(AIMA["name"])}]({AIMA["page"]}) v{AIMA["version"]} ({AIMA["published"]}) adapts OWASP SAMM to AI: '
           f"{len(AIMA['domains'])} domains, {n_p} practices, each assessed in two streams at three levels. Use it to measure where your AI security and responsible-AI "
           "practice stands, set targets, and plan the work between them.</p>\n\n")
    md += (f"[:material-view-dashboard-variant-outline: Take the self-assessment]({EXPLORER_URL}grc.html?tab=maturity){{ .md-button .md-button--primary }} "
           f"[AIMA v{AIMA['version']} (PDF)]({AIMA['pdf']}){{ .md-button }}\n\n")
    md += ("## How scoring works\n\n"
           "Each practice has two **streams** (for example, *Strategy Alignment* and *Metric Management*) and three **maturity levels**. "
           "Every level of every stream has one question, answered Yes or No:\n\n"
           "- A practice is at **level 1** when both level 1 questions are Yes, at **level 2** when both level 1 and both level 2 questions are Yes, and so on.\n"
           "- A **+** (for example *1+*) records that some questions of the next level are already Yes.\n"
           "- Set a **target level** for each practice from your risk and obligations. The gap between them is the work plan; the questions you have not yet "
           "answered Yes say what the work is.\n\n"
           "The self-assessment in the explorer keeps your answers and targets in the browser, charts them by practice, lists the questions that close each gap, "
           f"and feeds the [governance report]({EXPLORER_URL}grc.html?tab=report).\n\n")
    md += "## The model at a glance\n\n| Domain | Practices | Streams assessed |\n|---|---|---|\n"
    for d in AIMA["domains"]:
        md += (f"| **{esc(d['name'])}** | " + "<br>".join(f"[{esc(p['name'])}](#{anchor(p['name'])})" for p in d["practices"]) + " | "
               + "<br>".join(esc(" · ".join(p["streams"])) for p in d["practices"]) + " |\n")
    help_ = G["aima"]["help"]
    for d in AIMA["domains"]:
        md += f"\n## {esc(d['name'], heading=True)}\n\n"
        for p in d["practices"]:
            md += f"### {esc(p['name'], heading=True)}\n\n{esc(p['purpose'])}\n\n**Objectives**\n\n" + "".join(f"- {esc(o)}\n" for o in p["objectives"]) + "\n"
            md += f"| Level | {esc(p['streams'][0])} | {esc(p['streams'][1])} |\n|---|---|---|\n"
            for k, (a, b) in enumerate(p["levels"], 1):
                md += f"| {k} | {esc(a)} | {esc(b)} |\n"
            if help_.get(p["name"]):
                md += "\n**On this site:** " + " · ".join(_grc_ref(r, page) for r in help_[p["name"]]) + "\n"
            md += "\n"
    md += (f"<small>Source: [{esc(AIMA['name'])}]({AIMA['page']}) v{AIMA['version']}, sections 3 and 4 ([repository]({G['aima']['repo']})), {AIMA['license']}. "
           "The links to tools on this site are this guide's editorial additions.</small>\n")
    write(page, md)


def build_register_page() -> None:
    R, page = GRC_CFG.get("register"), "governance/risk-register.md"
    if not R:
        return
    md = front("Running an AI risk register", "How to rate, treat, link and report the risks of each AI system, using the OWASP risk lists, the framework crosswalk and the AI Security Monitor.")
    md += "# :material-table-alert: Running an AI risk register\n\n"
    md += ('<p class="lead" style="--accent:#f08c00">A risk register turns the OWASP lists into decisions: which risks apply to which AI system, how bad each one is, '
           "who owns it, what you are doing about it, and what is left once the controls are in place.</p>\n\n")
    md += f"[:material-view-dashboard-variant-outline: Open the risk register]({EXPLORER_URL}grc.html?tab=register){{ .md-button .md-button--primary }} [Threat-model builder]({EXPLORER_URL}assess.html){{ .md-button }}\n\n"
    md += ("## One entry, one risk to one system\n\n"
           "| Field | What to record | Why |\n|---|---|---|\n"
           "| AI system | The model, application, agent or pipeline, from your [AI inventory](grc.md#1-know-what-ai-you-run) | Risks differ by exposure, data and autonomy, so rate them per system |\n"
           "| OWASP risk | An id from the LLM, Agentic, Agentic Skills, MCP or GenAI Data Security lists | Gives a shared name, the OWASP mitigations, and the [framework mappings](frameworks.md) |\n"
           "| Inherent rating | Likelihood × impact before your controls | Shows why the risk matters |\n"
           "| Treatment | Mitigate, avoid, transfer or accept | The decision, with who made it |\n"
           "| Residual rating | Likelihood × impact with the controls in place | What leadership is actually accepting |\n"
           "| Owner and review date | A named person, and when the rating is next checked | Risks without owners do not get treated |\n"
           "| Evidence | Tests, monitor detections, decision records | What an auditor will ask for |\n\n")
    md += "## Rating scale\n\nA 5 × 5 scale, written for AI systems. The score is likelihood × impact, from 1 to 25.\n\n"
    md += "| Rating | Likelihood | What it means | Impact | What it means |\n|---:|---|---|---|---|\n"
    for k in range(5):
        md += f"| **{k + 1}** | **{esc(R['likelihood'][k][0])}** | {esc(R['likelihood'][k][1])} | **{esc(R['impact'][k][0])}** | {esc(R['impact'][k][1])} |\n"
    bands = R["bands"]
    md += "\n| Score | Band |\n|---|---|\n" + "".join(
        f"| {b[1]}–{(bands[i + 1][1] - 1) if i + 1 < len(bands) else 25} | {b[0]} |\n" for i, b in enumerate(bands))
    md += (f"\n**Risk appetite** is the highest residual score you accept without further treatment; the register offers {', '.join(str(a) for a in R['appetite'])}, "
           f"and starts at {R['appetite_default']}. Set it once, with leadership, and apply it to every system. A risk above appetite needs treatment; accepting it anyway needs a named, "
           "senior sign-off recorded in the register.\n\n")
    md += "## Treatment\n\n" + "".join(f"- **{esc(v.split(' (')[0])}**{(' (' + esc(v.split(' (', 1)[1])) if ' (' in v else ''}\n" for v in R["treatments"].values())
    md += ("\nMitigation is the usual answer for the OWASP risks. Each risk page in this guide lists the OWASP mitigations; the [control families]"
           f"({EXPLORER_URL}controls.html) group them, and the register shows the families, framework controls and monitor detections for each risk.\n\n")
    md += ("## Where the risks come from\n\n"
           f"1. **Threat-model the system.** The [threat-model builder]({EXPLORER_URL}assess.html) scores every OWASP risk for the components a system has, its exposure, data and autonomy.\n"
           "2. **Start the register from a system type.** In the register, *Add its top risks* adds the eight risks the same engine rates highest for a system type, with a *draft rating* "
           "from its band (critical 4 × 5, high 4 × 4, medium 3 × 3, low 2 × 2). Re-rate each one for your system.\n"
           "3. **Add what you learn.** Red-team findings, incidents, new tools or MCP servers, model upgrades and supplier changes each add or re-rate risks.\n\n")
    md += ("## Linking risks to controls and frameworks\n\n"
           "Each OWASP risk in the register links to:\n\n"
           f"- the **framework controls** it maps to in the [OWASP crosswalk](frameworks.md): NIST AI RMF, ISO/IEC 42001, the EU AI Act, MITRE ATLAS and 22 more;\n"
           f"- the **control families** on this site that carry the OWASP mitigations; and\n"
           f"- the **detections** in the [AI Security Monitor]({EXPLORER_URL}monitor.html) whose alerts show the controls working.\n\n"
           "That chain lets one register answer the risk-assessment and risk-treatment requirements of several frameworks, such as ISO/IEC 42001's AI risk assessment "
           f"and treatment, and the Map, Measure and Manage functions of NIST AI RMF. The [audit evidence pack]({EXPLORER_URL}grc.html?tab=evidence) runs the same chain from the framework side.\n\n")
    md += ("## Review and report\n\n"
           "- Review **critical and high** residual risks at least monthly, and the rest at least quarterly.\n"
           "- Re-rate a risk after an incident, a red-team finding, a model or prompt change, a new tool or data source, or a change of supplier.\n"
           "- Close a risk only when the system is retired or the risk no longer applies; keep the entry for the audit trail.\n"
           f"- Report to leadership with the [governance report]({EXPLORER_URL}grc.html?tab=report): open risks above appetite, risks without owners, accepted risks awaiting sign-off, "
           "the maturity gaps and checklist progress.\n\n")
    md += ("<small>The scale, bands, treatments and review cadence are this guide's editorial defaults (`sources/grc.yml`), in the common 5 × 5 form; adapt them to your "
           "organisation's risk framework. Not legal advice.</small>\n")
    write(page, md)

def build_grc_pages() -> None:
    if not CROSSWALK or not REGULATIONS:
        return
    G = GRC_CFG
    # ---------- hub
    page = "governance/grc.md"
    md = front("AI governance, risk and compliance", "A ten-step AI GRC programme built on the OWASP checklist, the framework crosswalk and the regulatory landscape.")
    md += "# :material-clipboard-check-outline: AI governance, risk and compliance\n\n"
    md += ('<p class="lead" style="--accent:#f08c00">How to run AI security as a programme: what to do in which order, which frameworks each OWASP risk maps to, '
           "which regulations apply, and the evidence to keep. Each step points to the OWASP source and to the tools in the explorer.</p>\n\n")
    md += (f"[:material-view-dashboard-variant-outline: Open the GRC workspace]({EXPLORER_URL}grc.html){{ .md-button .md-button--primary }} "
           f"[Maturity assessment](maturity.md){{ .md-button }} [Framework crosswalk](frameworks.md){{ .md-button }} [Regulations](regulations.md){{ .md-button }} "
           f"[Risk register](risk-register.md){{ .md-button }}\n\n")
    md += "## The programme in ten steps\n\n"
    for i, st in enumerate(G["program"], 1):
        md += f"### {i}. {esc(st['name'], heading=True)}\n\n{esc(st['do'])}\n\n"
        md += "**Where to start:** " + " · ".join(_grc_ref(r, page) for r in st["refs"]) + "\n\n"
        if st["checklist"]:
            md += f"**OWASP checklist:** {esc(', '.join(st['checklist']))} ([checklist]({rel(page, report_path('governance-checklist'))}), [tracker]({EXPLORER_URL}grc.html?tab=checklist))\n\n"
    md += ("## Tools for each part\n\n"
           f"- **Measure where you are**: the [maturity self-assessment]({EXPLORER_URL}grc.html?tab=maturity) scores the 24 practices of the OWASP AI Maturity Assessment, "
           "compares them with your targets and lists the questions that close each gap ([worksheets](maturity.md)).\n"
           f"- **Keep a risk register**: the [risk register]({EXPLORER_URL}grc.html?tab=register) rates each risk of each AI system by likelihood and impact, records its treatment and residual rating, "
           f"and links it to control families, framework controls and monitor detections ([how to run it](risk-register.md)).\n"
           f"- **Report to leadership**: the [governance report]({EXPLORER_URL}grc.html?tab=report) combines maturity, register and checklist into one page, as Markdown or PDF.\n"
           f"- **Track the OWASP governance checklist**: the [checklist tracker]({EXPLORER_URL}grc.html?tab=checklist) records a status, an owner and evidence for each item, and exports CSV or Markdown.\n"
           f"- **Answer an auditor**: the [audit evidence pack]({EXPLORER_URL}grc.html?tab=evidence) lists, for each control of a framework, the OWASP risks it maps to and the detections, controls and SDLC checks that produce evidence.\n"
           f"- **Threat-model a system**: the [threat-model builder]({EXPLORER_URL}assess.html) scores the OWASP risks for a system's components; add the top ones to the register.\n"
           f"- **Show controls operate**: the [AI Security Monitor]({EXPLORER_URL}monitor.html) turns telemetry into alerts mapped to OWASP risks.\n\n")
    md += "<small>The programme steps are this guide's editorial synthesis (`sources/grc.yml`) of the OWASP sources linked in each step. Not legal advice.</small>\n"
    write(page, md)

    # ---------- frameworks
    page = "governance/frameworks.md"
    src = CROSSWALK["source"]
    md = front("OWASP AI risks across compliance frameworks", "How the OWASP LLM, Agentic, Agentic Skills and GenAI Data Security risks map to NIST AI RMF, ISO/IEC 42001, the EU AI Act, SOC 2 and more.")
    md += "# :material-scale-balance: OWASP AI risks across compliance frameworks\n\n"
    total = sum(len(r["mappings"]) for r in CROSSWALK["risks"].values())
    rev = sum(1 for r in CROSSWALK["risks"].values() for m in r["mappings"] if m["r"])
    md += (f'<p class="lead" style="--accent:#f08c00">The [{esc(src["name"])}]({src["site"]}) {CROSSWALK["version"]} maps {len(CROSSWALK["risks"])} OWASP risks '
           f"to {sum(1 for f in CROSSWALK['frameworks'] if f['mappings'])} frameworks in {total} mappings. Use it to answer several frameworks with one control, and to see gaps.</p>\n\n")
    md += (f'!!! warning "Most mappings are proposals"\n    Only {rev} of the {total} mappings (all of them to OWASP AISVS) have been signed off by a named reviewer; the rest are unreviewed. '
           "ISO, SOC 2, PCI DSS, AIUC-1, ISA/IEC 62443 and CIS controls appear as ids only, as the crosswalk's licence rules require; follow the framework link for their wording.\n\n")
    md += f"[:material-view-dashboard-variant-outline: Explore and export every mapping]({EXPLORER_URL}grc.html?tab=frameworks){{ .md-button .md-button--primary }}\n\n"
    md += "## Coverage by framework\n\nHow many risks in each OWASP list a framework has at least one control for.\n\n"
    md += "| Framework | Category | " + " | ".join(l for _, l in CW_LISTS) + " | Mappings | Reviewed |\n|---|---|" + "---:|" * (len(CW_LISTS) + 2) + "\n"
    list_of = {rid: INDEX[rid][2] for rid in CROSSWALK["risks"] if rid in INDEX}
    sizes = {k: sum(1 for v in list_of.values() if v == k) for k, _ in CW_LISTS}
    cats = list(G["crosswalk"]["categories"])
    for f in sorted((f for f in CROSSWALK["frameworks"] if f["mappings"]), key=lambda f: (cats.index(f["category"]), -f["mappings"])):
        cov = {k: 0 for k, _ in CW_LISTS}
        nrev = 0
        for rid, r in CROSSWALK["risks"].items():
            ms = [m for m in r["mappings"] if m["f"] == f["id"]]
            if ms:
                cov[list_of[rid]] += 1
            nrev += sum(1 for m in ms if m["r"])
        md += (f"| [{esc(f['name'])}]({f['url']}){' <small>ids only</small>' if f['restricted'] else ''} | {G['crosswalk']['categories'][f['category']]} | "
               + " | ".join(f"{cov[k]}/{sizes[k]}" for k, _ in CW_LISTS) + f" | {f['mappings']} | {nrev or '—'} |\n")
    md += "\n## Key AI frameworks for each risk\n\n"
    md += "The four frameworks AI governance teams are asked about most. Each risk page in this guide shows the same table.\n\n"
    hl = G["crosswalk"]["headline"]
    for k, label in CW_LISTS:
        md += f"### {label}\n\n| Risk | " + " | ".join(esc(CW_FW[f]["short"]) for f in hl) + " |\n|---|" + "---|" * len(hl) + "\n"
        for rid in sorted((x for x, v in list_of.items() if v == k), key=lambda x: INDEX[x][1]):
            md += f"| [{rid.split(':')[0]} {esc(INDEX[rid][0])}]({rel(page, INDEX[rid][1])}) | " + " | ".join(_cw_ids(rid, f, page, 4) or "—" for f in hl) + " |\n"
        md += "\n"
    md += (f"<small>Source: [{esc(src['name'])}]({src['site']}) {CROSSWALK['version']} ([repository]({src['repo']})), {src['license']}, retrieved {CROSSWALK['extracted']}. "
           "The Agentic Skills Top 10 is so far mapped only to MAESTRO (draft rows), and the MCP Top 10 is not part of the crosswalk yet.</small>\n")
    write(page, md)

    # ---------- regulations
    page = "governance/regulations.md"
    R = REGULATIONS
    levels = G["regulations"]["levels"]
    areas = G["regulations"]["areas"]
    md = front("AI regulations and what they ask of agentic systems", "Laws, regulations and standards that put obligations on AI agents, by jurisdiction and obligation area.")
    md += "# :material-gavel: AI regulations and what they ask of agentic systems\n\n"
    insts = [i for i in R["instruments"] if i["areas"]]
    md += (f'<p class="lead" style="--accent:#f08c00">{len(insts)} laws, regulations and standards from the OWASP '
           f"[State of Agentic AI Security and Governance]({rel(page, report_path(R['report']))}) report, with how strongly each bears on nine areas of an agentic system.</p>\n\n")
    md += ('!!! warning "Not legal advice"\n    This summarises the report contributors\' analysis at the time of writing. Dates and status change often, '
           "and several instruments are contested or delayed. Confirm obligations with counsel for your jurisdiction.\n\n")
    md += f"[:material-view-dashboard-variant-outline: Interactive heatmap]({EXPLORER_URL}grc.html?tab=regulations){{ .md-button .md-button--primary }}\n\n"
    md += "Levels: " + " · ".join(f'<span class="lvpill" style="--c:{v["color"]}">{k}</span> {esc(v["desc"])}' for k, v in levels.items()) + "\n\n"
    md += "## At a glance\n\n| Jurisdiction | Instrument | Obligations for agentic AI |\n|---|---|---|\n"
    order = {lv: k for k, lv in enumerate(levels)}
    for i in insts:
        obl = "<br>".join(f'<span class="lvpill" style="--c:{levels[x["level"]]["color"]}" title="{html.escape(x["level"])}">{x["level"]}</span> {esc(x["area"])}'
                       for x in sorted(i["areas"], key=lambda y: (order[y["level"]], areas.index(y["area"]) if y["area"] in areas else 99)))
        md += f"| {esc(i['jurisdiction'])} | {esc(i['name'])} | {obl} |\n"
    md += "\n"
    last = None
    for i in insts:
        if i["jurisdiction"] != last:
            md += f"## {esc(i['jurisdiction'], heading=True)}\n\n"
            last = i["jurisdiction"]
        md += f"### {esc(i['name'], heading=True)}\n\n"
        if i["dates"]:
            md += f"**Key dates:** {esc(i['dates'])}\n\n"
        for x in i["areas"]:
            md += f'- <span class="lvpill" style="--c:{levels[x["level"]]["color"]}">{x["level"]}</span> **{esc(x["area"])}.** {esc(x["text"])}\n'
        md += "\n"
    md += (f"<small>Source: OWASP State of Agentic AI Security and Governance, {esc(R['chapter'])}, CC BY-SA 4.0. The EU AI Act and DORA are also mapped article by article "
           f"to OWASP risks in the [framework crosswalk](frameworks.md).</small>\n")
    write(page, md)


def build_cheat_sheets() -> None:
    if not CHEATS:
        return
    page = "cheat-sheets.md"
    md = front("OWASP Cheat Sheets for AI security", "OWASP Cheat Sheet Series entries for AI agents, prompt injection, MCP and RAG, and the general sheets behind each control family.")
    md += "# :material-file-document-check-outline: OWASP Cheat Sheets for AI security\n\n"
    md += ("The [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/index.html) gives short, practical guidance on specific topics. "
           "These are the sheets most useful next to the AI risk lists. Each risk page in this guide also lists the sheets that cite it or cover the same components.\n\n")
    md += "## AI-specific cheat sheets\n\n" + '<div class="grid cards" markdown>\n\n'
    for sh in [x for x in CHEATS if x["ai"]]:
        cites = [canonical(c, None) for c in sh["cites"] if ID_RE.fullmatch(c)]
        links = ", ".join(f"[{c.split(':')[0]}]({rel(page, INDEX[c][1])})" for c in dict.fromkeys(cites) if c in INDEX)
        md += f"-   **[{esc(sh['title'])}]({sh['url']})**\n\n    ---\n\n    {esc(sh['summary'])}" + (f"\n\n    Cites: {links}" if links else "") + "\n\n"
    md += "</div>\n\n## By control family\n\n| Control family | Cheat sheets |\n|---|---|\n"
    fams = {c["id"]: c["name"] for c in EXPLORER_MODEL.get("controls", [])}
    for fid, name in fams.items():
        shs = [x for x in CHEATS if fid in x["controls"]]
        md += f"| {esc(name)} | " + " · ".join(f"[{esc(x['title'])}]({x['url']})" for x in shs) + " |\n"
    md += "\n<small>Cheat sheet content © OWASP Foundation contributors, CC BY-SA 4.0. Control-family assignment is this guide's editorial mapping.</small>\n"
    write(page, md)


# ============================================================================ nav
def nav() -> list:
    def guides(fam: str) -> list:
        return [{r["short"]: guide_path(r["id"])} for r in CATALOG["reports"] if r["family"] == fam and r["kind"] == "guide"]

    def top10(rid: str, label: str) -> dict:
        d = DATASETS[rid]
        return {label: [f"{TOP10_DIR[rid]}/index.md"] + [{f"{e['id'].split(':')[0]} {e['title']}": entry_path(rid, e)} for e in d["entries"]]}

    return [
        {"Home": "index.md"},
        {"Explorer ↗": EXPLORER_URL},
        {"Overview": ["landscape.md", "sdlc.md", "monitoring.md", "cheatsheet.md", "cheat-sheets.md", "crosswalk.md", "library.md", "projects.md"]},
        {"LLM Top 10": ["llm/index.md", top10("llm-top10-2026", "2026 edition"), top10("llm-top10-2025", "2025 edition"),
                        top10("llm-top10-2023", "2023/24 (v1.1)"), {"Evolution 2023 → 2026": "llm/evolution.md"}]},
        {"Agentic AI": ["agentic/index.md", top10("agentic-top10-2026", "Agentic Top 10 2026"),
                        top10("agentic-skills-top10-2026", "Agentic Skills Top 10"),
                        {"Threat taxonomy T1–T17": "agentic/threat-taxonomy.md"}, {"Exploits & incidents": "agentic/incidents.md"},
                        {"AIVSS scoring": "agentic/aivss.md"}] + guides("agentic")},
        {"MCP": ["mcp/index.md", top10("mcp-top10-2025", "MCP Top 10 (2025)")] + guides("mcp")},
        {"Data Security": ["data-security/index.md", top10("data-security-risks-2026", "Data Security Risks 2026")] + guides("data")},
        {"Governance": ["governance/index.md", "governance/grc.md", "governance/maturity.md", "governance/frameworks.md", "governance/regulations.md",
                        "governance/risk-register.md"] + guides("governance")},
        {"Red Teaming": ["red-teaming/index.md"] + guides("redteam")},
        {"Cloud": ["cloud/index.md", "cloud/azure.md", "cloud/aws.md"]},
        {"More": ["about.md"]},
    ]


def write_nav() -> None:
    text = MKDOCS_YML.read_text(encoding="utf-8")
    start, end = "# --- nav (generated by scripts/build_site.py) ---", "# --- end nav ---"
    block = start + "\n" + yaml.safe_dump({"nav": nav()}, sort_keys=False, allow_unicode=True, width=1000) + end
    text = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, text, flags=re.S)
    MKDOCS_YML.write_text(text, encoding="utf-8")


# ============================================================================ main
def main() -> int:
    for d in GENERATED_DIRS:
        shutil.rmtree(DOCS / d, ignore_errors=True)
    for f in GENERATED_FILES:
        (DOCS / f).unlink(missing_ok=True)

    for rid in TOP10_DIR:
        if rid in DATASETS:
            build_top10_index(rid)
    for r in CATALOG["reports"]:
        if r["kind"] == "guide" and r["id"] in DATASETS:
            build_guide(r["id"])
    for fam in FAMILIES:
        build_family_hub(fam)
    build_threat_taxonomy()
    build_incidents()
    build_crosswalk()
    build_llm_evolution()
    build_cheatsheet()
    build_home()
    build_landscape()
    build_library()
    build_projects()
    build_cloud()
    build_sdlc()
    build_cheat_sheets()
    build_monitoring()
    build_aivss_page()
    build_maturity_page()   # before the GRC hub, which links to these pages
    build_register_page()
    build_grc_pages()
    write_nav()
    n = sum(1 for _ in DOCS.rglob("*.md"))
    print(f"Generated site sources: {n} Markdown pages in {DOCS.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
