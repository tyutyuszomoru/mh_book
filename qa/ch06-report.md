# QA report: Ch. 6 Model reviews at 30, 60 and 90%

**Worker:** CQA · **For:** EIC (triage), GhostWriter

---

## 2026-12-07: GhostWriter unit, full chapter (draft.md 20:06:40; re-checked at 20:10:45 after the term replacement)

**Scope:** all 132 IDs of `chapters/ch06-model-reviews/draft.md`, plus notes.md.

**Checked against:**
- the brief;
- MEMORY (terms, beam-clamp rule, author rules of 2026-12-07);
- VOICE.md and the CLAUDE.md "Never" list;
- the signed-off Ch. 2 and the Ch. 1 rules;
- every citation against `references/`, including the chapter bylines;
- `tools/stylecheck.py`.

**Counts:** BLOCKER 6 · MUST-FIX 6 · SUGGESTION 4.
**Verdict: RETURN.**

### Verified (no finding)

- **Brief coverage:**
  - "model review", not "3D model review" (p003; the reason is [ASK] at notes:112);
  - the last point of important feedback (§6.3.2);
  - three stages with different jobs;
  - detailed checklists with entry criteria (Checklists 6.1–6.3, usable as-is with header fields);
  - "expensive and professional" (§6.3.1);
  - all four brief Traps are present.
- **Never list:** clean. "Preliminary lifting capacity calculation" is used; the study has a life cycle (as-planned → as-built, Ch. 7); no mh_navis.
- **Beam clamps:** p112 and Checklist 6.2 accept a beam clamp only at a prepared position.
- **Ch. 1 links:** Rules 1–9, §1.2.6 and §1.8 are cited correctly.
- **Ch. 2 links:**
  - §2.4.7, §2.4.8, §2.4.9, §2.5.2 and §2.5.3 are cited correctly;
  - P-201A takes C1 with a trolley, and FV-203 takes C1 with B3 as the alternative;
  - E-205 has a 9 t bundle and a pull space;
  - F-202 has a davit socket.
- **Terms:**
  - "as-planned" and "as-built" match MEMORY:53;
  - "laydown zone" throughout; "lay-down areas" appears only in the McLeod quote;
  - "removable part" has been replaced (0 left).
- **Quotes and attributions:**
  - all quotes are verbatim, including "sign‐off";
  - every number matches the source (1–2%, twelve members, 130/56/43%, six arguments; "60%" is McLeod's own word in Ch. 12);
  - every Gullo & Dixon byline matches (Ch. 2 Gullo; Ch. 3 Franck and Meixner; Ch. 4 Franck; Ch. 5 Gullo and Dixon; Ch. 12 Franck).
- **Hypothetical cases:** both McLeod Ch. 12 examples are correctly called hypothetical.
- **notes.md:** all Claude proposals carry an [ASK], including the entry criteria, the attendees, the "final" stage and the crane limit.
- **Takeaways:** 10; the first restates the output; terms are defined in the bullets.
- **Mechanical checks:** 132 IDs, no duplicates; stylecheck clean.

### BLOCKER

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| B1 | p027 | **McLeod boom-lift case (Ch. 6 now owns it, so it must be exact here).** (a) "boom lifts become unstable at horizontal reach": McLeod ch21:220 has "they **can quickly** become unstable and unsafe when the horizontal reach **exceeds relatively small limits**". (b) "permanent access **to equipment** had been designed in: stairs over piping runs, walkways and platforms": the source has "Permanent access **routes, including** stairs over piping runs, walkways, and access platforms", given because "Movement around the site was going to be difficult" (ch21:216). The routes were for movement around the site, and "including" has become a closed list. | Faithful paraphrase; dropped hedge |
| B2 | Trap p119 | "McLeod calls that assumption weak, **especially** on fast-tracked projects": ch16:116 has "Both of these assumptions in reality **can be** weak. **For example**, there are many situations in which projects are 'fast-tracked'…". | Dropped hedge; added emphasis |
| B3 | p033, p089 | **Barker, precision.** (a) §4.10: the draft says "the 90% material take-off **is** extracted … **at the end of** the 90% model review". The source has "**By** the end of the 90% model review a 90% MTO estimate **can be** performed" (ch04:1072). (b) §3.3: the draft says "certified vendor drawings usually **come** only in detail engineering". The source has "Final certified drawings are not usually **required** until the detail engineering phase" (ch03:120). The source is about when they are needed, not when they arrive. | Faithful paraphrase; dropped hedge |
| B4 | p025 | **Barker's review content is misrepresented.** (a) "in operator-specification wording that he reproduces without a source": Barker does not say this, and our own register marks the origin as inferred (`references/barker…/_review/settled.barker.md:337`). (b) "it has no item on the removal or handling of equipment … maintenance is not named": the §3.5 check list indeed has none. But the same §3.6 block requires "Maintenance access shall be provided to allow for dismantling of equipment… pull out reciprocating compressor rods and heat exchanger bundles" (ch03:388), and §3.5 says the plot plan "is also used by the client for safety, operator, and maintenance reviews" (ch03:378). "Barker's plot plan check list shows the gap" overstates the case. Restate it as the gap in the **check list**, and acknowledge the maintenance-access requirement. | Faithful paraphrase; unsourced inference stated as fact |
| B5 | fn 3 (p034), fn 4 (p049), p048, p057 | **Footnotes over-attribute Dhillon's sources.** fn 3: Hill (1970) and Carter (1978) are cited only for the **preliminary** review (ch02:174); the intermediate and final review paragraphs cite nothing, so "draws partly on". fn 4 and p057 ("takes the description of the chairman from … AMCP 706-196"): reference [13] is attached only to "the configuration manager leads the design review team" (ch02:234). The "not in a direct line of authority" factor (ch02:236) and the duties, including distributing the agenda (ch02:246), carry no reference. | Attribution |
| B6 | p056 | "Gullo states that the engineering and logistics elements responsible for maintainability must attend each design review". In §2.5 Gullo is describing **MIL-STD-470 programme task 9**: "The contractor's organization engineering and logistics elements responsible for implementing and executing the maintainability program must be present at each design review" (ch02:153). It is a historical programme requirement, not Gullo's general rule; say so. | Attribution (context) |

### MUST-FIX

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| M1 | p073 | **Cross-chapter repetition** (owners per EIC, 2026-12-07). p073 retells Barker's plot sequence (§3.5), which is owned by **Ch. 3** (p018 there). Reduce it to the point needed here, with "as cited in Chapter 3". Ch. 6 **owns** the McLeod boom-lift case (p027) and McLeod's scattered disciplines (p026), so those stay in full here; p039's "The case in §6.3.3" is a correct internal back-reference. | Author, 2026-12-07 (repetition rule); EIC owner list |
| M2 | p110 | The 60% finding is written as "The monorail … **no longer fits under it**". The signed-off Ch. 2 §2.5.3 gives a different reason: the 12 in line **crosses the monorail's travel path**. A beam below the line cannot give the 3.4 m stack, and a beam above it would carry the hoist chain and the motor into the line. Ch. 2's round 2 restated this explicitly ("the obstruction is the 12 in line crossing the monorail travel path, not hoist height"). Use the Ch. 2 reasoning. | Cross-chapter consistency with the signed-off Ch. 2 |
| M3 | Table 6.1 row 60-09, p111 | "Matrix condition 'gate in handrail'" for PSV-204. The signed-off Ch. 2 Figure 2.2 PSV-204 condition is "Barriered drop zone at grade". There is no gate condition in the matrix. Either record the finding under Rule 3 or the Ch. 3 transfer-point fall protection rather than as a matrix condition, or list "gate in handrail" for the Ch. 2 pickup. | Cross-chapter consistency; exactness |
| M4 | p092, p114, Checklist 6.3; vs Ch. 5 Table 5.1 | **The SWL basis is inconsistent between chapters.** Here the SWL covers "the heaviest part … together with the hoist and the rigging" (1 t for 700 kg). Ch. 5 rates on the heaviest part ("Not less than 700 kg"). The book needs one rule, owned by Ch. 5, from the author ([ASK]). This is the same finding as Ch. 5 M3. | Engineering exactness; consistency |
| M5 | p021 (136), p039 (135), p073 (134), p083 (131), p084 (133) | Over 130 words, and each splits cleanly. p021: the window / the two Franck quotes. p039: between-review practice / the ILS sign-off and the project option. p073: the state at 30% / Barker's sequence. p083: the central check / Dhillon's intermediate review. p084: the major findings / Sutton's check. | VOICE:74; EIC and author, 2026-12-07 |
| M6 | p073, p066 | Abbreviations not defined at first use: P&IDs (p073), and HFE inside the McLeod quote (p066). | house-style (abbreviations) |

### SUGGESTION

- **S1.** p058: "not by specialists" is broader than McLeod's "Many did not need an HFE specialist to spot them" (ch05:186).
- **S2.** p032: "the formal reviews of US defence acquisition". Franck and Meixner say "Some of the common formal design reviews that may apply to a product's design process" (ch03:110).
- **S3.** fn 1: "The value is a typical one from product engineering" is our gloss, not Dhillon's. "taken here as" would mark it as ours.
- **S4.** References: Barker's print year (2017; "first in print 2018") needs one decision for the whole book.

### Ch. 2 (frozen), for pickup only

- The "gate in handrail" condition: see M3.
- Trap :458 wording (EIC: known pickup item).
- No other Ch. 2 passage repeats a case owned by Ch. 3, 5 or 6. Ch. 5 correctly back-references Ch. 2 for HSG221 para 249 and Barker's §3.7 table.

### Verdicts

- **PASS:**
  - 6.1, 6.2;
  - 6.3.1, 6.3.2 (subject to M5);
  - 6.4.2–6.4.6 (except B5 at p048 and p057);
  - 6.4.7 (subject to M1, M5, M6);
  - 6.4.10;
  - 6.5.1, 6.5.2, 6.5.4 (subject to M4);
  - 6.7, 6.8 (subject to M4), 6.9;
  - References.
- **RETURN:**
  - 6.3.3: B1, B4;
  - 6.4 intro: B3(a), B5;
  - 6.4.4: B5, B6;
  - 6.4.9: B3(b), M4;
  - 6.5.3: M2, M3;
  - 6.6: B2.
- **Chapter: RETURN.**

---

## 2026-12-07: round 2 re-check (draft.md 20:16:39)

**Closed:**

- **B1:** p027 and its continuation are rebuilt from McLeod ch21:216–220. They restore:
  - "Permanent access routes, including…";
  - the movement-around-the-site reason;
  - "it was discovered";
  - "operations had not been consulted";
  - the verbatim hedge;
  - "designed for vertical access", which I checked at ch21:220.
- **B2:** the Trap quotes "in reality can be weak", with "for example".
- **B3:** both Barker hedges are restored: §4.10 "by the end … can be extracted", and §3.3 "not usually required".
- **B4:** the inference is dropped. Barker's "Maintenance access shall be provided…" requirement and the client's maintenance reviews are acknowledged. The gap is confined to the check list ("The requirement is stated; the check that it is met is not on the list").
- **B5:** fn 3 and fn 4 are narrowed to what Dhillon actually cites. The p057 pointer is removed.
- **B6:** Gullo §2.5.9 is framed as MIL-STD-470 task 9. "Former" is supported: MIL-STD-470 was superseded in 1983 (Gullo ch02:185).
- **M1:** p073 is reduced to the point needed, with "as cited in Chapter 3".
- **M2:** p110 now uses the signed-off Ch. 2 reasoning: the line crosses the travel path; 3.4 m stack; no beam below or above.
- **M3: withdrawn (my error).** Ch. 2 §2.5.2 (:422) does list "a gate in the handrail" as a davit condition. Only the Figure 2.2 cell omits it. Table 6.1 now cites "Davit condition … (§2.5.2)", which is correct. The Figure 2.2 cell is a Ch. 2 pickup item (GhostWriter has logged it).
- **M5:** every paragraph is 130 words or fewer.
- **M6:** HFE is defined before the quote. P&IDs no longer occur.
- **S1–S3:** applied.

**Still open:**
- **M4,** the SWL basis between Ch. 5 and Ch. 6, is held for EIC and the author. It does not block Ch. 6: the chapter states its rule consistently, and only the cross-chapter alignment is open.
- **S4,** Barker's print year, needs one decision for the whole book.

**Mechanical checks:**
- 141 IDs, no duplicates;
- "removable part" and mh_navis do not occur;
- stylecheck is clean.

**Verdict: Ch. 6 PASS (CQA)**, subject to M4. If the author's SWL rule differs from Ch. 6's wording, p092, p114 and Checklist 6.3 are re-checked. The chapter is signed off when EIC also passes it.

## 2026-12-07: pickup revision (draft.md 20:45:00; EIC unfroze for one revision)

Verified:
- p137: "as cited in Chapter 4".
- p091: "told in Chapter 5".
- Copy-scan paraphrases with their hedges kept: p018 "an estimate, which he attributes to some experts"; p028 with fn 2; p032 "may apply"; p033; p089 "usually".

### BLOCKER
- **R1 — p027 has lost its citation.** The rewritten McLeod case (permanent access routes removed at the 90% review; "operations had not been consulted") has no locator in the paragraph. p026 cites McLeod Ch. 21 for a different point (scattered disciplines). Add "(McLeod 2015, Ch. 21)" to p027.

### MUST-FIX
- **R2 — the ladder lines in Checklists 6.2 and 6.3 (:490, :516) contradict themselves.**
  - "No equipment part carried on a ladder; … isolation from a ladder only where every blind … is within W1" is contradictory, because a blind is an equipment part (ch02 p116).
  - Use Ch. 5's wording: "Ladders for bolting access; no equipment part carried up or down, with one stated exception: isolation, where every blind, spade or part is within W1 (up to 25 kg) (Chapter 5)".

**Verdict: Ch. 6 revision RETURN (CQA)** for R1 and R2.

**Re-check (draft.md 20:48:11):**
- R1: p027 has its locator back, (McLeod 2015, Ch. 21). Closed.
- R2: both checklist lines (:490, :516) now state "one stated exception: isolation … within W1". Closed.

**Ch. 6 pickup revision PASS (CQA).**

## 2026-12-07 — Terminology unit / rulings unit 2, draft mtime 21:06:59 (144 IDs, no duplicates)
- p090 monorail beam; p126/p127 "fixed ladder", W1 "below 25 kg": OK.
- p057, p066: the philosophy owner follows EIC reading (b). The client issues the client's philosophy, and exceptions are agreed between the two teams. Consistent with Ch. 7 p031/p195 and Table 7.1 row 3.
- p142 (new): the cherry picker / tower ruling is stated correctly (tower on grating, hand tools only; MEWP from grade, parts below 25 kg within the platform load; not interchangeable). OK.
- MUST-FIX p143 (author's position, "In my view…"): the framing words (common goal, sweet point, crossroad) are the author's. The clause "because every handling solution costs the project once and saves, or costs, effort and risk at every intervention", and the last sentence "The same holds for other maintainability studies that arise during design", are not in the ruling as relayed to CQA. In first person they put words in the author's mouth. Either show EIC's source (author dictation) or mark them `[CHECK: author wording]` for his review.
- SUGGESTION p143: placement. The paragraph sits at the end of §6.4.4 "Walk the Removals in the Model", which is a method step; the framing reads better in §6.1/§6.2 or as the lead of §6.4. Ch. 7 p031 points to "§6.4.4", so update that reference if it moves.
- p144 [ASK: anecdote]: correct, no invented case.
**Verdict: RETURN on p143 only** (the rest of the unit PASSes).

### Addendum — p143, mtime 21:10:37 (144 IDs)
- The unruled clause is removed. The last sentence now follows the author's words in MEMORY:227 ("where mechanical handling is the crossroad (and other maintainability studies that might arise)"). "Partners, not opponents" is in the ruling. The first-person content is now his. OK.
- MUST-FIX (one phrase, consistency with EIC reading b and Ch. 7 p031/p195): "The client's team issues the Mechanical Handling Philosophy before the project starts" should read "issues the client's philosophy before the project starts". In the book, "Mechanical Handling Philosophy" is the project document, Rev A–D, written by the EPC on the client's philosophy. As written, the sentence gives the project document to the client.
- Placement: left in §6.4.4, so the Ch. 7 p031 reference stays valid. This is EIC's call; no finding.
**Verdict: PASS after the one-phrase fix** (grep re-check only).

### Addendum — 21:10:58 (144 IDs)
p143 now reads "issues the client's philosophy before the project starts". **Ch. 6 unit PASS.**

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

## New-direction unit and alignment, round 1 (2026-12-08, draft 04:29:03, 180 IDs, 0 duplicates)

Read in full: §6.1–§6.9, the four forms C6.1–C6.89 and the References.

**Criteria 1–4.**
- Three markers, all for the author and all numbered: D72 (p171), D73 (p172), D16 (p141). No [ASK].
- No textbook relation carries a CHECK. Eq. 2.4, 3.1, 5.1 and 8.1 are cited from their chapters, not re-derived.
- The private-names scan of the draft, notes and figures/ch06-* is clean.

**Feasibility and alignment, all ✓:**
- p141: transverse beam of the rack's lowest tier, one shared padeye or two (D16); Eq. 2.4 gives 2.75 m needed against 4.30 m available (§2.5.3).
- p110: the 12 in line at 3.0 m crosses the monorail travel path. This matches Ch. 2 (lines 486 and 528).
- p109: the estimates are 450, 700 and 180 kg, the same as Table 2.x.
- p112: the beam is 2.5 m above FV-203, as in Ch. 2.
- p202: Eq. 5.1 gives max(725, 1,000) = 1 t. The vendor rotor at 680 kg plus 25 kg hoist and rigging is 705 kg, within the rating.
- p142: the cherry picker works at road level only, and the scaffold tower stands on grating and carries hand tools. This matches §5.4.3.1.
- p165 and p203: the route is 1.5 m wide (Eq. 3.1).
- p105 and p111: E-205 has a 6.0 m bundle and an 8.7 m pull space (Eq. 8.1). The bundle is 9 t, and calling it "estimated" at 30% fits that stage.
- Table 6.2 "Built incorrectly, or not kept free" matches Ch. 7 AB-06 and the wording in p164 and C6.83.
- The ladder rows C6.48 and C6.62 use the book-wide wording: bolting access, with the one stated isolation exception, W1 below 25 kg.

**Cross-references.** All §-targets exist: §1.2.6, §1.8, §2.4.5, §2.4.7–§2.4.9, §2.5.2, §2.5.3, §5.3.3 (D47), §5.4.2.1, §5.4.3.1, §5.4.3.2, §7.1.5, §7.1.6, §7.4.2, §7.4.3 (competent-person approval ✓), §7.5.4, §7.5.5 (first-use examination ✓; the review point is set by the project ✓), §7.5.7, §7.5.8 and §7.6.3. The figure specs ch06-1, ch06-2 and ch06-3 exist.

**Citations.** Every GD21 locator is checked against the register, with no misattribution:
- §12.3.5 (milestones; preparation, conduct and actions time);
- §3.3.2;
- §3.3.3;
- §3.11 (sign off proposed design changes);
- App. A items 9.6 and 2.9;
- §4.2.2.2;
- §5.8;
- §2.5.11;
- §12.3.6 ("should produce no surprises");
- §12.5.

The Franck and Meixner attributions match the register's chapter-author notes. No register note is cited as a source's words.

**Style.** stylecheck gives only false positives: the backtick file names at lines 82 and 357, and the three numbered CHECKs. Numerals follow the house style: words for one to three, numerals from 4.

### SUGGESTION
- S1, p149, is 131 words, just over the 130-word limit. The sentence "Under this reason the review checks two things…" can start its own paragraph.
- S2, the Checklist 6.4 sign-off (p201), reads "Prepared (maintenance engineering)", while the other three forms say "EPC maintenance engineering". If this is on purpose, because the operating organisation may prepare it after handover, keep it. Otherwise align it.
- S3: C6.62 repeats C6.48 word for word. At 90% it could read "No fixed ladder added or changed since 60% that breaks the ladder rule…", which makes it a check of the late details. This is optional; the repeat is not wrong.

**Verdict: PASS (CQA), 2026-12-08, draft 04:29:03, 180 IDs.** Awaiting EIC sign-off.
- Suggestions delta, 2026-12-08, draft 04:32:40, 181 IDs, 0 duplicates:
  - S1 applied: p149 is now 93 words and the new p204 is 38 words. No paragraph is over 130 words.
  - S2 applied: all four sign-offs read "Prepared (EPC maintenance engineering)".
  - S3 applied: C6.62 now reads "…in breach of C6.48 (§5.4.3.2)". The § pointer keeps the row usable on its own.
  - No unnumbered marker. **PASS stands.**
- Audit-fix delta 10:40:59: verified. **PASS stands.**
- Wave-2 literature unit 10:59:24: verified against registers. **PASS stands.**

## Literature-support unit, C6.49 (p183, 181 IDs)
- The C6.49 text matches A660-03-001..004 (cl. 3.1.1 h, i, s–t) ✓. The API (2001) reference entry is present ✓.
- Rule renumbering in p183 (C6.46 → Rule 7, C6.47 → Rule 8) ✓.
- **PASS.**
- Restructure + remap delta (13:22:02): RETURN on M2 (p041/p047/p061/p069 'Step N:' lowercase); S1 p031 wording. See source-tracking.md.
- M2 re-check (13:25:24, 173 IDs, 0 duplicates):
  - p041, p047, p061 and p069 are capitalised.
  - S1 is applied in a shorter form: p031 is 129 words and reads correctly.
  - Nothing else changed.
  - **PASS.**

## D79 unit (Table 6.1 form, closing rule; Ch. 9 T9), 2026-12-08

**Received:**
- Ch. 6 at 19:13:57 (176 IDs, 0 duplicates; new p205, p206, p207).
- Ch. 9 at 19:13:18 (150 IDs, 0 duplicates).
- author-asks.md at 19:13:57.

**Checked and correct:**
- Source match: p205 and the p206/p063/p207 cells match the RES [A] note (ch06 research.md, "Real project review documents"):
  - both parties sign;
  - typical findings;
  - "vendor" status;
  - 30% findings closed or tracked before 60%;
  - views at the finding and at close-out.
- No client wording, project facts or 50 kg. The "50 kg" grep hits are 450 kg, and were already there.
- Private-terms scan: 0 hits.
- Table 6.1 against §6.4:
  - 8.7 m pull space = p111 ✓;
  - 60-07/08/09 Closed at 90% = p114 ✓;
  - the existing cells are unchanged.
- All three findings are Middle, which fits the p064 definition (a rule breach that blocks a removal) ✓.
- D79 row: lists p205 and p064, the two marker IDs ✓. Listed under "Method statements in your voice" ✓.
- Ch. 9 C9.19 matches p048 ✓.
- Stylecheck: the only new flags are the D79 markers. The flags at l.70 and l.352 were already there.

**MUST-FIX**
- **M1 — p205 and p069 disagree.**
  - p205 says: "The 30% findings are closed, or tracked with their status, before the 60% review proceeds".
  - p069, a few paragraphs later in the same section, says: "the next review is not held until each of them is closed, or carried with a reason".
  - The condition differs ("tracked with status" against "carried with a reason") and so does the gate ("proceeds" against "not held").
  - Fix: align p205 to p069, e.g. "...are closed, or carried with their status and a reason, before the 60% review is held (Step 6)".
- **M2 — p064 is now 150 words (it was 122).** The new criticality sentence takes it over 130.
  - Fix: split it at "Below that, a project may rank…", so the ranking and criticality part becomes its own paragraph.
- **M3 — Ch. 9 p048 is now 177 words (it was 118).** It carries two ideas.
  - Fix: split it at "Each study also passes a quality check.", which starts the quality-check idea.

**SUGGESTION**
- S1: p205 writes the status as "vendor" (lower case, in quotes), but Table 6.1 p206 lists "Open, Vendor, Closed". Use one form.
- S2: Ch. 9 p048 cites Ch. 6 twice: "(§6.3.4, Table 6.1)" and then "(Chapter 6, §6.3.4)". The second can go.

**Verdict: RETURN** on M1–M3.
- **EIC ruling on the D79 RETURN, 2026-12-08:**
  - The p205 sentence on 30%→60% is deleted, because it is client practice. This closes M1.
  - M2/M3: split or cut. Only split paragraphs get new IDs.
  - S1 (use "Vendor") and S2 (one Ch. 6 citation) are accepted.
  - CQA will verify when GhostWriter hands the unit back.

### D79 re-check, 2026-12-08

**Received:**
- Ch. 6 at 19:15:18: 177 IDs, 0 duplicates, new p208.
- Ch. 9 at 19:15:06: 151 IDs, 0 duplicates, new p184.
- author-asks.md at 19:15:11.
- p208 and p184 are above every ID in my snapshots. Neither ID is reused.

**Findings:**
- **M1 closed by EIC's ruling.** The 30%→60% sentence is gone from p205, and no prose repeats it. C6.24 ("closed, or carried with a reason and a due review") was already there and matches p069.
- **M2 PASS.** p064 is 70 words and the new p208 is 80. The D79 marker moved to p208, and the D79 row points to p208.
- **M3 PASS in length.** p048 is 105 words and p184 is 64.
  - **MUST-FIX (new, from the split):** the run-in label of p048 still reads "Findings and quality.", but the quality idea has moved to p184. Every other paragraph in §9.3.5 carries a label, and p184 has none.
  - Fix: relabel p048 "**Findings.**" and give p184 "**Quality check.**". This is a text-only change with no new IDs.
- **S1 PASS:** "Vendor" now matches in p205 and the p206 header.
- **S2 PASS:** p048 cites Ch. 6 once.
- The D79 row points to p205, p206, p063, p207, p208, Ch. 9 p048 and C9.19. The markers are in p205 and p208 ✓.

**Ch. 6: PASS.**
**Ch. 9: RETURN** on the label fix only.
- D79 unit, 2026-12-08: Ch. 9 label fix PASS; with the Ch. 6 PASS at 19:15:18, the D79 unit is at CQA PASS.
