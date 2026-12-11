/* Threat-model builder: system profile -> scored OWASP risk register and phased control plan. */
(function () {
  "use strict";
  var O = window.OAI, E = O.engine, ui = O.ui, esc = ui.esc, $ = ui.$;
  ui.header("assess.html");
  var BAND_COLOR = { c: "#c92a2a", h: "#e8590c", m: "#c99a06", l: "#868e96" };
  var PHASE_COLOR = { design: "#7c3aed", build: "#2563eb", test: "#0f9d8a", operate: "#b7791f" };
  var BOARD_LISTS = O.lists.filter(function (l) { return l.board; }).map(function (l) { return l.id; });

  var q = ui.params(), st = {};
  function fromScenario(id) {
    var p = E.scenarioProfile(id);
    st.sc = p.sc; st.comps = p.comps; st.e = p.exposure; st.d = p.data; st.a = p.autonomy;
  }
  fromScenario(q.get("sc") || O.scenarios[0].id);
  if (q.get("comps")) st.comps = q.get("comps").split(",").filter(function (c) { return O.components[c]; });
  ["e", "d", "a"].forEach(function (k) { if (q.get(k) !== null && !isNaN(+q.get(k))) st[k] = +q.get(k); });
  st.cloud = ["azure", "aws"].indexOf(q.get("cloud")) >= 0 ? q.get("cloud") : "none";
  var lens = q.get("lens");
  st.lists = q.get("lists") ? q.get("lists").split(",").filter(function (l) { return BOARD_LISTS.indexOf(l) >= 0; }) : E.lensLists(lens && lens !== "current" ? lens : "current");
  if (!st.lists.length) st.lists = E.lensLists("current");

  // ---------- inputs ----------
  var selS = $("#sel-sc");
  selS.innerHTML = O.scenarioGroups.map(function (g) {
    return '<optgroup label="' + esc(g) + '">' + O.scenarios.filter(function (s) { return s.group === g; }).map(function (s) {
      return '<option value="' + s.id + '">' + esc(s.name) + "</option>"; }).join("") + "</optgroup>"; }).join("");
  selS.onchange = function () { fromScenario(selS.value); draw(); };
  function segFill(id, labels, key) {
    var el = $(id);
    el.innerHTML = labels.map(function (l, i) { return '<button data-v="' + i + '" title="' + esc(l) + '">' + esc(l.split(" · ")[0].replace("Regulated / PII", "Regulated").replace("Customer-facing", "Customers").replace("Internal users", "Internal").replace("Public internet", "Public")) + "</button>"; }).join("");
    return el;
  }
  var segE = segFill("#seg-e", E.EXPOSURE, "e"), segD = segFill("#seg-d", E.DATA, "d"), segA = segFill("#seg-a", E.AUTONOMY, "a");
  var listEl = $("#lists");
  listEl.innerHTML = BOARD_LISTS.map(function (l) { return '<button class="chip" data-l="' + l + '">' + esc(E.LIST[l].short) + "</button>"; }).join("");
  listEl.onclick = function (e) {
    var b = e.target.closest(".chip"); if (!b) return;
    var i = st.lists.indexOf(b.dataset.l);
    if (i >= 0) { if (st.lists.length > 1) st.lists.splice(i, 1); } else st.lists.push(b.dataset.l);
    st.lists.sort(function (a, c) { return BOARD_LISTS.indexOf(a) - BOARD_LISTS.indexOf(c); });
    draw();
  };
  var compEl = $("#comps");
  compEl.innerHTML = O.lanes.concat(O.bands).map(function (l) {
    var cs = Object.keys(O.components).filter(function (c) { return O.components[c].lane === l.key; });
    return '<div class="cg"><h4>' + esc(l.name.split(":")[0]) + "</h4>" + cs.map(function (c) {
      return '<label title="' + esc(O.components[c].desc) + '"><input type="checkbox" value="' + c + '"> ' + esc(O.components[c].name) + "</label>"; }).join("") + "</div>";
  }).join("");
  compEl.onchange = function () {
    st.comps = Array.prototype.slice.call(compEl.querySelectorAll("input:checked")).map(function (i) { return i.value; });
    draw();
  };
  $("#btn-reset").onclick = function () { fromScenario(st.sc); draw(); };

  // ---------- output ----------
  var assessed = [], ctl = [], showAll = false;
  function profile() { return { comps: st.comps, exposure: st.e, data: st.d, autonomy: st.a }; }
  function customised() {
    var p = E.scenarioProfile(st.sc);
    return p.comps.slice().sort().join() !== st.comps.slice().sort().join() || p.exposure !== st.e || p.data !== st.d || p.autonomy !== st.a;
  }
  function draw() {
    selS.value = st.sc;
    ui.seg(segE, st.e, function (v) { st.e = +v; draw(); });
    ui.seg(segD, st.d, function (v) { st.d = +v; draw(); });
    ui.seg(segA, st.a, function (v) { st.a = +v; draw(); });
    ui.seg($("#seg-cloud"), st.cloud, function (v) { st.cloud = v; draw(); });
    $("#a-help").textContent = E.AUTONOMY[st.a];
    listEl.querySelectorAll(".chip").forEach(function (b) { b.classList.toggle("on", st.lists.indexOf(b.dataset.l) >= 0); });
    compEl.querySelectorAll("input").forEach(function (i) { i.checked = st.comps.indexOf(i.value) >= 0; });

    var s = E.SC[st.sc], p = profile();
    assessed = E.assess(p, st.lists);
    ctl = E.controls(assessed);
    var counts = { c: 0, h: 0, m: 0, l: 0 }; assessed.forEach(function (a) { counts[a.band[0]]++; });
    var checks = assessed.reduce(function (n, a) { return n + (a.r.q ? a.r.q.length : 0); }, 0);
    $("#a-title").textContent = s.name + (customised() ? " (customised)" : "");
    $("#a-profile").textContent = E.profileText(p) + " · " + st.comps.length + " components · lists: " + st.lists.map(function (l) { return E.LIST[l].short; }).join(", ");
    $("#a-kpi").innerHTML = [[assessed.length, "applicable risks"], [counts.c, "critical"], [counts.h, "high"], [ctl.length, "control families"],
      [assessed.reduce(function (n, a) { return n + a.r.k.mit; }, 0), "OWASP mitigations"], [checks, "MCP checks"]]
      .map(function (k, i) { return "<div><b" + (i === 1 && k[0] ? ' style="color:#c92a2a"' : i === 2 && k[0] ? ' style="color:#e8590c"' : "") + ">" + k[0] + "</b><span>" + k[1] + "</span></div>"; }).join("");
    $("#btn-board").href = "board.html?sc=" + st.sc;

    // coverage by list
    $("#a-cov").innerHTML = st.lists.map(function (l) {
      var xs = assessed.filter(function (a) { return a.r.l === l; }), tot = E.BY_LIST[l].length;
      var by = { c: 0, h: 0, m: 0, l: 0 }; xs.forEach(function (a) { by[a.band[0]]++; });
      return '<div class="cov"><span>' + ui.listPill(l) + '</span><div class="stackbar" title="' + xs.length + " of " + tot + ' risks apply">' +
        ["c", "h", "m", "l"].map(function (b) { return by[b] ? '<i style="width:' + (100 * by[b] / tot) + "%;background:" + BAND_COLOR[b] + '" title="' + by[b] + '"></i>' : ""; }).join("") +
        '</div><span class="num muted">' + xs.length + "/" + tot + "</span></div>";
    }).join("") || '<p class="muted">Select at least one list.</p>';

    // top risks
    $("#a-top").innerHTML = assessed.slice(0, 15).map(function (a) {
      return '<div class="rbar" style="--lc:' + E.LIST[a.r.l].color + '"><a href="#" data-rid="' + esc(a.r.id) + '" title="' + esc(a.r.t) + '">' + ui.rid(a.r) + " " + esc(a.r.t) +
        '</a><div class="track"><i style="width:' + a.score + "%;background:" + BAND_COLOR[a.band[0]] + '"></i></div><span class="score num">' + a.score + "</span></div>";
    }).join("") || '<p class="muted">No risk applies: add components.</p>';

    // control plan
    var maxP = Math.max.apply(null, ctl.map(function (x) { return x.prio; }).concat([1]));
    $("#a-plan").innerHTML = Object.keys(O.phases).map(function (ph) {
      var xs = ctl.filter(function (x) { return x.c.phase === ph; });
      return '<div><h3>' + esc(O.phases[ph]) + " <small class=\"muted\">" + xs.length + "</small></h3>" + xs.map(function (x) {
        return '<div class="ctl-card" tabindex="0" role="button" data-ctl="' + x.c.id + '" style="--pc:' + PHASE_COLOR[ph] + '"><b>' + esc(x.c.name) + "</b>" +
          '<span class="muted">' + x.risks.length + " risk" + (x.risks.length > 1 ? "s" : "") + (x.crit ? " · " + x.crit + " critical" : "") + " · " + x.items.length + " mitigations</span><br>" +
          '<span style="font-size:11.5px">' + x.risks.slice(0, 4).map(function (a) { return '<span class="rid" style="--lc:' + E.LIST[a.r.l].color + '">' + esc(a.r.id.split(":")[0]) + "</span>"; }).join(" ") + (x.risks.length > 4 ? " …" : "") + "</span>" +
          (st.cloud !== "none" && O.cloud ? '<div style="margin-top:5px">' + ((O.cloud.controls[x.c.id] || {})[st.cloud] || []).map(function (i) { return ui.svcChip(st.cloud, i); }).join(" ") + "</div>" : "") +
          '<div class="pr"><i style="width:' + (100 * x.prio / maxP) + '%"></i></div></div>';
      }).join("") + (xs.length ? "" : '<p class="muted" style="font-size:12.5px">Nothing for this phase.</p>') + "</div>";
    }).join("");

    // checklist
    var items = [];
    assessed.forEach(function (a) { (a.r.q || []).forEach(function (t) { items.push([a.r, "Check: " + t]); }); });
    assessed.filter(function (a) { return a.band[0] === "c"; }).forEach(function (a) {
      a.r.m.slice(0, 2).forEach(function (m) { items.push([a.r, (m[0] ? m[0] + ": " : "") + m[1]]); });
    });
    var done = 0, SHOW = 25;
    $("#a-checks").innerHTML = items.map(function (it, i) {
      var key = "oai-chk-" + hash(it[0].id + it[1]), on = localStorage.getItem(key) === "1"; if (on) done++;
      return '<li class="' + (on ? "done" : "") + '"' + (i >= SHOW && !showAll ? " hidden" : "") + '><input type="checkbox" id="ck' + i + '" data-k="' + key + '"' + (on ? " checked" : "") + '><label for="ck' + i + '"><span>' +
        ui.rid(it[0]) + " " + esc(it[1]) + "</span></label></li>";
    }).join("") + (items.length > SHOW && !showAll ? '<li><button class="btn" id="btn-more">Show all ' + items.length + " items</button></li>" : "") || '<li class="muted">No checks for this profile.</li>';
    var more = $("#btn-more"); if (more) more.onclick = function () { showAll = true; draw(); };
    $("#a-done").textContent = items.length ? done + " of " + items.length + " done" : "";

    // register
    $("#a-table").innerHTML = "<thead><tr><th class=\"num\">Score</th><th>Risk</th><th>List</th><th>Where in this system</th><th>Themes</th><th>Driver</th></tr></thead><tbody>" +
      assessed.map(function (a) {
        return '<tr><td class="num">' + ui.sevPill(a) + "</td><td>" + ui.riskLink(a.r) + "</td><td>" + ui.listPill(a.r.l) + '</td><td style="font-size:12px">' +
          esc(a.hits.map(function (c) { return O.components[c].name; }).join(", ")) + '</td><td style="font-size:12px">' + esc(a.r.th.map(function (t) { return O.themes[t]; }).join(", ")) +
          '</td><td style="font-size:12px">' + esc(a.driver || "rank") + "</td></tr>";
      }).join("") + "</tbody>";

    var p0 = E.scenarioProfile(st.sc), cur = E.lensLists("current");
    ui.setParams({
      sc: st.sc, e: st.e !== p0.exposure ? st.e : "", d: st.d !== p0.data ? st.d : "", a: st.a !== p0.autonomy ? st.a : "",
      comps: p0.comps.slice().sort().join() !== st.comps.slice().sort().join() ? st.comps.join(",") : "",
      lists: st.lists.join() !== cur.join() ? st.lists.join(",") : "", cloud: st.cloud === "none" ? "" : st.cloud
    });
  }
  function hash(s) { var h = 0; for (var i = 0; i < s.length; i++) { h = (h * 31 + s.charCodeAt(i)) | 0; } return (h >>> 0).toString(36); }

  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-rid]");
    if (a && !e.target.closest("dialog")) { e.preventDefault(); var x = assessed.filter(function (y) { return y.r.id === a.dataset.rid; })[0]; ui.riskDialog(a.dataset.rid, { assessed: x }); return; }
    var c = e.target.closest(".ctl-card");
    if (c && !e.target.closest("a")) { var only = {}; assessed.forEach(function (y) { only[y.r.id] = 1; }); ui.controlDialog(c.dataset.ctl, only); }
  });
  document.addEventListener("keydown", function (e) {
    var c = e.target.closest && e.target.closest(".ctl-card");
    if (c && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); c.click(); }
  });
  $("#a-checks").addEventListener("change", function (e) {
    var i = e.target.closest("input[data-k]"); if (!i) return;
    if (i.checked) localStorage.setItem(i.dataset.k, "1"); else localStorage.removeItem(i.dataset.k);
    i.closest("li").classList.toggle("done", i.checked);
    var all = $("#a-checks").querySelectorAll("input[data-k]"), n = $("#a-checks").querySelectorAll("input[data-k]:checked").length;
    $("#a-done").textContent = n + " of " + all.length + " done";
  });
  function title() { return E.SC[st.sc].name + (customised() ? " (customised)" : ""); }
  function base() { return "owasp-ai-threat-model-" + st.sc; }
  $("#btn-md").onclick = function () { ui.download(base() + ".md", E.brief(title(), profile(), st.lists, assessed, ctl, { cloud: st.cloud }), "text/markdown"); };
  $("#btn-csv").onclick = function () { ui.download(base() + ".csv", E.csv(assessed), "text/csv"); };
  $("#btn-json").onclick = function () {
    ui.download(base() + ".json", JSON.stringify({ generator: "OWASP AI Security Explorer", system: title(), profile: profile(), lists: st.lists,
      note: "Scores are an editorial planning heuristic, not OWASP ratings. Risk text: OWASP Foundation, CC BY-SA 4.0.",
      risks: assessed.map(function (a) { return { id: a.r.id, title: a.r.t, score: a.score, band: a.band[1], components: a.hits, guide: a.r.g }; }),
      controls: ctl.map(function (x) { return { family: x.c.name, phase: O.phases[x.c.phase], risks: x.risks.map(function (a) { return a.r.id; }) }; }) }, null, 2), "application/json");
  };
  $("#btn-copy").onclick = function () { ui.copy(location.href, "Link copied"); };
  draw();
})();
