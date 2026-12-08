# CQA report: Ch. 7 Life Cycle of the Mechanical Handling Study

## 2026-12-07: GhostWriter unit, after fidelity, term, owner and close-copy passes (draft.md 20:41:30)

**Scope:** p001–p187, the full draft. CQA read the structure and the cross-chapter consistency. A citation agent checked every quote and claim against references/, the registers, the cards and research.md, and ran a scripted 7-word overlap scan. CQA checked HSG221 para. 251 against the PDF extract.

**Clean:**
- Structure: §7.1 Mechanical Handling Philosophy first, then the nine-part template (as decided; CLAUDE.md §7.1).
- 187 IDs, all unique.
- Terms: no "removable part", "laydown area", "turnaround" (outside the McLeod quote), "access aid", mh_navis or OHSAS. "lifting plan" is used only in boundary uses. "Typical changes" and "Typical removable equipment parts" are the book's own table headers.
- The life cycle is not presented as a one-off FEED deliverable.
- The example matches Ch. 2, 6 and 9: P-201A 450 kg, PE-201A 1 t (heavier part plus hoist and rigging), LZ-2, bay 3, AB-04/05/06, HWI-P-201A-M01, F-202 davit socket (ch02:35), E-205 1.2 t / 9 t, D1 with B4.
- Cross-references are correct: Rule 3, 5 and 6, §1.2.6, §1.5.4, §2.3.2, §2.4.3, §2.4.5, §2.5.3.
- Back-references are present for the owned cases (Ch. 1 §1.3; Ch. 6 scattered disciplines and Barker §3.3; Ch. 3 path of travel; Ch. 4 SIMOPs and McLeod transient risk; Ch. 5 stuck bundle).
- All verbatim quotes match. Gullo & Dixon, Dhillon, Sutton and Stewart & Lewis paraphrases keep their hedges. No [S] or [B] item is stated as fact.

### BLOCKER
- **B1 — p062: HSG221 para. 251 hedge dropped.** The draft says "no lifting point or ad-hoc lifting arrangement may be used unless a competent person has approved it". The source (hsg221.txt:2881) says "Any lifting point … that has not been approved by a competent person should not be used". Use "should not be used". This is also a repeat (M2).
- **B2 — p057: McLeod Ch. 21, meaning changed.**
  - The source says "Sometimes that is because of direct conflict with competing organizational objectives, most usually a reluctance to spend the capital…". There, "most usually" names the most common competing objective, inside "sometimes".
  - The draft says "sometimes because of conflict…, but most usually because the project was reluctant to spend", which makes reluctance to spend the most usual cause overall.
  - Fix: "sometimes because of conflict with competing objectives, most usually a reluctance to spend…".
- **B3 — unquoted near-verbatim copying:**
  - p184 Barker §6.3: "late changes need to be avoided … redesign of support legs and platforms will only incur delays and added costs" (about 14 words).
  - p109 Franck §4.1: "the goal should be to do the analyses … in sufficient time … support capabilities to be in place … when the product is made available to the users" (two runs of 8 or more words).
  - Moderate or minor runs: p032 Gullo §1.3 ("accountability for maintainability tasks may be split across"); p183 McLeod Ch. 5 ("leaving space for access platforms to be built", "a high-risk strategy with many opportunities to go wrong"); p085 McLeod Ch. 19 ("installed in accordance with the design intent and the relevant technical standards"); p187 Gullo §1.3; p118 Gullo §16.2.7.
  - Quote or paraphrase each one.

### MUST-FIX
- **M1 — paragraphs over 130 words:** p090 (141), p106 (140), p138 (135), p149 (133), p120 (132), p009 (131), p010 (131). p090, p106 and p138 split cleanly. Split the others, or give a reason.
- **M2 — repeats; use back-references.**
  - p062 restates HSG221 paras 251 and 258 in full; Ch. 5 tells them (p033). Use "as cited in Chapter 5". p094 then cites para. 258 a second time within Ch. 7.
  - p184 Barker §6.3 air-cooler late changes is told in Ch. 6 p086. Use "as cited in Chapter 6".
  - p061 McLeod Ch. 13 restates the Kahneman–Klein conditions ("regularity, exposure and feedback"), which Ch. 2 owns (p074). Use "as cited in Chapter 2". The hedge is also dropped: McLeod limits the call for deliberate checking to people "involved in authorizing or influencing decisions that may be critical to safety management".
- **M3 — repetition within the chapter.** Gullo & Dixon §1.3 on involving maintainability engineers in change approval is quoted at §7.5.4 ("One challenge for organizations…") and paraphrased again at §7.5.10 (p187). Tell it once and back-reference it.
- **M4 — inconsistency within the chapter.** FR-07's reason differs between tables:
  - Table 7.3: "Monorail ruled out by a 12 in line at 3.0 m (§2.5.3)";
  - Table 7.6: "no room for monorails under the rack".
  - Align Table 7.6 with Table 7.3 and Ch. 2.
- **M5 — p114 Sutton's 8-step list** is reproduced near-verbatim ("particularly if the work is non-routine", "Issue the work permit and prepare tools and personnel"). Shorten it to the steps the text uses (1 and 3), or quote the list as Sutton's.
- **M6 — references.**
  - HSE (2011) *Buncefield: Why did it happen?*: no year is verifiable from McLeod, and there is no in-text citation. Drop the entry, or cite it in the text with a [CHECK] on the year.
  - NORSOK Z-008: the edition is still open. Keep the [CHECK].
- **M7 — new books not yet worked in (author's review gate).** LITERATURE.md §9 maps Lenahan (2006), Levitt (2004) and the smart-shutdowns article to Ch. 7 as primary sources (shutdowns, work packs), but Ch. 7 cites none of them. Ch. 9 now cites Levitt pp. 142–143 and Lenahan p. 180. For EIC and RES: fold them into §7.5.6 and §7.5.9 per the feed map. Then decide the owner of each point, so that Ch. 9 back-references Ch. 7.

### SUGGESTION
- S1: the HSE LOLER footnotes (p090 fn 1, p134 fn 2) are [V] in research. There is no local text, so nothing more to check.

### Verdicts per section
| Section | Verdict |
|---|---|
| Opening, 7.1 (7.1.1–7.1.6) | RETURN (M1 p009, p010; B3 p032) |
| 7.2 Where we end up, 7.3 Rule | PASS |
| 7.4 Why bother | RETURN (B1, B2, B3 p183, M2) |
| 7.5.1–7.5.4 | RETURN (B3 p184, p085; M2 p184; M3) |
| 7.5.5 | RETURN (M1 p090, M2 p094) |
| 7.5.6–7.5.9 | RETURN (B3 p109, p118; M1 p106, p120; M5; M7) |
| 7.5.10 | RETURN (M1 p138, M3 p187) |
| 7.6 On site | RETURN (M1 p149, M4) |
| 7.7–7.10 | PASS |
| References | RETURN (M6) |

**Verdict: Ch. 7 RETURN (CQA).** Counts: 3 BLOCKER, 7 MUST-FIX, 1 SUGGESTION.

## 2026-12-07: round 2 (draft.md 20:56:12)

All items except M7 are closed:
- **B1:** p062 now reads "should not be used until a competent person has approved it", as cited in Chapter 5.
- **B2:** p057 "Sometimes the cause was …, most usually …" now matches the source structure.
- **B3:** p184 is now a back-reference to Ch. 6. p109, p032, p085 and p118 are real paraphrases with their hedges kept ("may be divided"). p183 has "a high risk strategy" quoted. p187 is rewritten.
- **M1:** no running-text paragraph is over 130 words; p179 is the secondary-source list. 194 IDs, all unique.
- **M2:** p062 back-references Chapter 5. p094 now points to §7.4.3 instead of restating para. 258. p184 back-references Chapter 6. p061 says "as cited in Chapter 2", with McLeod's scope quoted verbatim.
- **M3:** the §1.3 quote stays at §7.5.4; p187 refers back to it.
- **M4:** Tables 7.3 (:140) and 7.6 (:554) now both give "12 in line at 3.0 m that crosses its travel path (Chapter 2, §2.5.3)".
- **M5:** p114 is a one-sentence summary after the cited lead-in (p113).
- **M6:** the uncited HSE 2011 entry is removed; NORSOK Z-008 carries [CHECK].
- **Terminology unit:** nothing to change. No 25 kg wording, "lifting beam", 3.5–5 t or access ranking in Ch. 7. No "expert" and no "Buncefield" entry.

### SUGGESTION
- S2: p062 cites "paras 251 and 258" for one sentence that now carries only para. 251's content. Add "or welded onto existing steel without an assessment" for 258, or cite 251 alone.

**Verdict: Ch. 7 PASS (CQA)**, with **M7 open**: Levitt, Lenahan and the shutdown article are to be worked into §7.5.6 and §7.5.9 after RES wave 1. M7 comes back to CQA as a small unit. It goes to EIC for line-by-line review.

## 2026-12-07 — Rulings unit 2, draft mtime 21:06:21 (195 IDs, no duplicates)
- Philosophy owner (EIC reading b) is consistent across p006 (Table 7.1 row 3), p025 (Table 7.2 Rev A/B), p031, p195, p041 (Fig. 7.1), p166 (Checklist 7a) and p169 (Takeaway), and with Ch. 6 p057/p066/p143.
- p031 → "(§6.4.4)": Ch. 6 p143 is in §6.4.4 (ch06:197), so the reference is correct today. If CQA's Ch. 6 placement suggestion is taken, update it.
- p062: "(HSE 2007, para. 251)" with "should not be used until a competent person has approved it" agrees with HSG221 para. 251. The back-reference to Chapter 5 is correct. S2 closed.
- p195: the [CHECK] is closed by EIC's ruling. OK.
- M7 (Levitt, Lenahan) is still open, waiting for RES wave 1.
**Verdict: PASS (unit).**

## 2026-12-07 — As-built review unit (Ch. 7 §7.5.5 → Ch. 6 §6.4.10), Ch. 6 mtime 21:23:19 (169 IDs), Ch. 7 mtime 21:22:42 (188 IDs)

The four EIC checks, against my baseline (Ch. 6 at 21:16:24 with 144 IDs; Ch. 7 at 21:06:21 with 195 IDs):
1. **IDs:** no duplicates in either chapter. Ch. 6 adds p145–p169 and removes nothing. Ch. 7 retires p088, p090, p092, p093, p094, p095, p096 and p185, and adds p196. No ID is reused, and the retired IDs have no notes in review/review.json. OK.
2. **Sources moved with their paragraphs:** the moved text was diffed against the old Ch. 7. p094→p158, p095→p159 (Dhillon), p185→p160 (Gullo, Franck) and p096→p161 are identical. p092→p156 (caption) and p090→p152 change only by adding "(§7.5.4)" and the carried points. p088→p149 is rewritten as Reason 1 and keeps its content. No citation is lost. Ch. 7 keeps Sutton (p089), LOLER (p190, fn p091) and Barker/Sutton (p097). OK.
3. **Private names:** both term lists give 0 hits across all tracked and untracked non-ignored files. p154 is an [ASK: anecdote] that names no site. OK.
4. **Nothing written twice:** two findings (M1, M2 below).

Cross-references checked: §6.3.2, §6.4.3, §6.4.4 (attendance p057), §6.4.9, §6.4.10, §6.4.11, §6.5.4, Checklist 6.3 (:617 lists the points for the as-built review), Table 6.2, §7.1.6, §7.4.2, §7.4.3 (p062, competent person), §7.5.4, §7.5.5, §7.6.3, Table 7.6; Ch. 7 Tables 7.4–7.6 renumbered with no outside citations (Ch. 5 "Table 7.5" is Sutton's). Ch. 9 :239 "(Chapter 7, §7.5.5)" is still right (revisions as-planned/as-built). AB-07 (F-202 davit swing over the inlet-line gauge) agrees with the Ch. 2 :35 condition "swing clear of inlet line" and is new illustrative material.

### MUST-FIX
- **M1 Ch. 7 p196, repetition:** "It is held for three reasons: changes made during construction, issues that the model reviews missed, and points left open at review that the built plant now shows and settles" is word for word Ch. 6 p148, and "complements … never replaces them" restates Ch. 6 p147. Ch. 6 now owns both. Reduce p196 to one back-reference sentence, e.g. "The review, its three reasons and its place beside the model reviews are set out in Chapter 6 (§6.4.10); this step places it in the life cycle…".
- **M2 Ch. 6 p162 vs Ch. 7 p097, repetition:** both state the output (deviation list plus as-built study, which goes to operations and maintenance; the instructions are prepared from it). Ch. 6 p146 already says that what the review hands to operations and maintenance "is set out in Chapter 7 (§7.5.5)", so Ch. 7 owns the output. Cut p162 to its back-reference, or drop it and let Checklist 6.4 "Output" carry the record. Do not state the output twice.

### SUGGESTION
- S1: Barker §3.5 is cited in both chapters: as a paraphrase in Ch. 6 :84 ("the plot plan is used by the client for maintenance reviews") and as a full quote in Ch. 7 p097. Under the repeated-citation rule, add "as cited in Chapter 6" in p097, or note that p097 quotes the part about the "As Built" record.
- S2: Ch. 6 p166 retells AB-04 with its figures (1.3 m underside, 0.9 m motor, 0.5 m deck), and Ch. 7 §7.6.3 owns the case. It is short and points to §7.6.3, which is acceptable for "one per reason", but drop any figure §7.6.3 already gives if it can be spared.
- The items EIC ruled on (title, Rule p012, "for example" in p150/p151, AB-07 marked illustrative) are logged as pending in the delta. I do not raise them separately.

**Verdict: RETURN** (M1 and M2). Ch. 7 is otherwise consistent: p194, p097 (with its reason), Table 7.1 row 10 and the remaining §7.5.5 text all agree.

### Round 2 — as-built delta, Ch. 6 mtime 21:27:36 (169 IDs), Ch. 7 mtime 21:27:05 (188 IDs); no IDs added, retired or reused
- M1 closed: Ch. 7 p196 (68 words) holds only the life-cycle step (input: MOC log §7.5.4; result: the as-built study) and points to §6.4.10. The three reasons and the "complements" point now appear only in Ch. 6.
- M2 closed, per EIC ruling: the output stays in Ch. 6 p162. Ch. 7 p097 is now "What Step 5 hands on" (inheritance; work instructions and shutdown procedures prepared from it), with no deviation-list statement. Ch. 6 p146 no longer points the output to Ch. 7; it points only to the life cycle and the instructions/CMMS steps (§7.5.5, §7.5.7, §7.5.8; headings exist). The two chapters no longer point at each other.
- S1: Ch. 7 quotes only Barker's "As Built" record clause, and Ch. 6 :84 paraphrases the separate maintenance-reviews clause. No double citation. Closed.
- S2 closed: p166 drops the AB-04 figures and refers to §7.6.3.
- EIC rulings applied: Ch. 6 title (:2); the Rule p012 sentence (44 words); p150/p151 use "For example", have no "often" and no general findings, and no longer carry the attendee-disagreement case or "not by argument"; p164 "like all findings in this example, they are illustrative"; p167 "AB-07 (illustrative)".
- SUGGESTION: Ch. 7 p196 says "its reasons and its checklist are in Chapter 6, §6.4.10". The checklist is Checklist 6.4 in §6.8, so write "§6.4.10 and Checklist 6.4".
- Private-names grep: 0 hits.
**Verdict: PASS** (both chapters; the as-built unit is closed).

## 2026-12-07 — Seven-phase part, mtime 21:29:01 (188 IDs, no duplicates)
- p106 (97 words) and p121 (45 words): the references to Chapter 1 §1.2.5 are right, LTS and STL are spelled out at first use (p106), and the phase roles agree with Ch. 1 Table 1.1 and MEMORY:240. Ch. 1 p117 "(Chapters 2, 7 and 9)" now holds.
- p196: "§6.4.10 and Checklist 6.4" applied.

MUST-FIX:
- **M1 p106 vs Figure 7.2 (p045):** the text says the handling description is "a numbered sequence of steps, structured by the 7 phases", but the figure's "Handling steps" row is a plain list 1–7 with no phase shown. The steps do follow the phases (1–2 preparation; 3–6 LTS; 7 "Reinstate in reverse order" = STL), so label them in the figure: "Phase 1, preparation: 1. … 2. … Phase 3, LTS: 3. … 6. … Phase 5, STL: 7. …". Otherwise the book's own example contradicts its rule.
- **M2 p121 vs Figure 7.3 (p047):** "the procedure is structured by the 7 phases", but the extract is organised by field (method, crane basis, laydown, pull space…, Reinstatement). Either add a phase-ordered row to the extract (e.g. "Handling steps by phase" with phase 1 set-up, phase 3 LTS, phase 5 STL), or soften p121 to "its handling steps follow the 7 phases".
**Verdict: RETURN** (M1, M2; figure/text consistency).

### Addendum — 21:29:35 (188 IDs)
M1: the Figure 7.2 steps carry the phase labels (Phase 1 preparation; Phase 3 LTS; Phase 5 STL). M2: p121 now reads "its handling steps follow the 7 phases", which is consistent with Figure 7.3. **Seven-phase part PASS.**

---

## New-direction unit, round 1: 2026-12-08, draft 01:30:36, 191 IDs

Handed over by GhostWriter. mtime and ID count were checked before the review: 191 IDs, no duplicates, about 14,783 words. The review applies the practice-first criteria plus EIC's 2026-12-08 criteria: (1) no non-author [CHECK] at PASS; (2) a feasibility check of each worked example against the book's own tests; (3) no [CHECK: author, formula] on a textbook relation; (4) remaining author items listed by D number.

**Counts: 0 BLOCKER, 9 MUST-FIX, 3 SUGGESTION.**

### MUST-FIX

- **M1, feasibility: the P-201A route width fails Eq. 3.1 (p146 and Fig. 7.2).** The as-planned solution gives "a transport trolley on a paved route, 1.2 m wide". Ch. 3 Eq. 3.1 requires W ≥ w_t + 2c_s. With the 0.3 m side clearance that Ch. 3 uses and the motor's own 0.7 m width (p045: 1.4 × 0.7 × 0.9 m), the minimum is already 1.3 m, before the trolley is wider than the motor. So the worked example fails the book's own test. Fix: give 1.5 m (the Ch. 3 illustrative value), or state the trolley width and show that the check passes. Check Ch. 2 §2.5 at the same time, if it carries a width for this route.
- **M2, D16 not neutral (Fig. 7.2 p045 row "Handling devices"; p146).** The text reads "Padeye PE-201A on the rack beam above the motor" and "on the rack beam directly above the motor". Ch. 2 and Ch. 5 now read "positioned so that each part hangs plumb… one shared or two [CHECK: author (D16)]". Align with that wording. The 700/680 kg lines at p146 and p224 must not imply a single padeye over the motor.
- **M3, the survey case is told twice, and the two tellings do not agree (p054, p059 vs Ch. 5 p174).** Ch. 7 p054 has "a site survey of a built plant… at mechanical completion", and p059 points back to it for "covers rigged from scaffolding, or held by two people". Ch. 5 p174 tells the same covers/scaffolding/two-people case as "one maintainability review of an operating plant". The case cannot be both. Ask the author which it was [CHECK: author]. Then tell it in full once, and in Ch. 7 write "as told in Chapter 5 (§5.3.3)" without restating the details.
- **M4, practice statements without [CHECK: author].** This applies the Ch. 4/5 convention, under which every practice case or rule is marked. Affected: p054 (survey case and the "in my opinion" cause; the source is the author's practice document, so the attribution is right, but it needs the marker), p089 (survey at mechanical completion, about two months), p197 (study scope), p198 (item sheet), p199 (shutdown leniency), p191 (templates and key), p200 (piping block), p201 (close-out, hold points, weather limit for stack and flare; Ch. 4 p193 carries [CHECK]), p213 (monorails replacing crane positions) and p125 (combination rule; Ch. 4 p203 carries [CHECK]).
- **M5, non-author [CHECK]: Z-008 (p105; References p180).** RES has checked this. The current edition is NORSOK Z-008:2024, *Risk based maintenance and consequence classification*, published December 2024, and it replaces 2017. The title in the draft, "Criticality analysis for maintenance purposes", is outdated. Cite "NORSOK Z-008:2024" with the current title. The year identifies the edition, so the "[CHECK: edition]" can go (criterion 1).
- **M6, non-author [CHECK]: the Lenahan year (References).** "[CHECK: year; the e-book record gives December 2005]" must be closed through RES before PASS. I am asking RES now. The register keeps Lenahan 2006 [CHECK].
- **M7, HSE page title and date (footnotes at p091 and p135; References p175).** RES has checked this. The page is "Thorough examinations and inspections of lifting equipment", updated 2024-10-29, at https://www.hse.gov.uk/work-equipment-machinery/thorough-examinations-lifting-equipment.htm (the singular URL returns 404). Replace "(n.d.) *Thorough examination of lifting equipment*" with "(2024)" and the full title.
- **M8, Eq. 7.1 is a textbook relation (criterion 3).** H = Σ n_k t_k is person-hours as a sum. Remove "[CHECK: author, formula]". EIC to decide whether it stays numbered within the book's budget of about 15 equations. The planner applies it, so keeping the number is defensible.
- **M9, the E-205 bundle length differs from Ch. 8.** Ch. 7 p570 has the bundle on its stands at 6.5 m × 1.2 m. Ch. 8 (Eq. 8.1) has L_b = 6.0 m. Either state that 6.5 m includes the stands, or use one length across Ch. 2, 7 and 8 for E-205. (GhostWriter is already reopening the E-205 pull space in Ch. 2.) Eq. 7.2 itself may keep "[CHECK: author, value of c]" only; the formula is a plain area.

### SUGGESTION

- S1, p212: "only fixed marine ladders are accepted" reads wider than the rule. Write "for bolting access and isolation (Chapter 5, §5.4.3.2)".
- S2, p010, p027, p061: single digest sentences. Recast them as practice with the source as support, or cut.
- S3, p224 and p146: once M2 is fixed, show the 1 t rating check in one line: 680 kg + hoist + rigging (Eq. 5.1) ≈ 705–725 kg ≤ 1 t. This makes the feasibility check visible.

### Verified

- Arithmetic: Eq. 7.1 at p214 (6.0 person-hours, 3.0 h elapsed). Eq. 7.2 at p215 (8.5 × 3.2 = 27.2 m², ×2 = 54.4 m²; cover 11.6 m²). Heights at p149 (0.9 + 0.5 = 1.4 > 1.3 m).
- Ratings (feasibility): PE-201A 1 t against vendor data of 450 and 680 kg plus hoist and rigging passes, and is consistent with the Ch. 5 basis of 725 kg. Trolley and floor crane are 1 t. The crane basis is deferred to the Ch. 4 calculation, with no new figures in Ch. 7.
- Weights for E-205 are consistent across Ch. 2, 5, 6 and 7: cover 1.2 t, bundle 9 t.
- Cross-references: §6.5.4, §6.5.5 and the Table 6.2 category "Fatal" exist in Ch. 6. LV04-22-007 is in the register.
- Every as-built-review pointer goes to Ch. 6.
- "Preliminary lifting capacity calculation" is used correctly. "Lifting plan" is not used for the study's output; p180 and p432 assign the lift plan to the crane owner or lifting responsible, which is correct.
- Form for Checklist 7: C7.1–C7.36 with Y/N/NA, Evidence and Remark, plus a sign-off. There are no [ASK] slots.
- The Table 7.6 columns Reason and Owner are filled in.
- Private-names scan (draft, notes, figures): 0 hits. No paragraph is over 130 words.
- Takeaways compared with the body: none states a rule more strongly than the body does.

### Remaining author items (criterion 4)

- With a D number: D16 (padeye: one or two, after M2), D37 (×2: which items get an instruction).
- Author [CHECK] items without a D number. EIC should assign D numbers or merge them into existing ones:
  - who loads the master data, and at which milestone;
  - template key vs task-list key;
  - role for routine lifts;
  - revision control of linked documents;
  - operations per phase or per direction;
  - equipment or functional location;
  - the value of c (Eq. 7.2);
  - plus the M3/M4 practice markers.

### Per-section verdict

| Section | Verdict | Items |
|---|---|---|
| 7.1 Philosophy | RETURN | M4 (p197–p201, p191), M5 |
| 7.2 Where we end up | RETURN | M1, M2 (Fig. 7.2), M8 |
| 7.3 Rule | PASS | |
| 7.4 Why bother | RETURN | M3, M4 (p054, p059) |
| 7.5 How | RETURN | M4 (p089, p125, p213), M7 |
| 7.6 On site | RETURN | M1, M2, M9 |
| 7.7 Traps / 7.8 Drawing board | PASS | S1 |
| 7.9 Checklist | PASS | |
| 7.10 Takeaways | PASS | |
| References | RETURN | M5, M6, M7 |

**Verdict: RETURN** (9 MUST-FIX).

### EIC rulings on round 1 (2026-12-08)
- D numbers to tag: D38 routine-lift role; D39 template key vs task-list key; D40 operations per phase or direction; D41 planning rule; D42 equipment vs functional location; D43 master-data milestone; D44 revision control; D45 c in Eq. 7.2.
- Survey case is new D47. It is told once, in Ch. 5 p174. Ch. 7 p054/p059 become a pointer with [CHECK: author (D47)].
- M8: Eq. 7.1 loses its number and becomes an inline person-hours sum with no formula CHECK.
- M1: the route is widened to meet Eq. 3.1 (e.g. 1.5 m), with a one-line check.
- M9: one E-205 bundle length across Ch. 2, 5, 7 and 8, settled together with Eq. 8.1.
- M6, Lenahan: RES cannot verify the copyright page. The local record says "Pub. Date: December 2005"; Open Library gives 19 Dec 2005; Google Books gives 2006 [S]. ISBN 0-7506-6787-7 / 978-0-7506-6787-6 [V]. Per EIC: cite 2006 and note the Dec 2005 release in the reference list, or keep the RES-worded [CHECK]. EIC decides.

## Round 2: 2026-12-08, draft 04:14:18, 192 IDs (p204 retired; p225 and p226 new; no duplicates)

**Closed:**
- M1: p146 now gives 1.5 m with the Eq. 3.1 check shown.
- M2: D16 wording is neutral at p146 and in Fig. 7.2.
- M3: p054 and p059 are pointers to §5.3.3, which exists, tagged D47.
- M5: Z-008:2024 with its current title.
- M7: HSE 2024 page title, date and URL.
- M8: the sum is inline, and the laydown relation is renumbered Eq. 7.1 everywhere: Fig. 7.3, p215 and C7.24.
- M9: p215 gives "6.0 m long, 6.5 m × 1.2 m on its stands".
- S1–S3 are done.
- Re-verified arithmetic:
  - p215: 8.5 × 3.2 = 27.2 m²; 54.4 m² for two bundles.
  - p226: 3.4 × 3.4 = 11.56 m², given as 11.6 m².
  - p224: 680 + 15 + 10 = 705 kg ≤ 1 t. This agrees with the Ch. 5 basis of 725 kg for 700 kg.

**Open:**
- **R2-1 (M6, EIC ruling 2026-12-08):** Lenahan is cited as 2006 with no CHECK and the reference note "(released December 2005)". The ISBN is verified. References line 723 still carries the non-author [CHECK]. Apply the ruling.
- **R2-2 (criterion 4):** nine markers read "[CHECK: author, practice]" with no D number: p197, p198, p199 (§7.5.2), p201 (§7.5.4), p089/p125 (§7.5.6), p191, p200 and p201 (§7.5.7), and p213 (§7.5.10). EIC is to assign a D number (possibly D49, method statements, which was made for Ch. 3) or a new one. GhostWriter then tags them.
- **R2-3:** D41, the planning rule, is the open author question on the handling hours (author-asks :279). The inline sum at p203 carries D40 but not D41. Tag the planning-method sentence at p203, or the worked hours at p214, with [CHECK: author (D41)].
- **R2-4:** p054 still says that the Ch. 5 survey found its clashes "at mechanical completion". Ch. 5 p174 describes the case as a "maintainability review of an operating plant". D47 is exactly the question of which it was, so the pointer must not restate either version. Write: "The survey told in Chapter 5 (§5.3.3) also found clashes, damaged cable trays and damaged maintenance equipment… [CHECK: author (D47)]", without "at mechanical completion".

**Verdict: RETURN** on R2-1 to R2-4. All four are small. Every other section is PASS.

## Round 3: 2026-12-08, draft 04:15:38, 192 IDs (no ID change, no duplicates)
- R2-1: Lenahan is "(2006)… (released December 2005)", with no CHECK ✓.
- R2-2: the nine markers are [CHECK: author (D54)] ✓.
- R2-3: p203 carries [CHECK: author (D41)] on the planning sentence ✓.
- R2-4: p054 no longer says "at mechanical completion" ✓. (The phrase at line 313 is a different context: the timing of the as-built review.)
- No non-author [CHECK] remains. Every author marker carries a D number: D37–D45, D47, D54.
- Remaining author items: D16, D37, D38, D39, D40, D41, D42, D43, D44, D45, D47, D54.

**Verdict: PASS (CQA), 2026-12-08, draft 04:15:38, 192 IDs.** Awaiting EIC sign-off.
- Alignment delta, 2026-12-08, draft 04:26:20, 192 IDs: Fig. 7.2 devices row and p146 now read "transverse beam of the rack's lowest tier above the pump set" ✓. Step 5 transfer is tagged D65 ✓. No non-author or unnumbered marker. PASS stands.
- Delta, 2026-12-08, draft 04:29:09, 192 IDs: AB-06 now reads "Built incorrectly, or not kept free" ✓.
  - **MUST-FIX (small), M10:** in Table 7.6, AB-05 (PE-201A, SWL marking missing) still has the category "Built incorrectly". Table 6.2 has no such short category, so it must read "Built incorrectly, or not kept free", like AB-06.
  - The PASS stands once M10 is made. This is a one-cell edit.
- M10 re-check, 2026-12-08, draft 04:32:40, 192 IDs: AB-05 now reads "Built incorrectly, or not kept free" ✓. **PASS stands.**
- D16 delta 09:48:18: the bare (D16) became [CHECK: author (D16)]; the diff shows marker-only changes, same IDs. **PASS stands.**
- Audit-fix delta 10:40:59: verified. **PASS stands.**
- Restructure + central remap delta (2026-12-08 13:21:44): verified, see source-tracking.md. **PASS.**
