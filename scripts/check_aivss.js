// Check that the browser AIVSS engine (explorer/js/aivss-engine.js) reproduces every reference example the OWASP
// AIVSS project publishes with its calculator (CVSS v4.0 score, Effect Class, U, AIVSS and remediation timelines).
// Run after scripts/build_explorer.py:   node scripts/check_aivss.js
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm");
const root = path.resolve(__dirname, "..");
const E = require(path.join(root, "explorer/js/aivss-engine.js"));
const sandbox = { window: {} };
vm.runInNewContext(fs.readFileSync(path.join(root, "explorer/js/data/aivss.js"), "utf8"), sandbox);
const D = sandbox.window.AIVSS, S = E.Scorer(D);
const fails = [];
D.examples.forEach((ex) => {
  const r = S.score({ cvss: ex.cvss_vector, aivss: ex.aivss_vector, decision: ex.decision }), x = ex.expected;
  const got = { cvss_score: r.cvss_score, nomenclature: r.nomenclature, class: r.effect_class, u: r.u, u_min: r.u_min, u_max: r.u_max,
                aivss: r.aivss, band: r.aivss_band, bod: r.bod, aivss_timeline: D.timelines.labels[r.aivss_timeline], overlay: r.overlay };
  Object.keys(x).forEach((k) => { if (got[k] !== x[k]) fails.push(`${ex.asi} ${k}: expected ${x[k]}, got ${got[k]}`); });
});
// Unknown evidence: a profile with every agentic metric X is a range from A0 to A2 (Section 6.9).
const xr = S.score({ cvss: D.examples[0].cvss_vector, aivss: "AIVSS:1.0/LC:X/CP:X/AP:X/RH:X/ES:X" });
if (xr.effect_class !== "AX" || xr.class_min !== "A0" || xr.class_max !== "A2" || xr.aivss !== xr.cvss_score || !xr.provisional_class || xr.u !== null)
  fails.push("all-X profile: expected AX, range A0-A2, AIVSS = CVSS, U a range; got " + JSON.stringify([xr.effect_class, xr.class_min, xr.class_max, xr.aivss, xr.u]));
if (fails.length) { console.error("AIVSS engine disagrees with the reference examples:\n  " + fails.join("\n  ")); process.exit(1); }
console.log(`AIVSS engine reproduces all ${D.examples.length} reference examples (CVSS v4.0 score, Effect Class, U, AIVSS, BOD 26-04 and AIVSS timelines).`);
