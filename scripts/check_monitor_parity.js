// Check that the browser engine (explorer/js/monitor-engine.js) raises exactly the alerts the Python
// reference engine (tools/aimon/aimon.py) raised on the test bench. Run after scripts/build_explorer.py.
//   node scripts/check_monitor_parity.js
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm");
const root = path.resolve(__dirname, "..");
const E = require(path.join(root, "explorer/js/monitor-engine.js"));
const sandbox = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(root, "explorer/js/data/monitoring.js"), "utf8"), sandbox);
const M = sandbox.window.AIMON;
const params = {}; Object.keys(M.params).forEach((k) => { params[k] = M.params[k].default; });
const cfg = { params, patterns: M.patterns, rules: M.rules };
const js = new E.Engine(cfg).run(M.demo.events).map((a) => a.rule + "@" + a.index);
const py = M.demo.reference.map((r) => r[0] + "@" + r[1]);
const otel = E.parse(fs.readFileSync(path.join(root, "tools/aimon/examples/otel-sample.json"), "utf8"));
if (JSON.stringify(js) !== JSON.stringify(py)) {
  console.error("Monitor engines disagree.\n  only in JS: " + js.filter((x) => !py.includes(x)).join(", ") + "\n  only in Python: " + py.filter((x) => !js.includes(x)).join(", "));
  process.exit(1);
}
const inc = E.incidents(new E.Engine(cfg).run(M.demo.events)).map((i) => [i.session, i.score, i.chain]);
if (JSON.stringify(inc) !== JSON.stringify(M.demo.incidents)) { console.error("Monitor engines group incidents differently."); process.exit(1); }
if (otel.length !== 5) { console.error("OTLP sample parsed into " + otel.length + " events, expected 5"); process.exit(1); }
console.log("Monitor engines agree: " + js.length + " alerts and " + inc.length + " incidents on " + M.demo.events.length + " test-bench events; OTLP sample parsed.");
