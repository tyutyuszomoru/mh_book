# CQA report: Ch. 4 Crane Operations

## 2026-12-07: pre-check (draft.md 20:30:12), sent to GhostWriter by message

The arithmetic was all correct. The findings were sent to GhostWriter before the resend:
- repeats beyond the owner list (p056, p072, p104, p060, p096, p097, p047);
- copying at p054, p165, p058, p166, p068, p084, p096, p104, p115 and p168 (p168 also had a locator error);
- borderline copying at p020, p028, p037, p046, p051 (dropped "may be") and p059;
- hedges in Table 4.4, rows 1, 3 and 8;
- references for NORSOK R-003 and Liebherr;
- BLOCKER: the 10% crane margin (MEMORY:204).

## 2026-12-07: resend (draft.md and notes.md 20:38:11)

**Closed:**
- **Margin.** 10% is replaced by 15%, captioned as "an arbitrary value chosen for illustration; the project sets its own margin and its basis" (Table 4.1 note). This is the author's option 1 (MEMORY:208). "10%" no longer occurs anywhere.
  - Recomputed: 13.5→15.53, 1.7→1.96, 0.4→0.46, 7.2→8.28, 11.5→13.23 t. All correct.
  - Every crane selection in Table 4.8 still holds against Table 4.7: L1 60 t 13.0 < 15.53; L4 P2 100 t 6.5 < 8.28; L4 P3 60 t 6.0 < 8.28; L4 P1 100 t 8.5 ≥ 8.28.
  - L5 200 t at 28 m: 14.5 ≥ 13.23, 79%.
  - p149: 8.5 / 1.15 − 7.2 = 0.19, so "about 0.2 t" is correct.
- **Back-references** are in place (p025, p046, p047, p049, p060, p072, p083, p104, p165).
- **Copying rewordings that now pass:** p058, p068 (now a quote), p084, p096, p104 (borderline, see S1), p115 and p168. The p168 locator is split: §7.2 for CN1, §7.3.5 for feedback. Verified.
- **p051:** "may be required" is restored.
- **Table 4.4:** rows 1, 3 and 8 are corrected.
- **Terms:**
  - "turnaround" is gone.
  - All 22 uses of "lifting plan" are boundary uses (Step 1, Table 4.3, flags, Trap, Takeaway); the output is always the preliminary lifting capacity calculation.
  - No "removable part", "access aid" or mh_navis.
- **IDs:** 168, all unique.

### BLOCKER
- **B1 — copying still present (GhostWriter's own scan lists most of these, for the next round):**
  - p025 Sutton "build a unit without lifting heavy items…" (17 words).
  - p037 "load exceeds 80% of the crane or rigging capacity".
  - p054 Sutton "block pattern with adequate roadways giving access to all critical equipment items".
  - p056 Sutton "elevation of the bottom of overhead piping above grade".
  - p103 Kovacevic "ability to add parallel activities with additional manpower".
  - **Not in GhostWriter's list:**
    - p054, second half: Barker §5.2 "on either side of pipe racks … served by auxiliary roads for maintenance and access". The source is "located on either side of pipe racks, and are serviced by auxiliary roads for maintenance and access". Unquoted near-verbatim.
    - p166: Sutton "leaves room for maintenance and protects the building if the line falls while it is still live". The source is "provides space for maintenance and will protect the building were the line to fall while still energized". This is a close paraphrase of the whole sentence structure: quote it, or recast it.
  - p168: the three-item list "military avionics, ground-based systems and shipboard electronics" is a list of nouns with no alternative wording. CQA accepts it as is, or with quote marks.

### MUST-FIX
- **M1 — "laydown areas" at :85 (p025)** is outside quotes. This is the same item as the p025 copy fix: either quote Sutton exactly or use "laydown zones".
- **M2 — NORSOK R-003 at p136.** It is stated as fact ("sets out a material handling plan…"), but research has it as [S] only. Put a `[CHECK]` in the text, not only in the reference list.
- **M3 — paragraphs over 130 words:** p012 (133), p019 (135), p031 (138), p072 (135), p073 (137), p150 (133).
  - Notes :199 accepts "about 135". p031 and p073 go beyond that and split cleanly. p073 splits after "…boom angle and radius."
  - Split the others too, or state why the length is needed.
- **M4 — p097 (Kahneman anchoring) and p096 (McLeod "expert").** The owner was given as Ch. 2, but Ch. 2 tells neither story; it has only the Kahneman–Klein conditions at ch02 p074. This is open for EIC: either Ch. 4 owns them, or Ch. 2 takes them at pickup. CQA does not fail the chapter on this item.

### SUGGESTION
- S1: p104 "short-term and transient … exist only under certain conditions" follows McLeod ch12 closely. Put "short-term and transient" in quote marks.
- S2: p081 "I take both from the Liebherr crane catalogues" is the author's practice (MEMORY) and the only "I" in the chapter. It is fine as his position.

### Open items: `[CHECK]` on the Liebherr catalogue date and the NORSOK R-003 title, edition and year; the margin `[ASK]` is now closed by MEMORY:208.

### Verdict: **Ch. 4 RETURN (CQA)** for B1 and M1–M3, with M4 open for EIC. All arithmetic and all margin values PASS.

**Addendum (EIC, 2026-12-07):** M4 is closed. Per MEMORY ("Owning chapters, fourth item"), Ch. 4 owns McLeod's "expert" story and the Kahneman anchoring. Ch. 2 owns only the Kahneman–Klein conditions (ch02 p074).
- The definition of "expert" is pending with the author (MEMORY, Proposed). When it is approved, it goes in at §2.4.6, and p096 refers back to it.
- Until then, CQA flags any use of "expert" as a job title in the book's own voice; quotes are exempt.

## 2026-12-07: round 2 (draft.md 20:42:24)

**Closed:**
- B1: p025, p037, p054 (both halves), p056, p103 and p166 are reworded. Each is a real paraphrase now, with no run left near-verbatim. p168 (a noun list) was accepted earlier.
- M1: there is no "laydown area" outside quotes.
- M2: R-003 is now "is reported to" plus a `[CHECK]` (p145).
- M3: no running-text paragraph is over 130 words. There are 173 IDs, all unique; new IDs run to p173.
- M4: closed by EIC (Ch. 4 owns p096 and p097).
- Also checked: no "10%", "turnaround" or "removable part" anywhere.

**New:**
- **R2-1 (MUST-FIX, EIC's rule on "expert" until the definition is approved):** "experts" is used as a job title in the book's own voice in two places:
  - the bold lead at :339, "Weights and experts";
  - the Takeaway at :611, "scored … by several experts".
  - Use "the panel" or "several panel members" instead.
  - "expert judgement" (:112) is not a title and is fine.
- **S1:** p056 "4.0 m where cranes need access and 4.0 m where trucks do" is correct (Sutton gives 4.0 m for each), but reads oddly. Better: "4.0 m for both crane and truck access".

**Verdict: Ch. 4 PASS (CQA), subject to R2-1** (a two-word change, which I will check by grep). EIC's line-by-line review is next.

**R2-1 re-check (draft.md 20:43:36):** closed. Every "expert" left in the text is fine:
- :112 "expert judgement" is not a job title;
- :342 is McLeod's quoted "expert";
- :345 "expert intuition" is the Kahneman–Klein term.
S1 is also applied (p056).

**Ch. 4 PASS (CQA).** It goes to EIC for line-by-line review.

**Terminology unit (2026-12-07):** no change. draft.md is still at 20:43:36, the version that passed. All four "lifting beam" uses (:163, :547, :578, :608) are rigging below the hook, which matches the spreader-only meaning. There are no ladder, W1, ISO 11228, drop-zone or philosophy-owner statements. **The Ch. 4 PASS stands.**

## 2026-12-07 — EIC fix recheck (extractor 4.0 → 5.0 t; uncited references), draft mtime 21:05:16

Scope: arithmetic only, as EIC asked, plus the removal of the two references.

Recomputed independently (hook × 1.15, rounded up to 0.01 t; utilisation = hook ÷ chart capacity, Table 4.7):

| Lift | Hook | Required | Chart | Utilisation | In draft |
|---|---|---|---|---|---|
| L1 at P1 (100 t, 12 m) | 9.0 + 0.5 + 5.0 = 14.5 t | 16.68 t | 24.0 t | 60.4% → 60% | Table 4.1 :22, Table 4.6 :437, Table 4.8 :474: all match |
| L1 at P2 (60 t, 8 m) | 14.5 t | 16.68 t | 22.0 t | 65.9% → 66% | Table 4.8: matches. 60 t at 12 m = 13.0 t < 16.68, "too low" holds |
| L5 after move (100 t, 12 m) | 7.0 + 0.5 + 5.0 = 12.5 t | 14.38 t | 24.0 t | 52.1% → 52% | Table 4.1 :26, Table 4.6 :441, p147: all match |
| L5 before move (200 t, 28 m) | 12.5 t | 14.38 t | 14.5 t | 86.2% → 86% | p145: matches; 14.38 ≤ 14.5, spare 0.12 t; 100 t at 28 m = 6.5 t too low |

- p127 "L1 the heaviest hook load": 14.5 > 12.5 > 7.2 t. Holds.
- L4 and p149 (8.5 / 1.15 − 7.2 = 0.19 t, "about 0.2 t"): unaffected.
- Crane selections, Table 4.9 and p143 weighted totals (1.50 / 3.70, difference 2.20): unaffected.
- No old values left: 15.53, 13.23, 13.5 t, 4.0 t, 56%, 61%, 48%, 79% are gone. The remaining "11.5" values are chart capacities.
- Footnote [^4] (p174): "5,000 to 13,500 kg (Peinemann n.d.-a)" agrees with the Ch. 5 key and the reference entry at :630.
- References: Dhillon (1996) and Nertney & Bullock (1976) are removed. Dhillon (1999) stays, cited at :100.

**Verdict: PASS.**

**MUST-FIX before EIC's planned p145 clause goes in.** EIC proposed the wording "the required capacity is 0.12 t short of the chart limit". That is wrong: 14.38 t ≤ 14.5 t, so the lift is **within** the chart by 0.12 t, not short of it. Correct wording: "the required capacity clears the chart capacity by only 0.12 t". The other half of the clause, 86% above Sutton's 80% condition for a lift plan, is correct. "Lift plan" is a boundary use, so it is allowed; it must not be called the chapter's own output.

SUGGESTION: Ch. 4 cites only Peinemann n.d.-a. A lone "-a" suffix in this chapter's list is acceptable as the shared book key. Keep it if the book has one merged reference list; drop the suffix if each chapter has its own list.

### Addendum — p145 clause, mtime 21:06:39 (174 IDs, p145 the only change)

Clause: "At 86% it would also exceed the 80% trigger (§4.4.1) and need a lifting plan at every shutdown, with only 0.12 t between the required 14.38 t and the chart's 14.5 t."
- Arithmetic is right: 14.5 − 14.38 = 0.12 t, and the clause correctly treats the lift as inside the chart. My earlier MUST-FIX on "short of" is closed.
- "would … need" keeps the conditional, so no hedge is dropped. "Lifting plan" here is a boundary use, which is allowed.
- 127 words, within the limit.
- MUST-FIX (attribution): write "Sutton's 80% trigger (§4.4.1)", not "the 80% trigger". Footnote [^2] (:142) says that the threshold is Sutton's and that each project sets its own. p278 already says "as in Sutton's 80% (§4.4.1)". Without the name, the clause reads as the book's rule.

**Verdict: PASS once the one-word fix is made.** No re-review is needed beyond a grep.

### Addendum — 21:07:09
:521 now reads "exceed Sutton's 80% trigger (§4.4.1)", 127 words. **Ch. 4 PASS. Nothing is open.** CQA and EIC have both signed off. The chapter waits for the RES new-book batches, like every other chapter.

### Addendum — R-003 edition, 21:07:34 (174 IDs)
:145 and :635 now give R-003:2017+AC:2018, in line with the RES fact check [V]. The content claim keeps its [CHECK], which is correct: RES could not verify the content. **PASS.**
SUGGESTION: RES verified the title as "Safe use of lifting equipment" [V], so the [CHECK: title] at :635 can close with the title written out. RES also reports a corrigendum AC:2019; ask EIC whether to cite "+AC:2019" as well.

### Unit — p003 opening sentence (EIC), mtime 21:19:44 (174 IDs)
"The lifting matrix of Chapter 2, which sets the handling mitigation for each removable equipment part, assigns some parts to mobile cranes: handling classes D and E." This agrees with the Ch. 2 risk reading (p152: "the handling class is its mitigation"). The classes are correct, and the boundary sentence "It is not a lifting plan" is unchanged. **PASS.**

## 2026-12-07 — New-direction (practice-first) unit — draft.md 23:16:44, 223 IDs

Baseline: 21:19:44, 174 IDs. Read in full. Checked against all prior rules, critique items 3a/3b/3c, VOICE.md "Equations and worked numbers" and "Checklists as forms", the practice-first criteria, and EIC's MUST-FIX (included below as EIC-M1).

**Verified correct (all recomputed)**
- Table 4.6 and Table 4.1 hook loads and required capacities: 15.5/17.83, 2.7/3.11, 1.4/1.61, 8.2/9.43, 13.5/15.53 t. Table 4.1 utilisations: 34/6/6/44/29%.
- Table 4.8, all nine rows: 65, 21, 23, 44, 70, 12, 16, 57, 71%. Every "too low" comparison holds.
- p135: 8.28 t against 8.5 t, 0.22 t spare.
- p207–p209:
  - R = 17.98 m;
  - h_hook = 41.3 m;
  - L_b ≥ 44.59 m → 46 m;
  - θ = 66.96°;
  - obstruction 18.5 m ≥ 8.0 m.
  - figures/ch04-2.md tip height: 2.0 + 46 sin 67° = 44.3 m.
- p211: ΔW 7.89 t and 1.80 t. p214: 0.288 m², 2,083 kN/m² (10.4×), A_req 3.0 m², 150 kN/m².
- Table 4.9: the weights sum to 1.00; totals 2.00 / 2.75 / 3.10; the p143 differences are 0.50 + 0.25 and 0.50 + 0.60.
- p145/p147/p149: L5 at 28 m needs 15.53 t against 14.5 t (beyond the chart); 29% after the move; with L4 at 20 m or less, the 100 t class covers the set (L1 65%, L5 56%).
- p196: 1/1.15 = 87%, so the 80–87% band is still flagged. Critique 3a closed. 3b is closed by Eq. 4.9; 3c is closed subject to EIC-M1.
- Sources:
  - OSHA 1910.180(a)(26) "including the weight of load-attaching equipment (such as load blocks…)" [V] (research.md :399);
  - L113 guidance 215, ACOP 230–232 and 237, guidance 234; Directive 2009/104/EC Annex II 3.2.1, 3.2.3, 3.2.5; R-005:2024; ASME P30.1-2024; IOGP 376 v2.00; API Spec 2C 8th ed.; EN 13852-1:2025;
  - Liebherr UpLoad 02/2022; the Peinemann 5,000–13,500 kg range. All match research.md.
- Ch. 1 cross-reference: the 80 kg PSV and the 110 t crane match ch01:20.
- "Lifting plan" is used only for the other document; the output is always the preliminary lifting capacity calculation. "Frequent" is not used loosely. No dead legs.
- The author's practice cases (p164, p223, p176, p047, p182, p084, p203, p216) carry [CHECK: author] (EIC: D31 on author-asks).
- Checklist 4 is a form: header; C4.1–C4.15 with Y/N/NA, Evidence and Remark; per-lift grid C4.16–C4.24; open items; sign-off.
- No empty anecdote slots. No paragraph over 130 words (only the References block).
- Private-names scan (both lists) on draft, notes and figures/ch04-*: clean.

**BLOCKER**: none.

**MUST-FIX**
- EIC-M1 (EIC) p127, Table 4.1, Table 4.8, p204/p211, p147, p149 — the hook block mass must be a property of the crane class. The 1.0 t block is stated as a 100 t class value (p127), yet it is used in every 200 t class line, and p127 itself says "a larger crane usually carries a heavier block". Make the block per class: 100 t class 1.0 t; 200 t class an illustrative value with [CHECK: author]. CQA adds: the 60 t class rows (Table 4.8, P2) also carry the 100 t block. Either give the 60 t class its own block, or state that 1.0 t is kept there on the safe side. Add the method sentence that the hook load is final only once the class is chosen, so the check iterates once. Recompute the 200 t lines (Table 4.1, the L1/L4/L5 rows of Table 4.8, p204–p205, p211, p147, p149) and recheck that p152 (the trap: "the hook block alone moved L4 into the next crane class") still holds. It will, because the move is decided at the 100 t class.
- M1 p060 (:235) — source scope. EN 13852-3:2021 covers *light* offshore cranes (maximum rated capacity 15 t; research.md :323). Its 3.13 defines a load chart, and the on-board/off-board split is shown in its Fig. 1 (research.md :344). As written, it is cited for offshore cranes in general. Write "…from lifts to and from a vessel, as EN 13852-3:2021 shows for light offshore cranes (3.13, Fig. 1)".
- M2 p114 (:486) — Ch. 2 now owns the life-cycle cost method (Eq. 2.1–2.3, §2.4.6, worked in §2.5.4). p114 sets out the life cycle cost comparison again from Gullo & Dixon and Barringer & Weber. Point to Eq. 2.2 and §2.5.4 for the comparison, and keep the G&D citation only for what Ch. 2 lacks: the do-nothing baseline, the sensitivity test and, in p115, downtime.
- M3 p193 (:335) — "as my studies do for stack sections and flare tips" is a practice claim from the author's practice documents without the marker that every other practice case in this unit carries. Add `[CHECK: author, project case]`.
- M4 References (:797–814) — not in alphabetical order. Liebherr (2022) comes after Peinemann, and LOLER and OSHA come after Sutton. Sort them: Liebherr (catalogues), Liebherr (2022), Lifting Operations… (LOLER), McLeod, OSHA, Peinemann, Raheja…

**SUGGESTION**
- S1 p096 (:432), p097 (:435), p098 (:438) — residual digest sentences ("McLeod warns…", "McLeod reports Kahneman's finding…", "The same is said of…"). Each paragraph opens with the author's point, so this is not a MUST-FIX. Turning them into end-of-sentence citations would finish the cut.
- S2 Checklist C4.5 and C4.6 — C4.6 (no lift path over live plant) is one of the criteria of C4.5. Keep C4.6 as the named case, but word C4.5 "all other handling safety criteria", so that one condition is not ticked twice.
- S3 p226 — IOGP Report 376 is listed with "version 2.00" but no date. Add "(published 2006, last reviewed 2022)" as research.md :266 has it.

**Per-section verdicts**
- Opener: PASS
- §4.1: RETURN (EIC-M1, Table 4.1)
- §4.2: PASS
- §4.3: PASS
- §4.4: RETURN (M1, M2, M3)
- §4.5: RETURN (EIC-M1)
- §4.6, §4.7, §4.8: PASS
- §4.9: PASS
- References: RETURN (M4)

**Counts:** 0 BLOCKER, 5 MUST-FIX (EIC-M1 included), 3 SUGGESTION. **Unit: RETURN.**

### Round 2 — draft.md 23:22:46, 224 IDs (new p230)

- **EIC-M1: closed.** The block is a class property: 100 t class 1.0 t, 200 t class 1.6 t, illustrative, [CHECK: author]; the 60 t rows keep 1.0 t on the safe side (p127). The iteration sentence is at p228. All recomputed by CQA:
  - Table 4.1: L1 16.1 / 18.52 / 35%; L2 3.3 / 3.80 / 7%; L3 2.0 / 2.30 / 8%; L4 8.8 / 10.12 / 48% (47.6); L5 14.1 / 16.22 / 31% (30.7). All correct.
  - Table 4.8: L4 P1 48%. **L4 P2 61% is on the 200 t class with the 1.6 t block:** 8.8 / 14.5 = 60.7%, and 10.12 ≤ 14.5 t. This answers GhostWriter's question. The other rows are on the 60/100 t class with the 1.0 t block, as the caption says.
  - p211 ΔW = 18.5/1.15 − 8.8 = 7.29 t ✓; p212 "more than 7 t" ✓; p145 16.22 > 14.5 t ✓; p147 31%, and the 100 t alternative 15.53 ≤ 24.0 ✓; p149 48%, 7.29 t, 71% ✓.
  - p135 0.22 t ✓. The p152 trap still holds (the move from the 100 to the 200 t class is decided with the 100 t block).
  - Residual old values (17.83, 15.53, 65%, 70%) appear only in the 100 t/60 t block rows, where they are correct. No 44%, 7.89 or "almost 8" is left in the draft or the figures.
- M1 p060/p230: closed. M2 p114: closed. It points to Ch. 2 §2.5.4 and Eq. 2.1–2.3, and Gullo & Dixon is kept for the baseline, sensitivity and downtime. Barringer & Weber is removed from the text and the References. M3 p193: closed. M4: closed (References in alphabetical order; Liebherr (2022) before "Liebherr." n.d. is acceptable).
- S1 p096–p098: done; all are end citations now. S2 C4.5 "All other handling safety criteria": done. S3: done.
- Private-names scan: clean.

**All sections PASS. Unit: CQA PASS, new-direction unit, 23:22:46, 224 IDs.** Open for the author: hook block masses, chart convention, the one-boom simplification, the offshore chart line, Eq. 4.2–4.9 author formulas, the D31 practice cases, and "legally binding".

### Round 3 — EIC line-by-line delta — draft.md 23:25:04, 224 IDs
- EIC-M1 p117: closed. "in the as-built review (Chapter 6, §6.4.10)".
- EIC-S1: closed. C4.5 is the live-plant check, and C4.6 is "All other handling safety criteria…". Grep shows no other in-chapter reference to C4.5 or C4.6 by number.

**All sections PASS. Unit: CQA PASS, 23:25:04, 224 IDs.**

### Round 4 — Takeaway delta — draft.md 23:45:18, 224 IDs
- p161 Takeaway 9: "…the larger crane serves both, where it can reach both sets of lifts", with the condition of p102/p203 restored. **CQA PASS, 23:45:18, 224 IDs.**

## Reopen, round 1 (2026-12-08, draft 04:29:16, 220 IDs, 0 duplicates)

Diff against the backup ch04-pre-reopen.md:
- retired: p057, p098, p099, p183, p191, p194, p201;
- new: p231, p232, p233;
- 68 paragraphs changed. All changed and new paragraphs are read, along with the tables and forms.

**Numbers recomputed independently, all ✓:**
- Table 4.6 hook loads and capacities with the 100 t block (15.2/17.48 … 13.2/15.18).
- The 200 t block values: 16.1/18.52, 3.3/3.80, 2.0/2.30, 8.8/10.12, 14.1/16.22.
- The 60 t block values: 17.25, 2.53, 1.04, 8.86.
- Table 4.1 utilisations: 29, 6, 8, 38, 29%.
- Every boom needed in Table 4.8, per class allowance, with R taken as the actual radius and h_0 = 2.0 m:
  - 13.8, 10.7, 44.9, 28.4, 11.2, 9.1, 43.4, 31.6 and 25.1 m;
  - the boom read and the chart value in each row;
  - the utilisations 61, 16, 20, 38, 75, 11, 15, 49 and 72%.
  - L4 at P2 on the 100 t class: 31.34 m > 31 m, so the 49 m boom gives 5.5 t ✓.
- L3 geometry: R = 17.98 ≈ 18.0; h_hook = 41.3; L_b 45.97 → 49; θ 68.4°; 19.7 m ≥ 8.0 m. Figure 4.2 spec: 47.6 m reached ✓.
- p135: 7.2 × 1.15 = 8.28 > 8.0 ✓.
- p145: L5 before the move is 16.22 ≤ 18.0, 78%, ΔW 1.55 ✓.
- p147: 48.0 and 21.0 ✓.
- ΔW for L4: 11.20 and 1.67 ✓.
- 87% band ✓.
- Table 4.9 scores: 2.00, 2.75, 3.10 ✓. The p143 differences 0.50/0.25 and 0.50/0.60 ✓.
- p149: at 20 m or less, a 100 t class crane serves the whole set (L3 7.5 t, L5 21.0 t) ✓.
- Float: 0.288 m², more than 10 × q_allow; A_req 3.0 m² < 4.0 m² ✓.
- Table 4.7 is monotonic in radius and in boom ✓.

**Other checks:**
- Sutton's trigger list (p231) matches SU17-08-023/024, and footnote 2 frames it as one published set ✓.
- "Lifting plan" is used only for the other document. No "turnaround".
- The private-names scan is clean (draft, notes, figures/ch04*, qa/).
- No paragraph over 130 words; p163 is the reference list.
- Every reference entry is cited.
- §2.5.5 and §7.3.5 are Gullo & Dixon locators, not book cross-references ✓.
- Every book § target exists.

### MUST-FIX
- **M1, p135: a wrong statement.** "From P2, a 60 t class crane on its shortest boom covers the exchanger front and the column". L3 (the column) needs the 45 m boom (Table 4.8: 43.4 m / 45 m). Write: "covers the exchanger front on its shortest boom and the column on its 45 m boom".
- **M2, criterion 3 (MEMORY.md 2026-12-08: textbook relations never carry `[CHECK: author, formula]`).** These three carry it:
  - p186, Eq. 4.3: Pythagoras on the boom triangle;
  - p188, Eq. 4.4: the boom angle and the tangent clearance;
  - p199, Eq. 4.6: a rearrangement of Eq. 4.5.
  Remove "formula" from these three and state them as elementary geometry or algebra, as p072 and p078 do. Keep D30 on what is the author's method:
  - Eq. 4.2, the stack-up composition (p181);
  - Eq. 4.5, the margin form (p192);
  - the hook allowance (p073, p127);
  - optionally, the conventions in p186 ("lowest h_0 in the catalogue"; R_f corrected for the pivot offset) as `[CHECK: author, method (D30)]`.
  D30 in author-asks says "the crane equations of Ch. 4 that are **not** textbook relations", so these three are outside D30.
- **M3, figures/ch04-2.svg is stale** (01:34; the spec ch04-2.md is 04:27 and correct).
  - It still shows the old L3 values: a_hb = 1.5, "42.8 needed", "44.3 reached with 46 m boom", L_b = 46, θ = 67.0°, "18.5 boom underside".
  - Its footnote reads "Radius measured … (Eq. 4.3)", but the radius is now inline and Eq. 4.3 is the boom length.
  - Redraw it to the spec: 3.0 m, 44.3 m needed, 47.6 m reached at 49 m, 45.97 → 49, 68.4°, 19.7 m. Drop the equation number from the radius note.
  - Also check figures/ch04-1.md and the svg against the new road-closure wording and the per-class values.

### Notes
- Markers: 17 author CHECKs, all numbered (D29, D30, D31, D34); no [ASK]. D15 "legally binding" (p033, Table 4.3) is pending the author, as stated.
- After M2, the D30 tags drop from 5 "formula" tags to 2, plus the allowance tags.

**Verdict: RETURN on M1–M3.** The conclusion (Option A, one 200 t class crane at P1) and all the arithmetic are verified.
- EIC ruling, 2026-12-08: M1 and M2 agreed and sent to GhostWriter. **M3 is withdrawn from the chapter sign-off.** EIC owns the figures: the SVGs in figures/ are pre-rework drafts and will be regenerated from the final specs after Ch. 4 sign-off. Until then CQA checks only the spec .md files. The stale ch04-2.svg is logged for the regeneration. Re-check when GhostWriter hands over M1 and M2.

## Reopen, round 2 (2026-12-08, draft 04:36:16, 220 IDs, 0 duplicates)
Diff against ch04-pre-m.md: only p135, p186, p188 and p199 changed, and no ID was added or retired.
- M1 ✓. p135 reads "…covers the exchanger front on its shortest boom and the column on its 45 m boom". This matches Table 4.8.
- M2 ✓. The formula CHECK is removed from Eq. 4.3, 4.4 and 4.6. p073 already presents Eq. 4.3 as the right-triangle geometry of Figure 4.2, and Eq. 4.6 follows directly from Eq. 4.5. D30 formula tags remain on Eq. 4.2 and on the Eq. 4.5 margin form, plus the allowance tags at p073 and p127.
- M3: withdrawn per the EIC ruling (the SVGs are regenerated after sign-off).
- Markers: 14 author CHECKs, all numbered (D29, D30, D31, D34); no [ASK].

**Verdict: PASS (CQA), 2026-12-08, draft 04:36:16, 220 IDs.** Awaiting EIC sign-off.
- D15 delta, 2026-12-08, draft 04:37:28, 220 IDs. The diff against ch04-pre-d15.md shows exactly two changes: p033 now carries "[CHECK: author (D15)]" after "legally binding document", and the Table 4.3 Status row now carries the same tag. D15 is in author-asks. There are 16 markers, all numbered. **PASS stands.**
- Marker delta 09:12:52: insertions only (see qa/source-tracking.md). **PASS stands.**
- Notation pass 09:19:57 / 09:20:36: verified, with IDs, numbers and leftovers checked (see qa/ch10-report.md round 2). **PASS stands.**
- Geometry and D16 delta, 2026-12-08, draft 09:48:18, 220 IDs, same order.
  - Coordinates recomputed independently: every radius matches the stated one (P1: 10.00/8.98/18.00/22.02/27.01/10.99; P2: 7.03/7.05/14.03/26.04/38.03; P3 to L4: 17.98). The E-301 platform is 6.99 m along the P1–L3 line. Only the pre-move L5 path crosses the rack (y 13–19), which agrees with the gate.
  - The wording in p005, p122, p129, p138, p142, p206 and p207 agrees with the geometry. Scores and totals are unchanged.
  - **PASS stands.**
  - Not yet checked: the spec .md edits (specs-pre) and the updated figures/ch04-1.md.
- D75 / ISO 45001 delta 10:47:27: verified. **PASS stands.**
- Wave-2 literature unit 10:59:24: verified against registers. **PASS stands.**
- RP 686 ruling delta, 2026-12-08, draft 11:02:25, 220 IDs.
  - Only p058 and the Standards line changed. p058 is 130 words and now reads "(API RP 686:1996, 1.2.2; check current edition)" ✓.
  - The Standards entry reads "1st ed., 1996 (1996 edition; a later edition exists, check the clause in the current one)". "A later edition exists" rests on [V], the API Standards Plan (a 3rd edition is in pre-ballot), and the 2009 edition is not named ✓.
  - **SUGGESTION:** drop the doubled "1996 edition;". Write "1st ed., 1996 (a later edition exists; check the clause in the current one)".
  - **PASS stands.**
- Nit fixed (Standards line), 220 IDs: verified. **PASS stands.**
- Restructure + central remap delta (2026-12-08 13:21:44): verified, see source-tracking.md. **PASS.**
