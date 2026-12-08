# Ch. 7 — Life cycle of the mechanical handling study — Notes

Open questions, sources and `[CHECK]` items for this chapter. Open questions from the brief are settled in the section plan.

## Open questions

_See "Open questions for the author" in `brief.md`._

## [CHECK] items

- ~~CII Design for Maintainability publication: exact title and year.~~ Resolved (research round 1): CII RT-142, RS142-1 *Design for Maintainability: Improving Project Return on Investment* (1999), with guidebook IR142-2 [S]. See `research.md`.
- Current NORSOK R-002 / R-003 editions (from former Ch. 5). R-003: current edition is NORSOK R-003:2017+AC:2018 (also AC:2019) (EIC, 2026-12-07); R-002 still open.
- Nouri, *Life Cycle of a Process Plant*: author, title, edition. Not yet in REFERENCES.md.

## Sources used

_None yet._

## Dhillon 1999: handling-related considerations (added 2026-12-07)

Source: B. S. Dhillon, *Engineering Maintainability*, Gulf, 1999. Local text in `references/dhillon-1999-engineering-maintainability/`. The book is US and defence-oriented, and its numbers are imperial and from 1999. Use it as a citation and an argument, never as design values; current standards govern. Items marked *(Claude's link)* are my reading of how the point applies to process plant, not Dhillon's words.

- **Contents of the programme plan (Ch. 2, Fig. 2-3), relevant to §7.1:**
  - objectives;
  - references;
  - technical communications;
  - organisation;
  - maintenance concept;
  - design criteria;
  - policies and procedures;
  - organisational interfaces;
  - programme tasks;
  - review, evaluation and control;
  - subcontractor and supplier activity.

  Use it as a cross-check of the MH Philosophy contents next to Gullo §3.4.
- **Life cycle phases (Ch. 2).**
  - In production, every proposed change is evaluated for its effect on maintainability. That is the MOC link.
  - In operation, maintainability data are collected "for use in future applications". That is the feedback to the next project.
- **Sustaining engineering (Ch. 9, RCM).** Once real data accumulate, earlier decisions are reviewed. This supports "the MH study has a life cycle".
- **Maintainability demonstration (Ch. 10).**
  - Verify the built-in features.
  - Do "dry run" testing where feasible.
  - Verify and validate the technical manual before the demonstration.

  *(Claude's link)* This is a possible precedent for the as-built check and for validating the handling work instruction.
- **Maintenance engineer's role (Ch. 1).** The maintenance engineer makes sure the design reflects the user's maintenance needs.

## Research context

Web research round 1 (2026-12-07) is in `research.md`, which opens in the audit tool's **Research** tab. Its evidence tags: **[V]** verified against the primary source; **[S]** read once, so treat it as `[CHECK]`; **[B]** cited in Gullo & Dixon or Dhillon but not read. Its "Author's practice: mh_navis" section is the author's own working method, not a citation. Client-typical thresholds in it are not book rules until the author confirms them.

## McLeod 2015: handling- and maintainability-related considerations (added 2026-12-07)

Source: R. W. McLeod, *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*, Gulf Professional Publishing, 2015. Local text in `references/mcleod-2015-designing-for-human-reliability/`. McLeod was an oil company's global discipline lead for human factors, and the book is written for oil, gas and process. He mostly writes about operators, but his cases and his project arguments also apply to maintenance and handling. Standards he quotes (NORSOK S-002, ISO 10438) are quoted from the editions current in 2015; check them against the current editions before citing. Items marked *(Claude's link)* are my reading, not McLeod's words.

- **Design intent lost in operation (Ch. 5, Ch. 21).**
  - Benefits arrive only if the design intent is carried into operation and "not lost through changes made once the equipment or facility is operational".
  - Element 11 asks for human performance to be considered explicitly in management of change.
  - Element 13 asks for lessons from incidents to be fed back to the designers of future facilities.

  This supports the life cycle of the MH study and the MOC link.
- **"Put back" programmes (Ch. 5).** After start-up, maintenance had to commission the reinstatement of access features removed for CAPEX. *(Claude's link)* An as-built check catches this before handover instead of after.
- **Contracts work against right-first-time (Ch. 21, Commercial relationships).**
  - When contractors are paid for design changes, they have little incentive to comply first time.
  - Vendor contracts can forbid sharing design solutions between a client's own projects.
  - McLeod's counter-example is a fixed-price contract with 110 formal human factors acceptance tests (Royal Navy Type 23 frigates), all passed first time.

  *(Claude's link)* This is a possible model for contractual handling demonstrations of vendor packages; author to judge.

## Barker 2017: handling-related considerations (added 2026-12-07)

Source: G. B. Barker, *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*, Gulf Professional Publishing, 2017 (identified by RES). Local text in `references/barker-2017-plant-layout-and-piping-design/`. It is the layout designer's view (plot plans, equipment, piping), ASME B31.3-based, with US and metric units. The figures are not captured, so only the text and tables are available. Its numbers are typical practice of one author, not a standard: cite them as "typical" and keep project or client values separate. Items marked *(Claude's link)* are my reading.

- **The plot plan as as-built record (Ch. 3).** The plot plan is used for safety, operator and maintenance reviews, and to develop an "as built" record of the plant arrangement. *(Claude's link)* The MH study's layout drawings can follow the same as-built path.

## Sutton 2017: handling-related considerations (added 2026-12-07)

Source: I. Sutton, *Plant Design and Operations*, 2nd ed., Gulf Professional Publishing, 2017 (ISBN 978-0-12-812883-1; edition confirmed by RES). Local text in `references/sutton-2017-plant-design-and-operations/`. It is a broad process-safety and operations handbook, US-oriented (OSHA, API), with typical values given as guidance ("site-specific analysis should be carried out"). Items marked *(Claude's link)* are my reading.

- **Simultaneous operations (Ch. 9, SIMOPs).** Lifting heavy equipment over the piping of a live facility is Sutton's typical SIMOPs example. SIMOPs planning covers hazards such as objects dropped from cranes, using a SIMOPs matrix. *(Claude's link)* The MH study's crane positions and lift paths are an input to SIMOPs planning during turnarounds and brownfield work. This is a life cycle link.
- **Maintenance task steps (Ch. 9).** Plan, job hazard analysis, permit, isolate, first break, work, close-out, handover. Shows where the handling work instruction sits in the job sequence.

## Stewart & Lewis 2012: handling-related considerations (added 2026-12-07)

Source: M. Stewart & O. T. Lewis, *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*, 1st ed., Gulf Professional Publishing, 2012 (ISBN 978-0-12-397016-9; identity and completeness confirmed by RES). Local text in `references/stewart-lewis-2012-heat-exchanger-field-manual/`. A training-course style field manual for upstream oil and gas, written in bullet notes, US units, ASME VIII and TEMA. Figures (photos) were lost in conversion. Items marked *(Claude's link)* are my reading.

- **Inspection records as a maintenance tool (Ch. 3, Inspection Records).** Records of new equipment, online inspection and outages are "essential for troubleshooting causes of failures and for planning repairs, alterations, and replacements"; the book gives a case where a record found the root cause. *(Claude's link)* Supports feeding outage findings back into the MH study.
- **Shutdown preparation (Ch. 3, How to Inspect a Heat Exchanger During Shutdown).** Study the exchangers to be opened before the shutdown, review history and drawings, and "have a contingency plan in case cleaning doesn't work or walls are too thin". *(Claude's link)* The contingency (stuck bundle, retube, replacement bundle) needs a handling solution ready, not only the planned pull.
- **Stuck bundle as a life cycle event (Ch. 3, Bundle Removal Methods to Debris Taken from Shell).** When a fouled bundle will not come out, the sequence is: eyebolts, then cutting outer tubes, then welded lugs and jacking bolts, and as last resort cutting the shell lengthwise and the body flange 360°, moving the exchanger to the extractor station and pulling with chains around the shell. *(Claude's link)* Shows how the handling job grows when the bundle sticks: from an in-place pull to moving the whole exchanger; a case for including the "whole unit out" route in the study.
- **Repair, alteration, rerating (Ch. 4).** Code and jurisdiction rules (NBIC, API 510) for repairs and alterations, including hydrotest and nameplate. *(Claude's link)* Background only; an alteration (e.g. new nozzles) is a trigger to update the MH study.

## Open items moved out of the draft (2026-12-07, first full draft by GhostWriter)

The draft is kept clean for reading. Every item below stands in the text without a marker and is still open. Draft: about 12,300 words (target about 11,900, EIC proposal for 32–36 pages, author to confirm).

**Author input needed**
- **Merge of the former Ch. 5 into §7.1 (Editor's special rule).** The merge of the Mechanical Handling Philosophy chapter into §7.1 still awaits the author's check (brief status line). The draft follows the brief: §7.1 is the first sub-chapter and comes **before** 7.2 Where We End Up, so the nine-part template runs 7.2–7.10 after it. [ASK: accept this order, or place the philosophy inside 7.5 (Step 1) and start the chapter with 7.1 Where We End Up?]
- §7.1.5: maintenance engineering as **owner of the philosophy** (the brief settles only that it runs the study). [ASK: confirm.]
- §7.1, Table 7.1: whether a full philosophy template goes in the appendix (brief open question). [ASK]
- §7.5.7: **which items get a handling work instruction** (criticality-based, weight/handling-class-based, or both). The draft leaves it to the project ("a project may select…") and the On Site example uses "every removable part above manual handling" as illustration. [ASK: the author's own rule.]
- §7.5.7, Figure 7.2: **standard format** of the instruction. The field list follows the author's mh_navis study print (location, maintenance and handling description, devices with capacity, loose gear, pictures and model views); the other fields (linked task list, routine/shutdown, route and laydown, remarks) are Claude's. [ASK: confirm the format.]
- §7.5.7–7.5.8: the author's job card templates are keyed by activity × frequency × object type. Whether that key is the same as the CMMS (SAP PM) task list key is open (RES question in MEMORY). The draft only says the key "can be used to find the task lists". [ASK]
- §7.5.9, §7.6.5, Figure 7.3: **which item and which shutdown scope** for the shutdown example (brief [ASK]). The draft uses exchanger E-205 from Ch. 2 as a placeholder. [ASK]
- §7.5.9: **content and timing of the shutdown handling procedure** (issued "at the start of the shutdown project's planning", revised after each shutdown) are Claude's proposals; the author has set only that it is an input document to the shutdown project. [ASK: contents and when it is issued.]
- §7.5.3–7.5.4: whether the philosophy is still revised **after 90%** (the draft freezes it at Revision D and handles later changes through MOC and the as-built study). [ASK]
- §7.5.5: **timing of the as-built review** ("after construction"; the On Site example closes AB-04 "before handover"). [ASK: before handover, or after?]
- §7.4 Why Bother: From the field slot, e.g. a handling provision broken by a construction change, or a study that never reached the operatives. [ASK: anecdote]
- §7.5.5 or §7.6.3: From the field slot, an as-built finding (fatal or disruptive). [ASK: anecdote]
- §7.5.9: From the field slot, a shutdown where handling was rediscovered under time pressure. [ASK: anecdote]
- Boundary questions (MEMORY "Open questions") touched but not decided: Q2 rigging gear ("loose gear" and "slings and shackles … rigging sheet" in Figure 7.2 only); Q3 isolation as work practice (Figure 7.2 step 1 only refers to the permit and isolation); Q8 task analysis (cited only as the literature analogue of the work instruction); Q12 NORSOK R-003 material handling plan (not mentioned; brief lists it under References). [ASK: R-003 home and whether §7.1 should name it.]
- Beam clamps: the as-built check of "prepared beam clamp positions (stiffened, structurally checked and marked)" follows the author's beam clamp decision in MEMORY (2026-12-07); "nerves" = web stiffeners is still [CHECK] there.

**Claude's proposals, now in the text without a marker; confirm or replace**
- Opening: "in 10 years' time"; the study "has done half its work" if it ends with FEED.
- Table 7.1: the 13-section table of contents and the line for each section; section order follows the book's chapters.
- §7.1.1: the philosophy as the project's "design criteria" for handling (link to Blanchard and Fabrycky via Gullo & Dixon); "it is not a textbook", "not the study itself", "not a lifting plan".
- §7.1.2: handling requirements written into package specifications and invitations to bid; the layout designer "has not made an error; the rule was never given".
- §7.1.3: grouping of sections (frame 1–3, content 4–9, machinery 10–13); philosophy states precedence once.
- §7.1.4, Table 7.2: revision scheme A–D tied to 30/60/90% reviews (the brief has Rev A pre-design and Rev C after 60%; B and D are Claude's); item findings close in the study, rule findings change the philosophy.
- §7.1.5: owner duties (writes, revises, keeps register, chases findings); "the people who will carry the consequences of the design own the document".
- §7.1.6, Table 7.3: feedback register fields and the three sample entries (FR-07, FR-12, FR-15); register holds only rule/basis findings and findings needing another discipline.
- §7.2, Figure 7.1: the 7-stage flow table, the "Held by" and "Goes to" columns (e.g. maintenance planning holds the instructions).
- §7.2, Figures 7.2 and 7.3: every value and field content (HWI/SHP numbering, bay 3, motor 1.4 × 0.7 × 0.9 m, SWL 1 t, hoist and trolley 1 t, route 1.2 m wide, LZ-2, LZ-4, LZ-5, SA-3, E-206, clear to 2.4 m, AB-04). Values carried over from Ch. 2 (450 kg, 700 kg, 1.2 t, 9 t) are also Claude's illustrations there.
- §7.4.1: the four discipline assumptions (layout, structural, piping, skid vendor).
- §7.4.2: the three construction-change examples (cable tray, pipe support, instrument stand).
- §7.5: the 10-step division.
- §7.5.2: "the study is built in the model"; the rhythm argument (no handling engineer following every model change).
- §7.5.3: as-planned study frozen as the handling baseline; open findings listed with owner and date.
- §7.5.4: the **MOC screening question** and its wording; handling provisions marked on construction drawings as keep-clear areas; "a cable tray moved by 500 mm".
- §7.5.5: walk-down method (with as-built model and MOC log; order: permanent device and crane items first); **Table 7.4 categories** "built as planned", "built differently, still works", "built incorrectly" and all resolutions ("fatal" and "disruptive" are the author's); "the workaround is the study doing its job"; optional trial lift.
- §7.5.6, Table 7.5: comparison rows; the example of an exchanger with a routine cover removal and a shutdown bundle pull.
- §7.5.7: one instruction per removable part and activity; the instruction does not describe the maintenance itself; checked by an operative or supervisor at the item; "a heavy lift over live plant meets [McLeod's] description".
- §7.5.7: the floating-head exchanger cleaning template is taken from the author's mh_navis seed job card (generic, no client data); the frequency code of the seed was left out.
- §7.5.8: work instruction serves Sutton's steps 1 and 3; permanent devices get their own CMMS examination tasks; instruction refers to the device tag; two-way check of task list and instruction.
- §7.5.9: shutdown procedure contents (Figure 7.3 field list), identification of SIMOPs-relevant lifts, contingency handling, reuse and revision after each shutdown; "decision on the day is about which plan to use, not about how to lift".
- §7.5.10: MOC screening kept for the plant's life; retubing/U-tube conversion as a trigger to revise matrix line, instruction and procedure (Claude's link to Stewart & Lewis); operating feedback recorded against the instruction; deviation list and feedback feed the next project's Revision A.
- §7.6 On Site: the whole story and every value (Revision A content, Table 7.6 changes, the 60% findings FR-07/FR-12, the cable tray at 1.3 m, motor 0.9 m on a 0.5 m trolley deck, tray raised to clear 2.4 m, AB-05 missing SWL marking, AB-06 scaffolding storage in LZ-2, selection rule for instructions, supervisor's comment, E-206 sharing SA-3, crane hire). FR-07 is placed at the 60% review to match Ch. 2 §2.5.3.
- §7.7 Traps: all except the seven from the brief (textbook philosophy, baseline never frozen, workarounds not documented, study frozen at handover).
- §7.9 Checklists: items beyond the brief's list (precedence, assumptions marked, requirements in specifications, selection rule, keep-clear marking, screening question, device examination tasks, revision after each shutdown, feedback to next project).
- Takeaways: wording.

**Sources to verify**
- HSG221 paras 251 and 258 [V in research.md]; title per ch05 research: *Technical guidance on the safe use of lifting equipment offshore*, 2nd ed., 2007.
- LOLER via HSE guidance: examination before first use, after installation, at intervals (12 months equipment; 6 months accessories and people-lifting) [V]; "after exceptional circumstances, which include modification work" [V in ch07 research.md; MGN 332 list is [S]]. Regulation number [CHECK].
- NORSOK Z-008: edition [CHECK].
- SAP PM: named as an example CMMS only (author's brief); no SAP-specific function is claimed.
- Secondary citations stand on the books that report them: Blanchard & Fabrycky 1981 (via Gullo & Dixon §5.7), Blanchard et al. 1995 (via Dhillon Ch. 2, Fig. 2-3, figure lost in conversion), MIL-STD-470 1966 (via Gullo & Dixon §2.4.2, superseded), Reason 2013 (via McLeod Ch. 11), ASTM F1166 (via Sutton Ch. 16), Gulati 2019 (via Gullo & Dixon §9.8.5.1), DAU 2019 IPS Element Guidebook (via Gullo & Dixon §16.2.5 and §16.2.7).
- Gullo & Dixon chapter authors (Franck; Franck and Meixner; Gullo and Kovacevic; Kovacevic) are named as given in the register; check against the printed book.
- Page numbers for every citation [CHECK page].
- Not cited because not read: CCPS *Guidelines for Safe Process Operations and Maintenance* [B], Lenahan 2005 [S], Nouri *Life Cycle of a Process Plant* [CHECK], NORSOK R-002 Annex B and R-003, CII RS142-1 [S], SMRP [B], MIL-HDBK-61A [B].

**Register IDs behind the citations in the draft**
- §7.1.1: GD21-02-051 (generic → programme-specific criteria, quote); GD21-05-062 (design criteria definition, quote, secondary).
- §7.1.2: GD21-03-069 (earlier measured, cheaper changes); DH99-02-014 (plan written early); DH99-01-015 (maintenance engineer's role); MC15-21-069 (requirements in specifications and contracts); MC15-21-073 (paid for changes, little incentive).
- §7.1.3: DH99-02-013 (programme plan elements); GD21-02-017 (MIL-STD-470 minimum contents); GD21-03-085 (document precedence); BA17-03-009 (layout philosophy precedence, US PIP caveat).
- §7.1.4: GD21-12-004 (plan updated as design progresses; annual update is Franck's recommendation); GD21-03-029 (plan kept current); GD21-09-048 (living RCM, quote); MC15-11-005 (Reason quote via McLeod); GD21-03-084 (touchstone, quote).
- §7.1.5: GD21-01-021 (unclear ownership); MC15-21-072 (operations ownership).
- §7.1.6: GD21-12-048 (closed-loop feedback, often forgotten); MC15-01-022 (lessons rarely fed back).
- §7.4.1: MC15-17-002 (design intent rarely documented); MC15-21-056 (HFE requirements scattered across disciplines).
- §7.4.2: GD21-03-046 (changes affecting maintainability less visible); MC15-21-006 (protecting design intent); MC15-05-064 ("for but not with", single example).
- §7.4.3: GD21-07-037 (documentation arrives late); SU17-16-004 (users modify, ASTM F1166 via Sutton); MC15-13-002 (infrequent tasks and intuition); HSG221 paras 251, 258 (research.md [V]).
- §7.5.2: BA17-03-008 (vendor data preliminary); BA17-06-013 (late vendor changes, air coolers).
- §7.5.3: GD21-03-047 (requirements baseline); GD21-03-091 (cost-prohibitive, quote).
- §7.5.4: GD21-01-023 (maintainability engineers in change approval, quote); DH99-02-007 (change proposals evaluated); GD21-03-048 (change control board); GD21-03-050 (lock nut example, single example); MC15-19-020 (design intent through procurement and construction).
- §7.5.5: LOLER guidance (research.md [V]); HSG221 para 258; DH99-10-001 (analysis vs demonstration, secondary); GD21-02-033 (demonstration, MIL-STD-471 superseded); BA17-03-051 (plot plan as-built, quote); SU17-01-018 (PFDs go stale).
- §7.5.7: MC15-07-019 (critical task, quote); MC15-07-020 (criticality judgement); GD21-16-018 (MTA, DAU, secondary); GD21-07-029 (step-by-step task); SU17-09-023 (job plan contents); DH99-10-008 (manuals and training).
- §7.5.8: SU17-09-004 (CMMS functions); SU17-09-005 (quote); SU17-09-019 (eight task steps); GD21-09-047 (packaging into job plans, after Gulati, secondary); LOLER intervals (as Ch. 2 §2.3.2); GD21-12-051 (documents updated after corrective action); GD21-16-024 (technical data under configuration management, secondary).
- §7.5.9: MC15-05-002 (turnarounds quote, fragment); SU17-09-046 (SIMOPs definition); SU17-09-048 (SIMOPs coordinator, dropped objects); MC15-12-026 (transient risk); SL12-03-024 (shutdown checklist, contingency plan; paraphrased, not quoted); SL12-03-111 (higher-tonnage equipment for stuck bundles); SL12-03-117 (last resort: cutting the shell); SU17-11-027 (RBI and turnarounds).
- §7.5.10: SU17-02-003 (layout in modifications); SL12-03-032 (retubing, U-tube conversion); LOLER exceptional circumstances (research.md [V]); SU17-09-029 (maintenance team reports); SL12-03-015 (work records, quote); DH99-02-008 (operation phase data); MC15-21-014 (lessons to future facilities); MC15-04-004 (no feedback to vendors).

## Stage 2 finish (2026-12-07, GhostWriter): changes and open items

Draft after Stage 2: about 12,500 words of running text, tables and references (13,000 by `wc`, which also counts table markup); target about 11,900, within the 32–36-page range at its top. The list above ("Open items moved out of the draft") still applies; the items below are added to it.

**Author input needed**
- **Editor's special rule, restated: the merge of the former Ch. 5 (Mechanical Handling Philosophy) into §7.1 awaits the author's check.** §7.1 is drafted as the brief says: first sub-chapter, before 7.2 Where We End Up, covering what the document is, written before design, structure, living document, owner and feedback register, without repeating Ch. 1–5. [ASK: accept the merged §7.1 as drafted; accept its position before 7.2.]
- §7.5.5, new paragraph "When it is done": the timing of the as-built review is left to the project, with two options (before handover from construction to operations, or as an item of the pre-start-up safety review, after Sutton Ch. 8 and 9). [ASK: the author's own timing; this replaces nothing in the earlier ASK on timing, it only frames it.]
- §7.5.7, new paragraph "When it is written": instructions drafted from the as-planned study and completed from the as-built study, ready at handover. [ASK: confirm.]
- [ASK: anecdote] slots unchanged (three, listed above). No From the field box is written.

**Claude's proposals, now in the text without a marker; confirm or replace (added in Stage 2)**
- §7.1.1: Barker's "definitions … removable items" quote used to place the philosophy before the plot plan; McLeod's "principles can be more powerful …" quote used as the reason the principles sheet stands on the first page (Claude's link).
- §7.1.2: a first outline of the philosophy "with the proposal or at the kick-off of FEED", Revision A before the first layout (Claude's link to Gullo/Stanton on the preliminary plan in the proposal).
- §7.1.6, Table 7.3: FR-07 finding reworded to match Ch. 2 §2.5.3 (monorail ruled out by the 12 in line at 3.0 m).
- §7.1, Table 7.1, row 11: "handling work instructions with the rule that selects their items" (matches Checklist 7a).
- §7.4.1: the four discipline assumptions are now stated as possibilities ("can assume"), not as facts.
- §7.4.3: "an improvised lift is the handling form of the same sign" (Claude's link to McLeod Ch. 18, whose case is a control-room improvisation, not a lift).
- §7.5 intro: IEC 61511 life cycle (via Sutton Ch. 6, Table 6.1) as a precedent for the study's life cycle; "at a lighter level of formality".
- §7.5.3: "open findings closed, wherever possible, before the as-planned study is issued; each one that is not carries an owner and a date" (replaces an unsourced cost claim).
- §7.5.5: "a project may take first the parts that carry a permanent device or need a mobile crane" (now an option, not the method); "the later the review, the more of its findings become workarounds instead of corrections"; the as-built review aims at "no surprises" at the first real removal (Claude's link to Franck's M-Demo line).
- §7.5.9: the procedure supplies Sutton's pre-work checks (as-built drawings verified, path of travel marked) from the as-built study (Claude's link).
- §7.5.10: replacement in kind vs not in kind (Sutton Ch. 9) applied to handling; the example of a motor of higher rating with a larger frame moving to another weight band and exceeding the device rating.
- Terms: "rigging crews" replaced by "riggers" (Table 7.5, §7.2), to keep "crews" out of the chapter.

**Sources to verify (added in Stage 2)**
- Sutton 2017, Ch. 6, Table 6.1 (IEC 61511 row) is Sutton's description of the standard (secondary); IEC 61511 edition as Sutton gives it (2016) [CHECK before citing the standard directly].
- Sutton 2017, Ch. 8: turnover, commissioning and operational readiness review / pre-start-up safety review (tertiary level in the register) [CHECK page].
- Gullo & Dixon §2.5.1: Stanton (1967) via Gullo, secondary.
- ABS (research.md [V, medium]: the same handling factors apply on an existing installation where no study was made at design) was considered for Step 10 but **not cited**: its year is "c. 2015" in REFERENCES.md. [CHECK year if the author wants it in Step 10.]
- Page numbers for all new citations [CHECK page].

**Register IDs behind the Stage 2 citations**
- §7.1.1: BA17-03-010 (definitions incl. removable items, quote); MC15-06-048 (principles, quote).
- §7.1.2: GD21-02-018 (preliminary plan in the proposal, after Stanton, secondary).
- §7.4.3: GD21-06-059 (supportability planning late, quote; Kovacevic); MC15-18-005 (improvisation as a sign, via HSE 2011, secondary).
- §7.5 intro: SU17-06-003 (IEC 61511 cradle to grave, secondary).
- §7.5.4: MC15-21-012 (verification through construction; changes must not violate principles).
- §7.5.5: SU17-08-031 (turnover, ORR/PSSR); SU17-09-028 (handover criteria); GD21-12-031 ("no surprises", quote).
- §7.5.7: GD21-04-012 (support infrastructure takes time; Franck).
- §7.5.9: SU17-09-021 (pre-work checks: as-built drawings, path of travel).
- §7.5.10: GD21-01-046 (change management overlooked in aftermarket support); SU17-09-002 (replacements in kind, quote); GD21-12-064 ("operational maintenance … invariably differs", quote) with GD21-12-013 (feed back to design team).
- Removed in Stage 2: SU17-09-004 and SU17-09-005 (CMMS functions list and quote, §7.5.8), cut as not needed for the argument.

## Stage 4 finalise (2026-12-07, GhostWriter): checker findings applied

Both Stage 3 checks (sources, voice) applied; no BLOCKERs were raised. The lists above still apply; the items below are added or changed.

**Author input needed**
- **Editor's special rule, restated: the merge of the former Ch. 5 (Mechanical Handling Philosophy) into §7.1 awaits the author's check.** §7.1 is drafted as the brief says and stands before 7.2 Where We End Up, so the chapter's output (Figure 7.1) first appears after about 1,900 words. [ASK: accept the merged §7.1 and its position, or move it.]
- §7.1.6, Table 7.3 and §7.6.1, Table 7.6: FR-12 is now one outcome in both tables: **Rule 5 extended** (trolley strips kept free of piping and cable trays below the agreed height; piping added as owner), not a new rule. Chosen because Ch. 1 Rule 5 already names cable trays. The voice checker noted that a keep-clear strip is also close to Rule 3 (way out: route). [ASK: Rule 5 or Rule 3?]
- §7.5.5, footnote 1: "regulation 9" added for consistency with Ch. 2 footnote 1; the regulation number stays [CHECK] (see Sources to verify above). The footnote on examination after exceptional circumstances (footnote 2) has no regulation number until checked.

**Claude's proposals, now in the text without a marker; confirm or replace (added in Stage 4)**
- Opening: "A mechanical handling study that ends with FEED stops before its decisions reach the work" (replaces "has done half its work", which is removed).
- §7.1.4: the link from Reason's quote on plans (via McLeod Ch. 11) to a design at 90%: "a design at 90% has the features Reason names ...; one first questioned at 90% meets a design that resists change" (Claude's link).
- §7.4.1: "Handling is one strand of that spread, and the philosophy brings it into one document with one owner" (Claude's link to McLeod Ch. 21, MC15-21-056, which speaks of workplace human factors requirements).
- §7.4.3: "may be handled by people who have not done the task before on that item" (Claude's claim); "a written handling work instruction ... is one way to give that check" (Claude's link: McLeod asks for deliberate checking of intuition, not for written instructions); "Each missing provision then needs its own competent-person approval before the lift" (Claude's reading of HSG221 paras 251 and 258). The earlier wording "shows the cost" and "a separate engineering task at the moment the work should start" is removed.
- §7.5 intro: mapping of the 10 steps to the 7 stages of Figure 7.1.
- §7.5.7: "reading the instruction at the item before it is needed finds its errors before the lift" (replaces an unsourced general claim).
- §7.5.7: illustrative selection "every part above class A, manual handling"; §7.6.4: "every removable part in handling classes B to E in the routine branch" (On Site illustration, not the author's rule; see the ASK on selection above).
- §7.5.10: "Not every replacement is a change" as the framing of Sutton's "replacements in kind" (Sutton speaks of maintenance, not MOC).
- Table 7.5: routine = bands F1 to F3, shutdown = band F4 (follows Ch. 2 §2.4.3).
- Table 7.6: F-202 davit row reworded to "a zone where the grid makes a dedicated lifting device (class C) a candidate".
- Checklist 7b: two items added: "Findings still open at 90% listed, each with owner and close-out date" and "Instructions ready before handover, completed from the as-built study".
- Takeaways: last bullet rewritten as the loopback to design (feedback register reaches layout, piping, instrumentation, valve placement and skid design; lessons open the next plant's philosophy); terms defined in bullets 3 and 5.
- §7.4.2: the MOC reasons are cut back to the brief's wording ("there is no time for it, and it is a different kind of step"); Claude's added clause on "the technical and safety checks that MOC is built for" is removed.

**Source fidelity changes (no new claims)**
- §7.5.5: SU17-09-028 now stated in its own context (handover of maintenance work to operations, Sutton Ch. 9, Step 8), not as a project-handover criterion.
- §7.5.5: HSG221 para. 258 now "calls for" (non-compulsory offshore guidance, applied by analogy to an onshore unit).
- §7.5.5: DH99-10-001 now carries its secondary caveat ("drawing on US defence maintainability guidance").
- §7.5.9: SU17-09-048 now carries its secondary caveat ("after offshore guidance from IMCA").
- §7.4.2: MC15-05-064 now reports both sides (McLeod accepts the CAPEX logic where technically possible).
- §7.5.4: MC15-21-012 now "human factors principles"; §7.5.10: MC15-21-014 now "lessons from incidents".
- §7.5.8: LOLER interval sentence replaced by a cross-reference to Chapter 2, §2.3.2 and Chapter 5 (no restatement).
- References: secondary sources completed (Stanton 1967, DAU 2019, Gulati 2019, IEC 61511 2016, IMCA 2010, HSE 2011, ASTM F1166 2013); NORSOK Z-008 with title, edition to be confirmed; HSE LOLER page "n.d., accessed 2026-12-07".

**Sources to verify (added in Stage 4)**
- HSE 2011, *Buncefield: Why did it happen?* (via McLeod Ch. 18, MC15-18-005) and IMCA 2010 (via Sutton Ch. 9, SU17-09-048): secondary, not read.
- HSE LOLER guidance page: year of the page to be found before editorial status; regulation numbers [CHECK].

## Source-fidelity pass (2026-12-07)

Every citation in draft.md was checked against the local copies in `references/`. Changes (fault type per the editor's list: 1 dropped hedge, 3 attribution beyond marker, 5 dropped condition, 6 context shift, 8 inference as statement; owner = cross-chapter owner rule). Paragraphs split at 130 words received new IDs, given in brackets.

1. p015 (5). Old: the plan "may be written by either the user or the manufacturer". New: "depending on the nature of the project, either the user or the manufacturer could develop the plan". dhillon-1999/ch02-maintainability-management.md:134.
2. p016 → p181 (3, 6, 5). Old: "Gullo, citing Stanton" — preliminary plan in proposal, "then expanded". New: no Stanton (marker [13] sits on the purpose sentence only); MIL-STD-470 Task 1 context added; expansion made conditional ("a contractor who provides one would be expected to expand it"). gullo-dixon-2021/ch02-history.md:102. Stanton removed from the secondary-source list (no longer cited).
3. p021 → p182 (8, 1). Old: Barker rule "in US practice"; client philosophies "and spacing specifications take precedence"; design house specs "apply". New: no "US practice"; both sets must be adhered to, the client's philosophies take precedence, design house specs "can be used" in their absence or to update. barker-2017/ch03-fundamentals-of-plant-layout-design-plot.md:134.
4. p032 (1). Old: maintainability work "tends to" fall between departments; tasks "are often split". New: "can fall"; accountability "may be split across multiple engineering departments". gullo-dixon-2021/ch01-paradigms.md:83.
5. p032 (1). Old: operations "take ownership ... and balance CAPEX against OPEX". New: ownership by operations "can be effective in balancing" the project's and owner's perspectives in CAPEX/OPEX trade-offs. mcleod-2015/ch21-implementing-hfe-in-projects.md:492.
6. p038 (1). Old: Franck "stresses that test results must be fed back ... often forgotten". New: describes a closed loop in which test results are fed back; such feedback "is so often forgotten". gullo-dixon-2021/ch12-testing-demonstration.md:301.
7. p054 (6; owner). Old: intent of the team "behind a control" rarely documented (no bow-tie context); full retelling of McLeod's scattered-disciplines list. New: bow-tie context and "rarely, if ever" restored (mcleod-2015/ch17-intentions-expectations-and-reality.md:56); scattered disciplines reduced to a back-reference "as cited in Chapter 6" (owner Ch. 6; mcleod-2015/ch21:390).
8. p057 (1, 8). Old: commitment "is often lacking", CAPEX priorities "usually win". New: good HFE work "failed to deliver" for lack of will and commitment; "sometimes" conflicting objectives, "most usually" reluctance to spend capital. mcleod-2015/ch21:214.
9. p057 → p183 (8). Old: "projects that design 'for but not with'". New: "projects that have tried to design". mcleod-2015/ch05-costs-and-benefits-of-human-factors-engi.md:178.
10. p060 (1). Old: new problems "as bad or worse". New: "that may be as bad as, or worse than, the original". sutton-2017/ch16-human-factors-and-ergonomics.md:88.
11. p060 (8). Old: McLeod "reads such an improvisation as a sign that the work system lacked a designed-in support". New: the Buncefield alarm clock, which he finds "illuminating", and his suggestion that a rigorous assessment "might" have recognised the need for a designed-in reminder. mcleod-2015/ch18-proactive-operator-monitoring.md:148.
12. p075 (8). Old: certified drawings "usually arrive only in detailed engineering". New: "are not usually required until detailed engineering". barker-2017/ch03:120.
13. p075 → p184 (1). Old: late vendor changes "alter" columns, platforms and loads, "causing" redesign. New: changes "might occur late"; late changes "need to be avoided" because redesign "will only incur delays and added costs". barker-2017/ch06-exchangers.md:170–172.
14. p085 (6). Old: McLeod's "conditions for carrying design intent into the built facility": contractors aware of "the requirements". New: his assurance questions for a human-factors control: are contractors aware the equipment involves activities "relied on as a control"; is the work environment installed to design intent and standards. mcleod-2015/ch19-assuring-human-barriers.md:268–270.
15. p095 (3). Old: "Dhillon, drawing on US defence maintainability guidance" for the whole passage. New: MIL-STD-470 (marker [1]) for the verification sentence, AMCP 706-133 (marker [2]) for the "basically analytical" sentence; the "major drawback" sentence is Dhillon's own. dhillon-1999/ch10-maintainability-testing-demonstration-an.md:10–12, 360–364. AMCP 706-133 added to the secondary-source list; MIL-STD-470 marked as cited in Dhillon too.
16. p095 → p185 (1, 6). Old: Gullo "states that analysis alone does not verify a requirement". New: "adequate analysis does not necessarily mean that a requirement is verified and validated", in the context of the MIL-STD-470 demonstration task. gullo-dixon-2021/ch02-history.md:165.
17. p186 (from p105) (1). Old: barrier tasks "should always be considered critical". New: "as a general rule", "barrier or control". mcleod-2015/ch07-critical-tasks.md:140.
18. p109 (1). Old: analyses "must be done early enough". New: "the goal should be to do the analyses ... in sufficient time". gullo-dixon-2021/ch04-maintenance-concept.md:29.
19. p114 (5). Old: step 2 "Carry out a risk assessment or job hazard analysis". New: adds "particularly if the work is non-routine". sutton-2017/ch09-maintenance.md:230.
20. p118 (5, 1). Old: technical data "must be stored securely". New: data "that may be classified or proprietary need to be stored securely"; changes only through "the required configuration management process". gullo-dixon-2021/ch16-design-for-supportability.md:208.
21. p125 (3). Old: SIMOPs coordinator described "after offshore guidance from IMCA", "collects" hazard analyses including dropped objects. New: IMCA named only as the source of guidance on offshore SIMOPs plans (the only sentence carrying the reference); coordinator "learns" the hazard analyses, which "can cover" dropped objects from cranes. IMCA defined at first use. sutton-2017/ch09:709, 717.
22. p126 (8). Old: transient-risk periods "must be managed in real time". New: risks that "can be short-term and transient", within a risk profile that "has to be prioritised and managed in real time"; "turnarounds" as in the source. mcleod-2015/ch12-operationalizing-some-system-1-biases.md:170.
23. p187 (from p132) (1, 8). Old: change management "often works during development"; they "ask for" maintainability engineers in approval "so that changes do not cause time-consuming repairs". New: "may be successfully executed during development but is often overlooked"; named "as a challenge"; "unintended consequences that could lead to" restored. gullo-dixon-2021/ch01-paradigms.md:91.
24. p136 (1). Old: operational experience "should be fed back to the design team". New: "can then be fed back to the developer's design team for consideration in future product developments". gullo-dixon-2021/ch12-testing-demonstration.md:53.
25. p137 (6). Old: Stewart and Lewis quote with no context. New: "of inspectors' reports" added. stewart-lewis-2012/ch03-tubular-heat-exchanger-inspection-mainte.md:298–300.

Checked and unchanged (verbatim or faithful): Gullo §2.5.4 and Blanchard & Fabrycky §5.7 quotes; Barker §3.5 "Definitions must be established" and "As Built" quotes; McLeod Ch. 6, Ch. 5 (turnarounds) and Reason (Ch. 11) quotes; G&D §3.4, §3.4.1, §3.4.2, §3.7 (all three uses), §3.9 quote, §3.11, §6.4.12.3 quote, §7.6.2, §7.6.7, §9.8.5.1 (quote and Gulati), §12.1, §12.3.6 quote, §12.4 (documents list), §12.2 quote, §16.2.5, §2.4.2; Dhillon Ch. 1, Ch. 2 (Fig. 2-3, production, operation phase), Ch. 10 (manuals and training); McLeod Ch. 1, Ch. 4, Ch. 13, Ch. 21 (two most important elements; incentive; element 10; element 13); Sutton Ch. 1, Ch. 2, Ch. 6 Table 6.1, Ch. 8, Ch. 9 (replacements quote, handover, job plan, checks, report), Ch. 11; Stewart & Lewis Ch. 3 (contingency, stuck bundles, retubing).

Not verifiable from `references/` (unchanged): HSE 2007 HSG221 paras 251 and 258 (p062, p094); HSE LOLER guidance (footnotes 1 and 2); NORSOK Z-008 (p105).

Cross-chapter repeats left in place, owner to be decided by the EIC: G&D §1.3 accountability split (Ch. 1 p162 and here p032; proposed owner Ch. 1; note Ch. 1 also drops "may"); McLeod Ch. 12 transient risk (Ch. 4 and here p126; proposed owner Ch. 4); Sutton Ch. 9 SIMOPs (Ch. 4 and here p125; proposed owner Ch. 4); Sutton Ch. 9 "path of travel" (Ch. 3 and here p124; proposed owner Ch. 3); Barker §3.3 certified drawings (Ch. 6 and here p075; proposed owner Ch. 6); Stewart & Lewis Ch. 3 higher-tonnage equipment and cutting the shell (Ch. 8 and here p128; proposed owner Ch. 8).

## Owner back-references (2026-12-07)

Editor's cross-chapter repetition rule applied. Owners confirmed by grep of the owner's draft.md.

- p032 — cut the full Gullo & Dixon §1.3 paraphrase. New: "As cited in Chapter 1, accountability for maintainability tasks may be split across engineering departments, so that no one function is responsible for starting and completing them (Gullo & Dixon 2021, §1.3)." Owner Ch. 1. (Other §1.3 citations in Ch. 7, on design change approval and costly repairs, are different points and stay.)
- p075 — cut Barker's preliminary/certified vendor drawings paraphrase. New: "Weights start as estimates and become vendor data; certified vendor drawings are not usually required until detail engineering, as cited in Chapter 6 (Barker 2017, §3.3)." Owner Ch. 6.
- p124 — shortened Sutton Ch. 9 planning checks. New: "Sutton's checks for planning a task include as-built drawings updated or verified and the path of travel marked out, as cited in Chapter 3 (Sutton 2017, Ch. 9)." Owner Ch. 3.
- p125 — cut the SIMOPs plan definition and Sutton's example. New: "Such work needs the simultaneous operations (SIMOPs) plan described by Sutton, as cited in Chapter 4 (Sutton 2017, Ch. 9)." The IMCA / SIMOPs coordinator sentence is kept: no other chapter tells it. Owner Ch. 4.
- p126 — cut McLeod Ch. 12 in full. New: "Shutdowns and simultaneous operations are among the short-term, transient risks that McLeod describes, as cited in Chapter 4 (McLeod 2015, Ch. 12)." Owner Ch. 4.
- p128 — cut the Stewart & Lewis stuck-bundle detail. New: "A bundle stuck in its shell may need heavier equipment than the routine method, or in the last resort the cutting of the shell; the case is told in Chapter 5 (Stewart & Lewis 2012, Ch. 3)." Owner Ch. 5.
- Ladder rule check: no ladder text in Ch. 7.
- Supersedes the "Cross-chapter repeats left in place" list above (p128 owner is now Ch. 5, not Ch. 8).

## Close-copy fixes (2026-12-07)

A mechanical scan found unquoted runs of 9+ words identical to the source texts. Each was turned into a marked short quote or a genuine paraphrase; citations unchanged.

- p015 (Dhillon 1999, Ch. 2) — paraphrase: "the plan could be developed by either the user or the manufacturer".
- p016 (McLeod 2015, Ch. 21) — paraphrase: requirements "written into the project specifications and contracts, ahead of both design development and the placing of procurement contracts".
- p038 (Gullo & Dixon 2021, §12.4; McLeod 2015, Ch. 1) — paraphrase: closed loop "that returns test results to the design process"; lessons "rarely travel back far enough to change how work systems are designed over the long term".
- p054 (McLeod 2015, Ch. 17) — paraphrase: "what the analysis team intended and expected of a control is rarely, if ever, written down in full".
- p057 (McLeod 2015, Ch. 21) — paraphrase, "most usually" kept: "because the project was reluctant to spend, while it was still running, the capital needed to secure the operational benefits".
- p060 (Sutton 2017, Ch. 16; McLeod 2015, Ch. 18) — paraphrase: changes "often cure the first problem while creating others that may be equally bad or worse"; operators "had to bring an alarm clock into the control room as an aid to a safety-critical activity".
- p095 (Dhillon 1999, Ch. 10) — paraphrase: "the chief weakness of such evaluations is that practical experience with the real hardware plays no part in them".
- p185 (Gullo & Dixon 2021, §2.5.11) — paraphrase, "usually" kept: "the best way to achieve this is usually a maintainability demonstration".
- p186 (McLeod 2015, Ch. 7) — quote (rule wording): any human task that "is directly or indirectly relied on as a barrier or control against major safety or environmental threats should always be considered critical". The quote restores "directly or indirectly", which the earlier paraphrase had dropped.
- p125 (Sutton 2017, Ch. 9) — paraphrase: hazard analyses "which can include, for example, the risk of objects dropped from cranes".
- p132 (Sutton 2017, Ch. 2) — paraphrase: layout "must also be taken into account when the facility is modified, especially where new equipment or piping is added".
- p187 (Gullo & Dixon 2021, §1.3) — paraphrase: "a change does not have unintended effects that could result in lengthy repairs and high maintenance costs".
- p136 (Gullo & Dixon 2021, §12.2) — paraphrase of the sentence after the quote: "this experience from operation can then go back to the developer's design team, to be considered when future products are developed".
- "expert" (EIC, 2026-12-07): l.248 is a paraphrase of McLeod/Kahneman on experts' intuitions, the sources' concept, not a job title. Review it once the author approves the definition.

## CQA round 1 fixes (2026-12-07)

Reply to qa/ch07-report.md (draft.md 20:41:30). Paragraph IDs unchanged; splits got new IDs p188–p194.

- **B1 — p062 (HSE 2007, para. 251).** Hedge restored: such a point "should not be used until a competent person has approved it". Reduced at the same time (M2).
- **B2 — p057 (McLeod 2015, Ch. 21).** Scope restored: "Sometimes the cause was a conflict with other objectives of the organisation, most usually an unwillingness to spend … the capital that would secure the operational benefits". "Most usually" now sits inside "sometimes", as in the source. Run "lack of the will and commitment" also reworded.
- **B3 — copying.**
  - p184 (Barker 2017, §6.3): paraphrase removed; now a back-reference (M2).
  - p109 (Gullo & Dixon 2021, §4.1): paraphrase, "should" kept: the analyses "should be done early enough for the support to be ready and working when the users receive the product".
  - p032 (Gullo & Dixon 2021, §1.3): "responsibility for maintainability work may be divided among several engineering departments, with no single function answerable for starting and finishing it" ("may" kept).
  - p183 (McLeod 2015, Ch. 5): "reserving space for access platforms that are to be paid for out of OPEX once the facility is producing"; "a high risk strategy" now a marked short quote.
  - p085 (McLeod 2015, Ch. 19): "whether those who build and install the equipment know …, and whether they install the work environment as the design intended and to the relevant technical standards".
  - p187 (Gullo & Dixon 2021, §1.3): rewritten (see M3).
  - p118 (Gullo & Dixon 2021, §16.2.7): "technical data, some of which may be classified or proprietary, need secure storage, and … any change to them must pass through configuration management".
  - Copy scanner: hits only in References (p171–p179, bibliographic titles).
- **M1 — split at natural breaks:** p009 → p009 + p188; p010 → p010 + p189 (Blanchard & Fabrycky); p090 → p090 + p190 (LOLER); p106 → p106 + p191 (templates); p120 → p120 + p192 (McLeod costs quote); p138 → p138 + p193 (McLeod feedback); p149 → p149 + p194 (as-built review). No prose paragraph now exceeds 130 words (lists, checklists and references excepted).
- **M2 — back-references.**
  - p062: Ch. 5 has both paras (ch05 draft l.131: 258 and 251; l.393: 258). Now "UK offshore guidance, as cited in Chapter 5, says that such a point should not be used until a competent person has approved it (HSE 2007, paras 251 and 258)".
  - p094: repeat of para. 258 removed; replaced by "the competent-person approval of §7.4.3 applies".
  - p184: Ch. 6 tells Barker §6.3 (ch06 draft l.296, "Vendor drawings"). Now "Barker's warning on late vendor changes to air cooler arrangements … is cited in Chapter 6 (Barker 2017, §6.3)".
  - p061: Kahneman–Klein conditions cut to "as cited in Chapter 2" (ch02 draft l.337). McLeod's scope restored as a quote: people "involved in authorizing or influencing decisions that may be critical to safety management" (references/mcleod…/ch13, l.102). "Experts' intuitions" removed; now "their intuitions".
- **M3 — p083 / p187 (Gullo & Dixon 2021, §1.3).** The quote stays at §7.5.4 (p083). p187 keeps only the new point (change management often neglected once in service) and back-references "Their call …, quoted in §7.5.4".
- **M4 — Table 7.6 (p144) and Table 7.3 (p036).** Both now read "monorail ruled out by a 12 in line at 3.0 m that crosses its travel path (Chapter 2, §2.5.3)", matching ch02 §2.5.3.
- **M5 — p113/p114 (Sutton 2017, Ch. 9).** The 8-item list replaced by a one-sentence paraphrased summary in p114; p115 names the steps it serves ("the first step, planning, and the third, the permit and the preparation of tools and people").
- **M6 — References.** HSE (2011) *Buncefield: Why did it happen?* removed from the secondary list (no in-text citation; McLeod Ch. 18 is cited for the alarm clock). NORSOK Z-008: "[CHECK: edition]".
- **M7 — Levitt (2004), Lenahan (2006), smart-shutdowns article.** Not worked in. Awaiting RES wave 1 batches and EIC owner decisions (fold into §7.5.6 and §7.5.9; Ch. 9 to back-reference).

## Terminology unit (2026-12-07)

Grep of draft.md against the author's rulings (MEMORY decision log 2026-12-07):

1. W1 "below 25 kg": no weight band text in Ch. 7 ("25 kg", "20–25 kg" absent). No change.
2. Selection (frequent: fixed always preferred when possible; otherwise top-ranked, permanent or portable): Ch. 7 does not restate the rule; p146 says "as selected in the lifting matrix" and refers to Ch. 2 §2.5.3. No change.
3. 3.5–5 t: not mentioned in Ch. 7. No change.
4. "Lifting beam": not used in Ch. 7. Structural provisions are "padeye on the rack beam" and "monorail". No change.
5. Access for frequent work: Ch. 7 names scaffolding only as a category of Ch. 5 (Table 7.1, section 9; p068; p072) and as an item kept out of the pull space and LZ-2. No hierarchy, no MEWP, no ranking of scaffold over a MEWP. No change; Ch. 5 owns the hierarchy.
- "Expert": the l.248 paraphrase (p061) now reads "their intuitions"; no "expert" in Ch. 7's own voice.

## Rulings unit 2 (2026-12-07)

- **p006** (Table 7.1, row 3): owner = maintenance engineering, the client's team issuing the document and the engineering, procurement and construction (EPC) contractor's team adding the project-specific studies and any exceptions (EPC spelled out here, first use).
- **p031** (§7.1.5 The Owner), rewritten: one discipline, more than one team; client issues, EPC respects it, adds studies and exceptions and carries out the study; the two settle handling during the model reviews, "with the common goal set out in Chapter 6 (§6.4.4)" (the one-line reference for the client/EPC ruling; no retelling).
- **p195** (new, split from p031): "Between them, the two teams revise the philosophy after each review, keep the feedback register and chase each finding to its close [CHECK: author — which team holds the pen for Revisions B to D]. Neither team owns the drawings." + the existing drawings sentence.
- **p041** (Fig. 7.1): stage 1 "Held by" = client's maintenance engineering (issues); EPC contractor's maintenance engineering (adds project-specific studies and exceptions). Stage 2 = EPC contractor's maintenance engineering; settled with the client's at the reviews. Stages 3–7 keep "Maintenance engineering" (the discipline).
- **Checklist 7a**: "Owner named: maintenance engineering; the client's team issues the philosophy, the EPC contractor's team adds the project-specific studies and exceptions".
- **Takeaways**: "One owner keeps the loop closed" → "One discipline keeps the loop closed. Maintenance engineering owns the philosophy, with the client's team issuing it and the contractor's team adding the project's studies, and it chases every finding until the drawing changes."
- **p062**: "(HSE 2007, paras 251 and 258)" → "(HSE 2007, para. 251)"; the text carries only 251's content (no lifting point or ad hoc arrangement without competent-person approval). Stylecheck flags "251)." as numeral at sentence start: false positive from the abbreviation "para."; same form as Ch. 5.
- **Open (for EIC/author)**: the revision story still reads as if the EPC wrote Rev A: Table 7.2 Rev A/B ("Client maintenance strategy and shutdown cycle added" at Rev B), p069 (Step 1 produces Rev A), On site p142 ("assumed shutdown cycle, marked for confirmation by the client") and Table 7.6. Under the ruling the client issues the philosophy. Does the client issue Rev A and the EPC add the project-specific content in B–D, or is Rev A the EPC's project edition built on the client's philosophy? Not changed until answered.
- Checks: 1 ID added (p195); stylecheck as before plus the para. 251 false positive; copycheck References hits only.

### Rulings unit 2, addendum: EIC ruling on revisions (closes the open question above)
- Ruling: the client's philosophy is the input that exists before the project; Rev A is the EPC's project edition built on it; EPC maintenance engineering holds the pen for Rev A–D; the client's maintenance engineering agrees the added studies and exceptions at the reviews.
- **p025** (Table 7.2): Rev A "First issue of the project edition, built on the client's philosophy: …"; Rev B "Client maintenance strategy and shutdown cycle confirmed where Revision A had to assume them" (was "added").
- **p031**: client's maintenance engineering issues the client's philosophy, which exists before the project and is its input; the EPC writes the project edition on it.
- **p195**: [CHECK] closed: "The EPC contractor's maintenance engineering holds the pen for Revisions A to D (Table 7.2), keeps the feedback register and chases each finding to its close. The client's maintenance engineering agrees the added studies and exceptions at the model reviews (Chapter 6)."
- **p006** (Table 7.1 row 3), **p041** (Fig. 7.1 stage 1: "EPC contractor's maintenance engineering, on the client's philosophy; agreed by the client's maintenance engineering"), **p166** (Checklist 7a), **p169** (Takeaway) aligned.
- p069 and "for confirmation by the client" (p142, Table 7.6) unchanged, per EIC.

### Rulings unit 2, addendum: NORSOK R-003 edition (EIC)
- The Ch. 7 draft does not cite NORSOK R-003 (no text or reference entry; notes l.151 lists it as "not cited because not read"), so no draft change. Open item at notes l.12 updated: current edition NORSOK R-003:2017+AC:2018 (also AC:2019). If R-003 is cited later, use that edition; any content claim keeps [CHECK] unless RES has verified it.

## As-built review unit (2026-12-07)

Author's instruction (MEMORY.md decision log, 2026-12-07): Ch. 6 owns the as-built mechanical handling review; §7.5.5 keeps the life-cycle step and refers to Chapter 6 (§6.4.10). Method text moved to Ch. 6, not duplicated.

**Retired here (moved to Ch. 6; old IDs never reused):**

| Old (ch07) | New (ch06) | Content |
|---|---|---|
| p088 | p149 | Two checks (extended in Ch. 6 to reason 1 of three) |
| p090 | p152 | Walk-down |
| p092 | p156 | Table 7.4 caption → Table 6.2 |
| p093 | p157 | Table body |
| p094 | p158 | Resolution |
| p095 | p159 | Precedents (Dhillon) |
| p185 | p160 | Precedents (Gullo, Franck) |
| p096 | p161 | Trial lift |

**New:** p196 "The step and the review": three reasons, complementary not a replacement, "The review itself is set out in Chapter 6 (§6.4.10)", this step = place in life cycle, LOLER link, output.

**Kept:** p089 (when; Sutton turnover), p190 + p091 (LOLER), p097 (output; now "its reason, its category … (Chapter 6, Table 6.2)").

**Changed existing IDs:** p006 (Table 7.1 row 10: "Model reviews at 30, 60 and 90%, and the as-built mechanical handling review (Chapter 6, §6.4.10); its place in the life cycle (§7.5.5)"); p097; p194 (§7.6.3: the walk-down was settling the trolley-route clearances carried from 90%, Chapter 6, §6.5.5); table renumbering after Table 7.4 left: p100 Table 7.5→**7.4**, p142/p143 Table 7.6→**7.5**, p194/p150 Table 7.7→**7.6**. No other chapter cites Ch. 7 Tables 7.4–7.7 (Ch. 5's "Table 7.5" is Sutton's). Owner rule: as-built precedents (Dhillon, Gullo/Franck M-Demo) now told in Ch. 6 only; Ch. 7 no longer carries them. §7.6.3 keeps the AB-04 life-cycle story in full; Ch. 6 §6.5.5 refers to it.

**For card/other workers:** cards citing "Ch. 7 §7.5.5" paragraphs p088/p090/p092–p096/p185 (as-built-review, management-of-change, handling-work-instruction, maintainability, beam-clamp, thorough-examination) point at retired IDs.

- Checks: `desk.py ids ch07` 1 ID added (p196), 188 IDs; stylecheck as before (para. 251 false positive, [CHECK] marker, pre-existing American forms only in quotes/titles); copycheck: References hits only.

## As-built delta (CQA return + EIC rulings, 2026-12-07)
EIC ruled over CQA's options on M1/M2/S1: Ch. 6 owns the reasons and the output of the as-built review; Ch. 7 keeps only the life-cycle step.
- M1: p196 is cut to the life-cycle step. It gives the position (after construction, before the handling work instructions), the input (the construction changes from the MOC log, §7.5.4) and the result (the as-built study, the as-planned study revised to what was built). It closes with "The review itself, its reasons and its checklist are in Chapter 6, §6.4.10." The three reasons and "complements, never replaces" are removed; Ch. 6 p147/p148 own them.
- M2 (EIC override): p097 "What Step 5 hands on" now covers only what Ch. 7 does with the output. The as-built study is what operations and maintenance inherit, and the work instructions (§7.5.7) and the shutdown handling procedures (§7.5.9) are prepared from it. The deviation-list statement is removed; Ch. 6 p162 owns it. The Sutton sentence and Step 10 are kept.
- S1: Barker §3.5 is kept as a direct citation because it is used for a different point. Ch. 6 :85 paraphrases "used by the client for maintenance reviews"; p097 now quotes only "to develop an 'As Built' record of the plant arrangement". The "maintenance reviews" part is dropped from the Ch. 7 quote, so the two citations no longer overlap.
- IDs: 188, no duplicates; none added or retired.

## Seven-phase model unit, Ch. 7 part (2026-12-07)
- p106: handling description structured by the 7 phases (Chapter 1, §1.2.5); LTS/STL spelled out at first use.
- p121: shutdown handling procedure structured by the 7 phases.
- p196 (CQA suggestion): "§6.4.10 and Checklist 6.4".
- CQA return: Figure 7.2 handling steps labelled by phase (Phase 1: 1–2; Phase 3, LTS: 3–6; Phase 5, STL: 7). p121 softened to "its handling steps follow the 7 phases".

## New-direction unit (author-practice rework, 2026-12-07/08)

Direction: MEMORY 2026-12-07 "Direction after the book critique". The text is written from the author's practice (APD and tool sections of research.md, never named), and the literature is cut to end-of-sentence citations. Backups: scratchpad `ch07-pre-newdir.md` and `ch07-before-rewrite.md`. IDs: 191, no duplicates; new p197–p224.

### Critique item → paragraph IDs
| Critique / CQA item | Fix | IDs |
|---|---|---|
| Literature digest prose ("X notes…") | Cut to citations; digest paragraphs retired | p010, p014, p017, p019, p021, p027, p032, p038, p059, p061, p075, p080, p083, p085, p089, p097, p107–p109, p116, p118, p124, p125, p127–p129, p132–p134, p136, p138 |
| CMMS link is one sentence; SAP PM practice (critique :140; priorities 1) | Step 8 rewritten as a key, handling operations, Eq. 7.1, devices as technical objects, master data at handover, packaging, revision control; system detail cross-referenced to Ch. 9 §9.4.8 | p112, p202–p207, p116, p118, p155, p214 |
| Table 7.6 lacks Reason/Owner (6b, CONFIRMED) | Columns added; AB-04/05/06 Reason 1; owners Electrical / Structural / Construction | p150, p151 |
| AB-06 class differs from Ch. 6 (6a, PARTLY) | Classed **Built incorrectly** (Ch. 6 p149 lists "a laydown zone is used for storage" with the omitted/built-differently provisions; p158 resolves it as a correction) | p151 |
| 700 vs 680 kg (EIC-settled) | As-planned study at 90% carries the vendor 450/680 kg; padeye rated at 60% on the 700 kg estimate (Ch. 6 §6.5.4) | p146, p224 |
| Fig. 7.2: floor crane not in the device list; rigging sheet not shown; no lift supervisor, exclusion zone or hold point | Floor crane in devices; loose gear named; View 3 rigging sketch; Lift supervision row; hold point step 4; handling work row | p045 |
| Fig. 7.3: "Live plant" and "Contingency" are empty words | Both made concrete; Equipment, steps-by-phase, Deviation rows added | p047 |
| M7 Levitt/Lenahan not worked in | Plot plan, equipment per task, with the ladder departure → Ch. 5 §5.4.2.1 | p208, p212 |
| Checklists as forms | Checklist 7: header, Parts A/B (Y/N/NA, evidence, remark), Part C per-document grid, open items, sign-off | p216, p217, p166, p167, p218–p221 |
| Equation apparatus | Eq. 7.1 handling work; Eq. 7.2 laydown area | p203–p205, p209–p211, p214, p215 |
| Drawn figures | Specs figures/ch07-1.md, ch07-2.md, ch07-3.md | p040, p044, p046 |
| "lifting plan" literal | Rephrased as "the plan for each lift" (Ch. 4 owns the distinction) | p012, p047, p123, p158 |
| Template order §7.1 first | Unchanged: EIC non-defect | — |

### EIC ruling D37 (coordinator, this unit)
Instructions go to "main or critical items"; no weight or class rule. p105 is rewritten and carries `[CHECK: author (D37)]` on whether weight or class alone also triggers an instruction. p154: the old rule ("every part in classes B to E") is replaced by "main or critical items … `[CHECK: author (D37)]`". Checklist C7.10 is aligned.

### Retired IDs (never reuse)
p011, p015, p016, p020, p028, p029, p057, p060, p066, p084, p113, p114, p115, p117, p126, p137, p181, p182, p183, p184, p186, p187, p189, p192, p193. Their content was either cut (literature digest) or merged: p028→p027; p182→p021; p117→p206; p137→p136; p193→p138; p184→p075; p020→p019 (one cite). No review notes pointed at them.

### New IDs
p197 study scope (U3-035, U4-035, U5-005, U4-028, U3-036); p198 item sheet (U5-037, U4-036, U5-012, U5-041); p199 shutdown leniency (U2-011, U2-025); p200 piping standard block (U4-020, U4-054, U3-070, U3-040); p201 close-out and hold points (U3-041, U3-017, U3-069, U5-079, U3-025); p202 the key (tool practice, job-card key); p203–p205 handling operations, Eq. 7.1; p206 devices as technical objects (research "Into the CMMS", U1-025, U2-078); p207 master data at handover (U1-033); p208 shutdown plot plan (LE06-02-021, Lenahan Ch. 2 p. 36 = PDF 40; LV04-22-007, Levitt Ch. 22 p. 183 = PDF 182, header checked); p209–p211 Eq. 7.2; p212 equipment per task (LE06-03-025, Lenahan Ch. 3 p. 53 = PDF 57, Fig. 3.4; U3-071, U4-025) with the ladder departure; p213 only the affected steps change (U3-030, U3-045, U1-063); p214 Eq. 7.1 worked; p215 Eq. 7.2 worked; p216–p221 checklist form; p222–p223 Lenahan, Levitt references; p224 padeye rating at 60% vs vendor at 90%.
Author-voice items from the maintainability report: p054 (U2-072, root cause "in my opinion"), p059 (U2-073, paraphrased, not quoted; U1-067), p089 (U2-029).
The observation report (OBS: U1-037, U1-068 to U1-073, U1-101) is **not used**: MEMORY 239 needs the author's approval for each use.
LV04-22-008 (offshore floated-in crane) is not used; it was left out to keep the Levitt citations few.

### Anecdote slots
None. The draft had no `[ASK: anecdote]` slots before this unit and has none after it, so there is nothing to add to author-asks list A from Ch. 7.

### Open [CHECK] items for the author (10 author, 2 bibliographic)
1. Fig. 7.2: the role title of the person in charge of a routine lift.
2. D37 (p105, p154): does weight or handling class alone trigger a handling work instruction?
3. p202: is the job-card/template key (activity–frequency–object type) the same key as the SAP PM task list (MEMORY open question)?
4. p203: handling operations per phase, or one per direction?
5. p205: Eq. 7.1 as his planning rule.
6. p206: are lifting devices registered as equipment or as functional locations?
7. p207: who loads the master data, and at which milestone?
8. p118: revision control of linked documents (document info record, document PRT, other).
9. p211: Eq. 7.2 as his sizing rule, and the clear band c (1.0 m is illustrative).
10. Lenahan year (2006 vs Dec 2005); NORSOK Z-008 edition.

### For EIC
- AB-06 is classed by the Ch. 6 reading (Built incorrectly). Ch. 6 Table 6.2 does not name the case explicitly, so Ch. 6 may add "or not kept free" to the Built incorrectly row. Ch. 6 was not edited.
- References: the Lenahan title contains "Turnaround". It is the book's title and cannot be changed; it is the only "turnaround" hit in the chapter.
- Ch. 9 p279 still says the Gulati/Gullo packaging step "is cited in Chapter 7 (§7.5.8)". It still is (p116, now without "after Gulati").
- Checks: stylecheck hits are false positives only (code-span parentheses in two captions; "251)." after "para."; [CHECK] markers). Copycheck: References only.

## CQA return R1 (new-direction unit, 01:30:36) — fixes at 04:14:18, 192 IDs
- M1 p146, Fig. 7.2: P-201A route is 1.5 m wide, with the Eq. 3.1 check shown (trolley 0.9 m + 2 × 0.3 m).
- M2 p146, Fig. 7.2: the padeye wording is neutral on D16 ("fixed lifting point PE-201A at the rack beam, positioned so that each part hangs plumb (D16)").
- M3 (EIC: D47): the survey is told once, in Ch. 5 p174 (§5.3.3). p054 and p059 now point there, marked [CHECK: author (D47)].
- M4: [CHECK: author, practice] added at p089, p125, p191, p197–p201 and p213. p054 is now covered by D47.
- M5: NORSOK Z-008:2024, *Risk based maintenance and consequence classification* (p105, standards list).
- M6: the Lenahan year is left open for RES.
- M7: HSE (2024) *Thorough examinations and inspections of lifting equipment* (p091, p135 and References, with URL).
- M8 (EIC ruling): Eq. 7.1 is inline and unnumbered, with no formula CHECK. p204 is retired; its formula moved into the p203 sentence, and p205 now begins "Here". Former Eq. 7.2 is now Eq. 7.1. References to the old Eq. 7.1 now point to §7.5.8.
- M9 p215: "Each bundle, 6.0 m long, takes 6.5 m × 1.2 m on its stands". Eq. 7.1 (laydown) keeps only [CHECK: author (D45)].
- D tags: D38 (Fig. 7.2 lift supervision), D39 (p202), D40 (p203), D42 (p206), D43 (p207), D44 (p118), D45 (p211).
- S1 p212: fixed ladders are for bolting access only, never for carrying parts above W1 (§5.4.3.2). S2: digest trimmed in p010 and p027. S3 p224: Eq. 5.1 check 680 + 15 + 10 = 705 kg ≤ 1,000 kg.
- Length: p212 split (new ID, "**Ladders.**") and p215 split (new ID, channel cover). 2 IDs added, p204 retired.

## Restructure 2026-12-08 (template change)

Done by a restructuring worker under the new template (VOICE.md "Chapter template", four-paragraph minimum). Merge only: no new content, no § reference changed, no paragraph ID changed. 192 → 180 IDs (12 heading IDs retired, 0 added).

### New outline

- 7 Life Cycle of the Mechanical Handling Study
- 7.1 The Mechanical Handling Philosophy
  - 7.1.1 What the Document Is and When It Is Written
  - 7.1.2 Structure, Precedence and Revisions
  - 7.1.3 The Owner and the Feedback Register
- 7.2 The Life Cycle of the Study (template section 1: the output, Figures 7.1–7.3, with the rule at its end)
- 7.3 Why Bother
- 7.4 How We Get There
  - 7.4.1 Steps 1 to 3: From the Philosophy to the As-Planned Study
  - 7.4.2 Step 4: Carry the Study Through Construction
  - 7.4.3 Step 5: Review the As-Built Mechanical Handling
  - 7.4.4 Steps 6 and 7: Separate Routine Maintenance and Shutdowns, and Write Handling Work Instructions
  - 7.4.5 Step 8: Link the Instructions to the CMMS
  - 7.4.6 Step 9: Issue Shutdown Handling Procedures to the Shutdown Project
  - 7.4.7 Step 10: Keep the Study Alive in Operation
- 7.5 On Site: One Unit from Philosophy to Work Order
  - 7.5.1 The Unit, Its Philosophy and the As-Planned Solution for P-201A
  - 7.5.2 Construction, the As-Built Review and the Handling Work Instruction
  - 7.5.3 The Shutdown Handling Procedure for E-205
- 7.6 Traps
- 7.7 Back to the Drawing Board
- 7.8 Checklist
- 7.9 Takeaways
- References

### Old → new section map

§7.1 → §7.1
§7.1.1 → §7.1.1
§7.1.2 → §7.1.1
§7.1.3 → §7.1.2
§7.1.4 → §7.1.2
§7.1.5 → §7.1.3
§7.1.6 → §7.1.3
§7.2 → §7.2
§7.3 → §7.2
§7.4 → §7.3
§7.4.1 → §7.3
§7.4.2 → §7.3
§7.4.3 → §7.3
§7.5 → §7.4
§7.5.1 → §7.4.1
§7.5.2 → §7.4.1
§7.5.3 → §7.4.1
§7.5.4 → §7.4.2
§7.5.5 → §7.4.3
§7.5.6 → §7.4.4
§7.5.7 → §7.4.4
§7.5.8 → §7.4.5
§7.5.9 → §7.4.6
§7.5.10 → §7.4.7
§7.6 → §7.5
§7.6.1 → §7.5.1
§7.6.2 → §7.5.1
§7.6.3 → §7.5.2
§7.6.4 → §7.5.2
§7.6.5 → §7.5.3
§7.7 → §7.6
§7.8 → §7.7
§7.9 → §7.8
§7.10 → §7.9

Remap caution: the map is not idempotent (old §7.5 → §7.4, old §7.4 → §7.3, …); apply it in one pass from old numbers only.

Non-§ numbered references in this chapter, left unchanged for the central remap (it may only match "§"): p043 "Section 7.6 runs the unit…" (→ Section 7.5); p205 "Section 7.6.4 works it…" (→ Section 7.5.2); p211 "Section 7.6.5 works it…" (→ Section 7.5.3). p003 "Section 7.1" is unchanged. Step numbers ("Step 4", "Steps 7 and 8") are unchanged: the 10 steps keep their numbers.

### Retired heading IDs

p013 (7.1.2), p022 (7.1.4), p033 (7.1.6), p049 (7.3 The Rule), p052 (7.4.1), p055 (7.4.2), p058 (7.4.3), p070 (7.5.2), p077 (7.5.3), p103 (7.5.7), p145 (7.6.2), p153 (7.6.4). Surviving merged headings keep the ID of the first heading: p008, p018, p030, p039, p067, p098, p140, p148.

### Heading renames

- p039 "Where We End Up" → "The Life Cycle of the Study" (output-named per the new template; §7.1 stays the Philosophy because §7.1.x is cited book-wide; the output named in p042 is Figure 7.1, the life cycle). Name proposed by the worker: EIC/author to confirm.
- p008, p018, p030, p067, p098, p140, p148: renamed to cover the merged siblings (see outline).

### Wording fixes

None beyond the run-in labels. Run-in labels added for cut step headings (same style as Ch. 8 and Ch. 9: label, then the existing bold run-in where one exists):
- p068 "**Step 1: Write the philosophy before design.**"
- p071 "**Step 2: Build and revise the study through the model reviews.**" (before "**What the study contains.**")
- p078 "**Step 3: Issue the as-planned mechanical handling study.**"
- p099 "**Step 6: Separate routine maintenance and shutdowns.**"
- p104 "**Step 7: Write handling work instructions.**" (before "**One task, one instruction.**")

Cut non-step headings (7.1.2, 7.1.4, 7.1.6, 7.4.1–7.4.3, 7.6.2, 7.6.4) got no run-in label; their first paragraphs already open on their topic.

### [ASK] added

None.

### Headings still under four paragraphs

- §7.2 The Life Cycle of the Study: 3 prose paragraphs (p042, p043, p048) plus Figures 7.1–7.3 and the rule quote, which do not count. Not merged: it is template section 1 and cannot merge into §7.1 (Philosophy) or §7.3 (Why Bother) without breaking the template. For EIC/author: accept as is, or have the author add a paragraph.
- Parent headings §7.1, §7.4, §7.5: short own intros, content in subsections (allowed).
- Exempt: §7.6 Traps, §7.7 Back to the Drawing Board, §7.8 Checklist, §7.9 Takeaways, References.

Checks: `desk.py ids ch07` added 0 IDs; stylecheck shows no new flags (line numbers shifted only); script check: all 180 remaining content and heading IDs carry the same text as before except the headings listed and the five run-in labels.
