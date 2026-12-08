#!/usr/bin/env python3
"""Glossary and abbreviation seed for the back matter, built from the knowledge cards and the drafts.

Run: python3 -I tools/glossary_seed.py      (from the repo root) -> cards/glossary-seed.md

Part 1, Glossary: one line per card, alphabetical: term — one-sentence definition — home chapter and section.
  The definition is the first sentence of the card's Reader card definition, shortened by cutting
  only (no new words, no new claims). Reader cards are drafts until the author approves them, so
  the seed is a draft too. Cards without a definition show [ASK].
Part 2, Abbreviations: every abbreviation used in the drafts (Ch. 1-9), its expansion where a draft
  gives one ("Expansion (ABBR)" or "ABBR (Expansion)"), its first use, and a flag where the first
  use is not expanded.
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cards as C  # noqa: E402

ID = re.compile(r"^<!--.*-->\s*$")


def plain(s):
    s = re.sub(r"\[([^\]]+)\]\([a-z0-9-]+\.md\)", r"\1", s)          # card links -> text
    s = re.sub(r"\*\*|`", "", s)
    return re.sub(r"\s+", " ", s).strip()


def first_sentence(s):
    m = re.match(r"(.+?[.;])(\s|$)", s)
    out = m.group(1) if m else s
    return out.rstrip(";") + ("" if out.endswith(".") else ".")


def glossary():
    kw = json.loads(C.read(os.path.join(C.CARDS, "keywords.json")))
    rows = []
    for g in kw["groups"]:
        for c in g["cards"]:
            s = C.read(os.path.join(C.CARDS, c["slug"] + ".md"))
            rc = s.split("## Reader card", 1)[1].split("<!-- auto:see -->", 1)[0] if "## Reader card" in s else ""
            dpara = next((l for l in rc.split("\n") if re.match(r"^\*\*.+\*\* — ", l)), "")
            body = plain(dpara.split(" — ", 1)[1]) if " — " in dpara else ""
            if not body or "[ASK" in body or "[DRAFT" in body:
                d = "[ASK: definition]"
            else:
                d = first_sentence(body)
            see = re.search(r"\*\*In the book:\*\* (.+)", s)
            secs = [x.strip() for x in see.group(1).split(" · ")] if see and "not yet used" not in see.group(1) else []
            home = c["home"]
            if home.isdigit():
                sec = next((x for x in secs if x.startswith(f"Ch. {home} ")), f"Ch. {home}")
            else:
                sec = "home pending (" + home.split(":", 1)[1].strip() + ")"
            status = "draft" if "[DRAFT for author approval" in rc else ("—" if not rc else "approved?")
            rows.append((c["title"], d, sec, c["slug"], status))
    rows.sort(key=lambda r: r[0].lower())
    return rows


STOP = {"I", "II", "III", "IV", "V", "VI", "OK", "A", "AN", "TBD", "NB", "ASK", "CHECK", "DRAFT", "PASS"}
SMALL = {"of", "and", "the", "for", "in", "to", "a", "an", "on", "&", "with", "by"}
# standard and code designations: conventionally given as designations, an expansion is optional
DESIGNATION = {"ISO", "EN", "BS", "API", "ASME", "ASTM", "ANSI", "IEC", "DNV", "DNV-ST", "BTH", "CEN", "BSI",
               "NORSOK", "EEMUA", "AC", "CFR", "TEMA", "NBIC", "MIL-STD", "AMCP", "IOGP", "IPAF", "DIN", "OSHA"}


# EIC ruling 2026-12-07: product and company names are names, not abbreviations (no entry, no expansion);
# common usage needs no expansion; everything else is expanded at first use in each chapter.
NAMES = {"AVEVA", "E3D", "CRANIMAX", "FARO", "IBM", "SAP", "SCENE", "NET"}
COMMON = {"UK", "US"}


def action(ab):
    if ab in DESIGNATION: return "designation"
    if ab in COMMON: return "common usage, no expansion"
    return "expand at first use"


def trim(words, ab):
    """Shortest tail of the words whose significant initials spell the abbreviation."""
    letters = [c.lower() for c in ab if c.isalpha()]
    best = None
    for k in range(1, min(len(words), len(letters) + 4) + 1):
        tail = words[-k:]
        sig = [w for w in tail if w.lower() not in SMALL and not re.match(r"^[\d.:–-]+$", w)]
        if not sig or sig[0][0].lower() != letters[0]: continue
        ini = "".join(w[0].lower() for w in sig)
        if ini == "".join(letters) or ini.startswith("".join(letters)) or "".join(letters).startswith(ini) and len(ini) >= 2:
            best = tail
            if ini == "".join(letters): break
    if not best:   # e.g. "capital expenditure" for CAPEX: initials appear in order within the abbreviation
        for k in range(1, min(len(words), 5) + 1):
            tail = words[-k:]; sig = [w for w in tail if w.lower() not in SMALL and not re.match(r"^[\d.:–-]+$", w)]
            if len(sig) < 2 or sig[0][0].lower() != letters[0]: continue
            it = iter(letters)
            if all(any(w[0].lower() == c for c in it) for w in sig): best = tail; break
    return " ".join(best) if best else ""


def abbreviations():
    """First use of each abbreviation in chapter order, its expansion if any draft gives one."""
    paras = []
    for p in sorted(glob.glob(os.path.join(ROOT, "chapters", "ch*", "draft.md"))):
        ch = int(os.path.basename(os.path.dirname(p))[2:4]); pid = None; buf = []; refs = False
        for line in C.read(p).split("\n") + [""]:
            if line.startswith("#"):
                refs = bool(re.match(r"^#+\s*(References|Bibliography|Further reading)", line))
            if refs: continue                       # reference lists: designations, no expansions needed
            if ID.match(line):
                m = re.search(r"p:([\w-]+)", line); pid = m.group(1) if m else pid; continue
            if line.strip(): buf.append(line); continue
            if buf:
                joined = re.sub(r"`?\[(CHECK|ASK|DRAFT)(?:[^\[\]]|\[[^\]]*\])*\]`?", "", " ".join(buf))   # internal markers, removed before publication
                paras.append((ch, pid, joined)); buf = []
    text = "\n".join(t for _, _, t in paras)
    # expansions: "Some Long Name (SLN)" and "SLN (Some Long Name)"
    exp = {}
    for m in re.finditer(r"((?:[A-Za-z0-9][\w'’.-]*[ ,/&-]+){1,8}?)\(([A-Z][A-Za-z0-9&/-]*[A-Z0-9]s?)\)", text):
        ab = m.group(2).rstrip("s") if m.group(2).endswith("s") and m.group(2)[:-1].isupper() else m.group(2)
        words = [w.strip(" ,/") for w in m.group(1).strip().split() if w.strip(" ,/")]
        t = trim(words, ab)
        if t and ab not in exp:
            exp[ab] = t
    for m in re.finditer(r"\b([A-Z][A-Z0-9&/-]*[A-Z])s? \(([A-Za-z][a-z][^)]{3,80})\)", text):
        exp.setdefault(m.group(1), m.group(2))
    first, used = {}, {}
    for ch, pid, t in paras:
        for m in re.finditer(r"\b([A-Z][A-Z0-9&-]*[A-Z])s?\b", t):
            used.setdefault(m.group(1), set()).add(ch)
    for ch, pid, t in paras:
        for m in re.finditer(r"\b([A-Z][A-Z0-9&-]*[A-Z])s?\b", t):
            ab = m.group(1)
            if ab in STOP or ab in NAMES or len(ab) < 2 or ab in first: continue
            if re.search(r"\d", ab) and "-" in ab: continue            # identifiers and tags (GUID-…, HWI-P-201A)
            if re.match(r"-\d", t[m.end():m.end() + 2]): continue      # tag prefixes (LZ-3, FV-203)
            if ab in {"FIGURE", "TABLE", "ISBN", "GUID", "NOTE"}: continue
            window = t[max(0, m.start() - 160): m.end() + 120]
            table = re.search(r"\|\s*" + re.escape(ab) + r"\s*\|\s*[A-Za-z]", t)   # "| LTS | Lifting, ... |"
            if table:
                cell = re.search(r"\|\s*" + re.escape(ab) + r"\s*\|\s*([^|]+)\|", t)
                if cell: exp.setdefault(ab, cell.group(1).strip())
            expanded = bool(table) or bool(re.search(r"\(" + re.escape(ab) + r"s?\)", window) or re.search(re.escape(ab) + r"s? \([A-Za-z][a-z]", window))
            first[ab] = (ch, pid, expanded)
    return [(ab, exp.get(ab, ""), *first[ab], sorted(used.get(ab, {first[ab][0]}))) for ab in sorted(first, key=str.lower)]


def main():
    out = ["# Glossary and abbreviation seed", "",
           "Generated by `python3 -I tools/glossary_seed.py` from the knowledge cards (`cards/`) and the drafts; do not edit by hand. "
           "A seed for the back matter (glossary, abbreviations and symbols), for EIC and the author. "
           "Definitions are the first sentence of each card's draft reader definition, cut only, with no new claims; "
           "they are drafts until the author approves the card. `[ASK]` = no definition yet.", ""]
    rows = glossary()
    out += [f"## Glossary ({len(rows)} terms; {sum(1 for r in rows if r[1].startswith('[ASK'))} without a definition yet)", "",
            "Term — definition — home chapter and section (card)", ""]
    for t, d, sec, slug, st in rows:
        out.append(f"- **{t}** — {d} — {sec} ([card]({slug}.md))")
    ab = abbreviations()
    miss = sum(1 for a in ab if not a[4] and action(a[0]) == "expand at first use")
    out += ["", f"## Abbreviations in the drafts ({len(ab)}; {miss} to expand that are not expanded at first use)", "",
            "Abbreviation — expansion as a draft gives it — action — used in — book's first use and whether it is expanded there. "
            "Actions (EIC ruling 2026-12-07): **expand at first use** in each chapter that uses it; **designation** (standards and codes, expansion optional); "
            "**common usage, no expansion**. Product and company names (e.g. AVEVA, E3D, FARO, IBM, SAP) are names, not abbreviations: no entry. "
            "Tags, identifiers, reference lists and [CHECK]/[ASK] markers are left out. GhostWriter applies the actions in each rework unit.", ""]
    for a, e, ch, pid, ok, chs in ab:
        first = f"Ch. {ch} {pid or ''}".strip() + (", expanded" if ok else ", **not expanded**")
        out.append(f"- **{a}** — {e or '_no expansion found_'} — {action(a)} — used in Ch. {', '.join(map(str, chs))} — first use {first}")
    with open(os.path.join(C.CARDS, "glossary-seed.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print(f"cards/glossary-seed.md: {len(rows)} terms, {len(ab)} abbreviations ({sum(1 for a in ab if not a[4] and action(a[0]) == "expand at first use")} to expand that are not expanded at first use)")


if __name__ == "__main__":
    main()
