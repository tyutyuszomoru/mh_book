/* Book audit tool — front end. Talks to review/desk.py (127.0.0.1 only).
   Routes: #/  overview · #/ch/<chapter>/<file>[/<key>] chapter file · #/card/<file>[/<key>] knowledge card · #/notes notes log */
(function () {
  "use strict";
  var TYPES = [["comment", "Comment"], ["question", "Question"], ["cut", "Cut"], ["expand", "Expand"], ["fact", "Fact check"], ["rewrite", "Rewrite"]];
  var TYPE_LABEL = {}; TYPES.forEach(function (t) { TYPE_LABEL[t[0]] = t[1]; }); TYPE_LABEL.voice = "Voice";
  var FILE_LABEL = { "draft.md": "Draft", "plan.md": "Plan", "brief.md": "Brief", "notes.md": "Notes", "research.md": "Research", "extracts.md": "Extracts" };
  var side = document.getElementById("side"), main = document.getElementById("main"), sp = document.getElementById("search-panel");
  var S = { chapters: [], statuses: [], book: "", wpp: 350, cards: [], cardStatuses: [] }, R = { notes: [], paragraphs: {}, chapters: {} };
  var cur = { blocks: [], ch: null, f: null };
  var cardLinks = false; // while a card renders, [Title](slug.md) links open that card

  // ---------- helpers ----------
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function el(html) { var t = document.createElement("template"); t.innerHTML = html.trim(); return t.content.firstChild; }
  function lsGet(k, d) { try { var v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } }
  function lsSet(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* storage blocked */ } }
  function toast(msg, err) {
    var t = el('<div class="toast' + (err ? " err" : "") + '">' + esc(msg) + "</div>"); document.body.appendChild(t);
    setTimeout(function () { t.remove(); }, err ? 4500 : 2200);
  }
  function api(path, body) {
    var opt = body ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {};
    return fetch(path, opt).then(function (r) {
      return r.json().then(function (j) { if (!r.ok) throw new Error(j.error || r.statusText); return j; });
    }).catch(function (e) { toast("Error: " + e.message + " — is review/desk.py running?", true); throw e; });
  }
  function fmtTs(iso) { var d = new Date(iso); var p = function (n) { return (n < 10 ? "0" : "") + n; }; return p(d.getDate()) + "/" + p(d.getMonth() + 1) + " " + p(d.getHours()) + ":" + p(d.getMinutes()); }
  function dayOf(iso) { var d = new Date(iso); return d.toLocaleDateString("en-GB", { weekday: "short", day: "2-digit", month: "short", year: "numeric" }); }
  function chNum(ch) { return parseInt(ch.slice(2, 4), 10); }
  function chCode(ch) { return "Ch " + chNum(ch); }
  function chTitle(c) { return c.title.replace(/^Ch\.\s*\d+\s*[—-]\s*/, "").replace(/\s*[—-]\s*Brief$/, ""); }
  function chap(ch) { for (var i = 0; i < S.chapters.length; i++) if (S.chapters[i].ch === ch) return S.chapters[i]; return null; }
  function slug(s) { return s.replace(/[^A-Za-z0-9]+/g, "-"); }
  function card(f) { for (var i = 0; i < S.cards.length; i++) if (S.cards[i].f === f) return S.cards[i]; return null; }
  function whereLabel(ch, f) { if (ch === "cards") { var k = card(f); return "Card · " + (k ? k.title : f); } var c = chap(ch); return (c ? chCode(c.ch) : ch) + " · " + (FILE_LABEL[f] || f); }
  function href(ch, f, key) { if (ch === "cards") return "#/card/" + f + (key ? "/" + encodeURIComponent(key) : ""); return "#/ch/" + ch + "/" + f + (key ? "/" + encodeURIComponent(key) : ""); }
  function notesWhere(fn) { return R.notes.filter(fn); }
  function openCount(fn) { return R.notes.filter(function (n) { return n.status !== "resolved" && (!fn || fn(n)); }).length; }
  function approvedKey(ch, f, key) { return ch + "/" + f + "#" + key; }
  // open the plan while a chapter has no draft text yet
  function startFile(c) { return !c.words && c.files.indexOf("plan.md") >= 0 ? "plan.md" : "draft.md"; }

  // ---------- markdown ----------
  function inline(s) {
    var out = esc(s);
    out = out.replace(/`([^`]+)`/g, "<code>$1</code>");
    out = out.replace(/\[CHECK(:[^\]]*)?\]/g, function (m) { return '<span class="check">' + m + "</span>"; });
    out = out.replace(/\[\^([^\]\s]+)\]/g, function (m, id) { return '<sup class="fn-ref"><a href="javascript:void 0" data-fn="' + id + '" id="fnref-' + slug(id) + '">' + id + "</a></sup>"; });
    if (cardLinks) out = out.replace(/\[([^\]]+)\]\(([a-z0-9][a-z0-9-]*\.md)\)/g, '<a href="#/card/$2">$1</a>');
    out = out.replace(/\[([^\]]+)\]\((https?:[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
    out = out.replace(/~~([^~]+)~~/g, "<del>$1</del>");
    out = out.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    out = out.replace(/(^|[^*\w])\*([^*\s][^*]*?)\*(?!\w)/g, "$1<em>$2</em>");
    out = out.replace(/(^|\W)_([^_\s][^_]*?)_(?!\w)/g, "$1<em>$2</em>");
    return out;
  }
  var FN_DEF = /^\[\^([^\]\s]+)\]:\s*/;
  var REF_HEAD = /^#{1,6}\s*(references|bibliography|endnotes|notes|further reading)\s*$/i;
  function renderBlock(b, inRefs) {
    var t = b.text, lines = t.split("\n");
    if (b.kind === "para" && FN_DEF.test(t)) {
      var id = t.match(FN_DEF)[1], body = t.replace(FN_DEF, "").split("\n").map(function (l) { return l.trim(); }).join(" ");
      return '<div class="fn" id="fn-' + slug(id) + '"><span class="fn-n">' + esc(id) + "</span><span class=\"fn-t\">" + inline(body) +
        ' <a class="fn-back" href="javascript:void 0" data-fnback="' + esc(id) + '" title="Back to text">↩</a></span></div>';
    }
    if (inRefs && b.kind === "para") return '<ul class="refs">' + lines.filter(function (l) { return l.trim(); }).map(function (l) { return "<li>" + inline(l.trim()) + "</li>"; }).join("") + "</ul>";
    if (b.kind === "heading") { var m = t.match(/^(#{1,6})\s*(.*)$/); var lv = Math.min(m[1].length, 4); return "<h" + lv + ">" + inline(m[2]) + "</h" + lv + ">"; }
    if (b.kind === "code") return "<pre>" + esc(lines.slice(1, lines[lines.length - 1].trim().indexOf("```") === 0 ? -1 : undefined).join("\n")) + "</pre>";
    if (b.kind === "quote") return "<blockquote>" + lines.map(function (l) { return inline(l.replace(/^\s*>\s?/, "")); }).join("<br>") + "</blockquote>";
    if (b.kind === "table") {
      var rows = lines.filter(function (l) { return !/^\s*\|?\s*:?-{2,}/.test(l); }).map(function (l) {
        return l.trim().replace(/^\|/, "").replace(/\|$/, "").split(/(?<!\\)\|/).map(function (c) { return c.trim().replace(/\\\|/g, "|"); });
      });
      var head = rows.shift() || [];
      return '<div class="tbl"><table><thead><tr>' + head.map(function (c) { return "<th>" + inline(c) + "</th>"; }).join("") + "</tr></thead><tbody>" +
        rows.map(function (r) { return "<tr>" + r.map(function (c) { return "<td>" + inline(c) + "</td>"; }).join("") + "</tr>"; }).join("") + "</tbody></table></div>";
    }
    if (b.kind === "list") {
      var html = "", stack = [];
      lines.forEach(function (l) {
        var m = l.match(/^(\s*)([-*+]|\d+\.)\s+(.*)$/);
        if (!m) {
          var q = l.match(/^\s*>\s?(.*)$/);
          html += q ? '<blockquote class="li-q">' + inline(q[1]) + "</blockquote>" : " " + inline(l.trim());
          return;
        }
        var depth = Math.floor(m[1].replace(/\t/g, "    ").length / 2), tag = /\d/.test(m[2]) ? "ol" : "ul";
        while (stack.length > depth + 1) html += "</li></" + stack.pop() + ">";
        if (stack.length === depth + 1) html += "</li>";
        while (stack.length < depth + 1) { html += "<" + tag + ">"; stack.push(tag); }
        html += "<li>" + inline(m[3]);
      });
      while (stack.length) html += "</li></" + stack.pop() + ">";
      return html;
    }
    return "<p>" + lines.map(function (l) { return inline(l.replace(/\s{2,}$/, "")); }).join(/ {2,}$/.test(t) ? "<br>" : " ") + "</p>";
  }

  // ---------- data ----------
  function loadAll() {
    return Promise.all([api("/api/chapters"), api("/api/review")]).then(function (res) {
      S.chapters = res[0].chapters; S.statuses = res[0].statuses; S.cards = res[0].cards || []; S.cardStatuses = res[0].cardStatuses || []; S.book = res[0].book || ""; S.wpp = res[0].wordsPerPage;
      R = res[1];
    });
  }

  // ---------- sidebar ----------
  function buildSide() {
    var route = parseRoute(), open = lsGet("side-open", { ch: true });
    var items = S.chapters.map(function (c) {
      var isCur = route.ch === c.ch, n = openCount(function (x) { return x.ch === c.ch; });
      var files = isCur ? '<div class="side-files">' + c.files.map(function (f) {
        return '<a href="' + href(c.ch, f) + '"' + (route.f === f ? ' class="cur"' : "") + ">" + esc(FILE_LABEL[f] || f) + "</a>";
      }).join("") + "</div>" : "";
      return '<a class="side-doc' + (isCur ? " cur" : "") + (c.status === "approved" ? " seen" : "") + '" href="' + href(c.ch, startFile(c)) + '">' +
        '<span class="code">' + chCode(c.ch) + "</span><span>" + esc(chTitle(c)) + "</span>" + (n ? '<span class="n">' + n + "</span>" : "") + "</a>" + files;
    }).join("");
    var groups = [], byG = {};
    S.cards.forEach(function (k) { if (k.f === "index.md") return; var g = k.group || "Other"; if (!byG[g]) { byG[g] = []; groups.push(g); } byG[g].push(k); });
    var cardItems = '<a class="side-doc' + (route.page === "card" && route.f === "index.md" ? " cur" : "") + '" href="#/card/index.md"><span class="code">All</span><span>Index of cards</span></a>' +
      groups.map(function (g) {
        return '<div class="side-grp">' + esc(g) + "</div>" + byG[g].map(function (k) {
          return '<a class="side-doc' + (route.page === "card" && route.f === k.f ? " cur" : "") + (k.status === "approved" ? " seen" : "") + '" href="#/card/' + esc(k.f) + '">' +
            '<span class="code">' + (k.status === "approved" ? "✓" : "·") + "</span><span>" + esc(k.title) + "</span>" + (k.open ? '<span class="n">' + k.open + "</span>" : "") + "</a>";
        }).join("");
      }).join("");
    var nCards = S.cards.filter(function (k) { return k.f !== "index.md"; }).length, cardsDone = S.cards.filter(function (k) { return k.f !== "index.md" && k.status === "approved"; }).length;
    var done = S.chapters.filter(function (c) { return c.status === "approved"; }).length;
    var totalOpen = openCount();
    side.innerHTML =
      '<div class="side-brand"><a href="#/">MH Book</a><span class="t">Book audit tool</span></div>' +
      '<div class="side-search"><input type="search" placeholder="Search the manuscript…" aria-label="Search"><kbd>/</kbd></div>' +
      '<div class="side-sec' + (open.ch ? " open" : "") + '" data-id="ch"><button class="hd"><span class="car">▶</span>Chapters<span class="cnt">' + done + " / " + S.chapters.length + ' approved</span></button><div class="items">' + items + "</div></div>" +
      (nCards ? '<div class="side-sec' + (open.cards ? " open" : "") + '" data-id="cards"><button class="hd"><span class="car">▶</span>Cards<span class="cnt">' + cardsDone + " / " + nCards + ' approved</span></button><div class="items">' + cardItems + "</div></div>" : "") +
      '<div class="side-pages"><a href="#/"' + (route.page === "home" ? ' class="cur"' : "") + ">Overview</a>" +
      '<a href="#/notes"' + (route.page === "notes" ? ' class="cur"' : "") + '>Notes log <span class="badge">' + (totalOpen || "") + "</span></a></div>" +
      '<div class="side-foot">Notes are saved to <code>review/review.json</code>. Ask Claude to “pick up” when you are done.<br>' +
      '<label>Dictation <select data-act="lang">' + [["en-GB", "English (UK)"], ["en-US", "English (US)"], ["hu-HU", "Magyar"], ["it-IT", "Italiano"]].map(function (o) {
        return '<option value="' + o[0] + '"' + (lsGet("lang", "en-GB") === o[0] ? " selected" : "") + ">" + o[1] + "</option>";
      }).join("") + "</select></label></div>";
    side.querySelectorAll(".side-sec > .hd").forEach(function (h) {
      h.addEventListener("click", function () { var s = h.parentNode; s.classList.toggle("open"); var st = lsGet("side-open", {}); st[s.getAttribute("data-id")] = s.classList.contains("open"); lsSet("side-open", st); });
    });
    var q = side.querySelector(".side-search input");
    q.addEventListener("focus", function () { openSearch(""); q.blur(); });
    side.querySelector("[data-act=lang]").addEventListener("change", function (e) { lsSet("lang", e.target.value); });
  }

  // ---------- routing ----------
  function parseRoute() {
    var h = location.hash.replace(/^#\/?/, "").split("/");
    if (h[0] === "ch" && h[1]) return { page: "ch", ch: h[1], f: h[2] || "draft.md", key: h[3] ? decodeURIComponent(h.slice(3).join("/")) : null };
    if (h[0] === "card" || h[0] === "cards") return { page: "card", ch: "cards", f: h[1] || "index.md", key: h[2] ? decodeURIComponent(h.slice(2).join("/")) : null };
    if (h[0] === "notes") return { page: "notes" };
    return { page: "home" };
  }
  function render() {
    var r = parseRoute(); buildSide();
    if (r.page === "ch") return renderChapter(r);
    if (r.page === "card") return renderCard(r);
    if (r.page === "notes") return renderNotesPage();
    renderHome();
  }

  // ---------- overview ----------
  function renderHome() {
    document.title = "Book Audit Tool";
    var words = S.chapters.reduce(function (a, c) { return a + c.words; }, 0);
    var lo = S.chapters.reduce(function (a, c) { return a + (c.target ? c.target[0] : 0); }, 0);
    var rows = S.chapters.map(function (c) {
      var tgt = c.target ? c.target[1] : 0, pct = tgt ? Math.min(100, Math.round(100 * c.words / tgt)) : 0, n = openCount(function (x) { return x.ch === c.ch; });
      return '<a class="ov-doc' + (c.status === "approved" ? " seen" : "") + '" href="' + href(c.ch, startFile(c)) + '"><span class="code">' + chCode(c.ch) + "</span>" +
        "<span>" + esc(chTitle(c)) + (n ? ' <span class="badge">' + n + "</span>" : "") + "</span>" +
        '<span class="pill st-' + slug(c.status) + '">' + esc(c.status) + "</span>" +
        '<span class="bar' + (tgt && c.words > tgt ? " over" : "") + '" title="' + c.words + " words of " + (c.target ? c.target.join("–") : "?") + '"><span style="width:' + pct + '%"></span></span>' +
        '<span class="wc">' + c.words.toLocaleString("en-GB") + (c.target ? " / " + c.target[0].toLocaleString("en-GB") + "–" + c.target[1].toLocaleString("en-GB") : "") + "</span></a>";
    }).join("");
    main.innerHTML =
      '<section class="hero"><h1>' + esc(S.book || "The book") + "</h1>" +
      '<p class="lead">Book audit tool — read the manuscript, mark paragraphs, suggest rewrites and approve what is done. ' +
      words.toLocaleString("en-GB") + " words drafted (about " + Math.round(words / S.wpp) + " A5 pages; the plan's guide is " + Math.round(lo / S.wpp) + "+ pages, not a ceiling).</p>" +
      '<div class="hero-actions"><button class="btn btn-primary" data-act="search">Search the manuscript <kbd>/</kbd></button>' +
      '<a class="btn" href="#/notes">Notes log <span class="badge">' + (openCount() || "") + "</span></a></div></section>" +
      '<section class="howto"><h2>How to use it</h2><ol>' +
      "<li><strong>Open a chapter</strong> from the left. <em>Draft</em> is the text; <em>Brief</em> and <em>Notes</em> are there for reference and can be annotated too.</li>" +
      "<li><strong>Hover a paragraph</strong>: <em>+ Note</em> (comment, question, cut, expand, fact check), <em>Rewrite</em> (write your own version; it is stored next to the original, the manuscript is not changed), <em>✓ Approve</em>.</li>" +
      "<li><strong>Dictate</strong> with 🎤 in any note (Chrome or Edge). Pick the language at the bottom of the menu.</li>" +
      "<li><strong>Tell Claude to pick up</strong>. Claude applies the clear notes, answers the rest in the thread under each note and asks you about anything open. Reply in the thread, then <em>Resolve</em>.</li>" +
      "<li><strong>Cards</strong> (left, below the chapters): one knowledge card per keyword. Note and approve them like chapter text, and set each card's status in its header.</li>" +
      "<li>Set the <strong>chapter status</strong> in its header: brief → drafting → author review → revising → approved.</li></ol></section>" +
      '<section class="ov-tier"><h3>Chapters<span class="cnt">' + S.chapters.filter(function (c) { return c.status === "approved"; }).length + " / " + S.chapters.length + ' approved</span></h3><div class="ov-grp">' + rows + "</div></section>" + cardsTier();
  }
  function cardsTier() {
    var list = S.cards.filter(function (k) { return k.f !== "index.md"; }); if (!list.length) return "";
    var by = {}; list.forEach(function (k) { by[k.status] = (by[k.status] || 0) + 1; });
    var open = list.reduce(function (a, k) { return a + k.open; }, 0);
    return '<section class="ov-tier"><h3>Knowledge cards<span class="cnt">' + (by.approved || 0) + " / " + list.length + ' approved</span></h3><div class="ov-grp">' +
      '<a class="ov-doc" href="#/card/index.md"><span class="code">Cards</span><span>One card per keyword: the author’s words, literature by register ID, research, standards' + (open ? ' <span class="badge">' + open + "</span>" : "") + "</span>" +
      '<span class="wc">' + S.cardStatuses.map(function (st) { return by[st] ? '<span class="pill st-' + slug(st) + '">' + by[st] + " " + esc(st) + "</span>" : ""; }).join(" ") + "</span></a></div></section>";
  }

  // ---------- chapter page ----------
  function renderChapter(r) {
    var c = chap(r.ch);
    if (!c) { main.innerHTML = '<div class="notes-empty">Chapter not found.</div>'; return; }
    if (c.files.indexOf(r.f) < 0) r.f = c.files[0];
    document.title = chCode(c.ch) + " · " + chTitle(c) + " — Book Audit Tool";
    api("/api/file?ch=" + encodeURIComponent(c.ch) + "&f=" + encodeURIComponent(r.f)).then(function (d) {
      cur = { blocks: d.blocks, ch: c.ch, f: r.f };
      var onlyNotes = lsGet("only-notes", false);
      var inRefs = false;
      var paras = d.blocks.filter(function (b) { return b.kind !== "heading"; });
      var approved = paras.filter(function (b) { return R.paragraphs[approvedKey(c.ch, r.f, b.key)]; }).length;
      var fileOpen = openCount(function (n) { return n.ch === c.ch && n.f === r.f; });
      var tgt = c.target ? c.target[0].toLocaleString("en-GB") + "–" + c.target[1].toLocaleString("en-GB") + " words" : "—";
      var html =
        '<section class="doc-head"><div class="doc-kicker"><span class="code">' + chCode(c.ch) + "</span><span>" + esc(c.ch + "/" + r.f) + "</span><span>" + paras.length + " blocks</span></div>" +
        "<h1>" + esc(chTitle(c)) + "</h1>" +
        '<dl class="doc-meta"><div><dt>Status</dt><dd><select data-act="ch-status">' + S.statuses.map(function (s) { return "<option" + (s === c.status ? " selected" : "") + ">" + esc(s) + "</option>"; }).join("") + "</select></dd></div>" +
        "<div><dt>Chapter words</dt><dd>" + c.words.toLocaleString("en-GB") + " (~" + Math.round(c.words / S.wpp) + " pages)</dd></div>" +
        "<div><dt>Target (guide)</dt><dd>" + tgt + "</dd></div>" +
        "<div><dt>Open notes (this file)</dt><dd>" + fileOpen + "</dd></div>" +
        "<div><dt>Approved</dt><dd>" + approved + " / " + paras.length + "</dd></div></dl>" +
        '<div class="doc-actions">' + c.files.map(function (f) { return '<a class="btn btn-sm' + (f === r.f ? " on" : "") + '" href="' + href(c.ch, f) + '">' + esc(FILE_LABEL[f] || f) + "</a>"; }).join("") +
        '<span class="sep"></span><button class="btn btn-sm btn-note" data-act="file-note">+ Note on this file</button>' +
        '<label class="chk"><input type="checkbox" data-act="only-notes"' + (onlyNotes ? " checked" : "") + "> Only blocks with notes</label></div>" +
        '<div class="notes-mount" data-key="_file"></div></section>' +
        docGrid(d, c.ch, r.f, onlyNotes);
      main.innerHTML = html;
      wireDoc(r);
    });
  }

  // ---------- shared document view (chapter files and cards) ----------
  function docGrid(d, ch, f, onlyNotes) {
    var c = { ch: ch }, r = { f: f }, inRefs = false;
    return '<div class="doc-grid"><nav class="toc"><h2>Contents</h2><ul>' + d.blocks.filter(function (b) { return b.kind === "heading"; }).map(function (b) {
          var lv = Math.min(4, Math.max(2, (b.text.match(/^#+/) || ["##"])[0].length));
          return '<li class="toc-l' + lv + '"><a href="' + href(c.ch, r.f, b.key) + '">' + esc(b.text.replace(/^#+\s*/, "")) + "</a></li>";
        }).join("") + "</ul></nav>" +
        '<article class="doc-body">' + (d.blocks.length ? d.blocks.map(function (b) {
          if (b.kind === "heading") inRefs = REF_HEAD.test(b.text);
          var hasN = notesWhere(function (n) { return n.ch === c.ch && n.f === r.f && n.key === b.key; });
          if (onlyNotes && !hasN.length) return "";
          var op = hasN.some(function (n) { return n.status !== "resolved"; }), ap = R.paragraphs[approvedKey(c.ch, r.f, b.key)];
          return '<div class="blk' + (op ? " has-open" : "") + (ap ? " approved" : "") + '" id="b-' + esc(b.key) + '" data-key="' + esc(b.key) + '">' +
            '<div class="hbtn"><button class="btn btn-note" data-act="note">+ Note</button><button class="btn" data-act="rewrite">Rewrite</button>' +
            (b.kind !== "heading" ? '<button class="btn' + (ap ? " on" : "") + '" data-act="approve">✓ ' + (ap ? "Approved" : "Approve") + "</button>" : "") + "</div>" +
            '<div class="bt">' + renderBlock(b, inRefs) + "</div>" +
            '<div class="notes-mount" data-key="' + esc(b.key) + '"></div></div>';
        }).join("") : '<div class="doc-empty">This file is empty. Claude writes the draft here once the section plan is agreed.</div>') + "</article></div>";
  }
  function wireDoc(r) {
      main.querySelectorAll("[data-fn],[data-fnback]").forEach(function (a) {
        a.addEventListener("click", function (e) {
          e.preventDefault();
          var fn = a.getAttribute("data-fn"), back = a.getAttribute("data-fnback");
          var el = document.getElementById(fn ? "fn-" + slug(fn) : "fnref-" + slug(back));
          if (!el) { toast("Footnote " + (fn || back) + " has no " + (fn ? "text" : "marker") + " in this file", true); return; }
          var blk = el.closest(".blk") || el;
          blk.scrollIntoView({ block: "center", behavior: "smooth" });
          blk.classList.add("target"); setTimeout(function () { blk.classList.remove("target"); }, 1800);
        });
      });
      renderMounts();
      if (r.key) { var t = document.getElementById("b-" + r.key); if (t) { t.classList.add("target"); t.scrollIntoView({ block: "center" }); setTimeout(function () { t.classList.remove("target"); }, 2500); } }
      else window.scrollTo(0, 0);
  }

  // ---------- knowledge card page ----------
  function renderCard(r) {
    var k = card(r.f);
    if (!k) { main.innerHTML = '<div class="notes-empty">Card not found.</div>'; return; }
    document.title = "Card · " + k.title + " — Book Audit Tool";
    api("/api/file?ch=cards&f=" + encodeURIComponent(r.f)).then(function (d) {
      cur = { blocks: d.blocks, ch: "cards", f: r.f };
      var onlyNotes = lsGet("only-notes", false);
      var paras = d.blocks.filter(function (b) { return b.kind !== "heading"; });
      var approved = paras.filter(function (b) { return R.paragraphs[approvedKey("cards", r.f, b.key)]; }).length;
      var fileOpen = openCount(function (n) { return n.ch === "cards" && n.f === r.f; });
      var html =
        '<section class="doc-head"><div class="doc-kicker"><span class="code">Card</span><span>' + esc("cards/" + r.f) + "</span><span>" + paras.length + " blocks</span></div>" +
        "<h1>" + esc(k.title) + "</h1>" +
        '<dl class="doc-meta">' + (r.f !== "index.md" ? '<div><dt>Status</dt><dd><select data-act="card-status">' + S.cardStatuses.map(function (s) { return "<option" + (s === k.status ? " selected" : "") + ">" + esc(s) + "</option>"; }).join("") + "</select></dd></div>" : "") +
        "<div><dt>Group</dt><dd>" + esc(k.group || "—") + "</dd></div>" +
        "<div><dt>Open notes</dt><dd>" + fileOpen + "</dd></div>" +
        "<div><dt>Approved</dt><dd>" + approved + " / " + paras.length + "</dd></div></dl>" +
        '<div class="doc-actions"><a class="btn btn-sm' + (r.f === "index.md" ? " on" : "") + '" href="#/card/index.md">All cards</a>' +
        '<span class="sep"></span><button class="btn btn-sm btn-note" data-act="file-note">+ Note on this card</button>' +
        '<label class="chk"><input type="checkbox" data-act="only-notes"' + (onlyNotes ? " checked" : "") + "> Only blocks with notes</label></div>" +
        '<div class="notes-mount" data-key="_file"></div></section>';
      cardLinks = true;
      try { html += docGrid(d, "cards", r.f, onlyNotes); } finally { cardLinks = false; }
      main.innerHTML = html;
      wireDoc(r);
    });
  }

  function blockByKey(key) { for (var i = 0; i < cur.blocks.length; i++) if (cur.blocks[i].key === key) return cur.blocks[i]; return null; }

  function renderMounts() {
    main.querySelectorAll(".notes-mount").forEach(function (m) {
      if (m.querySelector(".note-form")) return;
      var key = m.getAttribute("data-key");
      var list = notesWhere(function (n) { return n.ch === cur.ch && n.f === cur.f && n.key === key; });
      m.innerHTML = list.map(function (n) { return noteHtml(n, false); }).join("");
    });
  }

  function noteHtml(n, withWhere) {
    var blk = (cur.ch === n.ch && cur.f === n.f) ? blockByKey(n.key) : null;
    var stale = !withWhere && n.key !== "_file" && blk && n.hash && blk.hash !== n.hash;
    var canDel = n.status === "open" && !n.thread.length;
    var c = chap(n.ch);
    return '<div class="note ' + esc(n.type) + (n.status === "resolved" ? " resolved" : "") + '" data-id="' + esc(n.id) + '">' +
      '<div class="nh"><span class="ty">' + esc(TYPE_LABEL[n.type] || n.type) + "</span><span>" + esc(n.id) + "</span>" +
      '<span class="st ' + esc(n.status) + '">' + esc(n.status) + "</span><span>" + fmtTs(n.created) + "</span>" +
      (stale ? '<span class="stale">paragraph changed since this note</span>' : "") +
      (withWhere ? '<span class="where"><a href="' + href(n.ch, n.f, n.key === "_file" ? null : n.key) + '">' + esc(whereLabel(n.ch, n.f)) + "</a></span>" : "") +
      (canDel ? '<button class="del" data-act="del-note" title="Delete note">✕</button>' : "") + "</div>" +
      ((withWhere || stale) && n.quote ? '<div class="nq">' + esc(n.quote.length > 280 ? n.quote.slice(0, 280) + "…" : n.quote) + "</div>" : "") +
      (n.text ? '<div class="nt">' + esc(n.text) + "</div>" : "") +
      (n.suggestion ? '<div class="ns">' + esc(n.suggestion) + "</div>" : "") +
      (n.thread.length ? '<div class="thread">' + n.thread.map(function (m) { return '<div class="msg ' + esc(m.by) + '"><span class="who">' + (m.by === "claude" ? "Claude" : "You") + " · " + fmtTs(m.at) + "</span>" + esc(m.text) + "</div>"; }).join("") + "</div>" : "") +
      '<div class="na"><textarea placeholder="Reply…" rows="1"></textarea><button class="btn btn-sm mic" data-act="mic" title="Dictate">🎤</button><button class="btn btn-sm" data-act="reply">Reply</button>' +
      (n.status === "resolved" ? '<button class="btn btn-sm" data-act="reopen">Reopen</button>' : '<button class="btn btn-sm" data-act="resolve">Resolve</button>') + "</div></div>";
  }

  function showForm(mount, type) {
    var old = main.querySelector(".note-form"); if (old) { old.remove(); }
    var key = mount.getAttribute("data-key"), blk = blockByKey(key);
    var f = el('<form class="note-form"><div class="ty">' + TYPES.map(function (t) {
      return '<label class="' + t[0] + '"><input type="radio" name="ty" value="' + t[0] + '"' + (t[0] === type ? " checked" : "") + "><span>" + t[1] + "</span></label>";
    }).join("") + "</div>" +
      '<textarea class="tx" placeholder="' + (type === "rewrite" ? "Why (optional)…" : "Your note…") + '"></textarea>' +
      '<div class="sgw"' + (type === "rewrite" ? "" : " hidden") + '><span class="lbl">Your version of the paragraph</span><textarea class="sg"></textarea></div>' +
      '<div class="act"><button type="submit" class="btn btn-primary btn-sm">Save note</button><button type="button" class="btn btn-sm mic" data-act="mic">🎤 Dictate</button>' +
      '<button type="button" class="btn btn-sm btn-ghost" data-act="cancel">Cancel</button><span class="hint">Ctrl+Enter saves</span></div></form>');
    var sg = f.querySelector(".sg"); if (blk) sg.value = blk.text;
    f.querySelectorAll("input[name=ty]").forEach(function (r) {
      r.addEventListener("change", function () { f.querySelector(".sgw").hidden = r.value !== "rewrite" || !r.checked; });
    });
    f.addEventListener("keydown", function (e) { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); save(); } });
    f.addEventListener("submit", function (e) { e.preventDefault(); save(); });
    f.querySelector("[data-act=cancel]").addEventListener("click", function () { stopMic(); f.remove(); renderMounts(); });
    function save() {
      var t = f.querySelector("input[name=ty]:checked").value, text = f.querySelector(".tx").value.trim();
      var sugg = t === "rewrite" ? sg.value.trim() : "";
      if (t === "rewrite" && blk && sugg === blk.text.trim()) sugg = "";
      if (!text && !sugg) { toast("Write a note or change the paragraph first.", true); return; }
      stopMic();
      api("/api/note", { ch: cur.ch, f: cur.f, key: key, hash: blk ? blk.hash : "", quote: blk ? blk.text : "", type: t, text: text, suggestion: sugg }).then(function (n) {
        R.notes.push(n); f.remove(); refreshChapterChrome(); toast("Note " + n.id + " saved");
      });
    }
    mount.prepend(f);
    (type === "rewrite" ? sg : f.querySelector(".tx")).focus();
  }

  function refreshChapterChrome() {
    renderMounts(); buildSide();
    main.querySelectorAll(".blk").forEach(function (b) {
      var key = b.getAttribute("data-key");
      b.classList.toggle("has-open", R.notes.some(function (n) { return n.ch === cur.ch && n.f === cur.f && n.key === key && n.status !== "resolved"; }));
    });
  }

  function updateNote(n) { for (var i = 0; i < R.notes.length; i++) if (R.notes[i].id === n.id) R.notes[i] = n; }
  function rerenderNotes() { if (parseRoute().page === "notes") { buildSide(); buildNotesList(); } else refreshChapterChrome(); }

  // ---------- notes log ----------
  function renderNotesPage() {
    document.title = "Notes log — Book Audit Tool";
    var f = lsGet("notes-filter", { open: true, answered: true, resolved: false });
    main.innerHTML = '<section class="list-page notes-page"><h1>Notes log</h1>' +
      '<p class="lead">Every note across the book, newest last. Claude answers in the thread under each note; resolve a note when you are satisfied.</p>' +
      '<div class="filters">' + TYPES.map(function (t) { return '<label><input type="checkbox" data-type="' + t[0] + '" checked> ' + t[1] + "</label>"; }).join("") +
      '<span class="spacer"></span>' + ["open", "answered", "resolved"].map(function (s) { return '<label><input type="checkbox" data-status="' + s + '"' + (f[s] ? " checked" : "") + "> " + s + "</label>"; }).join("") +
      '<span class="count"></span><button class="btn btn-sm" data-act="export-md">Export Markdown</button><button class="btn btn-sm btn-ghost" onclick="window.print()">Print</button></div>' +
      '<div id="notes-all"></div></section>';
    cur = { blocks: [], ch: null, f: null };
    buildNotesList();
  }
  function filteredNotes() {
    var on = {}, st = {};
    main.querySelectorAll(".filters [data-type]").forEach(function (c) { on[c.getAttribute("data-type")] = c.checked; });
    main.querySelectorAll(".filters [data-status]").forEach(function (c) { st[c.getAttribute("data-status")] = c.checked; });
    return R.notes.filter(function (n) { return on[n.type] !== false && st[n.status]; });
  }
  function buildNotesList() {
    var box = document.getElementById("notes-all"); if (!box) return;
    var list = filteredNotes(), day = "", h = [];
    list.forEach(function (n) { var d = dayOf(n.created); if (d !== day) { h.push('<div class="day">' + esc(d) + "</div>"); day = d; } h.push(noteHtml(n, true)); });
    box.innerHTML = h.length ? h.join("") : '<div class="notes-empty">No notes match the filters.</div>';
    var cnt = main.querySelector(".filters .count"); if (cnt) cnt.textContent = list.length + " note(s)";
  }
  function exportMd() {
    var out = ["# Notes log — " + (S.book || "book"), "", "Exported " + new Date().toLocaleString("en-GB"), ""];
    filteredNotes().forEach(function (n) {
      out.push("## " + n.id + " · " + (TYPE_LABEL[n.type] || n.type) + " · " + n.status + " · " + n.ch + "/" + n.f + (n.key !== "_file" ? " #" + n.key : ""), "");
      if (n.quote) out.push("> " + n.quote.replace(/\n/g, "\n> "), "");
      if (n.text) out.push(n.text, "");
      if (n.suggestion) out.push("**Author's version:**", "", n.suggestion, "");
      n.thread.forEach(function (m) { out.push("- **" + (m.by === "claude" ? "Claude" : "Author") + "** (" + fmtTs(m.at) + "): " + m.text); });
      out.push("");
    });
    var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([out.join("\n")], { type: "text/markdown" }));
    a.download = "notes-log.md"; document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }

  // ---------- search ----------
  var sel = -1, timer = null;
  function openSearch(q) {
    sp.hidden = false;
    sp.innerHTML = '<div class="sp-box"><input type="search" placeholder="Search drafts, briefs and notes…" value="' + esc(q) + '"><div class="sp-results"><div class="sp-hint">Type at least two letters. ↑↓ to move, Enter to open, Esc to close.</div></div></div>';
    var inp = sp.querySelector("input"), list = sp.querySelector(".sp-results");
    inp.focus();
    inp.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(function () { run(inp.value, list); }, 150); });
    inp.addEventListener("keydown", function (e) {
      var items = list.querySelectorAll(".sp-item");
      if (e.key === "ArrowDown") { sel = Math.min(items.length - 1, sel + 1); mark(items); e.preventDefault(); }
      else if (e.key === "ArrowUp") { sel = Math.max(0, sel - 1); mark(items); e.preventDefault(); }
      else if (e.key === "Enter" && items[Math.max(0, sel)]) { location.hash = items[Math.max(0, sel)].getAttribute("href"); closeSearch(); }
      else if (e.key === "Escape") closeSearch();
    });
    sp.onclick = function (e) { if (e.target === sp) closeSearch(); if (e.target.closest(".sp-item")) closeSearch(); };
    if (q) run(q, list);
  }
  function mark(items) { items.forEach(function (it, i) { it.classList.toggle("sel", i === sel); }); if (items[sel]) items[sel].scrollIntoView({ block: "nearest" }); }
  function closeSearch() { sp.hidden = true; sp.innerHTML = ""; sel = -1; }
  function run(q, list) {
    var terms = q.toLowerCase().split(/\s+/).filter(function (t) { return t.length >= 2; });
    if (!terms.length) { list.innerHTML = '<div class="sp-hint">Type at least two letters.</div>'; return; }
    api("/api/search?q=" + encodeURIComponent(q)).then(function (d) {
      sel = -1;
      list.innerHTML = d.hits.length ? d.hits.map(function (h) {
        var c = chap(h.ch), snip = esc(h.text);
        terms.forEach(function (t) { snip = snip.replace(new RegExp("(" + esc(t).replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig"), "<mark>$1</mark>"); });
        return '<a class="sp-item" href="' + href(h.ch, h.f, h.key) + '"><div class="top"><span class="code">' + (h.ch === "cards" ? "Card" : c ? chCode(c.ch) : h.ch) + '</span><span class="doc">' + esc(h.ch === "cards" ? whereLabel(h.ch, h.f).replace(/^Card · /, "") : (c ? chTitle(c) : "") + " · " + (FILE_LABEL[h.f] || h.f)) + '</span></div><div class="snip">' + snip + "</div></a>";
      }).join("") : '<div class="sp-hint">No matches.</div>';
    });
  }

  // ---------- dictation ----------
  var rec = null, recBtn = null;
  function stopMic() { if (rec) { try { rec.stop(); } catch (e) { /* already stopped */ } } }
  function toggleMic(btn, ta) {
    var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) { toast("Dictation needs Chrome or Edge.", true); return; }
    if (rec) { var same = recBtn === btn; stopMic(); if (same) return; }
    rec = new SR(); recBtn = btn; rec.lang = lsGet("lang", "en-GB"); rec.continuous = true; rec.interimResults = true;
    var base = ta.value ? ta.value.replace(/\s*$/, " ") : "";
    rec.onresult = function (e) {
      var fin = "", tmp = "";
      for (var i = 0; i < e.results.length; i++) { if (e.results[i].isFinal) fin += e.results[i][0].transcript; else tmp += e.results[i][0].transcript; }
      ta.value = base + fin + tmp;
    };
    rec.onerror = function (e) { toast("Dictation: " + e.error, true); };
    rec.onend = function () { btn.classList.remove("rec"); rec = null; recBtn = null; };
    btn.classList.add("rec"); rec.start(); ta.focus();
  }

  // ---------- events ----------
  document.addEventListener("click", function (e) {
    var a = e.target.closest("[data-act]"); if (!a) return;
    var act = a.getAttribute("data-act");
    if (act === "search") return openSearch("");
    if (act === "export-md") return exportMd();
    if (act === "note" || act === "rewrite") { var blk = a.closest(".blk"); return showForm(blk.querySelector(".notes-mount"), act === "rewrite" ? "rewrite" : "comment"); }
    if (act === "file-note") return showForm(main.querySelector('.notes-mount[data-key="_file"]'), "comment");
    if (act === "mic") {
      var na = a.closest(".na"), form = a.closest(".note-form");
      var target = na ? na.querySelector("textarea") : form.querySelector(".tx");
      return toggleMic(a, target);
    }
    if (act === "approve") {
      var b = a.closest(".blk"), key = b.getAttribute("data-key"), bl = blockByKey(key), on = !R.paragraphs[approvedKey(cur.ch, cur.f, key)];
      return api("/api/para", { ch: cur.ch, f: cur.f, key: key, hash: bl ? bl.hash : "", approved: on }).then(function () {
        if (on) R.paragraphs[approvedKey(cur.ch, cur.f, key)] = { hash: bl ? bl.hash : "" }; else delete R.paragraphs[approvedKey(cur.ch, cur.f, key)];
        b.classList.toggle("approved", on); a.classList.toggle("on", on); a.textContent = "✓ " + (on ? "Approved" : "Approve");
      });
    }
    var noteEl = a.closest(".note"); if (!noteEl) return;
    var id = noteEl.getAttribute("data-id");
    if (act === "reply") {
      var ta = noteEl.querySelector(".na textarea"), txt = ta.value.trim(); if (!txt) return;
      stopMic();
      return api("/api/note/" + id + "/reply", { text: txt }).then(function (n) { updateNote(n); rerenderNotes(); });
    }
    if (act === "resolve" || act === "reopen") return api("/api/note/" + id + "/status", { status: act === "resolve" ? "resolved" : "open" }).then(function (n) { updateNote(n); rerenderNotes(); });
    if (act === "del-note") {
      if (!confirm("Delete note " + id + "?")) return;
      return api("/api/note/" + id + "/delete", {}).then(function () { R.notes = R.notes.filter(function (n) { return n.id !== id; }); rerenderNotes(); });
    }
  });
  document.addEventListener("change", function (e) {
    var t = e.target;
    if (t.matches("[data-act=only-notes]")) { lsSet("only-notes", t.checked); render(); }
    else if (t.matches("[data-act=card-status]")) {
      api("/api/card", { f: cur.f, status: t.value }).then(function () { var k = card(cur.f); if (k) k.status = t.value; buildSide(); toast("Card status: " + t.value); });
    }
    else if (t.matches("[data-act=ch-status]")) {
      api("/api/chapter", { ch: cur.ch, status: t.value }).then(function () { var c = chap(cur.ch); if (c) c.status = t.value; buildSide(); toast("Status: " + t.value); });
    }
    else if (t.matches(".filters input")) {
      if (t.hasAttribute("data-status")) { var f = lsGet("notes-filter", {}); f[t.getAttribute("data-status")] = t.checked; lsSet("notes-filter", f); }
      buildNotesList();
    }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) { e.preventDefault(); openSearch(""); }
    else if (e.key === "Escape" && !sp.hidden) closeSearch();
  });
  window.addEventListener("hashchange", function () { closeSearch(); render(); });
  // pick up Claude's replies when coming back to the tab, unless the author is typing
  window.addEventListener("focus", function () {
    if (main.querySelector(".note-form") || /TEXTAREA|INPUT/.test(document.activeElement.tagName)) return;
    var y = window.scrollY;
    loadAll().then(function () { if ((parseRoute().page === "ch" || parseRoute().page === "card") && !parseRoute().key) { render(); setTimeout(function () { window.scrollTo(0, y); }, 60); } else render(); });
  });

  loadAll().then(render);
})();
