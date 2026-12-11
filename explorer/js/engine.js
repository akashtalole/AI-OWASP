/* Risk engine: which OWASP risks apply to a system profile, how they are scored,
 * and which control families address them.
 *
 * The score is a planning heuristic, not an OWASP rating:
 *   scope      Agentic Top 10 and T1-T17 apply only to systems with an agent; the MCP Top 10 only with MCP servers;
 *              the Agentic Skills Top 10 only with agent skills
 *   base       rank within its list (rank 1 = 1.00, last rank = 0.64); the 21 data security risks are a catalog,
 *              not a ranked top 10 (0.85 down to 0.60); T1-T17 are unranked (0.70); the Agentic Skills Top 10
 *              uses its own severity (critical 1.00, high 0.85, medium 0.70)
 *   likelihood 0.4 + 0.6 x share of the risk's components present in the system
 *   boost      the strongest theme driver: exposure for injection, trust and availability risks;
 *              data sensitivity for leakage, poisoning, model and governance risks;
 *              autonomy for agency, identity, output/code and multi-agent risks
 *   score      100 x base x likelihood x boost / 1.3, capped at 100
 *   band       75+ critical, 55+ high, 35+ medium, else low */
(function () {
  "use strict";
  var O = window.OAI;
  var LIST = {}, BY_LIST = {};
  O.lists.forEach(function (l) { LIST[l.id] = l; BY_LIST[l.id] = []; });
  Object.keys(O.risks).forEach(function (id) { var r = O.risks[id]; BY_LIST[r.l].push(r); });
  Object.keys(BY_LIST).forEach(function (k) { BY_LIST[k].sort(function (a, b) { return a.n - b.n; }); });
  var CTL = {}; O.controls.forEach(function (c) { CTL[c.id] = c; });
  var SC = {}; O.scenarios.forEach(function (s) { SC[s.id] = s; });

  var LENSES = [
    ["current", "Current lists"], ["llm26", "LLM 2026"], ["llm25", "LLM 2025"], ["asi", "Agentic"],
    ["ast", "Skills"], ["mcp", "MCP"], ["dsgai", "Data"], ["tax", "Threats T1–T17"]
  ];
  function lensLists(lens) {
    if (!lens || lens === "current") return O.lists.filter(function (l) { return l.current; }).map(function (l) { return l.id; });
    if (lens === "board") return O.lists.filter(function (l) { return l.board; }).map(function (l) { return l.id; });
    return lens.split(",").filter(function (x) { return LIST[x]; });
  }
  function risksIn(lists) {
    var out = []; lists.forEach(function (l) { out = out.concat(BY_LIST[l] || []); }); return out;
  }

  var DRIVER = {
    injection: "exposure", trust: "exposure", availability: "exposure",
    leakage: "data", poisoning: "data", model: "data", governance: "data", supply: "data",
    agency: "autonomy", identity: "autonomy", output: "autonomy", multiagent: "autonomy"
  };
  var WEIGHT = { exposure: 0.15, data: 0.12, autonomy: 0.13 };

  var GATE = { asi: ["agent", "multi"], tax: ["agent", "multi"], mcp: ["mcp"], ast: ["skills"] };
  var SEV_BASE = { Critical: 1, High: 0.85, Medium: 0.7, Low: 0.55 };
  /* Does a list apply to a system with these components at all? */
  function inScope(lid, have) {
    var g = GATE[lid]; if (!g) return true;
    return g.some(function (c) { return have[c]; });
  }
  function base(r) {
    if (r.l === "tax") return 0.7;
    if (r.sev && SEV_BASE[r.sev]) return SEV_BASE[r.sev];
    var N = BY_LIST[r.l].length, f = (r.n - 1) / Math.max(1, N - 1);
    return r.l === "dsgai" ? 0.85 - 0.25 * f : 1 - 0.36 * f;
  }
  function band(s) { return s >= 75 ? ["c", "Critical"] : s >= 55 ? ["h", "High"] : s >= 35 ? ["m", "Medium"] : ["l", "Low"]; }

  /* profile: {comps: [...], exposure: 0-2, data: 0-3, autonomy: 0-3} */
  function assess(profile, lists) {
    var have = {}; profile.comps.forEach(function (c) { have[c] = 1; });
    var out = [];
    risksIn(lists).forEach(function (r) {
      if (!inScope(r.l, have)) return;
      var hits = r.c.filter(function (c) { return have[c]; });
      if (!hits.length) return;
      var share = hits.length / r.c.length, lik = 0.4 + 0.6 * share;
      var boost = 1, why = "";
      r.th.forEach(function (t) {
        var d = DRIVER[t], f = 1 + WEIGHT[d] * (profile[d] || 0);
        if (f > boost) { boost = f; why = d; }
      });
      var s = Math.min(100, Math.round(100 * base(r) * lik * boost / 1.3));
      out.push({ r: r, score: s, band: band(s), hits: hits, share: share, driver: why });
    });
    out.sort(function (a, b) { return b.score - a.score || a.r.l.localeCompare(b.r.l) || a.r.n - b.r.n; });
    return out;
  }

  /* Control families that address the given assessed risks, with the matching OWASP text. */
  function controls(assessed) {
    var by = {}; assessed.forEach(function (a) { by[a.r.id] = a; });
    return O.controls.map(function (c) {
      var risks = {}, items = [];
      c.refs.forEach(function (ref) {
        var a = by[ref[0]]; if (!a) return;
        risks[ref[0]] = a; items.push(ref);
      });
      var ids = Object.keys(risks), prio = 0, crit = 0;
      ids.forEach(function (id) { prio += risks[id].score; if (risks[id].band[0] === "c") crit++; });
      return { c: c, risks: ids.map(function (id) { return risks[id]; }).sort(function (a, b) { return b.score - a.score; }),
               items: items, prio: prio, crit: crit };
    }).filter(function (x) { return x.risks.length; }).sort(function (a, b) { return b.prio - a.prio; });
  }

  function scenarioProfile(id) {
    var s = SC[id] || O.scenarios[0];
    return { sc: s.id, comps: s.comps.slice(), exposure: s.exposure, data: s.data, autonomy: s.autonomy };
  }
  /* Risks of a list that touch a component (optionally only those in scope for a system). */
  function atComponent(comp, lists, comps) {
    var have = null; if (comps) { have = {}; comps.forEach(function (c) { have[c] = 1; }); }
    return risksIn(lists).filter(function (r) { return r.c.indexOf(comp) >= 0 && (!have || inScope(r.l, have)); });
  }
  /* Best scenario to show a risk on: most of its components present. */
  function bestScenario(r) {
    var best = null, bs = -1;
    O.scenarios.forEach(function (s) {
      var have = {}; s.comps.forEach(function (c) { have[c] = 1; });
      if (!inScope(r.l, have)) return;
      var n = r.c.filter(function (c) { return have[c]; }).length / r.c.length;
      if (n > bs) { bs = n; best = s; }
    });
    return best;
  }

  var EXPOSURE = ["Internal users", "Customer-facing", "Public internet"];
  var DATA = ["Public", "Internal", "Confidential", "Regulated / PII"];
  var AUTONOMY = ["L0 · suggests only", "L1 · human approves each action", "L2 · acts with oversight", "L3 · fully autonomous"];

  function profileText(p) {
    return EXPOSURE[p.exposure] + " · " + DATA[p.data] + " data · autonomy " + AUTONOMY[p.autonomy];
  }

  function mdEscape(s) { return String(s).replace(/\|/g, "\\|").replace(/\n/g, " "); }
  /* Markdown threat model for a profile. */
  function brief(title, p, lists, assessed, ctl, opts) {
    opts = opts || {};
    var CLD = O.cloud || {}, SH = (O.cheats && O.cheats.sheets) || [];
    var L = [];
    L.push("# Threat model: " + title, "");
    L.push("_Generated by the OWASP AI Security Explorer. Risk text: OWASP Foundation, CC BY-SA 4.0. Scores are a planning heuristic, not an OWASP rating._", "");
    L.push("**Profile:** " + profileText(p), "");
    L.push("**Components:** " + p.comps.map(function (c) { return O.components[c].name; }).join(", "), "");
    L.push("**Lists:** " + lists.map(function (l) { return LIST[l].name; }).join("; "), "");
    var counts = { c: 0, h: 0, m: 0, l: 0 }; assessed.forEach(function (a) { counts[a.band[0]]++; });
    L.push("**Summary:** " + assessed.length + " applicable risks — " + counts.c + " critical, " + counts.h + " high, " + counts.m + " medium, " + counts.l + " low.", "");
    L.push("## Risk register", "", "| Score | Band | Risk | List | Where | Top mitigation |", "|---:|---|---|---|---|---|");
    assessed.forEach(function (a) {
      var m = a.r.m[0] ? (a.r.m[0][0] ? a.r.m[0][0] + ": " : "") + a.r.m[0][1] : "";
      L.push("| " + a.score + " | " + a.band[1] + " | " + mdEscape(a.r.id + " " + a.r.t) + " | " + LIST[a.r.l].short + " | " +
        mdEscape(a.hits.map(function (c) { return O.components[c].name; }).join(", ")) + " | " + mdEscape(m.slice(0, 160)) + " |");
    });
    L.push("", "## Control plan", "");
    Object.keys(O.phases).forEach(function (ph) {
      var xs = ctl.filter(function (x) { return x.c.phase === ph; });
      if (!xs.length) return;
      L.push("### " + O.phases[ph], "");
      xs.forEach(function (x) {
        L.push("- **" + x.c.name + "** — addresses " + x.risks.length + " risks (" + x.risks.slice(0, 6).map(function (a) { return a.r.id; }).join(", ") + (x.risks.length > 6 ? ", …" : "") + ")");
        if (opts.cloud && opts.cloud !== "none" && CLD.controls && CLD.controls[x.c.id]) {
          L.push("  - " + (opts.cloud === "azure" ? "Azure" : "AWS") + " (editorial): " + CLD.controls[x.c.id][opts.cloud].map(function (i) {
            var sv = CLD.services[opts.cloud][i]; return sv ? "[" + sv.name + "](" + sv.url + ")" : i; }).join(", "));
        }
        var sh = SH.filter(function (s) { return s.ctl.indexOf(x.c.id) >= 0; }).slice(0, 3);
        if (sh.length) L.push("  - OWASP Cheat Sheets: " + sh.map(function (s) { return "[" + s.t + "](" + s.u + ")"; }).join(", "));
      });
      L.push("");
    });
    var qs = [];
    assessed.forEach(function (a) { (a.r.q || []).forEach(function (q) { qs.push("- [ ] " + a.r.id + ": " + q); }); });
    if (qs.length) L.push("## Am I vulnerable? (MCP Top 10 checklists)", "", qs.join("\n"), "");
    L.push("## Mitigations for critical and high risks", "");
    assessed.filter(function (a) { return a.band[0] === "c" || a.band[0] === "h"; }).forEach(function (a) {
      L.push("### " + a.r.id + " " + a.r.t + " (" + a.score + ")", "");
      a.r.m.slice(0, 6).forEach(function (m) { L.push("- " + (m[0] ? "**" + m[0] + "** " : "") + m[1]); });
      L.push("");
    });
    return L.join("\n");
  }
  function csv(assessed) {
    function q(s) { return '"' + String(s).replace(/"/g, '""') + '"'; }
    var rows = [["score", "band", "id", "title", "list", "components", "themes", "mitigations", "guide"].join(",")];
    assessed.forEach(function (a) {
      rows.push([a.score, a.band[1], a.r.id, q(a.r.t), q(LIST[a.r.l].short), q(a.hits.join(" ")), q(a.r.th.join(" ")), a.r.k.mit, q(a.r.g)].join(","));
    });
    return rows.join("\n");
  }

  O.engine = { LIST: LIST, BY_LIST: BY_LIST, CTL: CTL, SC: SC, LENSES: LENSES, lensLists: lensLists, risksIn: risksIn,
               assess: assess, controls: controls, band: band, inScope: inScope, GATE: GATE, scenarioProfile: scenarioProfile, atComponent: atComponent,
               bestScenario: bestScenario, profileText: profileText, brief: brief, csv: csv,
               EXPOSURE: EXPOSURE, DATA: DATA, AUTONOMY: AUTONOMY };
})();
