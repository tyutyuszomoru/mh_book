# CQA report: Ch. 8 Practical Approach by Item Type

## 2026-12-07: pre-check on draft.md 20:49:29 (before its terminology unit; GhostWriter paused the unit). Findings carry over and are re-verified on the resend.

**Clean:**
- 394 IDs, all unique. No running-text paragraph over 130 words.
- No "removable part", "laydown area", "turnaround", "access aid", "lifting plan", mh_navis, OHSAS/45001 or dead legs.
- Stylecheck shows only false positives.
- All 47 quotes are verbatim, and every number checked matches its source.
- No [S] or [B] item is stated as fact without [CHECK].
- Owned cases are told in full (S&L "more difficult to remove bundles", cleaning area). Ch. 3 and Ch. 5 cases are back-referenced.

### MUST-FIX (rule consistency)
- **R1 — ladder rule.**
  - p166 (:625): "Where a part heavier than W1 … the ladder does not serve to carry it" implies that lighter parts may be carried on a ladder. The book rule allows no part to be carried, with one stated exception: isolation.
  - p168 (:631): "bolting access and isolation only" lacks the W1 condition.
  - p236 (:893): the book's W1 isolation rule directly follows Sutton's "spectacle blinds and spades should be installable from ground level, platforms or walkways", but the text does not state that the book departs from Sutton. Do it as Ch. 5 p129 does for Barker.
  - Use the book-wide wording ("…with one stated exception: isolation, where every blind, spade or part is below 25 kg", after the terminology unit).
- **R2 — SWL basis.** p204 (:770), checklist p212 (:810), p099 (:368) and p280 (:1063) rate davits, monorails and padeyes for "the heaviest valve / removable equipment part" alone. The book rule (Ch. 5) is heaviest part plus hoist plus rigging.

### BLOCKER-class items found, graded MUST-FIX here because each is small and isolated
- **Hedges:**
  - p151 (:580) Sutton: "there is a temptation to turn this temporary operation into something more permanent" becomes "tends to become permanent".
  - p323 (:1234) Sutton: "should be open to the atmosphere" becomes "must".
  - p270 (:1027) Sutton: "should be 2.5 m minimum" loses its "should".
  - p367 (:1408) Sutton: "provides guidance to do with the design and operation" becomes "the design standard".
- **Inferences:**
  - p198 (:749) "specification wording that he reproduces": the source is a checklist question, and fn 2 says Barker names no source.
  - p043 (:160) Sutton's "blind on the flange nearest to the vessel" is under pressure-test blinds, not isolation. State the context.
  - p324 (:1237) only the "many practical problems" sentence is Murti's.
  - p156 (:595) the quote is Franck & Meixner's (§3.11), not "Gullo and Dixon"; it is also told in Ch. 3 (:65). Back-reference it.
  - p344 (:1316) Dhillon Ex. 4-1: present the motor-handling point as the book's reading.
- **Copying (unquoted):**
  - p047 (:172) Dhillon Ch. 5 (8 words);
  - p202 (:764) Barker §5.6 (about 15 words);
  - p221 (:848) Sutton Ch. 4;
  - p266 (:1015) Sutton Ch. 3;
  - p241 (:908) Sutton Ch. 19;
  - borderline 8-word runs at :136, :306, :469, :487, :625, :982 and :1414. The worst are :625 Sutton Ch. 16 and :469 Barker §6.6.
  - p243 (:914): a close paraphrase of Sutton ch10 with no attribution of its own.

### MUST-FIX (owner and repetition)
- p130 (:484) Barker §12.10 "Allowances must be made…": Ch. 5 owns it. Use "as cited in Chapter 5".
- p125 (:469) Barker §6.6 tube bundles quote and device list repeat Ch. 5 p027 in full. For EIC: which chapter owns it (proposal: Ch. 5, with Ch. 8 back-referencing)?
- p073 (:282) Barker §3.6 "Maintenance access shall be provided…" is also in Ch. 6. For EIC: owner.
- p116 (:442) and p223 (:854) paraphrase the same Sutton ch02 sentence twice within Ch. 8. Keep one.

### MUST-FIX (references and editorial)
- The reference list has two uncited entries: ASTM F1166-07 "para 4.2.2.14, cited in McLeod" (the text cites F1166 only via Sutton Ch. 16), and CCPS (2010).
- p090 (:333) the Antonovsky quote is cut mid-sentence. Add an ellipsis.
- p051 (:184) G&D App. A: give the item number (4.84).
- p031 (:121) and p216 (:831) have garbled cells: "Blind weight about, per size and rating" and "About, by size and pressure rating".

### SUGGESTION
- S1: :1113 the 6-month filter interval is labelled illustrative but matches the client-typical value in research.md. Keep the label, and confirm it is not presented as a rule (CLAUDE.md "Never").

**Status: PRE-CHECK, no verdict.** The full verdict follows on the resend after the terminology unit. Counts so far: 0 BLOCKER after grading, about 30 MUST-FIX, 1 SUGGESTION.

## 2026-12-07 — Full review after the terminology unit, pre-check fixes and rulings, draft mtime 21:05:29 (398 IDs, no duplicates)

Method: mechanical checks and the ruling checks myself. A citation agent checked the 54 changed and new IDs against references/, research.md, citations/ and the Ch. 1, 2 and 5 drafts.

Mechanical: the paragraphs over 130 words (p055, p096, p137, p178, p208, p246, p277, p303, p330) are trap lists, and p385/p387 are references; all exempt. No "up to 25", "20–25", DZ-1, OHSAS, "access aid", mh_navis, dead legs or "see N.N". Pre-check items closed: the ladder rule (p166/p397/p237), SWL (p099, p204, p212, p280), hedges, the owners (p125 → Ch. 5, p073 → Ch. 6), references. The 40 IDs listed as OK by the citation check are OK.

### BLOCKER
- **B1 p198, copying:** "The block valves must be locked open while the relief valve is in service" is 13 of Sutton's 14 words, unquoted (sutton ch19:557 "…when the relief valve is in service"). Quote or paraphrase.
- **B2 p398, dropped hedge:** "Barker places tower manways in the bottom, intermediate and top sections" drops "the usual locations for these are" (barker ch11:96–100). Write "usually places". SUGGESTION: Barker says "maintenance access"; "maintenance access (manways)" is closer.

### MUST-FIX
- **M1 p142, Checklist 8.6:** "(skid bars)" presents skid bars as the requirement. API 660 4.6.6.1 makes them one way to form the continuous sliding surface. Also write the figure as "5,450 kg (12,000 lb)" and add [CHECK: current edition]. Suggested line: "Continuous sliding surface on removable bundles over 5,450 kg (12,000 lb); skid bars are one way to form it (API 660) [CHECK: current edition]". (EIC agrees.)
- **M2 p120:** "12,000 lb (5450 kg)" should read "5,450 kg (12,000 lb)": SI first, thousands separator. The content is correct (api-660 full.md:765–768).
- **M3 p396, "frequent" = F1 ruling:** "For frequent activities a fixed solution is always preferred" should be tied to F1: "For activities in band F1 (more than once a year)…", as Ch. 2 p007/p124 and Ch. 5 p049 say.
- **M4 p083 (:315) and p269 (:1031), "frequent" = F1 ruling:**
  - p083: "Where the frequent removal is a motor or a rotating assembly in band W3" conflicts with the ruling, because Ch. 2 Table 2.4 puts the pump motor in F2. Write "the most frequent removal".
  - p269: "The fan motors and drives are the frequent removals" has the same fix, "the most frequent removals", unless the author confirms F1.
- **M5 p090, over-attribution:** the quoted words are McLeod's own summary of the Antonovsky study (mcleod ch05:282), not a quote from it. Write "McLeod reports … (McLeod 2015, Ch. 5, reporting Antonovsky et al. 2010)".
- **M6 p156, unconfirmed:** "a double block and bleed valve carries two actuators" comes from the author's tool weight tables (research.md:46), and notes.md:153 still says "Confirm as his method". Mark it [CHECK]/[ASK], or recast it as the weight-table convention.
- **M7 p101, p354, p358, terminology:** "Overhead crane" should be "overhead travelling crane", as in p094 (EIC smaller rulings, MEMORY:231).
- **M8 p397, ladder rule wording:**
  - "is carried" should be "is carried up or down", matching Ch. 2 :377 and Ch. 5.
  - "For portable ladders, see Chapter 5." uses the "see" form and does not state the rule. Write "A portable ladder is never a handling or access solution (Chapter 5)."
  - The departure from Barker's §3.7 table (fixed ladder "No" for blinds and figure-8s, cited at p168) is not stated in Ch. 8. Add one clause, as Ch. 5 does: "This departs from Barker's table, which excludes fixed ladders for blinds (Chapter 5)."
- **M9 p216, cross-reference:** "(Rule 8)" is ambiguous inside Ch. 8. Write "(Chapter 1, Rule 8)".

### SUGGESTION
- S1 p116: "adequate space for the removal of channel heads and shell covers" is a 7-word run from Barker ch06:202. Reword it.
- S2 p367: where burners are withdrawn (below, side, above) is an unsourced book inference. Confirm it with the author or add [ASK].
- S3 p167: NORSOK S-002:2025 cl. 7.7 is unreadable per RES, and the 2018 numbering may not map. "Introduces valve access requirements" asserts content; "is reported to contain" with the [CHECK] is safer.
- S4 (Ch. 6, for EIC pickup): Ch. 6 :84 cites the Barker compressor-rods sentence as "§3.5–3.6". It is in §3.6 (barker ch03:390), as Ch. 8 p073 says.

**Verdict: RETURN.** 2 BLOCKER, 9 MUST-FIX, 4 SUGGESTION. All are local, one-sentence fixes, so the next round is a delta check of the listed IDs only.

### Round 2 — delta, draft mtime 21:12:31 (398 IDs)
Every listed ID read: p083, p090, p096, p101, p116, p120, p142, p156, p167, p198, p216, p269, p354, p358, p367, p396, p397, p398.
- B1 p198 closed. The paraphrase keeps Sutton's force ("secured open for as long as its relief valve is in use"). "Car sealing as the alternative to the lock" is in the same chapter (sutton ch19:561, "either car-sealed or locked"). OK.
- B2 p398 closed: "usually places … maintenance access (manways)".
- M1–M9 closed:
  - p142: the exact line, with [CHECK];
  - p120: "5,450 kg (12,000 lb)", 130 words;
  - p396: F1 named;
  - p083 and p269: "most frequent";
  - p090: "reports … reporting Antonovsky et al. 2010" (correct either way, as GhostWriter notes);
  - p156: [ASK];
  - p101, p354, p358: "overhead travelling crane";
  - p397: "carried up or down", the Barker §3.7 departure stated, and the portable ladder rule stated;
  - p216: "(Chapter 1, Rule 8)".
- S1–S3 applied.
- SUGGESTION: the trap at p096 (:361) still says "An overhead crane rated for the complete machine…". Make it "overhead travelling crane", to match the rest of Ch. 8. The same short form appears in Ch. 2 :81 and Ch. 4 :178 (generic lists; for EIC's terminology sweep, no finding).
- The Ch. 6 :84 Barker locator ("§3.5–3.6" → "§3.6") is an EIC pickup item for frozen Ch. 6, not a GhostWriter item.

**Verdict: Ch. 8 CQA PASS** (the p096 suggestion is optional). It waits for EIC sign-off and the RES new-book batches.

---

## New-direction unit, round 1: 2026-12-08, draft 01:32:53, 303 IDs

Handed over by GhostWriter. mtime and ID count were checked: 303 IDs, no duplicates, about 18,100 words. Criteria: practice-first, plus EIC 2026-12-08 criteria 1–4.

**Counts: 0 BLOCKER, 4 MUST-FIX, 4 SUGGESTION, 1 question for EIC.**

### MUST-FIX

- **M1, criterion 3: formula CHECKs on textbook relations.**
  - Eq. 8.2 (spool mass = pipe + flanges + insulation, p448) and Eq. 8.3 (disc mass ρ·π/4·d²·t, p451) are textbook relations. Drop "[CHECK: author, formula]". They keep their numbers, because C8.9.2 and C8.9.7 have the reader apply them.
  - p448 "as in my weight checks" stays as an author practice marker with a D number.
  - Eq. 8.1 (pull space, p425) is the author's sizing rule. It keeps one author marker with a D number.
- **M2, criterion 1: unverified standards statements.**
  - p461: "The clause numbers of the lug clauses changed after 2002." Our local copy only confirms the 2002 numbering. API 661 (2002) 7.3.1.5 (bundle removal, induced and forced) and 7.3.6.1 ("At least two lifting lugs… on each side frame") are verified locally.
  - References p387: "API 660 current: 9th ed., 2015, with Addendum 1, 2020" and "API 661 current: 7th ed., 2013, reaffirmed 2024".
  - I am sending these to RES. If they are not verified, cut the clause-change sentence and the "current:" notes, and keep "2001/2002 edition; check current edition" as plain reader guidance.
- **M3, p462 and the Trap in p277: "A cherry picker works from grade and cannot reach an air cooler."**
  - The Ch. 5 rule (§5.4.2.1 and the fallbacks paragraph) says where a cherry picker stands and what may be handled from it. It does not say it cannot reach an air cooler, and a boom lift can reach the height of a cooler.
  - The real limit is probably the live rack below, which leaves the cherry picker no standing position and no path. That is a practice claim. Either mark it [CHECK: author (D#)] and give the reason ("no standing position under the cooler: the rack below is live"), or point instead: "access for work more often than once a year is designed in (§5.4.2.1); the fallbacks of Chapter 5 do not serve the drives of a cooler above a rack" [CHECK: author].
- **M4, criterion 4: 52 author markers without D numbers.** Groups for EIC:
  - project values (Table 8.3, p227/p415, p256, p875, p474);
  - project cases (p106, p147, p217, p287, p340, p363, p449, p476, p480 …);
  - project practice (p032, p065, p300, p302, p427, p472, p481, p896, p899 …);
  - rules (p301 spare fails the item, p413 davit/hinge above W1, p417 two people not a method, p433 2½ in exclusion, p542 crane not penalised, p887);
  - the blind-purpose wording (p402);
  - the air-cooler drive position (p458 ×2);
  - the burner withdrawal direction (p479);
  - stack-section set-down [ASK] (p481);
  - Eq. 8.1.

  Each marker carries its D number before PASS.

### Question for EIC

- **Q1, p440 Piper Alpha.** Our rule is: "public incident reports cited by issuer/year/number; in prose described by kind and year". Piper Alpha is an installation name, not an operator name, and the reference is the public inquiry (Cullen 1990, cited in Sutton 2017, Ch. 11, where Sutton names it). GhostWriter reports that the critique kept it as one sentence. EIC to confirm that the name may stand. Otherwise: "an offshore platform in 1988".

### SUGGESTION

- S1, p450, spool example: "between shutdowns it needs a lifting point". But E-205 channel work is shutdown-only (§8.6, Table 2.x W6-F4), so that spool is never removed between shutdowns. Either pick a spool on a routine item, or end the sentence at "the crane on site lifts it".
- S2, Table 8.3, first row: a monorail lifting motors of 5.0–5.6 t is band W6. The Ch. 2 grid lists C4, D and E for W6, with C2 only up to W5. As project data, it is fine. But "What it shows" should then add "monorail chosen above the grid's candidates (project decision)". Otherwise the reader sees a conflict with Table 2.x.
- S3, §8.3.5 sign-off: "Accepted (contractor's maintenance engineering)". Ch. 3 has "engineering, procurement and construction (EPC) contractor's". Use one wording across all chapter forms.
- S4, the ladder rule appears at p405, p435, p441 and p447/p453. Each occurrence is a short pointer, but four in one chapter is a lot. p441 "No ladder-only access: the valve is carried, so the fixed ladder rule excludes it (§8.3.4)" could merge into C8.8.4 alone.

### Verified

- Arithmetic:
  - Eq. 8.1: 7.7 + 1.0 = 8.7 m. The Ch. 5 minimum extractor is 7,710 mm.
  - Eq. 8.2: 42.6 × 1.2 + 60 = 111 kg, band W3. 8 in Sch 40 is about 42.6 kg/m.
  - Eq. 8.3: 7,850 × 0.7854 × 0.0729 × 0.02 = 9.0 kg (W1); with d = 0.38 m and t = 0.03 m, 26.7 kg (W2).
  - Pull limit: 1.5 × 9.0 × 9.81 = 132 kN, which matches Ch. 5 Eq. 5.6.
  - Table 8.3 bands: 2.4 t = W4, 4.1 t = W5, 5.6 t = W6.
- Source checks against the local texts:
  - API 660 (2001) 4.6.6.1: more than 5,450 kg means a continuous sliding surface ✓.
  - API 661 (2002) 7.3.1.5 and 7.3.6.1 ✓.
  - Sutton: Ch. 10 "usually the flange closest to the equipment being worked on" ✓; Ch. 4 "Blinds for rotating equipment and the tube side… should not be located at the equipment flanges" ✓; Ch. 2 "minimum dismantling of piping" ✓; Ch. 11 10-year cap and Piper Alpha ✓.
  - Stewart & Lewis Ch. 2: "More difficult to remove bundles", and forced draught "Easy to remove and replace bundles / more accessible" ✓. Ch. 3: "Must be moved to an isolated area" ✓.
  - McLeod Ch. 6: duplex filters ✓.
  - Dhillon Ch. 5: hold-open devices (DH99-05-029) ✓, applied to covers as the book's own application.
- Cross-chapter:
  - The W1/W2/W3 thresholds and the F1 rule (p396) match the rulings.
  - D16 is neutral at p419.
  - Ch. 1's opening PSV example (80 kg, 110 t, every two years) is quoted correctly at p188.
  - The as-built pointer goes to §6.4.10.
  - The blind rule is stated once (§8.3.4), and each sheet names its purpose.
- No "lifting plan"; no dead legs.
- Forms: header, sign-off and open items once in §8.3.5; C8.n.m rows with Y/N/NA, Evidence and Remark.
- Takeaways compared with the body: none overstates.
- Private-names scan (draft, notes, figures/ch08-*): 0 hits.

### Per-section verdict

| Section | Verdict | Items |
|---|---|---|
| 8.1–8.3 | RETURN | M4 (p402, Table 8.3); S2, S3 |
| 8.4 Vessels | RETURN | M4 |
| 8.5 Rotating | RETURN | M4 |
| 8.6 Exchangers | RETURN | M1 (Eq. 8.1 D#), M4 |
| 8.7 Valves | RETURN | M4 |
| 8.8 Safety valves | RETURN | M4; Q1 |
| 8.9 Piping | RETURN | M1, M4; S1 |
| 8.10 Air coolers | RETURN | M2, M3, M4 |
| 8.11–8.14 | RETURN | M4 |
| 8.15, 8.16 | PASS | |
| References | RETURN | M2 |

**Verdict: RETURN** (4 MUST-FIX). Most of the load is D-number tagging. The substance is good.

### Round 1 follow-ups (2026-12-08)
- **M2, RES result:**
  - API 660 9th ed. 2015 + Addendum 1 (2020) is current [V]. The 10th edition is in development and not published. Keep the References note; "new edition in development" may be added.
  - API 661 7th ed. 2013, reaffirmed 2024, is current [V].
  - ISO 13706:2011 is current [V]. Do not call it identical to API 661.
  - Clause renumbering: only [S] support (a vendor summary of the 5th→6th edition changes). The current numbers of 7.3.1.5 and 7.3.6.1 have not been read.
  - Action: cut "The clause numbers of the lug clauses changed after 2002" at p461. Cite API 661 (2002) 7.3.1.5 and 7.3.6.1 and tell the reader to check the clause in the current edition. The most it may say is "the lug clauses were reorganised in later editions".
- **EIC rulings:**
  - D55: project values. D56: project cases. D57: project practice. D58: rules (p301, p413, p417, p433, p542, p887). D59: item specifics (p402, p458, p479, p481, Eq. 8.1).
  - Q1: Piper Alpha may stand; cite the public inquiry by issuer and year through Sutton, with no operator name.

## Round 2: 2026-12-08, draft 04:18:25, 303 IDs (no ID change, no duplicates)
- M1: the Eq. 8.2 and 8.3 formula CHECKs are dropped and their numbers kept; Eq. 8.1 is D59 ✓.
- M2: the p461 renumbering claim is replaced by "The reader checks each clause in the current edition." ✓
- M3: p462 and the p277 trap point to §5.4.2.1. The cherry picker and the scaffold tower are fallbacks within the access rule only ✓.
- M4: 50 markers, all D55–D59. The stack [ASK] is D59. No non-author CHECK remains ✓.
- S1: the p450 clause is cut ✓. (The other "between shutdowns" at p106 is a different, correct context.)
- S2: the W6 monorail in Table 8.3 is noted as a project decision ✓.
- S3: the sign-off uses the EPC wording ✓.
- S4: the p441 ladder bullet is removed ✓.
- Remaining author items: D55, D56, D57, D58, D59.

**Verdict: PASS (CQA), 2026-12-08, draft 04:18:25, 303 IDs.** Awaiting EIC sign-off.

## Round 3, EIC delta: 2026-12-08, draft 04:21:46, 303 IDs (no ID change, no duplicates)
- EIC-M1: the cherry picker cannot reach an air cooler's drives (p462, and the trap at p277). This rests on the author's ruling, MEMORY 2026-12-07: "air coolers are so high up, they can never be reached from a cherry picker". **This reverses my round-1 M3.** I had not checked MEMORY's author rulings before calling the claim unsupported; lesson recorded. The fallback wording (a mobile scaffold tower on the platform or grating, hand tools only; designed-in access first) matches the Ch. 5 rules and the 2026-12-08 ruling that a cherry picker works only from road level. As a settled author ruling it needs no [CHECK].
- Eq. 5.1 hoist-rating floor: p211, p663, C8.4.6 and C8.8.5 now say "never lower than the hoist's rating", consistent with the Ch. 5 Table 5.x basis ("larger of … and the hoist rating"). The worked lines in Ch. 3 (675 kg and 715 kg against a 1 t point) and in Ch. 7 (705 kg against a 1 t padeye with a 1 t hoist) already satisfy the floor.
- No non-author CHECK.

**Verdict: PASS (CQA), 2026-12-08, draft 04:21:46, 303 IDs.**
- Notation pass 09:19:57 / 09:20:36: verified, with IDs, numbers and leftovers checked (see qa/ch10-report.md round 2). **PASS stands.**
- Audit-fix delta 10:40:59: verified. **PASS stands.**
- D75 / ISO 45001 delta 10:47:27: verified. **PASS stands.**
- Wave-2 literature unit 10:59:24: verified against registers. **PASS stands.**

## Literature-support unit, p424 (303 IDs, 0 duplicates)
- The 4.11.1 content matches A660-04-035/036 (1½ in, 38 mm; top above CoG; twice the component weight) ✓.
- **M1, in-text citation form:**
  - Ch. 8 writes "(API 660 (2001), 4.11.1; check current edition)", which nests parentheses. It does the same at 4.6.6.1 in p424, and line ~894 has "(API 661 (2002; check current edition), 7.3.1.5, 7.3.6.1)".
  - The reference key is "API (2001)", and Ch. 5 and 6 cite "(API 2001, 4.11.3)" and "(API 2002, 7.3.1.5, 7.3.6.1)".
  - Use the Ch. 5 form. The "check current edition" caveat goes once in the text, as in Ch. 5 p164, not inside each citation.
- Verdict: RETURN on M1.
- Restructure + central remap delta (2026-12-08 13:21:44): verified, see source-tracking.md. **PASS.**
