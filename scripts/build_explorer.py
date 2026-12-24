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
    {"id": "ast", "rid": "agentic-skills-top10-2026", "short": "Skills 2026", "color": "#ae3ec9", "board": True, "current": True},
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


def build_cheatsheets(risks: dict, errors: list[str]) -> dict:
    path = ROOT / "data" / "cheatsheets.yml"
    if not path.exists():
        errors.append("data/cheatsheets.yml missing: run scripts/extract_extras.py")
        return {}
    d = yaml.safe_load(path.read_text(encoding="utf-8"))
    out = []
    for sh in d["sheets"]:
        cites = []
        for raw in sh["cites"]:
            m = bs.ID_RE.fullmatch(raw)
            cid = bs.canonical(raw, None) if m else None
            if cid in risks and cid not in cites:
                cites.append(cid)
        for c in sh["comps"]:
            if c not in MODEL["components"]:
                errors.append(f"cheat sheet {sh['id']}: unknown component {c}")
        for c in sh["controls"]:
            if c not in {x["id"] for x in MODEL["controls"]}:
                errors.append(f"cheat sheet {sh['id']}: unknown control family {c}")
        out.append({"id": sh["id"], "t": sh["title"], "u": sh["url"], "ai": sh["ai"], "s": sh["summary"], "cites": cites,
                    "ctl": sh["controls"], "c": sh["comps"]})
    return {"index": d["source"], "sheets": out}


def build_cloud(errors: list[str]) -> dict:
    path = ROOT / "data" / "cloud.yml"
    if not path.exists():
        errors.append("data/cloud.yml missing: run scripts/extract_extras.py")
        return {}
    d = yaml.safe_load(path.read_text(encoding="utf-8"))
    cfg = yaml.safe_load((ROOT / "sources" / "cloud.yml").read_text(encoding="utf-8"))
    azure = {k: {"name": v["name"], "url": v["url"]} for k, v in d["azure"]["mcp"]["services"].items()}
    azure.update({k: {"name": v["name"], "url": v["url"]} for k, v in cfg["azure_services"].items()})
    aws = {k: {"name": v["name"], "url": v["url"]} for k, v in cfg["aws_services"].items()}
    reg = {"azure": azure, "aws": aws}

    def check(cloud: str, ids: list[str], where: str) -> None:
        for i in ids:
            if i not in reg[cloud]:
                errors.append(f"sources/cloud.yml {where}: unknown {cloud} service {i}")

    for r in d["azure"]["mcp"]["risks"]:
        check("azure", r["services"], r["id"])
    for rid, v in cfg["aws_mcp"].items():
        check("aws", v["services"], f"aws_mcp.{rid}")
    for rid, v in cfg["agents"].items():
        check("azure", v["azure"], f"agents.{rid}")
        check("aws", v["aws"], f"agents.{rid}")
    families = {x["id"] for x in MODEL["controls"]}
    for cid, v in cfg["controls"].items():
        if cid not in families:
            errors.append(f"sources/cloud.yml controls: unknown control family {cid}")
        check("azure", v["azure"], f"controls.{cid}")
        check("aws", v["aws"], f"controls.{cid}")
    for cid in families - set(cfg["controls"]):
        errors.append(f"sources/cloud.yml controls: no services for control family {cid}")
    return {
        "clouds": cfg["clouds"], "sources": cfg["sources"], "services": reg,
        "azureMcp": d["azure"]["mcp"]["risks"], "azureLevels": d["azure"]["mcp"]["levels"],
        "azureCaps": d["azure"]["capabilities"], "aws": d["aws"],
        "awsMcp": cfg["aws_mcp"], "agents": cfg["agents"], "controls": cfg["controls"], "extracted": d["extracted"],
    }


def build_wayfinder(cheats: dict, errors: list[str]) -> dict:
    wf = yaml.safe_load((ROOT / "sources" / "wayfinder.yml").read_text(encoding="utf-8"))
    sheets = {s["id"]: s for s in cheats.get("sheets", [])}
    stages = []
    for st in wf["stages"]:
        items = []
        for it in st["ai"]:
            if "report" in it:
                rep = bs.REPORTS.get(it["report"])
                if not rep:
                    errors.append(f"wayfinder {st['id']}: unknown report {it['report']}")
                    continue
                items.append({"name": rep["short"], "url": guide_url(bs.report_path(it["report"])), "kind": "guide", "family": rep["family"]})
            elif "sheet" in it:
                sh = sheets.get(it["sheet"])
                if not sh:
                    errors.append(f"wayfinder {st['id']}: cheat sheet {it['sheet']} not in the catalog")
                    continue
                items.append({"name": sh["t"] + " cheat sheet", "url": sh["u"], "kind": "sheet"})
            elif "page" in it:
                items.append({"name": it["name"], "url": it["page"], "kind": "explorer" if not it["page"].startswith("guide/") else "guide"})
            else:
                items.append({"name": it["name"], "url": it["url"], "kind": "project"})
        stages.append({"id": st["id"], "name": st["name"], "lane": st["lane"], "appsec": st["appsec"], "ai": items})
    return {"source": wf["source"], "standards": wf["integration_standards"], "hub": wf["hub"], "stages": stages}


def build_projects(errors: list[str]) -> dict:
    """OWASP AI projects and the GenAI Security Project's initiatives (data/projects.yml + sources/projects.yml)."""
    path = bs.DATA / "projects.yml"
    if not path.exists():
        errors.append("data/projects.yml is missing: run scripts/extract_extras.py")
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    cfg = yaml.safe_load((ROOT / "sources" / "projects.yml").read_text(encoding="utf-8"))
    slugs = {p["slug"] for p in data["projects"]}
    terms = {i["term"] for i in data["genai"]["initiatives"]}

    def rep(rid: str) -> dict:
        r = bs.REPORTS.get(rid)
        if not r:
            errors.append(f"projects: unknown report {rid}")
            return {}
        return {"t": r["short"], "u": guide_url(bs.report_path(rid))}

    items = []
    for p in data["projects"]:
        g = p.get("guide")
        if g and not (bs.DOCS / g["page"]).exists():
            errors.append(f"project {p['slug']}: guide page {g['page']} does not exist")
        items.append({
            "s": p["slug"], "n": p["name"], "tier": p["tier"], "cat": p["category"], "feat": p["featured"], "listed": p["listed"],
            "d": p["desc"], "ds": p["desc_src"], "u": p["url"], "gh": p["github"], "web": p["website"],
            "doc": p["docs"] if p["docs"] not in (p["github"], p["website"]) else "",
            "g": p["group"], "fo": p["focus"], "tp": p["topics"],
            "rep": [x for x in (rep(r) for r in p["reports"]) if x],
            "gp": ({"u": guide_url(g["page"]) + ("#" + g["anchor"] if g.get("anchor") else ""), "t": g["label"]} if g else None),
            "ex": p["explorer"],
        })
    for row in cfg.get("start", []):
        for ref in row["picks"]:
            if not (ref[6:] in terms if ref.startswith("genai:") else ref in slugs):
                errors.append(f"projects start {row['need']!r}: unknown pick {ref}")
    genai = data["genai"]
    return {
        "extracted": data["extracted"], "total": data["registry_total"], "index": data["registry"]["index"],
        "tiers": cfg["tiers"], "focus": cfg["focus"], "groups": cfg["groups"], "topics": cfg["topics"], "start": cfg.get("start", []),
        "items": items,
        "genai": {
            "site": cfg["genai"]["site"], "resourcesPage": cfg["genai"]["resources_page"], "translations": genai["translations"],
            "initiatives": [{"term": i["term"], "n": i["name"], "u": i["url"], "d": i["blurb"], "count": i["resources"],
                             "rep": [x for x in (rep(r) for r in i["reports"]) if x]} for i in genai["initiatives"]],
            "resources": [{"t": r["title"], "u": r["url"], "date": r["date"], "type": r["type"], "ini": r["initiatives"],
                           "d": r["summary"], "rep": rep(r["report"]) if r["report"] else None} for r in genai["resources"]],
        },
    }


def build_usecases(errors: list[str]) -> dict:
    """Use cases for securing AI-generated code (sources/sdlc_usecases.yml), with references resolved for the explorer."""
    U = bs.USECASES
    if not U:
        return {}
    errors += bs.usecase_problems()

    def ref(r: str) -> dict:
        x = bs.uc_ref(r)
        if x["kind"] == "guide":
            return {"k": "guide", "t": x["label"], "u": guide_url(x["path"]) if x["path"] else ""}
        if x["kind"] == "page":
            return {"k": "guide" if x["page"].startswith("guide/") else "explorer", "t": x["label"], "u": x["page"]}
        return {"k": x["kind"], "t": x["label"], "u": x.get("url", "")}

    incs = bs.incidents_by_name()
    stages = [{"id": st["id"], "name": st["name"], "lane": st["lane"], "letter": bs.STAGE_LETTER.get(st["id"], "")}
              for st in bs.WAYFINDER["stages"] if any(c["stage"] == st["id"] for c in U["controls"].values())]
    return {
        "intro": U["intro"], "stages": stages,
        "usecases": [{"id": u["id"], "n": u["name"], "short": u["short"], "d": u["summary"], "can": u["can"],
                      "board": u.get("board", ""), "c": u["controls"]} for u in U["usecases"]],
        "controls": {cid: {"stage": c["stage"], "t": c["title"], "d": c["do"], "risks": c.get("risks", []),
                           "refs": [ref(r) for r in c.get("refs", [])]} for cid, c in U["controls"].items()},
        "scenarios": [{"id": sc["id"], "t": sc["title"], "d": sc["story"], "uc": sc["usecases"], "risks": sc.get("risks", []),
                       "inc": ({k: incs[sc["incident"]][k] for k in ("name", "date", "impact")} if sc.get("incident") in incs else None),
                       "note": sc.get("incident_note", ""), "ev": sc.get("evidence", ""), "stop": sc["stopped_by"]}
                      for sc in U["scenarios"]],
    }


def build_monitoring(risks: dict, cloud: dict, errors: list[str]) -> None:
    """AI security monitor data (sources/monitoring.yml + the test bench) -> explorer/js/data/monitoring.js."""
    import monitoring as mon
    M = mon.load()
    probs = mon.problems(M, set(risks), set(MODEL["components"]), {c["id"] for c in MODEL["controls"]})
    if probs:
        errors += probs
        return
    b = mon.bench(M)
    if b["errors"]:
        errors += ["monitoring test bench: " + e for e in b["errors"]]
        return
    mon.write_examples(b)
    svc = cloud.get("services", {})
    stacks = {}
    for k, st in M["stacks"].items():
        def names(ids, cl=k):
            return [dict(svc.get(cl, {}).get(i, {}), id=i) if i in svc.get(cl, {}) else {"name": i} for i in ids]
        stacks[k] = {"name": st["name"], "collect": names(st["collect"]), "store": names(st["store"]), "native": names(st["native"])}
    data = {
        "generated": dt.date.today().isoformat(),
        "events": M["events"], "categories": M["categories"], "severities": M["severities"], "presets": M["presets"],
        "params": M["params"], "patterns": M["patterns"], "rules": M["rules"], "stacks": stacks,
        "phases": M["phases"], "unobservable": M.get("unobservable", {}),
        "demo": {"events": b["events"], "attacks": b["attacks"], "reference": [[a["rule"], a["index"]] for a in b["alerts"]],
                 "incidents": [[i["session"], i["score"], i["chain"]] for i in mon.load_aimon().incidents(b["alerts"])]},
    }
    out = ROOT / "explorer" / "js" / "data" / "monitoring.js"
    out.write_text("/* Generated by scripts/build_explorer.py from sources/monitoring.yml. Do not edit by hand. */\n"
                   "window.AIMON = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"Monitor: {len(M['rules'])} detections, {len(b['attacks'])} attacks caught on a {len(b['events'])}-event test bench, "
          f"no false positives -> {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


def build_grc(risks: dict, errors: list[str]) -> dict:
    """GRC data (crosswalk, regulations, checklist, programme) -> explorer/js/data/grc.js; returns the per-risk headline mappings."""
    G = yaml.safe_load((ROOT / "sources" / "grc.yml").read_text(encoding="utf-8"))
    cw_path, rg_path = bs.DATA / "crosswalk.yml", bs.DATA / "regulations.yml"
    if not cw_path.exists() or not rg_path.exists():
        errors.append("data/crosswalk.yml or data/regulations.yml missing: run scripts/extract_extras.py")
        return {}
    CW = yaml.safe_load(cw_path.read_text(encoding="utf-8"))
    RG = yaml.safe_load(rg_path.read_text(encoding="utf-8"))
    fws = {f["id"]: f for f in CW["frameworks"]}
    errors += [f"crosswalk: risk {rid} is not in the explorer" for rid in CW["risks"] if rid not in risks]
    errors += [f"grc: unknown restricted or headline framework {f}" for f in G["crosswalk"]["restricted"] + G["crosswalk"]["headline"] if f not in fws]
    errors += [f"grc: unknown framework category {f['category']}" for f in CW["frameworks"] if f["category"] not in G["crosswalk"]["categories"]]
    # checklist groups, cleaned
    ck = yaml.safe_load((bs.DATA / f"{G['checklist']['report']}.yml").read_text(encoding="utf-8"))
    groups = []
    for g in ck["checklists"]:
        items = [it for it in g["items"] if it.strip() not in G["checklist"]["skip"]]
        if items:
            groups.append({"name": G["checklist"]["rename"].get(g["group"], g["group"]), "items": items})
    names = {g["name"] for g in groups}

    def ref(r: str) -> dict:
        kind, _, rest = r.partition(":")
        target, _, label = rest.partition("|")
        if kind == "report":
            rep = bs.REPORTS.get(target)
            if not rep:
                errors.append(f"grc programme: unknown report {target}")
                return {"k": "guide", "t": target, "u": ""}
            return {"k": "guide", "t": rep["short"], "u": guide_url(bs.report_path(target))}
        if kind == "risk":
            if target not in risks:
                errors.append(f"grc programme: unknown risk {target}")
            return {"k": "risk", "t": target, "u": target}
        if kind == "tab":
            return {"k": "tab", "t": label, "u": target}
        if kind == "page":
            path = target.split("?")[0].split("#")[0]
            exists = (ROOT / "docs" / path[len("guide/"):].rstrip("/")).with_suffix(".md").exists() or (ROOT / "docs" / path[len("guide/"):] / "index.md").exists() \
                if path.startswith("guide/") else (ROOT / "explorer" / path).exists()
            if not exists:
                errors.append(f"grc: link to a page that does not exist: {target}")
            return {"k": "guide" if target.startswith("guide/") else "explorer", "t": label, "u": target}
        return {"k": "url", "t": label, "u": target}

    program = []
    for st in G["program"]:
        errors += [f"grc programme {st['id']}: unknown checklist group {c}" for c in st["checklist"] if c not in names]
        program.append({"id": st["id"], "n": st["name"], "d": st["do"], "ck": st["checklist"], "refs": [ref(r) for r in st["refs"]]})
    # OWASP AI Maturity Assessment
    aima = None
    am_path = bs.DATA / "aima.yml"
    if not am_path.exists():
        errors.append("data/aima.yml missing: run scripts/extract_extras.py")
    else:
        AM = yaml.safe_load(am_path.read_text(encoding="utf-8"))
        want = [(d, p) for d, ps in G["aima"]["domains"].items() for p in ps]
        got = [(d["name"], p["name"]) for d in AM["domains"] for p in d["practices"]]
        if want != got:
            errors.append(f"aima: practices in data/aima.yml do not match sources/grc.yml ({len(got)} vs {len(want)})")
        names_p = {p for _, p in got}
        errors += [f"aima help: unknown practice {k}" for k in G["aima"]["help"] if k not in names_p]
        for d in AM["domains"]:
            for p in d["practices"]:
                if len(p["levels"]) != 3 or any(len(l) != 2 or not all(q.endswith("?") for q in l) for l in p["levels"]):
                    errors.append(f"aima {p['name']}: expected 3 levels of 2 questions")
                if not p["objectives"] or not p["purpose"]:
                    errors.append(f"aima {p['name']}: missing purpose or objectives")
                p["help"] = [ref(r) for r in G["aima"]["help"].get(p["name"], [])]
        aima = {k: AM[k] for k in ("name", "version", "published", "page", "pdf", "license")}
        aima["guide"] = guide_url("governance/maturity.md")
        aima["domains"] = AM["domains"]
    R = G["register"]
    if len(R["likelihood"]) != 5 or len(R["impact"]) != 5 or R["appetite_default"] not in R["appetite"]:
        errors.append("grc register: needs 5 likelihood and 5 impact levels, and a default appetite from the list")
    areas = G["regulations"]["areas"]
    data = {
        "generated": dt.date.today().isoformat(),
        "crosswalk": {"version": CW["version"], "extracted": CW["extracted"], "source": CW["source"], "categories": G["crosswalk"]["categories"],
                      "headline": G["crosswalk"]["headline"], "frameworks": CW["frameworks"],
                      "risks": {rid: r["mappings"] for rid, r in CW["risks"].items()}},
        "regulations": {"report": RG["report"], "guide": guide_url(bs.report_path(RG["report"])), "areas": areas, "levels": G["regulations"]["levels"],
                        "instruments": [i for i in RG["instruments"] if i["areas"]],
                        "other": [i["name"] for i in RG["instruments"] if not i["areas"]]},
        "checklist": {"report": G["checklist"]["report"], "title": ck["meta"].get("title", ""), "guide": guide_url(bs.report_path(G["checklist"]["report"])),
                      "statuses": G["checklist"]["statuses"], "groups": groups},
        "program": program,
        "aima": aima,
        "register": G["register"],
    }
    out = ROOT / "explorer" / "js" / "data" / "grc.js"
    out.write_text("/* Generated by scripts/build_explorer.py from data/crosswalk.yml (OWASP GenAI Security Project crosswalk, CC BY-SA 4.0), "
                   "data/regulations.yml and sources/grc.yml. Do not edit by hand. */\n"
                   "window.GRC = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    n_map = sum(len(v) for v in data["crosswalk"]["risks"].values())
    print(f"GRC: {len(CW['risks'])} risks x {len(CW['frameworks'])} frameworks ({n_map} mappings), {len(data['regulations']['instruments'])} regulations, "
          f"{sum(len(g['items']) for g in groups)} checklist items, "
          f"{sum(len(d['practices']) for d in (aima or {}).get('domains', []))} AIMA practices -> {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")
    head = {}
    for rid, r in CW["risks"].items():
        rows, per = r["mappings"], []
        for fid in G["crosswalk"]["headline"]:
            ids = []
            for m in rows:
                if m["f"] == fid and m["c"] not in ids:
                    ids.append(m["c"])
            if ids:
                per.append([fid, ids])
        head[rid] = {"fw": per, "n": len(rows), "frameworks": len({m["f"] for m in rows})}
    return {"frameworks": {f: {"name": fws[f]["name"], "short": fws[f]["short"], "url": fws[f]["url"], "restricted": fws[f]["restricted"]}
                           for f in G["crosswalk"]["headline"]}, "risks": head, "version": CW["version"]}



def build_aivss(risks: dict, errors: list[str]) -> dict:
    """OWASP AIVSS v1.0 tables and reference examples -> explorer/js/data/aivss.js; returns the per-risk example summary."""
    path = bs.DATA / "aivss.yml"
    if not path.exists():
        errors.append("data/aivss.yml missing: run scripts/extract_extras.py")
        return {}
    A = yaml.safe_load(path.read_text(encoding="utf-8"))
    C = yaml.safe_load((ROOT / "sources" / "aivss.yml").read_text(encoding="utf-8"))
    ids = [m["id"] for m in A["metrics"]]
    vals = {m["id"]: {v["v"] for v in m["values"]} for m in A["metrics"]}
    for step in C["ladder"]:
        for clause in step["any"]:
            for t in clause.split("+"):
                k, _, vs = t.strip().partition(":")
                if k not in ids or any(v not in vals[k] for v in vs.split("|")):
                    errors.append(f"aivss ladder: bad condition {t!r}")
    for k in ("x_min", "x_max"):
        errors += [f"aivss {k}: bad value {m}:{v}" for m, v in C[k].items() if m not in ids or v not in vals[m]]
    errors += [f"aivss example {e['asi']}: not an explorer risk" for e in A["examples"] if e["asi"] not in risks]
    data = {k: A[k] for k in ("name", "version", "calculator_version", "rubric_version", "published", "metrics", "effect_classes", "table_u",
                               "table_aivss", "band_edges_tenths", "timelines", "cvss_lookup", "examples")}
    data.update({k: C[k] for k in ("ladder", "x_min", "x_max", "class_notes", "site", "spec_pdf", "spec_doc", "calculator", "game", "repo",
                                    "first_calculator", "license")})
    data["published"] = str(C["published"])
    data["guide"] = guide_url("agentic/aivss.md")
    out = ROOT / "explorer" / "js" / "data" / "aivss.js"
    out.write_text("/* Generated by scripts/build_explorer.py from data/aivss.yml (OWASP AIVSS reference calculator, Apache-2.0) and "
                   "sources/aivss.yml. CVSS v4.0 lookup data: " + A["cvss_notice"].replace("*/", "* /") + " Do not edit by hand. */\n"
                   "window.AIVSS = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"AIVSS: v{A['version']}, {len(A['metrics'])} metrics, {len(A['examples'])} reference examples -> {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")
    return {e["asi"]: {"title": e["title"], "aivss": e["expected"]["aivss"], "band": e["expected"]["band"], "cvss": e["expected"]["cvss_score"],
                       "class": e["expected"]["class"], "vector": e["aivss_vector"]} for e in A["examples"]}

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
            if e.get("severity"):
                r["sev"] = e["severity"]
            if e.get("key_mitigation"):
                r["key"] = e["key_mitigation"]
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

    cheats = build_cheatsheets(risks, errors)
    cloud = build_cloud(errors)
    wayfinder = build_wayfinder(cheats, errors)
    projects = build_projects(errors)
    usecases = build_usecases(errors)
    build_monitoring(risks, cloud, errors)
    grc = build_grc(risks, errors)
    aivss = build_aivss(risks, errors)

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
        "evolution": bs.CATALOG.get("llm_evolution", []),
        "mcpZones": bs.CATALOG.get("mcp_zones", []),
        "cheats": cheats,
        "cloud": cloud,
        "wayfinder": wayfinder,
        "projects": projects,
        "usecases": usecases,
        "grc": grc,
        "aivss": aivss,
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
