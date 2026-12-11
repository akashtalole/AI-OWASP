"""Build the data file for the Security Explorer (explorer/ at the site root).

    python scripts/build_explorer.py

Reads the extracted OWASP data (data/*.yml), the report catalog and the
editorial model in sources/explorer.yml, checks that every id resolves, and
writes explorer/js/data/owasp.js (window.OAI). Fails with a list of problems
if the editorial model and the data disagree.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site as bs  # noqa: E402  (paths, reports, datasets, risk index)

ROOT = bs.ROOT
MODEL = yaml.safe_load((ROOT / "sources" / "explorer.yml").read_text(encoding="utf-8"))
OUT = ROOT / "explorer" / "js" / "data" / "owasp.js"
GUIDE = "guide/"

# Lists shown in the explorer, in display order. `board`: placed on the board and
# assessed; `current`: part of the default "current lists" lens.
LISTS = [
    {"id": "llm26", "rid": "llm-top10-2026", "short": "LLM 2026", "color": "#6f42c1", "board": True, "current": True},
    {"id": "llm25", "rid": "llm-top10-2025", "short": "LLM 2025", "color": "#9c7ae8", "board": True, "current": False},
    {"id": "asi", "rid": "agentic-top10-2026", "short": "Agentic 2026", "color": "#d6336c", "board": True, "current": True},
    {"id": "mcp", "rid": "mcp-top10-2025", "short": "MCP 2025", "color": "#0ca678", "board": True, "current": True},
    {"id": "dsgai", "rid": "data-security-risks-2026", "short": "Data 2026", "color": "#1c7ed6", "board": True, "current": True},
    {"id": "tax", "rid": "agentic-threats-mitigations", "short": "Threats T1–T17", "color": "#e8590c", "board": True, "current": True},
    {"id": "llm23", "rid": "llm-top10-2023", "short": "LLM 2023", "color": "#8f84b3", "board": False, "current": False},
    {"id": "ml", "rid": None, "short": "ML 2023", "color": "#868e96", "board": False, "current": False},
]


def clip(text: str, limit: int) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def guide_url(path: str) -> str:
    """docs-relative page path -> URL relative to the explorer root."""
    if path.endswith("index.md"):
        return GUIDE + path[: -len("index.md")]
    return GUIDE + path[: -len(".md")] + "/"


def section(entry: dict, *keys: str) -> list[dict]:
    return [it for s in entry["sections"] if s["key"] in keys for it in s["items"]]


def item_text(it: dict) -> tuple[str, str]:
    body = it.get("text", "")
    if it.get("bullets"):
        body = (body + " " if body else "") + "; ".join(it["bullets"])
    return (it.get("title") or "").strip(), body.strip()


def main() -> int:
    errors: list[str] = []
    comps = MODEL["components"]
    themes = MODEL["themes"]
    lane_keys = {l["key"] for l in MODEL["lanes"]} | {b["key"] for b in MODEL["bands"]}
    for cid, c in comps.items():
        if c["lane"] not in lane_keys:
            errors.append(f"component {cid}: unknown lane {c['lane']}")

    mapping: dict[str, tuple[list[str], list[str]]] = {}
    for rid, spec in MODEL["risks"].items():
        if "|" not in spec:
            errors.append(f"risk {rid}: missing '|' between components and themes")
            continue
        i = spec.index("|")
        cs, ts = spec[:i], spec[i + 1:]
        for c in cs:
            if c not in comps:
                errors.append(f"risk {rid}: unknown component {c}")
        for t in ts:
            if t not in themes:
                errors.append(f"risk {rid}: unknown theme {t}")
        mapping[rid] = (cs, ts)

    reports = bs.REPORTS
    risks: dict[str, dict] = {}
    lists_out = []
    for L in LISTS:
        rid = L["rid"]
        if rid:
            rep = reports[rid]
            data = bs.DATASETS[rid]
            lists_out.append({
                "id": L["id"], "name": rep["title"], "short": L["short"], "color": L["color"], "family": rep["family"],
                "board": L["board"], "current": L["current"], "guide": guide_url(bs.report_path(rid)),
                "src": rep.get("pdf") or rep.get("repo"), "page": rep["page"], "version": str(rep["version"]),
                "published": str(rep["published"]),
            })
        else:
            ml = bs.CATALOG["ml_top10"]
            lists_out.append({
                "id": "ml", "name": "OWASP Machine Learning Security Top 10 (2023)", "short": L["short"], "color": L["color"],
                "family": "ml", "board": False, "current": False, "guide": "", "src": ml["source"], "page": ml["source"],
                "version": "2023", "published": "2023",
            })

        if L["id"] == "tax":
            asi_by_t: dict[str, list[str]] = {}
            for m in bs.DATASETS["agentic-top10-2026"].get("mapping", []):
                for t in m.get("threat_ids", []):
                    asi_by_t.setdefault(t, []).append(m["id"])
            for t in data["threats"]:
                tid = t["id"]
                risks[tid] = {
                    "id": tid, "l": "tax", "n": int(tid[1:]), "t": t["name"], "s": clip(t.get("description", ""), 420),
                    "g": GUIDE + "agentic/threat-taxonomy/#" + tid.lower(),
                    "m": [["", clip(t.get("mitigations", ""), 600)]] if t.get("mitigations") else [],
                    "k": {"mit": 1 if t.get("mitigations") else 0, "scen": 0, "chk": 0, "cve": 0},
                    "x": sorted(set(asi_by_t.get(tid, []))),
                }
            continue
        if L["id"] == "ml":
            for e in bs.CATALOG["ml_top10"]["entries"]:
                mid = e["id"].split(":")[0]
                risks[mid] = {"id": mid, "l": "ml", "n": int(mid[2:]), "t": e["title"], "s": "", "g": e["url"],
                                  "m": [], "k": {"mit": 0, "scen": 0, "chk": 0, "cve": 0}, "x": []}
            continue
        for e in data["entries"]:
            mit = [item_text(it) for it in section(e, "mitigations")]
            rem = [item_text(it) for it in section(e, "remediation")]
            chk = [item_text(it) for it in section(e, "checklist")]
            xr = set()
            for k in ("llm", "asi", "dsgai", "mcp"):
                for raw in e.get("xrefs", {}).get(k, []):
                    cid = bs.canonical(raw, rid)
                    if cid and cid != e["id"] and cid in bs.INDEX:
                        xr.add(cid)
            r = {
                "id": e["id"], "l": L["id"], "n": e["num"], "t": e["title"], "s": clip(e["summary"], 420),
                "g": guide_url(bs.entry_path(rid, e)),
                "m": [[clip(a, 120), clip(b, 380)] for a, b in mit] + [[clip(a, 120), clip(b, 380)] for a, b in rem],
                "rem": len(rem),
                "k": {"mit": len(mit), "scen": len(section(e, "scenarios")), "chk": len(chk), "cve": len(e.get("xrefs", {}).get("cve", []))},
                "x": sorted(xr),
            }
            if chk:
                r["q"] = [clip((a + ": " if a else "") + b, 260) for a, b in chk]
            if e.get("also_listed_as"):
                r["also"] = e["also_listed_as"]
            ed = bs.CATALOG.get("mcp_related", {}).get(e["id"])
            if ed:
                r["ed"] = ed
            risks[e["id"]] = r

    for rid, r in risks.items():
        if rid not in mapping:
            errors.append(f"risk {rid}: no component/theme mapping in sources/explorer.yml")
        else:
            r["c"], r["th"] = mapping[rid]
    for rid in mapping:
        if rid not in risks:
            errors.append(f"sources/explorer.yml maps {rid}, which is not in the data")

    # scenarios
    patterns = MODEL["patterns"]
    for s in MODEL["scenarios"]:
        for c in s["comps"]:
            if c not in comps:
                errors.append(f"scenario {s['id']}: unknown component {c}")
        for p in s.get("patterns", []):
            if p not in patterns:
                errors.append(f"scenario {s['id']}: unknown pattern {p}")
        if s["group"] not in MODEL["scenario_groups"]:
            errors.append(f"scenario {s['id']}: unknown group {s['group']}")

    # controls: match every mitigation / response item of the board lists
    controls = []
    for c in MODEL["controls"]:
        try:
            pat = re.compile(c["match"], re.I)
        except re.error as exc:
            errors.append(f"control {c['id']}: bad regex ({exc})")
            continue
        if c["phase"] not in MODEL["phases"]:
            errors.append(f"control {c['id']}: unknown phase {c['phase']}")
        refs = []
        for rid, r in risks.items():
            for i, (a, b) in enumerate(r["m"]):
                if pat.search(a + " " + b):
                    refs.append([rid, i])
        if not refs:
            errors.append(f"control {c['id']}: matches no mitigation text")
        controls.append({"id": c["id"], "name": c["name"], "phase": c["phase"], "re": c["match"], "refs": refs})

    if errors:
        print("Explorer model problems:\n  " + "\n  ".join(errors), file=sys.stderr)
        return 1

    def source_summary(d: dict) -> str:
        chs = [c for c in d.get("chapters", []) if not re.search(r"repeated at the front|already read it", c.get("summary", ""))]
        text = next((c["summary"] for c in chs if c.get("summary")), "")
        text = text or next((i.get("summary", "") for i in d.get("intro", []) if i.get("summary")), "")
        if not text and chs:
            text = "Chapters: " + " · ".join(c["title"] for c in chs)
        if not text and d.get("entries"):
            text = "Entries: " + " · ".join(e["title"] for e in d["entries"])
        return clip(text, 300)

    sources = []
    for rep in bs.CATALOG["reports"]:
        meta = bs.DATASETS[rep["id"]]["meta"]
        d = bs.DATASETS[rep["id"]]
        sources.append({
            "id": rep["id"], "title": rep["title"], "short": rep["short"], "family": rep["family"], "kind": rep["kind"],
            "version": str(rep["version"]), "published": str(rep["published"]), "pages": meta.get("pages") or 0,
            "words": meta.get("words", 0), "guide": guide_url(bs.report_path(rep["id"])), "page": rep["page"],
            "src": rep.get("pdf") or rep.get("repo"), "markdown": rep.get("source") == "markdown",
            "n": len(d.get("entries", [])) or len(d.get("chapters", [])),
            "summary": source_summary(d),
        })

    families = {k: {"name": v["title"], "color": v["color"]} for k, v in bs.FAMILIES.items()}
    families["ml"] = {"name": "Machine learning", "color": "#868e96"}
    oai = {
        "generated": dt.date.today().isoformat(),
        "lists": lists_out,
        "risks": risks,
        "lanes": MODEL["lanes"],
        "bands": MODEL["bands"],
        "components": comps,
        "themes": themes,
        "patterns": patterns,
        "scenarioGroups": MODEL["scenario_groups"],
        "scenarios": MODEL["scenarios"],
        "phases": MODEL["phases"],
        "controls": controls,
        "families": families,
        "sources": sources,
        "related": bs.CATALOG.get("related_projects", []),
        "evolution": bs.CATALOG.get("llm_evolution", []),
        "mcpZones": bs.CATALOG.get("mcp_zones", []),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    body = json.dumps(oai, ensure_ascii=False, separators=(",", ":"))
    OUT.write_text(
        "/* Generated by scripts/build_explorer.py from data/*.yml, sources/catalog.yml and sources/explorer.yml.\n"
        " * OWASP content: CC BY-SA 4.0, OWASP Foundation contributors. Do not edit by hand. */\n"
        "window.OAI = " + body + ";\n",
        encoding="utf-8",
    )
    n_mit = sum(len(r["m"]) for r in risks.values())
    print(f"Explorer data: {len(risks)} risks in {len(lists_out)} lists, {len(MODEL['scenarios'])} scenarios, "
          f"{len(comps)} components, {len(controls)} control families over {n_mit} mitigation items "
          f"-> {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)")
    for c in controls:
        print(f"  {c['id']:<11} {len(c['refs']):>4} mitigation items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
