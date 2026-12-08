#!/usr/bin/env python3
"""Mechanical language and formatting check for a chapter draft (house style, see
.claude/skills/house-style/SKILL.md). Reports findings; never edits the file.

Usage: python3 -I tools/stylecheck.py chapters/ch01-*/draft.md [--all]
  --all   also list word-choice hits that are usually fine in engineering prose
"""
import re, sys, pathlib

# word choice (after the Elsevier/Food Bioscience editor's list, adapted to engineering prose)
WORDS = {
    r"\bin order to\b": "to",
    r"\bby using\b": "using",
    r"\butili[sz](e|ed|es|ing|ation)\b": "use / used",
    r"\bemploy(ed|s|ing)?\b": "use / used",
    r"\bfirstly\b|\bsecondly\b|\bthirdly\b": "first, second, third",
    r"\bin fact\b": "(not needed)",
    r"\bobvious(ly)?\b": "(do not use)",
    r"\binnovative\b|\bnovel\b": "new",
    r"\btill\b": "until",
    r"\bvia\b": "using, through, with",
    r"\blike\b(?= [a-z]+ (and|or)\b)": "such as (if it introduces examples)",
    r"\bcrucial\b": "important",
    r"\bdramatically\b": "(state the size of the change)",
    r"\bimmodest\b": "(a less emotional word)",
    r"\bliteratures\b": "literature",
    r"\bU\.S\.A\.": "USA",
    r"\bexhibit(ed|s)?\b": "show / showed",
    r"\bpossess(ed|es)?\b": "have / had",
    r"\bimpart(ed|s)?\b": "give / gave",
    r"\brevealed\b": "showed",
    r"\bverifies\b": "confirms",
    r"\bdemonstrated\b": "showed / shown",
    r"\benhanced?\b": "increase(d)",
}
# usually acceptable in engineering text; only listed with --all
SOFT = {
    r"\bcritical\b": "important (keep for criticality in the maintenance sense)",
    r"\bkey\b": "important",
    r"\bperform(ed|s|ing)?\b": "do / done / carry out",
    r"\bconduct(ed|s|ing)?\b": "do / carry out",
    r"\brequired?\b": "needed (in many cases)",
    r"\bevaluat(e|ed|es|ing)\b": "measure / assess (if a measurement is meant)",
    r"\bfindings\b": "results",
}
UK_US = [("our", "or", r"\b(colour|behaviour|neighbour\w*|labour|favour\w*|honour)\b", r"\b(color|behavior|neighbor\w*|labor|favor\w*|honor)\b"),
         ("ise", "ize", r"\b\w+(organis|recognis|minimis|maximis|standardis|prioritis|optimis|summaris|realis)\w*\b", r"\b\w*(organiz|recogniz|minimiz|maximiz|standardiz|prioritiz|optimiz|summariz|realiz)\w*\b"),
         ("yse", "yze", r"\banalys(e|ed|es|ing)\b", r"\banalyz(e|ed|es|ing)\b"),
         ("tre", "ter", r"\b(centre|metre|litre|fibre)s?\b", r"\b(center|meter|liter|fiber)s?\b"),
         ("programme", "program", r"\bprogrammes?\b", r"\bprograms?\b")]

def prose(text):
    """Yield (line_no, line) for prose lines: skip ID comments, headings, tables, code."""
    code = False
    for i, l in enumerate(text.splitlines(), 1):
        if l.startswith("```"): code = not code; continue
        if code or l.startswith(("<!--", "#", "|")) or not l.strip(): continue
        yield i, re.sub(r"`[^`]*`", "", l)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args: print(__doc__); sys.exit(1)
    p = pathlib.Path(args[0]); text = p.read_text(encoding="utf-8")
    out = []
    def hit(i, rule, s): out.append(f"{p.name}:{i}: [{rule}] {s}")
    words = dict(WORDS, **(SOFT if "--all" in sys.argv else {}))
    uk = us = 0
    for i, l in prose(text):
        ls = re.sub(r"\b(Ch|Fig|Figs|Eq|No|Vol|pp|p|ed|eds|al|e\.g|i\.e|cf|approx)\.\s", lambda m: m.group(1) + "\u2024 ", l)  # abbreviations do not end sentences
        for s in re.split(r"(?<=[.!?])\s+", ls.lstrip("-*0123456789. ")):
            if re.match(r"\d", s) and not re.match(r"\[\^", s): hit(i, "numeral starts sentence", s[:60])
        for m in re.finditer(r"\b(\w+n't|it's|I'm|we're|they're|that's|there's|can't|won't|let's)\b", l, re.I):
            hit(i, "contraction", m.group(0))
        if re.search(r"\bcan not\b", l, re.I): hit(i, "cannot is one word", "can not")
        for m in re.finditer(r"\b(one|two|three)\s+(mm|cm|m|km|kg|t|kN|bar|in|h|min|°C|%)\b", l):
            hit(i, "number with unit as numeral", m.group(0))
        for m in re.finditer(r"\b(four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred)\b", l, re.I):
            if not re.match(r"[A-Z]", m.group(0)) or l[max(0, m.start() - 2):m.start()].strip() not in ("", "."):
                hit(i, "4 and above as numerals (words only at sentence start)", m.group(0))
        for m in re.finditer(r"\d\s*(mm|cm|m|kg|t|kN|bar|in)\s*(,|and)\s*\d+\s*\1\b", l):
            hit(i, "sequence rule: unit once at the end", m.group(0))
        if re.search(r"\bsuch as\b[^.]*\betc\b", l, re.I): hit(i, "'such as … etc.' is redundant", "such as … etc.")
        if re.match(r"\s*Also\b", l) or re.search(r"[.!?]\s+Also\b", l): hit(i, "do not start a sentence with 'Also'", "Also …")
        for m in re.finditer(r"\brespectively\b(?![.,])", l): hit(i, "'respectively' needs commas", m.group(0))
        for m in re.finditer(r"\w\(|\(\s|\s\)|\)\w", l):
            if not re.search(r"\]\(|\w\(s\)|\w\(\w\)", l[max(0, m.start() - 1):m.end() + 2]): hit(i, "space outside, not inside, parentheses", m.group(0))
        for m in re.finditer(r"\w\s+/\s+\w|\w=\s|\s=\w", l): hit(i, "spacing around / or =", m.group(0))
        for m in re.finditer(r"\btons?\b", l, re.I): hit(i, "use tonne (metric)", m.group(0))
        for pat, rep in words.items():
            for m in re.finditer(pat, l, re.I): hit(i, "word choice", f"{m.group(0)} -> {rep}")
        for name, _, ukp, usp in UK_US:
            uk += len(re.findall(ukp, l, re.I)); us += len(re.findall(usp, l, re.I))
    # footnotes: every marker has a definition and vice versa
    refs = set(re.findall(r"\[\^([^\]\s]+)\](?!:)", text)); defs = set(re.findall(r"^\[\^([^\]\s]+)\]:", text, re.M))
    for f in sorted(refs - defs): out.append(f"{p.name}: [footnote] marker [^{f}] has no text")
    for f in sorted(defs - refs): out.append(f"{p.name}: [footnote] text [^{f}] has no marker")
    for f in re.findall(r"\[(CHECK|ASK)[^\]]*\]", text): out.append(f"{p.name}: [editorial marker left in text] [{f}…]")
    print("\n".join(out) if out else "No mechanical findings.")
    print(f"\nSpelling: {uk} British-form and {us} American-form words" + ("  ← MIXED" if uk and us else ""))

if __name__ == "__main__":
    main()
