# QA report: Ch. 1 Design for maintenance as a philosophy

**Worker:** CQA · **For:** EIC (triage)

---

## 2026-12-07: full draft, review round 3 version (p001–p114)

**Scope:** `chapters/ch01-design-for-maintenance/draft.md`, all paragraphs.
**Checked against:**
- the template, voice and language rules: VOICE.md, and MEMORY:116 for the Ch. 1 section order;
- the Never list (CLAUDE.md:61–66) and MEMORY Terminology;
- the brief, the scope map and the briefs report;
- quotes and paraphrases, against the local source texts in `references/` (Dhillon 1999; Gullo & Dixon 2021);
- house style: `tools/stylecheck.py` and the skill's judgement rules.

**Not repeated:** the stylecheck hits and spelling already logged in notes.md "House style findings" (numerals at :57, :147, :189; "standardization"). I also skip the open items already listed in notes.md "Open items moved out of the draft", unless I add something to them.
**Rule:** the draft is under author review, so nothing has been changed. Locators are paragraph IDs plus `draft.md` line numbers.

**Classes:**
- **BLOCKER**: a rule break, an unsourced claim or a wrong fact.
- **MUST-FIX**: style, terminology or consistency.
- **SUGGESTION**: my view only.

**Counts:** BLOCKER 4 · MUST-FIX 11 · SUGGESTION 8.

**Editor verdicts (EIC, 2026-12-07; full text in ch01 notes.md, "Editor review of CQA's Ch. 1 report"):**
- **Confirmed:** X1, X3, X4, M2, M3–M10.
- **Overruled:**
  - **X2:** "millions" and the unnamed manufacturer are the author's words, from N-0012 in review/review.json.
  - **M1:** Gullo & Dixon's §2.3 heading is "The Difference Between Maintainability and Maintenance Engineering", which matches the draft's pairing.
- **M11:** with the author. Until he decides, passive or detached prose is a SUGGESTION.

**Net counts after the verdicts:** BLOCKER 3 · MUST-FIX 9 (+M11 pending) · SUGGESTION 8.
**Never list:** clean. There is no "lifting plan" (p107 uses "preliminary lifting capacity calculation"), no dead legs, no "3D model review", no mh_navis material and no brand names. The study is not presented as a one-off: p009 and p097 give it a life cycle.

### Source checks (passed)

| Draft | Source | Result |
|-------|--------|--------|
| p038 Dhillon definition | Dhillon 1999 ch01:12 | Verbatim. ✓ |
| p038 "closely tied but very different" (§2.3) | Gullo & Dixon ch02:34, inside §2.3 | ✓ for the location; see M1 for the wording. |
| p113 Gullo §4.1, about 85%, DoD, before the design baseline | Gullo & Dixon ch04:42 | ✓ (Gullo cites it from their ref. [3]). |
| p041 "no substitute for first-hand knowledge … assembled and disassembled" (§1.1) | Gullo & Dixon ch01:16 | ✓ |
| p034 accountability spread, no single function (§1.3) | Gullo & Dixon ch01:83 | ✓ Faithful paraphrase. |
| p060 insufficient modularity requirements (§1.4.6); flow-down to vendors, verifiable (§2.5.7) | Gullo & Dixon ch01:145; ch02:139 | ✓ |
| p045 eight factors (§1.2) | Gullo & Dixon ch01:49–77 | ✓ The names match: "human accessibility" and "structure modularization" are Gullo's full terms. |

### BLOCKER

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| X1 | p113 (:14) | The footnote says 60–70% of life cycle cost is "locked in by the end of preliminary design". Dhillon says "60% to 70% of the **projected** life cycle cost **can sometimes** be locked in by the completion of the preliminary design phase" (Dhillon ch08:14). The footnote drops "sometimes" and "projected", so a hedged statement becomes a firm one. | CLAUDE.md "Source texts" (cited paraphrase must be faithful); VOICE:93 |
| X2 | p029 (:153) | "A well-known manufacturer sold **millions** of a kitchen mixer" is a sales figure with no source. It is not in the brief (ch01:18), in MEMORY:55 or in the notes. "Well-known" also points at the brand that N-0012 removed. | CLAUDE.md "Never invent … figures"; VOICE:93 |
| X3 | p045 (:189) | "Blanchard and colleagues treat maintainability as part of the design from the earliest concept stage" summarises the content of a book nobody has read. REFERENCES:21 marks it [B] (cited via Gullo & Dixon and Dhillon). notes.md tracks only the edition and section, not this content claim. | CLAUDE.md "Never invent technical claims"; research.md: [B] = `[CHECK]` |
| X4 | p045 (:189) | "a problem the general literature barely covers" is an unsourced claim about the literature. RES's own finds partly contradict it: Barker's handling-device table by item (MEMORY:140), Sutton's "minimum dismantling of piping" (notes, Sutton 2017) and NORSOK R-002 Annex B (ch02 brief:55). It needs the author's confirmation, a source, or softer wording once LITERATURE.md exists. | VOICE:93 (author's, cited, or `[CHECK]`) |

### MUST-FIX

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| M1 | p038 (:8) | Gullo §2.3 contrasts **maintainability engineering** with maintenance engineering (ch02:34). The draft sets **maintainability** (the property, from Dhillon) against maintenance engineering and attributes "closely tied but very different" to that pair. The pairing is not Gullo's. | Faithful paraphrase (CLAUDE.md "Source texts") |
| M2 | p114 (:93) | "Dhillon states the same design goal" presents the quote as Dhillon's own. Dhillon gives it in an aircraft accessibility list taken from SAE, *Reliability, Maintainability, and Supportability Guidebook*, G-11, 1990 (Dhillon ch01:64; register item dhillon1999-01-010, `level: secondary`). It should be attributed as SAE G-11 cited in Dhillon, aircraft context. | Attribution (MEMORY:145; scope map H5) |
| M3 | p101 (:275–285) | Takeaways has **11 bullets**; the limit is 6–10. | VOICE:23, :33 |
| M4 | p101 (:275) | The first takeaway ("Maintenance is designed in…") does not restate the output. The output, the principles sheet, is bullet 10. | VOICE:36 |
| M5 | p101 (:276, :284, :285) | Several takeaways use terms they do not define: CAPEX and OPEX (:276), "Mechanical Handling Philosophy" (:284) and "the 90% model review" (:285). | VOICE:34 ("no terms that are not defined in the bullet itself") |
| M6 | :5, :29, :147 | Abbreviations are not defined at first use: CAPEX and OPEX (:5), FEED (:29) and LED (:147). PSV is defined (:17). This is new; it is not in the notes.md house-style log. | house-style SKILL:29, :75 (abbreviations defined once) |
| M7 | :38, :90, :96, :101 vs :117, :189, :222, :238 | "Reinstatement" (Rule 5, p109, p112, Traps :241, Takeaways :281) is used alongside "reinstallation" (p064, p045 "removal and reinstallation of heavy items", p090 step 4, Traps :238). MEMORY:12 fixes the term as "removal and **reinstatement**". If the author means two different things (putting the item back vs restoring what was disturbed), each needs defining once. | VOICE:64 (same term every time); MEMORY:12 |
| M8 | p029 (:153), p035 (:165) | "maintenance crews" and "maintenance crew" are used where MEMORY:14 has "maintenance operatives". This is the drift noted as C7 in the briefs report. | VOICE:55, :64 |
| M9 | p007, p009, p043, p097 | Internal cross-references are mixed: "§7.1" (:45, :252), "Section 1.2" (:48, :183) and "Chapter 2" (passim). VOICE:91 gives the form "see 2.4, the lifting matrix". | VOICE:91; house-style consistency |
| M10 | p012 (:11) | 155 words, over the 80–130 range. | VOICE:74 |
| M11 | Whole chapter | The person rule is not followed. There is one "we" (inside a quote) and one "my" (p012); "you" appears 0 times. The detached third person is used throughout instead ("the design team must be able to state" p051; "The designer is expected to know" p040). There are about 111 passive constructions (`is/are/be … -ed`, rough count). VOICE:51 and :83 say to keep "I", "we" and "you" and not the detached third person; VOICE:63 says active voice. MEMORY:31 (author, 2026-12-07: not conversational, Gullo & Dixon register) may explain the choice. **EIC to decide** whether VOICE:51/:83 still hold or MEMORY:31 overrides them. If MEMORY:31 overrides, VOICE needs updating, because every chapter worker reads those lines. | VOICE:51, :63, :83 vs MEMORY:31 |

### SUGGESTION

- **S1.** p006 (:37) vs p106 heading (:81) vs Checklist (:262): Rule 4 is worded three ways. Figure 1.1 says "next to every item"; the heading and the Checklist say "where a mobile crane is needed … within working radius". One wording would make the sheet and the text match.
- **S2.** p101 (:283) "Isolation is part of the layout" vs Figure 1.1 Rule 9 Owner "Piping, process" (:42): the bullet names a discipline that is not the owner. "Part of the design" would fit the rule.
- **S3.** p099 (:258–269): the Checklist is titled "per item", but its last line ("Rule owners recorded on the principles sheet") is a project-level check.
- **S4.** p065 (:120), p074 (:135): scaffolding appears as the cost of a bad design. Ch. 5 now has a scaffolding sub-chapter (MEMORY:148), so a cross-reference to Ch. 5 could go here once its numbering exists.
- **S5.** p045 (:189) defines the book's scope as "the removal and reinstallation of **heavy** items". The book also covers routine cleaning (Rule 1), valves, instruments and filters (Ch. 8) and access aids (Ch. 5), and MEMORY:18 aims at a complete handbook. The scope sentence is narrower than the book.
- **S6.** Opening (p002–p014) is 691 words, about 2 pages before "Where we end up". VOICE:7 says "A reader who stops after the first page should still know what to produce". The opening and its paragraph order are settled (MEMORY:112, :116), but the "short opening" has grown. This is for the author to weigh, not a fix.
- **S7.** Template mapping: "The rule" (template section 2) appears as an unnumbered block quote at the head of 1.2 (p023); 1.4 and 1.5 have no template equivalent. MEMORY:116 settles the order but not this mapping. It should be recorded once (see briefs report B8/B9 and D8) so other chapters copy it the same way.
- **S8.** These figures and details are Claude's or unattributed and are not yet in the notes "Open items" list:
  - "thousands of euros" (p003 :17);
  - "five-minute roadside task", "a few euros" and "before LED lamps" (p027 :147);
  - "several minutes of work" (p029 :153).
  
  The PSV and crane example itself is the author's (MEMORY:112). These details should be confirmed or added to the open items.

### Stale entries in notes.md (for EIC; notes is the chapter's file)

- notes:15 "Sources used: _None yet._", although the draft cites Dhillon, Gullo & Dixon and Blanchard.
- notes:17–19 still list "§1.1.1 design life", "thirty years" and "**Mondeo** generation/years" as `[CHECK]` items. Mondeo was dropped (N-0012), and §1.1.1 no longer exists.

### Length

`draft.md` has 5,023 words (raw), about 14.4 A5 pages at 350 words per page, before Figure 1.1 and the planned Figure 1.2. The brief target is 12–15 (ch01 brief:4). It is at the top of the range, as CLAUDE.md:59 asks. Adding the author's §1.3.3 story and the From the field boxes would take it over 15.

## 2026-12-07 — Terminology unit / rulings unit 2, draft mtime 21:05:13 (84 IDs, no duplicates)
- p090 step 3: "a structural beam with lifting points above the skid" is correct under the lifting-beam ruling.
- p116 (new): F1 access is designed in. Tower and boom MEWP are separate fallbacks, "not interchangeable (Chapter 5)". This matches the rulings, and "more often than once a year" matches F1.
- Grep: no "up to 25", "20–25", DZ-1, OHSAS, "access aid", "see N.N", mh_navis or dead legs.
**Verdict: PASS (unit).** The Ch. 1 pickup revision stays last in the queue.

## 2026-12-07 — Pickup revision + EIC rulings, draft mtime 21:05:13 (84 IDs, no duplicates)
Read: p002, p005, p007, p009, p012, p024, p027, p029, p034, p035, p041, p043, p045, p097, p101, p112, p113, p114, p115.
- X1 closed: p113 keeps "projected" and "can sometimes" (Dhillon ch08:14).
- X2: overruled by EIC/author ("millions" kept). No finding.
- X3 closed: the Blanchard sentence is cut and the entry dropped from the chapter references.
- X4: "a problem the maintainability literature treats only in passing" is supported by LITERATURE.md §7 (no handling scoring method or removal discipline in the six books; Barker §3.7 has weight cut-offs only). Acceptable, pending the author's confirmation as notes.md records.
- M1: overruled. No finding.
- M2 closed: p114 credits SAE (1990) "cited in Dhillon 1999, Ch. 1", aircraft context, marked as not read.
- M3–M5 closed: p101 has 10 bullets, the output (principles sheet) is first, CAPEX/OPEX are spelled out, and "the last model review of the design, at 90% completion" is defined in the bullet.
- M6 closed: CAPEX/OPEX defined at p002, FEED at p005, LED at p027.
- M7 closed: "reinstatement" throughout; no "reinstallation" left.
- M8 closed: "maintenance operatives" at p029 and p035; no "crew" left.
- M9: withdrawn by EIC. The "§1.2", "§7.1" and "Chapter N" forms agree with the book rule; no "see N.N".
- M10 closed: p012 is 98 words and p115 is new (57 words, the author's 75% estimate with [^1]).
- M11: settled by EIC. No finding.
- p034: the Gullo & Dixon §1.3 hedge is restored ("may be split").
- p041: "there is no substitute for first‐hand knowledge" is verbatim (gullo ch01:16), and "among its most important parts" faithfully softens "The most important parts". OK.
- p112: 127 words; "co-owns" follows the author-confirmed MEMORY entry.
- Laydown zone: no "laydown area" left. Numerals from 4: applied.
- The terminology unit and rulings unit 2 already PASSed (above).
- S1–S8: not applied. They remain suggestions for the author's review, and S8 (unattributed details "thousands of euros", "a few euros", "several minutes") is still open in notes. Fine as long as it is listed for the author.
**Verdict: Ch. 1 CQA PASS.**

Note for EIC: LITERATURE.md:310 (§7 item 5) uses the retired term "scaffolding as a designed access aid". It is EIC's file, not book text, but CARD and GhostWriter read it.

## 2026-12-07 — Seven-phase model unit, draft mtime 21:26:00 (88 IDs, no duplicates; p117–p120 new, in §1.2.5)
- p119 Table 1.1: the phase names and contents agree exactly with MEMORY:240 (author decision "Adopt as the book's model"). The table is titled as the author's practice. LTS and STL are spelled out at first use in p120. OK.
- p120: "handling sits in phases 1, 3 and 5, and in the access of 2 and 6" and "STL mirrors LTS … Rule 5 seen from the handling side" agree with MEMORY:240. 121 words. OK.
- p117: the definition "defined here once and used throughout the book" agrees with MEMORY ("Defined once in Ch. 1 (with Rule 5)"). "Chapters 2, 7 and 9": Ch. 2 p154 and Ch. 9 p056 are in; Ch. 7 is still to come (after the as-built delta). I will check the reference again when Ch. 7 lands.

MUST-FIX:
- **M1 p117, words in the author's mouth:** the paragraph opens in his first person ("the model … that I use in practice"), and the sentences from "Its value lies in making the handling work visible" to the end are GhostWriter's reasoning, not his recorded words (GhostWriter flags this itself). In first person that is not allowed without his confirmation. Mark them `[CHECK: author wording]`, or move them out of the first-person frame ("Broken down into phases, an activity shows…" as the book's statement, after the author confirms).
- **M2 p119, internal inconsistency:** phase 1 counts scaffolding as handling ("Yes: access and devices set up"), but phase 7, which includes "scaffolding removal", is marked "—". Either the author confirms the distinction (removal after the work is not handling), or phase 7 gets "Access" or "Yes: devices and scaffolding removed". Add `[ASK: author: phase 7 handling column]` until he decides; GhostWriter has already put it on the author sheet, but the draft must show it too.

SUGGESTION:
- S1: the model is "defined once" inside §1.2.5 (Rule 5). MEMORY places it "with Rule 5", so this is right, but a reader looking for the definition of LTS/STL from Ch. 2, 7 and 9 lands in the middle of a rule section. Consider a bold lead-in such as **The 7 phases of a maintenance activity.** at p117, so that it can be found.

**Verdict: RETURN** (M1, M2; marker-level fixes).

### Addendum — 21:28:42 (88 IDs)
M1: p117 carries [CHECK: author wording, from "Its value lies"]. M2: Table 1.1 phase 7 carries [ASK: author: phase 7 handling column]. S1: bold lead-in added. **Seven-phase unit PASS.** The p117 reference to Chapter 7 is still to be checked when the Ch. 7 phase part lands.

### Addendum — Ch. 7 phase part
The p117 reference to "Chapters 2, 7 and 9" now holds (Ch. 7 p106, p121 at 21:29:01).

---

## New-direction unit, round 1: 2026-12-08, draft 04:23:38, 103 IDs

ID integrity: p116 is retired; p121–p136 are new. There are no duplicates. About 6,900 words. Criteria: practice-first, plus EIC 2026-12-08 criteria 1–4.

**Counts: 0 BLOCKER, 1 MUST-FIX, 1 SUGGESTION.**

### Verified
- **PSV case (§1.3.3).**
  - 12 removals at years 2–24 ✓.
  - 5,000 € × 12 = 60,000 € ✓.
  - 1.08² − 1 = 0.1664 ✓.
  - (1 − 1.1664⁻¹²) / 0.1664 = 5.06 ✓.
  - PV = 25,300 € ✓.
  - p003 "tens of thousands of euros" agrees ✓.
- **Two-pump skid (§1.6).**
  - Geometry: B at the road end, staging and laydown at the short end; the hook path passes over neither A nor the rack ✓.
  - The spool is lifted by the same crane ✓.
  - The baseplate is bolted, D17 ✓.
  - The vendor-first-design story (p092) is consistent with the layout ✓.
- **Author rulings applied.**
  - About 75% committed LCC as the author's estimate, with the published range in a footnote: MEMORY 2026-12-07, no CHECK needed ✓.
  - The terminology aliases at p125 follow the MEMORY terms table ✓.
- **Sources.**
  - Gullo & Dixon §1.1 "no substitute for first-hand knowledge" (GD21 register) ✓.
  - §1.2 eight design factors ✓.
  - §4.1 85% ✓.
  - Dhillon Ch. 8 60–70% "locked in" ✓.
  - Dhillon Ch. 1 SAE goal, with "the guidebook not read" stated ✓.
  - Each source is cited only for what it says; the digest is cut ✓.
- **Pointers.** §5.4.2.1 (p055) ✓; §5.3.3 (p035) ✓; §6.4.10 (p097) ✓; §7.1.5 (p047) ✓; Chapter 7 life cycle (p126 "never a one-off deliverable") ✓.
- **The Never list.** No PE-201A geometry, SWL, cherry picker, ladder or "lifting plan"; no dead legs ✓.
- **Checklist 1 is a form:** header; Part A C1.1–C1.10 with item grid; Part B C1.11–C1.14; open items; EPC sign-off ✓.
- **Takeaways vs body:** none overstates. The "order of magnitude" in the takeaway matches p002 ✓.
- **Private-names scan** (draft, notes, figures/ch01-*): 0 hits ✓.

### MUST-FIX
- **M1, criterion 4.** Five author markers have no D number or 1.x ask number:
  - p121, designed obstruction removal;
  - p117, author wording from "Its value lies";
  - p119, [ASK] phase 7 handling column;
  - p125, definition of mechanical handling;
  - p126, unit of the study.

  EIC to assign; GhostWriter to tag. (GhostWriter reports p117 as ask 1.1 and p119 as ask 1.2. If so, write "(1.1)" and "(1.2)" in the markers.)

### SUGGESTION
- S1, p038: "Gullo and Dixon stress… (§2.3)". Use the full form "(Gullo & Dixon 2021, §2.3)", as everywhere else.
- On GhostWriter's question about short paragraphs (p034, p041, p045, p060, p073, p111): each holds one idea. Keep them as they are; no merge is needed.

**Verdict: RETURN on M1 only** (tags).

## Round 2: 2026-12-08, draft 04:26:59, 103 IDs (no duplicates)
- M1: p121 D67, p117 (1.1), p119 [ASK] (1.2), p125 D68, p126 D69 ✓. D70 is added to the PSV crane costs ✓.
- S1: p038 "(Gullo & Dixon 2021, §2.3)" ✓.
- No non-author or unnumbered marker remains. Author items: D17, D67, D68, D69, D70, 1.1, 1.2.

**Verdict: PASS (CQA), 2026-12-08, draft 04:26:59, 103 IDs.**

## Author notes N-0016–N-0031 (2026-12-08): pre-review
- Baseline: draft 04:26:59, 103 IDs, 0 duplicates. Snapshots of Ch. 1–10 and figures/*.md saved before GhostWriter's edit.
- GhostWriter is applying the notes. CQA holds the review until GhostWriter sends a timestamped delta.
- Checklist sent to GhostWriter:
  - merge Rules 7 and 8, and widen Rule 9 (N-0028 thread);
  - remap the stale Rule and § references in Ch. 2, 6, 7, 8, 9 and 10, author-asks.md and the figure specs;
  - keep the secondary-citation flag in fn [^2], subject to an EIC ruling;
  - fix the language and the rule reference in p059;
  - keep the life cycle and the Fig. 1.1 callout in p009;
  - "Where We End Up" is a VOICE.md template heading: needs an EIC ruling;
  - keep the IDs when headings are merged.
- EIC rulings, 2026-12-08:
  - (a) Book-wide template change: section 1 is named after the chapter's output and holds the rule, and the template has 8 sections.
  - Every heading needs at least 4 paragraphs, reached by merging, not padding. Tables and figures don't count.
  - Exempt from the minimum: Traps, Back to the drawing board, Checklist, Takeaways, References, and the Ch. 1 §1.1.x rule subsections.
  - (b) "(SAE 1990, cited in Dhillon 1999, Ch. 1)" is enough in the text. The "not read" flag stays in notes.md and the register.
  - MEMORY.md now says Rule 8 (old Rule 9).
- CQA checks at delta:
  - every § and Rule cross-reference against the old→new maps: author-asks, author-voice, back matter, figure captions and Table 9.4 "Filled by";
  - no paragraph ID changed or reused;
  - no merge added content without a marker.
- ID snapshots of all chapters are saved.

## Round: author notes N-0016–N-0031 delta (draft 13:15:00, 90 IDs)
- IDs:
  - 90, no duplicates, kept order preserved.
  - 14 heading IDs retired and none reused. New p137 (> old max p136).
  - 103 − 14 + 1 = 90 ✓. Every retired ID is a heading. No content paragraph was lost.
- Merges: the paragraph diff shows no added transition text. The only new content is p137, marked D76, with a D76 row that holds p137 ✓.
- Markers: all numbered, all rows open, each paragraph ID is in its row ✓.
- Headings per the new template: §1.2 has 8 paragraphs, §1.3 has 7, §1.4 has 5 plus a list. §1.1.x and the exempt sections are not counted ✓.
- Notes applied:
  - N-0016, N-0019–N-0023 and N-0027–N-0031: applied as asked ✓.
  - N-0018 (p009) applied. EPC and DfM are expanded at first use, Figure 1.1 has its callout, and the life-cycle sentence moved to p007 ✓.
  - N-0024 [^2] uses the author's form, per EIC ruling (b) ✓.
  - N-0025 (p059) and N-0026 (p064) applied.
  - Rule 7 (merged) and Rule 8 (access, isolation included) are consistent across the table p006, headings p063/p072, body p064/p069/p137/p074, checklist p129 and Takeaways p101 ✓.
  - Old "Piping is not removed" wording: none left in the drafts.
- Internal § refs: 14 checked against the map. p009 loses "§1.2" by the author's rewrite ✓.

**M1 (MUST-FIX), p059:**
- The opening "It is important to underline Rule 5…" is the throat-clearing opening that VOICE.md l.93 bans.
- Keep the author's point and state it directly, e.g. "Rule 5 matters most for skids and packages, because they are often treated as a single piece of equipment."
- "simply" in "is simply too heavy" is filler.

**S1, p059:** "Yet a skid should be considered a grouping…" sits between "installed once" and "Construction conditions do not exist during operation", so "Construction conditions" loses its referent. Suggested order: installed once → construction conditions don't exist in operation → too heavy and too connected → a skid is a grouping of maintainable and non-maintainable items → therefore each maintainable item comes out on its own.

**S2, p009 "should follow" and p059 "should be considered":** VOICE.md l.54 asks for firm lines with no hedging. "must follow" and "is a grouping" would be firmer. This is the author's wording, so it is his call.

**S3, p024:** "The last 3 apply to skids, piping and access, and become concrete as the piping design and the vendor drawings develop." The access points of Rule 8 (drains, vents, instruments, platforms) are also set in the layout. Consider "skids, piping and access to maintenance points".

**For EIC:** VOICE.md l.54 still gives "Piping does not get removed." as its model of a firm line. That now contradicts the author's Rule 7 (N-0026) and needs a new example.
- p090 is 300 words and long; that predates this delta. p038 is 133 words.

**Verdict: RETURN on M1** (one sentence). Everything else passes.
- M1 re-check (draft 13:19:38, 90 IDs, 0 duplicates):
  - Only p059 changed (delta re-run against the snapshot).
  - The opening is now "Rule 5 matters most for skids and packages, because they are often considered to be a single piece of equipment." "simply" is cut.
  - EIC's ruling text said "treated"; "considered" is the author's own word, so this is acceptable.
  - S1–S3 are left to the author (GhostWriter: his text is under review). EIC changed VOICE.md l.54 ✓.
  - Private-names scan: 0 hits.
- **PASS (CQA).** Handed to EIC for line sign-off.
- **EIC sign-off, 2026-12-08: Ch. 1 SIGNED OFF (CQA + EIC).** S1–S3 go to the author.
- Open for the central remap: p035 → §5.3.3. Check it against the Ch. 5 old→new map.
- Remapped refs in Ch. 1 (13:21:44, 90 IDs) verified; p035 → §5.2 ✓. Sign-off stands.
- BookCritique round 3, EIC rulings: fix p090 steps 2 and 7; add "(§1.3)" pointers at p007 and p117; check p045 against the DH99 register; M3 → D77, M5 → D78, M4 → row 1.2. **Ch. 1 sign-off suspended until CQA PASS.** Baseline ch01-pre-r3 saved.
- Round-3 delta (draft 13:28:15, 90 IDs, 0 duplicates, order unchanged):
  - Only p002, p007, p117, p120, p045, p090 and p103 changed ✓.
  - p090 step 2 adds only the motor's electrical isolation and disconnection, which is within Table 1.1 phase 2 ✓. Step 7 reads "Pump A stays in service while pump B is removed" ✓.
  - The (§1.3) pointers in p007 and p117 resolve ✓.
  - p045 (117 words): the quote matches DH99-05-034 verbatim (case only). orig_source is AMCP 706-134 (1972) ✓, with a secondary "cited in" form per EIC ruling (b). The reference entry is added in alphabetical order ✓. The new claim is consistent with the register.
  - D77 (p120) and D78 (p002) rows are open and hold their paragraph IDs ✓. Row 1.2 has the context ✓. Row 1.11 is closed because its text was removed ✓.
  - S1: the in-text key "AMCP 706-134 1972" is hard to read. Consider "(AMCP 706-134, 1972, cited in Dhillon 1999, Ch. 5)", or keep it as is for consistency with the "API 2001" keys.
  - **PASS.** Back to EIC for re-sign-off.
- Nit (13:29:18, 90 IDs): p045 key is now '(AMCP 706-134, 1972, cited in Dhillon 1999, Ch. 5)'. No other paragraph changed beyond the round-3 set, and no other comma-less document-number key exists book-wide. **PASS stands.**
- **EIC re-sign-off, 2026-12-08: Ch. 1 SIGNED OFF (CQA + EIC)** with the round-3 fixes and the p045 key fix.
