/* aimon engine for the browser: OWASP-mapped detections over LLM and agent telemetry.
 * A line-for-line port of tools/aimon/aimon.py (same rule language, same results); the explorer
 * build checks both engines raise the same alerts on the test bench. No DOM, no dependencies:
 * works in the page, in the standalone monitor you download, and in Node. */
(function (root) {
  "use strict";
  var SEVERITY = { low: 1, medium: 2, high: 3, critical: 4 };
  var URL_IN_TEXT = /!?\[[^\]]*\]\(\s*(https?:\/\/[^\s)]+)\)|<img[^>]+src=["'](https?:\/\/[^"']+)["']/gi;
  var HOST = /^[a-z][a-z0-9+.-]*:\/\/([^\/:?#]+)/i;

  function hidden(cp) {
    return (cp >= 0x200B && cp <= 0x200D) || cp === 0x2060 || cp === 0xFEFF || (cp >= 0x202A && cp <= 0x202E) ||
      (cp >= 0x2066 && cp <= 0x2069) || (cp >= 0xE0000 && cp <= 0xE007F);
  }
  function isNum(v) { return typeof v === "number" && isFinite(v); }

  // ---------------------------------------------------------------- events
  function toTs(v) {
    if (v === null || v === undefined || v === "") return 0;
    if (isNum(v)) return v > 1e17 ? v / 1e9 : v > 1e14 ? v / 1e6 : v > 1e11 ? v / 1e3 : v;
    var s = String(v).trim();
    if (/^\d+(\.\d+)?$/.test(s)) return toTs(parseFloat(s));
    if (!/(Z|[+-]\d\d:?\d\d)$/.test(s)) s += "Z";
    return Date.parse(s) / 1000;
  }
  function iso(ts) { return new Date(Math.round(ts * 1000)).toISOString(); }
  function text(v) {
    if (v === null || v === undefined) return "";
    if (typeof v === "string") return v;
    if (typeof v === "boolean") return v ? "true" : "false";
    if (isNum(v)) return JSON.stringify(v);
    return JSON.stringify(v);
  }
  function get(ev, path) {
    var cur = ev, parts = path.split(".");
    for (var i = 0; i < parts.length; i++) {
      if (typeof cur === "string" && (cur[0] === "{" || cur[0] === "[")) { try { cur = JSON.parse(cur); } catch (e) { return null; } }
      if (!cur || typeof cur !== "object" || Array.isArray(cur) || !(parts[i] in cur)) return null;
      cur = cur[parts[i]];
    }
    return cur === undefined ? null : cur;
  }
  function normalize(ev) {
    var e = {}; for (var k in ev) e[k] = ev[k];
    if ((e.tokens === undefined || e.tokens === null) && (e.tokens_in != null || e.tokens_out != null)) e.tokens = (e.tokens_in || 0) + (e.tokens_out || 0);
    if ((e.kb === undefined || e.kb === null) && isNum(e.bytes)) e.kb = e.bytes / 1024;
    if (!e.host && typeof e.url === "string") { var m = HOST.exec(e.url); if (m) e.host = m[1].toLowerCase(); }
    return e;
  }
  function fnv1a(s) {
    var bytes = typeof TextEncoder !== "undefined" ? new TextEncoder().encode(s) : unescape(encodeURIComponent(s)).split("").map(function (c) { return c.charCodeAt(0); });
    var h = 0x811C9DC5;
    for (var i = 0; i < bytes.length; i++) { h ^= bytes[i]; h = Math.imul(h, 0x01000193) >>> 0; }
    return "fnv1a:" + ("0000000" + h.toString(16)).slice(-8);
  }

  // ---------------------------------------------------------------- OpenTelemetry (GenAI semantic conventions)
  function otlpValue(v) {
    if (!v) return null;
    if ("stringValue" in v) return v.stringValue;
    if ("boolValue" in v) return v.boolValue;
    if ("doubleValue" in v) return v.doubleValue;
    if ("intValue" in v) return parseInt(v.intValue, 10);
    if ("arrayValue" in v) return (v.arrayValue.values || []).map(otlpValue);
    if ("kvlistValue" in v) { var o = {}; (v.kvlistValue.values || []).forEach(function (x) { o[x.key] = otlpValue(x.value); }); return o; }
    return null;
  }
  function asJson(v) {
    if (typeof v === "string" && (v[0] === "[" || v[0] === "{")) { try { return JSON.parse(v); } catch (e) { return v; } }
    return v;
  }
  function messagesText(v, role) {
    var out = [];
    (asJson(v) || []).forEach(function (m) {
      if (!m || typeof m !== "object" || (role && m.role !== role)) return;
      (m.parts || []).forEach(function (p) { if (p && p.type === "text") out.push(text(p.content)); });
    });
    return out.join("\n");
  }
  function clean(e) { var o = {}; for (var k in e) if (e[k] !== null && e[k] !== undefined) o[k] = e[k]; return o; }
  function extend(a, b) { var o = {}, k; for (k in a) o[k] = a[k]; for (k in b) o[k] = b[k]; return o; }
  function fromSpan(span) {
    var attrs = span.attributes || {};
    if (Array.isArray(attrs)) { var d = {}; attrs.forEach(function (a) { d[a.key] = otlpValue(a.value); }); attrs = d; }
    var A = function (k) { return attrs[k] === undefined ? null : attrs[k]; };
    var ts = toTs(span.startTimeUnixNano || span.start_time || span.ts);
    var base = clean({ ts: ts, session: A("gen_ai.conversation.id"), agent: A("gen_ai.agent.name"), user: A("user.id") || A("enduser.id"), tenant: A("tenant.id") });
    if (A("aimon.type")) {
      var c = extend(base, { type: A("aimon.type") });
      Object.keys(attrs).forEach(function (k) { if (k.indexOf("aimon.") === 0 && k !== "aimon.type") c[k.slice(6)] = attrs[k]; });
      return [c];
    }
    var op = A("gen_ai.operation.name"), out = [];
    if (op === "chat" || op === "text_completion" || op === "generate_content") {
      var prompt = messagesText(A("gen_ai.input.messages"), "user");
      if (prompt) out.push(extend(base, { type: "prompt", content: prompt }));
      out.push(extend(base, { type: "model_output", content: messagesText(A("gen_ai.output.messages")), model: A("gen_ai.response.model") || A("gen_ai.request.model"),
        tokens_in: A("gen_ai.usage.input_tokens"), tokens_out: A("gen_ai.usage.output_tokens") }));
    } else if (op === "execute_tool") {
      var call = extend(base, { type: "tool_call", tool: A("gen_ai.tool.name"), args: asJson(A("gen_ai.tool.call.arguments")) });
      if (A("server.address")) call.server = A("server.address");
      if ("aimon.approved" in attrs) call.approved = attrs["aimon.approved"];
      out.push(call);
      if (A("gen_ai.tool.call.result") !== null) out.push(extend(base, { type: "tool_result", tool: A("gen_ai.tool.name"), content: text(asJson(A("gen_ai.tool.call.result"))) }));
    } else if (op === "retrieval") {
      (asJson(A("gen_ai.retrieval.documents")) || []).forEach(function (doc) {
        doc = doc && typeof doc === "object" ? doc : { content: doc };
        out.push(extend(base, { type: "retrieval", content: text(doc.content), source: A("gen_ai.data_source.id"),
          doc_tenant: doc.metadata && typeof doc.metadata === "object" && !Array.isArray(doc.metadata) ? (doc.metadata.tenant === undefined ? null : doc.metadata.tenant) : null }));
      });
    } else if (op === "create_memory" || op === "update_memory" || op === "upsert_memory") {
      var recs = asJson(A("gen_ai.memory.records")) || [];
      out.push(extend(base, { type: "memory_write", content: recs.map(function (r) { return text(r && typeof r === "object" ? r.content : r); }).join("\n"), source: A("aimon.source") }));
    } else if (op === "invoke_agent" && A("gen_ai.transfer.target.name")) {
      out.push(extend(base, { type: "agent_message", target: A("gen_ai.transfer.target.name"), signed: A("aimon.signed") }));
    }
    if (A("gen_ai.tool.definitions") !== null) {
      (asJson(A("gen_ai.tool.definitions")) || []).forEach(function (dd) {
        if (dd && typeof dd === "object") { var desc = text(dd.description);
          out.push(extend(base, { type: "tool_definition", server: A("server.address"), tool: dd.name, content: desc, hash: dd.hash || fnv1a(desc) })); }
      });
    }
    if (A("gen_ai.skill.name")) out.push(extend(base, { type: "skill_load", skill: A("gen_ai.skill.name"), source: A("gen_ai.skill.source.uri"), hash: A("aimon.hash") }));
    return out.map(clean);
  }
  /* JSON Lines, a JSON array, or OTLP/JSON traces -> aimon events. */
  function parse(data) {
    data = String(data || "").trim();
    if (!data) return [];
    var docs;
    try { docs = [JSON.parse(data)]; } catch (e) { docs = data.split(/\r?\n/).filter(function (l) { return l.trim(); }).map(function (l) { return JSON.parse(l); }); }
    var events = [];
    docs.forEach(function (doc) {
      (Array.isArray(doc) ? doc : [doc]).forEach(function (it) {
        if (it && typeof it === "object" && it.resourceSpans) {
          it.resourceSpans.forEach(function (rs) { (rs.scopeSpans || rs.instrumentationLibrarySpans || []).forEach(function (ss) {
            (ss.spans || []).forEach(function (sp) { events = events.concat(fromSpan(sp)); }); }); });
        } else if (it && typeof it === "object" && "type" in it) events.push(it);
        else if (it && typeof it === "object" && ("attributes" in it || "name" in it)) events = events.concat(fromSpan(it));
      });
    });
    return events;
  }

  // ---------------------------------------------------------------- rules
  function Engine(config) {
    var self = this;
    this.params = {}; Object.keys(config.params || {}).forEach(function (k) { var v = config.params[k]; self.params[k] = v && typeof v === "object" && !Array.isArray(v) && "default" in v ? v["default"] : v; });
    this.patterns = config.patterns || {};
    this.rules = (config.rules || []).filter(function (r) { return r.enabled !== false; }).map(function (r) { return self._compile(r); });
    this.windows = {}; this.after = {}; this.first = {};
  }
  Engine.prototype._resolve = function (v) {
    if (typeof v === "string" && v.indexOf("$pat.") === 0) return this.patterns[v.slice(5)];
    if (typeof v === "string" && v[0] === "$") return this.params[v.slice(1)];
    return v;
  };
  Engine.prototype._cond = function (c) {
    var o = extend(c, {}); o.value = this._resolve(c.value);
    if (o.op === "regex" || o.op === "not_regex") o.re = (Array.isArray(o.value) ? o.value : [o.value]).map(function (p) { return new RegExp(p, "gi"); });
    return o;
  };
  Engine.prototype._compile = function (r) {
    var self = this, o = extend(r, {});
    o.where_c = (r.where || []).map(function (c) { return self._cond(c); });
    o.any_c = (r.any || []).map(function (c) { return self._cond(c); });
    if (r.threshold) { o.threshold = {}; Object.keys(r.threshold).forEach(function (k) { o.threshold[k] = self._resolve(r.threshold[k]); }); }
    if (r.after) { var a = extend(r.after, {}); a.where_c = (a.where || []).map(function (c) { return self._cond(c); }); a.any_c = (a.any || []).map(function (c) { return self._cond(c); }); o.after = a; }
    return o;
  };
  Engine.prototype._match = function (c, ev, rid) {
    var field = c.field || "content", v = get(ev, field), op = c.op, val = c.value, s, i;
    if (op === "regex") {
      s = text(v); var n = 0, first = null;
      c.re.forEach(function (rx) { rx.lastIndex = 0; var m; while ((m = rx.exec(s)) !== null) { n++; if (!first) first = m; if (m[0] === "") rx.lastIndex++; } });
      if (n >= (c.min || 1)) { var a0 = Math.max(0, first.index - 40); return s.slice(a0, first.index + first[0].length + 40); }
      return null;
    }
    if (op === "not_regex") { s = text(v); return c.re.some(function (rx) { rx.lastIndex = 0; return rx.test(s); }) ? null : field + "=" + s.slice(0, 80); }
    if (op === "eq") return v === val ? field + "=" + text(v) : null;
    if (op === "ne") return v !== val ? field + "=" + (v !== null ? text(v) : "missing") : null;
    if (op === "in") return v !== null && val.indexOf(v) >= 0 ? field + "=" + text(v) : null;
    if (op === "not_in") return v !== null && val.indexOf(v) < 0 ? field + "=" + text(v) : null;
    if (op === "not_prefix") return typeof v === "string" && !val.some(function (p) { return v.indexOf(p) === 0; }) ? field + "=" + v : null;
    if (op === "gt" || op === "gte" || op === "lt") {
      if (!isNum(v)) return null;
      var ok = op === "gt" ? v > val : op === "gte" ? v >= val : v < val;
      return ok ? field + "=" + (Math.round(v * 100) / 100) : null;
    }
    if (op === "exists") return v !== null ? field + " present" : null;
    if (op === "missing") return v === null || v === "" ? field + " missing" : null;
    if (op === "contains") { s = text(v); i = s.indexOf(String(val)); return i >= 0 ? s.slice(Math.max(0, i - 40), i + String(val).length + 40) : null; }
    if (op === "hidden_unicode") {
      s = text(v); var hits = [];
      for (var ch of s) { var cp = ch.codePointAt(0); if (hidden(cp)) hits.push(cp); }
      return hits.length ? hits.length + " hidden character(s): " + hits.slice(0, 6).map(function (x) { return "U+" + ("000" + x.toString(16).toUpperCase()).slice(-Math.max(4, x.toString(16).length)); }).join(" ") : null;
    }
    if (op === "exfil_url") {
      s = text(v); URL_IN_TEXT.lastIndex = 0; var m2;
      while ((m2 = URL_IN_TEXT.exec(s)) !== null) {
        var url = m2[1] || m2[2], h = HOST.exec(url), host = h ? h[1].toLowerCase() : "", q = url.indexOf("?") >= 0 ? url.slice(url.indexOf("?") + 1) : "";
        if (host && val.indexOf(host) < 0 && q.length >= 16) return url.slice(0, 160);
      }
      return null;
    }
    if (op === "hosts_not_in") {
      if (v === null) return null;
      var items = Array.isArray(v) ? v : [v];
      for (i = 0; i < items.length; i++) {
        var hm = HOST.exec(text(items[i])), hh = hm ? hm[1].toLowerCase() : text(items[i]).trim().toLowerCase();
        if (hh && val.indexOf(hh) < 0) return field + " host " + hh;
      }
      return null;
    }
    if (op === "ne_field") { var other = get(ev, val); return v !== null && other !== null && v !== other ? field + "=" + text(v) + " but " + val + "=" + text(other) : null; }
    if (op === "changed") {
      if (v === null) return null;
      var key = [rid].concat((c.key || []).map(function (k) { return text(get(ev, k)); })).join("\u0001");
      if (!(key in this.first)) { this.first[key] = v; return null; }
      return v !== this.first[key] ? field + " " + text(this.first[key]) + " -> " + text(v) : null;
    }
    throw new Error("unknown op " + op);
  };
  Engine.prototype._eval = function (where, anyc, ev, rid) {
    var out = [], i, e;
    for (i = 0; i < where.length; i++) { e = this._match(where[i], ev, rid); if (e === null) return null; out.push(e); }
    if (anyc.length) {
      var hit = null;
      for (i = 0; i < anyc.length; i++) { hit = this._match(anyc[i], ev, rid); if (hit !== null) break; }
      if (hit === null) return null;
      out.push(hit);
    }
    return out.length ? out.join(" | ") : (ev.type || "");
  };
  function group(ev, by) { return (by || []).map(function (f) { return text(get(ev, f)); }).join("\u0001"); }
  Engine.prototype.feed = function (raw, index) {
    var ev = normalize(raw), ts = toTs(ev.ts), alerts = [], self = this;
    this.rules.forEach(function (r) {
      var a = r.after;
      if (a && a.types.indexOf(ev.type) >= 0 && self._eval(a.where_c, a.any_c, ev, r.id + "/after") !== null) self.after[r.id + "\u0002" + group(ev, a.by)] = ts;
      if (r.types.indexOf(ev.type) < 0) return;
      var evidence = self._eval(r.where_c, r.any_c, ev, r.id);
      if (evidence === null) return;
      var count = null;
      if (a) {
        var last = self.after[r.id + "\u0002" + group(ev, a.by)];
        if (last === undefined || ts - last > a.window) return;
        evidence = evidence + " (after injected content " + Math.round(ts - last) + "s earlier)";
      }
      var th = r.threshold;
      if (th) {
        var key = r.id + "\u0002" + group(ev, th.by), win = self.windows[key] || (self.windows[key] = []);
        win.push([ts, th.sum ? (parseFloat(get(ev, th.sum)) || 0) : 1]);
        while (win.length && ts - win[0][0] > th.window) win.shift();
        var total = win.reduce(function (x, y) { return x + y[1]; }, 0), limit = th.gte !== undefined ? th.gte : th.count;
        if (total < limit) return;
        count = win.length;
        evidence = Math.trunc(total) + " " + (th.sum ? th.sum : "events") + " in " + th.window + "s (limit " + limit + ")";
        win.length = 0;
      }
      alerts.push({ rule: r.id, name: r.name || r.id, severity: r.severity || "medium", phase: r.phase === undefined ? null : r.phase, ts: iso(ts), index: index || 0, type: ev.type,
        session: ev.session === undefined ? null : ev.session, agent: ev.agent === undefined ? null : ev.agent, user: ev.user === undefined ? null : ev.user,
        evidence: evidence.slice(0, 240), risks: r.risks || [], count: count });
    });
    return alerts;
  };
  Engine.prototype.run = function (events) {
    var order = events.map(function (e, i) { return i; }).sort(function (a, b) { return (toTs(events[a].ts) - toTs(events[b].ts)) || (a - b); });
    var out = [], self = this;
    order.forEach(function (i) { out = out.concat(self.feed(events[i], i)); });
    return out;
  };

  // ---------------------------------------------------------------- incidents
  var PHASES = ["entry", "execution", "privilege", "persistence", "evasion", "exfiltration", "impact"];
  var WEIGHT = { low: 1, medium: 3, high: 6, critical: 10 };
  /* Group alerts by session into scored incidents, with the attack phases in the order they appeared (as aimon.py does). */
  function incidents(alerts) {
    var groups = {}, order = [];
    alerts.forEach(function (a) { var k = a.session || "(no session)"; if (!groups[k]) { groups[k] = []; order.push(k); } groups[k].push(a); });
    var out = order.map(function (sid) {
      var xs = groups[sid], seen = {}, chain = [], risks = [], rules = [], agents = [], users = [];
      xs.forEach(function (a) {
        if (a.phase && !(a.phase in seen)) { seen[a.phase] = a.ts; chain.push(a.phase); }
        (a.risks || []).forEach(function (r) { if (risks.indexOf(r) < 0) risks.push(r); });
        if (rules.indexOf(a.rule) < 0) rules.push(a.rule);
        if (a.agent && agents.indexOf(a.agent) < 0) agents.push(a.agent);
        if (a.user && users.indexOf(a.user) < 0) users.push(a.user);
      });
      var pi = function (ph) { var i = PHASES.indexOf(ph); return i < 0 ? 99 : i; };
      chain.sort(function (a, b) { return seen[a] < seen[b] ? -1 : seen[a] > seen[b] ? 1 : pi(a) - pi(b); });
      var score = xs.reduce(function (t, a) { return t + (WEIGHT[a.severity] || 1); }, 0) + 5 * Math.max(0, chain.length - 1);
      var band = score >= 25 ? "critical" : score >= 12 ? "high" : score >= 5 ? "medium" : "low";
      return { session: sid, score: score, severity: band, alerts: xs.length, chain: chain, rules: rules.sort(), risks: risks,
        first: xs[0].ts, last: xs[xs.length - 1].ts, agents: agents.sort(), users: users.sort() };
    });
    out.sort(function (a, b) { return (b.score - a.score) || (a.first < b.first ? -1 : a.first > b.first ? 1 : 0); });
    return out;
  }

  var api = { Engine: Engine, incidents: incidents, PHASES: PHASES, parse: parse, fromSpan: fromSpan, normalize: normalize, toTs: toTs, iso: iso, SEVERITY: SEVERITY, VERSION: "1.0" };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.AIMonEngine = api;
})(typeof window !== "undefined" ? window : this);
