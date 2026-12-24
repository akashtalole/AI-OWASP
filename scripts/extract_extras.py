"""Extract the non-report sources: OWASP cheat sheets, the cloud vendors' mappings and the OWASP AI projects.

    python scripts/extract_extras.py            # uses cached web pages under repos/_web/
    python scripts/extract_extras.py --refresh  # re-download the vendor pages

Inputs
  repos/cheatsheetseries/            OWASP Cheat Sheet Series (CC BY-SA 4.0)
  repos/mcp-azure-security-guide/    Microsoft MCP Azure Security Guide (MIT)
  learn.microsoft.com                Zero Trust "Catalog of AI Defense Capabilities" (CC BY 4.0)
  docs.aws.amazon.com                "Security for agentic AI on AWS" (CC BY-SA 4.0)
  owasp.org/api/public/projects      OWASP project registry
  genai.owasp.org/wp-json            GenAI Security Project resources and initiatives
  genai-security-project.github.io   OWASP GenAI Security Project framework crosswalk (CC BY-SA 4.0)
  data/state-of-agentic-security.yml its global regulatory landscape appendix
  OWASP AI Maturity Assessment (PDF) its assessment worksheets and practice objectives (CC BY-SA 4.0)
  OWASP AIVSS reference calculator  metrics, lookup tables, BOD 26-04 table, CVSS v4.0 lookup, ASI examples
  sources/catalog.yml, sources/cloud.yml, sources/projects.yml, sources/grc.yml

Outputs
  data/cheatsheets.yml, data/cloud.yml, data/projects.yml, data/crosswalk.yml, data/regulations.yml, data/aima.yml, data/aivss.yml
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import sys
import time
from pathlib import Path

import requests
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import md_source  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
REPOS = ROOT / "repos"
WEB = REPOS / "_web"
DATA = ROOT / "data"
CATALOG = yaml.safe_load((ROOT / "sources" / "catalog.yml").read_text(encoding="utf-8"))
CLOUD = yaml.safe_load((ROOT / "sources" / "cloud.yml").read_text(encoding="utf-8"))
PROJECTS = yaml.safe_load((ROOT / "sources" / "projects.yml").read_text(encoding="utf-8"))
GRC = yaml.safe_load((ROOT / "sources" / "grc.yml").read_text(encoding="utf-8"))
AIVSS_CFG = yaml.safe_load((ROOT / "sources" / "aivss.yml").read_text(encoding="utf-8"))
UA = "Mozilla/5.0 (compatible; owasp-ai-visual-guide/1.0)"
LLM_ID = re.compile(r"\bLLM ?(\d{2})\b")


def text_only(md: str) -> str:
    """Inline Markdown to plain text, keeping link text and dropping the URLs."""
    return md_source.plain(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md))


def clip(text: str, limit: int) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    if len(text) <= limit:
        return text
    cut = text[:limit]
    m = re.search(r".*[.!?](?=\s)", cut)
    return m.group(0) if m and len(m.group(0)) > limit * 0.5 else cut.rsplit(" ", 1)[0].rstrip(",;:") + "…"


def fetch(url: str, dest: Path, refresh: bool) -> str:
    if dest.exists() and not refresh:
        return dest.read_text(encoding="utf-8")
    for attempt in range(4):
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=60)
            r.raise_for_status()
            text = r.content.decode("utf-8", errors="replace")  # servers omit the charset; the pages are UTF-8
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8")
            return text
        except requests.RequestException as exc:
            if attempt == 3:
                raise
            print(f"  ! {exc} - retrying", file=sys.stderr)
            time.sleep(2 ** attempt)
    return ""


# ----------------------------------------------------------------------------- cheat sheets
def extract_cheatsheets() -> dict:
    cfg = CATALOG["cheatsheets"]
    root = REPOS / cfg["repo"] / "cheatsheets"
    out = []
    for s in cfg["sheets"]:
        path = root / f"{s['file']}_Cheat_Sheet.md"
        text = path.read_text(encoding="utf-8")
        title = re.search(r"^#\s+(.+)$", text, re.M).group(1).strip()
        secs = re.split(r"^##\s+", text, flags=re.M)
        intro_block = next((b for b in secs[1:] if b.lower().startswith(("introduction", "overview", "purpose"))), secs[0])
        paras = [p for p in re.split(r"\n\s*\n", intro_block.split("\n", 1)[-1] if intro_block is not secs[0] else intro_block)
                 if p.strip() and not p.lstrip().startswith(("#", "|", "-", "*", "!", "<", "```", ">"))]
        summary = clip(md_source.plain(paras[0]) if paras else "", 320)
        cited = sorted(set(re.findall(r"\b(?:LLM\d{2}(?::20\d\d)?|ASI\d{2}|MCP\d{2}(?::2025)?|DSGAI\d{2}|AST\d{2})\b", text)))
        out.append({
            "id": s["file"], "title": title.replace(" Cheat Sheet", "").replace(" Cheatsheet", "").strip(),
            "url": cfg["site"] + s["file"] + "_Cheat_Sheet.html", "ai": bool(s.get("ai")),
            "summary": summary, "cites": cited, "controls": s.get("controls", []), "comps": s.get("comps", []),
        })
    return {"source": cfg["index"], "license": "CC BY-SA 4.0", "extracted": dt.date.today().isoformat(), "sheets": out}


# ----------------------------------------------------------------------------- Azure: MCP guide
def extract_azure_mcp() -> dict:
    src = CLOUD["sources"]["azure-mcp"]
    root = REPOS / "mcp-azure-security-guide" / "docs"
    risks = yaml.safe_load((root / "data" / "risks.yml").read_text(encoding="utf-8"))
    svc = yaml.safe_load((root / "data" / "azure_services.yml").read_text(encoding="utf-8"))
    incidents = yaml.safe_load((root / "data" / "incidents.yml").read_text(encoding="utf-8"))["incidents"]
    services = {s["id"]: {"name": s["name"], "short": s.get("short", s["name"]), "url": s["url"], "category": s["category"]} for s in svc["services"]}
    caps = {c["id"]: c for c in svc["capabilities"]}
    status = {s["id"]: s["label"] for s in svc["statuses"]}
    levels = {c["id"]: {"label": c["label"], "definition": c["definition"]} for c in risks["coverage_levels"]}

    def resolve(text: str) -> str:
        text = re.sub(r"\[\[svc:([\w-]+)\]\]", lambda m: services.get(m.group(1), {}).get("name", m.group(1)), text)
        text = re.sub(r"\[\[cap:([\w-]+)\]\]", lambda m: caps.get(m.group(1), {}).get("name", m.group(1)), text)
        text = re.sub(r"\[\[status:([\w-]+)\]\]", lambda m: status.get(caps.get(m.group(1), {}).get("status", ""), ""), text)
        return md_source.plain(text)

    out = []
    for r in risks["risks"]:
        page = (root / r["page"]).read_text(encoding="utf-8")
        take = re.search(r"^## Key takeaways\s*\n(.*?)(?=^## )", page, re.M | re.S)
        bullets = [resolve(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", b)) for b in re.findall(r"^- (.+)$", take.group(1), re.M)] if take else []
        sol = re.search(r"^## The Azure solution\s*\n(.*?)(?=^\*\*|^## |^See )", page, re.M | re.S)
        rows = []
        for row in md_source.parse_table(sol.group(1).splitlines() if sol else []):
            if len(row) < 3:
                continue
            sv = re.search(r"\[\[svc:([\w-]+)\]\]", row[1])
            cp = re.search(r"\[\[status:([\w-]+)\]\]", row[2])
            cap = caps.get(cp.group(1)) if cp else None
            rows.append({"control": md_source.plain(row[0]), "service": sv.group(1) if sv else "",
                         "status": status.get(cap["status"], "") if cap else "", "layer": md_source.plain(row[3]) if len(row) > 3 else "",
                         "source": cap.get("source", "") if cap else ""})
        cw = r.get("crosswalk", {})
        out.append({
            "id": f"{r['id']}:2025", "title": r["title"], "coverage": r["coverage"], "summary": r["summary"],
            "url": src["url"] + r["page"][:-3] + "/", "services": r["services"], "takeaways": bullets, "solution": rows,
            "crosswalk": {
                "llm2025": [f"{x}:2025" for x in cw.get("llm2025", {}).get("primary", []) + cw.get("llm2025", {}).get("secondary", [])],
                "llm2026": [f"{x}:2026" for x in cw.get("llm2026", {}).get("primary", []) + cw.get("llm2026", {}).get("secondary", [])],
                "asi": cw.get("asi2026", {}).get("primary", []),
            },
            "incidents": [{"title": i["title"], "date": str(i["date"]), "kind": i["kind"], "url": (i.get("sources") or [{}])[0].get("url", "")}
                          for i in incidents if r["id"] in i.get("risks", [])],
        })
    return {"risks": out, "services": services, "levels": levels, "spec_version": risks.get("spec_version", "")}


# ----------------------------------------------------------------------------- Azure: Zero Trust AI defense catalog
def learn_to_md(page: str) -> str:
    m = re.search(r'<div class="content[^"]*"[^>]*>(.*)<div[^>]*id="ms--inline-notifications"', page, re.S) or re.search(r"<main.*?</main>", page, re.S)
    b = m.group(0) if m else page
    b = re.sub(r"<script.*?</script>|<style.*?</style>|<nav.*?</nav>", "", b, flags=re.S)
    b = re.sub(r"<h([1-4])[^>]*>(.*?)</h\1>", lambda x: "\n\n" + "#" * int(x.group(1)) + " " + x.group(2) + "\n", b, flags=re.S)
    b = re.sub(r"<li[^>]*>", "\n- ", b)
    b = re.sub(r"<p[^>]*>", "\n\n", b)
    b = re.sub(r"<strong>(.*?)</strong>", r"**\1**", b, flags=re.S)
    b = re.sub(r"<[^>]+>", "", b)
    b = html.unescape(b)
    b = re.sub(r"[ \t]+", " ", b)
    b = re.sub(r"\n\s*\n\s*\n+", "\n\n", b)
    b = re.sub(r"\n- \s*\n+", "\n- ", b)
    return b


def md_section(md: str, heading: str) -> str:
    m = re.search(r"^##\s+" + re.escape(heading) + r"\s*$(.*?)(?=^##\s|\Z)", md, re.M | re.S)
    return m.group(1).strip() if m else ""


def extract_azure_ai(refresh: bool) -> list[dict]:
    src = CLOUD["sources"]["azure-ai"]
    out = []
    for i, slug in enumerate(src["pages"], 1):
        url = src["base"] + slug
        md = learn_to_md(fetch(url, WEB / "azure-ai" / f"{slug}.html", refresh))
        title = re.search(r"^#\s+\d+\.\s+(.+)$", md, re.M).group(1).strip()
        defends = clip(text_only(md_section(md, "What this group defends against")), 360)
        core = [[t.strip().rstrip(":"), clip(text_only(x), 300)]
                for t, x in re.findall(r"^- \*\*(.+?)\*\*\s*(.+)$", md_section(md, "Core capabilities"), re.M)]
        tech = []
        for line in re.findall(r"^- \*\*(.+?)$", md_section(md, "Which technologies do we use?"), re.M):
            m = re.match(r"(.+?)\*\*\s*[—–-]\s*(.+)", line)
            if m:
                tech.append({"name": m.group(1).strip(), "desc": clip(text_only(m.group(2)), 220)})
        fw = md_section(md, "Framework mapping")
        owasp = re.search(r"OWASP Top 10[^\n]*?\(2025\)\*?\*?:?\s*(.+?)(?:\n\n|$)", fw, re.S)
        owasp_text = text_only(owasp.group(1)) if owasp else ""
        head = re.split(r"\b(?:with supporting|supporting relevance|also|and to a lesser)\b", owasp_text, maxsplit=1)[0]
        primary = sorted({f"LLM{x}:2025" for x in LLM_ID.findall(head)})
        allids = sorted({f"LLM{x}:2025" for x in LLM_ID.findall(owasp_text)})
        out.append({
            "id": slug, "num": i, "title": title, "url": url, "defends": defends, "core": core, "tech": tech,
            "owasp": allids, "primary": primary, "owasp_note": clip(owasp_text, 420),
            "atlas": sorted(set(re.findall(r"AML\.M\d{4}", fw))),
        })
    return out


# ----------------------------------------------------------------------------- AWS: Prescriptive Guidance
def extract_aws_ai(refresh: bool) -> dict:
    src = CLOUD["sources"]["aws-ai"]
    practices = []
    areas = []
    for slug in src["pages"]:
        url = src["base"] + slug + ".html"
        md = fetch(src["base"] + slug + ".md", WEB / "aws-ai" / f"{slug}.md", refresh)
        area = re.search(r"^#\s+(\d+)\.\s+(.+?)(?: for agentic AI systems on AWS| on AWS)?\s*$", md, re.M)
        areas.append({"num": int(area.group(1)), "title": area.group(2).strip(), "url": url})
        for m in re.finditer(r"^##\s+(\d+\.\d+)\s+(.+?)\s*\((AI-specific|General)\)\s*\n<a name=\"([\w-]+)\"></a>\s*\n(.*?)(?=^##\s|\Z)", md, re.M | re.S):
            body = m.group(5)
            svcs = []
            for text, href in re.findall(r"\[([^\]]+)\]\((https://(?:docs\.)?aws\.amazon\.com/[^)\s]+)\)", body):
                t = md_source.plain(text)
                if re.match(r"(Amazon|AWS)\b", t) and len(t) < 60 and t not in svcs:
                    svcs.append(t)
            practices.append({
                "id": m.group(1), "title": m.group(2).strip(), "kind": m.group(3), "area": int(m.group(1).split(".")[0]),
                "url": f"{url}#{m.group(4)}", "summary": clip(text_only(body.split("\n\n")[0]), 320), "services": svcs,
            })
    mapping = {}
    md = fetch(src["base"] + src["mapping"] + ".md", WEB / "aws-ai" / f"{src['mapping']}.md", refresh)
    for m in re.finditer(r"^##\s+LLM(\d{2})\s+(.+?)\s*\n(.*?)(?=^##\s|\Z)", md, re.M | re.S):
        rows = re.findall(r"^\+\s+\[(\d+\.\d+)[^\]]*\]\([^)]*\)\s*[–—-]\s*(.+)$", m.group(3), re.M)
        mapping[f"LLM{m.group(1)}:2025"] = [{"practice": p, "why": w.strip()} for p, w in rows]
    return {"areas": sorted(areas, key=lambda a: a["num"]), "practices": practices, "mapping": mapping,
            "mapping_url": src["base"] + src["mapping"] + ".html"}


# ----------------------------------------------------------------------------- OWASP AI projects
# Words that suggest a registry entry is about AI; used only to flag projects nobody has reviewed.
AI_HINT = re.compile(r"\b(ai|llms?|genai|gen ai|generative|machine[- ]learning|ml|mcp|agents?|agentic|neural|prompts?|"
                     r"chatbots?|rag|deep learning|aibom|neocloud|robot\w*|model context protocol)\b", re.I)
PLACEHOLDER = re.compile(r"^OWASP .+ - An OWASP (?:\w+ )?project\.?$", re.I)


def html_text(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def repo_url(url: str) -> str:
    """GitHub links in the registry point at issues, wikis or releases: keep the repository (or organisation)."""
    m = re.match(r"https?://github\.com/([^/\s]+)(?:/([^/#?\s]+))?", url or "", re.I)
    if not m:
        return url or ""
    repo = re.sub(r"\.git$", "", m.group(2) or "")
    return f"https://github.com/{m.group(1)}" + (f"/{repo}" if repo else "")


def fetch_json(url: str, dest: Path, refresh: bool):
    return json.loads(fetch(url, dest, refresh))


def extract_genai(refresh: bool) -> dict:
    cfg = PROJECTS["genai"]
    api = cfg["api"]
    terms = {}
    for tax in ("initiative_name", "resource-item", "language"):
        rows = fetch_json(f"{api}{tax}?per_page=100&_fields=id,slug,name,count", WEB / "genai" / f"{tax}.json", refresh)
        terms[tax] = {r["id"]: r["slug"] for r in rows}
    fields = "id,slug,link,title,date,excerpt,initiative_name,resource-item,language"
    resources, page = [], 1
    while True:
        try:
            batch = fetch_json(f"{api}resource?per_page=100&page={page}&_fields={fields}", WEB / "genai" / f"resources-{page}.json", refresh)
        except requests.HTTPError:
            break  # WordPress answers 400 past the last page
        resources += batch
        if len(batch) < 100:
            break
        page += 1
    reports = {r["page"].rstrip("/"): r["id"] for r in CATALOG["reports"]}
    known = {i["term"] for i in cfg["initiatives"]}
    out, translations = [], 0
    for r in sorted(resources, key=lambda x: x["date"], reverse=True):
        langs = {terms["language"].get(i) for i in r.get("language", [])}
        if langs and "english" not in langs:
            translations += 1
            continue
        kinds = [terms["resource-item"].get(i) for i in r.get("resource-item", [])]
        inits = [t for t in (terms["initiative_name"].get(i) for i in r.get("initiative_name", [])) if t]
        for t in inits:
            if t not in known:
                print(f"  ! GenAI initiative term {t!r} is not in sources/projects.yml", file=sys.stderr)
        summary = cfg.get("summaries", {}).get(r["slug"]) or clip(html_text(r["excerpt"]["rendered"]), 300)
        out.append({
            "slug": r["slug"], "title": html_text(r["title"]["rendered"]), "url": r["link"], "date": r["date"][:10],
            "type": cfg["types"].get(kinds[0], "Other") if kinds else "Other", "initiatives": inits,
            "summary": re.sub(r"\s+", " ", summary).strip(), "report": reports.get(r["link"].rstrip("/"), ""),
        })
    inits = []
    for i in cfg["initiatives"]:
        mine = [r for r in out if i["term"] in r["initiatives"]]
        inits.append({**i, "resources": len(mine), "reports": [r["report"] for r in mine if r["report"]]})
    return {"initiatives": inits, "resources": out, "translations": translations}


def extract_projects(refresh: bool) -> dict:
    cfg = PROJECTS
    registry = fetch_json(cfg["registry"]["api"], WEB / "owasp" / "projects.json", refresh)["projects"]
    by_slug = {p["slug"]: p for p in registry}
    report_ids = {r["id"] for r in CATALOG["reports"]}
    groups = {g["id"] for g in cfg["groups"]}
    out, problems = [], []
    for e in cfg["projects"]:
        p = by_slug.get(e["slug"])
        if not p:
            problems.append(f"{e['slug']}: not in the owasp.org registry (renamed or removed?) - skipped")
            continue
        for t in e.get("topics", []):
            if t not in cfg["topics"]:
                problems.append(f"{e['slug']}: unknown topic {t!r}")
        if e["group"] not in groups or e["focus"] not in cfg["focus"]:
            problems.append(f"{e['slug']}: unknown group or focus")
        for rid in e.get("reports", []):
            if rid not in report_ids:
                problems.append(f"{e['slug']}: unknown report {rid!r}")
        official = html_text(p.get("description"))
        tier = p.get("project_type") or "other"
        if official and not PLACEHOLDER.match(official):
            desc, src = clip(official, 420), "owasp.org"
            if e.get("summary"):
                problems.append(f"{e['slug']}: owasp.org now has a description; the editorial summary is unused")
        elif e.get("summary"):
            desc, src = re.sub(r"\s+", " ", e["summary"]).strip(), "editorial"
        else:
            desc, src = cfg["empty_note"].format(tier=cfg["tiers"].get(tier, {}).get("name", tier).lower()), "none"
        title = html_text(p["title"])
        out.append({
            "slug": p["slug"], "title": title, "name": re.sub(r"^OWASP\s+", "", title),
            "tier": tier, "category": p.get("category") or "", "featured": bool(p.get("is_featured")),
            "listed": (p.get("created_at") or "")[:10],
            "desc": desc, "desc_src": src,
            "url": cfg["registry"]["page"].format(slug=p["slug"]),
            "github": repo_url(e.get("github") or p.get("github_url")),
            "website": e.get("website") or p.get("website_url") or "",
            "docs": e["docs"] if "docs" in e else (p.get("documentation_url") or ""),
            "group": e["group"], "focus": e["focus"], "topics": e.get("topics", []),
            "reports": e.get("reports", []), "guide": e.get("guide"), "explorer": e.get("explorer", ""),
        })
    seen = {e["slug"] for e in cfg["projects"]} | set(cfg.get("exclude", []))
    unreviewed = sorted(p["slug"] for p in registry if p["slug"] not in seen and
                        AI_HINT.search(" ".join([p["title"], html_text(p.get("description")), p.get("category") or ""])))
    for msg in problems:
        print(f"  ! projects: {msg}", file=sys.stderr)
    if unreviewed:
        print(f"  ! projects: {len(unreviewed)} unreviewed registry entries mention AI - add them to "
              f"sources/projects.yml `projects` or `exclude`: {', '.join(unreviewed)}", file=sys.stderr)
    return {
        "extracted": dt.date.today().isoformat(), "registry_total": len(registry),
        "registry": cfg["registry"], "projects": out, "unreviewed": unreviewed,
        "genai": extract_genai(refresh),
    }


# ----------------------------------------------------------------------------- GRC: framework crosswalk
def _js_array(text: str, var: str):
    """The JSON value assigned to window.<var> in a generated .js data file (read as data, never run)."""
    key = "window." + var + " = "
    return json.loads(text[text.index(key) + len(key):text.rindex(";")])


def extract_crosswalk(refresh: bool) -> dict:
    cfg = GRC["crosswalk"]
    data_js = fetch(cfg["data"], WEB / "crosswalk" / "data.js", refresh)
    reg_js = fetch(cfg["registry"], WEB / "crosswalk" / "frameworks-registry.js", refresh)
    entries = _js_array(data_js, "CROSSWALK_DATA")
    registry = _js_array(reg_js, "CROSSWALK_FRAMEWORKS")
    version = re.search(r"Source: OWASP GenAI Crosswalk (v[\w.]+)", data_js)
    restricted = set(cfg["restricted"])
    by_name = {f["name"]: f for f in registry}
    frameworks, risks, problems = [], {}, []
    counts: dict = {}
    for e in entries:
        suffix = cfg["lists"].get(e["source_list"])
        if suffix is None:
            problems.append(f"crosswalk: unknown list {e['source_list']} ({e['id']})")
            continue
        rid = e["id"] + suffix
        rows = []
        for m in e["mappings"]:
            f = by_name.get(m["framework"])
            if not f:
                problems.append(f"crosswalk: {m['framework']} is not in the framework registry")
                continue
            reviewed = m.get("confidence") not in (None, "unreviewed") or bool(m.get("reviewed_by"))
            row = {"f": f["id"], "c": str(m["control_id"]), "t": m.get("tier", ""), "r": 1 if reviewed else 0}
            if m.get("scope") and m["scope"] != "Both":
                row["s"] = m["scope"]
            if f["id"] not in restricted:  # licence rule: restricted frameworks carry an id and a link only
                if m.get("control_name"):
                    row["n"] = clip(m["control_name"], 140)
                if m.get("notes"):
                    row["why"] = clip(m["notes"], 160)
                if m.get("url"):
                    row["u"] = m["url"]
            rows.append(row)
            counts[f["id"]] = counts.get(f["id"], 0) + 1
        risks[rid] = {"name": e["name"], "severity": e.get("severity", ""), "mappings": rows}
    for f in registry:
        frameworks.append({
            "id": f["id"], "name": f["name"], "short": f.get("short_name") or f["name"], "version": str(f.get("version", "")),
            "url": f.get("url", ""), "license": f.get("license", ""), "publisher": f.get("publisher", ""),
            "category": f.get("category", ""), "restricted": f["id"] in restricted, "mappings": counts.get(f["id"], 0),
        })
    for msg in problems:
        print(f"  ! {msg}", file=sys.stderr)
    return {
        "extracted": dt.date.today().isoformat(), "version": version.group(1) if version else "",
        "source": {k: cfg[k] for k in ("name", "site", "repo", "resource", "license")},
        "frameworks": frameworks, "risks": risks,
    }


# ----------------------------------------------------------------------------- GRC: regulatory landscape
def extract_regulations() -> dict:
    cfg = GRC["regulations"]
    rep = yaml.safe_load((DATA / f"{cfg['report']}.yml").read_text(encoding="utf-8"))
    ch = next(c for c in rep["chapters"] if c["title"] == cfg["chapter"])
    levels = "|".join(cfg["levels"])
    area_re = re.compile(r"^(.+?)\s*\((" + levels + r")\)$")
    instruments, unknown = [], set()
    for sec in ch["sections"]:
        jur = next((v for k, v in cfg["jurisdictions"].items() if sec["title"].startswith(k)), None)
        if not jur:
            continue
        cur = None
        for pt in sec.get("points", []):
            label, text_ = (pt.get("label") or "").strip(), (pt.get("text") or "").strip()
            m = re.match(r"^(\d+)\.\s+(.+)$", label)
            if m:
                cur = {"jurisdiction": jur, "name": m.group(2).strip(), "dates": "", "areas": []}
                if text_.startswith("Key Dates:"):
                    cur["dates"] = text_[len("Key Dates:"):].strip()
                instruments.append(cur)
                continue
            a = area_re.match(label)
            if a and cur:
                if a.group(1) not in cfg["areas"]:
                    unknown.add(a.group(1))
                cur["areas"].append({"area": a.group(1), "level": a.group(2), "text": text_})
    if unknown:
        print(f"  ! regulations: areas not in sources/grc.yml: {sorted(unknown)}", file=sys.stderr)
    return {"report": cfg["report"], "chapter": cfg["chapter"], "page": ch.get("page"), "instruments": instruments}


# ----------------------------------------------------------------------------- GRC: OWASP AI Maturity Assessment
def fetch_binary(url: str, dest: Path, refresh: bool) -> Path:
    if dest.exists() and not refresh:
        return dest
    for attempt in range(4):
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=120)
            r.raise_for_status()
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(r.content)
            return dest
        except requests.RequestException as exc:
            if attempt == 3:
                raise
            print(f"  ! {exc} - retrying", file=sys.stderr)
            time.sleep(2 ** attempt)
    return dest


def dehyphen(text: str) -> str:
    """Rejoin words the PDF split at a line end ("Decision- Making" -> "Decision-Making")."""
    text = re.sub(r"(\w)\u2010 (?=\w)", r"\1", text)  # a soft line-break hyphen ("tradition\u2010 al")
    return re.sub(r"([A-Za-z])- (?!(?:and|or|to)\b)(?=[A-Za-z])", r"\1-", text)  # keeps "short- and long-term"


def first_sentences(text: str, limit: int) -> str:
    """Whole sentences up to about `limit` characters (at least one)."""
    out = ""
    for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z])", text):
        if out and len(out) + len(sent) + 1 > limit:
            break
        out = (out + " " + sent).strip()
    return out if len(out) <= limit + 200 else clip(out, limit)


def extract_aima(refresh: bool) -> dict:
    import pdfplumber
    cfg = GRC["aima"]
    pdf_path = fetch_binary(cfg["pdf"], WEB / "aima" / "OWASP-AIMA.pdf", refresh)
    practices = [(d, p) for d, ps in cfg["domains"].items() for p in ps]
    with pdfplumber.open(pdf_path) as pdf:
        texts = [pg.extract_text() or "" for pg in pdf.pages]
        start = next(i for i, t in enumerate(texts) if i > 5 and "Assessment Worksheet" in t and re.search(r"^4\.1 ", t, re.M))
        end = next(i for i, t in enumerate(texts) if i > start and re.search(r"^5(\.1)? (Appendix|Glossary)", t, re.M))
        tables = []
        for i in range(start, end + 1):
            page = pdf.pages[i]
            found = [t for t in page.find_tables() if t.rows and (t.extract()[0][0] or "").startswith("Maturity Level")]
            for n, ft in enumerate(found):
                tb = ft.extract()
                header = [" ".join((c or "").split()) for c in tb[0]]
                first = " ".join((tb[1][0] or "").split()) if len(tb) > 1 else ""
                # A table continued on the next page repeats the header but does not start at Level 1.
                # (Several practices share stream names, so the header alone does not identify a table.)
                if tables and tables[-1]["header"] == header and first != "Level 1":
                    cur = tables[-1]
                else:
                    cur = {"header": header, "rows": []}
                    tables.append(cur)
                body = [[" ".join((c or "").split()) for c in row] for row in tb[1:]]
                if n == len(found) - 1:  # the last level of a page can fall outside the ruling: read the words below it
                    cols = [c[0] for c in ft.rows[0].cells if c] + [ft.bbox[2]]
                    words = [w for w in page.within_bbox((ft.bbox[0], ft.bbox[3] + 1, ft.bbox[2], page.height - 60)).extract_words()]
                    if words:
                        cells = ["", "", ""]
                        for w in sorted(words, key=lambda w: (round(w["top"]), w["x0"])):
                            k = max(j for j in range(3) if w["x0"] >= cols[j] - 2)
                            cells[k] = (cells[k] + " " + w["text"]).strip()
                        body.append(cells)
                for cells in body:
                    if not cells[0] and cur["rows"]:
                        if not any(cur["rows"][-1][1:3]):  # a level label at the foot of one page, its questions on the next
                            cur["rows"][-1] = [cur["rows"][-1][0]] + cells[1:3]
                        elif any(c[:1].isupper() for c in cells[1:]):  # a new level whose label was lost
                            cells[0] = f"Level {int(cur['rows'][-1][0].split()[-1]) + 1}"
                            cur["rows"].append(cells)
                        else:  # wrapped text of the previous level
                            cur["rows"][-1] = [a + (" " + b if b else "") if k else a for k, (a, b) in enumerate(zip(cur["rows"][-1], cells))]
                    elif cells[0].startswith("Level"):
                        cur["rows"].append(cells)
    if len(tables) != len(practices):
        raise SystemExit(f"AIMA: found {len(tables)} worksheet tables, expected {len(practices)} practices")
    body = "\n".join(texts[8:start])
    domains: dict = {}
    for (dom, name), tb in zip(practices, tables):
        levels = sorted(tb["rows"], key=lambda r: r[0])
        if [r[0] for r in levels] != ["Level 1", "Level 2", "Level 3"] or any(not q for r in levels for q in r[1:3]):
            raise SystemExit(f"AIMA {name}: worksheet rows are {[r[0] for r in levels]}")
        sec = re.search(r"^3\.\d\.\d " + re.escape(name) + r"\s*$(.*?)(?=^3\.\d(?:\.\d)? |\Z)", body, re.M | re.S)
        purpose, objectives = "", []
        if sec:
            seg = sec.group(1)
            m = re.search(r"\nObjectives?\n", seg)
            pre, rest = (seg[:m.start()], seg[m.end():]) if m else (seg, "")
            purpose = first_sentences(dehyphen(" ".join(re.sub(r"Page \d+", " ", pre).split())), 480)
            obj_text = " ".join(re.sub(r"Page \d+", " ", rest.split("\nStreams")[0]).split())
            objectives = [dehyphen(o.strip()) for o in re.split(r"(?:^|\s)(?:\d\.|•)\s", obj_text) if o.strip()]
        domains.setdefault(dom, []).append({
            "name": name, "purpose": purpose, "objectives": objectives,
            "streams": [dehyphen(re.sub(r"^Stream [AB]:\s*", "", h)) for h in tb["header"][1:3]],
            "levels": [[dehyphen(q) for q in r[1:3]] for r in levels],
        })
    return {"name": cfg["name"], "version": cfg["version"], "published": str(cfg["published"]), "page": cfg["page"], "pdf": cfg["pdf"],
            "license": cfg["license"], "extracted": dt.date.today().isoformat(),
            "domains": [{"name": d, "practices": ps} for d, ps in domains.items()]}


# ----------------------------------------------------------------------------- OWASP AIVSS
AIVSS_FILES = ["aivss_calc/ai_metrics.py", "aivss_calc/lookup.py", "aivss_calc/decision.py", "aivss_calc/versions.py",
               "aivss_calc/data/cvss_v4_lookup.json", "examples/asi-top10-summary.json", "THIRD_PARTY_NOTICES.md"] + \
              [f"examples/asi{n:02d}-example.json" for n in range(1, 11)]


def py_constants(path: Path, names: list[str]) -> dict:
    """Module-level literal constants of a Python file, read with ast.literal_eval (the file is never executed)."""
    import ast
    tree = ast.parse(path.read_text(encoding="utf-8"))
    out = {}
    for node in tree.body:
        targets = [node.target] if isinstance(node, ast.AnnAssign) else node.targets if isinstance(node, ast.Assign) else []
        for t in targets:
            if isinstance(t, ast.Name) and t.id in names and node.value is not None:
                out[t.id] = ast.literal_eval(node.value)
    missing = [n for n in names if n not in out]
    if missing:
        raise SystemExit(f"AIVSS: {path.name} no longer defines {', '.join(missing)}")
    return out


def extract_aivss(refresh: bool) -> dict:
    cfg = AIVSS_CFG
    base = WEB / "aivss"
    for f in AIVSS_FILES:
        fetch_binary(cfg["raw"] + f, base / f, refresh)
    order = ["LC", "CP", "AP", "RH", "ES"]
    m = py_constants(base / "aivss_calc/ai_metrics.py", [f"{k}_VALUES" for k in order] + [
        "AGENTIC_METRIC_NAMES", "AGENTIC_METRIC_SUMMARIES", "AGENTIC_EFFECT_CLASS_LABELS", "UPLIFT_TABLE", "AGENTIC_METRIC_ORDER"])
    if list(m["AGENTIC_METRIC_ORDER"]) != order:
        raise SystemExit(f"AIVSS: metric order changed to {m['AGENTIC_METRIC_ORDER']}")
    lk = py_constants(base / "aivss_calc/lookup.py", ["TABLE_12", "_BAND_EDGES_TENTHS"])
    dc = py_constants(base / "aivss_calc/decision.py", ["TIMELINE_LABELS", "TIMELINE_URGENCY", "BOD_2604_TABLE", "BOD_2604_DIRECTIVE_URL", "SSVC_METHODOLOGY_URL"])
    vs = py_constants(base / "aivss_calc/versions.py", ["SPEC_VERSION", "CALCULATOR_VERSION", "RUBRIC_VERSION"])
    lookup = json.loads((base / "aivss_calc/data/cvss_v4_lookup.json").read_text(encoding="utf-8"))
    if len(lookup) != 270:
        raise SystemExit(f"AIVSS: CVSS v4.0 lookup has {len(lookup)} MacroVectors, expected 270")
    notice = (base / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    bsd = re.search(r"(Copyright \(c\).*?SUCH DAMAGE\.)", notice, re.S)
    if not bsd:
        raise SystemExit("AIVSS: the BSD notice for the CVSS lookup data was not found")
    summary = {x["asi"]: x for x in json.loads((base / "examples/asi-top10-summary.json").read_text(encoding="utf-8"))}
    examples = []
    for n in range(1, 11):
        ex = json.loads((base / f"examples/asi{n:02d}-example.json").read_text(encoding="utf-8"))
        sm = summary[ex["risk_category"]]
        ev = ex.get("evidence") or {}
        rung = next((k for k in ("cisa_kev", "vulnrichment_active", "reported_exploitation", "observed_local", "poc") if ev.get(k)), "none")
        examples.append({
            "asi": ex["risk_category"], "name": sm["name"], "title": ex["title"], "summary": ex["summary"],
            "cvss_vector": ex["cvss_vector"], "aivss_vector": ex["aivss_vector"],
            "decision": {"kev": bool(ev.get("cisa_kev")), "exposed": bool(ex["publicly_exposed"]), "automatable": bool(ex["automatable"]),
                         "impact": ex["technical_impact"], "evidence": rung},
            "expected": {"cvss_score": sm["cvss_score"], "nomenclature": sm["cvss_nomenclature"], "class": sm["agentic_effect_class"],
                         "u": sm["agentic_uplift_u"], "u_min": sm["u_min"], "u_max": sm["u_max"], "aivss": sm["aivss"], "band": sm["aivss_band"],
                         "bod": sm["bod_timeline"], "aivss_timeline": sm["experimental_aivss_timeline"], "overlay": sm["overlay_triggered"]},
        })
    metrics = [{"id": k, "name": m["AGENTIC_METRIC_NAMES"][k], "summary": " ".join(m["AGENTIC_METRIC_SUMMARIES"][k].split()),
                "role": "uplift" if k == "ES" else "classifying",
                "values": [{"v": v, "label": lab, "desc": " ".join(desc.split())} for v, (lab, desc) in m[f"{k}_VALUES"].items()]}
               for k in order]
    return {
        "name": cfg["name"], "version": vs["SPEC_VERSION"], "calculator_version": vs["CALCULATOR_VERSION"], "rubric_version": vs["RUBRIC_VERSION"],
        "published": str(cfg["published"]), "extracted": dt.date.today().isoformat(),
        "metrics": metrics,
        "effect_classes": m["AGENTIC_EFFECT_CLASS_LABELS"],
        "table_u": m["UPLIFT_TABLE"],
        "table_aivss": lk["TABLE_12"],
        "band_edges_tenths": [list(x) for x in lk["_BAND_EDGES_TENTHS"]],
        "timelines": {"labels": dc["TIMELINE_LABELS"], "urgency": list(dc["TIMELINE_URGENCY"]), "directive": dc["BOD_2604_DIRECTIVE_URL"], "ssvc": dc["SSVC_METHODOLOGY_URL"],
                      "bod": [{"kev": k[0], "exposed": k[1], "automatable": k[2], "impact": k[3], "timeline": v} for k, v in dc["BOD_2604_TABLE"].items()]},
        "cvss_lookup": {k: float(v) for k, v in sorted(lookup.items())},
        "cvss_notice": " ".join(bsd.group(1).split()),
        "examples": examples,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--refresh", action="store_true", help="re-download vendor web pages")
    args = ap.parse_args()
    DATA.mkdir(exist_ok=True)
    header = "# Generated by scripts/extract_extras.py - do not edit by hand.\n"

    cs = extract_cheatsheets()
    (DATA / "cheatsheets.yml").write_text(
        header + "# Source: OWASP Cheat Sheet Series (CC BY-SA 4.0). controls/comps are editorial (sources/catalog.yml).\n"
        + yaml.safe_dump(cs, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    print(f"cheatsheets: {len(cs['sheets'])} sheets ({sum(1 for s in cs['sheets'] if s['ai'])} AI-specific, "
          f"{sum(1 for s in cs['sheets'] if s['cites'])} cite risk ids)")

    azure_mcp = extract_azure_mcp()
    azure_ai = extract_azure_ai(args.refresh)
    aws_ai = extract_aws_ai(args.refresh)
    cloud = {
        "extracted": dt.date.today().isoformat(),
        "sources": CLOUD["sources"],
        "azure": {"mcp": azure_mcp, "capabilities": azure_ai},
        "aws": aws_ai,
    }
    (DATA / "cloud.yml").write_text(
        header + "# Sources: Microsoft MCP Azure Security Guide (MIT); Microsoft Learn Zero Trust AI defense catalog (CC BY 4.0);\n"
        "# AWS Prescriptive Guidance, Security for agentic AI on AWS (CC BY-SA 4.0). Excerpts and links only.\n"
        + yaml.safe_dump(cloud, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    print(f"cloud: Azure MCP {len(azure_mcp['risks'])} risks / {len(azure_mcp['services'])} services; "
          f"Azure AI {len(azure_ai)} capability families; AWS {len(aws_ai['practices'])} practices, "
          f"{len(aws_ai['mapping'])} LLM risks mapped")

    cw = extract_crosswalk(args.refresh)
    (DATA / "crosswalk.yml").write_text(
        header + "# Source: OWASP GenAI Security Project crosswalk (CC BY-SA 4.0), " + cw["source"]["site"] + "\n"
        "# Keys: f framework, c control id, n control name, why mapping note, t tier, s scope, r reviewed (1) or not (0), u link.\n"
        "# Frameworks marked restricted carry only an id, as the crosswalk's licence rules require.\n"
        + yaml.safe_dump(cw, sort_keys=False, allow_unicode=True, width=200, default_flow_style=None), encoding="utf-8")
    n_map = sum(len(r["mappings"]) for r in cw["risks"].values())
    print(f"crosswalk {cw['version']}: {len(cw['risks'])} risks, {len(cw['frameworks'])} frameworks, {n_map} mappings "
          f"({sum(1 for r in cw['risks'].values() for m in r['mappings'] if m['r'])} reviewed)")
    rg = extract_regulations()
    (DATA / "regulations.yml").write_text(
        header + "# Source: OWASP State of Agentic AI Security and Governance, Appendix 2 (CC BY-SA 4.0). Not legal advice.\n"
        + yaml.safe_dump(rg, sort_keys=False, allow_unicode=True, width=200), encoding="utf-8")
    print(f"regulations: {len(rg['instruments'])} instruments, {sum(len(i['areas']) for i in rg['instruments'])} obligation areas")
    av = extract_aivss(args.refresh)
    (DATA / "aivss.yml").write_text(
        header + "# Source: OWASP AIVSS v" + av["version"] + " reference calculator aivss-calc " + av["calculator_version"] + " (Apache-2.0), "
        + AIVSS_CFG["repo"] + "\n# CVSS v4.0 lookup data: FIRST / Red Hat reference implementation (BSD-2-Clause), see cvss_notice.\n"
        + yaml.safe_dump(av, sort_keys=False, allow_unicode=True, width=200), encoding="utf-8")
    print(f"aivss: v{av['version']} (calculator {av['calculator_version']}), {len(av['metrics'])} metrics, "
          f"{len(av['timelines']['bod'])} BOD rows, {len(av['cvss_lookup'])} MacroVectors, {len(av['examples'])} reference examples")
    am = extract_aima(args.refresh)
    (DATA / "aima.yml").write_text(
        header + "# Source: OWASP AI Maturity Assessment v" + am["version"] + " (CC BY-SA 4.0), " + am["page"] + "\n"
        + yaml.safe_dump(am, sort_keys=False, allow_unicode=True, width=200), encoding="utf-8")
    print(f"aima: {len(am['domains'])} domains, {sum(len(d['practices']) for d in am['domains'])} practices, "
          f"{sum(len(p['objectives']) for d in am['domains'] for p in d['practices'])} objectives")
    pj = extract_projects(args.refresh)
    (DATA / "projects.yml").write_text(
        header + "# Sources: owasp.org project registry and genai.owasp.org resources (descriptions CC BY-SA 4.0);\n"
        "# grouping, topics and editorial summaries from sources/projects.yml.\n"
        + yaml.safe_dump(pj, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    g = pj["genai"]
    print(f"projects: {len(pj['projects'])} of {pj['registry_total']} OWASP projects "
          f"({sum(1 for p in pj['projects'] if p['desc_src'] == 'editorial')} with editorial summaries); "
          f"GenAI: {len(g['initiatives'])} initiatives, {len(g['resources'])} resources (+{g['translations']} translations)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
