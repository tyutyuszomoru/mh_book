# QA report: Ch. 3 Transportation philosophy

**Worker:** CQA · **For:** EIC (triage), GhostWriter

---

## 2026-12-07: GhostWriter unit, full chapter (draft.md read at 20:06:05; re-checked at 20:07:17 after the p019/p143 split)

**Scope:** all 147 IDs of `chapters/ch03-transportation-philosophy/draft.md`, plus notes.md.

**Checked against:**
- the brief;
- MEMORY (terms, decision log, author rules of 2026-12-07);
- VOICE.md and the CLAUDE.md "Never" list;
- the signed-off Ch. 2 and the Ch. 1 rules;
- every citation against the local source texts in `references/` (Dhillon, Gullo & Dixon, McLeod, Barker, Sutton, Stewart & Lewis);
- research.md for the sources not held locally (ABS, Havtil);
- house style: `tools/stylecheck.py`.

**Rules applied for the first time:**
- the author's repeated-citation rule (2026-12-07, relayed to EIC): a case or quote is told in full once; a repeat needed elsewhere is marked "as cited in Chapter N";
- the term "removable equipment part / component";
- the mh_navis ban.

**Counts:** BLOCKER 5 · MUST-FIX 6 · SUGGESTION 6.
**Verdict: RETURN.**

### Verified (no finding)

- **Never list:** clean. There is no "lifting plan", no dead legs, no "3D model review" and no mh_navis. The study has a life cycle (p112).
- **Beam clamps:** the chapter does not mention them.
- **Terms:**
  - "laydown zone" throughout; "laydown area(s)" appears only inside Sutton quotes;
  - "under sky", "transfer point" and "maintenance operatives" match MEMORY:42, :47 and :14;
  - "shutdown" is the term, with "turnaround" given once (p049).
- **Ch. 2 links:**
  - W3-F3 with structure above → C1 (p115) matches the Ch. 2 grid reading (Ch. 2 p124);
  - E2 / C2 / C3 (p069, p079) match Table 2.4;
  - §2.4.2, §2.4.7, §2.4.8, §2.4.9 and §2.5.3 are cited correctly;
  - P-201A on a padeye and trolley (p087) matches the signed-off Ch. 2.
- **Ch. 1 links:** Rule 3, the three elements of the way out (p003), and Rule 5, two jobs (p072), match Ch. 1 p056 and p109.
- **Template and Takeaways:**
  - the nine-part template is in order;
  - there are 9 Takeaways, and the first restates the output;
  - the terms used in the bullets are defined in them.
- **Quotes:** every quote is verbatim (source check: no word differences).
- **Footnote 4 (Schueppert 2013):** correct; it is in Sutton's bibliography.
- **Footnote 3 (Barker's road values):** the values are supported.
- **Reference list:** matches the source front matter.
- **Stylecheck:**
  - only the known false positives ("2015).");
  - all six American spellings are inside quotes;
  - 147 IDs, no duplicates.
- **notes.md:** every Claude proposal carries an [ASK], including the wardrobe analogy, Table 3.1, the safety criteria, stability, the main/local zones and the new working terms.

### BLOCKER

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| B1 | p021 | The McLeod case reads as if engineering removed the access **at** the 90% model review. McLeod: "At the 90% model review… it was discovered that all of the means of permanent access… had been removed" (McLeod ch21:216). The removal was made earlier and discovered at the review. Ch. 5 p018 and Ch. 6 p027 have the timing right. | Faithful paraphrase (CLAUDE.md "Source texts") |
| B2 | p062 fn 2 | The footnote says that all Dhillon rules quoted in §3.4.4–3.4.6 come from AMCP 706-134 or 706-133. The stability rule at p064 (Dhillon Ch. 7, "maximize safety and stability…", ch07:74) has no reference marker in Dhillon. The other four rules check out. Narrow the footnote, or present the stability rule as Dhillon's own. | Attribution (cqa-role: secondary source vs author's own) |
| B3 | p039, fn 1 (p031) | "Kovacevic describes after US Defense Acquisition University guidance" and the footnote's "The same applies to the ILS plan content cited from §16.4" are not supported. The ILS plan list in Gullo ch16:328ff carries no DAU citation; in that passage DAU is cited only for the 12 elements, and Blanchard for the plan's objective. The DAU link is right for §16.2.6 only. | Attribution |
| B4 | p019, p020, p047, p049, p056, p089 | **Dropped hedges and changed meaning (six places):** (a) p019 "lead engineers": McLeod ch04:144 has "**often** leading engineers". (b) p020 "civil holds…": McLeod ch21:390 has "civil engineers, who **might** be responsible…". (c) p047 "is limited by cost…": Stewart & Lewis ch03:1148 have "**often** limit this approach". (d) p049 "must not block": Sutton ch03:1615 has "**should not**". (e) p056 "which he places along the outer edge": Sutton ch02:704 has "**where possible**". (f) p089 "safe movement": McLeod ch04:140 has "**ease of** movement". | Faithful paraphrase; a dropped hedge counts as a finding (cqa-role) |
| B5 | p090, p093, fn 3 | **"Typical" put into the sources' mouths.** "Barker gives road sizes **as typical practice**" (p090): Barker §3.7 is a bare table with no such wording (ch03:566). Ch. 2 had the same wording removed in its round 2 (Ch. 2 notes, "Barker: 'presents its values as typical practice' removed"), so this is a repeat of a corrected error. "Sutton describes, **as typical values**, ramps…" (p093) and fn 3 "Sutton's … ramp values are typical values": Sutton ch02:1202 states a **condition** for using a ramp ("Ramps can be used if the angle … is less than 20° (15° preferred) and the change in vertical elevation is less than 600 mm"), with an exception for emergency egress. The 4.0 m and 2.7 m clear heights are correctly hedged (Sutton: "supplemented with site-specific analyses"). The book may call all these values illustrative in its own voice, but it may not say the authors call them typical. | Faithful paraphrase; consistency with the Ch. 2 correction |

### MUST-FIX

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| M1 | whole chapter (15×) | "removable part" → "removable equipment part / removable equipment component / equipment part". GhostWriter has deferred this to the pass after this verdict. It is logged here only so the re-check covers it. | MEMORY:49 (author, 2026-12-07) |
| M2 | p018, p020, p021, p064, p071, p073, p080, p084 | **Cross-chapter repetition without a back-reference.** These cases and quotes are told again in full in Ch. 5 and/or Ch. 6: McLeod's boom-lift case (Ch. 5 p018 and Trap; Ch. 6 p027, p039 and Trap); McLeod's scattered disciplines (Ch. 6 p026); Barker §3.5 plot sequence (Ch. 6 p025, p073); Barker §12.10 catalyst monorails (Ch. 5 p027) and headroom (Ch. 5 p034, Trap); Dhillon "guides, stops, and tracks" (Ch. 5 p035); Sutton Ch. 14 hoist areas (Ch. 5 p036); Gullo §10.2.2 CoG (Ch. 5 p037). Each is told in full once, in its owning chapter (EIC to assign). Elsewhere it is cut, or kept with "as cited in Chapter N" where the context needs it. | Author, 2026-12-07 (repetition rule, relayed to EIC); CLAUDE.md "no repetition" |
| M3 | p025, p087 | **Internal repetition.** The Havtil §13 point (forklifts and trolleys in loading and unloading areas) is cited twice in the same chapter, the second time with no back-reference. Cut it from p087, or write "(§3.3.3)". | Same rule; padding |
| M4 | p090 (139 words), p098 (131) | Over 130 words, and both split cleanly. p090: Barker's values / Sutton's clear heights and the caveat. p098: the sources' rule (Sutton Ch. 2, Ch. 18) / its application to maintenance. | VOICE:74; EIC ruling and author, 2026-12-07 |
| M5 | p021, p112, fn 1 | Abbreviations not defined at first use: CAPEX (p021), FEED (p112), ILS (fn 1). | house-style SKILL (abbreviations defined once) |
| M6 | Figure 3.2, rows 2 and 5 | (a) The leg 2 handling safety entry "Route marked; not an escape route during the move" is unclear: it does not say whether the route must not *be* an escape route or must not *block* one, and p089 requires the second. (b) The pickup row says "outside lifting zones of **live plant**", while p117 says "outside the lifting paths of the unit's **equipment in service**". One term is needed for the same criterion. | VOICE:64 (same term every time); exactness |

### SUGGESTION

- **S1.** p021: McLeod's case is about operators' permanent access (stairs over piping runs, walkways, platforms), not handling routes. The bridge sentence "Routes for maintenance handling have no process function…" draws an analogy; it would be clearer to say so. This may become moot if M2 gives the case to Ch. 6.
- **S2.** p143: "Franck and Meixner observe the same pattern **in product design**". The quote is from the §3.11 summary of a chapter on maintainability programme planning, so "in maintainability programme planning" would be exact.
- **S3.** Figure 3.2: the tags TP-1, DZ-1 and LZ-3 are used before §3.5 introduces them. A key line under the table would help.
- **S4.** Fn 3: whether Barker's road table rows are misaligned in the printed book or only in the conversion has to be checked on the printed page before editorial status.
- **S5 (cross-chapter, for EIC; not Ch. 3):**
  - Ch. 1 still uses "laydown area" (Ch. 1 p056, Rule 3; :224, §1.6.2). That breaks MEMORY:46.
  - Ch. 2's Trap :458 reads "We'll use a beam clamp, nothing to do." EIC ruled that every chapter uses "They will use a beam clamp, so nothing to do." (as Ch. 5 does), so Ch. 2 needs aligning.
- **S6.** p015: the wardrobe analogy is correctly held as [ASK] (notes:182). I note it only because VOICE says anecdotes come from the author; an analogy is not an anecdote, so it is not a finding.

### Verdicts

- **PASS:**
  - 3.1 (subject to M6);
  - 3.2;
  - 3.5 On Site;
  - 3.6 Traps;
  - 3.7;
  - 3.8 Checklist;
  - 3.9 Takeaways;
  - References.
- **RETURN:**
  - 3.3 Why Bother: B1, B4(a, b), M2, M5;
  - 3.4 How We Get There: B2, B3, B4(c–f), B5, M3, M4.
- **Chapter: RETURN.**
  - Re-check scope: all items above, M1 (the term replacement) and the M2 back-references once EIC has assigned the owning chapters.

### Addendum: M2 owners assigned by EIC (2026-12-07)

**Standard phrases:**
- "as cited in Chapter N" for an earlier chapter;
- "the case is told in Chapter N" for a later one.

**Ch. 3 owns:**
- Barker §3.5, the plot sequence (p018);
- Sutton Ch. 14, hoist areas (p084).

These stay in full here.

**Ch. 3 must cut or back-reference (each a MUST-FIX):**
- McLeod's boom-lift case (p021) → owned by Ch. 6;
- McLeod Ch. 21, scattered disciplines (p020) → owned by Ch. 6;
- Barker §12.10, catalyst monorails (p080) and headroom (p073) → owned by Ch. 5;
- Dhillon "guides, stops, and tracks" (p071) → owned by Ch. 5;
- Gullo §10.2.2, centre of gravity (p064) → owned by Ch. 5.

If p021 becomes a back-reference to Ch. 6, B1 (McLeod timing) and S1 close with it.

---

## 2026-12-07: round 2 re-check (draft.md 20:15:15)

**Scope:** all round 1 items (B1–B5, M1–M6, S1–S6) and the M2 owner addendum.

**Closed:**
- **B1, S1:** p021 is a back-reference; the timing ("had been removed … discovered at the 90% model review") is right; and access for operators is now set apart from handling routes.
- **B2:** fn 2 is narrowed. The Ch. 7 stability quote is given as Dhillon's own (p064).
- **B3:** the DAU link is removed from p039 and fn 1.
- **B4:** all six hedges are restored (p019 "often", p020 now a back-reference, :168 "often limited", p049 "should not", p056 "where possible", p089 "ease of movement").
- **B5:** "typical" is gone from Barker and Sutton. The ramp values are a condition (p093, fn 3). The Sutton clear heights keep "supplemented by site-specific analysis".
- **M1:** "removable part" has been replaced (0 left).
- **M2:** back-references per the EIC owners: p020 and p021 → Ch. 6; p064, p071, p073 and p080 → Ch. 5. The Ch. 3-owned items stay in full (p018 Barker §3.5; p084 Sutton Ch. 14).
- **M3:** Havtil §13 now appears only at p025.
- **M4:** p090 and p098 are split (new IDs p148 and p149).
- **M5:** FEED is defined at p112; CAPEX no longer occurs; ILS is spelled out at p039.
- **M6:** Figure 3.2 row 2 reads "does not block an escape route"; row 5 and p117 use one criterion ("equipment in service").
- **Mechanical:**
  - 149 IDs, no duplicates;
  - no mh_navis;
  - stylecheck shows only the "2015)." false positives;
  - the four US spellings are inside quotes.
- S2 and S3 were not adopted; they are suggestions only.

**New:**

| ID | Where | Finding | Class | Rule |
|----|-------|---------|-------|------|
| R2-1 | fn 3 (p091) | "His 3 m access-way requirement is written in the wording of an operator specification, without a cited source" states an inference as fact. Barker does not call it that, and our register marks the origin as inferred (`references/barker…/_review/settled.barker.md:337`). This is the same finding as Ch. 6 B4(a). I missed it in round 1. Suggested wording: "reads like an operator specification and gives no source". | BLOCKER | Unsourced inference stated as fact |
| R2-2 | p027 (131 words) | The term replacement pushed this paragraph over 130 words. It splits cleanly: the step list / "The destination comes before the legs…". | MUST-FIX | VOICE:74 |

**Verdict:**
- **PASS** for every section except fn 3 (R2-1) and p027 (R2-2).
- **Chapter: PASS once R2-1 and R2-2 are in**, checked by grep only.

### Re-check of R2-1 and R2-2 (draft.md 20:16:33)

- **R2-1:** closed. fn 3 now reads "reads like an operator specification and gives no source".
- **R2-2:** closed. p027 is split before "The destination comes before the legs…".
- **Mechanical checks:**
  - 150 IDs, no duplicates;
  - nothing over 130 words except the reference list;
  - "removable part" and mh_navis do not occur.

**Verdict: Ch. 3 PASS (CQA).** The chapter is signed off when EIC also passes it.

### Post-pass item (EIC terminology ruling, 2026-12-07)

- p049 "(also called a turnaround)" must go: "turnaround" appears once in the book, in Ch. 2 §2.4.3.
- p052 "open to the sky" is allowed as a named distinction.
- This is part of GhostWriter's CARD terminology pass. I will check it by grep; it does not reopen the PASS.

## 2026-12-07: pickup revision (draft.md 20:45:35; EIC unfroze for one revision)

- p047: back-reference to Ch. 8 (cleaning area) is fine.
- p073: the Barker headroom list is "told in Chapter 5". Correct: Ch. 5 owns Barker §12.10, and Ch. 5 p034 tells it. Note that the notes log says Ch. 8, but the text is right.
- p064: a single back-reference to Ch. 5, which now tells Dhillon Ch. 7 in full (ch05 p133) and Gullo §10.2.2.
- p094: Sutton's 9-word run is reworded; the quoted design-load sentence is kept and marked.
- The p049 "also called a turnaround" item is gone. The only "turnaround" left is inside the Sutton quote at :322. Allowed.

**Verdict: Ch. 3 revision PASS (CQA).**

## 2026-12-07 — Terminology unit / rulings unit 2, draft mtime 21:01:41 (151 IDs, no duplicates)
- DZ-1 → LZ-L1: Table 3.x :24–25, p121, p122 and the case study :425–428 are consistent. "Drop zone" keeps only its hazard meaning (:349, :365, :502, p121). OK.
- p100 "fixed ladder": OK.
- MUST-FIX p151: "Sutton's lifting beams are located in the layout, so they are fixed beams" states the book's reading of Sutton as fact about Sutton. Reword it as the book's reading, e.g. "This book reads Sutton's lifting beams, placed in the layout, as fixed beams: in its terms, monorail beams or structural beams with lifting points." The quote itself is verbatim and owned by Ch. 3.
**Verdict: PASS after the p151 rewording** (one sentence; grep re-check only).

### Addendum — p151, mtime 21:10:37 (151 IDs)
"Because Sutton places them in the layout, this book reads his lifting beams as fixed beams…": the inference is now marked as the book's reading. **Ch. 3 unit PASS.**

---

## New-direction unit, round 1: 2026-12-08, draft 01:32:44, 171 IDs

Handed over by GhostWriter. mtime and ID count were checked: 171 IDs, no duplicates, about 13,750 words. Criteria: practice-first, plus EIC 2026-12-08 criteria 1–4.

**Counts: 0 BLOCKER, 5 MUST-FIX, 5 SUGGESTION.**

### MUST-FIX

- **M1, misattribution at p014.** "A part that can be reached is not yet a part that can be removed (Dhillon 1999, Ch. 5)." Dhillon defines accessibility (DH99 register: "relative ease with which a part… can be reached for service, replacement or repair"). The step from "reach is not enough" to "a way out is needed" is our own note in the register, not Dhillon's. This is the same pattern as Ch. 2 B1. Fix: state the sentence as the author's (Rule 3, Chapter 1), or cite Dhillon only for the accessibility definition.
- **M2, criterion 3: textbook relations carry a formula CHECK.**
  - Eq. 3.3 (p171), the push force on a slope, is the inclined-plane relation. Remove "[CHECK: author, formula]".
  - Eq. 3.2 (p168), load per wheel, is plain statics. Remove the formula CHECK and keep only "[CHECK: author, n_w]".
  - Eq. 3.1 is the author's sizing rule. Keep one author marker; the second, at p164 "[CHECK: author, formula]", duplicates p162's "[CHECK: author, handling-way width rule]". Give it a D number.
  - EIC to rule whether all three stay numbered within the book budget of about 15. My view: Eq. 3.1 and Eq. 3.2 are applied by the reader; Eq. 3.3 is applied too, at every ramp.
- **M3, criterion 1: non-author CHECK at p172.** "ISO 11228-2… `[CHECK: author, source and limit values]`". That the standard exists and covers pushing and pulling is a source fact for RES, not an author item; I am asking RES. Only the choice of limit value is the author's. Split the marker: cite the standard at a verified edition (RES), and give the limit choice [CHECK: author (D#)]. Otherwise say less: "set by the ergonomic assessment of the task".
- **M4, criterion 1: ABS "(c. 2015)" in References p141 and at p024.** An undated reference is an open source item. I am asking RES for the year, title and edition. If it cannot be fixed, cite it as "ABS (n.d., accessed …)" with the URL, as Havtil is cited.
- **M5, criterion 4: author items without D numbers.** There are 28 [CHECK] and 1 [ASK], all author items apart from M3 and M4. Group them for EIC to number:
  - project cases (p014, p019, p074, p093, p153, p156, p158, p160);
  - method statements (p054, p146–p157, p048, p155, p161, p166);
  - rules (p158 trolley landing, p159 material route above W1, p172/p174 ramp alternative);
  - project values (p154 fleet, p161 forklift 3.5 t / 3 m);
  - Eq. 3.1 width and the 1.5 m departure from Barker 3 m (p162, p165);
  - n_w = 3 (p168);
  - pedestal crane capacity (p043);
  - Table 3.1 transport classes [ASK] (p037).

  Each marker carries its D number before PASS.

### SUGGESTION

- S1, feasibility check shown: Leg 1 and Leg 3 do not state their ratings against Eq. 5.1. TP-1 is rated 1 t and carries 650 kg + 40 kg cradle (if it is lifted in the cradle) + hoist and rigging ≈ 0.75 t ≤ 1 t, which passes. The Leg 1 padeye rating is not given. Add one line each. Headroom under the +13.0 m deck (Eq. 2.4) is ample, about 6.5 m less the steel depth, but it is not stated.
- S2, p094 and p100 both restate the ladder rule ("bolting access only…W1"). After the fix for item (e), a single pointer is enough: p094 "A fixed ladder is never part of a route (§5.4.3.2)"; delete the repeat sentence in p100.
- S3, length: p014 (134 words), p168 (132), p173 (132) and p174 (131) are over 130 words when markers and math are counted. Each splits naturally: p014 after the fire pumps; p173 at "Second,"; p174 before "On the way down".
- S4, p151: the reading of Sutton's "lifting beams" as fixed beams is handled correctly (the book's term "lifting beam" is below-the-hook only). Keep the sentence. It is the only place in the book where the term clash is explained, so Ch. 5 could point to it.
- S5, p016: the Sutton citation, "an example of unsafe behaviour in Sutton's safety guidance", is light support for a rule. Fine as it is, but check the locator (Ch. 13) in the register.

### Verified

- Arithmetic:
  - Eq. 3.1: 0.9 + 0.6 = 1.5 m.
  - Eq. 3.2: 750 × 9.81 / 3 = 2453 N.
  - Eq. 3.3 level: 147 N.
  - Eq. 3.3 at 15°: 7358 × 0.2781 = 2046 N. 2046 / 9.81 = 209 kg. 2046 / 147 = 13.9, which gives "about 14×".
  - Slope component: 650 × 9.81 × 0.2588 = 1650 N.
  - Downhill: 7358 × 0.2395 = 1762 N.
- Feasibility:
  - The fleet (p154: 2.5 t forklift and pallet truck) covers 690 kg.
  - Forklift clearance: 3.2 m ≥ the 3.0 m project value.
  - The chequer-plate fix covers 2.45 kN.
  - Two persons at 147 N on the level.
  - Ramp as a counter-example only.
  - Offshore landing moved off the produced-water line.
- Cross-chapter:
  - P-301 W3-F3 at 5 years matches the Ch. 2 bands (F3 = 5 years at P-201A).
  - "Removed in band F1" is used correctly.
  - The as-built pointer at p111 goes to §6.4.10, which exists in Ch. 6; the "(Chapter 7)" note from the Ch. 2 review is closed.
  - Shutdown procedure → Chapter 7.
  - Dhillon pull-not-lift (p145) matches DH99 ("heavy units can be pulled out instead of lifted out").
- The Never list: no "lifting plan", no dead legs, and life cycle stated (p112).
- Checklist 3 is a form: header; C3.1–C3.25; part grid; open items; sign-off.
- Takeaways compared with the body: none overstates. The "650 kg part" in Takeaway 8 matches §3.5.2.
- Private-names scan (draft, notes, figures/ch03-*): 0 hits.

### Per-section verdict

| Section | Verdict | Items |
|---|---|---|
| Opening, 3.1, 3.2 | PASS | |
| 3.3 Why bother | RETURN | M1, M4, M5 |
| 3.4 How | RETURN | M2, M3, M5; S2 |
| 3.5 On site | PASS (subject to M2 markers) | S1, S3 |
| 3.6–3.9 | PASS | |
| References | RETURN | M4 |

**Verdict: RETURN** (5 MUST-FIX).

## Round 2: 2026-12-08, draft 04:15:52, 177 IDs (6 new from splits, none retired, no duplicates)
- M1: p014 is the book's own sentence; the Dhillon citation is dropped ✓.
- M2: formula CHECKs removed at p164, p168 and p171. Eq. 3.1 keeps D52 at p162; n_w keeps D52 ✓.
- M3: the ISO 11228-2 sentence is cut, and p172 says less ✓.
- M5: all 22 markers carry D48–D53 ✓.
- S1: Leg 1 is 650 + 15 + 10 = 675 kg ≤ 1 t ✓. TP-1 is 650 + 40 + 15 + 10 = 715 kg ≤ 1 t ✓. Both are consistent with the Ch. 7 p224 hoist and rigging values of 15 and 10 kg.
- S2: p094 is a single pointer; the p100 sentence is removed ✓.
- S3: splits done ✓.
- **Open, R2-1 (M4):** ABS is still "(c. 2015)" at p024 and in References. RES reports that the date cannot be fixed from an official page: there is no printed date, and the PDF metadata says created 2015-03-03 [S]. Cite it as "ABS (n.d.). *Manual Materials Handling and Safe Lifting*. Discussion paper, ABS Mariner Personal Safety Project; non-mandatory. eagle.org, accessed 2026-12-08", with the URL from ch03 research.md, and "ABS n.d." in the text.
- Remaining author items: D48, D49, D50, D51, D52, D53.

**Verdict: RETURN on R2-1 only.** It becomes PASS once the ABS reference is n.d.

## Round 3: 2026-12-08, draft 04:18:25, 177 IDs
- R2-1: ABS is now n.d. at p024 and in References, with the access date. A grep for "c. 2015" returns 0 ✓.
- Follow-up F1, not blocking: the URL host is cloudqa.eagle.org, which may be a QA mirror. I have asked RES whether there is a public www.eagle.org path. If there is, it is swapped in; if not, the URL stays as RES verified it.

**Verdict: PASS (CQA), 2026-12-08, draft 04:18:25, 177 IDs.** Awaiting EIC sign-off.
- F1, resolved 2026-12-08 by RES: the public host is ww2.eagle.org, same path [V]. HTTP 200, and the SHA-1 is identical to the cloudqa copy. The same path on www.eagle.org returns 404. Swap the URL in Ch. 3 References, and in Ch. 2 if the ABS entry is there.
- F1 closed 2026-12-08: draft 04:19:49, 177 IDs, 0 duplicates. cloudqa returns 0 hits; ww2.eagle.org URL present ✓. PASS stands.
- Alignment delta, 2026-12-08, draft 04:26:20, 177 IDs: Leg 1 transfer by "the method the project defines [CHECK: author (D65)]" ✓. No other change. PASS stands.
- Notation pass 09:19:57 / 09:20:36: verified, with IDs, numbers and leftovers checked (see qa/ch10-report.md round 2). **PASS stands.**
- Audit-fix delta 10:40:59: verified. **PASS stands.**
- Restructure + central remap delta (2026-12-08 13:21:44): verified, see source-tracking.md. **PASS.**
