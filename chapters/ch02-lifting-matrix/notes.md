# Ch. 2 — The lifting matrix — Notes

Open questions, sources and `[CHECK]` items for this chapter. Open questions from the brief are settled in the section plan.

## Open questions

_See "Open questions for the author" in `brief.md`._

## [CHECK] items

- Current NORSOK R-002 / Z-008 editions before citing clause numbers.
- EEMUA 101: current edition.

## Sources used

_None yet._

## Dhillon 1999: handling-related considerations (added 2026-12-07)

Source: B. S. Dhillon, *Engineering Maintainability*, Gulf, 1999. Local text in `references/dhillon-1999-engineering-maintainability/`. The book is US and defence-oriented, and its numbers are imperial and from 1999. Use it as a citation and an argument, never as design values; current standards govern. Items marked *(Claude's link)* are my reading of how the point applies to process plant, not Dhillon's words.

- **Manual lifting capacity falls with height (Ch. 6, Table 6.2).** Maximum one-off lift for young adult males (19 subjects, no space limits, convenient objects):
  - about 65 kg at 0.3 m above the floor;
  - about 34 kg at 0.9 m;
  - about 18 kg at 1.5 m.

  These are maximum capacities, not safe working loads. Usable as an argument that the threshold for a mechanical aid depends on where the item sits, not only on its weight. Design limits come from current manual handling standards [CHECK: ISO 11228-1, EN 1005-2, national regulation].
- **Human strength limits (Ch. 5 checklist, Ch. 6).**
  - Take human strength limits into account for any device that needs lifting, pushing or turning.
  - Units over 25 lb (about 11 kg) should sit within normal reach.
  - Aim for modules that one person can handle and carry.
- **Handling as a weighting factor (Ch. 4, Maintainability allocation, Tables 4.8 and 4.15).** Dhillon scores handling 1 when one person can do it and 3 when it needs two people. He scores accessibility 1 (direct) to 4 (difficult). These scores weight the allowed repair time per item. *(Claude's link)* This is a published precedent for putting handling difficulty on a numeric scale, which is relevant to scoring the lifting matrix. The equations were images and were not captured.
- **People misjudge weight and distance (Ch. 6 and Ch. 7, typical human behaviours).** People often underestimate compact weight and overestimate bulky weight, and they misjudge distance and clearance. This argues for stating the weight in the matrix and not leaving it to judgement in the field.
- **Where frequency comes from (Ch. 9, RCM).** Hard-time maintenance is defined as scheduled removal or replacement at set intervals of age or usage. An RCM review group includes the craftsman and the operator. Cite this for the frequency input; frequency is client territory.

## Author decisions (2026-12-07, GhostWriter session, answers to the brief's open questions)

Recorded verbatim in substance; these are the author's own rules and may be written in first person.

- **Weight bands (dimension 1), author's banding.** Under 25 kg: manual handling by a single person. 25–40 kg: two persons, short range only (horizontal movement to a trolley). Above 40 kg: lifting devices. Up to 1.5 t: many options. Above 1.5 t: the lifting devices start to grow. Above 3.5 t: limited to monorails of that capacity. Above 5 t: only cranes. **Author: cite other published bands as well**, so the book sits within existing knowledge (ABS 11/20/40 kg, Dhillon 11 kg / 1.5 m and Table 6.2, Barker 135 kg / 900 kg, NIOSH via Sutton, ISO 11228-1 [CHECK]).
- **Frequency bands (dimension 2), author's banding.** More than once a year ("very frequent"); every 1–2 years; every 5 years; shutdown cycles. [ASK in plan: how 2–5 years is banded; whether the turnaround band is where the matrix meets the shutdown handling procedure.]
- **Method classes:** A–E (A Manual · B Mobile/portable lifting · C Dedicated lifting device · D Mobile crane · E Several cranes) **plus sub-classes**. Sub-class list to be confirmed in the plan.
- **Quantification depth:** Ch. 2 sets out the full method once (scales, zone grid, ranking of methods on risk / ease of operation / lifetime cost with weights, calibration with experts); Ch. 4 reuses it for crane parameters.

## Research context

Web research round 1 (2026-12-07) is in `research.md`, which opens in the audit tool's **Research** tab. Its evidence tags: **[V]** verified against the primary source; **[S]** read once, so treat it as `[CHECK]`; **[B]** cited in Gullo & Dixon or Dhillon but not read. Its "Author's practice: mh_navis" section is the author's own working method, not a citation. Client-typical thresholds in it are not book rules until the author confirms them.

Cross-links found while merging:
- **Same threshold in two independent sources.** ABS (c. 2015) [V, medium] asks for assisted lifting above 11 kg when the load is placed above 1525 mm. Dhillon (1999, Ch. 5 checklist and access location) has units over 25 lb (11.3 kg) within normal reach and access openings no higher than 60 in (1524 mm). The numbers match, which suggests a common origin, probably the US military human-engineering criteria (MIL-STD-1472) [CHECK]. Two sources agreeing is a stronger basis for the manual-to-assisted threshold than either alone.
- **The author's handling classes A–E** (mh_navis) are the natural columns of the matrix. Confirm with the author before writing them as the book's scale.

## McLeod 2015: handling- and maintainability-related considerations (added 2026-12-07)

Source: R. W. McLeod, *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*, Gulf Professional Publishing, 2015. Local text in `references/mcleod-2015-designing-for-human-reliability/`. McLeod was an oil company's global discipline lead for human factors, and the book is written for oil, gas and process. He mostly writes about operators, but his cases and his project arguments also apply to maintenance and handling. Standards he quotes (NORSOK S-002, ISO 10438) are quoted from the editions current in 2015; check them against the current editions before citing. Items marked *(Claude's link)* are my reading, not McLeod's words.

- **Frequency and criticality decide permanent access (Ch. 21, Workplace and equipment design standards).** McLeod quotes NORSOK S-002: the need for permanent access is "evaluated with respect to frequency and criticality", and access is permanent where it is frequent or critical. *(Claude's link)* This is the matrix logic for permanent vs temporary means, in a standard. RES (2026-12-07): this is the **2004** wording (Rev. 4). S-002:2025 has a "new and clearer requirement regarding permanent access" in 6.2.1, but its text has not been read (the standard is paid). Quote the current clause only after the author has read it.
- **Principle 8 (Ch. 6, The principles of HFE).** Design the work environment for the body's ability to see, hear, reach and apply force. McLeod's own gloss is to avoid people lifting and carrying heavy items. A one-line principle behind the manual-handling threshold.
- **Assisted support for heavy covers (Ch. 4, the HFE star, manway example).** For manways, the weight of the cover decides manual vs assisted support for the removed cover. This is a small, clear example of a matrix decision.

## Barker 2017: handling-related considerations (added 2026-12-07)

Source: G. B. Barker, *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*, Gulf Professional Publishing, 2017 (identified by RES). Local text in `references/barker-2017-plant-layout-and-piping-design/`. It is the layout designer's view (plot plans, equipment, piping), ASME B31.3-based, with US and metric units. The figures are not captured, so only the text and tables are available. Its numbers are typical practice of one author, not a standard: cite them as "typical" and keep project or client values separate. Items marked *(Claude's link)* are my reading.

- **A published handling table by item and activity (Ch. 3, §3.7, table "Item / Activity / Handling Device").** This is the closest published thing to a generic lifting matrix. Examples:
  - vertical vessels: manway cover → davit; relief and control valves → top head davit; internals → davit or mobile crane; catalyst → mobile crane;
  - exchangers: horizontal cover → hoist trestle up to 2000 lb (900 kg) or mobile crane; horizontal bundle → mobile crane and extractor; plates → manual;
  - pumps and compressors: motor or largest component, housed → trolley beam or travelling crane; open installation → mobile crane or hoist trestle up to 900 kg; vertical pumps → mobile crane;
  - relief valves of 4–6 in and larger → davits, hitch points or crane;
  - blinds, blanks, figure-8s and valves over 300 lb (135 kg) → hoist trestle; 135 kg and less → manual or hoist trestle.

  *(Claude's link)* Use it in Ch. 2 as "typical published practice" to compare with the author's matrix. Note what it lacks: frequency, criticality and weight scoring. It assigns a device by item type only, which is exactly the gap the matrix closes. Its 135 kg "manual" bound is far above the manual-handling limits in ABS and Dhillon (11–40 kg). Read it as "manual means without a fixed device", not as one person lifting.
- **Access type by item (Ch. 3, §3.7, table "Platform or Grade / Fixed Ladder").** Items that need a platform or grade access and cannot be reached from a fixed ladder: maintenance access, control valves, relief valves, blinds and figure-8s, valves of 3 in and larger. A companion column for the matrix.

- **Comparison in `research.md` (RES, 2026-12-07).** "Comparison: published handling thresholds vs the lifting matrix" puts four sources side by side: Barker §3.7, ABS (11/20/40 kg), the client-typical thresholds and S-002 (2004, frequency × criticality). The layout literature assigns devices by type and weight only, with cut-offs far above ergonomic limits. Frequency appears only in client practice and in S-002. That supports frequency as the matrix's second dimension, which is a strong argument for Ch. 2.

## Sutton 2017: handling-related considerations (added 2026-12-07)

Source: I. Sutton, *Plant Design and Operations*, 2nd ed., Gulf Professional Publishing, 2017 (ISBN 978-0-12-812883-1; edition confirmed by RES). Local text in `references/sutton-2017-plant-design-and-operations/`. It is a broad process-safety and operations handbook, US-oriented (OSHA, API), with typical values given as guidance ("site-specific analysis should be carried out"). Items marked *(Claude's link)* are my reading.

- **Valve criticality analysis (Ch. 16, Operation of valves).** This is the closest published analogue to the lifting matrix, and it is used in design:
  - **Critical valves** need permanent access, with no ladders, scaffolding or temporary equipment and no stretching or twisting. They include valves used more than once every 6 months, valves essential to normal operation, and valves that fail often.
  - **Noncritical valves** (used less than once every 6 months, low consequence) may be reached from a small platform at the top of a fixed ladder.
  - **Nonoperational valves**, e.g. hot tap valves, may be reached by mobile platform, lift cage or scaffolding, but not by portable ladder.

  The analysis is done by a team that includes operations, starting once the P&IDs are available.

  *(Claude's link)* Same structure as the matrix: frequency and consequence decide the permanence of the means. A strong citation for Ch. 2's logic, and its 6-month frequency line is a published threshold.
- **Manual handling (Ch. 15, Lifting).** Sutton lists back-disorder factors (reaching, twisting, awkward and heavy items, repetition) and points to the Revised NIOSH Lifting Equation (1994). He calls it dated but still the reference. This is a source for the manual-handling threshold, next to ABS and Dhillon.

## Stewart & Lewis 2012: handling-related considerations (added 2026-12-07)

Source: M. Stewart & O. T. Lewis, *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*, 1st ed., Gulf Professional Publishing, 2012 (ISBN 978-0-12-397016-9; identity and completeness confirmed by RES). Local text in `references/stewart-lewis-2012-heat-exchanger-field-manual/`. A training-course style field manual for upstream oil and gas, written in bullet notes, US units, ASME VIII and TEMA. Figures (photos) were lost in conversion. Items marked *(Claude's link)* are my reading.

- **Frequency inputs (Ch. 3, Baffle Repair; Bundle Replacement; Cleaning Bays).** Leaf seals "shall be replaced every time bundle is removed". Retubing is a last resort, triggered among others when plugged tubes would exceed 10% of the total. Cleaning in the bay can take 12 hours or more per bundle. *(Claude's link)* These are inputs for the frequency and duration columns of an exchanger line, not thresholds for the author's matrix; the 10% plugging limit is the book's value [S].
- **Cleaning on the run (Ch. 3, Cleaning Techniques).** "Can the heat exchanger be cleaned on the run? Possibly; service specific." *(Claude's link)* A question for the matrix: whether a bundle pull is needed at all for routine fouling.

## Open items moved out of the draft (2026-12-07, first full draft by GhostWriter)

The draft is kept clean for reading. Every item below stands in the text without a marker and is still open.

**Author input needed**
- §2.3: From the field slot: a device chosen by habit (monorail or davit inspected for years and hardly used, or a frequent removal with no provision). [ASK: anecdote]
- §2.4.3: how removals between the year-based bands and the plant's shutdown cycle are banded. The draft uses F3 = every 2–5 years (Claude's proposal; author said "every 5 years"). [ASK]
- §2.4.3, Figure 2.2: the routine/shutdown marker column is EIC's reading of the author's words on shutdowns. To confirm.
- §2.2: rule reworded to the impersonal register ("decide … the site decides which solution is possible"); brief had "tell you". To confirm.
- §2.4.5: the line between manual and powered devices is left to the project and Ch. 5; the author's own line is wanted. (The mh_navis value is client-typical and is not used.)

**Claude's proposals, now in the text without a marker; confirm or replace**
- Opening: the 300 kg motor vs 300 kg valve example; "over thirty years" (design life figure, as in Ch. 1, unconfirmed).
- Figure 2.1: every cell assignment of the zone grid (derived from the author's bands; the W2-F1 "C1 or B" and W6 "C4" cells are Claude's).
- Figure 2.2 and §2.5: the whole sample unit and every value (60 kg cover, 15 kg element, 450 kg motor, 700 kg rotor, 180 kg valve, 95 kg PSV at 12 m, 1.2 t cover, 9 t bundle, 3.0 m line, 3.4 m stack-up, 2.5 m steel).
- §2.3.1: "improvised lifts are where handling incidents start" and the examples (hoist hung from a pipe, sling round a handrail).
- §2.3.2: "examined forty times for every lift" (arithmetic illustration, 2 examinations/year × 20 years).
- §2.4.1: "removable part" defined as a book term (CQA suggestion; proposed to EIC for the Terminology table). Pump set split into motor / bearing housing and rotor / seal / set.
- §2.4.2: the reasons given for each boundary (what changes at 1.5 t, 3.5 t, 5 t); the device list for 40 kg–1.5 t; splitting a part to move down a band; "my 25 kg band is higher because it applies to a part handled at a comfortable height"; the height and posture correction moving a 20 kg part to W2/W3.
- §2.4.2: "the agreement suggests a common origin in US military human-engineering criteria" (marked in text as unverified; RES research note, MIL-STD-1472 [CHECK]).
- §2.4.3: Table 2.3 example parts per band; "four bands are enough"; shutdown cranes make one more lift cheap.
- §2.4.4: zone code instead of a product, and the argument for it; reading of the grid row by row; criticality modifier = one frequency band higher.
- §2.4.5: Table 2.4 sub-classes (B1–B4, C1–C4, D1, E1–E2); E2 includes sequential lifts; "permanent generally preferred" (onshore position not given by the author).
- §2.4.6: definitions of the three criteria; anchored scales of Table 2.5; 1 = best; weights 0.5/0.3/0.2 and all scores in Table 2.6; ranking per zone; the scoring panel (maintenance engineer, lifting specialist, operations, maintenance operative); "a difference of 0.1 is not a reason to choose".
- §2.4.7: constraints as yes/no, not scored; the five-element height stack-up; Figure 2.3 to be drawn.
- §2.4.9: what the matrix covers at 30/60/90%.
- §2.6: all traps except the three from the brief.

**Sources to verify**
- LOLER intervals via HSE web guidance [V in research.md]; footnote cites the HSE page; regulation 9 reference [CHECK].
- HSG221 full title and para. 249 [V in research.md for the content; title wording CHECK].
- ABS paper: title, year (c. 2015) and the 11/20/40 kg values [V, medium]; the headroom/twist multipliers [S] are mentioned without values.
- ISO 11228-1, EN 1005-2, NORSOK Z-008: editions [CHECK]; NORSOK S-002:2025 permanent-access clause unread [CHECK].
- Kahneman and Klein cited through McLeod (MC15-13-001); original not read.
- EEMUA 101 and NORSOK R-002 Annex B are in the brief's references but not cited in the draft, because their content has not been read [CHECK].
- Page numbers for every citation [CHECK page].

**Register IDs behind the citations in the draft**
- Barker §3.7: BA17-03-038 (table), -040 (exchangers, 900 kg), -041 (pumps, 900 kg), -042 (small components 135 kg), -043 (platform/grade access).
- Sutton: Ch. 11 SU17-11-011 (crane wear); Ch. 15 SU17-15-012 (NIOSH); Ch. 16 SU17-16-018, -019, -020 (valve criticality, editing-gap caveat in footnote 2).
- McLeod: Ch. 21 MC15-21-079, -061 (S-002 2004 quotes); Ch. 12 MC15-12-005 (two-axis notation); Ch. 3 MC15-03-029 (biases); Ch. 13 MC15-13-001 (Kahneman and Klein); Ch. 19 MC15-19-013 (HRA, relative judgements).
- Gullo & Dixon §10.3.3: GD21-10-044 (quote corrected to source wording).
- Dhillon: Ch. 4 DH99-04-028 (scales vary, quote), DH99-04-019 (handling factor, electronics, secondary); Ch. 5 DH99-05-035 (25 lb, 1972 DoD handbook, secondary); Ch. 6 DH99-06-009 (Table 6.2, 1956 study, max capacity, secondary); Ch. 7 DH99-07-019 (weight misjudgement, secondary); Ch. 9 DH99-09-031 (hard-time quote), DH99-09-006 (Delphi for subjective data).

## EIC review round 1 (2026-12-07): changes and new open items

- **First person now carries only the author's recorded words** (p034: his bands as given 2026-12-07). The device list for 40 kg–1.5 t and the "growth" explanation moved to a new impersonal paragraph; both are Claude's proposals. The reasons for each boundary (p037) are rewritten impersonally and remain Claude's proposal, [ASK] the author's own reasons.
- **Rules turned into project options**, pending the author: height/posture band raise (p043), criticality modifier (p056), F4 economics (p050). Risk-largest-weight sentence cut (p068). [ASK] whether these are his rules.
- **Captions** of Figure 2.1 and Tables 2.5/2.6 now say "illustrative; each project sets its own". [ASK] the author's own grid cells, anchors, scores and weights.
- **F3**: text uses his words "every 5 years"; Table 2.3 shows "every 5 years (provisional: 2–5 years)". [ASK] banding between 2 years and the shutdown cycle.
- **Permanent vs portable onshore** (p062): HSG221 kept attributed; [ASK] the author's onshore position.
- **Bundle extractor B4** in Table 2.4 depends on boundary question 10 (MEMORY Open questions), still pending.
- **Cut** as unsourced: "improvised lifts are where handling incidents start"; "the most complete published example"; "a part reached only by ladder cannot be rigged safely"; "but still the reference" (Sutton); the common-origin speculation → [CHECK: MIL-STD-1472 as common origin of the 11 kg / 1525 mm values]; "equal to the bundle length plus the extractor length" → "pull space for the bundle and the extractor".
- **Design life**: "30 years" replaced by "the life of the plant" (consistent with Ch. 1 open [CHECK]).
- **Arithmetic**: LOLER 12-month examination for lifting equipment → 20 examinations per lift for a device used once in 20 years.
- **References**: HSG221 title corrected (*Technical guidance on the safe use of lifting equipment offshore*, 2nd ed., 2007, ISBN 978 0 7176 6229 6, per ch05 research.md [V]); list alphabetical; S-002 edition stated at each mention.
- **Cross-reference form used in this chapter** (proposed for the whole book): "Chapter N" for whole chapters; "§N.N" for sections within a sentence; "Section N.N" only at the start of a sentence; "Figure N.N" / "Table N.N" for figures and tables.
- **Spelling**: the one American form is "organization" inside the Dhillon quote (p052), kept as quoted.

## EIC/CQA review round 2 (2026-12-07): changes and new open items

- **Frequency bands made contiguous**: F1 under 1 year (his "more than once a year"); F2 from 1 up to 2 years; F3 over 2 up to 5 years; F4 the plant's shutdown cycle. **F3 lower bound (over 2 years) is the editor's reading of the author's "every 5 years", to confirm.** p045 keeps his words.
- **Weight band convention**: each band includes its upper limit and excludes its lower one (exactly 40 kg is W2). Editorial convention, to confirm.
- ~~**Table 2.6 re-scored against the Table 2.5 anchors**: C1 cost 5 (dedicated device examined for life) → total 2.6, rank 3; B3 rank 2. §2.5.3 and Figure 2.2 now select B3 (beam clamp on the rack beam) for P-201A motor and rotor. All illustrative. [ASK: the author's own site-overrules example.]~~ Superseded by revision 4 (beam clamp rule).
- **§2.5.3 reasoning restated**: the obstruction is the 12 in line crossing the monorail travel path, not hoist height.
- **Figure 2.3 (to be drawn)**: height stack-up for (1) monorail with trolley hoist, (2) chain hoist on a fixed lifting point, (3) beam clamp with chain hoist; each shows structure, device, hoist closed height, rigging, part and lift clearance. Source file to go in `figures/`.
- **Barker**: "presents its values as typical practice" removed (not Barker's words); Table 2.2 now "practice table; no basis given".
- 21 paragraphs over 130 words split at their second idea; new IDs assigned to the second halves.
- Takeaways now define "zone", "shutdown handling procedure" and "Mechanical Handling Philosophy" inside the bullet. ABS and HSE spelled out at first use. HSG221 ISBN kept (ch05 research.md:15 [V], EIC ruling).

## EIC review round 3 (2026-12-07)

- **Selection rule (EIC option a), to confirm with the author:** the zone sets the candidate classes (Figure 2.1 cells now list them; bold = a permanent device is a candidate), the ranking orders them, the site removes what it cannot accommodate, and the highest-ranked remaining method is selected, even a portable one. Applied in p010, p011, the Figure 2.1 caption, §2.4.4, §2.4.8, §2.5.3, §2.7, the Takeaways and the Checklist. The candidate lists per cell are Claude's illustration.
- F-bands in Table 2.3 now read "Interval …" so that F1 matches "more than once a year".
- ~~[ASK] (CQA N3, via EIC): a part removed every 6–10 years outside a shutdown (realistic where the plant's shutdown cycle is 10–15 years) falls between F3 (up to 5 years) and F4 (shutdown cycle only). Which band does it take?~~ Answered by the author 2026-12-07: bands stay as drafted (see "Author answers").

## Revision 4 (2026-12-07): prepared beam-clamp positions (author's rule, settled in MEMORY)

- Applied: Table 2.4 B3 renamed; new paragraph "Prepared beam-clamp positions" after the HSG221 paragraph; Figure 2.2 conditions; §2.4.7 and §2.4.8 conditions; §2.5.2 FV-203; §2.7; new Trap quoting his words "We'll use a beam clamp, nothing to do"; new Checklist item.
- ~~**[ASK] B3 cost score changed from 2 to 3** (Claude's re-scoring: the prepared position is structural work). Weighted total 2.7; C1 (2.6) now ranks above B3 in Table 2.6. To confirm.~~ Answered by the author 2026-12-07: "B3 cost 3 is fine, keep it".
- ~~Consequence for the worked example: on the illustrative ranking, the pump motor P-201A and its rotor now take C1 (a padeye on the rack beam), with B3 at a prepared position noted as a close alternative that can stand in for the padeye. FV-203 keeps B3 at a prepared position. All values illustrative.~~ FV-203 superseded by revision 4b: it now takes C1 as well.
- **Revision 4b (EIC):** FV-203 now takes C1 (padeye on the platform beam, rated for the load, Structural); B3 at a prepared position named as the close alternative. The worked example therefore has no B3 selection.
- [ASK] With the prepared position counted as structural work, C1 outranks B3 wherever both are candidates, so the method never selects a beam clamp unless the site rules out the padeye. When do you choose a prepared beam-clamp position over a padeye? (Your words: "padeyes and beam clamps are only exchangeable if …".) An example from you would give the chapter its B3 case.

## Author answers (2026-12-07, after sign-off)

- **N3 answered (author, verbatim in substance):** "We don't know the turnaround cycle, so leave it as is (call it shutdown cycle). The other frequencies might be independent from turnarounds for any reasons." Decision: the bands stay as drafted. F4 is "the plant's shutdown cycle" (term: shutdown cycle); the year-based bands F1–F3 are independent of shutdowns. No change to draft.md.

## Pending pickup items (apply at /pickup after the author's review; draft frozen)

- ~~Trap "We'll use a beam clamp, nothing to do." (draft line ~458) → "They will use a beam clamp, so nothing to do." His recorded words; only "beam clamp" as two words and normal capitals changed (EIC ruling 2026-12-07). Same wording in every chapter.~~ done 2026-12-07
- ~~Term change (author, via EIC 2026-12-07): "removable part" is replaced by the author's terms "removable equipment component", "removable equipment part" and "equipment part", used interchangeably by context. Apply to all 15 occurrences, including the §2.4.1 definition paragraph ("A **removable part**, as the term is used in this book, …"), the Traps, the Checklist and the Takeaways. Ch. 3–8 use "removable equipment part" as the default form.~~ done 2026-12-07

## Pending pickup items (added 2026-12-07, via EIC/CQA)

- ~~Figure 2.2, the PSV-204 conditions cell: add "gate in the handrail", which the §2.5.2 text already gives (found by CQA during the Ch. 6 M3 check).~~ done 2026-12-07
- ~~SWL basis (author, 2026-12-07): the SWL of a lifting point covers the heaviest part plus the hoist and the rigging. Check every SWL and "rated for" wording in Ch. 2, e.g. "rated for the heavier of motor and rotor".~~ done 2026-12-07
- ~~Terminology (CARD check, cards/_check.md §A): "laydown area" becomes "laydown zone"; "turnaround" is removed (kept once, in Ch. 7 §7.5.6); "lifting plan" is used only as a boundary term.~~ done 2026-12-07
- ~~Sutton reference format → '(2nd ed.)' (EIC, 2026-12-07).~~ done 2026-12-07
- ~~Ladder rule (author, 2026-12-07): add a site-constraint line saying that a ladder is not acceptable when parts are carried up or down, and is used only for bolting access and isolation. Whether fitting a blind counts is still open with the author.~~ done 2026-12-07
- ~~Owners (EIC, 2026-12-07): Ch. 2 owns valve criticality and the Barker §3.7 table. Ch. 2 needs no change; Ch. 5 and Ch. 8 point back to it.~~ done 2026-12-07
- ~~Ladder rule, addition (author, 2026-12-07): "the manual handling limit is 20-25Kg. for isolation as well. if blinds are heavier, ladder is not acceptable". Isolation from a ladder is allowed only where every blind, spade or part handled is within W1 (up to 25 kg); heavier blinds need a platform or another aid. Add this to the ladder line.~~ done 2026-12-07


## Pickup revision (2026-12-07)

Draft unfrozen by the Editor for this one revision. All changes are exact string replacements; no paragraph ID changed, moved or reused. New IDs p143–p145 come from paragraph splits only.

1. **Trap wording.** p103: "We'll use a beam clamp, nothing to do." → "They will use a beam clamp, so nothing to do." (author's recorded words).
2. **Term change, "removable part(s)" → "removable equipment part(s)"** (15 places): p009 (Figure 2.2 column header), p010, p027, §2.4.1 heading (p028, "List the Removable Equipment Parts"), p029, p116 (×3; the definition now reads "A **removable equipment part** (also called a removable equipment component, or simply an equipment part), as the term is used in this book, …"), p032, p047 (Table 2.3 header), p088, p103 (Traps), p108 (Checklist title and first item), p110 (Takeaways). No "removable part" remains.
3. **Figure 2.2, PSV-204 conditions cell** (p009): "Gate in the handrail; barriered drop zone at grade".
4. **SWL basis** (lifting point rated for the heaviest part together with the hoist and the rigging; no margin): p009 Figure 2.2 rows P-201A motor ("rated for the heavier of motor and rotor together with the hoist and the rigging"), P-201A rotor ("Padeye rated for the heavier part together with the hoist and the rigging"), FV-203 ("rated for the load together with the hoist and the rigging"); p094 ("heavier of the two loads together with the hoist and the rigging"); p095 ("a padeye rated for the load together with the hoist and the rigging"); p137 ("rated for the heavier of motor and rotor together with the hoist and the rigging"). p131 ("a padeye of stated rating"; "its rating, its safe working load and its inspection are defined (Chapter 5)") left as is: it defers to Ch. 5, which owns the rule.
5. **Terms.** "laydown area": none in Ch. 2 (all already "laydown zone"). "turnaround": one use only, p045 §2.4.3 ("also called turnarounds"), kept. "lifting plan": no use in Ch. 2.
6. **Sutton reference** (p112): "Sutton, I. (2017). *Plant Design and Operations* (2nd ed.). Gulf Professional Publishing."
7. **Ladder rule, site constraint** (§2.4.7, after the Barker access-table sentence in p130; split into new paragraph p143): "A ladder serves bolting access and isolation only, and never the carrying of equipment parts up or down. Isolation from a ladder is acceptable only where every blind, spade or part handled is within weight band W1 (up to 25 kg); heavier ones need a platform or another aid (Chapter 5)."
8. **"expert".** p110 Takeaways: "Several experts score each method" → "Several experienced people score each method" (matches p072). Remaining uses, for the Editor:
   - p003: "the first place in this book where expert judgement is turned into numbers" (concept; not tied to a citation in that sentence; points forward to p072).
   - p072: "Every number in Tables 2.5 and 2.6 is an expert judgement" and "the principle of structured expert judgement, of which the Delphi method is one form; Dhillon names Delphi …" (concept, cited to Dhillon 1999, Ch. 9).
   - p074: "the conditions, set out by Kahneman and Klein, under which expert intuition can be trusted" (concept, cited to McLeod 2015, Ch. 13).
   No use as a job title in the book's own voice. The proposed definition of "expert" (MEMORY.md Terminology, AWAITING AUTHOR; placement at the first use of "expert judgement", §2.4.6) is not applied: it waits for the author.
9. **Close-copy scan** (copycheck.py), hits outside the References list:
   - p019: "because they are subject to a high level of wear and tear" (Sutton 2017, Ch. 11) → paraphrase "because they wear heavily (Sutton 2017, Ch. 11)"; "stresses the point" keeps Sutton's "particularly important".
   - p115: unquoted "where frequent access is necessary or easy access is critical" (NORSOK S-002 2004 as quoted by McLeod 2015, Ch. 21) → made part of the marked quote: "[w]here frequent access is necessary or easy access is critical, the access shall be permanent" (checked against the McLeod Ch. 21 text).
   Re-run: only References-list hits remain (p112).
10. **Paragraph splits (≤130 words):** p130 → p130 + p143 (ladder line); p094 → p094 (motor) + p144 (bearing housing and rotor); p095 → p095 + p145 (B3 alternative and two-point rigging).

Stylecheck: unchanged from before the revision: "[numeral starts sentence] 249)." (p062, "para. 249", false positive) and "2015)." (References list, false positive); spelling 6 British / 1 American, the American form being "organization" inside the Dhillon quote in p052 (quote, kept).

## Terminology unit (2026-12-07)

Author's terminology rulings of 2026-12-07 (MEMORY.md decision log) applied to `draft.md`. Ruling numbers as in the EIC brief: (1) W1 "below 25 kg"; (2) selection by frequency; (3) 3.5–5 t band; (4) lifting beam = below-the-hook spreader only; (5) access for frequent work; (6) CARD [ASK] items. Ch. 2 is the home of rulings 1–3.

Ruling 1 (W1 below 25 kg; W2 starts at 25 kg, upper limit wording unchanged):
- p006 (Figure 2.1): "**W1** up to 25 kg" → "**W1** below 25 kg"; "**W2** above 25 kg to 40 kg" → "**W2** 25 kg to 40 kg".
- p034: "Under 25 kg, a part is…" → "Below 25 kg, a part is…"; "Between 25 and 40 kg" → "From 25 kg to 40 kg".
- p036 (Table 2.1): W1 "up to 25 kg" → "below 25 kg"; W2 "above 25 kg to 40 kg" → "25 kg to 40 kg".
- p118 (boundary note): "Each band includes its upper limit and excludes its lower limit: a part of exactly 40 kg is in W2, a part of 41 kg in W3." → "Band W1 is below 25 kg, so a part of exactly 25 kg is in W2. Each band from W2 upwards includes its upper limit: a part of exactly 40 kg is in W2, a part of 41 kg in W3."
- p041: "reaches higher, to 25 kg" → "reaches higher, to just below 25 kg".
- p143 (ladder/isolation rule): "within weight band W1 (up to 25 kg)" → "(below 25 kg)".
- Unchanged: p037 "At 25 kg the task changes from one person to two" (consistent with W2 starting at 25 kg); Table 2.2 source values (ABS 20–40 kg, Dhillon 25 lb) are the sources' own thresholds, not W1.

Ruling 2 (selection depends on frequency):
- p083 rewritten and split (new p147 for its second half). Old: "Among the candidate methods of the zone that the site allows, the highest-ranked is selected, even a portable one where the ranking puts it first." New: "Selection depends on frequency. For frequent removals (F1 and F2 in Figure 2.1), a fixed device is always preferred where the site allows one: the highest-ranked permanent candidate that the site allows is selected, and a portable method only where the site rules out every permanent one. For other removals, the highest-ranked candidate that the site allows is selected, permanent or portable." p147 keeps the old remainder unchanged (site constraints decide which permanent device; next-ranked taken; third dimension).
- p007 (Figure 2.1 caption): "…and the highest-ranked remaining method is selected." → "…and the method is selected by frequency (§2.4.8): a fixed device for frequent removals where the site allows one, otherwise the highest-ranked remaining method."
- p010: "…and the selected method is the highest-ranked candidate of the zone that the site permits." → "…allows. For a frequent removal, the selected method is a fixed device wherever the site permits one; otherwise it is the highest-ranked candidate of the zone that the site permits." Split for length: new p148 starts at "Every selection carries its conditions…" (text unchanged).
- p054 (row W2, 30 kg part removed every few months): "a fixed lifting point with a chain hoist (C1) or a portable device is the better choice" → "a fixed lifting point with a chain hoist (C1) is the better choice, or a portable device where the site allows no fixed one".
- p108 (Checklist): "Method selected: highest-ranked candidate the site allows; …" → "Method selected: a fixed device for frequent removals where the site allows one, otherwise the highest-ranked candidate the site allows; …".
- Unsure: "frequent removals" is mapped to F1 and F2. Basis: p124 already calls F1 and F2 "frequent removals", and Figure 2.1 bolds permanent candidates in exactly those columns. The author's access ruling uses "more often than once a year" (F1 only) as "very frequent". Author to confirm whether the fixed-device preference covers F1 and F2 or F1 only.

Ruling 3 (3.5–5 t):
- p034: "Above 3.5 t the choice is limited to monorails of that capacity, and above 5 t…" → "…monorails of that capacity or an overhead travelling crane, and above 5 t…".
- p036 (Table 2.1, W5): "Monorail of that capacity, or crane" → "Monorail of that capacity or overhead travelling crane".
- p055 already read "only monorails of that capacity or an overhead travelling crane remain": unchanged.

Ruling 4 (lifting beam):
- p085: "a lifting beam is added" → "a structural beam with lifting points or a monorail beam is added".
- p105: "Structural engineering adds a lifting beam, a monorail, …" → "adds a structural beam with lifting points, a monorail, …".
- p078 (height stack-up, "the rigging: slings, shackles and, where used, a lifting beam") is the below-the-hook spreader: unchanged.

Ruling 6 (CARD items):
- p050: "(Figure 2.2)" → "(Figure 2.2) [ASK: author to confirm]" (routine/shutdown marking).
- p059 (Table 2.4 caption): added "[ASK: author to confirm]" (handling sub-classes).
- p060 (Table 2.4, row B2): "A-frame" + "[ASK: author's physical description of the A-frame]"; "hoist trestle" + "[ASK: author's physical description of the hoist trestle]". Ch. 2 has no prose definition of either; Table 2.4 B2 is where they are introduced, so the markers sit there.

Ruling 5: no access-hierarchy text in Ch. 2 to align; p143 ladder rule only changed for ruling 1.

Checks: `desk.py ids ch02` (2 IDs added: p147, p148); stylecheck: only the intended [ASK] markers and two pre-existing "numeral starts sentence" hits in citations (lines with "249)." and "2015)."); spelling mix unchanged from before the unit; copycheck: hits only in References (p112).

## Rulings unit 2 (2026-12-07)

- **p042** (Manual handling limits), rewritten: W1 "below 25 kg" now based on ISO 11228-1:2021, 4.2.3.2 (reference mass max 25 kg, decreasing with frequency) and Table 3 (25 kg men 20–45; 20 kg women 20–45 and men <20 or >45; 15 kg women <20 or >45). All [V] in research.md. States that W1 is the upper value of the standard, not a value for every person or frequency.
- **p149** (new): other sources mentioned only: HSE INDG143 (risk filters, "not safe limits"; [V]), NIOSH via Sutton (moved here from p042), EN 1005-2 (scope only, no values: values are [CHECK] in research.md), ISO 45001:2018 6.1.2 duty to assess, no mass, with `[CHECK: clause 6.1.2 against a licensed copy]` (research.md tags the clause [B]). No kg figure attributed to OHSAS 18001 or ISO 45001; OHSAS 18001 not mentioned. Closing sentence: acceptability checked against national regulation and the site risk assessment.
- **p143** (ladder rule): now "A fixed (marine) ladder is tolerated as a means of access, but it is a poor one"; bolting access and the W1 isolation exception kept; "A portable ladder is not a handling or access solution in this book (Chapter 5)". p024 (Sutton's "no ladders") and p130 (Barker, fixed ladder) unchanged: source wording.
- **p112** (References): HSE (2020) INDG143, revision 4, added; standards line now ISO 11228-1:2021 (full title, 2nd ed.), EN 1005-2:2003+A1:2008 (full title), ISO 45001:2018 (full title).
- Open: ISO 11228-1 clause numbers were read from the official preview (research.md open check 3); EN 1005-2 values unverified, so none quoted.
- Checks: stylecheck no new findings (pre-existing: p285/l538 numeral flags, mixed-spelling count unchanged); copycheck only References hits.

### Rulings unit 2, addendum: "frequent" = F1 only (author)
- **p045**: "More than once a year is frequent (band F1), the only band that the book calls frequent" (was "very frequent"); last sentence shortened for length.
- **p007** (Fig. 2.1 caption), **p010**, **p083**, **p108** (Checklist 2): the fixed-device preference now applies to "frequent removals (band F1)" only; p083 was "F1 and F2".
- **p124**: "Removals in bands F1 and F2 make a dedicated device a candidate …. Only F1 is frequent, so only there is the fixed device preferred where the site allows one (§2.4.8)." The grid itself (bold C in F1 and F2) unchanged: candidacy, not preference.
- **p055**: W4/W5 and W6 sentences now say "removals in bands F1 and F2" instead of "frequent".
- p054 (30 kg part removed every few months) is F1 and unchanged. No belt-check MEWP example in the chapter.

## Risk-mitigation passage (2026-12-07)

Source: MEMORY decision log 2026-12-07 ("The lifting matrix as a risk-mitigation matrix"; author: "Yes, as read"), brief "Addition", research.md "The matrix as a risk-mitigation matrix: risk standards". EIC/CQA correction applied: no multiplied risk number, no "weight × frequency" product, the author's "risk score" phrasing not quoted.

- **Placement:** §2.4.4 Step 4, directly after p053 ("Why a zone and not a product") and p123 (McLeod "2B"), before p054 ("Reading the grid"). It builds on those two paragraphs instead of a new numbered section, so no renumbering (§2.4.9 references in Tables 2.5/2.6 unchanged).
- **p150** (new): "The zone grid read as a risk matrix." Author's position ("In my reading"): handling is a risk in itself; weight band = consequence, frequency band = likelihood (exposure per removal); the zone keeps them apart like a risk matrix; heavier or more frequent → more mitigation.
- **p151** (new): read inversely the grid is a risk matrix; ISO 31000:2018 definition quoted ("effect of uncertainty on objectives", [V]); Note 3 paraphrased with `[CHECK: Note 3 wording against the published text]` ([S]); IEC 31010:2019, Annex B, B.10.3, Fig. B.17 ([V]); stated as analogy, not a standard method; no source found using weight and frequency to select a handling method.
- **p152** (new): bands, grid, ranking and selection unchanged; distinguishes this "risk" from the Step 6 risk criterion (method comparison within one zone); a zone is a level of handling risk, the handling class its mitigation.
- **p112** (References): ISO 31000:2018 (2nd ed.) and IEC 31010:2019 (Ed. 2.0, B.10.3, p. 113, Fig. B.17) added to the standards line. ISO 31000:2009 and ISO Guide 73 not cited (withdrawn).
- **For the author to confirm:** "weight band carries the consequence side, because a heavier part does more harm in a failed lift" is the EIC/RES reading of his analogy (MEMORY), not his own sentence.
- **Open checks:** ISO 31000:2018 clause locator for the definition (3.1 assumed, not cited); Note 3 wording; IEC 31010 page against a purchased copy (research.md open checks 1–2).
- **Checklist/Takeaways:** no line added. The passage is a reading, not a check; Takeaways already hold 10 bullets (VOICE.md maximum). Option for EIC: fold "read inversely, it is a risk matrix" into Takeaway 3.
- **Checks:** `desk.py ids ch02`: 3 IDs added (p150–p152). stylecheck: one new "numeral starts sentence" false positive in References ("Ed. 2.0)"), like the existing l294/l547 ones; one new [CHECK] marker (intended); spelling mix unchanged. copycheck: hits only in References (p112).

- p150 (GhostWriter): "an engineered, permanent device for frequent removals" → "a fixed device for removals in band F1" (F1-only ruling).
- p151 (EIC): IEC 31010 "among its risk assessment techniques" (RES verified only clause title and contents). Takeaway 3 (p110): added "Read inversely, the zone grid is a risk matrix (§2.4.4)." (EIC).
- CQA return (21:18:59): R1 p150 examples after "a risk in itself" removed; R2 "the crew" → "the maintenance operatives"; R3 p151 per EIC wording "among its risk assessment techniques" (no unverified alias); S: "ISO 31000:2018, 3.1" with [CHECK: clause number].

## ISO 31000 sentence (2026-12-07)

EIC task: tighten the ISO 31000 citations in the risk-matrix passage (§2.4.4).

- **p151**: replaced "its notes describe risk in terms of consequences and their likelihood [CHECK: Note 3 wording against the published text]" with the verbatim 2009 Note 4 quote, register **ISO31000-02-002** (26 words), cited ISO 31000:2009, 2.1, Note 4; kept `[CHECK: ISO 31000:2018 3.1 Note 3 wording]` until a purchased 2018 copy is read. "Effect of uncertainty on objectives" stays cited ISO 31000:2018, 3.1 with its `[CHECK: clause number]` (register ISO31000-02-001 holds the 2009 2.1 wording).
- **p153 (new, split from p151 at a sentence boundary)**: added one sentence. Likelihood: "a frequency over a given time period", register **ISO31000-02-013** (2009, 2.19, Note 1), "retained as ISO 31000:2018, 3.7 [CHECK: note wording]". Risk mitigation: register **ISO31000-02-019** (2009, 2.25, Note 2). The register holds only a paraphrase for 2.25 ("sometimes called"); the standard's own wording is "sometimes referred to as". So only the term "risk mitigation" is in quote marks and the rest is paraphrase, not quoted. The IEC 31010 sentence, the analogy statement and the "no published source" sentence moved unchanged into p153.
- Split reason: p151 would have passed 130 words. Now p151 = 90 words, p153 = 93 words. `desk.py ids ch02` added 1 ID (p153); no ID changed or reused.
- **p112 References**: added "ISO 31000:2009, *Risk management — Principles and guidelines* (withdrawn; replaced by ISO 31000:2018)".
- Open: `[CHECK page]` for all three register items (local save has no printed page numbers).
- CQA suggestions (PASS 21:23:34): page locators added from register (02-002 p. 1, 02-013 p. 5, 02-019 p. 6). "a frequency over a given time period" verified verbatim in ISO 31000:2009 2.19 Note 1 (references/iso-31000-2009/full.md:774); marks kept.

## Seven-phase model unit (2026-12-07)

- **p154 (new)**, §2.4.1 after p116: "The phases the matrix serves." The matrix selects the method for phase 3 (LTS); the same method serves phase 5 (STL), in reverse order; handling steps derived for a part are listed by phase (set-up of devices in phase 1, out in 3, mirror in 5); phase 4 is not part of the matrix. Refers to §1.2.5 and Table 1.1; no redefinition. LTS/STL spelled out at first use. ~100 words. `desk.py ids ch02` added 1 ID; none changed or reused.

## New-direction unit (2026-12-07)

Author's direction (MEMORY 2026-12-07, after the critique): write from his practice; literature only where it supports, adds a number or source, or where the book departs; anecdotes optional; equations sourced and worked; checklists as forms; figure specs. Draft words (`wc -w`): **12,036 before → 14,459 after**. IDs: 152 before; 5 retired, 36 added; **183 now**. draft.md mtime after the unit: 2026-12-07 23:13 (final after the equation renumbering).

### Critique items (EIC list and qa/critique-verification.md)
- **F1 rule against the grid (critique MAJOR; EIC fix "where a device is needed (above W1)")** → p007 (Fig. 2.1 caption), p010, p083, Checklist C2.13: the fixed-device preference applies to band F1 "where a device is needed (above W1)". W1-F1 = A1 no longer contradicts. Opening motor "removed every year" (F2 by the book's bands) replaced: p002 now a 300 kg filter cover opened every 3 months (F1); p114 "filter cover opened every 3 months with no lifting point"; Takeaway 2 (p110) "removed several times a year". (Claude's example, illustrative.)
- **Padeye position (verification #2, PARTLY; author-asks D16 open)** → one wording, stated once in full at p136: "a padeye on the rack beam above the coupling of each pump set, between the motor and the bearing housing"; p009 (Fig. 2.2 motor row) same wording; p137 "the padeye at that position on each pump set"; p144 drops "directly above the pump" and refers to §2.5.3. **Open for the author (D16):** whether one padeye at the coupling serves both lifts plumb enough, or two lifting points (motor; bearing housing) are needed. Ch. 5 (PE-201A "above the pump") and Ch. 6 are not edited by this unit; if the author chooses two points, Ch. 5 and Ch. 6 follow.
- **Beam-clamp description given once (verification #8c, CONFIRMED)** → definition stays at p141 (§2.4.5). Back-references "(§2.4.5)" now in p071 (cost score), p081 (access), p084 (conditions), p103 (Trap; the author's quote kept), p105 (Back to the drawing board), Checklist C2.12, Fig. 2.3 spec. p113/p145/p136 only name the prepared position.
- **Band coverage (6–8 years outside a shutdown)**: no change, per the author's N3 answer ("leave it as is"); still on author-asks D18.
- **Cost criterion without a frequency term / no life-cycle cost computed (critique MAJOR)** → Eq. 2.1–2.3 (p160–p167) and the worked §2.5.4 (p176–p181, p189, p190); Table 2.7.
- **Stack-up "about 3.4 m (illustrative)" not computed** → Eq. 2.4 (p168, p169), Eq. 2.5 (p170–p172), worked in p135, p174, p175.
- **40 kg two-person limit unsourced (critique MAJOR, D20)** → p034: ABS two-person range 20–40 kg cited after the author's sentence (support, not his source). D20 stays open (is there his own source?).
- **Missing topics (critique MAJOR)**: weight contingency → p030 with `[CHECK: author, contingency on estimated weights]`; forklift as a method → named in the declared fleet (p158) only; Table 2.4 sub-classes unchanged (author to confirm, [ASK] kept). Not added (open for the author): jacking and skidding, ATEX-rated hoists, permanent devices seizing after years without use, NORSOK R-002 Annex B / EEMUA 101 (unread).
- **"Above 5 t only cranes" (D19)**: unchanged (author's ruling).
- **Output table lacks columns (MINOR)**: not changed; Fig. 2.2 spec keeps the 10 columns; Dimensions column could be added if the author wants it.
- **Fig. 2.3 caption only (MINOR)** → figures/ch02-3.md spec.
- Risk-mitigation passage p150–p153 and p123: unchanged (instruction).

### Author's practice written in (APD items, research.md; all project values kept out or marked)
- p155 + p187 "What a study without a matrix looks like" (§2.3.1): U5-097 (classes follow no rule: 270 kg pump heavy-crane class, 31 t filter portable class), U5-099 (thresholds promised, no table beyond 25 kg), U5-098 (permanent device for every component over 25 kg vs mobile cranes in the sheets), U5-039 (whole-item weights), U3-090 (no matrix; problems as procedure steps). **Author to approve this use of his firm's documents as counter-examples** (anonymised; no firm, client or project named).
- p156 "What enters the matrix": U5-002 (fix in place or take away), U5-003 (four triggers), U5-004 (exclusions; the 25 kg and 2½ in project values not used), U5-005 (one-off modification lifts out of scope).
- p117: heaviest piece named, not equipment weight (U3-005, U4-060; turbine upper casing and rotor, no values).
- p030: weight source reference, missing source = open item (U3-043).
- p157 "Which frequency is recorded": U5-012 (main overhaul task), U5-013 (passive items follow the removing task; the 10-year value not used).
- p158 "The declared fleet": U2-024, U2-110 (capacities not used).
- p159 "The order of lifting risk": U2-013, U2-014 (labels as in the source; presented as "in practice", not as a standard).
- p146 (extended): spared pair removable independently (U2-007).
- p173 "Parts removed together": U4-004 (combination rule).

### Literature cut to citations ("digest prose")
- §2.3.3: p023 rewritten from the author's argument, Barker/Sutton/S-002 as end citations; p188 split from it. Gullo & Dixon §10.3.3 quote removed (Gullo & Dixon removed from References; no other chapter back-references it from Ch. 2).
- p019: Sutton Ch. 11 crane-wear sentence cut.
- p041: Barker/ABS/Dhillon comparison reduced to three findings (p119 merged in).
- p043: Dhillon 1956 study narrative → citation (p120 merged in).
- p049: Dhillon hard-time quote → paraphrase with citation.
- p052: Dhillon "scales … may vary" quote cut.
- p072: Delphi sentence shortened. p129: McLeod HRA sentence shortened. p074 (Kahneman–Klein, owned by Ch. 2, referenced from Ch. 4 p097 via §2.4.6) kept.
- p149: NIOSH sentence shortened; closing sentence shortened.

### Equations (VOICE.md "Equations and worked numbers")
Numbered in order of appearance.
- **Eq. 2.1** present-value factor of a uniform series, a(i, N) = (1 − (1+i)^−N)/i. Source: Kneifel & Webb 2025, NIST HB 135e2025, Eq. 3-7, p. 28 (equivalent form), with Eq. 3-5, p. 22 for the single payment; Dhillon 1999, Ch. 8 discounting formulas (DH99-08-008). [V] per research.md "Equation source".
- **Eq. 2.2** LCC = C0 + (CE + f·CU)·a(i, N). Sum form: NIST HB 135e2025 Eq. 5-1, p. 69; Dhillon 1999 Ch. 8 LCC Model I (DH99-08-015); Barker 2017 §4.3 NPV definition (BA17-04-009). IEC 60300-3-3:2017 and ISO 15686-5:2017 by name only. The split of the recurring cost into examination and use: `[CHECK: author, formula]`.
- **Eq. 2.3** break-even frequency f* (algebra from Eq. 2.2; same CHECK).
- **Eq. 2.4** height stack-up H_req = h_d + h_h + h_r + h_p + h_c ≤ H_av: `[CHECK: author, formula]`. Barker 2017 §3.7 platform headroom 2100 mm (BA17-03-035) cited as an input for devices over walkways.
- **Eq. 2.5** sling-leg height h_s = (s/2)·tan β: `[CHECK: author, formula]`.
- Worked (all inputs illustrative, labelled): §2.5.3 p135/p174/p175: h_d 0.40, h_h 0.50, h_r 0.80 (h_s = 0.25 × tan 60° = 0.43 m + hardware), h_p 0.90, h_c 0.40 → H_req 3.00 m above baseplate; baseplate 0.40 m → steel at ≥ 3.40 m; 12 in line BOP 3.00 m, top ≈ 3.32 m; beam below gives H_av ≤ 2.60 m; beam above puts beam and trolley in 3.00–3.40 m. §2.5.4: i = 8%, N = 25, a = 10.67; f = 0.5 + 0.2 = 0.7/yr; monorail C0 15,000, CE 400, CU 400 → LCC 22,260; portable CU 1,350 → 10,080; f* = 1.9/yr (band F1); once in 20 years: 19,480 vs 720 (×27). Pattern: Dhillon 2002 Ex. 10.3 (DH02-10-015). Arithmetic checked (1.08^25 = 6.8485).
- New "In practice" statement for the author to confirm: the break-even lands in F1 on these illustrative inputs; presented as an illustration of why F1 prefers fixed devices, not as proof.

### Checklist as a form
p108 (title) + p182 header (project, unit/area, stage, reviewer, date, revision), p183 body C2.1–C2.16 with Y/N/NA, Evidence, Remark; p184/p185 part × check grid (C2.1–C2.15; C2.16 once per unit); p186 footer (open items to finding list; prepared, checked, accepted by client and EPC maintenance engineering). Duplicates removed: the beam-clamp and site-constraint lines no longer restate each other.

### Abbreviations expanded at first use (cards/glossary-seed.md part 2)
ABS (p034, moved from Table 2.2), OPEX and CAPEX (p021), HSE and NIOSH (p149; p062 now "HSE guidance HSG221"), NIST (p160), FEED (p132), EPC (Checklist footer, p186). Already expanded: LOLER (p019), CMMS (p050), RCM (p049), LTS/STL (p154). Designations not expanded: ISO, IEC, EN, NORSOK. UK/US exempt. PSV only in tags.

### Anecdote slots
No `[ASK: anecdote]` slot was in the text (the §2.3 slot was already moved to this file and is on author-asks A4). Nothing removed; §2.3 stands on the APD paragraphs p155/p187 instead.

### Retired IDs (never reuse)
- p024 (Sutton valve criticality paragraph): merged into p023/p188 as citation.
- p115 (NORSOK S-002 / Gullo & Dixon quotes): merged into p188; Gullo quote cut.
- p119 (Barker "manual" cut-off): merged into p041.
- p120 (ABS multipliers): merged into p043.
- p073 (Dhillon handling-factor precedent): cut as digest prose; Dhillon Table 4.15 stays in Table 2.2; replaced in function by p159 (the author's order of lifting risk).

### New IDs
p155–p190 (36): see the list in this unit's report; splits for length: p187 (from p155), p188 (from p023), p189 (from p177), p190 (from p181).

### Figures
figures/ch02-1.md (Figure 2.1 zone grid), figures/ch02-2.md (Figure 2.2 matrix extract), figures/ch02-3.md (Figure 2.3 height stack-up, three panels, panel (a) dimensioned from §2.5.3).

### Checks
- stylecheck: only pre-existing false positives (citation years "2015)." and "249)." read as sentence-start numerals; References "Ed. 2.0)"/"3.0)"), plus math false positives ("a(" spacing; "0 / 2" in worked arithmetic). Spelling: the one American form is now "Program" in the NIST title (References, proper title); "organization" left with the cut Dhillon quote. Markers: 3 × `[CHECK: author, formula]`, 1 × contingency CHECK (new); existing ISO/ASK markers unchanged.
- copycheck: References hits only, plus p149 "US National Institute for Occupational Safety and Health (NIOSH)" (proper name).
- Paragraphs over 130 words: p027 (131), p091 (132), p149 trimmed below 130; all new paragraphs ≤ 130.
- "turnaround": one use, p045 ("also called turnarounds"), kept from the pickup revision; EIC to confirm against the "one sanctioned use" (Ch. 7 §7.5.6).

### Open questions for the author (this unit)
1. D16: one padeye at the coupling, or two lifting points per pump set?
2. Contingency on estimated weights: his rule or project value?
3. Eq. 2.2 split (examination + frequency × cost per use), Eq. 2.4 stack-up and Eq. 2.5 sling height: confirm as his method.
4. Use of his firm's studies as counter-examples in §2.3.1 (p155, p187).
5. "The order of lifting risk" (p159): adopt as his ranking?
6. Declared fleet (p158), parts removed together (p173), spared pair (p146), what enters the matrix (p156): confirm as his rules.
7. Critique topics not covered: jacking and skidding, ATEX hoists, seized permanent devices, forklift as a sub-class.
8. D18 band gap, D19 above 5 t, D20 40 kg source: still open.
- Trap (GhostWriter): "the frequent removal" → "the most frequent removal" (F1-only ruling). LCC arithmetic in p180, p181, p190 rechecked: a = 10.67; 22,260 / 10,080; f* = 1.90; 19,480 / 720, ratio 27. All correct.

## CQA return fixes (23:15:53 version)

CQA report: qa/ch02-report.md, last section (1 BLOCKER, 10 MUST-FIX, 7 SUGGESTION). Only the IDs listed were touched. The coordinator's change to the trap ("the most frequent removal") was left as it is. Result: draft mtime 2026-12-07 23:20:21, **185 IDs**, 14,731 words.

- **B1 p041**: the pre-unit distinction is restored. ABS: above 11 kg when the load is placed above 1525 mm or supported during removal. Dhillon's checklist (1972 US military handbook): units over 25 lb, about 11 kg, within normal reach. The lower values apply to loads that are placed high, supported during removal or out of normal reach.
- **M1 p045**: "every 2 to 5 years the third". The sentence that implied full coverage ("year-based bands therefore stop below …") is replaced by: a part removed less often than every 5 years but outside a shutdown falls between the bands `[CHECK: author, band for intervals over 5 years outside shutdown]`. p121 needed no change, because it makes no coverage claim.
- **M2 p136 → new p191**: `[CHECK: author, padeye position and number (D16)]`. p191 states that a padeye above the coupling is not above either centre of gravity, and that an angled hoist is moderate to high risk (§2.4.6). The motor is lifted vertically only with a lifting point above its centre of gravity, so the model fixes the padeye where each part hangs plumb and adds a second padeye where one position cannot serve both parts. p136 is unchanged.
- **M3 p142**: "the fixed cost of a monorail, its purchase, structure and yearly examination, is the same …", in line with Eq. 2.2.
- **M4 p175 → split, new p194**: carrying the motor over the line needs steel at 3.32 + 0.40 + (0.40 + 0.50 + 0.80 + 0.90) = **6.32 m, about 6.3 m** above grade. Note for CQA: the figure follows from the stack-up of §2.5.3; the motor's lowest point clears the top of the line by h_c. CQA's "about 6.7 m" would hold only if the 0.40 m baseplate height were added on top. figures/ch02-3.md panel (a) gains an inset with the same numbers.
- **M5 p181**: "That is the reason behind …" → "This is consistent with the frequency rule of §2.4.8, which is the author's ruling and does not rest on these illustrative costs".
- **M6 p002**: "Over a plant life of 25 years the cover is lifted 100 times" (4 per year × 25).
- **M7 p162 → split, new p193**: the two standards are now cited with editions. ISO 15686-5:2017, 3.2.2, NPV "sum of the discounted future cash flows" (short quote, marked); IEC 60300-3-3:2017, Annex B, B.5, title only; `[CHECK: discounting clauses of both standards not read]`.
- **M8 p125 + p112**: NORSOK Z-008 `[CHECK: edition]` in the text and in References.
- **M9 p074**: rewritten in the book's voice, with McLeod as end citations. The Kahneman–Klein conditions are kept (Ch. 4 p097 refers to them via §2.4.6). Added: the scores are given independently before they are discussed.
- **M10 p112**: Kneifel & Webb moved before McLeod.
- **S1**: p123 folded into p053. **p123 retired.** p053 is 125 words; the risk passage p150 still follows "two-axis notation".
- **S2**: p189 folded into a shortened p177 (122 words). **p189 retired.**
- **S3 p002**: the opener is now a 300 kg basket strainer cover, clearly a different item from the 60 kg F-202 filter cover.
- **S4**: skipped (already on author-asks D24).
- **S5 p055 → split, new p192**: in band F3 a dedicated device stays a candidate for W4 parts next to the mobile crane; above 3.5 t in F3 and at the shutdown cycle, the mobile crane takes over. This now matches Figure 2.1 (W4-F3: C, D).
- **S6**: β given in degrees (p172); "lifting eyes" (p135, and the Fig. 2.3 spec).
- **S7 p112**: HSE *Thorough examination of lifting equipment* gets `[CHECK: year]`.
- **Length**: p045 trimmed to 127 words, p053 to 125; p055, p162 and p175 split (new p192, p193, p194). The new IDs p191–p194 come from `desk.py ids ch02`.
- **Retired IDs, cumulative for the unit**: p024, p073, p115, p119, p120 (new-direction unit); **p123, p189** (CQA return folds).
- **Checks**: stylecheck shows only the known false positives (citation-year numerals; "a(" math spacing; "0 / 2" in the arithmetic). copycheck flags only References and the NIOSH proper name.
- CQA round 2: R2-1 p181 "which is the author's ruling" → "which is my rule"; "which is band F1" → "which lies in band F1". R2-2 p136 "lifted vertically" → "lifted" (p191 explains the plumb-lift condition).

## EIC line-by-line fixes (2026-12-07)
- EIC-M1 p136, p137, Fig. 2.2 (p009) P-201A rows: padeye position neutral until D16 ("positioned so that each part hangs plumb … one shared padeye or two [CHECK: author (D16)]"; rotor row "C1 (the motor's padeye, or a second one; D16)"); p191 kept as the explanation.
- EIC-M2 p021: "used several times a year".
- EIC-M3 p117: heavy-duty gas turbine opened in place, [CHECK: author].
- EIC-M4 p132: as-built review (Chapter 6).
- EIC-S1 p138: "no way out but an improvised lift at every removal".
- CQA R4 (EIC delta): R4-1 p144 shared padeye conditional on plumb (D16); R4-2 p137 "heavier part it serves"; R4-3 p009 rotor row "Shared with motor, or its own padeye (D16)"; R4-4 p136 trimmed ("and needs no beam through the rack" cut).

## Reopen 2026-12-08 (BookCritique round 2, EIC fix list; GhostWriter)

Backup before edits: scratchpad ch02-pre-reopen.md. IDs: 185 → 189. **Retired (never reuse): p151, p153** (risk-matrix passage trimmed into p150 + p152, S1). **New: p195–p200.**

| Fix | IDs | What changed |
|---|---|---|
| B1 stack-up for C1 | p009, p011, p195 (new), p099, p194, p136, p197–p199 (new), p191, p137 | Illustrative rack geometry stated (bents at 6 m, Barker 2017 §3.7; lowest tier TOS 5.0 m, second 6.5 m; transverse beam 0.30 m deep, underside 4.70 m; each pump set under a bent, axis below the beam; 12 in line at 3.0 m BOP crosses only the travel path). Eq. 2.4 for the padeye: 0.15 + 0.50 + 0.80 + 0.90 + 0.40 = 2.75 m ≤ 4.70 − 0.40 = 4.30 m (passes, 1.55 m margin; steel needed at 3.15 m above grade). Rotor: h_p 0.60 m → 2.45 m, passes. Davit/jib (C3) ruled out for the motor for the monorail's reason. Counterfactual stated: pumps between bents → structural beam with lifting points (p085). Decision: padeye on existing steel; layout condition "pump axis stays under the beam" added to p137. D16 wording neutral ("one shared padeye or two [CHECK: author (D16)]; each lifting point positioned so that each part hangs plumb"); p191 lost its duplicate D16 CHECK. |
| M1 C1 over B3 | p200 (new) | Reason recorded: HSG221 para 249 preference for permanently installed lifting points (HSE 2007); routine F2 work by the site crew; padeye always in place, rated, marked, examined vs clamp fitted each time; margin 0.3 explicitly not the reason. |
| M2 padeye cost | p070, p071, p190 | C1 re-labelled "on existing steel", cost 5 → 4 (no structure of its own; 5 where steel must be added). Totals recomputed. p190 no longer says "same cost score as the monorail". |
| M3 PSV davit | p068, p070, p196 (new) | C3 added to Table 2.6 (2/2/4 = 2.4, level 2nd with C1). p196: C2 and C1 need carrying steel above the valve, none under sky, so the site rules them out; the davit is the highest-ranked method left. |
| S1 risk matrix | p150, p152; p151, p153 retired | Two paragraphs. ISO 31000:2009 quotes and their CHECKs gone; ISO 31000:2018 3.7 Note 1 ("a frequency over a given time period", RES [V]) kept; IEC 31010 kept. |
| Pull space E-205 | p009, p097, p134 | 7 m → 8.7 m; bundle 6.0 m. Shared wording (p134). |
| SWL floor (Ch. 5 Eq. 5.1, HSG221 para 231) | p009 (three rows), p144, p095, p137 | "not below the hoist's rating"; p137: 1 t hoist → 1 t (Chapter 5, Eq. 5.1). |
| RES closures | p125, p020, p112, p149, p193 | NORSOK Z-008:2024; HSE (2024) page, updated 29 October 2024, URL; ISO 45001 clause dropped; p193 keeps ISO 15686-5 3.2.2 definition only, IEC 60300-3-3 by title, formula to NIST HB 135. ISO 31000:2009 removed from References. |
| ABS n.d. | p034, p040, p043, p112 | "ABS n.d."; References entry as given by the coordinator (ww2.eagle.org URL, accessed 2026-12-08). |
| Gate | p030, p045, p050, p059, p060, p164, p169, p172 | Every remaining marker is an author item, tagged: D25, D18, D26 (×2), D16, ASK 2.1–2.4; p117 [CHECK: author] (no D number exists). Eq. 2.5 stated as elementary trigonometry (EIC equation rule), CHECK removed. |

Figures: figures/ch02-2.md (padeye row, pull space) and figures/ch02-3.md (panel (b) values; inset label; editorial note D26) updated. **figures/ch02-3.svg not redrawn** (out of scope): panel (b) values and the inset label are needed.

Checks: stylecheck only known false positives (para. numbers read as sentence-start numerals, "a(" in maths, "0 / 2" arithmetic, edition numbers in References; one American form = NIST "Program" title). Copycheck: References and the NIOSH proper name only. All prose paragraphs ≤ 130 words (p137 130, p152 125, p195 123, p199 125). No "lifting plan", "mh_navis", "APD", "up to 25"; "turnarounds" once (p045).

Open for the author (new): (a) the motor is lifted under a single vertical point and must reach the trolley over a 0.40 m baseplate: how is it transferred (skate on the baseplate, low trolley, second point)? (b) Confirm the illustrative choice of pump sets under the bents (axis below the transverse beam) versus a structural beam with lifting points between bents. (c) M1 reason in your words (author-asks 2.11, 2.14).

## Restructure 2026-12-08 (template change)

Template change of 2026-12-08 (VOICE.md, Chapter template): the opening section is named after the output and absorbs "The Rule"; every heading has at least 4 paragraphs; short subsections are merged, never padded. Pattern: Ch. 1.

New heading outline:
- 2.1 The Lifting Matrix (output, Figures 2.1 and 2.2, then the rule)
- 2.2 Why Bother (no subsections)
- 2.3 How We Get There
  - 2.3.1 Step 1: List the Removable Equipment Parts
  - 2.3.2 Step 2: Weight Bands, Dimension 1
  - 2.3.3 Step 3: Frequency Bands, Dimension 2
  - 2.3.4 Step 4: The Zone Grid
  - 2.3.5 Step 5: Method Classes
  - 2.3.6 Step 6: Rank the Methods
  - 2.3.7 Step 7: Site Constraints, Dimension 3
  - 2.3.8 Step 8: Select the Method, State Its Conditions and Keep the Matrix Alive
- 2.4 On Site: A Pump and Exchanger Area (intro: the unit)
  - 2.4.1 The Parts Run Through the Steps
  - 2.4.2 Where the Site Overrules the Grid
  - 2.4.3 What the Monorail Would Have Cost
- 2.5 Traps
- 2.6 Back to the Drawing Board
- 2.7 Checklist
- 2.8 Takeaways
- References

Old → new section map:
§2.1 → §2.1
§2.2 → §2.1
§2.3 → §2.2
§2.3.1 → §2.2
§2.3.2 → §2.2
§2.3.3 → §2.2
§2.4 → §2.3
§2.4.1 → §2.3.1
§2.4.2 → §2.3.2
§2.4.3 → §2.3.3
§2.4.4 → §2.3.4
§2.4.5 → §2.3.5
§2.4.6 → §2.3.6
§2.4.7 → §2.3.7
§2.4.8 → §2.3.8
§2.4.9 → §2.3.8
§2.5 → §2.4
§2.5.1 → §2.4
§2.5.2 → §2.4.1
§2.5.3 → §2.4.2
§2.5.4 → §2.4.3
§2.6 → §2.5
§2.7 → §2.6
§2.8 → §2.7
§2.9 → §2.8

Retired heading IDs, never to be reused: p012 (2.2 The Rule), p015 (2.3.1 Selection by Habit), p018 (2.3.2 The Cost That Does Not Show at Design Stage), p022 (2.3.3 Weight Alone Is Not Enough), p086 (2.4.9 Creating the Matrix and Keeping It Alive), p090 (2.5.1 The Unit). All their content paragraphs are kept with their IDs. Heading IDs p004 (renamed to "The Lifting Matrix") and p082 (Step 8, renamed to cover old §2.4.9) are kept. ID count 192 → 186; desk.py added 0 IDs.

Merges:
- "The Rule" (p013, block-quoted rule) now closes §2.1.
- Why Bother: old §2.3.2 and §2.3.3 had 2 prose paragraphs each; all three subsections merged into §2.2 (as Ch. 1 §1.2).
- Old §2.4.9 (3 paragraphs) merged into Step 8; heading renamed to cover both.
- Old §2.5.1 The Unit (3 paragraphs) became the intro of §2.4.

Wording fixes and run-in labels:
- p016: run-in label "**Selection by habit.**" added (cut heading 2.3.1).
- p019: run-in label "**The cost that does not show at design stage.**" added (cut heading 2.3.2).
- p023: run-in label "**Weight alone is not enough.**" added (cut heading 2.3.3).
- p091: run-in label "**The unit.**" added (cut heading 2.5.1).
- p087: "**Creating it once per project.**" → "**Creating the matrix once per project.**" ("it" referred to the cut heading).

[ASK] added: none.

Headings still under 4 paragraphs: only the exempt ones (2.5 Traps, 2.6 Back to the Drawing Board, 2.7 Checklist, 2.8 Takeaways, References). Parent intros: §2.3 has 1 intro paragraph (p027) and §2.4 has 3 (the unit); their subsections carry the content. §2.1 has 4 prose paragraphs (p010, p148, p011, p140) plus figures and the rule.

Open for the remap: references written as "Section 2.5" (p011), "Section 2.5.3" (p079) and "Section 2.5.4" (p167) do not use "§" and were left as they are; they need the same remap (→ Section 2.4, 2.4.2, 2.4.3). §-references inside the chapter (e.g. §2.4.9 in p007 and the Table 2.5/2.6 captions, §2.3.2 in p127, §2.4.4 in the Takeaways) are left for the central remap. Section 2.1 now carries the same name as the chapter ("The Lifting Matrix"), as the VOICE.md template example gives it.
