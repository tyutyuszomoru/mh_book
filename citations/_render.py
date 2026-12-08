#!/usr/bin/env python3
"""Merge extraction registers, assign stable IDs, render per-book and per-chapter views.

Run: python3 -I citations/_render.py   (from the repo root)

Inputs : references/<book>/_review/settled*.jsonl  (output of the book review method:
         A + B extract, C compares, D settles; only settled items enter)
Master : citations/<KEY>.jsonl   (tracked, permanent; stable IDs, never reused, never deleted)
Outputs: citations/<KEY>.md, chapters/chNN-*/extracts.md  (tracked)

Never delete an item. To retract one, set "withdrawn": "<reason>" in the master; it keeps
its ID, stays in citations/<KEY>.md marked WITHDRAWN, and drops out of the chapter extracts.
"""
import json, re, sys, glob, os
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(ROOT, "references")
CIT = os.path.join(ROOT, "citations")

BOOKS = {
    # agent key: (folder, ID key, citation author-year, full reference, notes.md section prefix)
    "gullodixon2021": ("gullo-dixon-2021-design-for-maintainability", "GD21", "Gullo & Dixon 2021",
        "Gullo, L. J. and Dixon, J. (eds.) (2021). *Design for Maintainability*. Hoboken, NJ: Wiley. ISBN 978-1-119-57851-2.", "Gullo"),
    "dhillon1999": ("dhillon-1999-engineering-maintainability", "DH99", "Dhillon 1999",
        "Dhillon, B. S. (1999). *Engineering Maintainability: How to Design for Reliability and Easy Maintenance*. Houston: Gulf Publishing. ISBN 978-0-88415-257-6.", "Dhillon 1999"),
    "mcleod2015": ("mcleod-2015-designing-for-human-reliability", "MC15", "McLeod 2015",
        "McLeod, R. W. (2015). *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*. 1st ed. Oxford: Gulf Professional Publishing. ISBN 978-0-12-802421-8.", "McLeod 2015"),
    "barker2017": ("barker-2017-plant-layout-and-piping-design", "BA17", "Barker 2017",
        "Barker, G. B. (2017). *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*. 1st ed. Gulf Professional Publishing. ISBN 978-0-12-814653-8.", "Barker 2017"),
    "sutton2017": ("sutton-2017-plant-design-and-operations", "SU17", "Sutton 2017",
        "Sutton, I. (2017). *Plant Design and Operations*. 2nd ed. Gulf Professional Publishing. ISBN 978-0-12-812883-1.", "Sutton 2017"),
    "stewartlewis2012": ("stewart-lewis-2012-heat-exchanger-field-manual", "SL12", "Stewart & Lewis 2012",
        "Stewart, M. and Lewis, O. T. (2012). *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*. 1st ed. Gulf Professional Publishing. ISBN 978-0-12-397016-9.", "Stewart & Lewis 2012"),
}
BOOKS["iso31000_2009"] = ("iso-31000-2009", "ISO31000", "ISO 31000:2009",
    "ISO (2009). *ISO 31000:2009 Risk management — Principles and guidelines*. 1st ed., 2009-11-15. Geneva: ISO. (Superseded by ISO 31000:2018.)", "ISO 31000")
BOOKS["dhillon2002"] = ("dhillon-2002-engineering-maintenance", "DH02", "Dhillon 2002",
    "Dhillon, B. S. (2002). *Engineering Maintenance: A Modern Approach*. Boca Raton, FL: CRC Press. ISBN 1-58716-142-7.", "Dhillon 2002")
BOOKS["imr2003"] = ("industrial-machinery-repair-pocket-guide", "IMR", "Smith & Mobley 2003",
    "Smith, R. and Mobley, R. K. (2003). *Industrial Machinery Repair: Best Maintenance Practices Pocket Guide*. Amsterdam: Butterworth-Heinemann (Elsevier Science). ISBN 0-7506-7621-3.", "Smith & Mobley 2003")
BOOKS["pmm4"] = ("bloch-geitner-pmm-vol4", "PM4", "Bloch & Geitner 1997",
    "Bloch, H. P. and Geitner, F. K. (1997). *Practical Machinery Management for Process Plants, Vol. 4: Major Process Equipment Maintenance and Repair*. 2nd ed. Houston, TX: Gulf Publishing. ISBN 0-88415-663-X.", "Bloch & Geitner Vol. 4")
BOOKS["pmm3c"] = ("bloch-geitner-pmm-vol3-3e", "PM3C", "Bloch & Geitner 2005",
    "Bloch, H. P. and Geitner, F. K. (2005). *Practical Machinery Management for Process Plants, Vol. 3: Machinery Component Maintenance and Repair*. 3rd ed. Burlington, MA: Gulf Professional Publishing (Elsevier). ISBN 0-7506-7726-0.", "Bloch & Geitner Vol. 3, 3rd ed.")
BOOKS["pmm3b"] = ("bloch-geitner-pmm-vol3-2e", "PM3B", "Bloch & Geitner 1990",
    "Bloch, H. P. and Geitner, F. K. (1990). *Practical Machinery Management for Process Plants, Vol. 3: Machinery Component Maintenance and Repair*. 2nd ed. Houston, TX: Gulf Publishing (reprinted 1999). ISBN 0-87201-781-8. (Superseded by the 3rd ed., 2005.)", "Bloch & Geitner Vol. 3, 2nd ed.")
BOOKS["lenahan2006"] = ("lenahan-2006-turnaround-shutdown-outage-management", "LE06", "Lenahan 2006",
    "Lenahan, T. (2006). *Turnaround, Shutdown and Outage Management: Effective Planning and Step-by-Step Execution of Planned Maintenance Operations*. Oxford: Butterworth-Heinemann (Elsevier). ISBN 0-7506-6787-7. [CHECK: year; the e-book record gives Dec 2005]", "Lenahan 2006")
BOOKS["levitt2004"] = ("levitt-2004-maintenance-shutdowns-outages", "LV04", "Levitt 2004",
    "Levitt, J. (2004). *Managing Maintenance Shutdowns and Outages*. 1st ed. New York: Industrial Press. ISBN 0-8311-3173-X.", "Levitt 2004")
BOOKS["buinus2015"] = ("buinus-2015-dfm-thesis", "BU15", "Buinus 2015",
    "Buinus, M. (2015). *Design for Maintenance: An Interview Based Survey*. Master thesis (PPU503, 30 credits), School of Innovation, Design and Engineering, Mälardalen University.", "Buinus 2015")
BOOKS["mulder2012"] = ("mulder-2012-design-for-maintenance", "MU12", "Mulder et al. 2012",
    "Mulder, W., Blok, J., Hoekstra, S. and Kokkeler, F. G. M. (2012). *Design for Maintenance: Guidelines to Enhance Maintainability, Reliability and Supportability of Industrial Products*. Enschede: University of Twente. ISBN 978-94-6190-993-0.", "Mulder et al. 2012")
BOOKS["api660_2001"] = ("api-660-2001", "A660", "API 660:2001",
    "API (2001). *API Standard 660, Shell-and-Tube Heat Exchangers for General Refinery Services*. 6th ed., February 2001. Washington, DC: American Petroleum Institute. (Superseded; current: 9th ed., 2015, incl. Addendum 1, 2020.)", "API 660")
BOOKS["api661_2002"] = ("api-661-2002", "A661", "API 661:2002",
    "API (2002). *API Standard 661, Air-Cooled Heat Exchangers for General Refinery Service*. 5th ed., March 2002 (identical with ISO 13706:2000). Washington, DC: American Petroleum Institute. (Superseded; current: 7th ed., 2013, reaffirmed 2024.)", "API 661")
BOOKS["api686_1996"] = ("api-686-1996", "A686", "API RP 686:1996",
    "API (1996). *API Recommended Practice 686 / PIP REIE 686, Recommended Practices for Machinery Installation and Installation Design*. 1st ed., April 1996. Washington, DC: American Petroleum Institute. (Superseded; check current edition.)", "API RP 686")
BOOKS["b1648_2005"] = ("asme-b16-48-2005", "B1648", "ASME B16.48-2005",
    "ASME (2006). *ASME B16.48-2005, Line Blanks*. New York: The American Society of Mechanical Engineers. Issued 16 January 2006. (Superseded; current: ASME B16.48-2025.)", "ASME B16.48")
BOOKS["en13306_2010"] = ("bs-en-13306", "EN13306", "BS EN 13306:2010",
    "BSI (2010). *BS EN 13306:2010, Maintenance — Maintenance terminology*. London: British Standards Institution. ISBN 978 0 580 64184 8. [CHECK: current edition; EN 13306:2017 exists]", "EN 13306")
BOOKS["api510_2001"] = ("api-510-2001", "A510", "API 510:1997 (Add. 3, 2001)",
    "API (1997). *API 510, Pressure Vessel Inspection Code: Maintenance Inspection, Rating, Repair, and Alteration*. 8th ed., June 1997, incl. Addenda 1–3 (1998–2001). Washington, DC: American Petroleum Institute. (Superseded; check current edition.)", "API 510")
BOOKS["api570_2001"] = ("api-570-2001", "A570", "API 570:1998 (Add. 2, 2001)",
    "API (1998). *API 570, Piping Inspection Code: Inspection, Repair, Alteration, and Rerating of In-service Piping Systems*. 2nd ed., October 1998, incl. Addenda 1–2 (2000–2001). Washington, DC: American Petroleum Institute. (Superseded; check current edition.)", "API 570")
BOOKS["api572_2001"] = ("api-572-2001", "A572", "API RP 572:2001",
    "API (2001). *API Recommended Practice 572, Inspection of Pressure Vessels (Towers, Drums, Reactors, Heat Exchangers, and Condensers)*. 2nd ed., February 2001. Washington, DC: American Petroleum Institute. (Superseded; check current edition.)", "API RP 572")
BOOKS["api574_1998"] = ("api-574-1998", "A574", "API RP 574:1998",
    "API (1998). *API Recommended Practice 574, Inspection Practices for Piping System Components*. 2nd ed., June 1998. Washington, DC: American Petroleum Institute. (Superseded; check current edition.)", "API RP 574")
KEY2BOOK = {v[1]: k for k, v in BOOKS.items()}

LEVELS = """**Reference levels**
- **Primary**: the book's author states it as their own: their data, method, rule, recommendation or worked example. Cite the book directly.
- **Secondary**: the book reports another work (study, paper, standard, incident report). Cite as "Original (year), cited in Book (year, locator)", or read the original. The original is given where the book names it.
- **Tertiary**: definitions, general background, overviews, and reference-list entries. Use for orientation or to find further sources, not as evidence for a claim.

**Evidence tag**: `[V] local` = read in the local text of the book and confirmed by the book review method (two independent extractions, compared and settled against the text). For secondary items this verifies only what the book says, not the original source.
**mh**: mechanical handling taxonomy codes (see `citations/README.md` and `LITERATURE.md`).
**Page numbers**: the local saves have none. Every footnote needs the page from the printed or e-book edition: `[CHECK page]`."""

CH_NAMES = {"1": "ch01-design-for-maintenance", "2": "ch02-lifting-matrix", "3": "ch03-transportation-philosophy",
            "4": "ch04-crane-operations", "5": "ch05-lifting-devices", "6": "ch06-model-reviews",
            "7": "ch07-life-cycle", "7.1": "ch07-life-cycle", "8": "ch08-item-types", "9": "ch09-software"}

CH_TITLES = {"1": "Design for maintenance as a philosophy", "2": "The lifting matrix", "3": "Transportation philosophy",
             "4": "Crane operations and preliminary lifting capacity", "5": "Lifting devices, scaffolding and other aids",
             "6": "Model reviews at 30, 60 and 90%", "7": "Life cycle of the mechanical handling study",
             "8": "Practical approach by item type", "9": "Software for mechanical handling work"}  # from README chapter plan

STOP = set("the a an and or of to in for on with is are be by as at from that this it its into than not no can should shall may".split())

def chkey(ch):
    ch = str(ch).strip()
    return ch.zfill(2) if ch.isdigit() else ch.upper()

def citation(book, rec):
    author = BOOKS[book][2]
    sec = rec.get("section", "")
    m = None
    for part in reversed([p.strip() for p in sec.split(">")]):
        m = re.match(r"^(\d+(?:\.\d+)+)\b", part)
        if m:
            break
    loc = f"§{m.group(1)}" if m else (f"Ch. {rec['ch']}" if str(rec["ch"]).isdigit() else
          {"A": "App. A", "B": "Bibliography", "X": "Acronyms", "0": "Introduction"}.get(str(rec["ch"]).upper(), f"Ch. {rec['ch']}"))
    extra = rec.get("locator", "")
    if re.match(r"^(Table|Figure|Fig\.)\s", extra or ""):
        loc += f", {extra}"
    return f"({author}, {loc})"

def words(s):
    return len(re.findall(r"\S+", s or ""))

def notes_pointer(book, our_ch, rec, cache={}):
    folder = CH_NAMES.get(our_ch)
    if not folder:
        return ""
    path = os.path.join(ROOT, "chapters", folder, "notes.md")
    if path not in cache:
        cache[path] = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    txt = cache[path]
    prefix = BOOKS[book][4]
    secs = re.split(r"(?m)^## ", txt)
    sec = next((s for s in secs if s.startswith(prefix)), None)
    if not sec:
        return ""
    head = sec.splitlines()[0].strip()
    kws = {w for w in re.findall(r"[a-z0-9]{4,}", (rec.get("topic", "") + " " + rec.get("text", "")).lower()) if w not in STOP}
    best, score = None, 0
    for b in re.findall(r"(?m)^\s*- (.+)$", sec):
        s = len(kws & set(re.findall(r"[a-z0-9]{4,}", b.lower())))
        if s > score:
            best, score = b, s
    if best and score >= 3:
        snippet = " ".join(re.sub(r"[*_`]", "", best).split()[:10])
        return f"notes.md § \"{head}\" → \"{snippet}…\""
    return f"notes.md § \"{head}\""

def _read(f, bad):
    out = []
    for n, line in enumerate(open(f, encoding="utf-8"), 1):
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError as e:
            bad.append(f"{os.path.relpath(f, ROOT)}:{n}: {e}")
    return out

def sig(r):
    return (chkey(r.get("ch", "0")), " ".join((r.get("text") or "").split())[:120])

def ssig(t):
    return "|".join(t)

# Every master item keeps "src_sig": its signature as ingested from the settled file.
# Later wording edits to "text" (e.g. terminology fixes) then do not re-ingest the original as a new item.

def load():
    data, bad = {}, []
    for book, (folder, key, *_ ) in BOOKS.items():
        master = os.path.join(CIT, f"{key}.jsonl")
        recs = _read(master, bad) if os.path.exists(master) else []
        for r in recs:
            r.setdefault("src_sig", ssig(sig(r)))
        seen = {sig(r) for r in recs} | {tuple(r["src_sig"].split("|", 1)) for r in recs}
        done = os.path.join(CIT, "_settled.txt")  # finished D outputs only, one path per line (relative to references/)
        ok = {l.strip() for l in open(done, encoding="utf-8") if l.strip()} if os.path.exists(done) else set()
        files = [os.path.join(REF, x) for x in sorted(ok) if x.startswith(folder + "/")]
        new = 0
        for f in files:
            for r in _read(f, bad):
                if sig(r) in seen:
                    continue
                seen.add(sig(r))
                r.pop("id_src", None)
                r["src_sig"] = ssig(sig(r))
                recs.append(r)
                new += 1
        data[book] = (master, recs, new)
    return data, bad

def assign_ids(book, recs):
    key = BOOKS[book][1]
    used = defaultdict(int)
    for r in recs:  # keep stable IDs already in house format
        m = re.match(rf"^{key}-([0-9A-Z]+)-(\d{{3,}})$", r.get("id", ""))
        if m:
            used[m.group(1)] = max(used[m.group(1)], int(m.group(2)))
    for r in recs:
        if not re.match(rf"^{key}-([0-9A-Z]+)-(\d{{3,}})$", r.get("id", "")):  # temp IDs like KEY-u01-001 are renumbered
            c = chkey(r.get("ch", "0"))
            used[c] += 1
            r["agent_id"] = r.get("id", "")
            r["id"] = f"{key}-{c}-{used[c]:03d}"
    return recs

def enrich(book, r):
    r["book"] = BOOKS[book][1]
    r["citation"] = citation(book, r)
    r["wc"] = words(r["text"]) if r.get("kind") == "quote" else 0
    sec = r.get("level") == "secondary"
    r["evidence"] = "[V] local" + (" (as reported by the book; original not checked)" if sec else "")
    r.setdefault("rule", "")
    r.setdefault("caveat", "")
    oc = r.get("our_ch") or []
    if isinstance(oc, str):
        oc = [x.strip() for x in oc.split(",") if x.strip()]
    r["our_ch"] = [str(x) for x in oc]
    r["notes_ptr"] = {c: notes_pointer(book, c, r) for c in r["our_ch"]}
    return r

def fmt_item(r, book, ch=None):
    lines = []
    head = f"- **{r['id']}** {r['citation']} · {r.get('kind','')} · {r.get('level','')} · {r['evidence']}"
    if r.get("withdrawn"):
        head = f"- ~~**{r['id']}**~~ **WITHDRAWN** ({r['withdrawn']}) · {r['citation']}"
    lines.append(head)
    txt = r.get("text", "").strip()
    if r.get("kind") == "quote":
        lines.append(f"  > \"{txt}\" ({r['wc']} words) `[CHECK page]`")
    else:
        lines.append(f"  {txt}")
    meta = [f"Section: {r.get('section','')}"]
    if r.get("locator"): meta.append(f"Locator: {r['locator']}")
    if r.get("topic"): meta.append(f"Topic: {r['topic']}")
    meta.append("Our ch.: " + ", ".join(r["our_ch"]) + (f" · Rule {r['rule']}" if r.get("rule") else ""))
    if r.get("mh"): meta.append("mh: " + ", ".join(r["mh"] if isinstance(r["mh"], list) else [r["mh"]]))
    lines.append("  " + " · ".join(meta))
    lines.append(f"  Source: {BOOKS[book][3]}")
    if r.get("orig_source"): lines.append(f"  Original: {r['orig_source']}")
    if r.get("caveat"): lines.append(f"  Caveat: {r['caveat']}")
    if r.get("note"): lines.append(f"  Note: {r['note']}")
    if r.get("review"): lines.append(f"  Review: {r['review']}")
    ptr = r["notes_ptr"].get(ch) if ch else "; ".join(f"Ch. {k}: {v}" for k, v in r["notes_ptr"].items() if v)
    if ptr: lines.append(f"  See: {ptr}")
    return "\n".join(lines)

def main():
    data, bad = load()
    if bad:
        print("JSON errors (lines skipped):", *bad, sep="\n  ")
        sys.exit(1)
    os.makedirs(CIT, exist_ok=True)
    per_ch = defaultdict(list)
    for book, (master, recs, new) in data.items():
        if not recs:
            print(f"{book}: no records yet")
            continue
        recs = [enrich(book, r) for r in assign_ids(book, recs)]
        ids = [r["id"] for r in recs]
        assert len(ids) == len(set(ids)), f"duplicate IDs in {book}"
        with open(master, "w", encoding="utf-8") as fh:
            for r in recs:
                fh.write(json.dumps({k: v for k, v in r.items() if k != "notes_ptr"}, ensure_ascii=False) + "\n")
        folder, key, author, full, _ = BOOKS[book]
        live = [r for r in recs if not r.get("withdrawn")]
        out = [f"# Citation register: {author}", "", f"**Reference:** {full}", "", LEVELS, "",
               f"Items: {len(recs)} ({len(recs) - len(live)} withdrawn). IDs `{key}-<chapter>-<nnn>` are stable, never reused and never deleted. Master data: `{key}.jsonl`. Generated by `citations/_render.py`; do not edit by hand.", ""]
        bych = defaultdict(list)
        for r in recs:
            bych[(chkey(r.get("ch","0")), r.get("ch_title",""))].append(r)
        for (c, t) in sorted(bych):
            out += [f"## Ch. {c.lstrip('0') or '0'} — {t}", ""]
            out += [fmt_item(r, book) for r in bych[(c, t)]]
            out.append("")
        open(os.path.join(CIT, f"{key}.md"), "w", encoding="utf-8").write("\n".join(out))
        for r in live:
            for c in r["our_ch"]:
                if c in CH_NAMES:
                    per_ch[c].append((book, r))
        print(f"{key}: {len(recs)} items ({new} new, {len(recs) - len(live)} withdrawn)")
    for c in sorted(set(CH_NAMES.values())):
        keys = [k for k, v in CH_NAMES.items() if v == c]
        seen, items = set(), []
        for k in keys:
            for b, r in per_ch.get(k, []):
                if r["id"] not in seen:
                    seen.add(r["id"]); items.append((b, r))
        num = keys[0]
        out = [f"# Ch. {num} {CH_TITLES.get(num, '')} — Source extracts", "",
               "Short credited quotes and paraphrases from the literature, with full references (permanent part of the book's apparatus). Generated by `citations/_render.py` from the registers in `citations/<KEY>.jsonl`; do not edit by hand. Gaps in the literature: see `LITERATURE.md`.",
               "", "Sources:", ""]
        out += [f"- {BOOKS[b][3]}" for b in BOOKS]
        out += ["", LEVELS, "", f"Items: {len(items)}.", ""]
        byb = defaultdict(list)
        for b, r in items:
            byb[b].append(r)
        for b in BOOKS:
            if not byb.get(b):
                continue
            out += [f"## {BOOKS[b][2]}", ""]
            bytopic = defaultdict(list)
            for r in byb[b]:
                bytopic[(r.get("topic") or "general").lower()].append(r)
            for t in sorted(bytopic):
                out.append(f"### {t}")
                out.append("")
                out += [fmt_item(r, b, ch=(("7.1" if "7.1" in r["our_ch"] and num == "7" else num))) for r in sorted(bytopic[t], key=lambda x: x["id"])]
                out.append("")
        open(os.path.join(ROOT, "chapters", c, "extracts.md"), "w", encoding="utf-8").write("\n".join(out))
        print(f"{c}/extracts.md: {len(items)} items")

if __name__ == "__main__":
    main()
