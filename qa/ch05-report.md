# QA report: Ch. 5 Lifting devices and access aids

**Worker:** CQA · **For:** EIC (triage), GhostWriter

---

## 2026-12-07: GhostWriter unit, SKELETON (draft.md 20:03:59; re-checked at 20:10:45 after the term replacement)

**Scope:** the skeleton, under EIC's rule: structure, brief coverage, cited literature and [ASK] slots, not finished prose. All 76 IDs and notes.md.

**Checked against:**
- the brief;
- MEMORY (beam-clamp rule at :48, terms, author rules of 2026-12-07);
- the signed-off Ch. 2 and the Ch. 1 rules;
- every citation against `references/`;
- for HSE, EEMUA, ASME, Havtil and LOLER: research.md, REFERENCES.md and `citations/`;
- `tools/stylecheck.py`.

**Counts:** BLOCKER 5 · MUST-FIX 6 · SUGGESTION 4.
**Verdict: RETURN** (source fidelity; the structure itself passes).

### Verified (no finding)

- **Beam-clamp rule:** applied everywhere.
  - p026: prepared position, structural work with an owner, a schedule entry, the clamp as portable gear.
  - p046: portable gear in the store.
  - p049: HSG221 para 249, back-referenced to §2.4.5.
  - p064: FV-203 alternative B3.
  - Trap p068: EIC's wording "They will use a beam clamp, so nothing to do."
  - Checklist and Takeaway.
  - No unprepared clamp is presented as a handling solution.
- **Ch. 2 links:**
  - sub-classes B1–B4, C1–C4 and E2 match Table 2.4;
  - §2.3.2, §2.3.3, §2.4.5, §2.4.7, §2.4.8 and §2.5.2/2.5.3 are cited correctly;
  - LP-201 and LP-203 match the signed-off Figure 2.2 (C1 padeyes; the two-point rigging is carried).
- **Ch. 1 links:** Rule 5 and Rule 6.
- **Structure:**
  - the template is in order (5.1–5.9, References);
  - the Step 1–5 headings are noted in notes:190;
  - §5.4.6 Scaffolding exists as the author asked.
- **Brief coverage:** device types, design needs, rating and marking, inspection, permanent vs portable, scaffolding and interfaces are all present.
- **[ASK] slots:** every open brief item has its [ASK] in notes.md "Open items" (notes:78–98, :166–181). The draft carries no inline markers, which follows the Ch. 1–3 practice.
- **Quotes and locators:**
  - all quotes are verbatim;
  - all locators are correct, including McLeod Fig. 6.3 and every Gullo & Dixon §;
  - all chapter authors are named correctly;
  - Dhillon's handbook dates are correct (AMCP 706-133 from 1976, AMCP 706-134 from 1972).
- **Non-local sources:**
  - HSG221 paras 231, 243, 244, 249–251 and 258, and LOLER, are all [V] in research.md;
  - EEMUA 101 and ASME BTH-1 are footnoted as "clauses not read";
  - the Curole reference is honestly marked "number unconfirmed".
- **Mechanical checks:**
  - "removable part" has been replaced (0 left);
  - no mh_navis;
  - 76 IDs, no duplicates;
  - stylecheck shows only the "para. NNN)." false positives.

### BLOCKER

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| B1 | p016 | **Curole et al. via McLeod.** (a) "The reported saving was over $200,000": McLeod ch05:208 has "This **and other changes** suggested by the HFE specialist, resulted in cost savings **estimated** to be in excess of $200,000". The draft drops "estimated" and gives the whole saving to the cylinder change. (b) "After a human factors review": the source says "Through HFE intervention", not a review. | Faithful paraphrase; dropped hedge (cqa-role) |
| B2 | p018, Trap p068 | **Boom lifts.** "boom lifts become unstable at horizontal reach": McLeod ch21:220 has "they **can quickly** become unstable and unsafe when the horizontal reach **exceeds relatively small limits**". The Trap "access removed at the 90% model review was replaced by boom lifts" reads as if the replacement happened; it was challenged and reversed before construction. (The case also moves to Ch. 6; see M1.) | Dropped hedge; meaning changed |
| B3 | p055, Trap p068, Takeaway p074 | **McLeod on scaffolding** (Ch. 5, n. 21, ch05:445). (a) "scaffolding is hired by duration": the source has "**usually** hired". (b) "much 'temporary' scaffolding … has become permanent access": McLeod gives no quantity ("It is salutary to consider the amount and costs of…"), so "much" is the draft's word. The Trap's and the Takeaway's present tense turn it into a general rule. (c) "The construction manager": the source has "the project's construction **engineering** manager" (ch05:351). Cite the locator as Ch. 5, n. 21. | Faithful paraphrase; dropped hedge |
| B4 | p031 | "Barker lists exchanger bundle removal loads … taken as half the weight of the tube bundle, **as a typical value**". Barker §12.6 (ch12:294, 305) lists it as a must-allow item: "the following must also be allowed for: … Exchanger bundle removal loads (half weight of tube bundle)". "Typical" is not Barker's word. This is the same pattern as Ch. 3 B5 and the Ch. 2 round 2 correction. | Faithful paraphrase |
| B5 | p056 | "It is not generally required on a proper scaffold": Sutton ch14:446 has "Properly constructed scaffolds (**only when working inside the guardrail system**)". The condition is dropped. This matters for exactness, because a worker outside the guardrails needs fall protection. | Dropped condition |

### MUST-FIX

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| M1 | p018, Trap p068; p036 | **Cross-chapter repetition** (owners per EIC, 2026-12-07). The McLeod boom-lift case is owned by **Ch. 6**: cut it from §5.3.2 and the Trap, or reduce it to "the case is told in Chapter 6". The Sutton Ch. 14 hoist-areas point (p036) is owned by **Ch. 3**: write "as cited in Chapter 3". Ch. 5 **owns** Barker §12.10 (p027, p034), Dhillon's guides, stops and tracks (p035) and Gullo §10.2.2 on the CoG (p037), so these stay in full here. | Author, 2026-12-07 (repetition rule); EIC owner list |
| M2 | p060, p037 | **Context shifts.** (a) p060 calls Gullo & Dixon §5.7 "the general principle" for lifting devices. The item is "Packaging, handling, and storage" (ch05:382) and concerns how the product is packaged, shipped and stored. Say "In a product context, Gullo and Dixon…" or drop it. (b) p037 puts Dixon's "the center of gravity should be clearly marked" under lifting points. The source bullet is about stability ("The lower the center of gravity, the more stable the item will be", ch10:119). Since Ch. 5 now owns this quote, give its context: "for stability, Dixon asks…". | Faithful paraphrase (context) |
| M3 | Table 5.1, Step 3 p065; vs Ch. 6 p092, p114 and Checklist 6.3 | **The SWL basis is inconsistent between chapters.** Ch. 5 rates the padeye on the heaviest part ("Not less than 700 kg"). Ch. 6 rates it on "the heaviest part … together with the hoist and the rigging" (SWL 1 t for the 700 kg rotor). The book must state one rule for what a lifting point's SWL covers, and Ch. 5 owns it. Ask the author ([ASK]); do not invent a margin. | Engineering exactness; cross-chapter consistency (CLAUDE.md, orchestrator role) |
| M4 | p031 (131), p038 (136), p070 (137) | Over 130 words, and each splits cleanly. p031: load basis / structure load case. p038: pull holes / the stuck-bundle sequence. p070: structural, layout and electrical demands / vendors and scaffolding. | VOICE:74; EIC and author, 2026-12-07 |
| M5 | p018, p055 | CAPEX and OPEX are not defined at first use. | house-style (abbreviations) |
| M6 | notes.md :84, :181 | Superseded entries ("the draft uses topics", "keeps topic headings") contradict notes:190 and the draft (Step 1–5 headings). Strike them through; do not delete them. | EIC rule (stale notes struck through) |

### SUGGESTION

- **S1.** p014, p036: "swing path" / "in its swing" is an inference. McLeod says that the arm "regularly struck the light fixture" (ch06:172).
- **S2.** p035: Dhillon *cites* AMCP 706-133 for "guides, stops, and tracks"; he does not quote it. "citing" would be exact.
- **S3.** References:
  - the Havtil entry has no date, and the HSE thorough-examination leaflet has no year;
  - Barker is "2017 (first in print 2018)" in the source header, which needs a decision once for the whole book.
- **S4.** Brief Traps not yet in §5.6: "monorails that do not reach the item or the laydown point" (only a Checklist line) and "devices nobody can inspect without scaffolding" (only text, p047). Both are held for the author at notes:95, so this is a reminder, not a finding.

### Verdicts (skeleton)

- **PASS:**
  - 5.1 (subject to M3);
  - 5.2;
  - 5.4.1, 5.4.3, 5.4.4, 5.4.5, 5.4.7;
  - 5.5 (subject to M3);
  - 5.7 (subject to M4);
  - 5.8;
  - References.
- **RETURN:**
  - 5.3: B1, B2, M1, M5;
  - 5.4.2: B4, M1, M2, M4;
  - 5.4.6: B3, B5;
  - 5.6: B2, B3, M1;
  - 5.9: B3;
  - notes.md: M6.
- **Chapter: RETURN.**
EOF
---

## 2026-12-07: round 2 re-check, skeleton in the current structure (draft.md 20:17:54)

**Closed:**

- **B1:** "estimated" and "This and other changes" are restored, and the HFE intervention wording is correct. The new wording, however, raises R2-1 below.
- **B2 and M1:** p018 is a one-sentence pointer ("is told in Chapter 6"). The boom-lift Trap is cut. Sutton's hoist areas now read "as cited in Chapter 3" (p036). Barker §12.10, Dhillon (guides, stops, tracks) and Gullo §10.2.2 are kept in full, as EIC's owner list says.
- **B3:**
  - "construction engineering manager" is corrected;
  - "usually hired" is restored;
  - "much" is gone;
  - the locator is n. 21;
  - the Trap and the Takeaway point to the note instead of stating a general rule.
- **B4:** "must also be allowed for", with no "typical". Checked against Barker ch12:294.
- **B5:** the scaffold exception now carries its condition, "only when working inside the guardrail system". Checked against Sutton ch14:444–446 ("Fall protection is not generally required in the following situations").
- **M2:** §5.7 is framed as a product context (p060). §10.2.2 is framed for stability, with both sentences quoted (p037).
- **M4:** every body paragraph is 130 words or fewer (79 IDs, no duplicates).
- **M5:** CAPEX, OPEX and HFE are defined at first use.
- **M6:** notes :84 and :181 are struck through.
- **S1 and S2:** applied. p014 and p036 now say "struck", and Dhillon is "citing" AMCP 706-133.
- **Rules:**
  - beam-clamp rule intact (Table 5.2, p026, p049, Trap, Checklist, Takeaway);
  - "removable part" and mh_navis do not occur;
  - stylecheck shows only the "n. 21)." false positive.

**Still open:** M3, the SWL basis (Ch. 5 vs Ch. 6), is held for EIC and the author.

**New:**

| ID | Where | Finding | Class | Rule |
|----|-------|---------|-------|------|
| R2-1 | p016 | **Source text copied without quotation marks.** "This and other changes suggested by the HFE specialist resulted in cost savings estimated to be in excess of $200,000, and in a safer maintenance process" is McLeod's Curole extract almost word for word (McLeod ch05:208: "This and other changes suggested by the HFE specialist, resulted in cost savings estimated to be in excess of $200,000, and resulted in a safer maintenance process"). Either mark it as a quote, or paraphrase it (e.g. "The HFE changes on this project, this one among them, were estimated to save more than $200,000 and made the maintenance safer"). | BLOCKER | CLAUDE.md "Source texts" (never copy their text; short quotes only, marked) |
| R2-S1 | p055, Trap :228 | "'temporary' scaffolding … that in reality has become permanent access" carries McLeod's phrase "in reality has become" with only "temporary" in quotation marks. Quote the phrase, or reword it. | SUGGESTION | Same rule (borderline: short phrase) |

**Verdict:**
- **PASS** (skeleton, current structure) once R2-1 is in, checked by grep. M3 stays open.
- The restructure to "Lifting Devices, Scaffolding and Other Aids" will be a new QA unit once EIC confirms it.

### Re-check of R2-1 (draft.md 20:18:38)

- **R2-1:** closed. p016 is now paraphrased ("The HFE changes on that project … were estimated to save more than $200,000 …"); no source sentence is copied.
- **R2-S1:** applied. p055, Trap :228 and Takeaway :272 now read "has in practice turned into permanent access".
- **Mechanical checks:**
  - 79 IDs, no duplicates;
  - nothing over 130 words except the reference list;
  - stylecheck shows only the false positives ("258)." and "21).");
  - the US spellings are inside quotes.

**Verdict: Ch. 5 skeleton PASS (CQA)** in the current structure.
- M3 (the SWL basis) stays open for the author.
- The restructure to "Lifting Devices, Scaffolding and Other Aids" will be a new QA unit.

## 2026-12-07: RESTRUCTURE unit, "5 Lifting Devices, Scaffolding and Other Aids" (draft.md 20:34:37, notes.md 20:33:52)

Scope: the full draft (p001–p128), checked against the brief (title and structure, author 2026-12-07), MEMORY:202–206, Ch. 2 Table 2.4 and §2.5, and the owner lists. A citation agent checked every quote and claim against references/, the HSG221 and L113 extracts, the res-cards and settled.md.

**Mechanical checks: clean.**
- 128 IDs, all unique; the old IDs are kept.
- No running-text paragraph is over 130 words.
- Terms: no "removable part", "access aid", "lifting plan", mh_navis or "turnaround". The one "laydown area" (:292) is inside a Sutton quote.
- Stylecheck: false positives only ("in fact", "six" and "tons" are inside quotes; the mixed spelling comes from proper names).

**Structure: matches the author's decision.**
- Parts A, B and C have equal rank.
- Load testing is in Step 3.
- Tube bundle extractors have their own section (§5.4.3.4).
- Trolleys and skates point to §3.4.7.
- The OSHA 125% figure is absent.
- The sub-classes in Tables 5.1 and 5.2 match Table 2.4 and ch02:42 ("B4 with D1" for E-205).
- The SWL basis (p087, p065, Trap, 5A, Takeaway) follows the author's rule, and LP-201 at 1 t matches Ch. 6.
- The beam-clamp rule matches §2.4.5.

### BLOCKER
- **B1 — p124, Barker's blinds row against the author's W1 rule (answer to GhostWriter's question: yes, they conflict).** Barker §3.7 (verified) gives "Fixed Ladder: No" for all blinds and figure-8s, whatever their weight. The author allows isolation from a ladder where every blind is within W1 (MEMORY:206). The text puts the two side by side without saying that the book's rule is less strict than Barker's. Fix: state the difference explicitly, for example "Barker's table is stricter: it excludes fixed ladders for all blinds and figure-8s", and add `[ASK: author to confirm that the W1 rule stands against Barker's table]`.
- **B2 — copying (GhostWriter's own scan covers some of these; listed here so none slips):**
  - p016 Curole "the work could be done from the top of the riser arm at waist level, with no temporary structures, scaffolds or overhead work". The source is McLeod ch05:208.
  - p055 and the Trap at :380 (and :461): McLeod n. 21 "scaffolding is usually hired and paid for according to how long it is needed … consider the amount and costs of" is unquoted near-verbatim. **This one is not in GhostWriter's scan list.**
  - p110 Sutton "used to transfer equipment and supplies between service boats and offshore facilities".
  - p078 Stewart & Lewis "extremely difficult, if not impossible, to remove by normal methods", "pulling on the lugs and screwing in jacking bolts", "pulling on eyebolts threaded into the tube sheet".
- **B3 — dropped hedges (HSG221 is guidance and says "should").**
  - p077 "must not be rated lower than the hoist". The source, para. 231, says "should not be of lower rated capacity".
  - p040 "are designed to", where para. 243 says "should be designed".
  - p042 "requires … clearly marked", where para. 244 says "should".
  - p035 "requires mechanical end stops", where para. 250 says "should be fitted".
  - p032 "Franck … recommends support structures strengthened": the source says only that a margin "is advantageous. Such factors might include … beefed-up support structures". Use "lists among the factors that make a margin advantageous".
- **B4 — inferences stated as fact (pattern c).**
  - p056 "Sutton, on a US basis": Sutton does not say so, and he gives the threshold in metric.
  - fn 4 "the two values are rounded and follow US practice": our inference. Keep only "Sutton gives 5000 lb or 2250 kg per person attached; these are the source's values, not a rule of this book".
  - p078 "follow one fouled bundle through every method tried" and p127 "The account is a single example": the source gives a general procedure ("the last resort is to…"), illustrated with at least two exchangers (Fig. 3.82, "yet another exchanger"). Reword as a procedure, not as one case.
  - p014 "McLeod uses this single example": he gives three examples, Figs 6.1–6.3. Use "one of three examples".
- **B5 — unsupported claim and altered quotes.**
  - p054 Havtil guidance to §13: "serviceable without temporary equipment" has no support. The [V] record reads "Work sites should be serviceable without scaffolding or ladders". Quote that.
  - p101 BS EN 280-1 quote altered: the source has "(MEWP, see 3.1)". Use an ellipsis or quote correctly.
  - p101, p053 and p028: the quotes for BS 8460, BS EN 12811-1, BS EN 280-1 and BS EN 13155 come from BSI catalogue pages, not from the standards (BS 8460's text is marketing copy). Attribute them to the publisher's summary, as fn 2 does for EEMUA, or paraphrase the scope with that note.

### MUST-FIX
- **M1 — p124, p125 and Checklist 5C contradict each other.**
  - p124 "acceptable for bolting access and for isolation, where no equipment part is carried" and 5C "no parts carried up or down a ladder" conflict with p125, which allows blinds up to W1 (a blind is carried).
  - Per MEMORY:206: a ladder is not acceptable when parts are carried, and serves bolting access; isolation is the stated exception where every blind, spade or part is within W1.
  - Apply the same wording in p124, the Trap "Parts carried on a ladder" and 5C.
- **M2 — repetition, owner Ch. 3.** p109 quotes Sutton "Lifting beams, crane and fork-lift truck access, and laydown areas should be located…" in full. Ch. 3 owns it (MEMORY:205; told at ch03:155). Use "as cited in Chapter 3" and keep only the lifting-beam point.
- **M3 — near-duplicate paragraph.** p121 (Back to the drawing board) repeats p117 (Interfaces) almost sentence for sentence: extractor pull space from layout and piping, staging from layout and civil, allowance in the structure; MEWP ground; ladder → platform. Cut p121 to the design consequence, or refer back to §5.4.4.
- **M4 — references.**
  - ASME B30.20 has no edition (the register has B30.20-2025).
  - ILO C152 Art. 22 wording is to be checked on NORMLEX (card note): add `[CHECK]`.

### SUGGESTION
- S1: p049 restates HSG221 para. 249 as Ch. 2 states it (ch02:279). Use the standard phrase "as cited in Chapter 2" and keep only the device-level point.
- S2: "a very common aid to maintenance and an extension of it" appears in p003, p053 and the Takeaways; "three main parts of equal rank" appears in p003 and p020. Keep one of each.
- S3: ISO 14122-4 cl. 4.2.3 h has an ISO preview only; keep the `[CHECK]`.

### Open items (known, not failed): 31 [ASK] slots and 1 [CHECK], as listed in notes "## Restructure (2026-12-07)".

### Verdicts per section
| Section | Verdict |
|---|---|
| Opening, 5.1, 5.2 | PASS |
| 5.3 Why bother | RETURN (B2 p016, B4 p014) |
| 5.4.1 Part A | RETURN (B3 p032/p035/p040/p042/p077) |
| 5.4.2 Part B | RETURN (B2 p055, B4 p056 and fn 4, B5 p053 and p054) |
| 5.4.3 Part C | RETURN (B1, M1, M2, B2 p078/p110, B4 p078/p127, B5 p101) |
| 5.4.4 Interfaces | PASS |
| 5.5 On site | PASS |
| 5.6 Traps | RETURN (follows B2 :380, M1) |
| 5.7 Back to the drawing board | RETURN (M3) |
| 5.8 Checklist | RETURN (M1, 5C) |
| 5.9 Takeaways, References | RETURN (M4) |

**Verdict: Ch. 5 restructure RETURN (CQA).** Counts: 5 BLOCKER, 4 MUST-FIX, 3 SUGGESTION.

**Addendum, cross-chapter (found during the Ch. 9 check):**
- **M5, tag mismatch.** Ch. 5 tags the P-201A padeye LP-201 (Table 5.1, p063, p065). Ch. 7 (Figure 7.2, §7.6.2, AB-05) and Ch. 9 (§9.5) tag the same padeye PE-201A, at SWL 1 t, serving the motor and the rotor.
  - Use PE-201A in Ch. 5.
  - LP-203 for FV-203 has no counterpart elsewhere; align its prefix (PE-203).
- EIC (2026-12-07) agrees B1 and M1: keep the explicit Barker-vs-W1 statement and the [ASK] until the author answers.

## 2026-12-07: restructure round 2 (draft.md 20:45:58)

All restructure-round items are closed:
- **B1:** p124 makes isolation within W1 the stated exception. The new p129 quotes Barker's table, states the departure ("This book departs from the table on that point") and holds an [ASK] to the author, as the author decided ("Keep my rule, name it").
- **B2:** p016, p055, p110, p078 and p127 are real paraphrases. Quotes stay marked.
- **B3:** HSG221 "advises … should" (p077); p032 Franck "lists … among the factors".
- **B4:** p014 "one of three examples (Figs 6.1–6.3)"; p056 and fn 4 inferences removed; p078 "illustrate it with photographs of at least two exchangers".
- **B5:** p054 Havtil now quotes the [V] text and carries [CHECK]. p101 EN 280-1 is exact. All BSI quotes are attributed to "BSI's summary … publisher's summary" (p053/:209, p101, p298).
- **M1:** p124, p125, the Trap, 5C (two lines) and the Takeaway are consistent.
- **M2:** p109 is a back-reference to Chapter 3.
- **M3:** p121 is reduced to a back-reference to §5.4.4.
- **M4:** B30.20-2025 is in the references; ILO Art. 22 carries [CHECK].
- **M5:** there is no "LP-20" left; PE-201A and PE-203 are used throughout.
- **New p133** (Dhillon Ch. 7, Instability): checked against dhillon ch07. It is a faithful paraphrase, and the quote "it is advisable to mark the equipment's center of gravity and jacking points" is verbatim. As owner, Ch. 5 tells it in full; Ch. 3 p064 back-references it.

Mechanical checks: 133 IDs, all unique; no running-text paragraph over 130 words; no "removable part", "access aid", "turnaround", "lifting plan" or mh_navis. The remaining "requires" are not HSG221 "should" items: Barker's own "must", OSHA, ILO and HSG221 para. 258 (verified OK by the citation agent).

The Takeaway heading "Scaffolding costs money for as long as it stands" is new wording, flagged for the author. Not a CQA item.

**Verdict: Ch. 5 PASS (CQA).** Open items: [ASK] slots and [CHECK] markers (ISO 14122-4, Havtil §13 wording, ILO, Dhillon AMCP attribution).

## 2026-12-07 — Research unit (21:02:57) + cherry picker / tower delta, draft mtime 21:08:49 (167 IDs; p139 retired, not reused)

Method: mechanical checks myself. A citation agent checked every changed and new ID in the unit list (notes.md:430) against research.md, cards and references/, on the 21:07:57 text. I read the delta paragraphs (p049, p054, p068, p074, p109, p123, p128, p137, p138, p140, p141, p149, p167) at 21:08:49.

Closed by the delta (my items 1–8 of 21:0x): "access aid" is gone; the belt-check example and p139 are gone; F1 wording is identical at p049, p074, p122, p136 and p138; p141 and p158 carry [CHECK: author to confirm]; the tower half of the ruling is in p149 and Checklist 5C; the traps and Takeaway are updated. ID count is unique and the lengths are OK.

Accepted, no finding: p138 "oil and gas practice generally prefers fixed scaffolding to a MEWP". This is the author's stated practice (MEMORY:215). It is marked as his and kept apart from the regulations ("no regulation ranks…"), so it does not conflict with the access ruling, which concerns legal ranking only.

### BLOCKER
- **B1 p054 (Havtil guidance §13):** the text in quote marks, "Work sites should be serviceable without scaffolding or ladders", is not verbatim. The [V] research line (ch01 research.md:16; cards/scaffolding.md:265) reads "without **temporary equipment such as** scaffolding or ladders". Quote it verbatim, or drop the quote marks and paraphrase. (notes.md says "paraphrases and does not quote", which contradicts the draft.)
- **B2 p109 (Sutton 2017, Ch. 2):** "located so as to limit lifting and swing load damage" is 9 words of Sutton's sentence with one word changed, unquoted (references Sutton ch02:216 "minimize"). The case is owned by Ch. 3 and is already back-referenced. Either quote the short phrase verbatim or paraphrase clearly ("placed where a lift or a swinging load cannot damage equipment").
- **B3 p167 (Basco n.d.):** "the gasket and packing contact surfaces should be protected" is a 9-word unquoted copy (research.md:227). Quote it or rephrase it.
- **B4 p123 Checklist 5C:** "pull limit set from the exchanger and its supports" is a requirement whose only source is research inference [B] (research.md:183, 247). Its source paragraph p165 carries `[CHECK: research inference; no source states the rule]`, and the [ASK] in p116 is still open. Carry the [CHECK] into the checklist line, or hold the line until the author answers.
- **B5 p168 (API 661, 2002, 7.3.1.5):** the dropped hedge. The clause's "unless otherwise specified by the purchaser" is missing (api-661 full.md:2966), and "removable without removing platforms" is stated in general terms where the clause gives it for induced draught. Restore both.
- **B6 p146:** "Where no clear boom path exists, the location is given fixed access" is research [B] (research.md:764), stated as a book rule without [CHECK]. Mark it `[CHECK]` or make it the author's rule after he confirms it.

### MUST-FIX
- **M1 p140 / p074, self-contradiction:** p140 says "a cherry picker may carry equipment parts … No equipment part is lifted with the MEWP itself", and p074 says "A cherry picker never lifts a part itself and carries only parts below 25 kg". Carrying a part in the basket is lifting it, so the reader meets a contradiction. Say what is meant: "The MEWP is never used as a crane: nothing is slung from the boom or the basket" (which is what OSHA's line supports).
- **M2 p149, ambiguous pronoun:** "a tower can stand on grating, while a cherry picker works from grade. It is climbed by internal ladders" — "It" grammatically refers to the cherry picker. Write "The tower is climbed by internal ladders…".
- **M3 p138, cross-reference form:** "(see "Towers and scissor lifts")" breaks the cross-reference rule (no "see"). Use "(§5.4.3.1, Towers and scissor lifts)" or move the sentence into p149.
- **M4 p167, locator:** "release the extractor for the next bundle" comes from the MAUS Mef Express HT catalogue p. 21 = MAUS n.d.-a, not n.d.-c (research.md:213).
- **M5 p161, uncited sources:** "Light frames lifted into place by a crane, and stationary extractors" and the truck-mounted type come from sources that are neither cited nor listed (Idrojet/Calder pull-and-push, MAUS Mef Fixed NAVY/ShopIN, MAUS Mef TT 23, the Peinemann truck page; research.md:86, 90–95). Cite them and add them to References, or cut the types.
- **M6 p067, trap intro:** it says "the two ladder traps … follow from the rules …; the others are documented in the literature". The new traps "Parts above W1 planned in the basket" and "A tower and a cherry picker treated as interchangeable", and "A portable ladder planned as access", rest on the author's rules, not the literature. Update the list (now 3 ladder/access traps plus the 2 MEWP/tower traps), adding §5.4.3.1.
- **M7 p150 (ASME B16.48):** "gives the dimensions of spectacle blinds, spades and spacers" overstates it. The standard tabulates the figure-8, and spades and spacers are "similar to" its ends (research.md:480). The raised-face and handle effects are [B] (research.md:591, 593) and need [CHECK].
- **M8 p151 (HSG253 para. 41):** "provision should be made for attaching…" drops what is provided, "lifting beams suitable for attachment of portable lifting appliances" (research.md:626). Write "fixed beams for attaching portable lifting appliances"; this also keeps clear of the "lifting beam" term.
- **M9 p163 (Calder 2015):** "Its rated bundle weight falls with height" turns one vendor product line into a general fact. Write "can fall with height" and keep the attribution to the vendor.
- **M10 p148:** "apply with more force on a small, exposed deck" is [B] (research.md:789), stated as fact; the [CHECK] covers only the next sentence. Extend the [CHECK].

### SUGGESTION
- S1 p137: the Havtil §13 quote is verbatim as RES verified it [V] (havtil.no, Facilities Regulations §13 2nd subsection; English translation unofficial). The [CHECK] can close with "(unofficial English translation)". Keep the "national rule" framing; it is not a once-a-year threshold.
- S2 p128: ILO C152 Arts 22(1) and 23 agree with the RES check [V, ILO ITC mirror]. Keep the [CHECK] until NORMLEX is read.
- S3 p125: ISO 11228-1:2021 is named but has no reference entry. Either add it, or say "(basis in Chapter 2)" without naming the standard.
- S4 p084 "a real potential for a fatal accident" (7 words, McLeod ch06:236) and p147 "a plan for rescuing someone from a MEWP" (7 words, HSE): both are just below the copying threshold. Reword them.
- S5 p144: IPAF records netting only, so "netting or sheeting" should be "netting".

**Verdict: RETURN.** 6 BLOCKER, 10 MUST-FIX, 5 SUGGESTION. Everything listed is a local, one-sentence fix. The ruling content of the delta is right, apart from M1–M3.

### Round 2 — return fixes, draft mtime 21:12:16 (167 IDs, no duplicates)
I read every listed ID: p054, p067, p074, p084, p109, p123, p125, p138, p140, p144, p146–p151, p161, p163, p167, p168. All prose paragraphs are ≤130 words.
- B1 closed: p054 quotes the verified Havtil core verbatim, with "unofficial English translation".
- B3–B6 closed: p167 Basco paraphrase; p123 and p146 [CHECK] added; p168 API 661 hedge and the induced-draught limit restored.
- B2, p109: the copying is closed, but the new paraphrase has two problems (see below).
- M1–M10 closed:
  - p140 "never used as a crane: nothing is slung from the boom or the basket", and the parts rule is the author's;
  - p149 "The tower is climbed";
  - p138 cross-reference;
  - p167 locators;
  - p161 types cited, with Idrojet and MAUS n.d.-d in References (:648, :661);
  - p067 rule-based traps listed;
  - p150, p151, p163 and p148 fixed as asked.
- S1–S5 applied.

**MUST-FIX R2-1 p109** (two points in one sentence):
- **Hedge strengthened.** Sutton says "so as to **minimize** lifting and swing load damage"; the paraphrase says "placed where a lift or a swinging load **cannot** damage equipment". Minimising is not excluding. Write "placed so that lifts and swinging loads do as little damage as possible to equipment, above all equipment that needs regular maintenance".
- **Terminology.** The paraphrase reintroduces "lifting beams" for Sutton's layout beams. In this book "lifting beam" is only the below-the-hook spreader, and Ch. 3 p151 reads Sutton's beams as fixed beams. Write "the provisions for lifting, crane access and laydown areas", as the 21:02:57 text did, or "fixed lifting beams (in this book's terms, monorail beams or structural beams with lifting points)".

Note for RES and CARD: the unquoted Havtil wording in ch01 research.md:16 and cards/scaffolding.md:265 ("scaffolding or ladders") differs from the verified text ("scaffolding, ladders, etc."). They should align their files.

**Verdict: PASS after R2-1** (one sentence; I will grep it rather than re-review). Part C and the ruling content are now consistent with Ch. 1, 2, 6, 8 and 9.

### Addendum — p109, mtime 21:13:35
"…placed so that lifts and swinging loads do as little damage as possible to equipment, above all equipment that needs regular maintenance (Sutton 2017, Ch. 2)." This keeps Sutton's "minimize", drops "lifting beams" and is 129 words. R2-1 closed. **Ch. 5 CQA PASS.** It waits for EIC sign-off and the RES new-book batches.

### Unit — Havtil stair-ladder guideline, mtime 21:17:47 (168 IDs, no duplicates; p169 is new)
- p105: the quote "For permanent solutions, stair ladders should be chosen over vertical ladders" is verbatim, as RES verified it [V] (qa/source-tracking.md). It keeps the "should" hedge, is framed as national guidance with an unofficial translation, and carries the [CHECK] as EIC asked. "Both are guidance; the ladder rules of this book follow" keeps it apart from the book's rule. 75 words.
- p169: split off unchanged except for "Sutton lists". The cross-references §2.4.7 and §5.4.1.2 are unchanged.
- Ch. 3 and Ch. 8: no back-reference is needed. Ch. 8 p397 already points to Chapter 5. Ch. 3 does mention a fixed ladder (p100, rigging a transfer point), contrary to GhostWriter's note, but not the choice of stairs over a ladder, so no back-reference is needed there either.
**Verdict: PASS.**

## 2026-12-07 — New-direction (practice-first) unit — draft.md 23:36:07, 186 IDs

Baseline: 21:17:47, 168 IDs. Read in full. Checked against all prior rules, critique items 4, 8a, 8b and 3c, VOICE.md "Equations and worked numbers" and "Checklists as forms", the practice-first criteria, and consistency with Ch. 2 (CQA PASS 23:24:40) and Ch. 4 (CQA PASS 23:25:04).

**Verified correct**
- Arithmetic:
  - Eq. 5.1: 700 + 15 + 10 = 725 kg → 1 t (72.5% used).
  - Eq. 5.1 for PE-203: 200 kg.
  - Eq. 5.2: 2 × 90 + 20 + 36 = 236 ≤ 250 kg; a third part makes 254 kg.
  - Eq. 5.3: 450 / (2 sin 60°) = 259.8 kg.
  - Eq. 5.4: 450/1.4 = 321 kg → 0.5 t leg.
  - Eq. 5.5: 2.0 t and 3.5 t.
  - Eq. 5.6: 1.5 × 9.0 × 9.81 = 132.4 kN.
  - p165: 1.5 × 22 × 9.81 = 323.7 kN.
  - p162: 125 + 21 = 146 t.
  - p119: 9.0 + 0.3 + 1.0 + 6.0 = 16.3 t (6.0 t is within the Peinemann 5–13.5 t range).
- Equations are numbered, sourced or [CHECK: author, formula], with symbols and units. The β convention (to the horizontal, as in Eq. 2.5) and the conversion 90° − β are stated. The worked inputs are labelled illustrative.
- Rulings applied:
  - access rule home §5.4.2.1 (p136), with "never erected at one place more often than once a year";
  - cherry picker at grade, parts below 25 kg by hand, nothing slung (p140, p183, C5.25);
  - tower on grating with hand tools only;
  - never interchangeable;
  - O&G practice of preferring fixed scaffolding kept apart from the legal ranking (p183/p137);
  - ladder rule with the W1 isolation exception (p124/p125);
  - portable ladder never (p126);
  - SWL basis (Eq. 5.1);
  - lifting beam below the hook only (p108).
- Critique 4 closed: no deck point load for the cherry picker; C5.26 has no "or deck". Critique 8a closed: "once a year" appears in p212 (rule), p136, Figure 5.2, C5.17 and one Takeaway only. Critique 8b closed: hook load stated once in the body (p162).
- API 660 (2001) and API 661 (2002) years kept, with the current editions named.
- Forms: header; Part A per-device rows with a device grid; Parts B and C with Y/N/NA, Evidence and Remark; open items; sign-off.
- The anecdote slots A9–A11 are out. No section depends on an empty anecdote slot.
- Private-names scan (both lists) on draft, notes and figures/ch05-*: clean. No paragraph over 130 words (p177 is a numbered list).

**BLOCKER**: none.

**MUST-FIX**
- M1 p063 (:501) and Table 5.1 PE-201A row (:25) — inconsistent with Ch. 2 on D16. GhostWriter's note says this wording is "held neutral until D16", but it is not neutral. "share one padeye on the pipe rack beam above the pump" and "Pipe rack beam above P-201A … serving both parts" give the one-padeye answer and a third position ("above the pump"). Ch. 2 now says (p136, p144, p009): a padeye positioned so that each part hangs plumb, one shared or two [CHECK: author (D16)], each rated for the heavier part it serves. Align it: "The example takes one padeye shared by motor and rotor; if D16 gives two, each is rated by Eq. 5.1 for the part it serves". Table 5.1 location: "Pipe rack beam at P-201A, positioned so that each part hangs plumb (D16)".
- M2 p049 (:212) — the F1 rule without its qualifier. "For activities in frequency band F1, more often than once a year, a fixed device is preferred wherever it is possible" omits "where a device is needed (above W1)", which Ch. 2 now carries at p007, p010, p083 and C2.13 (critique fix). Add it.
- M3 p035 (:133) against p175 (:115) and C5.10 — internal contradiction. p035: "One monorail serves one item, in the direction of its removal: a single beam between two pumps lifts both at an angle". p175: "on a group of drums, one monorail on the top platform can serve the top elbows of several vessels". C5.10: "One device per item". Reconcile, for example: "one monorail per item where the item is removed along it, as for a pump; a monorail along a row of vessels can serve several top elbows where each lift is vertical under the beam". Align C5.10 to match.
- M4 p119 (:528) — false cross-reference. "a hook load of … 16.3 t, checked at both radii in Chapter 4". E-205 is not in the Ch. 4 example: Ch. 4 works E-301/E-307 on another unit, with a 5.0 t extractor. Write "checked at both radii by the method of Chapter 4". Also: Ch. 4 now makes the hook block a property of the crane class (p127). Say "a hook block of 1.0 t, illustrative for the crane class (§4.5.2)".
- M5 p113 (:432), p078 (:462), p127 (:465) — digest prose (new criterion: MUST-FIX where a paragraph is mainly a summary of a source). p113 is three Stewart & Lewis quotes with one closing book sentence. p078 and p127 retell Stewart & Lewis's stuck-bundle sequence ("Stewart and Lewis give a sequence … In the case they show … The last resort is…"). GhostWriter kept this content on instruction. The finding is the form, not the content: state the sequence as the book's own short procedure, with the end citation and at most one short quote, and keep the safety point (chains round the shell, people clear, a slow pull). EIC to rule if the instruction was to keep the retelling.
- M6 p115 (:441) against p164/p199 — two numbers for "bundle removal loads", side by side and not reconciled. Barker sets the structure's bundle removal load at "half the weight of the tube bundle" (§12.6). API 660 designs the exchanger's fixed support and pulling points for 150% of the bundle weight, and Eq. 5.6 limits the pull to that. A reader cannot tell which load goes to structural. Add one clause saying what each value applies to (platform or support structure allowance against exchanger support and pulling points), and which one the load case of p070 sends to structural, or [CHECK: author].

**SUGGESTION**
- S1 p205 — the sling is sized for the motor (450 kg) only, but PE-201A also serves the 700 kg rotor. With the same sling, 700 / 1.4 = 500 kg per leg: exactly the 0.5 t leg, with no reserve. Say which part the sling is for, or size it on the heavier part.
- S2 p174 — the quote "Undefined maintainability result[s] in unsafe ideas" has no attribution. Add "(survey report, author's practice)", as the other cases are described.
- S3 p203 "frequent coating inspection" — "frequent" is reserved for band F1. Use "regular".
- S4 Checklist C5.23 and C5.43 are [ASK] rows inside the form, so the form is not usable as-is until they are answered. Keep them tracked on author-asks.
- S5 p028 Table 5.1 E-205 row: two of the three remaining cells are [ASK]. This is fine, but the row reads as unfinished in the output table. Consider "to be confirmed" with the asks kept in notes.

**Per-section verdicts**
- Opener: PASS
- §5.1: RETURN (M1)
- §5.2: PASS
- §5.3: PASS
- §5.4: RETURN (M2, M3, M5, M6)
- §5.5: RETURN (M1, M4)
- §5.6, §5.7: PASS
- §5.8: PASS, with C5.10 to follow M3
- §5.9: PASS
- References: PASS

**Counts:** 0 BLOCKER, 6 MUST-FIX, 5 SUGGESTION. **Unit: RETURN.**

### Round 2 — draft.md 23:42:59, 186 IDs (no ID changes)

- M1 p063 and Table 5.1: closed. Neutral on D16; the example takes the shared case, with [CHECK: author (D16)]; the location reads "positioned so that each part hangs plumb".
- M2 p049: closed ("wherever a device is needed (above W1) and it is possible").
- M3 p035 and C5.10: closed. One per item removed along the beam; a shared beam only where each lift is vertical under it. This is consistent with p175.
- M4 p119: closed ("illustrative for the crane class (§4.5.2)", "by the method of Chapter 4").
- M5 p113, p078, p127: closed. Paraphrase, a 4-step escalation with an end citation, one short quote.
- M6 p115: closed. Barker's half-bundle allowance applies to the platform and its structure; the API 660 150% applies to the exchanger support and pulling points; both go to structural, with [CHECK: author].
- S1 p205: done (700/1.4 = 500 kg = 0.5 t, just met). S2 p174: done, with [CHECK]. S3 p203: done.

**New in round 2: paragraph length (MUST-FIX, rule "over 130 words to be avoided unless necessary"). The fixes pushed four paragraphs over:**
- R2-1 p035: 133 words. Move "Where a lift needs swing control…" into a new paragraph, or into p176.
- R2-2 p063: 141 words. Split after the D16 sentence; Steps 1 and 2 go to their own paragraph.
- R2-3 p115: 152 words. Split after the crane sentence. The two-load clause plus Barker's platform allowance quote become their own paragraph ("Bundle removal loads").
- R2-4 p205: 153 words. Move the Eq. 5.5 coefficient sentence and the rotor check into a new paragraph.
(Splits need new IDs via desk.py. Existing IDs are not changed.)

**Verdicts round 2**
- §5.1, §5.2, §5.3: PASS
- §5.4: RETURN (R2-1, R2-3)
- §5.5: RETURN (R2-2, R2-4)
- §5.6–§5.9, References: PASS

**Counts:** 0 BLOCKER, 4 MUST-FIX (length only). **Unit: RETURN.**

### Round 3 — draft.md 23:43:51, 190 IDs (new p214–p217; no existing IDs changed; no duplicates)
- R2-1 to R2-4: closed. p035 110 words (+ p214), p063 65 (+ p216), p115 63 (+ p215), p205 90 (+ p217). Each new ID directly follows its parent. No prose paragraph is over 130 words.

**All sections PASS. Unit: CQA PASS, new-direction unit, 23:43:51, 190 IDs.** Open for the author: D16, Eq. 5.2/5.3/5.6 author formulas, the practice [CHECK]s, the p115/p215 load split [CHECK], and the remaining [ASK]s on author-asks.

### Round 4 — EIC line-by-line delta — draft.md 23:44:52, 190 IDs
- EIC-M1, Takeaway 5 (p074): closed. "…and load tested where the competent person requires it", in line with p088. The other Takeaways were checked against their body paragraphs (new rule): none states its rule more strongly than the body.
- EIC-S1: EEMUA is expanded at its first prose use (p040, :167). Table 5.2 uses the short form before it, which is acceptable in a table.

**All sections PASS. Unit: CQA PASS, 23:44:52, 190 IDs.**

---

## Reopen round 1 (after BookCritique round 2): 2026-12-08, draft 04:21:50 → tagging delta 04:23:17, 191 IDs

ID integrity: p128 is retired and not reused. p218 and p219 are new. There are no duplicates, and 41 paragraphs changed (diffed against GhostWriter's backup). Criteria: EIC 2026-12-08, criteria 1–4.

**Counts: 0 BLOCKER, 1 MUST-FIX, 2 SUGGESTION, 1 question for EIC.**

### Verified
- **Eq. 5.1 with the floor.** max(W_p + W_h + W_r, SWL_hoist).
  - The first term is the author's rule (MEMORY, SWL basis).
  - The floor is HSG221 para. 231 and the structure load list is para. 28; both are [V] in research and notes.
  - p179 states that capacity is compared with capacity, so there is no double counting of the hoist mass.
  - PE-201A: max(725, 1000) = 1000 kg ✓. "Rotor and rigging 710 kg within the 1 t hoist" is right: the hoist's own mass is not on its hook.
  - PE-203: max(200, 500) = 500 kg ✓. Table 5.1 (p007) agrees.
  - The "73%" statement is cut ✓.
  - Consistent with Ch. 3 (675 and 715 kg against 1 t), Ch. 7 (705 kg against 1 t) and Ch. 8 (p211, p663, C8.4.6, C8.8.5).
- **Design vs test factors** (p180, p195). 1.5/1.25/1.1 are named test coefficients; the design factor comes from BTH-1 or EN 1991-3. The cross-pointers are right: p180 (§5.4.1.3) → §5.4.3.3, and p195 (§5.4.3.3) → §5.4.1.3 ✓. The BS 2853 percentages are cut ✓.
- **E-205.**
  - Pull space 8.7 m by Eq. 8.1 (p119, p115), consistent with Ch. 8 and with the Ch. 7 bundle length of 6.0 m.
  - Hook load 9.0 + 0.3 + 1.0 + 6.0 = 16.3 t, with a 1.0 t hook block for the 100 t class (§4.5.2) ✓.
  - Pull limit 132 kN ✓.
- **Cherry picker at road level only** (author ruling 2026-12-08): applied at p183, p138, p143, p117, p212, the p068 trap, Takeaway 7, C5.25 and C5.26 ✓. Offshore is an [ASK] (p148) ✓.
- **Sources.**
  - BS 1139-6:2022 [V]: research :665/:691 shows the BSI catalogue, where 2021 is the draft for comment. GhostWriter is right; EIC has accepted.
  - ISO 12944-2:2017 ✓.
  - HSE 2024 with URL ✓.
  - ASME B16.48-2025 has no weight tables ✓.
  - NORSOK S-002:2025+AC:2026 [V status] (research :354) ✓.
  - API 660/661 "current" notes ✓, as settled for Ch. 8.
- **D47 at p174** is the single telling of the survey case; Ch. 7 points to it ✓.
- **D16 at p063 and p007** is neutral ✓.
- **Takeaways vs body.** Takeaway 4 (SWL never below the hoist rating) and Takeaway 7 (cherry picker at road level) match the body ✓.
- **Markers** at 04:23:17: every author marker carries D60–D63, D4, D16, D35, D36 or D47, or a 5.x ask. There is no non-author CHECK.

### MUST-FIX
- **M1, criterion 3.**
  - Eq. 5.2 (basket load: the sum of masses ≤ rated load, p187) and Eq. 5.3 (sling leg load T = W/(n sin β), p190) are textbook relations. Drop "[CHECK: author, formula (D35)]" at p187 and p190.
  - They keep their numbers, because C5.25 and C5.36 apply them.
  - D35 narrows to Eq. 5.6, the pull limit drawn from the API 660 1.5 factor, which is the author's derivation. Its markers at p165, p199 and C5.41 stay.
  - EIC to update the D35 row in author-asks ("Eq. 5.2, 5.3, 5.6" → "Eq. 5.6").

### SUGGESTION
- S1, p219, ILO C152 Arts 22(1) and 23(1). research :1323 records the wording as [S] (Oslo treaty library; NORMLEX blocked); :1307 has the same text. The quote "at least once in every 12 months" is short and matches. I am asking RES for a [V] read on NORMLEX or the ILO PDF; this does not block.
- S2: C5.41 carries a [CHECK] inside a checklist form row. Forms are meant to be usable as they stand. Keep the marker on Eq. 5.6 in the body (p199) and drop it from the form row.

### Question for EIC
- Q1, criterion 4. Six markers carry "5.x" ask numbers (5.12, 5.13, 5.19, 5.21, 5.29, 5.37) rather than D numbers. Does a 5.x row in author-asks count as a "D number" for the record, or should they be given D numbers?

**Verdict: RETURN on M1 only.** It becomes PASS once the two formula CHECKs are dropped (S2 at GhostWriter's discretion).

## Reopen round 2: 2026-12-08, draft 04:24:06, 191 IDs (no ID change, no duplicates)
- M1: the formula CHECKs at p187 (Eq. 5.2) and p190 (Eq. 5.3) are dropped, and both equations keep their numbers ✓. D35 now sits only on Eq. 5.6 (p165, p199), 2 occurrences ✓.
- S2: C5.41 has no marker, so the form is usable as it stands ✓.
- No non-author CHECK remains.
- Open, non-blocking: S1 (RES [V] read of ILO C152) and Q1 (EIC: 5.x asks vs D numbers).

**Verdict: PASS (CQA), 2026-12-08, draft 04:24:06, 191 IDs.** Awaiting EIC sign-off.
- S1, RES 2026-12-08: NORMLEX returns 403 and the ILO PDF path returns 404, so the wording stays [S] (Oslo treaty library). The article numbers are right. Art. 23(1) "at least once in every 12 months" is verbatim. The Art. 22(1) paraphrase matches ("a part" for "any part"; this is fine as a paraphrase). CQA recommendation to EIC: either a human reads NORMLEX (link in qa/source-tracking.md) and confirms, or p219 turns the Art. 23(1) quote into a paraphrase ("at least once a year"). Not blocking.
- EIC rulings, 2026-12-08:
  - C152: option (b). Art. 23(1) is paraphrased as "at least once a year", with the article number and no quote. GhostWriter to apply; CQA greps after.
  - D35 is narrowed to Eq. 5.6 on the author-asks sheet.
  - Q1: 5.x and 7.x asks count as numbered author items under criterion 4.

## Alignment delta: 2026-12-08, draft 04:26:20, 191 IDs (no duplicates)
- p007 (Table 5.1) and p063: on the transverse beam, with one shared padeye or two (D16), each rated by Eq. 5.1 ✓.
- p216: beam load case; Eq. 2.4 worked in §2.5.3 (2.75 m and 4.30 m); D65 ✓.
- p219 ILO: "at least once a year (ILO 1979, Art. 23(1))". There is no quote, per EIC option (b) ✓.
- p177, the list of 8 checks at 135 words: accepted as a list.
- **New finding, R3-1 (criterion 4). My own miss at the earlier PASS: I counted only CHECK markers.** The chapter holds **30 [ASK] markers with no D number or 5.x ask number**: p007 ×3, Table 2.4 descriptions ×2, load tests, scaffolding ×4, offshore MEWP, boom-lift definition, hot work, MEWP design, spectacle blind, light blinds from a ladder, rope access, H-beams, cages, movement tools, multi-leg chains, extractor ×5, discipline ownership, illustrative entry, traps, "confirm and complete this list", and the checklist lines ×2. Each needs its number on author-asks (EIC). Also, C5.43 is a whole form row that is an [ASK]. Under the form rule the form should stand as usable, so move the ask out of the form into the text or notes, and leave the row out until the author answers.

**Verdict: RETURN on R3-1** (numbering 30 [ASK]s, and the C5.43 row). The text otherwise PASSES. My earlier PASS at 04:24:06 is withdrawn pending R3-1.
- R3-1 re-check, 2026-12-08, draft 04:30:12, 191 IDs, 0 duplicates. Every [ASK] now carries a 5.x or 2.x ask number, and the marker grep returns 0 unnumbered markers. The C5.43 row is removed, so 5.35 has no marker. **R3-1 closed.**
- p547 delta: the E-205 hook block changed from 1.0 t to 1.6 t (illustrative, 200 t class, §4.5.2). Eq. 4.1 now gives 9.0 + 0.3 + 1.6 + 6.0 = 16.9 t ✓. The pull limit (Eq. 5.6) is unaffected. No chapter draft or figure spec still quotes 16.3 t; only notes.md and this report do, as history.
**Verdict: PASS (CQA), 2026-12-08, draft 04:30:12, 191 IDs.** Awaiting EIC sign-off.
- Marker delta 09:12:52: insertions only (see qa/source-tracking.md). **PASS stands.**
- Notation pass 09:19:57 / 09:20:36: verified, with IDs, numbers and leftovers checked (see qa/ch10-report.md round 2). **PASS stands.**
- D16 delta 09:48:18: the bare (D16) became [CHECK: author (D16)]; the diff shows marker-only changes, same IDs. **PASS stands.**
- Audit-fix delta 10:40:59: verified. **PASS stands.**
- D75 / ISO 45001 delta 10:47:27: verified. **PASS stands.**
- Wave-2 literature unit 10:59:24: verified against registers. **PASS stands.**

## Literature-support unit, p165 (draft 10:59:17, 191 IDs, 0 duplicates)
- The new sentence matches the register: 150% at 4.11.3 is A660-04-039 and at 4.3.1 is A660-04-001.
- 324 kN = 1.5 × 22 t × 9.81 ✓. It leads into Eq. 5.6 ✓.
- **M1:** p165 now has "150%" and "150 %" in the same paragraph. The book uses "150%" (≈200 vs 3), so make it "150%" here and in the p116 ASK (5.29).
- **S1:** the 150% basis is now stated in p038 (4.11.3), p164 (4.3.1) and p165. The p165 sentence could be cut to "That design load, 150% of the bundle weight (Eq. 5.6), is the limit; a larger pull exceeds it."
- Verdict: RETURN on M1 (a spacing fix).
- Restructure + remap delta (13:22:02): RETURN on M1 (p165 '150 %' still present) and M2 (p045/p049 'Step N:' lowercase). See source-tracking.md.
- M1/M2 re-check (13:25:31, 183 IDs, 0 duplicates):
  - Only p165 and p088 ('125 %' → '125%'; GhostWriter cited it as 'p182', which is the line number, not the ID), plus p045 and p049 (labels capitalised) changed.
  - No '[0-9] %' is left book-wide.
  - **PASS.**
