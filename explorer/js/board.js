/* AI system risk board.
 * Renders one system type as SVG lanes (users → app → orchestration → models → tools → data → downstream)
 * with trust and supply-chain bands, and places the OWASP risks of the chosen lists on each component.
 * Every option lives in the URL, so any view can be shared.
 * Layout and interaction adapted from the CloudAI Stack Selector board
 * (https://github.com/akashtalole/CloudAI-Stack-Selector, Apache License 2.0). */
(function () {
  "use strict";
  var O = window.OAI, E = O.engine, ui = O.ui, esc = ui.esc;
  ui.header("board.html");

  var DEFAULTS = { sc: O.scenarios[0].id, lens: "current", risk: "", all: "0", view: "simplified", flow: "on", dock: "overlay", cloud: "none" };
  var ENUMS = { lens: E.LENSES.map(function (l) { return l[0]; }), all: ["0", "1"], view: ["simplified", "detailed"], flow: ["on", "off"], dock: ["overlay", "docked"], cloud: ["none", "azure", "aws"] };
  var state = readState(), geom, lastSvg = "", assessed = [], byRisk = {};

  function readState() {
    var q = ui.params(), s = {};
    Object.keys(DEFAULTS).forEach(function (k) { s[k] = q.get(k) || DEFAULTS[k]; });
    if (!E.SC[s.sc]) s.sc = DEFAULTS.sc;
    Object.keys(ENUMS).forEach(function (k) { if (ENUMS[k].indexOf(s[k]) < 0) s[k] = DEFAULTS[k]; });
    if (s.risk && !O.risks[s.risk]) s.risk = "";
    return s;
  }
  function writeState() { ui.setParams(state, Object.assign({}, DEFAULTS, { sc: null })); }
  function sc() { return E.SC[state.sc]; }
  function lists() { return E.lensLists(state.lens); }
  function profile() { return E.scenarioProfile(state.sc); }

  function palette() {
    var dark = document.documentElement.getAttribute("data-theme") === "dark";
    return dark
      ? { bg: "#0c131d", ink: "#e5ecf4", muted: "#95a6ba", lane: "#141e2b", laneS: "#2a3a4e", tile: "#1b2738", tileS: "#33465e",
          plat: "#10233a", platS: "#5b8ff9", platInk: "#9dbcff", arrow: "#6b8299", hl: "#ff9b4a", card: "#1b2738" }
      : { bg: "#f5f7fb", ink: "#142033", muted: "#5b6b80", lane: "#ffffff", laneS: "#d5dde6", tile: "#ffffff", tileS: "#cfd8e3",
          plat: "#eef4ff", platS: "#2f6fed", platInk: "#1f4fb5", arrow: "#7d8fa3", hl: "#e2580b", card: "#ffffff" };
  }
  var BAND_COLOR = { c: "#c92a2a", h: "#e8590c", m: "#c99a06", l: "#868e96" };

  function wrap(text, maxChars, maxLines) {
    var words = String(text).split(/\s+/), lines = [], cur = "";
    words.forEach(function (w) { if ((cur + " " + w).trim().length > maxChars && cur) { lines.push(cur); cur = w; } else cur = (cur + " " + w).trim(); });
    if (cur) lines.push(cur);
    if (lines.length > maxLines) { lines = lines.slice(0, maxLines); lines[maxLines - 1] = lines[maxLines - 1].replace(/.{0,1}$/, "") + "…"; }
    return lines.map(function (l) { return l.length > maxChars + 1 ? l.slice(0, maxChars) + "…" : l; });
  }

  // ---------- model ----------
  function buildModel() {
    var s = sc(), ls = lists(), inSys = {};
    s.comps.forEach(function (c) { inSys[c] = 1; });
    assessed = E.assess(profile(), ls);
    byRisk = {}; assessed.forEach(function (a) { byRisk[a.r.id] = a; });
    var lanes = {};
    O.lanes.concat(O.bands).forEach(function (l) { lanes[l.key] = { lane: l, tiles: [] }; });
    Object.keys(O.components).forEach(function (cid) {
      var c = O.components[cid];
      if (!inSys[cid] && state.all !== "1") return;
      var risks = E.atComponent(cid, ls, s.comps).filter(function (r) { return byRisk[r.id] || !inSys[cid]; });
      var counts = ls.map(function (l) { return risks.filter(function (r) { return r.l === l; }).length; });
      var top = risks.map(function (r) { return byRisk[r.id]; }).filter(Boolean).sort(function (a, b) { return b.score - a.score; })[0];
      lanes[c.lane].tiles.push({ id: cid, c: c, inSys: !!inSys[cid], risks: risks, counts: counts, top: top });
    });
    return { lanes: lanes, lists: ls };
  }

  // ---------- render ----------
  function render() {
    var s = sc(), pal = palette(), model = buildModel(), detailed = state.view === "detailed", ls = model.lists;
    document.body.classList.toggle("docked", state.dock === "docked");
    var counts = { c: 0, h: 0, m: 0, l: 0 }; assessed.forEach(function (a) { counts[a.band[0]]++; });
    document.getElementById("board-title").textContent = s.name + " · OWASP risks across the architecture";
    document.getElementById("board-intro").textContent = s.desc + " Profile: " + E.profileText(profile()) + ". " + assessed.length + " applicable risks (" +
      counts.c + " critical, " + counts.h + " high) from " + ls.map(function (l) { return E.LIST[l].short; }).join(", ") + ".";
    document.title = s.name + " · Risk board · OWASP AI Security Explorer";
    document.getElementById("btn-assess").href = "assess.html?sc=" + s.id + (state.lens !== "current" ? "&lens=" + state.lens : "");

    var M = 24, TW = detailed ? 196 : 172, TH = detailed ? 74 : 62, TG = 8, HDR = 36, PAD = 10, CG = 38;
    var maxChars = Math.floor((TW - 24) / 6.5), sel = state.risk ? O.risks[state.risk] : null, out = [];
    geom = { tiles: [] };

    function tileSvg(t, x, y, w, laneKey) {
      var on = sel ? sel.c.indexOf(t.id) >= 0 : t.inSys;
      var dim = sel ? !on : !t.inSys;
      var id = "t" + geom.tiles.length;
      geom.tiles.push({ id: id, t: t, x: x, y: y, w: w, h: TH });
      var lane = O.lanes.concat(O.bands).filter(function (l) { return l.key === laneKey; })[0];
      var col = t.top ? BAND_COLOR[t.top.band[0]] : lane.color;
      var str = '<g data-kind="tile" data-id="' + id + '" tabindex="0" role="button" aria-label="' + esc(t.c.name) + '" opacity="' + (dim ? 0.28 : 1) + '">';
      str += '<rect class="box" x="' + x + '" y="' + y + '" width="' + w + '" height="' + TH + '" rx="7" fill="' + pal.tile + '" stroke="' + (sel && on ? pal.hl : pal.tileS) +
        '" stroke-width="' + (sel && on ? 2.5 : 1) + '"' + (t.inSys ? "" : ' stroke-dasharray="4 3"') + "/>";
      str += '<rect x="' + x + '" y="' + y + '" width="5" height="' + TH + '" rx="2" fill="' + col + '"/>';
      var lines = wrap(t.c.name, maxChars, 2);
      lines.forEach(function (l, i) { str += '<text x="' + (x + 13) + '" y="' + (y + 17 + i * 13) + '" font-size="11.5" font-weight="600" fill="' + pal.ink + '">' + esc(l) + "</text>"; });
      var n = t.risks.length;
      str += '<text x="' + (x + 13) + '" y="' + (y + 17 + lines.length * 13) + '" font-size="10" fill="' + pal.muted + '">' +
        (n ? n + " risk" + (n > 1 ? "s" : "") + (t.top ? " · top " + esc(t.top.r.id.split(":")[0]) : "") : "no risks in these lists") + (t.inSys ? "" : " · not in this system") + "</text>";
      // per-list badges
      var bx = x + 13, by = y + TH - 18;
      t.counts.forEach(function (c, i) {
        if (!c) return;
        var L = E.LIST[ls[i]], bw = 12 + String(c).length * 6;
        str += '<rect x="' + bx + '" y="' + by + '" width="' + bw + '" height="13" rx="6.5" fill="' + L.color + '"/><text x="' + (bx + bw / 2) + '" y="' + (by + 10) +
          '" font-size="9.5" font-weight="700" text-anchor="middle" fill="#fff">' + c + "</text>";
        bx += bw + 3;
      });
      if (sel && on) str += '<circle cx="' + (x + w - 11) + '" cy="' + (y + 11) + '" r="6" fill="' + pal.hl + '"/>';
      return str + "</g>";
    }
    function laneHead(l, x, y, w, h) {
      var str = '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="10" fill="' + pal.lane + '" stroke="' + pal.laneS + '"/>';
      str += '<circle cx="' + (x + 18) + '" cy="' + (y + 18) + '" r="10" fill="' + l.color + '"/><text x="' + (x + 18) + '" y="' + (y + 22) + '" font-size="11" font-weight="700" text-anchor="middle" fill="#fff">' + esc(l.step || "") + "</text>";
      wrap(l.name, Math.floor((w - 44) / 6.8), 2).forEach(function (t, i) {
        str += '<text x="' + (x + 34) + '" y="' + (y + 22 + i * 14) + '" font-size="12.5" font-weight="700" fill="' + pal.ink + '">' + esc(t) + "</text>"; });
      return str;
    }
    function bandSvg(b, x, y, w) {
      var ts = model.lanes[b.key].tiles, per = Math.max(1, Math.floor((w - 2 * PAD + TG) / (TW + TG)));
      var rows = Math.max(1, Math.ceil(ts.length / per)), h = HDR + rows * (TH + TG) + PAD - TG + 4;
      var str = '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="10" fill="' + pal.lane + '" stroke="' + b.color + '" stroke-dasharray="5 4"/>';
      str += '<text x="' + (x + 14) + '" y="' + (y + 22) + '" font-size="12.5" font-weight="700" fill="' + b.color + '">' + esc(b.name) + "</text>";
      ts.forEach(function (t, i) { str += tileSvg(t, x + PAD + (i % per) * (TW + TG), y + HDR + Math.floor(i / per) * (TH + TG), TW, b.key); });
      return { svg: str, h: h };
    }
    // risk strip
    function riskStrip(width) {
      var RW = 236, RH = 40, RG = 8, cols = Math.max(1, Math.floor((width - 2 * M + RG) / (RW + RG)));
      var w = Math.floor((width - 2 * M - (cols - 1) * RG) / cols), str = "";
      var shown = detailed ? assessed : assessed.slice(0, cols * 3), more = assessed.length - shown.length;
      str += '<text x="' + M + '" y="' + (M + 4) + '" font-size="11.5" font-weight="700" fill="' + pal.muted + '" letter-spacing=".06em">RISKS BY PLANNING SCORE · click to trace where each one strikes' +
        (more > 0 ? " · " + more + " more in the detailed view" : "") + "</text>";
      shown.forEach(function (a, i) {
        var r = a.r, cx = M + (i % cols) * (w + RG), cy = M + 14 + Math.floor(i / cols) * (RH + RG), on = sel && sel.id === r.id, dim = sel && !on;
        var L = E.LIST[r.l], title = wrap(r.t, Math.floor((w - 110) / 6.2), 1)[0];
        str += '<g data-kind="risk" data-rid="' + esc(r.id) + '" tabindex="0" role="button" aria-label="Risk ' + esc(r.id + " " + r.t) + '" opacity="' + (dim ? 0.45 : 1) + '">';
        str += '<rect class="box" x="' + cx + '" y="' + cy + '" width="' + w + '" height="' + RH + '" rx="8" fill="' + (on ? pal.hl : pal.card) + '" stroke="' + (on ? pal.hl : pal.laneS) + '"/>';
        str += '<rect x="' + cx + '" y="' + cy + '" width="5" height="' + RH + '" rx="2" fill="' + L.color + '"/>';
        str += '<text x="' + (cx + 12) + '" y="' + (cy + 16) + '" font-size="10.5" font-weight="700" fill="' + (on ? "#fff" : L.color) + '" font-family="ui-monospace, Menlo, Consolas, monospace">' + esc(r.id) + "</text>";
        str += '<text x="' + (cx + 12) + '" y="' + (cy + 31) + '" font-size="11.5" font-weight="600" fill="' + (on ? "#fff" : pal.ink) + '">' + esc(title) + "</text>";
        str += '<rect x="' + (cx + w - 40) + '" y="' + (cy + 7) + '" width="32" height="18" rx="9" fill="' + BAND_COLOR[a.band[0]] + '"/><text x="' + (cx + w - 24) + '" y="' + (cy + 20) +
          '" font-size="10.5" font-weight="700" text-anchor="middle" fill="#fff">' + a.score + "</text></g>";
      });
      return { svg: str, h: 14 + Math.ceil(Math.max(1, shown.length) / cols) * (RH + RG) + 18 };
    }

    var lw = TW + 2 * PAD, lanesOrder = O.lanes;
    function colH(k) { return HDR + 8 + Math.max(1, model.lanes[k].tiles.length) * (TH + TG); }
    var hMain = Math.max.apply(null, lanesOrder.map(function (l) { return colH(l.key); }));
    var W = lanesOrder.length * lw + (lanesOrder.length - 1) * CG + 2 * M + 32;
    var strip = riskStrip(W); out.push(strip.svg);
    var y0 = M + strip.h, yTop = y0 + 44, x = M, xs = {};
    lanesOrder.forEach(function (l, i) {
      if (i === 1) x += 16;
      xs[l.key] = x;
      out.push(laneHead(l, x, yTop, lw, hMain));
      model.lanes[l.key].tiles.forEach(function (t, j) { out.push(tileSvg(t, x + PAD, yTop + HDR + 8 + j * (TH + TG), TW, l.key)); });
      x += lw + CG;
      if (i === lanesOrder.length - 2) x += 16 - CG + CG;
    });
    var first = lanesOrder[1].key, last = lanesOrder[lanesOrder.length - 2].key;
    var plat = { x: xs[first] - 16, y: y0, w: xs[last] + lw + 16 - (xs[first] - 16), h: (yTop - y0) + hMain + 16 };
    var platSvg = '<rect x="' + plat.x + '" y="' + plat.y + '" width="' + plat.w + '" height="' + plat.h + '" rx="14" fill="' + pal.plat + '" stroke="' + pal.platS + '" stroke-width="1.5"/>' +
      '<text x="' + (plat.x + 16) + '" y="' + (plat.y + 26) + '" font-size="14" font-weight="800" fill="' + pal.platInk + '">YOUR AI SYSTEM · ' + esc(s.name.toUpperCase()) + "</text>";
    out.splice(1, 0, platSvg);
    var arrows = "";
    for (var i = 0; i < lanesOrder.length - 1; i++) {
      var a = lanesOrder[i], b = lanesOrder[i + 1], ax = xs[a.key] + lw, bx = xs[b.key], ay = yTop + 18;
      arrows += '<path class="' + (state.flow === "on" ? "flow" : "") + '" d="M' + (ax + 3) + " " + ay + " L" + (bx - 6) + " " + ay + '" stroke="' + (sel ? pal.hl : pal.arrow) + '" stroke-width="2" fill="none" marker-end="url(#arr)"/>';
    }
    out.push(arrows);
    var yb = plat.y + plat.h + 18, inner = W - 2 * M;
    O.bands.forEach(function (bd) { var r = bandSvg(bd, M, yb, inner); out.push(r.svg); yb += r.h + 14; });
    var H = yb + M;
    var svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + W + " " + H + '" width="' + W + '" height="' + H + '" role="img" aria-label="' + esc(s.name + " risk board") +
      '" font-family="Segoe UI, system-ui, Arial, sans-serif"><defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="' +
      (sel ? pal.hl : pal.arrow) + '"/></marker></defs><rect width="100%" height="100%" fill="' + pal.bg + '"/>' + out.join("") + "</svg>";
    lastSvg = svg;
    document.getElementById("stage").innerHTML = svg;
    geom.W = W; geom.H = H;
  }

  // ---------- details panel ----------
  var panel = document.getElementById("panel"), body = document.getElementById("panel-body");
  function openPanel(html) { body.innerHTML = html; panel.hidden = false; panel.scrollTop = 0; }
  function closePanel() { panel.hidden = true; }
  document.getElementById("panel-close").addEventListener("click", function () { closePanel(); if (state.risk) { state.risk = ""; sync(); } });

  function riskPanel(r) {
    var a = byRisk[r.id];
    var h = ui.riskHtml(r, { assessed: a });
    if (a) h = h.replace("<h2>", '<p class="muted" style="font-size:12.5px;margin:0">In this system: ' + esc(a.hits.map(function (c) { return O.components[c].name; }).join(", ")) +
      " · score driver: " + esc(a.driver || "rank") + "</p><h2>");
    // compare across system types
    h += '<div class="sec"><h3>Across system types</h3><table><thead><tr><th>System</th><th class="num">Score</th></tr></thead><tbody>';
    O.scenarios.map(function (s2) { var x = E.assess(E.scenarioProfile(s2.id), [r.l]).filter(function (y) { return y.r.id === r.id; })[0]; return [s2, x]; })
      .sort(function (p, q) { return (q[1] ? q[1].score : -1) - (p[1] ? p[1].score : -1); }).forEach(function (p) {
        h += '<tr class="click' + (p[0].id === state.sc ? " on" : "") + '" data-sc="' + p[0].id + '"><td>' + esc(p[0].name) + '</td><td class="num">' + (p[1] ? ui.sevPill(p[1]) : '<span class="muted">n/a</span>') + "</td></tr>";
      });
    h += '</tbody></table><p class="muted" style="font-size:12px">Click a row to switch the board to that system type.</p></div>';
    openPanel(h);
    body.querySelectorAll("tr[data-sc]").forEach(function (tr) { tr.onclick = function () { state.sc = tr.dataset.sc; sync(); }; });
    bindLinks();
  }
  function tilePanel(t) {
    var as = t.risks.map(function (r) { return byRisk[r.id] || { r: r, score: 0, band: ["l", "Not in scope"] }; }).sort(function (a, b) { return b.score - a.score; });
    var h = "<h2>" + esc(t.c.name) + '</h2><p class="muted">' + esc(t.c.desc) + "</p>" +
      (t.inSys ? "" : '<p class="muted" style="font-size:12.5px">Not part of the ' + esc(sc().name) + " system type; shown because <b>All components</b> is on.</p>");
    var lsts = lists();
    lsts.forEach(function (l) {
      var xs = as.filter(function (a) { return a.r.l === l; }); if (!xs.length) return;
      h += '<div class="sec"><h3>' + ui.listPill(l) + " " + xs.length + " risk" + (xs.length > 1 ? "s" : "") + "</h3>" + xs.map(function (a) {
        return '<p style="margin:6px 0;font-size:13px">' + (a.score ? ui.sevPill(a) + " " : "") + ui.riskLink(a.r) + '<br><span class="muted" style="font-size:12px">' + esc(a.r.s.slice(0, 170)) + (a.r.s.length > 170 ? "…" : "") + "</span></p>";
      }).join("") + "</div>";
    });
    if (!as.length) h += '<p class="muted">No risk in the selected lists touches this component.</p>';
    var ctl = E.controls(as.filter(function (a) { return a.score; })).slice(0, 8);
    if (ctl.length) h += '<div class="sec"><h3>Control families for this component</h3><p style="font-size:12.5px">' + ctl.map(function (x) {
      return '<a href="#" data-ctl="' + x.c.id + '">' + esc(x.c.name) + "</a> <span class=\"muted\">(" + x.risks.length + ")</span>"; }).join(" · ") + "</p></div>";
    if (state.cloud !== "none" && O.cloud && ctl.length) {
      var seen = {}, svcs = [];
      ctl.forEach(function (x) { ((O.cloud.controls[x.c.id] || {})[state.cloud] || []).forEach(function (i) { if (!seen[i]) { seen[i] = 1; svcs.push(i); } }); });
      h += '<div class="sec"><h3>On ' + (state.cloud === "azure" ? "Azure" : "AWS") + " " + ui.tag(false) + '</h3><p style="font-size:12.5px">' + svcs.slice(0, 12).map(function (i) { return ui.svcChip(state.cloud, i); }).join(" ") +
        '</p><p class="muted" style="font-size:12px">Services for the control families above. <a href="cloud.html?cloud=' + state.cloud + '">All cloud mappings</a></p></div>';
    }
    var sheets = O.cheats.sheets.filter(function (sh) { return sh.c.indexOf(t.id) >= 0; }).sort(function (a, b) { return (b.ai ? 1 : 0) - (a.ai ? 1 : 0); }).slice(0, 6);
    if (sheets.length) h += '<div class="sec"><h3>OWASP Cheat Sheets</h3><ul class="mit">' + sheets.map(function (sh) { return "<li>" + ui.sheetLink(sh) + (sh.ai ? ' <span class="pill" style="font-size:10.5px">AI</span>' : "") + "</li>"; }).join("") + "</ul></div>";
    openPanel(h);
    bindLinks(as);
  }
  function bindLinks(as) {
    body.querySelectorAll("a[data-rid]").forEach(function (a) { a.onclick = function (ev) { ev.preventDefault(); selectRisk(a.dataset.rid, true); }; });
    body.querySelectorAll("a[data-ctl]").forEach(function (a) { a.onclick = function (ev) { ev.preventDefault();
      var only = {}; (as || assessed).forEach(function (x) { only[x.r.id] = 1; }); ui.controlDialog(a.dataset.ctl, only); }; });
  }
  function selectRisk(id, force) { state.risk = state.risk === id && !force ? "" : id; sync(); }

  // ---------- events ----------
  var stage = document.getElementById("stage");
  function activate(g) {
    if (!g) return;
    if (g.dataset.kind === "risk") selectRisk(g.dataset.rid);
    else if (g.dataset.kind === "tile") { var t = geom.tiles.filter(function (x) { return x.id === g.dataset.id; })[0]; tilePanel(t.t); }
  }
  stage.addEventListener("click", function (e) { activate(e.target.closest("g[role=button]")); });
  stage.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); activate(e.target.closest("g[role=button]")); } });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") { closePanel(); hideMenus(); } });

  var selS = document.getElementById("sel-sc"), selR = document.getElementById("sel-risk");
  selS.innerHTML = O.scenarioGroups.map(function (g) {
    return '<optgroup label="' + esc(g) + '">' + O.scenarios.filter(function (s) { return s.group === g; }).map(function (s) {
      return '<option value="' + s.id + '">' + esc(s.name) + "</option>"; }).join("") + "</optgroup>"; }).join("");
  selS.onchange = function () { state.sc = selS.value; state.risk = ""; sync(); };
  selR.onchange = function () { state.risk = selR.value; sync(); };
  var lensEl = document.getElementById("seg-lens");
  lensEl.innerHTML = E.LENSES.map(function (l) { return '<button data-v="' + l[0] + '">' + esc(l[1]) + "</button>"; }).join("");
  function fillRisks() {
    selR.innerHTML = '<option value="">All risks</option>' + assessed.map(function (a) { return '<option value="' + esc(a.r.id) + '">' + esc(a.r.id + " " + a.r.t + " (" + a.score + ")") + "</option>"; }).join("");
    selR.value = state.risk && byRisk[state.risk] ? state.risk : "";
  }
  function segs() {
    ui.seg(lensEl, state.lens, function (v) { state.lens = v; if (state.risk && E.lensLists(v).indexOf(O.risks[state.risk].l) < 0) state.risk = ""; sync(); });
    document.querySelectorAll("#options .seg").forEach(function (el) { ui.seg(el, state[el.dataset.key], function (v) { state[el.dataset.key] = v; sync(); }); });
  }
  function hideMenus() { ["options", "exports"].forEach(function (id) { document.getElementById(id).hidden = true; }); }
  function toggleMenu(btn, id) {
    btn.addEventListener("click", function (e) {
      e.stopPropagation(); var m = document.getElementById(id), was = m.hidden; hideMenus(); m.hidden = !was;
      m.style.top = (btn.getBoundingClientRect().bottom + 6) + "px"; btn.setAttribute("aria-expanded", String(!m.hidden)); });
  }
  toggleMenu(document.getElementById("btn-options"), "options");
  toggleMenu(document.getElementById("btn-export"), "exports");
  document.addEventListener("click", function (e) { if (!e.target.closest(".menu")) hideMenus(); });
  document.getElementById("btn-share").onclick = function () { ui.copy(location.href, "Link copied"); };
  document.addEventListener("oai-theme", render);

  // ---------- exports ----------
  function fileBase() { return "owasp-ai-" + state.sc + "-" + state.lens + (state.risk ? "-" + state.risk.replace(/[^A-Za-z0-9]/g, "") : ""); }
  document.getElementById("exports").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-export]"); if (!b) return; hideMenus();
    var kind = b.dataset.export;
    if (kind === "svg") ui.download(fileBase() + ".svg", lastSvg, "image/svg+xml");
    else if (kind === "png") {
      var img = new Image(), c = document.createElement("canvas");
      c.width = geom.W * 2; c.height = geom.H * 2;
      img.onload = function () { var ctx = c.getContext("2d"); ctx.scale(2, 2); ctx.drawImage(img, 0, 0);
        c.toBlob(function (blob) { var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = fileBase() + ".png"; a.click(); }); };
      img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(lastSvg);
    } else if (kind === "json") ui.download(fileBase() + ".json", JSON.stringify(jsonExport(), null, 2), "application/json");
    else if (kind === "md") ui.download(fileBase() + ".md", E.brief(sc().name, profile(), lists(), assessed, E.controls(assessed), { cloud: state.cloud }), "text/markdown");
    else if (kind === "print") window.print();
  });
  function jsonExport() {
    return { generator: "OWASP AI Security Explorer", system: sc().name, profile: profile(), lists: lists().map(function (l) { return E.LIST[l].name; }), view: state,
      note: "Component placement and scores are an editorial planning model, not OWASP ratings. Risk text: OWASP Foundation, CC BY-SA 4.0.",
      components: geom.tiles.map(function (g) { return { component: g.t.c.name, inSystem: g.t.inSys, risks: g.t.risks.map(function (r) { return r.id; }) }; }),
      risks: assessed.map(function (a) { return { id: a.r.id, title: a.r.t, list: E.LIST[a.r.l].short, score: a.score, band: a.band[1], components: a.hits, guide: a.r.g }; }) };
  }

  // ---------- sync ----------
  function sync() {
    writeState(); selS.value = state.sc; segs(); render(); fillRisks();
    if (state.risk && O.risks[state.risk]) riskPanel(O.risks[state.risk]);
    else if (!panel.hidden && body.querySelector("tr[data-sc]")) closePanel();
  }
  function placePanel() {
    var top = 0; document.querySelectorAll(".bar").forEach(function (b) { top = Math.max(top, b.getBoundingClientRect().bottom); });
    panel.style.top = top + "px"; if (state.dock === "docked") panel.style.height = "calc(100vh - " + top + "px)";
  }
  window.addEventListener("resize", placePanel);
  sync(); placePanel();
})();
