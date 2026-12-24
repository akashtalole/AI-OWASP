/* Shared UI helpers: header/nav, theme, URL state, toast, download, risk and control details.
 * Header, theme and URL-state helpers adapted from CloudAI Stack Selector
 * (https://github.com/akashtalole/CloudAI-Stack-Selector, Apache License 2.0). */
(function () {
  "use strict";
  var O = window.OAI, E = O.engine;
  var THEME_KEY = "oai-theme";

  function esc(s) { return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function $(sel, root) { return (root || document).querySelector(sel); }
  /* Escaped text with `inline code` rendered as code. */
  function md(s) { return esc(s).replace(/`([^`]+)`/g, "<code>$1</code>"); }
  function theme(t) {
    if (t) localStorage.setItem(THEME_KEY, t);
    t = t || new URLSearchParams(location.search).get("theme") || localStorage.getItem(THEME_KEY) ||
        (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    document.documentElement.setAttribute("data-theme", t);
    return t;
  }
  theme();

  var NAV = [["index.html", "Scenarios"], ["board.html", "Board"], ["assess.html", "Assess"], ["aivss.html", "AIVSS"], ["catalog.html", "Catalog"],
             ["controls.html", "Controls"], ["cloud.html", "Cloud"], ["sdlc.html", "SDLC"], ["compare.html", "Compare"], ["library.html", "Library"],
             ["projects.html", "Projects"], ["monitor.html", "Monitor"], ["grc.html", "GRC"]];
  function header(active, extra) {
    var h = document.getElementById("top");
    h.className = "bar";
    h.innerHTML = '<a class="brand" href="index.html" title="OWASP AI Security Explorer home">' +
      '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.6-3 8.4-7 10-4-1.6-7-5.4-7-10V6z"/><path d="M9 12l2 2 4-4"/></g></svg>' +
      "<span>OWASP AI Security Explorer</span></a>" +
      '<nav class="nav" aria-label="Primary">' + NAV.map(function (n) {
        return '<a href="' + n[0] + '"' + (n[0] === active ? ' class="on" aria-current="page"' : "") + ">" + n[1] + "</a>";
      }).join("") + '<a class="ext" href="guide/" title="The full text of every risk and report">Guide</a></nav>' + (extra || "") +
      '<div class="spacer"></div><button class="btn" id="btn-theme" title="Toggle light / dark" aria-label="Toggle light or dark theme">Light / Dark</button>';
    $("#btn-theme").addEventListener("click", function () {
      var t = theme(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark");
      document.dispatchEvent(new CustomEvent("oai-theme", { detail: t }));
    });
  }
  function params() { return new URLSearchParams(location.search); }
  function setParams(obj, defaults) {
    var q = new URLSearchParams();
    Object.keys(obj).forEach(function (k) { var v = obj[k]; if (v !== "" && v != null && (!defaults || defaults[k] !== v)) q.set(k, v); });
    var s = q.toString();
    history.replaceState(null, "", s ? "?" + s : location.pathname);
  }
  var toastT;
  function toast(msg) {
    var t = document.getElementById("toast");
    if (!t) { t = document.createElement("div"); t.id = "toast"; t.setAttribute("role", "status"); document.body.appendChild(t); }
    t.textContent = msg; t.hidden = false; clearTimeout(toastT); toastT = setTimeout(function () { t.hidden = true; }, 2200);
  }
  function download(name, text, mime) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([text], { type: mime || "text/plain" }));
    a.download = name; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
  }
  function copy(text, msg) {
    (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject()).then(function () { toast(msg || "Copied"); },
      function () { download("owasp-ai.md", text, "text/markdown"); toast("Clipboard blocked: downloaded instead"); });
  }
  function seg(el, value, fn) {
    el.querySelectorAll("button").forEach(function (b) { b.classList.toggle("on", b.dataset.v === String(value)); });
    el.onclick = function (e) {
      var b = e.target.closest("button"); if (!b) return;
      el.querySelectorAll("button").forEach(function (x) { x.classList.toggle("on", x === b); });
      fn(b.dataset.v);
    };
  }

  function listPill(lid) { var l = E.LIST[lid]; return '<span class="lp" style="--lc:' + l.color + '">' + esc(l.short) + "</span>"; }
  function themePill(t) { return '<span class="pill">' + esc(O.themes[t]) + "</span>"; }
  function sevPill(a) { return '<span class="sev ' + a.band[0] + '" title="Planning score ' + a.score + '/100">' + a.band[1] + " " + a.score + "</span>"; }
  function rid(r) { return '<span class="rid" style="--lc:' + E.LIST[r.l].color + '">' + esc(r.id) + "</span>"; }
  function riskLink(r, cls) { return '<a href="#" data-rid="' + esc(r.id) + '"' + (cls ? ' class="' + cls + '"' : "") + ">" + rid(r) + " " + esc(r.t) + "</a>"; }
  function guideHref(r) { return r.g; }

  // ---------- cheat sheets and cloud ----------
  var CH = (O.cheats && O.cheats.sheets) || [], CL = O.cloud || {};
  var EVO_PREV = {}; (O.evolution || []).forEach(function (e) { if (e.from && /:2026$/.test(e.to)) EVO_PREV[e.to] = e.from; });
  function ctlFamilies(r) { return O.controls.filter(function (c) { return c.refs.some(function (ref) { return ref[0] === r.id; }); }).map(function (c) { return c.id; }); }
  /* Cheat sheets for a risk: those that cite it, then AI sheets on its components, then sheets for its control families. */
  function cheatsFor(r, limit) {
    var out = [], seen = {};
    function add(sh, why) { if (!seen[sh.id]) { seen[sh.id] = 1; out.push({ sh: sh, why: why }); } }
    CH.forEach(function (sh) { if (sh.cites.indexOf(r.id) >= 0) add(sh, "cites " + r.id.split(":")[0]); });
    CH.forEach(function (sh) { if (sh.ai && sh.c.some(function (c) { return r.c.indexOf(c) >= 0; })) add(sh, "AI, same components"); });
    var fams = ctlFamilies(r);
    CH.forEach(function (sh) { if (!sh.ai && sh.ctl.some(function (c) { return fams.indexOf(c) >= 0; }) && sh.c.some(function (c) { return r.c.indexOf(c) >= 0; })) add(sh, "control family"); });
    return out.slice(0, limit || 6);
  }
  function sheetLink(sh) { return '<a href="' + esc(sh.u) + '" target="_blank" rel="noopener">' + esc(sh.t) + " ↗</a>"; }
  function svcChip(cloud, id) {
    var sv = CL.services && CL.services[cloud][id]; if (!sv) return "";
    return '<a class="pill svc svc--' + cloud + '" href="' + esc(sv.url) + '" target="_blank" rel="noopener" title="' + esc(sv.name) + '">' + esc(sv.name) + "</a>";
  }
  function tag(official) { return official ? '<span class="tag tag--off" title="Published by the cloud vendor">official</span>' : '<span class="tag tag--ed" title="This guide\'s mapping; the vendor publishes none">editorial</span>'; }
  /* What each cloud offers for one risk, from the vendor mappings where they exist. */
  function cloudFor(r) {
    var res = { azure: [], aws: [] };
    if (!CL.services) return res;
    if (r.l === "mcp") {
      var az = (CL.azureMcp || []).filter(function (x) { return x.id === r.id; })[0];
      if (az) res.azure.push({ official: true, html: '<span class="covl covl--' + az.coverage + '">' + esc(CL.azureLevels[az.coverage].label) + " coverage</span> " +
        az.services.map(function (i) { return svcChip("azure", i); }).join(" ") + ' <a href="' + esc(az.url) + '" target="_blank" rel="noopener">Microsoft guide ↗</a>' });
      var aw = CL.awsMcp[r.id];
      if (aw) res.aws.push({ official: false, html: aw.services.map(function (i) { return svcChip("aws", i); }).join(" ") + '<br><span class="muted" style="font-size:12px">' + esc(aw.note) + "</span>" });
    }
    var l25 = r.l === "llm25" ? r.id : (r.l === "llm26" ? EVO_PREV[r.id] : null);
    if (l25) {
      var via = r.id !== l25 ? ' <span class="muted" style="font-size:11.5px">(via ' + esc(l25) + ")</span>" : "";
      var caps = (CL.azureCaps || []).filter(function (c) { return c.owasp.indexOf(l25) >= 0; });
      if (caps.length) res.azure.push({ official: true, html: caps.map(function (c) {
        return '<a href="' + esc(c.url) + '" target="_blank" rel="noopener"' + (c.primary.indexOf(l25) >= 0 ? ' style="font-weight:700"' : "") + ">" + esc(c.num + ". " + c.title) + "</a>"; }).join(" · ") + via +
        '<br><span class="muted" style="font-size:12px">Microsoft Zero Trust AI defense capability families' + (caps.some(function (c) { return c.primary.indexOf(l25) >= 0; }) ? "; bold = primary mapping" : "") + ".</span>" });
      var prac = (CL.aws.mapping[l25] || []).map(function (m) { return CL.aws.practices.filter(function (p) { return p.id === m.practice; })[0]; }).filter(Boolean);
      if (prac.length) res.aws.push({ official: true, html: prac.filter(function (p) { return p.kind === "AI-specific"; }).concat(prac.filter(function (p) { return p.kind !== "AI-specific"; })).slice(0, 6).map(function (p) {
        return '<a href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(p.id + " " + p.title) + "</a>"; }).join(" · ") + (prac.length > 6 ? " · …" : "") + via +
        '<br><span class="muted" style="font-size:12px">' + prac.length + " AWS Prescriptive Guidance practices mapped to " + esc(l25) + ' (AI-specific first).</span>' });
    }
    if (r.l === "asi" && CL.agents[r.id]) {
      res.azure.push({ official: false, html: CL.agents[r.id].azure.map(function (i) { return svcChip("azure", i); }).join(" ") });
      res.aws.push({ official: false, html: CL.agents[r.id].aws.map(function (i) { return svcChip("aws", i); }).join(" ") });
    }
    return res;
  }

  /* Full risk details (dialog and board panel). */
  function riskHtml(r, opts) {
    opts = opts || {};
    var L = E.LIST[r.l], k = r.k;
    var h = "<h2>" + rid(r) + " " + esc(r.t) + "</h2><div>" + listPill(r.l) + r.th.map(themePill).join("") +
      (r.sev ? '<span class="pill" title="Severity assigned by the OWASP project">OWASP severity: ' + esc(r.sev) + "</span>" : "") +
      (opts.assessed ? sevPill(opts.assessed) : "") + "</div>";
    if (r.key) h += '<p class="muted" style="font-size:12.5px"><b>Key mitigation:</b> ' + esc(r.key) + "</p>";
    if (r.also) h += '<p class="muted" style="font-size:12.5px">Also listed as <b>' + esc(r.also) + "</b> on the project's Top10 tab.</p>";
    if (r.s) h += "<p>" + md(r.s) + "</p>";
    var stats = [[k.mit, "mitigations"], [k.scen, "attack scenarios"], [k.chk, "checks"], [k.cve, "CVEs"]].filter(function (x) { return x[0]; });
    if (stats.length) h += '<p class="muted" style="font-size:12.5px">' + stats.map(function (x) { return "<b>" + x[0] + "</b> " + x[1]; }).join(" · ") + "</p>";
    h += '<p><a class="btn primary" href="' + esc(guideHref(r)) + '"' + (r.l === "ml" ? ' target="_blank" rel="noopener"' : "") + ">" +
      (r.l === "ml" ? "OWASP page ↗" : "Full text in the guide") + "</a>" +
      (L.board ? ' <a class="btn" href="board.html?sc=' + E.bestScenario(r).id + "&lens=" + r.l + "&risk=" + encodeURIComponent(r.id) + '">Show on board</a>' : "") + "</p>";
    h += '<div class="sec"><h3>Where it strikes</h3><p style="font-size:12.5px">' + r.c.map(function (c) {
      return '<span class="pill" title="' + esc(O.components[c].desc) + '">' + esc(O.components[c].name) + "</span>"; }).join("") +
      '</p><p class="ed">Component placement is this explorer\'s editorial mapping.</p></div>';
    if (r.m.length) {
      var n = opts.allMit ? r.m.length : Math.min(r.m.length, 6);
      h += '<div class="sec"><h3>Mitigations' + (r.m.length > n ? " (first " + n + " of " + r.m.length + ")" : "") + '</h3><ul class="mit">' +
        r.m.slice(0, n).map(function (m, i) { return "<li>" + (i >= (r.m.length - (r.rem || 0)) ? '<span class="pill">Response</span>' : "") + (m[0] ? "<b>" + md(m[0]) + ".</b> " : "") + md(m[1]) + "</li>"; }).join("") + "</ul></div>";
    }
    if (r.q && r.q.length) h += '<div class="sec"><h3>Am I vulnerable?</h3><ul class="mit">' + r.q.slice(0, 8).map(function (q) { return "<li>" + esc(q) + "</li>"; }).join("") + "</ul></div>";
    var rel = r.x.filter(function (x) { return O.risks[x]; });
    if (rel.length) h += '<div class="sec"><h3>Cited in the text</h3><p style="font-size:12.5px">' + rel.map(function (x) { return riskLink(O.risks[x]); }).join(" · ") + "</p></div>";
    if (r.ed && r.ed.length) h += '<div class="sec"><h3>Closest entries in other lists</h3><p style="font-size:12.5px">' + r.ed.filter(function (x) { return O.risks[x]; }).map(function (x) { return riskLink(O.risks[x]); }).join(" · ") +
      '</p><p class="ed">Editorial mapping, not part of the OWASP source.</p></div>';
    var ctl = O.controls.filter(function (c) { return c.refs.some(function (ref) { return ref[0] === r.id; }); });
    if (ctl.length) h += '<div class="sec"><h3>Control families</h3><p style="font-size:12.5px">' + ctl.map(function (c) {
      return '<a href="controls.html?c=' + c.id + '">' + esc(c.name) + "</a>"; }).join(" · ") + "</p></div>";
    var cf = cloudFor(r);
    if (cf.azure.length || cf.aws.length) {
      h += '<div class="sec"><h3>On Azure and AWS</h3>';
      [["azure", "Azure"], ["aws", "AWS"]].forEach(function (c) {
        cf[c[0]].forEach(function (x) { h += '<p style="font-size:12.5px;margin:6px 0"><b>' + c[1] + "</b> " + tag(x.official) + "<br>" + x.html + "</p>"; });
      });
      h += '<p style="font-size:12px"><a href="cloud.html">All cloud mappings</a></p></div>';
    }
    var gr = O.grc && O.grc.risks && O.grc.risks[r.id];
    if (gr) h += '<div class="sec"><h3>Compliance frameworks</h3><p style="font-size:12.5px">' + gr.fw.map(function (x) {
      var f = O.grc.frameworks[x[0]];
      return '<b>' + esc(f.name) + "</b> " + x[1].slice(0, 6).map(function (c) { return "<code>" + esc(c) + "</code>"; }).join(" ") + (x[1].length > 6 ? " …" : "");
    }).join("<br>") + '</p><p style="font-size:12px">' + gr.n + " mappings to " + gr.frameworks + ' frameworks in the OWASP GenAI Security crosswalk, most of them unreviewed proposals. <a href="grc.html?tab=frameworks&risk=' +
      encodeURIComponent(r.id) + '">All frameworks</a></p></div>';
    var av = O.aivss && O.aivss[r.id];
    if (av) h += '<div class="sec"><h3>AIVSS severity</h3><p style="font-size:12.5px">The OWASP AIVSS v1.0 reference example for ' + esc(r.id) + ", <i>" + esc(av.title) +
      "</i>, scores <b>AIVSS " + av.aivss.toFixed(1) + " " + esc(av.band) + "</b> (CVSS v4.0 " + av.cvss.toFixed(1) + ", Effect Class " + esc(av["class"]) + ') <code>' + esc(av.vector) +
      '</code>.</p><p style="font-size:12px"><a href="aivss.html?ex=' + encodeURIComponent(r.id) + '">Score a finding like it with AIVSS</a></p></div>';
    var cs = cheatsFor(r);
    if (cs.length) h += '<div class="sec"><h3>OWASP Cheat Sheets</h3><ul class="mit">' + cs.map(function (x) {
      return "<li>" + sheetLink(x.sh) + ' <span class="muted" style="font-size:11.5px">(' + esc(x.why) + ")</span></li>"; }).join("") + "</ul></div>";
    h += '<p class="foot">' + esc(L.name) + ". OWASP Foundation, CC BY-SA 4.0.</p>";
    return h;
  }
  function dialog(html, wide) {
    var d = document.getElementById("rdlg");
    if (!d) {
      d = document.createElement("dialog"); d.id = "rdlg"; document.body.appendChild(d);
      d.addEventListener("click", function (e) {
        if (e.target === d || e.target.closest(".close")) { d.close(); return; }
        var a = e.target.closest("a[data-rid]"); if (a) { e.preventDefault(); riskDialog(a.dataset.rid); }
      });
    }
    d.style.maxWidth = wide ? "860px" : "";
    d.innerHTML = '<button class="btn close" style="float:right">Close</button>' + html;
    if (!d.open) d.showModal();
    d.scrollTop = 0;
  }
  function riskDialog(id, opts) { if (O.risks[id]) dialog(riskHtml(O.risks[id], opts)); }

  /* Matching mitigation text for a control family, grouped by list. */
  function controlHtml(c, onlyRisks) {
    var re = new RegExp(c.re, "ig"), groups = {};
    c.refs.forEach(function (ref) {
      if (onlyRisks && !onlyRisks[ref[0]]) return;
      var r = O.risks[ref[0]]; (groups[r.l] = groups[r.l] || {})[r.id] = (groups[r.l][r.id] || []).concat([r.m[ref[1]]]);
    });
    var h = "<h2>" + esc(c.name) + '</h2><p><span class="pill">' + esc(O.phases[c.phase]) + "</span></p>";
    var cc = CL.controls && CL.controls[c.id];
    if (cc) h += '<p style="font-size:12.5px"><b>Azure</b> ' + cc.azure.map(function (i) { return svcChip("azure", i); }).join(" ") +
      '<br><b>AWS</b> ' + cc.aws.map(function (i) { return svcChip("aws", i); }).join(" ") + " " + tag(false) + "</p>";
    var shs = CH.filter(function (sh) { return sh.ctl.indexOf(c.id) >= 0; });
    if (shs.length) h += '<p style="font-size:12.5px"><b>OWASP Cheat Sheets:</b> ' + shs.map(sheetLink).join(" · ") + "</p>";
    h += '<p class="muted" style="font-size:12.5px">OWASP mitigation text that mentions this control family, found by keyword match. Highlighted words are the match.</p>';
    O.lists.forEach(function (l) {
      var g = groups[l.id]; if (!g) return;
      var ids = Object.keys(g).sort(function (a, b) { return O.risks[a].n - O.risks[b].n; });
      h += '<div class="sec"><h3>' + listPill(l.id) + " " + ids.length + " risk" + (ids.length > 1 ? "s" : "") + "</h3>";
      ids.forEach(function (id) {
        h += '<p style="margin:8px 0 2px;font-size:13px">' + riskLink(O.risks[id]) + '</p><ul class="mit">' + g[id].map(function (m) {
          var t = (m[0] ? m[0] + ". " : "") + m[1];
          return "<li>" + esc(t).replace(re, function (x) { return '<span class="hlt">' + x + "</span>"; }) + "</li>";
        }).join("") + "</ul>";
      });
      h += "</div>";
    });
    return h;
  }
  function controlDialog(id, onlyRisks) { dialog(controlHtml(E.CTL[id], onlyRisks), true); }

  O.ui = { esc: esc, md: md, $: $, theme: theme, header: header, params: params, setParams: setParams, toast: toast, download: download,
           copy: copy, seg: seg, listPill: listPill, themePill: themePill, sevPill: sevPill, rid: rid, riskLink: riskLink,
           riskHtml: riskHtml, riskDialog: riskDialog, dialog: dialog, controlHtml: controlHtml, controlDialog: controlDialog,
           cheatsFor: cheatsFor, sheetLink: sheetLink, svcChip: svcChip, tag: tag, cloudFor: cloudFor, EVO_PREV: EVO_PREV };
})();
