# aimon: OWASP-mapped security detections for LLM and agent telemetry

`aimon.py` runs the detections you design on the explorer's
[Monitor page](https://akashtalole.github.io/AI-OWASP/monitor.html) over your own telemetry.
It is a single Python file with no dependencies beyond the standard library (Python 3.10+).

```bash
# list the rules in a config exported from the explorer
python aimon.py rules --config monitor-config.json

# a saved trace: one JSON alert per line, or a summary table
python aimon.py run --config monitor-config.json events.jsonl
python aimon.py run --config monitor-config.json events.jsonl --summary

# incidents: alerts grouped by session, scored, with the attack phases they span
python aimon.py run --config monitor-config.json events.jsonl --incidents

# in CI: exit code 2 when a high or critical alert fires
python aimon.py run --config monitor-config.json traces.jsonl --fail-on high --summary

# live: follow a growing log, append alerts to a file, post high and critical alerts to a webhook
python aimon.py run --config monitor-config.json --follow /var/log/agent/events.jsonl \
    --out alerts.jsonl --webhook https://hooks.example.com/aimon
```

## Input

- **aimon events**, one JSON object per line (or a JSON array): `{"ts": "...", "type": "tool_call", "session": "...", ...}`.
  Types and fields are listed on the explorer's Monitor page ("Take it with you") and in the guide's
  [AI security monitoring](https://akashtalole.github.io/AI-OWASP/guide/monitoring/) page.
- **OpenTelemetry traces** in OTLP/JSON that follow the GenAI semantic conventions: chat, `execute_tool`,
  `retrieval`, memory and `invoke_agent` spans are converted to events. Spans with an `aimon.type`
  attribute pass their `aimon.*` attributes through, for runtime events such as shell commands.

## Files

| File | What it is |
| --- | --- |
| `aimon.py` | The runner. |
| `examples/monitor-config.json` | Every detection with default settings. Export your own from the explorer. |
| `examples/demo-events.jsonl` | The explorer's simulated day: normal traffic with 28 attacks in it. |
| `examples/otel-sample.json` | A short OTLP/JSON trace with GenAI attributes. |

The rule language is implemented twice, here and in `explorer/js/monitor-engine.js`; the site build
checks that both raise identical alerts on the simulated day. Detections and their OWASP mapping are
editorial (`sources/monitoring.yml`): a starting point to tune for your system, not a guarantee.
