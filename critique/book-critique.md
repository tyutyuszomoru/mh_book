# Book critique (BookCritique)

Critique only: findings, evidence and locators, benchmarked against Dhillon. Decisions on what to follow are the author's and EIC's. One section per round; the newest round comes last.

## Round 1, 2026-12-07: Ch. 1–9

An independent hostile read of Ch. 1–9 (draft.md, about 123k words), benchmarked against Dhillon (1999, 2002, 2006). It was not anchored on the qa/ reports. Ch. 1 was read by BookCritique in full. Ch. 2–9 and the whole-book audit were done by five independent critic agents, and their key claims were spot-checked against the text. Nothing in chapters/ was edited.

Scoring: usability / depth / clarity / exactness, out of 10.

### Overall verdict

The skeleton is a good handbook. It has a fixed template, the deliverable comes first, the lifting matrix is a real method, and it keeps clean distinctions (preliminary lifting capacity calculation vs lifting plan; safety as a gate, not a score). The flesh is a literature review written by a careful researcher, not a handbook written by a practitioner.

Three things stand between this draft and something an engineer would pay for:

1. **No engineering numbers you can reproduce.** The whole book has **0 numbered equations** and **0 numbered worked examples** (Dhillon: about 350 equations and about 50 examples per book). The "On site" sections name values but do not compute them:
   - SWL "1 t selected", with no hoist or rigging mass shown (Ch. 5, Ch. 9);
   - stack-up "about 3.4 m (illustrative)" (Ch. 2);
   - "wheel load exceeds its rating" with no wheel load (Ch. 3);
   - "thousands of euros" for the 80 kg PSV (Ch. 1).

   The book's own signature, "judgement made measurable", is missing exactly where it should be strongest.

2. **The author is invisible.** The authority is "thousands of interventions", yet there are **0 "From the field" anecdotes** in 123k words. Every planned slot is an empty `[ASK]`, and the "Why bother" sections of Ch. 5 and Ch. 9 are empty. Instead, about 170 sentences open "Sutton notes / Barker lists / McLeod observes". Citation counts: Sutton 182, Barker 131, Gullo & Dixon 90, McLeod 78. It reads as a digest of other books.

3. **No drawings.** `figures/` holds only `.gitkeep`. The promised sketches are all captions only:
   - Fig. 2.3, headroom stack-up;
   - Fig. 3.1, route sketch;
   - Fig. 4.1, crane position, "to be drawn";
   - Fig. 9.1.

   Most "Figures" are tables with a figure caption. A mechanical handling handbook without a single headroom, route or crane-footprint sketch will not pass as a handbook.

Further handbook-level defects:

- **Standards gap.** BS 7121: 0 citations. ISO 4301, EN 13000, ASME B30.5: 0. EN 13852 / API 2C (offshore cranes): 0. EN 13414 / EN 1677 (rigging): 0. **Ch. 4, the crane chapter, cites no crane standard or regulation at all** (verified), yet it calls the lifting plan "legally binding" with no legal source. The book is benchmarked against textbooks, not against the standards its readers work to. Where regulation appears, it is LOLER (GB) only, in a book for international O&G.
- **Padding and repetition, not length.** The total is about 125k words, about 357 A5 pages. The problem is not the word count but repetition:
  - the access rule "more often than once a year" appears 17 times;
  - "hook load = extractor + bundle + rigging" appears 7 times in Ch. 5;
  - the prepared beam-clamp description appears 6 times in Ch. 2;
  - identical paragraphs appear across Ch. 6 and Ch. 7 (three reasons, two maintenance engineering teams, AB-04);
  - "cable tray" appears 23 times in Ch. 8;
  - there are 17 "cited in Chapter N" deferrals in Ch. 8 and 8 "told in Chapter N" deferrals in Ch. 3 that send the reader away with nothing.
- **Placeholders.** 41 `[CHECK]` and 47 `[ASK]`, 37 of the `[ASK]` in Ch. 5.
- **No back matter.** There is no glossary, no abbreviations list, no nomenclature and no blank templates of the deliverables. A handbook lives on its appendices.
- **Template breaks.** Ch. 7 puts §7.1 Philosophy (about 150 lines) **before** "Where we end up", against the rule the orchestrator must reject. Ch. 5 has no Step headings, and its On site section is unfinished.

### Chapter by chapter

#### Ch. 1 Design for maintenance (6 / 6 / 8 / 6)

This is the cleanest chapter. The principles sheet with owners is excellent, and so is the cost-curve framing.

- **MAJOR, technical credibility.** In the On site example, pump B is removed "as a complete set, pump and motor on the baseplate section". Pump baseplates are normally grouted, so lifting a set with its baseplate out of a skid is not a routine removal. The book itself uses back pull-out elsewhere (Ch. 2 P-201A, Ch. 7 §7.5.7, Ch. 8 §8.5). Ch. 1 is the showcase example and the one place it is missing. A pump engineer will stop reading here.
- **MAJOR.** The example lifts with a mobile crane next to pump A in service. Lifting over live plant is not mentioned, although the book has a card on it. The chain block hangs from "a structural beam with lifting points above the skid", but the skid data list no such beam. Where the crane stands, between the pipe rack and the cable tray, is not said.
- **MAJOR.** Nothing is quantified. The PSV case says "wastes thousands of euros". Give it a number, e.g. the hire rate of a 110 t crane against a 30 t crane, times about 12 lifts over 25 years, discounted. That number is the argument of the whole book and should be its first worked example. "Every correction costs many times more" after 90% has no source.
- **MAJOR.** "Mechanical handling" and "mechanical handling study" are never defined in the book that bears the name. The key term "removable equipment part" is not used once in Ch. 1.
- **MINOR, Rule 9.**
  - The vertical/horizontal split for blinding is muddled: spectacle blinds need flange spread in any orientation.
  - "Most process systems mean positive isolation by blinding" is unsourced.
  - Drain, vent and purge before blinding go unmentioned.
- **MINOR.** "Why bother" is two consumer analogies and no plant story, even though VOICE.md says Why bother carries the main story. There is not even an `[ASK]` slot.
- **MINOR.** Checklist 1 is a single column of checkboxes. It has no item tag, stage, Y/N/NA, evidence or reviewer fields, so it cannot be used as a record. "Discovered on site, it would not have been corrected at all" overclaims.
- **MINOR.** Dhillon 1999 Ch. 5 (design guidelines, access opening dimensions) and Ch. 6 (human factors, lifting limits) are directly relevant, yet uncited. "The literature treats it only in passing" is asserted, not shown.

#### Ch. 2 The lifting matrix (7 / 7 / 6 / 5)

This is the strongest idea in the book. Keeping the zone two-dimensional instead of multiplying the axes is right.

- **MAJOR.** The selection rule contradicts the grid. "For F1 a fixed device is always preferred" (L45, L395, checklist), yet W1-F1 is A1 manual. The opening motor "removed every year" is F2 by the book's own band table, so it is not a fixed-device case.
- **MAJOR.** The frequency bands do not cover every case: a part removed every 6–8 years outside a shutdown has no band.
- **MAJOR.** The padeye's position is given three ways: "on rack beam above motor", "directly above the pump" and "above each pump". One padeye cannot serve both the motor and the casing.
- **MAJOR.** The cost criterion claims lifetime cost × uses, but the cost anchors have no frequency term. No life-cycle cost is ever computed. Dhillon Ch. 8 would give the present-value formula and a numbered example of monorail against portable over 25 years.
- **MAJOR.** Questionable band claims stated as fact:
  - "Above 5 t only cranes are an option": monorails above 5 t are common in compressor houses.
  - The 40 kg two-person limit is unsourced; common guidance gives about 2/3 of the sum of individual capacities.
- **MAJOR.** Missing topics: weight contingency for estimates, jacking and skidding, forklift as a method, ATEX-rated hoists, permanent devices that seize after years without use, NORSOK R-002 / EEMUA 101 (both in the brief).
- **MINOR.**
  - Fig. 2.3 has a caption only.
  - The output table lacks the columns the method requires.
  - The risk-matrix passage admits it "changes nothing in the method".

#### Ch. 3 Transportation philosophy (5 / 5 / 6 / 4)

- **BLOCKER.** None of the checks the chapter names is ever quantified: deck capacity, wheel load against grating rating, opening clearance, handling-way width, turning space. The 1.5 m handling way contradicts the quoted Barker "at least 3 m", and the conflict is not resolved. Fig. 3.1, the headline output, is a caption only.
- **MAJOR.** Sutton's ramp limit (under 20°, 15° preferred, for hand carts) is quoted without a caveat. Pushing the 650 kg assembly up 15° needs about 1.65 kN, which is not feasible by hand.
- **MAJOR.**
  - Two code systems are used in one route table.
  - Handling safety is "applied first" but placed at Step 8.
  - "Why bother" is quotations only.
- **MAJOR.** Missing topics:
  - ATEX-rated forklifts and vehicle entry permits;
  - offshore pedestal crane chart and sea state;
  - deck load values;
  - the inbound route for spares and reinstatement;
  - the swept-path method.

  NORSOK R-002 / R-003 and Havtil §11 from the brief are absent.

#### Ch. 4 Crane operations (7 / 6 / 8 / 5)

It has an honest method, the deliverable comes first, safety works as a gate, and the arithmetic checks out.

- **BLOCKER.** No crane standard or regulation is cited (BS 7121, EN 13000, ISO 4301, ASME B30.5, LOLER reg. 8). "Legally binding" is unsourced. Fig. 4.1 is "to be drawn". NORSOK R-003 is still `[CHECK]`.
- **MAJOR.** The 15% margin and the 80% utilisation trigger are on different bases. L4 sits at 97% of chart capacity on an *estimated* weight and is called "on the safe side". The hook block is missing from the hook load, and nothing says whether the charts are gross or net.
- **MAJOR.**
  - One boom length for every lift is implausible, and readers will copy it.
  - Set-down radii are required by Step 5 but never shown.
  - Ground bearing has no q = F/A, no mat sizing and no allowable value.
- **MAJOR.** Missing topics: wind (an air-cooler bundle at 22 m), tandem lifts and derating (class E is in scope), offshore cranes (two lines).
- **MAJOR.** The weighting counts one fact twice (Coverage and Crane fleet). Score 4 is used where the scale anchors only 1, 3 and 5.

#### Ch. 5 Lifting devices, scaffolding, other aids (4 / 5 / 6 / 5)

Not yet a chapter.

- **BLOCKER.** 37 `[ASK]` and 17 `[CHECK]`, including the rule, the "Why bother" story and the whole of Part B (scaffolding) method.
- **BLOCKER.** On site has no calculation. The SWL is "the value selected by the project", and the hoist and rigging masses are not shown.
- **MAJOR.**
  - No design factor, dynamic factor, proof-test percentage or deflection limit for padeyes and runway beams.
  - Missing standards: BS 2853, EN 1993-6, ASME B30.2/.11/.16/.17, EN 14492-2, EN 13001, EN 12999.
- **MAJOR.** Twelve citations rest on "publisher's summary" (standards not read), plus a vendor web article and a marketing page. API 660/661 are cited in superseded 2001/2002 editions.
- **MAJOR.** The MEWP "works from grade" but is checked for deck point loads (a contradiction). Takeaway 8 is a 90-word run-on.

#### Ch. 6 Model reviews (7 / 7 / 8 / 6)

The best process chapter. The entry criteria with "record the gap" and the AB-07 lesson are excellent.

- **MAJOR.** The checklists say "per removable equipment part" but are a single tick column, with no part × check matrix and no sign-off block. There are duplicated lines (fixed ladder in 6.2 and 6.3, cable trays twice in 6.2). "Checked against the handling safety criteria of Ch. 3 and 4" names no criteria.
- **MAJOR.** No check for lifts over live hydrocarbon plant, dropped-object zones or SIMOPS at any stage, the O&G item a reviewer would look for first.
- **MAJOR.** Table 6.2 mixes conformance ("built incorrectly") with impact ("fatal"), so classification is not repeatable.
- **MAJOR.** Nothing is measurable: no review effort basis, no clearance margin, no closure metric. McLeod's hypotheticals are used as evidence, and both anecdote slots are empty.
- **MINOR.** Missing: review roles (chair, minutes, close-out), modelled maintenance envelopes for clash detection, the interface with HAZOP and constructability reviews, brownfield and laser-scan reviews.

#### Ch. 7 Life cycle (6 / 6 / 7 / 5)

- **BLOCKER.** The template order is broken (§7.1 before "Where we end up").
- **MAJOR.** It contradicts Ch. 6:
  - the as-planned study at 90% carries 700 kg, where Ch. 6 has the vendor confirming 680 kg, which is Ch. 6's own trap;
  - Table 7.6 lacks the Reason and Owner columns;
  - AB-06 is classed differently.
- **MAJOR.** Fig. 7.2 (HWI) has:
  - a floor crane that is not in the device list;
  - a rigging sheet that is not shown;
  - no lift supervisor, exclusion zone or hold point.

  The "Live plant" and "Contingency" fields of Fig. 7.3 are empty words.
- **MAJOR.** The CMMS link, the author's own specialty, is one sentence ("for example in SAP PM"). It should cover:
  - document links to task-list operations, or production resources/tools (PRT);
  - padeyes and davits as technical objects with examination plans;
  - the master-data handover;
  - revision control.
- **MAJOR.** Missing topics:
  - mechanical completion, punch categories and the handover dossier;
  - document control;
  - brownfield;
  - decommissioning, in a chapter called "life cycle";
  - the lifting equipment register;
  - any KPI.

  The HWI selection rule is stated three different ways.

#### Ch. 8 Item types (5 / 6 / 7 / 5)

- **BLOCKER.** The brief asks for typical weights, and §8.3.2 refuses them. "Vendor data" appears 44 times, so the sheets are useless before vendor data arrive, which is exactly when the layout is frozen. The chapter's own takeaway says "weights are needed early". Indicative weight bands by size and rating, typical frequencies and key clearances (pull space, removal headroom, PSV platform area) are needed, from the author or marked `[CHECK]`.
- **BLOCKER.** Blind location is contradictory: "the flange closest to the equipment" (vessels, l.163) against "no blinds at the machine's own flanges" (pumps l.309, exchangers l.454). It is never reconciled.
- **MAJOR.** Air coolers: drives are said to be "at the top of the structure" (l.1031), while the next paragraph assumes they sit between the cooler and the rack. This is a contradiction, and wrong for forced draft. API 661 is never cited.
- **MAJOR.** The "one-to-three page sheets" run 7–10 A5 pages each. Their prose is a Sutton/Barker digest (68 and 59 citations), not one-line guidelines, and there is no worked case (bundle pull with weight, radius, crane class).
- **MAJOR.** Missing item types: compressors as their own sheet, tanks, cooling towers, steam turbines and gearboxes, flare tips, switchgear, the plant's own cranes as maintained items. Catalyst handling and fired heaters are thin, and there is an `[ASK]` on burner withdrawal.
- **MINOR.**
  - Transformers are called "usually not serious, small oil quantities".
  - The Piper Alpha figure needs care (167 includes two rescuers).
  - Values are given imperial first.

#### Ch. 9 Software (6 / 6 / 7 / 7; timelessness 4, vendor neutrality 4)

- **BLOCKER.** It describes one product, not a generic tool:
  - the plugin and web-app architecture;
  - the "single command captures a view" feature;
  - user roles;
  - CSV export.

  "Recommended tool" appears 10 times and Navisworks 18 times, by the chapter's own admitted exception. It reads as a product sheet. Rewrite it as requirements.
- **MAJOR.** It will date within two years: product rebrands (Smart 3D / Forte, which also contradicts L72 against L179), plugin editions, NWD versions, SAP R/3 4.6C sources. Move the product notes to a dated appendix.
- **MAJOR.** No fallback for the majority reader. A minimum spreadsheet register schema would be the most useful table in the chapter. The function IDs F1–F12 clash with frequency bands F1–F4. "Documentation checked" appears 8 times, which is research-memo voice.

### What Dhillon does that this book does not

- **Terms and definitions up front.** Every quantity is defined once, with a symbol.
- **Formulas and numbered worked examples.** Every measure is computed, e.g. LCC with present value (1999 Ch. 8).
- **Numeric design tables of record.** Access opening dimensions (1999 Ch. 5, Tables 5.1 and 5.2). This book has no table of clearances: manway, PSV platform, pull space, removal headroom, laydown size.
- **One-line guideline lists** and lists of "common design errors". These are not paragraph-by-paragraph source commentary.
- **Design review apparatus.** Team composition, chairman's duties and checklist topics (1999 Ch. 2). **Quantified verification**, with pass/fail criteria (1999 Ch. 10).
- **Problems per chapter, numbered references and an index.**
- **Compactness.** All of Dhillon's design considerations fit in about 4,200 words. Ch. 8 here is 30,000 words and still has no numbers.

The book should not copy Dhillon's shallowness. It should take his apparatus and fill it with the author's practice.

## Round 2, 2026-12-08: Ch. 2, 4 and 5 after rework

This round reads the three chapters that have been reworked and signed off since round 1 (Ch. 2, 4 and 5), against the round-1 findings and the author's direction (practice first; 10–15 equations; checklists as forms). One independent critic per chapter read every line and recomputed every number. BookCritique checked the key claims against the text. No edits were made to chapters/.

Ch. 3 and 7 (mid-rework) and Ch. 1, 6, 8 and 9 (queued) are not covered.

### Verdict

The rework works. The author now leads, the arithmetic is flawless in all three chapters, and the checklists are real forms (header, Y/N/NA, per-item grid, sign-off). The scores rose by 1–2 points.

| Ch. | Round 1 (U/D/C/E) | Round 2 |
|---|---|---|
| 2 | 7/7/6/5 | 8/7/7/6 |
| 4 | 7/6/8/5 | 8/7/7/6 |
| 5 | 4/5/6/5 | 6/6/7/6 |

Each worked example now has numbers, and in each case the numbers expose an engineering error the prose used to hide.

### Book-wide numbers (recount)

| Ch. | Words | Eq. | Digest sentences* | [ASK] | [CHECK] |
|---|---|---|---|---|---|
| 1 | 5,575 | 0 | 1 | 1 | 1 |
| 2 | 14,761 | 5 | 2 | 3 | 15 |
| 3 | 13,810 | 3 | 8 | 1 | 24 |
| 4 | 17,187 | 11 | 8 | 0 | 22 |
| 5 | 15,959 | 6 | 3 | 29 | 36 |
| 6 | 13,866 | 0 | 20 | 2 | 0 |
| 7 | 14,783 | 2 | 0 | 0 | 12 |
| 8 | 30,365 | 0 | 91 | 2 | 6 |
| 9 | 9,663 | 0 | 2 | 1 | 8 |

\*"Sutton/Barker/McLeod/Gullo and Dixon/Dhillon + reporting verb", a narrow regex. Real digest residue is higher. For example, Ch. 4 has 24 Sutton mentions, and Ch. 5 has HSE 39, LEEA 13 and MAUS 10.

- **The book grew from 123k to 136k words after a direction to cut literature.** Ch. 4 has about 16.5k real words, about 47 A5 pages against its new 15–20-page target.
- **Equation inflation.** There are 27 numbered equations against the 10–15 the author asked for. Ch. 4 alone has 11, and 10 of them are marked `[CHECK: author, formula]`, including plain Pythagoras (Eq. 4.3). Standard statics and geometry need a textbook source, not an author check.
- **Placeholder load went up, not down.** `[CHECK]` rose from 41 to 125. The three signed-off chapters carry 15–36 open CHECKs each, and the text does not say which are author items.
- **Figures.** Three SVGs exist (Ch. 2). `figures/ch02-3.svg` is drawn, but the draft does not embed it. Fig. 4.1 and the new Fig. 4.2 are still not drawn.

### Ch. 2: best chapter in the book, but the worked example fails its own test

**BLOCKER: the selected method is never checked with Eq. 2.4.** I verified this at L520–536. The monorail is rejected because steel under the 12 in line gives H_av ≤ 2.60 m against H_req = 3.00 m. The text then selects a padeye on the rack beam, the same beam that carries that line, with no stack-up.

Remove the trolley (0.40 m) and add about 0.15 m for the padeye and shackle. That still needs about 0.15 + 0.50 + 0.80 + 0.90 + 0.40 = 2.75 m above the baseplate, about 3.15 m above grade. The rack-beam underside is below 3.0 m. The showcase selection probably fails. Run Eq. 2.4 for C1, or give the rack-beam elevation. Checklist C2.10 itself demands this check.

**MAJOR**

- **C1 is chosen over B3 on 0.1 points**, yet L394 says 0.1 "is not a reason to choose". State the real reason, for example a preference for permanent devices.
- **The padeye gets cost score 5, the same as a €15,000 monorail.** The new LCC (Eq. 2.1–2.3) exposes this. The cost anchors are still frequency-free (L348 admits it).
- **PSV-204 is assigned a davit (C3) that is absent from the W3-F2 ranking**, so the choice cannot be traced back to the ranking.
- **The grid legend contradicts the cells.** "Bold = permanent candidate", yet C is not bold in W3-F3 and W4-F3.
- **The risk-matrix passage grew to four paragraphs**, with three CHECKs and a quote from the withdrawn ISO 31000:2009, and still says it "changes nothing in the method". Cut it.
- **Still open from round 1:**
  - "Above 5 t, crane only" excludes heavy monorails in compressor houses;
  - no jacking or skidding, no ATEX, no seized idle devices, no NORSOK R-002 or EEMUA 101;
  - the 6–8-year band gap is admitted as a CHECK but not closed;
  - the padeye position is hedged five times (D16).

**MINOR**

- 300 lb is 136 kg, not 135 kg (L180).
- The monorail is costed in full for one pump, though it would serve A and B.
- The FV-203 clearance is asserted, not computed.
- Citing ISO 15686-5 and IEC 60300-3-3 "clauses not read" is the publisher's-summary pattern again.

### Ch. 4: much improved, but the chart and the lifting-plan flag are wrong

**Fixed:**

- hook block and gross/net basis (Eq. 4.1);
- margin against utilisation explained;
- ground bearing q = F/A worked (Eq. 4.10–4.11);
- NORSOK R-003 edition;
- double-counted weighting;
- standards added (BS 7121-1/-3, EN 13852, API 2C, IOGP 376, 2009/104/EC, OSHA).

Still missing: EN 13000 / ISO 4301 and ASME B30.5.

**BLOCKER: the lifting-plan flag contradicts the standards the chapter now cites.** L46: "The last column flags the lifts that will need a lifting plan… A line with no flag is a lift that the selected crane can do…" Under LOLER reg. 8, 2009/104/EC and BS 7121-1, **every** lift is planned. What a study can flag is a lift needing a critical or engineered lift plan. As written, a reader infers that unflagged lifts need no plan. "Legally binding" is also still in the text three times (L121, L142, Takeaways), unsourced.

**MAJOR**

- **Table 4.7 is implausible at short radius.** At a 46 m boom it shows 22 t at 8 m for the 60 t class. A 60 t all-terrain crane near full boom carries roughly 9–10 t at its minimum radius of about 10 m, and 8 m is at or below that minimum. The 100 t and 200 t short-radius values are also about 1.5–2× high. It is an envelope of short and long boom mislabelled as one boom length, and it is not conservative. Option C (L1 at P2 on the 60 t class at 22 t) depends on it. "Illustrative" does not excuse an implausible chart in a handbook: readers calibrate on it.
- **The hook allowance of 1.5 m between boom tip and hook (L293) is low for a 200 t class crane**, where about 2.5–4 m is common. At 3.5 m, L_b = √(18² + 42.8²) = 46.4 m > 46 m, so **the L3 boom result flips.**
- **Tandem lifts:** class E is in scope, but there is still no load share or derating. **Dynamics:** the text should say the chart covers normal dynamics (EN 13000 / ASME B30.5), not that "the margin covers it".
- **The road closure is given three ways:** "main road closed" (Table 4.2), "one lane" (Table 4.9), "along the footprint" (L652). A 200 t all-terrain crane on full outriggers, about 8.5 m wide, closes a typical plant road.
- **Length.** About 16.5k real words against 5–7k. The critic lists cuts by paragraph ID, about 6–8k words:
  - §4.3 Sutton Texas case;
  - p034, p040–p042;
  - clearances p056–p058, which belong in Ch. 3;
  - the "Published support" column of Table 4.4;
  - p096–p099, which repeat §2.4.6;
  - p114–p115, which repeat the Ch. 2 LCC;
  - traps 15 → 8, takeaways 10 → 5.

**MINOR**

- "The rule for parallel work points to option A" comes before the panel scores, against the anchoring guard at L438.
- "Beyond the chart" at 28 m: the radius is inside the chart; the lift is over capacity.
- The radius of an extractor lift changes as the bundle is withdrawn, which is not mentioned.
- OSHA is called "the regulator's rule", which is not jurisdiction-neutral.

### Ch. 5: Part A is now usable, Part B is not

**Fixed:**

- the rule;
- "Why bother" from the author's practice;
- Part A worked with numbers, all correct;
- the MEWP at grade against the tower on grating;
- Takeaway 8;
- the standards (BS 2853, EN 1993-6, ASME B30.x, EN 14492-2, EN 13414/818/1492/1677).

The factor values (K_L, Z, the 1.5/1.1 test coefficients, LOLER intervals, 125% OSHA, the API 660 150% pull) are correct.

**MAJOR**

- **The padeye rating is understated.** By HSG221 para 231 (cited at L523), the padeye may not be rated below the hoist it carries. A 1 t hoist plus its own mass and rigging gives 1,000 + 15 + 10 = 1,025 kg against a 1 t padeye. Eq. 5.1 must be max(part + hoist + rigging; hoist rating + hoist + rigging), or the hoist must be 0.75 t.
- **One padeye serves motor and rotor**, which sit at different plan positions. One of them lifts off-plumb, against the chapter's own rule (L25, L511). This is the same D16 issue as Ch. 2.
- **No design factor for padeye or runway beam.** The 1.5/1.1 machinery test coefficients are not design factors. There is no ASME BTH-1 N_d and no EN 1991-3 φ. EEMUA 101 and BTH-1 are still cited without any clause read.
- **PE-203 is still "value selected by the project"**: the example skips the step it exists to show.
- **Part B is a screening rule, not a method.** Missing:
  - footing and deck loads;
  - erection and material laydown space;
  - tie points;
  - whether a scaffold may ever take a lifting load;
  - a worked entry.

  It also contradicts itself: "never erected at one place more often than once a year" against removal and reinstatement scaffolds (two erections).
- **Placeholders:** 29 `[ASK]` and 36 `[CHECK]`. Nine figures rest on vendor product pages (Niftylift, MAUS, Calder).
- **Digest voice remains** in ladders, MEWPs and extractors ("Sutton states… Barker adds… According to PASMA…"). The four-step stuck-bundle escalation restates Stewart & Lewis. "None of these steps raises the pull above Eq. 5.6" is unsupported: chaining the shell to a stand changes the load path.
- **Repetition:** "cherry picker at grade / tower on grating" appears 6 times; the extractor-in-hook-load point 6 times; "25 kg" 13 times.

**MINOR**

- The prose narrates its own research ("found for this book", 6 times).
- L330 reads like a voice transcript.
- The "—" cells in Table 5.2.
- Padding: ILO 152 dock work, ISO 10855 containers.
- Missing: the MEWP pad q = F/A, and a clearance/headroom table on the model of Dhillon's access-opening tables.

### Cross-chapter

- **D16 (padeye position and number) blocks both Ch. 2 and Ch. 5.** One author answer fixes both, and Ch. 2 must then run Eq. 2.4 on the result.
- **Hook load, SWL and design load have to be one chain across Ch. 4 and 5:** part, then rigging, then hoist, then hook block, then SWL (with the hoist-rating floor), then the design factor. Today each chapter does part of it.

## Round 3, 2026-12-08: Ch. 1 after the author's edits

Ch. 1 was read in full at draft mtime 13:21, together with the four figure specifications and the SVGs (`figures/ch01-*`). Every number was recomputed and every cross-reference resolved. Open author items (D17, D67, D68, D69, D70, D76; phase 7 marker) are not counted as defects.

### Verdict

This is now a real opening chapter. It defines its terms, puts a number on its central argument and ends in a usable form. What remains is one logical flaw in the new 7-phase model, one gap in the cost argument, and figures that no longer match the text.

| | Round 1 | Round 3 |
|---|---|---|
| Usability | 6 | 7 |
| Depth | 6 | 7 |
| Clarity | 8 | 8 |
| Exactness | 6 | 6 |

### Round-1 findings

| Finding | Status |
|---|---|
| Pump set lifted with a grouted baseplate | Fixed in text: "bolted to the skid frame, not grouted" (p090, D17) |
| Lift next to pump A in service; beam not in the skid data; crane position unknown | Fixed: crane at the short end, load slewed away from pump A and the rack, spool lifted by the same crane, "no steel over it" (p086, p090) |
| PSV "thousands of euros" not quantified | Fixed. p123–p124: 12 removals, 60,000 € undiscounted; PV factor 5.06 at 8% over 2-year intervals, 25,300 €. Recomputed: correct ((1 − 1.08⁻²⁴)/0.1664 = 5.062) |
| "Mechanical handling", "mechanical handling study", "removable equipment part" never defined | Fixed (p125, p126). Placement is a new problem, see below |
| Rule 9 blinding muddle (vertical/horizontal); drain, vent, purge missing | Fixed (p073, p074) |
| "Why bother" with no plant case | Fixed: the PSV case now carries it with numbers |
| Checklist a single tick column | Fixed: header, Part A per-item grid, Part B project checks, open items, sign-off (p128–p133) |
| "Would not have been corrected at all" overclaim | Fixed (p092) |
| "Many times more" after 90% unsourced | Fixed: reworded to "construction change or workaround" (Takeaway 10) |
| Dhillon 1999 Ch. 5 / Ch. 6 uncited; "the literature treats it only in passing" asserted | Not fixed (p045). The chapter still cites no standard, and its reference list has three entries |

### MAJOR

1. **Figure 1.1, the chapter's output, does not match the text.** `figures/ch01-1.svg` still shows **9 rules** in the old wording:
   - Rule 7 is "Piping stays. Supports carry the piping…".
   - Rule 8 is the old spool rule.
   - Rule 9 is the old isolation rule.
   - The band label reads "Skids, piping and isolation".

   The draft (p006) and the specification (`ch01-1.md`, 13:14) have **8 rules**, with Rule 7 merged and a new Rule 8 on access. The SVG dates from 09:12. A reader who copies the sheet, which is the chapter's stated use, gets the superseded rules.

2. **Figure 1.2 points to the wrong section.** The SVG label reads "Floor: every item has a way out (§1.2)". §1.2 is now Why Bother; the rules are §1.1, and the specification says §1.1. None of the four figures is embedded in the draft: each paragraph links the `.md` specification, not the drawing.

3. **The 7-phase model says phases 2 and 6 "need no lift" (p120). The chapter's own definitions contradict this.**
   - The **removable equipment part** explicitly includes "a blind" (p125). Blinds are fitted in phase 2 (Table 1.1, "blinding"), so a handled part is moved in a no-lift phase.
   - Phase 2 also lists "manhole opening, cover removal". A manway cover, an exchanger channel cover or a spectacle blind on a large line is lifted with a davit, a hinge or a chain hoist. These are mechanical handling tasks that Ch. 5 and Ch. 8 treat as such.
   - The definition of mechanical handling ("phases 1, 3 and 5 and the access of phases 2 and 6") therefore excludes lifts the book handles elsewhere.

   The split holds only if phase 2 and 6 lifts are reassigned to phase 3/5 or to phase 1, and the text does neither.

4. **The phase-7 asymmetry follows from the same logic.** Phase 1 (scaffolding, hoist placement, insulation removal) is handling, "access and devices set up". Phase 7 holds the mirror tasks: scaffolding removal and insulation, plus, implicitly, hoist removal. Figure 1.3 pairs 3↔5 and 2↔6 as mirrors, "every removal is two jobs", but leaves 1↔7 unpaired. By the chapter's own Rule 5 logic, phase 7 is handling. This is an observation on the open phase-7 marker, not a defect in itself.

5. **"An order of magnitude" is asserted but not shown.**
   - The opening (p002) and Takeaway 3 state that a CAPEX saving can cost an order of magnitude more in OPEX.
   - The worked PSV case computes only the OPEX side (PV 25,300 €). It never gives the CAPEX that was saved: a staging area or a davit.
   - So the one place the chapter quantifies its thesis stops short of the comparison the thesis makes. The comparison is deferred to Ch. 2 (Eq. 2.2/2.3).

6. **Definitions come after first use, in a section a reader will not look in.**
   - "Mechanical handling study" is used from p007 and p052.
   - "Removable equipment part" is used in p117.
   - The 7-phase model, which p117 says is "used throughout the book" (Ch. 2, 7, 9), sits inside the Rule 5 subsection.
   - The definitions arrive in §1.3 (p125, p126), after the rules, after Why Bother and in a section that the template does not have.

   For a handbook, the book-wide model and the three core terms are hard to find where they are.

### MINOR

- **On site, step 2 omits the electrical isolation** and disconnection of pump B's motor, though Table 1.1 phase 2 names it. A worked example that lifts a motor-pump set without stating the electrical isolation teaches the wrong habit.
- **Exclusion zone.** "Never over pump A" (step 5) is not the same as keeping pump A, in service about a metre away, outside the drop zone of the lift. The exclusion zone is not mentioned.
- **Spare and duty.** Step 7 says "The spare stays in service while its partner is removed". With B removed, A is the running unit. The duty/standby wording is confusing.
- **Vendor geometry.** The first vendor drawing (p092) has pump B "between pump A and the cable tray". With the pumps side by side along the 6 m length, both pumps adjoin both long sides. The original arrangement (across the width?) is not described, so the deficiency cannot be pictured.
- **Spool step.** Step 3 removes the suction spool so that the set can "move clear of the header", but the set is lifted vertically by crane. Why a vertical lift needs horizontal clearance from the relocated header is not explained.
- **Rule 4** uses "an acceptable working radius" with no criterion and no pointer to the Ch. 4 criterion.
- **Weak modal.** p009: the rules are requirements, yet the EPC contractor and vendors "should follow" them.
- **Repetition.** "A decision taken in an hour" (p002, p124). "The way out is decided before the layout is frozen" (p023, Fig. 1.1 header, Takeaway 5).
- **Section 1.1 runs about half the chapter** under a template that gives the output 1 page. Accepted by author ruling (§1.1.x exempt). Noted only because §1.3 now duplicates part of what §1.1 says about cost and rules (p043 restates p012 and p115).

### Against Dhillon

The chapter now has what Dhillon would expect of an opening:
- defined terms;
- a quantified case with a present-value formula;
- a usable form.

What it still lacks by comparison:
- a short list of design guidelines with numbers: access dimensions, reach heights, the manual-handling limit that Ch. 2 uses;
- any standard;
- an honest account of what Dhillon 1999 Ch. 5 and 6 already cover, against which "treated only in passing" could be judged.
