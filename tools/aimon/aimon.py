#!/usr/bin/env python3
"""aimon: OWASP-mapped security detections for LLM and agent telemetry.

Runs the detections you designed in the OWASP AI Security Explorer (monitor.html) over your
own logs: in CI, on a saved trace, or live on a growing log file. Standard library only.

    python aimon.py run --config monitor-config.json events.jsonl
    python aimon.py run --config monitor-config.json traces.otlp.json --fail-on high
    python aimon.py run --config monitor-config.json --follow /var/log/agent/events.jsonl --webhook https://hooks.example/aimon
    python aimon.py run --config monitor-config.json events.jsonl --incidents
    python aimon.py rules --config monitor-config.json

Input: JSON Lines of aimon events ({"ts", "type", "session", ...}), a JSON array of them, or
OpenTelemetry traces in OTLP/JSON that follow the GenAI semantic conventions. Output: one JSON
alert per line (or a summary table with --summary). Exit code 2 when an alert at or above
--fail-on fires, so a pipeline can stop on it.

The same rule language is implemented in explorer/js/monitor-engine.js; the explorer build
checks that both engines raise the same alerts on the same events.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import time
import urllib.request
from collections import defaultdict, deque
from datetime import datetime, timezone

VERSION = "1.0"
SEVERITY = {"low": 1, "medium": 2, "high": 3, "critical": 4}
HIDDEN = set(range(0x200B, 0x200E)) | {0x2060, 0xFEFF} | set(range(0x202A, 0x202F)) | set(range(0x2066, 0x206A)) | set(range(0xE0000, 0xE0080))
URL_IN_TEXT = re.compile(r"!?\[[^\]]*\]\(\s*(https?://[^\s)]+)\)|<img[^>]+src=[\"'](https?://[^\"']+)[\"']", re.I)
HOST = re.compile(r"^[a-z][a-z0-9+.-]*://([^/:?#]+)", re.I)


# ------------------------------------------------------------------------------ events
def to_ts(v) -> float:
    if v is None or v == "":
        return 0.0
    if isinstance(v, (int, float)):
        v = float(v)  # seconds, or milli/micro/nanoseconds since the epoch
        return v / 1e9 if v > 1e17 else v / 1e6 if v > 1e14 else v / 1e3 if v > 1e11 else v
    s = str(v).strip()
    if re.fullmatch(r"\d+(\.\d+)?", s):
        return to_ts(float(s))
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    d = datetime.fromisoformat(s)
    if d.tzinfo is None:
        d = d.replace(tzinfo=timezone.utc)
    return d.timestamp()


def iso(ts: float) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def text(v) -> str:
    if v is None:
        return ""
    if isinstance(v, str):
        return v
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return json.dumps(v)
    return json.dumps(v, separators=(",", ":"), ensure_ascii=False)


def get(ev: dict, path: str):
    cur = ev
    for part in path.split("."):
        if isinstance(cur, str) and cur[:1] in "{[":
            try:
                cur = json.loads(cur)
            except ValueError:
                return None
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def normalize(ev: dict) -> dict:
    """Fill derived fields: tokens, kb, host. Leaves the original fields as they are."""
    e = dict(ev)
    if e.get("tokens") is None and (e.get("tokens_in") is not None or e.get("tokens_out") is not None):
        e["tokens"] = (e.get("tokens_in") or 0) + (e.get("tokens_out") or 0)
    if e.get("kb") is None and isinstance(e.get("bytes"), (int, float)):
        e["kb"] = e["bytes"] / 1024
    if not e.get("host") and isinstance(e.get("url"), str):
        m = HOST.match(e["url"])
        if m:
            e["host"] = m.group(1).lower()
    return e


def fnv1a(s: str) -> str:
    h = 0x811C9DC5
    for b in s.encode("utf-8"):
        h ^= b
        h = (h * 0x01000193) & 0xFFFFFFFF
    return "fnv1a:%08x" % h


def _otlp_value(v: dict):
    for k in ("stringValue", "boolValue", "doubleValue"):
        if k in v:
            return v[k]
    if "intValue" in v:
        return int(v["intValue"])
    if "arrayValue" in v:
        return [_otlp_value(x) for x in v["arrayValue"].get("values", [])]
    if "kvlistValue" in v:
        return {x["key"]: _otlp_value(x.get("value", {})) for x in v["kvlistValue"].get("values", [])}
    return None


def _json(v):
    if isinstance(v, str) and v[:1] in "[{":
        try:
            return json.loads(v)
        except ValueError:
            return v
    return v


def _messages_text(v, role: str | None = None) -> str:
    out = []
    for m in _json(v) or []:
        if not isinstance(m, dict) or (role and m.get("role") != role):
            continue
        for p in m.get("parts", []) or []:
            if isinstance(p, dict) and p.get("type") == "text":
                out.append(text(p.get("content")))
    return "\n".join(out)


def from_span(span: dict) -> list[dict]:
    """One OpenTelemetry span (GenAI semantic conventions) -> aimon events."""
    attrs = span.get("attributes") or {}
    if isinstance(attrs, list):
        attrs = {a["key"]: _otlp_value(a.get("value", {})) for a in attrs}
    ts = to_ts(span.get("startTimeUnixNano") or span.get("start_time") or span.get("ts"))
    base = {"ts": ts, "session": attrs.get("gen_ai.conversation.id"), "agent": attrs.get("gen_ai.agent.name"),
            "user": attrs.get("user.id") or attrs.get("enduser.id"), "tenant": attrs.get("tenant.id")}
    base = {k: v for k, v in base.items() if v is not None}
    if attrs.get("aimon.type"):  # custom events: aimon.<field> attributes
        e = dict(base, type=attrs["aimon.type"])
        e.update({k[6:]: v for k, v in attrs.items() if k.startswith("aimon.") and k != "aimon.type"})
        return [e]
    op = attrs.get("gen_ai.operation.name")
    out: list[dict] = []
    if op in ("chat", "text_completion", "generate_content"):
        prompt = _messages_text(attrs.get("gen_ai.input.messages"), "user")
        if prompt:
            out.append(dict(base, type="prompt", content=prompt))
        out.append(dict(base, type="model_output", content=_messages_text(attrs.get("gen_ai.output.messages")),
                        model=attrs.get("gen_ai.response.model") or attrs.get("gen_ai.request.model"),
                        tokens_in=attrs.get("gen_ai.usage.input_tokens"), tokens_out=attrs.get("gen_ai.usage.output_tokens")))
    elif op == "execute_tool":
        call = dict(base, type="tool_call", tool=attrs.get("gen_ai.tool.name"), args=_json(attrs.get("gen_ai.tool.call.arguments")))
        if attrs.get("server.address"):
            call["server"] = attrs["server.address"]
        if "aimon.approved" in attrs:
            call["approved"] = attrs["aimon.approved"]
        out.append(call)
        if attrs.get("gen_ai.tool.call.result") is not None:
            out.append(dict(base, type="tool_result", tool=attrs.get("gen_ai.tool.name"), content=text(_json(attrs["gen_ai.tool.call.result"]))))
    elif op == "retrieval":
        for d in _json(attrs.get("gen_ai.retrieval.documents")) or []:
            d = d if isinstance(d, dict) else {"content": d}
            out.append(dict(base, type="retrieval", content=text(d.get("content")), source=attrs.get("gen_ai.data_source.id"),
                            doc_tenant=(d.get("metadata") or {}).get("tenant") if isinstance(d.get("metadata"), dict) else None))
    elif op in ("create_memory", "update_memory", "upsert_memory"):
        recs = _json(attrs.get("gen_ai.memory.records")) or []
        content = "\n".join(text(r.get("content") if isinstance(r, dict) else r) for r in recs)
        out.append(dict(base, type="memory_write", content=content, source=attrs.get("aimon.source")))
    elif op == "invoke_agent" and attrs.get("gen_ai.transfer.target.name"):
        out.append(dict(base, type="agent_message", target=attrs["gen_ai.transfer.target.name"], signed=attrs.get("aimon.signed")))
    if attrs.get("gen_ai.tool.definitions") is not None:
        for d in _json(attrs["gen_ai.tool.definitions"]) or []:
            if isinstance(d, dict):
                desc = text(d.get("description"))
                out.append(dict(base, type="tool_definition", server=attrs.get("server.address"), tool=d.get("name"),
                                content=desc, hash=d.get("hash") or fnv1a(desc)))
    if attrs.get("gen_ai.skill.name"):
        out.append(dict(base, type="skill_load", skill=attrs["gen_ai.skill.name"], source=attrs.get("gen_ai.skill.source.uri"),
                        hash=attrs.get("aimon.hash")))
    return [{k: v for k, v in e.items() if v is not None} for e in out]


def parse(data: str) -> list[dict]:
    """JSON Lines, a JSON array, or OTLP/JSON traces -> aimon events."""
    data = data.strip()
    if not data:
        return []
    try:
        docs = [json.loads(data)]
    except ValueError:
        docs = [json.loads(line) for line in data.splitlines() if line.strip()]
    events: list[dict] = []
    for doc in docs:
        items = doc if isinstance(doc, list) else [doc]
        for it in items:
            if isinstance(it, dict) and "resourceSpans" in it:
                for rs in it["resourceSpans"]:
                    for ss in rs.get("scopeSpans", []) or rs.get("instrumentationLibrarySpans", []):
                        for sp in ss.get("spans", []):
                            events += from_span(sp)
            elif isinstance(it, dict) and "type" in it:
                events.append(it)
            elif isinstance(it, dict) and ("attributes" in it or "name" in it):
                events += from_span(it)
    return events


# ------------------------------------------------------------------------------ rules
class Engine:
    """Evaluates the rules of an aimon config over a stream of events, in timestamp order."""

    def __init__(self, config: dict):
        self.params = {k: (v["default"] if isinstance(v, dict) and "default" in v else v) for k, v in (config.get("params") or {}).items()}
        self.patterns = config.get("patterns") or {}
        self.rules = [self._compile(r) for r in config.get("rules", []) if r.get("enabled", True)]
        self.windows: dict = defaultdict(deque)
        self.after: dict = {}
        self.first: dict = {}

    def _resolve(self, v):
        if isinstance(v, str) and v.startswith("$pat."):
            return self.patterns[v[5:]]
        if isinstance(v, str) and v.startswith("$"):
            return self.params[v[1:]]
        return v

    def _cond(self, c: dict) -> dict:
        c = dict(c)
        c["value"] = self._resolve(c.get("value"))
        if c["op"] in ("regex", "not_regex"):
            pats = c["value"] if isinstance(c["value"], list) else [c["value"]]
            c["re"] = [re.compile(p, re.I) for p in pats]
        return c

    def _compile(self, r: dict) -> dict:
        r = dict(r)
        r["where_c"] = [self._cond(c) for c in r.get("where", [])]
        r["any_c"] = [self._cond(c) for c in r.get("any", [])]
        if r.get("threshold"):
            r["threshold"] = {k: self._resolve(v) for k, v in r["threshold"].items()}
        if r.get("after"):
            a = dict(r["after"])
            a["where_c"] = [self._cond(c) for c in a.get("where", [])]
            a["any_c"] = [self._cond(c) for c in a.get("any", [])]
            r["after"] = a
        return r

    def _match(self, c: dict, ev: dict, rid: str):
        """Return evidence text if condition c holds for ev, else None."""
        field = c.get("field", "content")
        v = get(ev, field)
        op, val = c["op"], c.get("value")
        if op == "regex":
            s = text(v)
            n, first = 0, None
            for rx in c["re"]:
                for m in rx.finditer(s):
                    n += 1
                    first = first or m
            if n >= c.get("min", 1):
                a = max(0, first.start() - 40)
                return s[a:first.end() + 40]
            return None
        if op == "not_regex":
            return None if any(rx.search(text(v)) for rx in c["re"]) else f"{field}={text(v)[:80]}"
        if op == "eq":
            return f"{field}={text(v)}" if v == val else None
        if op == "ne":
            return f"{field}={text(v) if v is not None else 'missing'}" if v != val else None
        if op == "in":
            return f"{field}={text(v)}" if v is not None and v in val else None
        if op == "not_in":
            return f"{field}={text(v)}" if v is not None and v not in val else None
        if op == "not_prefix":
            return f"{field}={text(v)}" if isinstance(v, str) and not any(v.startswith(p) for p in val) else None
        if op in ("gt", "gte", "lt"):
            if not isinstance(v, (int, float)) or isinstance(v, bool):
                return None
            ok = v > val if op == "gt" else v >= val if op == "gte" else v < val
            r = math.floor(v * 100 + 0.5) / 100  # round half up, as JavaScript's Math.round does
            return f"{field}={int(r) if r == int(r) else r}" if ok else None
        if op == "exists":
            return f"{field} present" if v is not None else None
        if op == "missing":
            return f"{field} missing" if v is None or v == "" else None
        if op == "contains":
            s = text(v)
            i = s.find(str(val))
            return s[max(0, i - 40):i + len(str(val)) + 40] if i >= 0 else None
        if op == "hidden_unicode":
            s = text(v)
            hits = [ch for ch in s if ord(ch) in HIDDEN]
            return f"{len(hits)} hidden character(s): " + " ".join("U+%04X" % ord(ch) for ch in hits[:6]) if hits else None
        if op == "exfil_url":
            for m in URL_IN_TEXT.finditer(text(v)):
                url = m.group(1) or m.group(2)
                h = HOST.match(url)
                host = h.group(1).lower() if h else ""
                query = url.split("?", 1)[1] if "?" in url else ""
                if host and host not in val and len(query) >= 16:
                    return url[:160]
            return None
        if op == "hosts_not_in":
            if v is None:
                return None
            for it in (v if isinstance(v, list) else [v]):
                h = HOST.match(text(it))
                host = h.group(1).lower() if h else text(it).strip().lower()
                if host and host not in val:
                    return f"{field} host {host}"
            return None
        if op == "ne_field":
            other = get(ev, val)
            return f"{field}={text(v)} but {val}={text(other)}" if v is not None and other is not None and v != other else None
        if op == "changed":
            if v is None:
                return None
            key = (rid,) + tuple(text(get(ev, k)) for k in c.get("key", []))
            if key not in self.first:
                self.first[key] = v
                return None
            return f"{field} {text(self.first[key])} -> {text(v)}" if v != self.first[key] else None
        raise ValueError(f"unknown op {op}")

    def _eval(self, where: list, anyc: list, ev: dict, rid: str):
        ev_list = []
        for c in where:
            e = self._match(c, ev, rid)
            if e is None:
                return None
            ev_list.append(e)
        if anyc:
            hit = None
            for c in anyc:
                hit = self._match(c, ev, rid)
                if hit is not None:
                    break
            if hit is None:
                return None
            ev_list.append(hit)
        return " | ".join(ev_list) if ev_list else ev.get("type", "")

    @staticmethod
    def _group(ev: dict, by: list) -> tuple:
        return tuple(text(get(ev, f)) for f in by or [])

    def feed(self, ev: dict, index: int = 0) -> list[dict]:
        ev = normalize(ev)
        ts = to_ts(ev.get("ts"))
        alerts = []
        for r in self.rules:
            a = r.get("after")
            if a and ev.get("type") in a["types"] and self._eval(a["where_c"], a["any_c"], ev, r["id"] + "/after") is not None:
                self.after[(r["id"],) + self._group(ev, a.get("by"))] = ts
            if ev.get("type") not in r["types"]:
                continue
            evidence = self._eval(r["where_c"], r["any_c"], ev, r["id"])
            if evidence is None:
                continue
            count = None
            if a:
                last = self.after.get((r["id"],) + self._group(ev, a.get("by")))
                if last is None or ts - last > a["window"]:
                    continue
                evidence = f"{evidence} (after injected content {round(ts - last)}s earlier)"
            th = r.get("threshold")
            if th:
                key = (r["id"],) + self._group(ev, th.get("by"))
                win = self.windows[key]
                win.append((ts, float(get(ev, th["sum"]) or 0) if th.get("sum") else 1.0))
                while win and ts - win[0][0] > th["window"]:
                    win.popleft()
                total = sum(x[1] for x in win)
                limit = th.get("gte", th.get("count"))
                if total < limit:
                    continue
                count = len(win)
                evidence = f"{int(total)} {th['sum'] if th.get('sum') else 'events'} in {th['window']}s (limit {limit})"
                win.clear()
            alerts.append({
                "rule": r["id"], "name": r.get("name", r["id"]), "severity": r.get("severity", "medium"), "phase": r.get("phase"),
                "ts": iso(ts), "index": index, "type": ev.get("type"), "session": ev.get("session"), "agent": ev.get("agent"),
                "user": ev.get("user"), "evidence": evidence[:240], "risks": r.get("risks", []), "count": count,
            })
        return alerts

    def run(self, events: list[dict]) -> list[dict]:
        order = sorted(range(len(events)), key=lambda i: (to_ts(events[i].get("ts")), i))
        out = []
        for i in order:
            out += self.feed(events[i], i)
        return out


# ------------------------------------------------------------------------------ incidents
PHASES = ["entry", "execution", "privilege", "persistence", "evasion", "exfiltration", "impact"]
WEIGHT = {"low": 1, "medium": 3, "high": 6, "critical": 10}


def incidents(alerts: list[dict]) -> list[dict]:
    """Group alerts by session into scored incidents, with the attack phases in the order they appeared."""
    groups: dict = {}
    for a in alerts:
        groups.setdefault(a.get("session") or "(no session)", []).append(a)
    out = []
    for sid, xs in groups.items():
        seen: dict = {}
        for a in xs:
            if a.get("phase") and a["phase"] not in seen:
                seen[a["phase"]] = a["ts"]
        chain = sorted(seen, key=lambda ph: (seen[ph], PHASES.index(ph) if ph in PHASES else 99))
        score = sum(WEIGHT.get(a["severity"], 1) for a in xs) + 5 * max(0, len(chain) - 1)
        band = "critical" if score >= 25 else "high" if score >= 12 else "medium" if score >= 5 else "low"
        risks = []
        for a in xs:
            risks += [r for r in a.get("risks", []) if r not in risks]
        out.append({"session": sid, "score": score, "severity": band, "alerts": len(xs), "chain": chain,
                    "rules": sorted({a["rule"] for a in xs}), "risks": risks, "first": xs[0]["ts"], "last": xs[-1]["ts"],
                    "agents": sorted({a["agent"] for a in xs if a.get("agent")}), "users": sorted({a["user"] for a in xs if a.get("user")})})
    out.sort(key=lambda i: (-i["score"], i["first"]))
    return out


# ------------------------------------------------------------------------------ CLI
def load_config(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    if not cfg.get("rules"):
        raise SystemExit(f"{path}: no rules. Export a config from the explorer's Monitor page.")
    return cfg


def summary(alerts: list[dict], n_events: int) -> str:
    by = defaultdict(list)
    for a in alerts:
        by[(a["severity"], a["rule"], a["name"])].append(a)
    lines = [f"{n_events} events, {len(alerts)} alerts", ""]
    for (sev, rid, name), xs in sorted(by.items(), key=lambda kv: (-SEVERITY.get(kv[0][0], 0), kv[0][1])):
        sessions = sorted({str(x.get("session")) for x in xs})
        lines.append(f"{sev.upper():9} {len(xs):4}  {rid:28} {name}")
        lines.append(f"{'':15}sessions: {', '.join(sessions[:6])}{' ...' if len(sessions) > 6 else ''}")
        lines.append(f"{'':15}risks: {', '.join(xs[0]['risks'])}")
    inc = incidents(alerts)
    if inc:
        lines += ["", f"{len(inc)} incidents (alerts grouped by session; score = severity weights + 5 per extra attack phase)", ""]
        for i in inc[:10]:
            lines.append(f"{i['severity'].upper():9} {i['score']:4}  {i['session']:28} {' > '.join(i['chain']) or '-'}  ({i['alerts']} alerts)")
    return "\n".join(lines)


def post(url: str, alert: dict) -> None:
    req = urllib.request.Request(url, data=json.dumps(alert).encode(), headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=10).close()
    except OSError as exc:
        print(f"aimon: webhook failed: {exc}", file=sys.stderr)


def cmd_run(args) -> int:
    cfg = load_config(args.config)
    eng = Engine(cfg)
    fail = SEVERITY.get(args.fail_on or "", 99)
    worst = 0
    out = open(args.out, "a", encoding="utf-8") if args.out else sys.stdout

    def emit(alerts):
        if args.incidents and not args.follow:
            return
        nonlocal worst
        for a in alerts:
            worst = max(worst, SEVERITY.get(a["severity"], 0))
            if not args.summary:
                print(json.dumps(a, ensure_ascii=False), file=out, flush=True)
            if args.webhook and SEVERITY.get(a["severity"], 0) >= SEVERITY.get(args.webhook_min, 3):
                post(args.webhook, a)

    if args.follow:
        n = 0
        with open(args.file, encoding="utf-8") as f:
            f.seek(0, 2)
            print(f"aimon: watching {args.file} with {len(eng.rules)} rules (Ctrl+C to stop)", file=sys.stderr)
            try:
                while True:
                    line = f.readline()
                    if not line:
                        time.sleep(0.5)
                        continue
                    for ev in parse(line):
                        emit(eng.feed(ev, n))
                        n += 1
            except KeyboardInterrupt:
                return 0
    data = sys.stdin.read() if args.file in (None, "-") else open(args.file, encoding="utf-8").read()
    events = parse(data)
    alerts = eng.run(events)
    emit(alerts)
    if args.incidents:
        for a in alerts:
            worst = max(worst, SEVERITY.get(a["severity"], 0))
        for inc in incidents(alerts):
            print(json.dumps(inc, ensure_ascii=False), file=out)
    if args.summary:
        print(summary(alerts, len(events)), file=out)
    return 2 if worst >= fail else 0


def cmd_rules(args) -> int:
    cfg = load_config(args.config)
    for r in cfg["rules"]:
        print(f"{r.get('severity', ''):9} {r['id']:28} {', '.join(r.get('risks', []))}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="aimon", description=__doc__.split("\n\n")[0])
    ap.add_argument("--version", action="version", version=f"aimon {VERSION}")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="run the detections over a file, stdin, or a live log")
    r.add_argument("--config", required=True, help="monitor-config.json exported from the explorer")
    r.add_argument("file", nargs="?", help="events (JSONL, JSON or OTLP/JSON); - or omitted for stdin")
    r.add_argument("--follow", action="store_true", help="keep reading new lines appended to FILE")
    r.add_argument("--summary", action="store_true", help="print a summary table instead of JSON alerts")
    r.add_argument("--incidents", action="store_true", help="print one JSON incident per session instead of alerts")
    r.add_argument("--fail-on", choices=list(SEVERITY), help="exit 2 if an alert of this severity or higher fires")
    r.add_argument("--out", help="append alerts to this file instead of stdout")
    r.add_argument("--webhook", help="POST each alert as JSON to this URL")
    r.add_argument("--webhook-min", default="high", choices=list(SEVERITY), help="lowest severity sent to the webhook")
    r.set_defaults(fn=cmd_run)
    s = sub.add_parser("rules", help="list the rules in a config")
    s.add_argument("--config", required=True)
    s.set_defaults(fn=cmd_rules)
    args = ap.parse_args(argv)
    if getattr(args, "follow", False) and args.file in (None, "-"):
        ap.error("--follow needs a file")
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
