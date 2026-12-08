#!/usr/bin/env python3
"""Build and refresh the keyword knowledge cards (cards/<slug>.md).

Run: python3 -I tools/cards.py [slug ...]      (from the repo root; no slug = all cards)

Inputs (read only):
  cards/keywords.json            the keyword list (slug, title, aka regexes, mh, ch, home)
  MEMORY.md, chapters/*/{brief,plan,draft}.md, review/review.json   the author's words
  citations/<KEY>.jsonl          settled literature registers (by ID)
  chapters/*/research.md         web research with evidence tags [V]/[S]/[B]
  REFERENCES.md                  reference tables
  cards/_res/res-cards.jsonl     RES additions (definitions, standards), if present

A card has hand-written parts (Definition, Open items, anything you add) and generated
parts between <!-- auto:NAME --> and <!-- /auto:NAME --> markers. A refresh rewrites only
the generated parts; hand-written text is never touched. Generated items carry stable
paragraph IDs derived from their source (L-<register ID>, A-/R-/S-/X-<hash>), so notes and
approvals in the audit tool stay attached across refreshes. Hand-written paragraphs get
c001, c002, ... from `python3 -I review/desk.py ids cards`.

To drop a generated item from a card for good, add its paragraph ID to the card's
"exclude" list in keywords.json. To pin one, add it to "include".
"""
import glob, hashlib, json, os, re, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(ROOT, "cards")
TODAY = datetime.date.today().isoformat()
CAP = {"chapters": 12, "author": 40, "lit": 14, "research": 12, "practice": 10, "refs": 6, "res": 24}
ID_LINE = re.compile(r"^<!--\s*p:[A-Za-z0-9_-]+\s*-->\s*$")
PROCESS = re.compile(r"\b(RES|EIC|CARDS)\b|research session|orchestrator|book review method|citation register|_render\.py|audit tool")
AUTO = re.compile(r"(<!-- auto:(\w+) -->\n)(.*?)(<!-- /auto:\2 -->)", re.S)


def read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def h8(s):
    return hashlib.sha1(re.sub(r"\s+", " ", s).strip().encode("utf-8")).hexdigest()[:8]


def rx(card):
    return re.compile("|".join(f"(?:{a})" for a in card["aka"]), re.I)


def oneline(s, n=420):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + " …"


def md_escape_ids(s):
    return s.replace("<!--", "&lt;!--")


# ---------- sources ----------

MEMORY_CAVEAT = {"Proposed": " (MEMORY.md “Proposed”: a worker's proposal, not settled)",
                 "Open questions": " (MEMORY.md “Open questions”: not settled)",
                 "Chapter status": " (MEMORY.md “Chapter status”)"}


def split_units(label, lines, caveat_for=None):
    """Sentences (or table rows) of the given (line number, text) pairs, with source labels."""
    units = []
    for i, line in lines:
        if not line.strip() or line.lstrip().startswith("<!--") or line.lstrip().startswith("#"):
            continue
        if PROCESS.search(line) and not re.search(r"\bauthor\b", line, re.I):   # worker process notes; the author's words always pass
            continue
        caveat = caveat_for(i) if caveat_for else ""
        text = re.sub(r"^\s*(?:(?:[-*+]|\d+\.)\s+|>\s*)", "", line).strip()
        parts = [text] if text.startswith("|") else re.split(r"(?<=[.;!?])\s+(?=[A-Z*_(])", text)
        for s in parts:
            s = s.strip()
            for mk in ("**", "*", "_"):   # a sentence cut out of emphasis keeps an unbalanced marker
                if s.count(mk) % 2 and s.startswith(mk) and not s.startswith(mk + mk[0]): s = s[len(mk):]
                if s.count(mk) % 2 and s.endswith(mk): s = s[: -len(mk)]
            if len(s) > 20:
                units.append((f"{label}:{i}{caveat}", s))
    return units


def author_units():
    """(source label, text) units from the record of the author's decisions: MEMORY.md, the briefs,
    the "Author decisions" blocks of the chapters' notes.md, and the author's review notes.
    Drafts are not here: Ch. 2-8 are ghostwritten; they appear under "In the chapters"."""
    units = []
    mem = read(os.path.join(ROOT, "MEMORY.md")).split("\n")
    sec, secs = "", {}
    for i, line in enumerate(mem, 1):
        if line.startswith("## "): sec = line[3:].strip()
        secs[i] = next((v for k, v in MEMORY_CAVEAT.items() if sec.startswith(k)), "")
        if sec.startswith("Proposed") and "~~" in line:
            secs[i] = " (MEMORY.md “Proposed”: struck through, superseded)"
        if sec.startswith("Open questions") and re.search(r"~~|\bsettled\b", line):
            secs[i] = " (MEMORY.md “Open questions”: marked settled)"
    units += split_units("MEMORY.md", list(enumerate(mem, 1)), lambda i: secs.get(i, ""))
    for ch in sorted(glob.glob(os.path.join(ROOT, "chapters", "ch*"))):
        n = int(os.path.basename(ch)[2:4])
        p = os.path.join(ch, "brief.md")
        if os.path.isfile(p):
            cav = " (Ch. 5 brief is Claude's proposed scope unless marked as the author's)" if n == 5 else ""
            units += split_units(f"Ch. {n} brief.md", list(enumerate(read(p).split("\n"), 1)), lambda i, c=cav: c)
        p = os.path.join(ch, "notes.md")
        if os.path.isfile(p):
            keep, on, listed = [], False, False
            for i, line in enumerate(read(p).split("\n"), 1):
                if re.match(r"^(#+\s*|\*\*)Author decisions", line):
                    on, listed = True, False; continue
                if on and (line.startswith("#") or (listed and line.strip() and not re.match(r"^\s*([-*+]|\d+\.)\s|^\s{2,}", line))):
                    on = False
                if on:
                    if re.match(r"^\s*[-*+]\s", line): listed = True
                    keep.append((i, line))
            units += split_units(f"Ch. {n} notes.md, Author decisions", keep)
    try:
        rv = json.loads(read(os.path.join(ROOT, "review", "review.json")))
        for n in rv["notes"]:
            if n.get("text"):
                units.append((f"review note {n['id']} ({n['ch']}/{n['f']})", n["text"]))
            for t in n.get("thread", []):
                if t.get("by") == "author":
                    units.append((f"review note {n['id']}, author reply", t["text"]))
    except (OSError, ValueError, KeyError):
        pass
    return units


def draft_sections():
    """Per chapter draft: sections (## / ###) with their paragraphs (pid, text)."""
    sys.path.insert(0, os.path.join(ROOT, "review"))
    from desk import parse_blocks
    try:
        status = json.loads(read(os.path.join(ROOT, "review", "review.json"))).get("chapters", {})
    except (OSError, ValueError):
        status = {}
    out = []
    for ch in sorted(glob.glob(os.path.join(ROOT, "chapters", "ch*"))):
        p = os.path.join(ch, "draft.md")
        if not os.path.isfile(p): continue
        n = int(os.path.basename(ch)[2:4]); sec = None
        for b in parse_blocks(read(p)):
            if b["kind"] == "heading":
                m = re.match(r"^(#+)\s*(.*)$", b["text"])
                if len(m.group(1)) in (2, 3):
                    sec = {"ch": n, "dir": os.path.basename(ch), "head": m.group(2).strip(), "paras": [],
                           "status": status.get(os.path.basename(ch), "")}
                    out.append(sec)
            elif sec is not None and not re.match(r"^#+\s*References", sec["head"]) and sec["head"] != "References":
                sec["paras"].append((b["pid"] or b["key"], b["text"]))
    return out


def registers():
    items, refs = [], {}
    for p in sorted(glob.glob(os.path.join(ROOT, "citations", "*.jsonl"))):
        for line in read(p).splitlines():
            if not line.strip():
                continue
            d = json.loads(line)
            if d.get("withdrawn"):
                continue
            items.append(d)
        mdp = p[:-6] + ".md"
        if os.path.isfile(mdp):
            m = re.search(r"^\*\*Reference:\*\*\s*(.+)$", read(mdp), re.M)
            if m:
                refs[os.path.basename(p)[:-6]] = m.group(1).strip()
    return items, refs


def research_units():
    """Top-level bullets (with their sub-bullets) of every research.md, with section and chapter."""
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "chapters", "ch*", "research.md"))):
        n = int(os.path.basename(os.path.dirname(p))[2:4])
        section, sub, cur, start = "", "", [], 0
        lines = read(p).split("\n")

        def flush():
            if cur:
                out.append({"ch": n, "section": section + (f" › {sub}" if sub else ""), "line": start, "text": "\n".join(cur)})

        for i, line in enumerate(lines, 1):
            if line.startswith("#"):
                flush(); cur = []
                if line.startswith("## "): section, sub = line.lstrip("#").strip(), ""
                else: sub = line.lstrip("#").strip()
            elif line.startswith("|"):
                flush(); cur = []
                nxt = lines[i] if i < len(lines) else ""
                if re.match(r"^\|\s*:?-{2,}", line) or re.match(r"^\|\s*:?-{2,}", nxt):
                    continue                     # separator or header row
                out.append({"ch": n, "section": section + (f" › {sub}" if sub else ""), "line": i, "text": "- " + " · ".join(
                    c.strip() for c in line.strip().strip("|").split("|") if c.strip())})
            elif re.match(r"^[-*] ", line):
                flush(); cur = [line]; start = i
            elif cur and (line.startswith("  ") or line.startswith("\t")) and line.strip():
                cur.append(line)
            else:
                flush(); cur = []
        flush()
    return out


def reference_rows():
    rows = []
    for i, line in enumerate(read(os.path.join(ROOT, "REFERENCES.md")).split("\n"), 1):
        if line.startswith("|") and not re.match(r"^\|\s*-", line) and not line.startswith("| Reference"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2:
                rows.append({"line": i, "ref": cells[0], "covers": cells[1], "use": cells[2] if len(cells) > 2 else ""})
    return rows


def res_items():
    p = os.path.join(CARDS, "_res", "res-cards.jsonl")
    if not os.path.isfile(p):
        return []
    out = []
    for i, line in enumerate(read(p).splitlines(), 1):
        if not line.strip(): continue
        try:
            out.append(json.loads(line))
        except ValueError as e:   # never drop an entry silently: RES must fix the line
            print(f"WARNING: cards/_res/res-cards.jsonl line {i} is not valid JSON ({e}); entry skipped", file=sys.stderr)
    return out


# ---------- selection ----------

def pick_author(card, units):
    r = rx(card); hits, seen = [], set()
    for src, s in units:
        if r.search(s) and s not in seen:
            seen.add(s)
            prio = 0 if src.startswith("MEMORY") else 1 if "draft" in src else 2 if "review note" in src else 3
            hits.append((prio, src, s))
    hits.sort(key=lambda x: x[0])
    return hits


def pick_lit(card, items):
    r = rx(card); scored = []
    for d in items:
        s = 10 if card["slug"] in (d.get("cards") or []) else 0   # exact link set by RES wins
        if r.search(d.get("topic", "")): s += 4
        if r.search(d.get("text", "")): s += 3
        if r.search(d.get("section", "")): s += 1
        if not s: continue
        if set(d.get("mh", [])) & set(card["mh"]): s += 2
        if d.get("kind") in ("definition", "quote", "data", "table", "checklist"): s += 1
        if d.get("level") == "primary": s += 1
        scored.append((-s, d["id"], d))
    scored.sort(key=lambda x: (x[0], x[1]))
    return [d for _, _, d in scored]


def pick_research(card, units):
    r = rx(card); main, practice = [], []
    for u in units:
        if re.search(r"calibration", u["section"], re.I):   # calibration data for worked examples: never on a card (RES)
            continue
        subhead = u["section"].split(" › ", 1)[1] if " › " in u["section"] else ""
        if r.search(u["text"]) or (subhead and r.search(subhead)):
            (practice if re.search(r"mh_navis|author's practice", u["section"], re.I) else main).append(u)
    def ev(t):   # evidence tag anywhere in the item (bullets lead with it; table rows carry it in a column)
        return 0 if "[V]" in t else 1 if "[S]" in t else 2
    # items from a section whose heading names the keyword come first, then by evidence
    main.sort(key=lambda u: (0 if r.search(u["section"]) else 1, ev(u["text"])))
    practice.sort(key=lambda u: (0 if r.search(u["section"].split(" › ", 1)[-1]) else 1, ev(u["text"])))
    def dedupe(lst):   # the same item can be filed under several chapters: keep the first
        seen, out = set(), []
        for u in lst:
            k = re.sub(r"\s+", " ", u["text"]).strip()
            if k not in seen: seen.add(k); out.append(u)
        return out
    return dedupe(main), dedupe(practice)


# ---------- rendering ----------

def item(pid, body):
    return f"<!-- p:{pid} -->\n{body}\n"


def res_id(prefix, x):
    """Stable ID for a RES entry from its identity fields only (card, source, locator, quote or text).
    Notes, review, evidence and URL can be corrected without changing the ID."""
    ident = "|".join(str(x.get(k, "")) for k in ("card", "source", "locator")) + "|" + str(x.get("quote") or x.get("text", ""))
    return prefix + h8(ident)


def res_line(x, gap=False):
    ev = x.get("evidence", "")
    ev = f"[{ev}]" if ev and not ev.startswith("[") else ev
    q = f" “{x['quote']}”" if x.get("quote") else ""
    bits = [b for b in (x.get("source", ""), x.get("locator", "")) if b]
    url = f" <{x['url']}>" if x.get("url") else ""
    note = f"  \n  Note: {oneline(str(x['note']), 500)}" if x.get("note") else ""
    head = "**Gap:** " if gap else f"({x.get('kind', '')}) "
    return f"- {ev} {head}{x.get('text', '')}{q}  \n  _{' · '.join(bits)}{url} — via RES (settled, cards/_res/settled.md)._{note}"


def render_auto(card, ctx):
    excl, incl = set(card.get("exclude", [])), set(card.get("include", []))
    auto = {}

    a = pick_author(card, ctx["author"])
    lines = []
    for _, src, s in a:
        pid = "A-" + h8(src.split(":")[0] + s)
        if pid in excl: continue
        lines.append(item(pid, f"- “{md_escape_ids(oneline(s, 500))}” — `{src}`"))
        if len(lines) >= CAP["author"]: break
    auto["author"] = "\n".join(lines) if lines else "_Nothing yet in MEMORY.md, the briefs, the drafts or the review notes._ `[ASK]`\n"

    lit = [d for d in pick_lit(card, ctx["items"]) if "L-" + d["id"] not in excl]
    lit = [d for d in ctx["items"] if "L-" + d["id"] in incl] + [d for d in lit if "L-" + d["id"] not in incl]
    lines, books = [], []
    for d in lit[: CAP["lit"]]:
        txt = oneline(d["text"], 600)
        body = f"“{txt}”" if d.get("kind") == "quote" else txt
        loc = ", ".join(x for x in (d.get("section", ""), d.get("locator", "")) if x)
        extra = []
        if d.get("level") == "secondary" and d.get("orig_source"):
            extra.append(f"original: {oneline(d['orig_source'], 160)}")
        if d.get("caveat"):
            extra.append(f"caveat: {d['caveat']}")
        tail = (" · " + " · ".join(extra)) if extra else ""
        lines.append(item("L-" + d["id"], f"- **{d['id']}** {d.get('citation', '')} · {d.get('kind', '')} · {d.get('level', '')} — {body}  \n  _{loc}_{tail} `[CHECK page]`"))
        if d["book"] not in books: books.append(d["book"])
    auto["literature"] = "\n".join(lines) if lines else "_No settled register item matches this keyword yet._\n"

    res, practice = pick_research(card, ctx["research"])
    lines = []
    for u in res[: CAP["research"]]:
        pid = "R-" + h8(u["text"])
        if pid in excl: continue
        body = u["text"].replace("<!--", "&lt;!--")
        lines.append(item(pid, body + f"\n  _Source: Ch. {u['ch']} research.md, “{u['section']}”, line {u['line']}._"))
    auto["research"] = "\n".join(lines) if lines else "_No research.md item matches this keyword yet._\n"

    lines = []
    for u in practice[: CAP["practice"]]:
        pid = "X-" + h8(u["text"])
        if pid in excl: continue
        lines.append(item(pid, u["text"] + f"\n  _Source: Ch. {u['ch']} research.md, “{u['section']}”, line {u['line']}. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._"))
    auto["practice"] = "\n".join(lines) if lines else "_None found._\n"

    r = rx(card); lines = []
    for row in ctx["refs"]:
        if r.search(row["ref"] + " " + row["covers"]):
            pid = "S-" + h8(row["ref"])
            if pid in excl: continue
            lines.append(item(pid, f"- {row['ref']} — {oneline(row['covers'], 300)}  \n  _REFERENCES.md line {row['line']}._"))
            if len(lines) >= CAP["refs"]: break
    rr = [x for x in ctx["res"] if x.get("card") == card["slug"]]
    isdef = lambda x: x.get("kind") == "definition" or str(x.get("note", "")).startswith("gap")
    for x in [x for x in rr if not isdef(x)][: CAP["res"]]:
        pid = res_id("S-", x)
        if pid in excl: continue
        lines.append(item(pid, res_line(x)))
    dl = []
    for x in [x for x in rr if isdef(x)]:
        pid = res_id("D-", x)
        if pid in excl: continue
        dl.append(item(pid, res_line(x, gap=not x.get("kind") == "definition")))
    auto["definitions"] = "\n".join(dl) if dl else "_No published definition from RES yet._\n"
    auto["standards"] = "\n".join(lines) if lines else "_None yet. Requested from RES._\n"

    hits = []
    for sec in ctx["drafts"]:
        ps = [(pid, t) for pid, t in sec["paras"] if r.search(t)]
        if ps: hits.append((sec, ps))
    card["_serves"] = sorted({sec["ch"] for sec, _ in hits})
    hits.sort(key=lambda x: (-len(x[1]), x[0]["ch"]))
    top = sorted(hits[: CAP["chapters"]], key=lambda x: (x[0]["ch"], ctx["drafts"].index(x[0])))
    lines = []
    for sec, ps in top:
        sent = next((u for u in re.split(r"(?<=[.;!?])\s+(?=[A-Z])", re.sub(r"\s+", " ", ps[0][1])) if r.search(u)), ps[0][1])
        sent = re.sub(r"\[\^[^\]]+\]", "", sent)
        real = [pid for pid, _ in ps if not pid.startswith("h:")]   # drafts without IDs yet show no keys
        ids = (": " + ", ".join(real[:6]) + (" …" if len(real) > 6 else "")) if real else ""
        pid = "W-" + h8(sec["dir"] + "|" + sec["head"])
        if pid in excl: continue
        lines.append(item(pid, f"- **Ch. {sec['ch']} §{sec['head']}** ({len(ps)} paragraph{'s' if len(ps) > 1 else ''}{ids}) — “{md_escape_ids(oneline(sent, 320))}”"))
    home_n = int(card["home"]) if card["home"].isdigit() else None
    see = sorted(hits, key=lambda x: (0 if x[0]["ch"] == home_n else 1, -len(x[1])))
    picked, chs_seen = [], set()
    for sec, ps in see:
        if sec["ch"] in chs_seen and not (sec["ch"] == home_n and sum(1 for x in picked if x["ch"] == home_n) < 2): continue
        picked.append(sec); chs_seen.add(sec["ch"])
        if len(picked) >= 5: break
    picked.sort(key=lambda x: (x["ch"], ctx["drafts"].index(x)))
    auto["see"] = ("**In the book:** " + " · ".join(f"Ch. {x['ch']} §{x['head']}" for x in picked) + "\n") if picked else "**In the book:** _not yet used in a draft._\n"
    more = len(hits) - len(top)
    if more > 0:
        lines.append(f"<!-- p:G-chapters-more -->\n_…and {more} more section{'s' if more > 1 else ''}; search the audit tool for the keyword._\n")
    stat = sorted({(sec["ch"], sec["status"]) for sec, _ in hits if sec["status"]})
    head = ("<!-- p:G-chapters-status -->\nDrafts are written by Claude (ghostwriter) with the author and are not his words until he has reviewed them."
            + (" Status in the audit tool: " + " · ".join(f"Ch. {c} {st}" for c, st in stat) + "." if stat else "") + "\n") if hits else ""
    auto["chapters"] = head + ("\n".join(lines) if lines else "_The keyword does not appear in any draft yet._\n")

    rel = []
    for other in ctx["cards"]:
        if other["slug"] == card["slug"]: continue
        shared = set(other["mh"]) & set(card["mh"])
        mentioned = any(rx(other).search(s) for _, _, s in a[:20])
        if shared or mentioned:
            rel.append((0 if mentioned and shared else 1, other))
    rel.sort(key=lambda x: x[0])
    auto["related"] = (" · ".join(f"[{o['title']}]({o['slug']}.md)" for _, o in rel[:10]) or "_None._") + "\n"

    srcs = []
    for b in books:
        if b in ctx["bookrefs"]: srcs.append(f"- **{b}**: {ctx['bookrefs'][b]}")
    auto["sources"] = ("\n".join(srcs) if srcs else "_See the entries above._") + "\n"
    return auto


READER = """## Reader card

`[DRAFT: reader text not written yet. For the author's approval: his definition, three to five key points, where the book covers it. Only author-approved content; no tool names, no client data.]`

<!-- auto:see -->
<!-- /auto:see -->

"""


SKELETON = """# {title}

<!-- card: {slug} -->
**Group:** {group} · **Home:** {home} · **Serves:** {chs} · **mh:** {mh} · **Aliases:** {aka}

## Reader card

`[DRAFT: reader text not written yet. For the author's approval: his definition, three to five key points, where the book covers it. Only author-approved content; no tool names, no client data.]`

<!-- auto:see -->
<!-- /auto:see -->

## Definition

`[ASK: the author's working definition of “{title}”]` Candidate published definitions, if any, are listed below.

<!-- auto:definitions -->
<!-- /auto:definitions -->

## What the author has said

Verbatim lines from the record of the author's decisions (MEMORY.md, the briefs, the “Author decisions” in the chapters' notes) and from his review notes, each with its source. Copied as written, never reworded; unsettled lines are labelled; process notes about the workers are left out. The drafts are under “In the chapters”.

<!-- auto:author -->
<!-- /auto:author -->

## In the chapters

Where the drafts use the keyword, by section, with the paragraph IDs of the audit tool.

<!-- auto:chapters -->
<!-- /auto:chapters -->

## Author's practice (his study tool, via research.md)

<!-- auto:practice -->
<!-- /auto:practice -->

## Literature (settled citation registers)

Selected by keyword match from `citations/*.jsonl`; phrased as the source's view, never the author's rule.

<!-- auto:literature -->
<!-- /auto:literature -->

## Research notes

Web research filed in the chapters' `research.md`. [S] and [B] items count as `[CHECK]`.

<!-- auto:research -->
<!-- /auto:research -->

## Standards and other references

<!-- auto:standards -->
<!-- /auto:standards -->

## Open items

- `[ASK]` What should the book say about “{title}” that the sources above do not?

## Related cards

<!-- auto:related -->
<!-- /auto:related -->

## Sources

<!-- auto:sources -->
<!-- /auto:sources -->
"""


def chs(card):
    return ", ".join(f"Ch. {c}" for c in card["ch"])


def home(card):
    h = card["home"]
    return f"Ch. {h}" if not h.startswith("pending") else f"pending (MEMORY.md Open questions, {h.split(':')[1].strip()})"


def build(card, group, ctx):
    path = os.path.join(CARDS, card["slug"] + ".md")
    if os.path.isfile(path):
        text = read(path)
    else:
        aka = ", ".join(f"`{a}`" for a in card["aka"])
        text = SKELETON.format(title=card["title"], slug=card["slug"], group=group, home=home(card),
                               chs=chs(card), mh=", ".join(card["mh"]), aka=aka)
    if "<!-- auto:definitions -->" not in text:   # cards made before definitions had their own block
        text = text.replace("are under “Standards and other references”.", "are listed below.")
        text = text.replace("\n## What the author has said", "\n<!-- auto:definitions -->\n<!-- /auto:definitions -->\n\n## What the author has said", 1)
    old_intro = "Verbatim lines from the record of the author's decisions (MEMORY.md, the briefs, the drafts) and from his review notes, each with its source. Copied as written, never reworded; process notes about the workers are left out."
    text = text.replace(old_intro, "Verbatim lines from the record of the author's decisions (MEMORY.md, the briefs, the “Author decisions” in the chapters' notes) and from his review notes, each with its source. Copied as written, never reworded; unsettled lines are labelled; process notes about the workers are left out. The drafts are under “In the chapters”.")
    if "## Reader card" not in text:
        # insert before the heading's own ID line, so the heading keeps its ID
        text = re.sub(r"\n((?:<!-- p:[\w-]+ -->\n)?## Definition\n)", lambda m: "\n" + READER + m.group(1), text, count=1)
    if "<!-- auto:chapters -->" not in text:
        text = re.sub(r"\n((?:<!-- p:[\w-]+ -->\n)?## Author's practice \((?:mh_navis|his study tool))", lambda m: "\n## In the chapters\n\nWhere the drafts use the keyword, by section, with the paragraph IDs of the audit tool.\n\n<!-- auto:chapters -->\n<!-- /auto:chapters -->\n\n" + m.group(1), text, count=1)
    text = text.replace("## Author's practice (mh_navis, via research.md)", "## Author's practice (his study tool, via research.md)")
    auto = render_auto(card, ctx)
    serves = sorted(set(card["_serves"]) | ({int(card["home"])} if card["home"].isdigit() else set()))
    aka = ", ".join(f"`{a}`" for a in card["aka"])
    header = (f"**Group:** {group} · **Home:** {home(card)} · **In drafts:** {', '.join(f'Ch. {c}' for c in serves) or '—'}"
              f" · **mh:** {', '.join(card['mh'])} · **Aliases:** {aka}" + (f"  \n**Term:** {card['note']}" if card.get("note") else ""))
    text = re.sub(r"^\*\*Group:\*\*.*(?:\n\*\*Term:\*\*.*)*$", lambda m: header, text, count=1, flags=re.M)
    text = re.sub(r"^# .*$", lambda m: "# " + card["title"], text, count=1, flags=re.M)

    def sub(m):
        name = m.group(2); body = auto.get(name, m.group(3))
        if not body.startswith("<!-- p:"):          # placeholders and link lines get a stable ID too,
            body = f"<!-- p:G-{name} -->\n" + body  # so `desk.py ids` never writes inside a generated block
        return m.group(1) + body + m.group(4)
    new = AUTO.sub(sub, text)
    ids = re.findall(r"^<!-- p:([\w-]+) -->", new, re.M)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:   # a repeated ID would merge two paragraphs' notes in the audit tool
        print(f"WARNING: {card['slug']}.md has duplicate paragraph IDs {dup}", file=sys.stderr)
    if new != (read(path) if os.path.isfile(path) else None):
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new)
        return True
    return False


def write_index(groups):
    """cards/index.md, fully generated; every block has a stable ID so the audit tool can note it."""
    out = ["<!-- p:G-title -->", "# Knowledge cards", "", "<!-- p:G-intro -->",
           "One card per elemental keyword: what the author has said, the literature (by register ID), research notes, standards, open items. "
           "Cards are living: refreshed by `python3 -I tools/cards.py`, reviewed in the audit tool (Cards). Format and rules: `cards/README.md`. "
           "The keyword list is `cards/keywords.json`: the author confirms, cuts or adds keywords.", ""]
    for g in groups:
        k = re.sub(r"[^a-z0-9]+", "-", g["group"].lower()).strip("-")
        out += [f"<!-- p:G-h-{k} -->", f"## {g['group']}", "", f"<!-- p:G-g-{k} -->",
                " · ".join(f"[{c['title']}]({c['slug']}.md)" for c in g["cards"]), ""]
    with open(os.path.join(CARDS, "index.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))


def main():
    kw = json.loads(read(os.path.join(CARDS, "keywords.json")))
    allcards = [c for g in kw["groups"] for c in g["cards"]]
    items, bookrefs = registers()
    former = {f: c["slug"] for c in allcards for f in c.get("former", [])}   # renamed cards keep their old slugs
    items, bookrefs = items, bookrefs
    for d in items:
        if d.get("cards"): d["cards"] = [former.get(x, x) for x in d["cards"]]
    res = res_items()
    for x in res:
        x["card"] = former.get(x.get("card"), x.get("card"))
    ctx = {"drafts": draft_sections(), "author": author_units(), "items": items, "bookrefs": bookrefs, "research": research_units(),
           "refs": reference_rows(), "res": res, "cards": allcards}
    only = set(sys.argv[1:])
    changed = 0
    for g in kw["groups"]:
        for c in g["cards"]:
            if only and c["slug"] not in only: continue
            changed += build(c, g["group"], ctx)
    write_index(kw["groups"])
    priv = os.path.join(ROOT, "references", "_private_terms.txt")   # untracked list; never printed
    if os.path.isfile(priv):
        terms = [t.strip().lower() for t in read(priv).splitlines() if t.strip() and not t.startswith("#")]
        bad = [f for f in sorted(glob.glob(os.path.join(CARDS, "*.md"))) if any(t in read(f).lower() for t in terms)]
        if bad:
            print("PRIVACY WARNING: private terms found in " + ", ".join(os.path.basename(f) for f in bad)
                  + " — fix the source (research.md, MEMORY.md, registers) or exclude the item", file=sys.stderr)
    print(f"{len(allcards)} cards, {changed} written; {len(items)} register items, {len(ctx['research'])} research items, {len(ctx['res'])} RES items")


if __name__ == "__main__":
    main()
