/* OWASP AIVSS v1.0 scoring for the browser and Node.
 *  - CVSS v4.0: the FIRST algorithm (MacroVector lookup, severity distances, interpolation). The lookup table and
 *    the algorithm come from the FIRST / Red Hat reference implementation (BSD-2-Clause; notice in data/aivss.yml).
 *  - AIVSS: the Effect Class ladder, Lookup Table U (Table 11), Lookup Table AIVSS (Table 12), unknown (X) ranges and
 *    the BOD 26-04 remediation timeline with the experimental A2 overlay, as the OWASP reference calculator
 *    aivss-calc implements them (Apache-2.0).
 * Tables come from explorer/js/data/aivss.js (window.AIVSS). scripts/check_aivss.js checks this file reproduces every
 * published reference example. No DOM, no dependencies. */
(function (root) {
  "use strict";
  var BASE = ["AV", "AC", "AT", "PR", "UI", "VC", "VI", "VA", "SC", "SI", "SA"];
  var CVSS_METRICS = {
    AV: ["N", "A", "L", "P"], AC: ["L", "H"], AT: ["N", "P"], PR: ["N", "L", "H"], UI: ["N", "P", "A"],
    VC: ["H", "L", "N"], VI: ["H", "L", "N"], VA: ["H", "L", "N"], SC: ["H", "L", "N"], SI: ["H", "L", "N"], SA: ["H", "L", "N"],
    E: ["X", "A", "P", "U"],
    CR: ["X", "H", "M", "L"], IR: ["X", "H", "M", "L"], AR: ["X", "H", "M", "L"],
    MAV: ["X", "N", "A", "L", "P"], MAC: ["X", "L", "H"], MAT: ["X", "N", "P"], MPR: ["X", "N", "L", "H"], MUI: ["X", "N", "P", "A"],
    MVC: ["X", "H", "L", "N"], MVI: ["X", "H", "L", "N"], MVA: ["X", "H", "L", "N"], MSC: ["X", "H", "L", "N"],
    MSI: ["X", "S", "H", "L", "N"], MSA: ["X", "S", "H", "L", "N"],
    S: ["X", "N", "P"], AU: ["X", "N", "Y"], R: ["X", "A", "U", "I"], V: ["X", "D", "C"], RE: ["X", "L", "M", "H"], U: ["X", "Clear", "Green", "Amber", "Red"]
  };
  var ORDER = Object.keys(CVSS_METRICS);
  var ENV = ["CR", "IR", "AR", "MAV", "MAC", "MAT", "MPR", "MUI", "MVC", "MVI", "MVA", "MSC", "MSI", "MSA"];

  // Severity levels, in tenths, and the highest-severity vectors of each equivalence class (FIRST reference).
  var LV = {
    AV: { N: 0, A: 1, L: 2, P: 3 }, PR: { N: 0, L: 1, H: 2 }, UI: { N: 0, P: 1, A: 2 }, AC: { L: 0, H: 1 }, AT: { N: 0, P: 1 },
    VC: { H: 0, L: 1, N: 2 }, VI: { H: 0, L: 1, N: 2 }, VA: { H: 0, L: 1, N: 2 },
    SC: { H: 1, L: 2, N: 3 }, SI: { S: 0, H: 1, L: 2, N: 3 }, SA: { S: 0, H: 1, L: 2, N: 3 },
    CR: { H: 0, M: 1, L: 2 }, IR: { H: 0, M: 1, L: 2 }, AR: { H: 0, M: 1, L: 2 }
  };
  var MAX_COMPOSED = {
    eq1: { 0: ["AV:N/PR:N/UI:N/"], 1: ["AV:A/PR:N/UI:N/", "AV:N/PR:L/UI:N/", "AV:N/PR:N/UI:P/"], 2: ["AV:P/PR:N/UI:N/", "AV:A/PR:L/UI:P/"] },
    eq2: { 0: ["AC:L/AT:N/"], 1: ["AC:H/AT:N/", "AC:L/AT:P/"] },
    eq3: {
      0: { 0: ["VC:H/VI:H/VA:H/CR:H/IR:H/AR:H/"], 1: ["VC:H/VI:H/VA:L/CR:M/IR:M/AR:H/", "VC:H/VI:H/VA:H/CR:M/IR:M/AR:M/"] },
      1: { 0: ["VC:L/VI:H/VA:H/CR:H/IR:H/AR:H/", "VC:H/VI:L/VA:H/CR:H/IR:H/AR:H/"],
           1: ["VC:L/VI:H/VA:L/CR:H/IR:M/AR:H/", "VC:L/VI:H/VA:H/CR:H/IR:M/AR:M/", "VC:H/VI:L/VA:H/CR:M/IR:H/AR:M/", "VC:H/VI:L/VA:L/CR:M/IR:H/AR:H/", "VC:L/VI:L/VA:H/CR:H/IR:H/AR:M/"] },
      2: { 1: ["VC:L/VI:L/VA:L/CR:H/IR:H/AR:H/"] }
    },
    eq4: { 0: ["SC:H/SI:S/SA:S/"], 1: ["SC:H/SI:H/SA:H/"], 2: ["SC:L/SI:L/SA:L/"] },
    eq5: { 0: ["E:A/"], 1: ["E:P/"], 2: ["E:U/"] }
  };
  var MAX_SEVERITY = { eq1: { 0: 1, 1: 4, 2: 5 }, eq2: { 0: 1, 1: 2 }, eq3eq6: { 0: { 0: 7, 1: 6 }, 1: { 0: 8, 1: 8 }, 2: { 1: 10 } }, eq4: { 0: 6, 1: 5, 2: 4 } };

  function parseCvss(vector) {
    var parts = String(vector || "").trim().split("/");
    if (parts[0] !== "CVSS:4.0") throw new Error("A CVSS v4.0 vector starts with CVSS:4.0/");
    var m = {}, prev = -1;
    parts.slice(1).forEach(function (p) {
      var i = p.indexOf(":");
      if (i < 1) throw new Error("Malformed metric “" + p + "” (expected KEY:VALUE)");
      var k = p.slice(0, i), v = p.slice(i + 1);
      if (!CVSS_METRICS[k]) throw new Error("Unknown CVSS v4.0 metric " + k);
      if (m[k] !== undefined) throw new Error("Duplicate metric " + k);
      var idx = ORDER.indexOf(k);
      if (idx < prev) throw new Error("Metric " + k + " is out of order");
      prev = idx;
      if (CVSS_METRICS[k].indexOf(v) < 0) throw new Error("Illegal value " + v + " for " + k + " (expected " + CVSS_METRICS[k].join(", ") + ")");
      m[k] = v;
    });
    var miss = BASE.filter(function (k) { return !m[k]; });
    if (miss.length) throw new Error("Missing Base metric" + (miss.length > 1 ? "s " : " ") + miss.join(", "));
    return m;
  }
  function toVector(m) { return "CVSS:4.0/" + ORDER.filter(function (k) { return m[k] && (BASE.indexOf(k) >= 0 || m[k] !== "X"); }).map(function (k) { return k + ":" + m[k]; }).join("/"); }
  function eff(m, k) {
    var v = m[k];
    if (k === "E" && (!v || v === "X")) return "A";
    if ((k === "CR" || k === "IR" || k === "AR") && (!v || v === "X")) return "H";
    var mod = m["M" + k];
    if (mod && mod !== "X") return mod;
    return v;
  }
  function macroVector(m) {
    var av = eff(m, "AV"), pr = eff(m, "PR"), ui = eff(m, "UI"), ac = eff(m, "AC"), at = eff(m, "AT");
    var vc = eff(m, "VC"), vi = eff(m, "VI"), va = eff(m, "VA"), sc = eff(m, "SC"), si = eff(m, "SI"), sa = eff(m, "SA");
    var e = eff(m, "E"), cr = eff(m, "CR"), ir = eff(m, "IR"), ar = eff(m, "AR");
    var eq1 = av === "N" && pr === "N" && ui === "N" ? 0 : (av === "N" || pr === "N" || ui === "N") && av !== "P" ? 1 : 2;
    var eq2 = ac === "L" && at === "N" ? 0 : 1;
    var eq3 = vc === "H" && vi === "H" ? 0 : vc === "H" || vi === "H" || va === "H" ? 1 : 2;
    var eq4 = m.MSI === "S" || m.MSA === "S" ? 0 : sc === "H" || si === "H" || sa === "H" ? 1 : 2;
    var eq5 = { A: 0, P: 1, U: 2 }[e];
    var eq6 = (cr === "H" && vc === "H") || (ir === "H" && vi === "H") || (ar === "H" && va === "H") ? 0 : 1;
    return "" + eq1 + eq2 + eq3 + eq4 + eq5 + eq6;
  }
  function cvssScore(m, lookup) {
    if (["VC", "VI", "VA", "SC", "SI", "SA"].every(function (k) { return eff(m, k) === "N"; })) return 0;
    var mv = macroVector(m), value = lookup[mv];
    if (value === undefined) throw new Error("MacroVector " + mv + " is not a valid CVSS v4.0 equivalence class");
    var d = mv.split("").map(Number), eq1 = d[0], eq2 = d[1], eq3 = d[2], eq4 = d[3], eq5 = d[4], eq6 = d[5];
    function at(a, b, c, e4, e5, e6) { var v = lookup["" + a + b + c + e4 + e5 + e6]; return v === undefined ? NaN : v; }
    var lower1 = at(eq1 + 1, eq2, eq3, eq4, eq5, eq6), lower2 = at(eq1, eq2 + 1, eq3, eq4, eq5, eq6), lower36;
    if (eq3 === 0 && eq6 === 0) {
      var left = at(eq1, eq2, eq3, eq4, eq5, eq6 + 1), right = at(eq1, eq2, eq3 + 1, eq4, eq5, eq6);
      lower36 = left > right ? left : right;
    } else if (eq3 === 1 && eq6 === 0) lower36 = at(eq1, eq2, eq3, eq4, eq5, eq6 + 1);
    else if ((eq3 === 1 && eq6 === 1) || (eq3 === 0 && eq6 === 1)) lower36 = at(eq1, eq2, eq3 + 1, eq4, eq5, eq6);
    else lower36 = at(eq1, eq2, eq3 + 1, eq4, eq5, eq6 + 1);
    var lower4 = at(eq1, eq2, eq3, eq4 + 1, eq5, eq6), lower5 = at(eq1, eq2, eq3, eq4, eq5 + 1, eq6);

    var maxes = [];
    MAX_COMPOSED.eq1[eq1].forEach(function (a) { MAX_COMPOSED.eq2[eq2].forEach(function (b) { MAX_COMPOSED.eq3[eq3][eq6].forEach(function (c) {
      MAX_COMPOSED.eq4[eq4].forEach(function (x) { MAX_COMPOSED.eq5[eq5].forEach(function (y) { maxes.push(a + b + c + x + y); }); }); }); }); });
    var names = ["AV", "PR", "UI", "AC", "AT", "VC", "VI", "VA", "SC", "SI", "SA", "CR", "IR", "AR"], dist = {};
    for (var i = 0; i < maxes.length; i++) {
      var mx = {};
      maxes[i].split("/").forEach(function (p) { if (p) { var kv = p.split(":"); mx[kv[0]] = kv[1]; } });
      var ok = true;
      names.forEach(function (k) { dist[k] = LV[k][eff(m, k)] - LV[k][mx[k]]; if (dist[k] < 0) ok = false; });
      if (ok) break;
    }
    // Distances are kept in tenths (integers) and scaled back, as the reference does with step = 0.1.
    var cur1 = (dist.AV + dist.PR + dist.UI) * 0.1, cur2 = (dist.AC + dist.AT) * 0.1;
    var cur36 = (dist.VC + dist.VI + dist.VA + dist.CR + dist.IR + dist.AR) * 0.1, cur4 = (dist.SC + dist.SI + dist.SA) * 0.1;
    var step = 0.1, n = 0, sum = 0;
    function add(avail, cur, maxSev) { if (!isNaN(avail)) { n++; sum += avail * (cur / (maxSev * step)); } }
    add(value - lower1, cur1, MAX_SEVERITY.eq1[eq1]);
    add(value - lower2, cur2, MAX_SEVERITY.eq2[eq2]);
    add(value - lower36, cur36, MAX_SEVERITY.eq3eq6[eq3][eq6]);
    add(value - lower4, cur4, MAX_SEVERITY.eq4[eq4]);
    if (!isNaN(value - lower5)) n++; // EQ5 always contributes a proportion of 0
    value -= n ? sum / n : 0;
    if (value < 0) value = 0;
    if (value > 10) value = 10;
    return Math.floor((value + 1e-6) * 10 + 0.5) / 10;
  }
  function severity(s) { return s === 0 ? "None" : s < 4 ? "Low" : s < 7 ? "Medium" : s < 9 ? "High" : "Critical"; }
  function nomenclature(m) {
    var threat = (m.E || "X") !== "X", env = ENV.some(function (k) { return (m[k] || "X") !== "X"; });
    return threat && env ? "CVSS-BTE" : threat ? "CVSS-BT" : env ? "CVSS-BE" : "CVSS-B";
  }

  // ---------------------------------------------------------------- AIVSS
  var AGENTIC = ["LC", "CP", "AP", "RH", "ES"];
  function parseAivss(vector) {
    var parts = String(vector || "").trim().split("/");
    if (parts[0] !== "AIVSS:1.0") throw new Error("An AIVSS vector starts with AIVSS:1.0/");
    var p = {};
    parts.slice(1).forEach(function (x) { var kv = x.split(":"); p[kv[0]] = kv[1]; });
    AGENTIC.forEach(function (k) { if (!p[k]) throw new Error("Missing AIVSS metric " + k); });
    return p;
  }
  function aivssVector(p) { return "AIVSS:1.0/" + AGENTIC.map(function (k) { return k + ":" + p[k]; }).join("/"); }

  function Scorer(D) {
    var ladder = D.ladder.map(function (step) {
      return { cls: step["class"], any: step.any.map(function (clause) {
        return clause.split("+").map(function (t) { var kv = t.trim().split(":"); return { k: kv[0], vs: kv[1].split("|") }; });
      }) };
    });
    var values = {}; D.metrics.forEach(function (m) { values[m.id] = m.values.map(function (v) { return v.v; }); });

    function effectClass(p) {
      for (var i = 0; i < ladder.length; i++) {
        var st = ladder[i];
        if (!st.any.length) return st.cls;
        if (st.any.some(function (clause) { return clause.every(function (t) { return t.vs.indexOf(p[t.k]) >= 0; }); })) return st.cls;
      }
      return "A0";
    }
    function complete(p, fill) { var q = {}; AGENTIC.forEach(function (k) { q[k] = p[k] === "X" && fill[k] ? fill[k] : p[k]; }); return q; }
    function classRange(p) { return [effectClass(complete(p, D.x_min)), effectClass(complete(p, D.x_max))]; }
    function pointU(p) {
      var c = effectClass(p), key = c === "A2" ? (p.RH === "D" ? "A2_RH" : "A2_not_RH") : c === "A1" ? "A1" : "A0";
      return D.table_u[key][p.ES];
    }
    function uRange(p) {
      var opts = AGENTIC.map(function (k) { return p[k] === "X" ? values[k].filter(function (v) { return v !== "X"; }) : [p[k]]; });
      var lo = Infinity, hi = -Infinity;
      (function walk(i, acc) {
        if (i === AGENTIC.length) { var u = pointU(acc); lo = Math.min(lo, u); hi = Math.max(hi, u); return; }
        opts[i].forEach(function (v) { var nx = {}; for (var k in acc) nx[k] = acc[k]; nx[AGENTIC[i]] = v; walk(i + 1, nx); });
      })(0, {});
      return [lo, hi];
    }
    function lookup(cvss, cls) {
      var band = severity(cvss);
      if (cls === "A0" || cls === "AX") return { aivss: cvss, cell: null, rule: "cvss_score_unchanged", band: band };
      var cell = D.table_aivss[band][cls], v = Math.max(cvss, cell);
      return { aivss: v, cell: cell, rule: cell >= cvss ? "cell" : "cvss_score_floor", band: band };
    }
    function boundaryAdjacent(cvss, cls) {
      var t = Math.round(cvss * 10);
      for (var i = 0; i < D.band_edges_tenths.length; i++) {
        var below = D.band_edges_tenths[i][0], above = D.band_edges_tenths[i][1];
        if (below - 1 <= t && t <= above + 1) return lookup((t <= below ? above : below) / 10, cls === "AX" ? "A0" : cls).aivss;
      }
      return null;
    }
    function timeline(dec) {
      var row = D.timelines.bod.filter(function (r) { return r.kev === !!dec.kev && r.exposed === !!dec.exposed && r.automatable === !!dec.automatable && r.impact === dec.impact; })[0];
      return row ? row.timeline : null;
    }
    function escalate(t, cls) {
      if (cls !== "A2" || t === "3DF") return t;
      var u = D.timelines.urgency, i = u.indexOf(t), ceil = u.indexOf("3D");
      return u[Math.min(i + 1, ceil)];
    }
    /* Score one exploit path: inputs {cvss: vector, aivss: {LC..ES} or vector, decision: {kev, exposed, automatable, impact}}. */
    function score(input) {
      var m = typeof input.cvss === "string" ? parseCvss(input.cvss) : input.cvss;
      var p = typeof input.aivss === "string" ? parseAivss(input.aivss) : input.aivss;
      AGENTIC.forEach(function (k) { if (values[k].indexOf(p[k]) < 0) throw new Error("Illegal value " + p[k] + " for " + k); });
      var cvss = cvssScore(m, D.cvss_lookup), cls = effectClass(p), rng = classRange(p), ur = uRange(p), lk = lookup(cvss, cls);
      var xs = AGENTIC.filter(function (k) { return p[k] === "X"; });
      var out = {
        cvss_vector: toVector(m), cvss_score: cvss, cvss_band: severity(cvss), nomenclature: nomenclature(m), macrovector: macroVector(m),
        aivss_vector: aivssVector(p), effect_class: cls, class_min: rng[0], class_max: rng[1],
        u: ur[0] === ur[1] ? ur[0] : null, u_min: ur[0], u_max: ur[1],
        aivss: lk.aivss, aivss_band: severity(lk.aivss), table_cell: lk.cell, rule: lk.rule,
        aivss_min: lookup(cvss, rng[0]).aivss, aivss_max: lookup(cvss, rng[1]).aivss,
        boundary_adjacent: boundaryAdjacent(cvss, cls),
        x_metrics: xs, evidence_incomplete: xs.length > 0, provisional_class: rng[0] !== rng[1], provisional_u: ur[0] !== ur[1]
      };
      if (input.decision && input.decision.impact) {
        out.bod = timeline(input.decision);
        out.aivss_timeline = escalate(out.bod, cls);
        out.overlay = cls === "A2";
      }
      return out;
    }
    return { score: score, effectClass: effectClass, classRange: classRange, uRange: uRange, lookup: lookup, timeline: timeline, escalate: escalate };
  }

  var api = { parseCvss: parseCvss, toVector: toVector, macroVector: macroVector, cvssScore: cvssScore, severity: severity, nomenclature: nomenclature,
              parseAivss: parseAivss, aivssVector: aivssVector, Scorer: Scorer, CVSS_METRICS: CVSS_METRICS, BASE: BASE, AGENTIC: AGENTIC };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.AIVSSEngine = api;
})(typeof window !== "undefined" ? window : this);
