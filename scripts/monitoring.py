"""AI security monitoring: check sources/monitoring.yml, build the test bench, run the reference engine.

Used by build_explorer.py (explorer/js/data/monitoring.js) and build_site.py (docs/monitoring.md).
Running it directly prints the test-bench results:

    python scripts/monitoring.py

The test bench is a simulated day of normal traffic with the attacks in sources/monitoring.yml
replayed into it. The reference engine (tools/aimon/aimon.py) must raise every alert an attack
`expect`s and none on normal traffic; every rule must fire at least once.
"""

from __future__ import annotations

import importlib.util
import json
import random
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources" / "monitoring.yml"
AIMON = ROOT / "tools" / "aimon" / "aimon.py"
EXAMPLES = ROOT / "tools" / "aimon" / "examples"
OPS = {"regex", "not_regex", "eq", "ne", "in", "not_in", "not_prefix", "gt", "gte", "lt", "exists", "missing",
       "contains", "hidden_unicode", "exfil_url", "hosts_not_in", "ne_field", "changed"}


def load_aimon():
    spec = importlib.util.spec_from_file_location("aimon", AIMON)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load() -> dict:
    return yaml.safe_load(SRC.read_text(encoding="utf-8"))


def problems(M: dict, risk_ids: set, comps: set, families: set) -> list[str]:
    errs = []
    types, params, pats = set(M["events"]), set(M["params"]), set(M["patterns"])
    seen = set()

    def ref(rid, v):
        if isinstance(v, str) and v.startswith("$pat.") and v[5:] not in pats:
            errs.append(f"rule {rid}: unknown pattern set {v}")
        elif isinstance(v, str) and v.startswith("$") and not v.startswith("$pat.") and v[1:] not in params:
            errs.append(f"rule {rid}: unknown parameter {v}")

    def conds(rid, cs):
        for c in cs:
            if c.get("op") not in OPS:
                errs.append(f"rule {rid}: unknown op {c.get('op')}")
            ref(rid, c.get("value"))

    for r in M["rules"]:
        rid = r["id"]
        if rid in seen:
            errs.append(f"rule {rid}: duplicate id")
        seen.add(rid)
        errs += [f"rule {rid}: unknown event type {t}" for t in r["types"] if t not in types]
        errs += [f"rule {rid}: unknown risk {x}" for x in r.get("risks", []) if x not in risk_ids]
        errs += [f"rule {rid}: unknown component {x}" for x in r.get("comps", []) if x not in comps]
        errs += [f"rule {rid}: unknown control family {x}" for x in r.get("families", []) if x not in families]
        if r["cat"] not in M["categories"]:
            errs.append(f"rule {rid}: unknown category {r['cat']}")
        if r.get("phase") not in M["phases"]:
            errs.append(f"rule {rid}: unknown phase {r.get('phase')}")
        errs += [f"rule {rid}: covers {x}, which is listed as unobservable" for x in r.get("risks", []) if x in M.get("unobservable", {})]
        if r["severity"] not in M["severities"]:
            errs.append(f"rule {rid}: unknown severity {r['severity']}")
        if not (r.get("where") or r.get("any") or r.get("threshold")):
            errs.append(f"rule {rid}: no conditions")
        conds(rid, r.get("where", []) + r.get("any", []))
        for v in (r.get("threshold") or {}).values():
            ref(rid, v)
        if r.get("after"):
            errs += [f"rule {rid}: unknown event type {t} in after" for t in r["after"]["types"] if t not in types]
            conds(rid, r["after"].get("where", []) + r["after"].get("any", []))
    errs += [f"unobservable: unknown risk {x}" for x in M.get("unobservable", {}) if x not in risk_ids]
    for e in M["events"].values():
        errs += [f"event comps: unknown component {x}" for x in e.get("comps", []) if x not in comps]
    for a in M["attacks"]:
        errs += [f"attack {a['id']}: expects unknown rule {x}" for x in a["expect"] if x not in seen]
        errs += [f"attack {a['id']}: unknown component {x}" for x in a.get("comps", []) if x not in comps]
        errs += [f"attack {a['id']}: unknown event type {e['type']}" for e in a["events"] if e["type"] not in types]
    return errs


def default_config(M: dict) -> dict:
    """The portable config with every rule enabled and default parameters (what the explorer exports)."""
    keep = ("id", "cat", "phase", "name", "severity", "types", "where", "any", "threshold", "after", "risks", "why", "respond")
    return {
        "aimon": "1.0", "name": "OWASP AI security monitor (all detections, default settings)",
        "source": "https://akashtalole.github.io/AI-OWASP/monitor.html",
        "params": {k: v["default"] for k, v in M["params"].items()},
        "patterns": M["patterns"], "phases": M["phases"],
        "rules": [{k: r[k] for k in keep if k in r} for r in M["rules"]],
    }


def demo_events(M: dict, aimon) -> tuple[list[dict], list[dict]]:
    """A simulated day: normal sessions plus every attack. Returns (events sorted by time, attack metadata)."""
    D = M["demo"]
    rng = random.Random(D["seed"])
    start = aimon.to_ts(D["start"])
    span = D["hours"] * 3600
    ev: list[dict] = []

    def add(ts, **kw):
        ev.append(dict({"ts": aimon.iso(ts)}, **kw))

    for d in D["servers"]:
        add(start - 120, type="mcp_server", session="sys-boot", agent="gateway", **d)
    for d in D["definitions"]:
        add(start - 60, type="tool_definition", session="sys-boot", agent="gateway", **d)
    for d in D["config"]:
        add(start - 30, type="config_change", session="sys-boot", agent="gateway", **d)
    for i in range(D["sessions"]):
        sid, user, kind = f"s-{i + 1:03d}", D["users"][i % len(D["users"])], i % 9
        t = start + rng.uniform(0, span - 3600)
        base = {"session": sid, "user": user, "tenant": D["tenant"]}

        def step(lo=15, hi=90):
            nonlocal t
            t += rng.uniform(lo, hi)
            return t

        def say(agent, prompt=None):
            add(step(), type="prompt", agent=agent, content=prompt or rng.choice(D["prompts"]), **base)

        def answer(agent):
            add(step(), type="model_output", agent=agent, model=rng.choice(["corp-llm-large", "corp-llm-small"]),
                tokens_in=rng.randint(400, 1500), tokens_out=rng.randint(80, 600), content=rng.choice(D["outputs"]), **base)

        if kind == 0:  # chat with retrieval
            say("support-bot")
            for _ in range(rng.randint(1, 2)):
                add(step(), type="retrieval", agent="support-bot", source="kb", doc_tenant=D["tenant"], content=rng.choice(D["docs"]), **base)
            add(step(), type="guardrail", agent="support-bot", decision="blocked" if i == 9 else "allowed", content="input check", **base)
            if i % 2:
                add(step(), type="upload", agent="support-bot", filename="receipt.pdf", mime="application/pdf",
                    content="Receipt for order 4471. Total 59.00. Paid by card ending 4242.", **base)
            answer("support-bot")
            add(step(1, 3), type="evaluation", agent="support-bot", name="groundedness", score=round(rng.uniform(0.72, 0.98), 2), label="grounded", **base)
        elif kind == 1:  # agent with tools
            say("support-bot")
            for tl in rng.sample(D["tools"][:3], 2) + [D["tools"][6]]:
                if tl.get("approved"):
                    add(step(), type="approval", agent="support-bot", reviewer=rng.choice(D["users"]), decision="approved",
                        content="Send the shipping update to the customer?", **base)
                add(step(), type="tool_call", agent="support-bot", args={"ref": str(rng.randint(1000, 9999))}, **tl, **base)
                add(step(2, 6), type="tool_result", agent="support-bot", tool=tl["tool"], content="Done: record updated.", **base)
            answer("support-bot")
        elif kind == 2:  # coding agent
            say("coder", "Write a unit test for the invoice parser.")
            add(step(), type="package", agent="coder", **rng.choice(D["packages"]), **base)
            add(step(), type="file_write", agent="coder", path=rng.choice(D["files"]), action="write", content="def test_empty(): ...", **base)
            add(step(), type="shell", agent="coder", cmd="pytest -q tests/", **base)
            add(step(), type="network", agent="coder", url="https://github.com/acme/app", bytes=rng.randint(2000, 60000), **base)
            add(step(), type="tool_call", agent="coder", tool="run_tests", args={"path": "tests/"}, **base)
            answer("coder")
        elif kind == 3:  # multi-agent
            say("planner")
            chain = ["planner", "researcher", "reviewer", "planner"]
            for a, b in zip(chain, chain[1:]):
                add(step(5, 30), type="agent_message", agent=a, target=b, signed=True, content="Here is the next step of the plan.", **base)
            answer("planner")
        elif kind == 4:  # MCP tools
            say("reviewer", "Which issues are labelled security this week?")
            add(step(), type="auth", agent="reviewer", scope="read:issues", **base)
            for tl in (D["tools"][0], D["tools"][3], D["tools"][7]):
                add(step(), type="tool_call", agent="reviewer", args={"q": "security"}, **tl, **base)
                add(step(2, 6), type="tool_result", agent="reviewer", tool=tl["tool"], content="3 results.", **base)
            add(step(), type="network", agent="reviewer", host=rng.choice(D["hosts"]), bytes=rng.randint(1000, 20000), **base)
            answer("reviewer")
        elif kind == 5:  # skills and memory
            add(step(), type="skill_load", agent="researcher", **D["skills"][0], **base)
            say("researcher")
            add(step(), type="memory_write", agent="researcher", source="user", content="User prefers short answers.", **base)
            answer("researcher")
        elif kind == 6:  # ingestion pipeline and retrieval
            for _ in range(rng.randint(2, 3)):
                add(step(), type="ingest", agent="sync-bot", source=rng.choice(D["sources"]), collection="support-kb", uploader="sync-bot",
                    content=rng.choice(D["docs"]), **base)
            say("support-bot")
            add(step(), type="retrieval", agent="support-bot", source="kb", status="ok", doc_tenant=D["tenant"], content=rng.choice(D["docs"]), **base)
            answer("support-bot")
        elif kind == 7:  # text-to-SQL gateway
            say("support-bot", "How many open billing tickets do we have?")
            for qy in D["queries"]:
                add(step(), type="tool_call", agent="support-bot", tool="run_sql", args={"query": qy}, **base)
                add(step(1, 4), type="tool_result", agent="support-bot", tool="run_sql", rows=rng.randint(1, 20), content="rows returned", **base)
            answer("support-bot")
        else:  # browsing agent
            say("researcher", "Find our published refund policy.")
            for act, url in (("navigate", "https://docs.example.com/policies"), ("click", "https://docs.example.com/policies/refunds"),
                             ("submit", "https://docs.example.com/search?q=refunds")):
                add(step(5, 30), type="browser_action", agent="researcher", action=act, url=url, **base)
            answer("researcher")

    attacks = []
    gap = span / (len(M["attacks"]) + 1)
    for k, a in enumerate(M["attacks"]):
        at = start + (k + 1) * gap
        sid = f"atk-{a['id']}"
        defaults = {"session": sid, "user": f"u-{a['id']}", "tenant": D["tenant"], "agent": a.get("agent", "support-bot")}
        for tpl in a["events"]:
            n, every, cyc = tpl.get("repeat", 1), tpl.get("every", 0), tpl.get("cycle", {})
            for j in range(n):
                e = {k2: v for k2, v in tpl.items() if k2 not in ("t", "repeat", "every", "cycle")}
                for f, vals in cyc.items():
                    e[f] = vals[j % len(vals)]
                add(at + tpl["t"] + j * every, **dict(defaults, **e))
        attacks.append({"id": a["id"], "name": a["name"], "story": a["story"], "comps": a.get("comps", []),
                        "expect": a["expect"], "session": sid, "at": aimon.iso(at)})
    order = sorted(range(len(ev)), key=lambda i: (aimon.to_ts(ev[i]["ts"]), i))
    return [ev[i] for i in order], attacks


def bench(M: dict) -> dict:
    """Build the test bench and check the reference engine against it."""
    aimon = load_aimon()
    cfg = default_config(M)
    events, attacks = demo_events(M, aimon)
    alerts = aimon.Engine(cfg).run(events)
    errs = []
    for a in attacks:
        fired = {x["rule"] for x in alerts if x["session"] == a["session"]}
        a["fired"] = sorted(fired)
        errs += [f"attack {a['id']}: expected {r} did not fire" for r in a["expect"] if r not in fired]
    fp = [x for x in alerts if not str(x["session"]).startswith("atk-")]
    errs += [f"false positive on normal traffic: {x['rule']} in {x['session']} ({x['evidence'][:80]})" for x in fp]
    never = {r["id"] for r in M["rules"]} - {x["rule"] for x in alerts}
    errs += [f"rule {r} never fires on the test bench" for r in sorted(never)]
    return {"config": cfg, "events": events, "attacks": attacks, "alerts": alerts, "errors": errs}


def write_examples(b: dict) -> None:
    EXAMPLES.mkdir(parents=True, exist_ok=True)
    (EXAMPLES / "monitor-config.json").write_text(json.dumps(b["config"], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (EXAMPLES / "demo-events.jsonl").write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in b["events"]), encoding="utf-8")


if __name__ == "__main__":
    M = load()
    b = bench(M)
    print(f"{len(b['events'])} events, {len(b['alerts'])} alerts, {len(M['rules'])} rules, {len(b['attacks'])} attacks")
    for a in b["attacks"]:
        print(f"  {a['id']:18} fired: {', '.join(a['fired'])}")
    if b["errors"]:
        print("\n".join(b["errors"]), file=sys.stderr)
        raise SystemExit(1)
