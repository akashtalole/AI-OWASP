"""Extract the non-report sources: OWASP cheat sheets and the cloud vendors' mappings.

    python scripts/extract_extras.py            # uses cached web pages under repos/_web/
    python scripts/extract_extras.py --refresh  # re-download the vendor pages

Inputs
  repos/cheatsheetseries/            OWASP Cheat Sheet Series (CC BY-SA 4.0)
  repos/mcp-azure-security-guide/    Microsoft MCP Azure Security Guide (MIT)
  learn.microsoft.com                Zero Trust "Catalog of AI Defense Capabilities" (CC BY 4.0)
  docs.aws.amazon.com                "Security for agentic AI on AWS" (CC BY-SA 4.0)
  sources/catalog.yml, sources/cloud.yml

Outputs
  data/cheatsheets.yml, data/cloud.yml
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
