# Ch. 6 — Research context

Research context gathered 2026-12-07 (deep-research workflow + targeted checks + the reference lists of Gullo & Dixon 2021 and Dhillon 1999). **Context for the author, not his claims.** Nothing here goes into `draft.md` without his agreement; standards are paraphrased, never copied.

**Evidence tags**
- **[V]** verified: confirmed by 3 independent checks against the primary source.
- **[S]** sourced: read on the cited page, not cross-checked. Treat as `[CHECK]` before citing.
- **[B]** cited in Gullo & Dixon or Dhillon's reference lists; not read by us. Edition status checked online only where noted.
- *(link)* = Claude's suggestion of where it fits, not a fact.

The content of the two local books is already mapped section by section in this chapter's `notes.md` ("Dhillon 1999" section) and in `references/README.md`; it is not repeated here.

## HFE in O&G projects

- **[S]** **IOGP Report 454 / Energy Institute**, *Human factors engineering in projects*, **2nd edition, June 2020** (replaces 2011). Aimed at project managers, engineers, operators, FEED and EPC contractors and vendors; updated so it applies to small as well as large projects. Free to registered users on the EI site. — energyinst.org/…/report-454-human-factors-engineering-in-projects. *(link: HFE reviews run alongside model reviews; the MH review should not be absorbed into, or duplicated by, the HFE review.)* Contents not read.
- **[V]** **NORSOK S-002** (Working environment) is a design-stage standard: its purpose is to make the facility design promote a sound working environment in operation. Edition 5 (2018+AC:2021) withdrawn 19 Dec 2025; current **S-002:2025** (+AC:2026 listed Sep 2026). Valve handling / maintenance access clauses not verified.

## Regulator-backed checklist skeleton

- **[V]** Havtil guidance (§13 / §11): need, type and number of lifting and transport equipment; loading and unloading areas (forklifts, trolleys); access for operations and maintenance; safe handling of loads; work sites designed so they can be serviced and maintained "without the use of temporary equipment such as scaffolding, ladders, etc." (verbatim core only; havtil.no §13 guideline, checked 2026-12-07; the §11 TOR wording not rechecked).
- **[V, medium]** ABS design-stage materials handling study contents (items, dimensions, weights, locations, frequency; lifting method; permanent vs movable devices and their location and storage; transport route). See Ch. 2 research.

## Layout examples usable in review checklists

- **[S]** Turton et al. (InformIT excerpt): shell-and-tube exchangers placed so the **bundle can be removed**; worked example where a vessel blocks bundle withdrawal so the exchanger must be lifted vertically. Pump locations must allow maintenance and replacement. Equipment at grade is easier to maintain; pump pits are dangerous (suffocation, poisoning).

## Checklist sources from the two local books

- G&D Appendix A (local): ~250-item maintainability design verification checklist.
- **[B]** G&D Ch. 5 "Additional sources of checklists": MIL-HDBK-470A; MIL-STD-1472 (current rev. **H, 2020** [S]); DOE-HDBK-1140-2001 (**archived** by DOE [S]); NAVSHIPS 0967-312-8010.
- **[B]** Watermeyer design criteria checklist (in `REFERENCES.md`): edition not verified.

## Not found

- No published source describes 30/60/90% **model review** entry criteria for mechanical handling. This supports the book's gap; do not cite anything for it.


## Author's practice: mh_navis (side reference, added 2026-12-07)

Source: the author's own tool for mechanical handling studies, `/home/zrb/Projects/mh_navis/` (Navisworks plugin + web database). Main files: `docs/domain/mechanical-handling.md` (domain note, generalised from a typical client FPSO Mechanical Handling Philosophy), `project_spec.md`, `docs/help/page-help-texts.md`, migrations in `app/sql/`. This shows **how he works in practice**; it is not a citation. Client names, client standards, users and project codes in that repo stay out of the book. Figures marked *client-typical* change per client and are not the author's rules until he says so.

- **Checklists by stage are built into his tool:** every checklist template has exactly one stage, **30%, 60%, 90% or final**, and is linked to **object types**. Each equipment item gets a 30/60/90/final checklist from its object type; checks have answer types and conditions; answers are saved per stage. *(link: the Ch. 6 checklists can be organised per stage **and per object type**, as he does; this also links Ch. 6 to Ch. 8.)*
- Note the fourth stage, **final**, beyond 90%. *(To confirm with the author: is "final" the as-built check of Ch. 7?)*
- The domain note uses "3D model reviews"; the book's term is **model review** (MEMORY.md).
- **QC workflow** per study: Draft → Awaiting QC → QC rejected / QC OK → On hold → Revision A → Revision B, with QC remarks that change the status and a rework flag. Equipment can be put **on hold** with comment and pictures, printed as an on-hold report. *(link: review closure and open-points list.)*


## NORSOK S-002:2025: what changed (added 2026-12-07)

- **[S]** Standards Norway public-enquiry presentation "S-002 Working Environment, 2025 Public Enquiry" (T. Turander, Standard Morgen, 3 Feb 2025; standard.no PDF). Changes from 2018 as listed there:
  - text from informative annexes B, C, D moved into the normative part; Annexes B, C, D significantly amended;
  - **6.2.1: "New and clearer requirement regarding permanent access"**;
  - **7.7 Physical ergonomics: "Valve access requirements introduced"**;
  - clause 8 table of vertical and horizontal clearances tidied (e.g. 700 mm working space now a diameter; centre height of control devices min 1100 mm; max platform level step 300 mm);
  - 5.8 experience transfer now a continuous process, with requirements for **modification projects**; handover report from project to operations required;
  - normative Annex A: A10 **WE design review** (minor changes); A4 package follow-up;
  - informative **Annex B is now "Packages and machinery"** (rewritten, shortened, checklist updated); Annex C (Human factors) rewritten from scratch.
- **Consequence for McLeod's quotes (Ch. 21):** he quotes the **2004 edition** (Rev. 4): "safe and easy access for operation, inspection, readings and maintenance"; "The need for permanent access shall be evaluated with respect to frequency and criticality…"; and "Annex B" clearances such as hatch openings 800 × 800 mm. In 2025 the permanent-access clause was rewritten (6.2.1), clearances sit in the clause 8 table, and Annex B is no longer the clearance annex. **The current wording was not accessible** (paid standard). Cite the 2004 wording only as McLeod's quote, with its edition, or read S-002:2025 itself.
- **[S]** A search snippet from an older S-002 copy (edition unknown, SINTEF-hosted, now 404) gives: hatch openings 800 × 800 mm (min 600 × 600 mm for cofferdams and tanks); **temporary access allowed where access is needed less than once a year**; an "Access (previously Valve) Criticality Analysis" in Annex C. Not verifiable now; `[CHECK]` against 2025.
- **NORSOK S-005** (*Machinery – working environment analyses and documentation*): only Rev. 1, March 1999 found; status unclear (listed both "inactive" and "most current"). Whether its Annex G review checklist survives, or was absorbed into S-002:2025 Annex B "Packages and machinery", is **not known**.

## Author's practice: firm study documents (settled 2026-12-07)

Source: the author's practice documents (APD), project deliverables written by him and his colleagues at his firm. They are "not perfect" (author, 2026-12-07). They went through A+B → C → D extraction; the scratch copies are not tracked. Client, firm, site and project names and codes are removed. **Every number is a project value; the author must confirm it before it becomes his rule.** The manual handling threshold is W1 below 25 kg (author: "it's an old tree, threshold was still higher. 25Kg is the correct").
Locator keys: DT decision tree annex; REV review annex; LAY layout annex; CP change proposal; OBS observations report; MR maintainability report; MHS-PDF handling study r2; MHS-R0 handling study r0; MHS-AD handling study r2 (author's draft). Item IDs are the settled unit IDs.

### Decision-tree walk-throughs (DT, settled)


#### DT-0. Overview and finishing sub-trees (DT p. 1)

1. Survey → one of four item-type trees: rotating equipment, valve, heat exchanger, vessel/column. (No valve tree exists in the annex.)
2. Every item tree ends in one of: MANUAL HANDLING (end, no onward link drawn), CRANE, EVALUATE, F (fail, terminal).
3. CRANE sub-tree ("Lifting with crane"):
   - C1 "Lifting in sight of crane operator?" (German "Kranführer" in the original). N (side, labelled by position only) → -1 → C2. Y → C2.
   - C2 "Close lifting?" N (by convention) → -1 (no return arrow drawn from this -1). Y → EVALUATE.
   - The sub-tree's EVALUATE is linked into the Evaluation sub-tree.
4. EVALUATE sub-tree ("Evaluation"):
   - E1 "Is this activity done only in shutdown?" Y (by convention, down) → +0.5 → E2. N → bypass → E2.
   - E2 "Is the maintenance method safe and sound?" N → -0.5 → E3. Y → E3.
   - E3 "Is the actual the best way to do it?" N → -0.5 → E4. Y → E4.
   - E4 "Is there a feasible way to make it better?" Y (by convention, down) → "++" → end. N → bypass → end.
   - End: "Calculate by adding the result to 5 (A)".

#### DT-R. Rotating equipment (DT p. 2; p. 3 is the same tree without the redundant-pair checks)

1. R1 "Over 50 kg?" N → MANUAL HANDLING (end). Y (labelled) → R2.
2. R2 "On the ground?" three labelled exits: OTG → R3; USKY → CRANE; LxC → R20.

OTG branch
3. R3 "Designed for lifting?" N (labelled) → R4. Y → R5.
4. R4 "Accessible for mobile davit, forklift or transpallet?" Y (by convention) → R8. N (by convention) → marker 1 → R9.
5. R5 "Has monorail or davit?" Y (labelled) → R8. N (labelled) → R6.
6. R6 "Under sky?" Y → CRANE. N → R7.
7. R7 "Roof designed for opening?" "Yes or no roof" (labelled) → CRANE. N → marker 4 → R7a "Bolted structure?": N → marker 5 → CRANE; Y → CRANE.
8. R8 "Obstruction free to the laydown zone?" Y → R10. N → marker 2 → R9.
9. R9 "Obstruction dismantling designed?" Y → R10. N → marker 3 → EVALUATE BOTH BRANCH (R11 and R15 in parallel).
10. R10 "Laydown zone USKY?" Y → CRANE. N → EVALUATE.

Evaluate both branch, leg (a) dismantle the obstruction
11. R11 "Obstruction dismantling possible?" N → F. Y → R12.
12. R12 "Does the equipment have a redundant pair?" N → skip to R13. Y → R12a "Is dismantling possible without compromising redundant pair?" N → F; Y → R13. (p. 2 only.)
13. R13 "Bolted structure?" N → marker 6 → R14. Y → R14.
14. R14 "Obstruction dismantling requires crane?" Y → marker 7 → CRANE. N → EVALUATE.

Evaluate both branch, leg (b) lift past the obstruction
15. R15 "Lifting is possible?" N → F. Y → R16.
16. R16 redundant-pair check as R12/R12a (compromised → F). (p. 2 only.)
17. R17 "POSITION": USKY → CRANE; LxC → R20.
   The document does not say how the two legs are combined (better one kept, worse one kept, or both reported).

LxC branch, stage 1: free the item
18. R20 "Has built in lifting?" Y → R30. N → R21.
19. R21 "Structure usable for safe hoisting?" Y → R30. N → marker 10 → R22.
20. R22 "Structure usable for unsafe hoisting?" Y → R30. N → marker 13 → R23.
21. R23 "Dismantling of structure permits it?" N → F. Y → R24.
22. R24 "Obstruction dismantling designed?" Y → R26. N → marker 14 → R25 "Bolted structure?": N → marker 15 → R26; Y → R26.
23. R26 "Obstruction dismantling requires crane?" Y → marker 16 → CRANE. N → R30.

LxC branch, stage 2: bring it to the ground
24. R30 "Brought on ground?" Y → EVALUATE. N → R31.
25. R31 "Is there a built in lifting solution to OTG?" Y → EVALUATE. N → R32.
26. R32 "Is there an under sky laydown zone?" Y → CRANE. N → R33.
27. R33 "Is there an obstruction free solution to OTG?" Y → R34. N → R36.
28. R34 "Structure usable for safe hoisting OTG?" Y → EVALUATE. N → marker 11 → R35 "Structure usable for unsafe hoisting OTG?": Y → EVALUATE; N → marker 12 → EVALUATE (no F on this path).
29. R36 "Dismantling of structure permits it?" N → F. Y → R37.
30. R37 "Obstruction dismantling designed?" Y → R39. N → marker 9 → R38 "Bolted structure?": N → marker 8 → R39; Y → R39.
31. R39 "Obstruction dismantling requires crane?" Y → marker 17 → CRANE. N exit not drawn.

#### DT-X. Heat exchanger / condenser (DT p. 4)

1. X1 "LEVEL": ELEVATED (labelled) → X2. Grade-level exit not drawn.
2. X2 "Under sky?" USKY (labelled) → X3. LxC (labelled) → X5.
3. X3 "Cover removal designed by crane?" Y → X4. N → X5.
4. X4 "Feasible by crane?" N → F. Y → CRANE → X10 (bundle).
5. X5 "Covers over 50 kg?" Y (by convention, down) → X7. N → X6.
6. X6 "Accessible for manual removal?" Y → X10. N → X7.
7. X7 "Hinged or built in davit?" Y → X10. N → X8.
8. X8 "Accessible for mobile davit or forklift?" N (side) → X9. Y exit not drawn.
9. X9 "Hoisting possible?" N → F. Y ("hoist", labelled) → X9a "Safe hoisting point provided?": Y → X10; N → marker 1 → X9b "Unsafe hoisting possible?": N → F; Y → X10.
10. X10 "Removable bundle / sheets?" N → EVALUATE. Y → X11.
11. X11 "Does it require an extractor?" N → X12. Y → X13.
12. X12 "Under 50 kg?" Y → EVALUATE. N → X12a "Does it have a dedicated hoist?": N → marker 2 → EVALUATE; Y → EVALUATE.
13. X13 "The use of the extractor is possible?" N → F. Y → X14.
14. X14 "The use of the extractor is safe?" N → marker 3 → CRANE. Y → CRANE.

#### DT-V. Vessel and column (DT p. 5)

1. V1 "Manhole present?" N (labelled) → V4. Y → V2.
2. V2 "Manhole accessible?" Y → V3. N → marker 1 → V2a "Accessible from scaffolding?": N → F; Y → V3.
3. V3 "Manhole cover has davit?" Y → V4. N → marker 2 → V4.
4. V4 "Flanges accessible?" Y → V5. N → marker 3 → V4a "Accessible from scaffolding?": N → F; Y exit not drawn.
5. V5 "Spool / elbow removal solution" (drawn as a diamond, a question, but with one exit only) → EVALUATE.


### Questions for the author (all units)

**U1 (decision tree, review and layout annexes, observations report, change proposal):**

1. LxC: what do the letters stand for ("level x, covered"?). Do you want USKY / OTG / LxC as book terms, or plain words?
2. TM: is "theoretical minimum" the term you want in the book, and how is it estimated in practice?
3. Markers 1-17 (rotating), 1-3 (exchanger), 1-3 (vessel): what penalty did each carry? Were they all the same size?
4. "++": a numeric raise, or the improvement flag that shows as "+" after the grade in the register (our reading)?
5. "Close lifting?": does it mean short radius / near the crane? Is the -1 on the "not close" exit?
6. "Only in shutdown?" +0.5: is the bonus on Yes, and why (no production impact)?
7. How are the two legs of "evaluate both branch" combined: better result, worse result, or both reported?
8. How does the numeric total (5 ± increments) map to the letters B / C / D, and how does it sit with the TM time bands? Which do you want as the book's single scheme?
9. Grade bands: B 100-150%, C 150%+, D over 200% here; 125/150/175/200% steps elsewhere. Which do you keep, if any, as your rule?
10. Manual handling threshold: 50 kg (tree) or 25 kg (register row), or a reference to manual handling guidance instead?
11. Which rotating tree is current: the one with the redundant-pair checks (p. 2) or without (p. 3)? Was a valve tree ever drawn?
12. Crane penalties -1 / -1 and evaluation ±0.5: keep as your rule, or project values only?
13. Should the book treat condition findings (corroded hoists) separately from design findings in the grading?
14. May the condenser headroom stack (653 mm gap, 560 mm stack) and the screen-hoist corrosion case be used, generalised, as worked examples?

**U2 (maintainability report (site survey of a built plant)):**

1. **LxC**: what do the letters stand for? The report gives only "Elevated Enclosed".
2. **SDD**: what does it mean ("dismantling obstacles unless designed [SDD]")? Is a designed, marked removable spool or bolted beam part of the theoretical minimum?
3. **Combination rule**: how do the four factor grades combine into one grade: worst factor governs, weighted, or judgement? How does the DT's numeric score (base 5 = A, ±0.5, −1) map to letters A–F?
4. **Work thresholds**: which scale is yours, the work scale (A ≤125 %, B ≤150 %, C ≤175 %, D ≤200 %) or the overall grade (A ≤150 %, C 150–200 %, D >200 %)? What did "B: over TM by 100–150 %" mean?
5. **"Scored higher"** for shutdown-only tasks: more lenient (better grade)? Is +0.5 your rule or a project value?
6. **Non-preventive tasks**: "omitted in line with industry standards": which standard? Are overhaul and corrective tasks in or out of scope?
7. **Manual-handling threshold**: 25 kg (exchanger covers, report) or 50 kg (DT first gate)? Is either your rule?
8. **"Crane in sight with beam under structure"**: what exactly is the beam (lifting beam, spreader, temporary beam under a structure)?
9. **"Close lifting?"** in the DT crane box: what does it test, and does Y or N take the −1?
10. **Valve B grades**: several valves with only "unsafe" hoisting are graded B. Is the valve shutdown leniency meant to override the "no increase in risk" condition of B?
11. **Positive valve case** (three on-off valves with monorails, graded B): why B? Can the book use it as a good-practice example?
12. **"+" marker**: what counts as a "simple solution"? Several F+ items need structure cut or re-routing.
13. **Cable trays "9 of 10"**: may the book quote this estimate as your experience, or only as one project's finding?
14. **Quotes in your own words**: may the book quote "Undefined maintainability results in unsafe ideas" and the root-cause sentence directly, or should they be paraphrased?
15. **Project values to keep as your rules**: the 2.5 t / 5 t fleet, the 3,000 mm forklift height limit, the 25 kg cover limit, the percentage bands, and the A–F definitions. Which do you keep?
16. **Site nicknames** (mule, frog, giraffe, hydra): use them in Ch. 5 or not?

**U3 (mechanical handling study r2):**

1. Crane class basis: which load-chart configuration (counterweight, outrigger base) was behind the 450 t (condenser bundle) and 150 t (vacuum skid) classes? No chart is cited for them, and the 45.6 t bundle weight does not reproduce from the given tube data (~64–80 t before contingency). Was a different method used, or is it an error?
2. Turbine 46 t: which piece is it (upper casing?), and why are two ropes of unequal length (22 m / 18 m) plus a balancing sling used? Is the CoG eccentric?
3. Hook height over the rotor: is 3.89 m a minimum or a maximum? The casing step says "at least", the rotor step says "maximum".
4. Gearbox sling angle "maximum 15°": measured from vertical? Would you keep a sling-angle limit as your rule?
5. Which project values would you keep as your rules, if any: nylon up to 15 t per sling and steel rope above; outrigger ≥1 m from manholes and trenches; float at 50–90 cm; tag-line angle 30°; one tag line for 1–2 slings, two for 4; ±2° spreader level; 20% weight contingency; ~1.5 m hook allowance in tip height?
6. The combination rule (use the largest crane for the whole campaign): is this your rule? Do you check that the big crane can reach the light items from its set-up?
7. Monorails: was the in-situ chapter a client request, your proposal, or an outcome of the r1 review? Did the monorails get built? Can the book present it as a "late retrofit"?
8. "Shed opening", "platform storage area", "ground-level storage area", "transportation area": do you want any of these as book terms, or should they map to the existing laydown vocabulary in MEMORY.md?
9. Tribology and sediment analysis before an oil change: is this your practice and wanted in Ch. 7, or generic text?
10. Cover title "Mechanical completion procedure": a template leftover? What changed between r0 and r2 besides the in-situ chapter?

**U4 (mechanical handling study r0):**

1. USKY, OTG and LxC do not appear in this study. Which unit defines them, and should the r0 study have used them?
2. Hook allowance of 1.5 m in tip height, 15 t nylon / steel threshold, 20 % weight contingency, ±2° spreader levelling, 1 m outrigger clearance to trenches, 30° tag-line angle, one or two tag lines by sling count, 15° sling angle: which of these do you keep as your rules, and which were project or client choices?
3. Tube bundle weight (U4-073): the 45.6 t does not reproduce from the inputs in the study (D gets ~64–96 t depending on how the 19.05 mm is read). Was a different method or data sheet used? Was the 450 t crane re-checked in r2?
4. Turbine "max 46 t": which part is it (upper casing with or without fittings)? Are the turbine width and length swapped?
5. Turbine rotor: is 3.89 m above the split plane a minimum (rigging) or a maximum (roof or OEM limit)?
6. Should the book keep "shed opening" as a term, or use "roof opening" / "obstruction removal"?
7. The study gives no change proposals although it exposes design weaknesses (drilled eyelets, single crane side, vent pipes slid under supports). Was a separate observations / CP document issued for this package?
8. Equipment OEM names were left out of this register; only the crane vendor's load-chart family is kept. Do you agree, or may vendor names appear in tracked files?

**U5 (mechanical handling study r2, author's draft):**

1. Handling and transfer classes: is the A–D / 1–4 scheme your own, and should the book keep it? If so, what rule assigns the class: the handled part or the item, and by device or by weight? (Examples in U5-097 conflict.)
2. Which project values do you keep as your rules: 25 kg manual limit (and its real source, U5-095), 2 1/2 in valve cut-off, permanent appliance above 25 kg (U5-026, U5-098), 10 m crane distance, 70% nut back-off, 75° minimum sling angle, overhang = part centre-to-end distance?
3. Manhole procedure (U5-049, U5-100): what does "70% of unbolting" mean, and what is the check before the last nuts come off?
4. Fired heater stack (U5-104): are sections stood vertical, laid on a wheeled support, or both?
5. Feed gas compressor (U5-044): motor-driven or gas-turbine-driven? Does the sheet describe the right machine?
6. Sling figure (U5-020, U5-102): which geometry gives the 75°?
7. "Crankcase" in pump steps: bearing housing, or something else?
8. "Contractor Authority" in the verdict (U5-042): who holds the requirement in your usual set-up (client / company)?
9. Pumps: lift pump and motor as one unit by crane, or separate? Is there a rule (U5-081)?
10. Transfer class 2 for crane-lifted pit pumps (U5-097): slip, or intended (forklift after the crane)?
11. Locator: the short name "MHS-AD" follows the source file name. Is it acceptable in tracked files, or should the register use a neutral ID?

### U1: decision tree, review and layout annexes, observations report, change proposal: Deliverable structure

- [U1-026] (ch: 6,7) (loc: REV, DT, LAY, CP) Maintainability assessment package of an operating plant: main report (outside this unit) + Annex I non-conformity register with grades + Annex II scoring decision trees (the method) + Annex III plot-plan layout locating each finding by colour + a separate change-proposal deck. OBS is a separate shutdown observation report; the documents do not make it part of the package. — use: Ch. 6 / Ch. 7 deliverable list for a brownfield review: register + method + location map + proposals. — review: A+B, corrected by D (OBS status)
- [U1-027] (ch: 6) (loc: REV p. 1) Register columns: TAG (item or paired items) | REF (row number; M for machinery/equipment, V for valves; .1/.2 sub-rows when one item group has two findings) | ASSESSMENT (one sentence) | SC (grade) with IMP flag. Header: project and report title, grade legend top-left, summary counters top-right. — use: Ch. 6 non-conformity register template. — review: A+B, corrected by D (SC IMP reading)
- [U1-028] (ch: 6) (loc: REV p. 1) Paired items (train A / train B, identical units) share one row with both tags: one finding per design case, not per tag. — use: Ch. 6 register practice. — review: B only, confirmed
- [U1-029] (ch: 6) (loc: REV p. 1) Assessment sentence pattern: what blocks removal (structure, pipes, cable trays, roof), what must be dismantled first, what device cannot reach; sometimes a measured dimension (headroom, narrowest gap, forklift height limit). — use: Ch. 6 writing guide "obstruction + consequence + measured dimension". — review: A only, confirmed
- [U1-030] (ch: 6,9) (loc: LAY p. 1) Layout annex: grey plot plan; each finding's REF in a coloured box at the margin with a leader line to the item; colour = grade (green B, yellow C, orange D, red F); section insets at the top for elevated items. No legend on the drawing. — use: Ch. 6 figure type "maintainability heat map on the plot plan"; Ch. 9 software output. — review: A+B
- [U1-031] (ch: 6,7) (loc: CP p. 1-25) Change-proposal deck pattern: cover slide; per finding a divider "REF – item" with subtitle ("Maintainability", "Maintainability correction", once "Maintainability report"); "Actual situation" slide (red DESCRIPTION header, numbered problems, photo with numbered callouts); "Proposal – <type>" slide (green DESCRIPTION header, numbered actions, lettered procedure, marked-up photo or sketch with callouts A/B). Only the condenser findings add a "Design considerations" slide and an advantages (green) / disadvantages (red) slide. — use: Ch. 6 one-page proposal form; Ch. 7 the proposal carries the future procedure. — review: A+B, corrected by D (design-considerations and pros/cons slides are optional, present only for the condenser)
- [U1-032] (ch: 1,6) (loc: CP p. 3, 7, 12, 16, 17, 19, 22, 25) Proposal types used: provide lifting point (beam); monorail; "change pipe routing" (in fact removable curb + new flanged joint); change of coating system or material (beam); change of material (stainless hoists); access (ramp + removable handrails; bolted support; removable grating). — use: Ch. 1 / Ch. 6 catalogue of standard correction types. — review: A+B
- [U1-033] (ch: 6,7) (loc: CP p. 3, 7) Lifting proposals include the full maintenance sequence: build scaffold → fix temporary hoist on the beam → tie covers → unbolt → lower to ground → maintain → lift back → bolt → remove scaffold (west side: one cover at a time, moved sideways before lowering). — use: Ch. 7 task-list template: handling steps wrap the maintenance step; a proposal is not finished until its task list exists. — review: A+B
- [U1-034] (ch: 6) (loc: CP p. 19) Before/after grade on a proposal ("from score F to score B"); this is the only proposal in the deck that states one. — use: Ch. 6 rule: every proposal quotes before/after grade so the client can rank them. — review: A+B, corrected by D (only one proposal states it)
- [U1-035] (ch: 6) (loc: CP p. 5, 9) Pros/cons per alternative: advantages (simple solution, no modification of the equipment, simple maintenance procedure) vs disadvantages (tight space to install the hoist, periodic corrosion check of the structure, "it is a lifting operation, with all known risks", scaffold must be placed clear of the monorail travel). Residual risks are stated openly. — use: Ch. 6 proposal form needs "residual risks / new maintenance burden" fields. — review: A+B (A-064, B-035 merged)
- [U1-036] (ch: 6,7) (loc: REV → LAY → CP) Finding-to-action flow as found: assessment per item → register row (REF, grade) → plot-plan marker → change proposal for a subset → before/after grade (once). No closure or status tracking. — use: Ch. 6 / Ch. 7 observation-to-action flow diagram, with closure tracking added. — review: B only, confirmed

### U1: decision tree, review and layout annexes, observations report, change proposal: Findings and lessons

- [U1-056] (ch: 1,6,8) (loc: REV M07, M12, M08; CP p. 11) Sheds and roofs over equipment: welded and not designed to open (roof must be dismantled to lift pump or motors) vs good practice, a shed designed to open above the pump with lifting lugs on the roof panels. — use: Ch. 1 paired bad/good example; Ch. 6 checklist "is every roof over liftable equipment openable or bolted?". — review: A+B
- [U1-062] (ch: 1,6) (loc: DT p. 2, 4; REV) Obstruction removal "designed" (foreseen: removable spool, bolted panel) is scored better than merely "possible"; welded or unplanned dismantling lowers the score; cutting structure is the worst case short of F. — use: Ch. 1 rule "if it must come off, design it to come off"; Ch. 6 question. — review: A+B
- [U1-066] (ch: 1,6) (loc: CP p. 19, 22, 25) Small civil changes (ramp, removable handrail, removable grating, bolted support) can move an item from F to an acceptable grade without touching the equipment. — use: Ch. 1 takeaway; Ch. 6 cost-effective corrections. — review: B only, confirmed
- [U1-067] (ch: 1,6,7) (loc: CP p. 6) Damage on a pipe next to the cover lugs is evidence of improvised rigging during minor maintenance. — use: Ch. 6 / Ch. 7 site-walk tip: damage marks show where handling was not designed. — review: A+B

### U1: decision tree, review and layout annexes, observations report, change proposal: Gaps or weaknesses noticed

- [U1-083] (ch: 6,8) (loc: DT p. 1) The overview lists a valve tree but the annex has none; ten valve rows in REV are graded without a visible method. — use: the book needs a valve tree (author input). — review: A+B
- [U1-084] (ch: 6) (loc: DT p. 1-5) No legend: the Y/N convention, the values of markers 1-17 (rotating), 1-3 (exchanger) and 1-3 (vessel), the meaning of "++", and the mapping from numeric total to letter grade are not given. The score cannot be reproduced from the annex. — use: define each marker as a named penalty; add a legend. — review: A+B
- [U1-085] (ch: 6) (loc: DT p. 1; REV p. 1) Two grading systems run side by side, unreconciled: the tree's numeric score (5 ± increments) and the REV's time-ratio bands against TM. — use: the book states one grading scheme and how the tree feeds it. — review: A only, confirmed
- [U1-086] (ch: 6) (loc: REV p. 1) Grade bands are open-ended and inconsistent: C "150%+" overlaps D "over 200%" (C should read 150-200%). The maintainability report (outside this unit) uses other steps (125/150/175/200%). Project values. — use: one consistent table, author to set values. — review: A+B, corrected by D (wording: overlap)
- [U1-087] (ch: 6) (loc: DT p. 2-5) Unlabelled or missing exits: mobile-davit access (OTG); "Close lifting?"; "Only in shutdown?"; "Feasible way to make it better?"; exchanger grade-level branch not drawn; exchanger "Accessible for mobile davit or forklift?" Y not drawn; vessel "Accessible from scaffolding?" after flanges Y not drawn; vessel "Spool / elbow removal solution" drawn as a question with one exit; last "Obstruction dismantling requires crane?" in LxC stage 2 has no N exit; the -1 after "Close lifting?" has no return arrow; MANUAL HANDLING has no onward step. — use: when redrawing, label every exit and give every end state a next step. — review: A+B (merged list)
- [U1-088] (ch: 6) (loc: DT p. 2, R35) "Structure usable for unsafe hoisting OTG?" N → marker 12 → EVALUATE: when even unsafe hoisting is impossible the item still reaches EVALUATE, not F, unlike every other "impossible" exit. — use: correct when adapting. — review: added by D
- [U1-089] (ch: 3,6) (loc: DT p. 2, R10) "Laydown zone USKY?" N → EVALUATE without a penalty or an onward transport question, while Y → CRANE collects crane penalties. — use: define what happens to a laydown zone that is not crane-reachable. — review: added by D
- [U1-090] (ch: 6) (loc: DT p. 2) USKY appears both as a position class at "On the ground?" and as a later question "Under sky?" on the OTG branch: position (grade / elevated) and exposure (open / covered) are mixed. — use: define position classes on two axes, elevation × overhead. — review: A only, confirmed
- [U1-091] (ch: 6) (loc: DT p. 1) Score meaning unclear: the shutdown-only +0.5 rewards work invisible to production; if "++" is numeric it raises the score of an item that is bad today. — use: keep "as found" and "improvable" as two separate outputs (see U1-005). — review: A only, confirmed
- [U1-092] (ch: 6,8) (loc: DT p. 2, 4; REV M27) Manual-handling threshold: 50 kg in the trees, 25 kg implied in a REV row. Project values; author to confirm before use as his rule. — use: one threshold referenced to manual handling guidance. — review: A+B
- [U1-093] (ch: 6) (loc: REV p. 1) Grade and text disagree: valve rows described as "impossible / very risky", "very high risk", "lifting it is not possible", "designed method is incorrect" are graded B; V02 has no text; condenser covers that cannot be removed safely (M04.1) are B yet got a full proposal; a welded shed that must be dismantled is F+ in M07 but B in M12; corroded hoists (a condition failure, not a design obstruction) are graded F. — use: Ch. 6 consistency check; separate design findings from condition findings. — review: A+B
- [U1-094] (ch: 6) (loc: REV p. 1) Register housekeeping: numbering skips M21 and M23; M19 text garbled; M30 ends in a stray "A" (truncated sentence or stray letter, cannot tell). — use: register QA check. — review: A+B
- [U1-095] (ch: 6,9) (loc: LAY p. 1 vs REV p. 1) Layout colours disagree with the register: M05 red (REV B), M08 yellow (REV B), M29 yellow (REV D). M15, M16, M17, M27, M28 and all valve rows are missing from the layout. — use: generate the location map from the register (Ch. 9 argument). — review: A+B
- [U1-096] (ch: 6) (loc: REV p. 1 vs CP) REV declares 10 proposals; the deck has 6 sections (M04.1, M07, M11, M13, M06, M19). M04.1 is graded B without "+"; five flagged rows (M20, M22, M24, M25, M26) have no slides. — use: register and proposal deck cross-reference one-to-one. — review: A+B
- [U1-097] (ch: 6) (loc: CP p. 2, 10 vs REV M04.1, M07) Item identifiers differ between deliverables for the same REF: the firewater pump section and the condenser group carry different tags in CP and REV. — use: one register ID carried unchanged from finding to proposal. — review: A+B
- [U1-098] (ch: 6) (loc: CP p. 3-9) Proposal slide errors: east side has no "Actual situation" slide, and is labelled "Proposal" then "Proposal 2" with no proposal 1; west side has only "Proposal 2"; the west "Design considerations" slide repeats the description; the west procedure skips step "c"; "Lowering the pipe" should read "lowering the cover"; the con "scaffolding must be built to avoid the travel of the monorail" is ambiguously worded. — use: proposal QA checklist; fixed order actual situation → alternatives 1..n → design considerations → pros/cons → recommendation. — review: A+B
- [U1-099] (ch: 6) (loc: CP p. 12) The slide titled "change pipe routing" proposes a removable curb section and a new flanged joint, not a re-route. — use: name proposal types precisely. — review: A only, confirmed
- [U1-100] (ch: 6) (loc: CP) Proposals carry no cost, schedule or owner; only one states a before/after grade; where two alternatives exist (condenser) no recommended option is given. — use: add these fields to the book's proposal template. — review: B only, confirmed

### U1: decision tree, review and layout annexes, observations report, change proposal: Methods and logic

- [U1-001] (ch: 1,6,8) (loc: DT p. 1) Architecture of the maintainability scoring method: survey → one tree per item type (rotating, valve, exchanger, vessel/column) → shared finishing sub-trees CRANE and EVALUATE; F is a terminal fail; MANUAL HANDLING is an end state with no onward link. Settled walk-through: DT-0. — use: Ch. 6 / Ch. 1 method figure "item type → handling path → score"; Ch. 8 per-type skeleton. — review: A+B
- [U1-002] (ch: 6) (loc: DT p. 1) Score arithmetic: start at 5 = grade A; add every increment met on the path (crane -1s, evaluation +0.5 / -0.5, "++", and the numbered markers, whose values are not given). Project values; author to confirm before use as his rule. — use: Ch. 6 worked scoring table: path → increments → total → grade. — review: A+B
- [U1-003] (ch: 4,6) (loc: DT p. 1, crane sub-tree) Crane penalties: lift not in sight of the crane operator → -1; lift not "close" (by convention; exit unlabelled) → -1; then EVALUATE. Project values; author to confirm before use as his rule. — use: Ch. 4 checklist "load and landing visible to the operator; short radius"; links the preliminary lifting capacity calculation to maintainability scoring. — review: A+B, corrected by D (N exit of "Close lifting?" is inferred, not labelled)
- [U1-004] (ch: 6,7) (loc: DT p. 1, evaluation sub-tree) Four evaluation questions for every item: shutdown-only activity (+0.5, Y by convention); method safe and sound (N → -0.5); current method the best (N → -0.5); feasible improvement (Y → "++"). Project values; author to confirm before use as his rule. — use: Ch. 6 review prompts that separate "unsafe" from "suboptimal" from "improvable"; the last question is the change-proposal trigger. — review: A+B, corrected by D (Y exits of E1 and E4 are by convention)
- [U1-005] (ch: 6) (loc: DT p. 1; REV p. 1) D's reading of "++": the evaluation's last box "Is there a feasible way to make it better? → ++" most likely produces the "+" improvement flag in the REV score column (F+, C+), not a numeric increment. Evidence: ten rows carry "+" and the header counts ten proposals. — use: if confirmed, the book keeps two outputs per item: the grade (as found) and an improvement flag (proposal raised). — review: added by D
- [U1-010] (ch: 1,6,8) (loc: DT p. 2, R11-R17) "Evaluate both branch": when obstruction removal is not designed, the assessor checks both (a) dismantle the obstruction (possible? redundant pair kept? bolted? needs crane?) and (b) lift past it (possible? redundant pair kept? position USKY → crane, LxC → LxC tree). How the two results are combined is not stated. — use: Ch. 1 / Ch. 6 method "assess both: remove the obstruction or lift over it". — review: A+B, corrected by D (B-011 "keeps the better one" is an inference, removed)
- [U1-014] (ch: 6,9) (loc: DT p. 2 vs p. 3) The annex holds two versions of the rotating tree: p. 2 has the redundant-pair questions in both "evaluate both branch" legs, p. 3 has none; logic and marker numbers are otherwise the same. Which is the later version is not stated. — use: evidence of method refinement; Ch. 9 argument that the tree should be versioned data. — review: A only, confirmed (B-085 "layout only" corrected)
- [U1-019] (ch: 1,6) (loc: DT p. 2-5) F is a terminal veto independent of the numeric score: reached when dismantling or lifting is impossible, the redundant pair is compromised, a designed crane removal is not feasible, the extractor cannot be used, or there is no scaffold access. — use: Ch. 6 rule: blockers are not "low scores"; they must become change proposals. — review: A only, confirmed
- [U1-020] (ch: 6) (loc: REV p. 1, legend) Grade classes in the register: B Suboptimal = 100-150% of TM, or dismantling of directly connected structure, or unsafe; C Bad = 150%+ of TM, more disciplines than optimal, dismantling of not directly connected structure, elevated risk; D Poor = over 200% of TM, significant risks, disturbance to the surroundings; F Critical = impossible, or maintenance risk disproportional to TM. A is not in the legend (the register lists only non-conformities; the document does not say why). All bands are project values; author to confirm before use as his rule. — use: Ch. 6 grading table template; keep the criteria (time over TM, extra disciplines, degree of structure dismantling, risk, disturbance). — review: A+B
- [U1-021] (ch: 6) (loc: REV p. 1, header) Summary metrics: total NC positions (equipment count), number of proposals and share, count and share per grade. Project: 40 positions, 10 proposals (25%), B 21 (53%), C 3 (8%), D 4 (10%), F 12 (30%); checked against the 40 rows. Project values. — use: Ch. 6 report header "dashboard line". — review: A+B
- [U1-022] (ch: 6) (loc: REV p. 1, SC IMP column) "+" after the grade (F+, C+) flags rows that got an improvement proposal: ten rows (M06, M07, M11, M13, M19, M20, M22, M24, M25, M26) carry "+", matching "Proposals 10". The column is SC (grade) with an IMP sub-column for the flag, not a before/after pair. — use: Ch. 6 register convention linking each finding to its proposal. — review: A only, confirmed (B-022 "worst within class" and B-095 "before/after pair" rejected)

### U1: decision tree, review and layout annexes, observations report, change proposal: Terms

- [U1-077] (ch: 6) (loc: REV p. 1) TM = reference work time for the grade bands; not defined in REV; the maintainability report defines it as "theoretical minimum". — use: glossary; Ch. 6. — review: A+B
- [U1-078] (ch: 6) (loc: REV p. 1) NC = non-conformity; "eq" = equipment count; SC = score (grade); IMP = improvement flag ("+" = proposal issued). — use: register column definitions. — review: A+B, corrected by D (IMP)
- [U1-081] (ch: 1,6) (loc: DT p. 1-5) Tree vocabulary: "obstruction dismantling designed" vs "possible"; "structure usable for safe / unsafe hoisting"; "brought on ground"; "evaluate both branch" (assess dismantling and lifting alternatives in parallel); end states MANUAL HANDLING, CRANE, EVALUATE, F. — use: precise wording for Ch. 1 / Ch. 6 checklists; Ch. 2 / Ch. 9 classification labels. — review: A+B

### U2: maintainability report (site survey of a built plant): Deliverable structure

- [U2-028] (ch: 6,7) (loc: MR p. 2, contents) Report structure: 1 Scope and method (general; disclaimer; method and definitions with the decision tree; scoring system with amount of work, risks, disturbance of surroundings, disturbance of redundant equipment, qualitative evaluation, scores; score improvement; assumptions); 2 Non-conforming equipment (one page per finding); 3 Non-conforming valves (one page per finding); 4 Conclusions and recommendations. Annexes: decision tree, comprehensive review table, photo folders. — use: table-of-contents template for a maintainability report (Ch. 6); a life-cycle deliverable (Ch. 7). — review: A+B
- [U2-029] (ch: 6,7) (loc: MR p. 1) Revision path: IFR (issued for review) → ISS (issued) → FIN (final), three issues within about two months, at mechanical completion. — use: Ch. 7: a maintainability survey at mechanical completion is one stage in the study's life cycle, not only FEED. — review: A+B
- [U2-030] (ch: 6,7) (loc: MR p. 3, §1.1, §1.3) Purpose and method: a site survey of all productive and auxiliary equipment; every item is scored; only items below A get a report page, with photos of the item and its surroundings and a description focused on the issues that caused the lower score; "wherever possible suggest a feasible solution". — use: Ch. 6 / Ch. 7 walkdown method at mechanical completion or before handover; record everything, report the exceptions, photos as standard evidence. — review: A+B (solution clause B only, confirmed)
- [U2-031] (ch: 6,9) (loc: MR p. 10, §2) Two-layer reporting: a comprehensive annex table holds all assessed items; the body reports only non-conforming ones. — use: register plus exceptions (Ch. 6); data model hint for Ch. 9. — review: B only, confirmed
- [U2-032] (ch: 6,9) (loc: MR p. 11–47) One-page finding sheet: maintainability score (with optional "+"); finding ID (M-nn for equipment, V-nn for valves); tags involved; item description and location; THEORETICAL MINIMUM (how this item type in this position should be removed or maintained; on many pages it starts with the position class OTG / USKY / LxC); MAINTAINABILITY NON-CONFORMITY (what prevents it on site); PHOTOS (contact sheet; high-resolution photos in a folder named by the finding ID). — use: finding-sheet template for Ch. 6 ("expected versus found") and fields for the Ch. 9 software data model (ID, grade, improvement flag, tags, position class, TM, non-conformity, photos). — review: A+B (position-class detail B only, corrected by D: stated on many pages, not all)
- [U2-033] (ch: 6) (loc: MR p. 3, §1.2) Disclaimer: the assessment is qualitative; the tree is based on expertise and may miss some contexts; proposed solutions are at brainstorming stage without structural or safety studies; sketches are handmade, not to scale, for placement only. — use: Ch. 6 template wording; Traps: a proposed fix needs engineering before it becomes a change proposal. — review: A+B
- [U2-034] (ch: 1,6) (loc: MR p. 10, §2) Interpretation rule: unless explicitly stated, the item can still be maintained; a low grade means that work, people, equipment or risk are disproportionate to TM. — use: wording guidance for Ch. 6: a low grade means "disproportionate", not "impossible". — review: A+B
- [U2-035] (ch: 6,7) (loc: MR p. 48, §4) Conclusions structure: (a) overall verdict (very good, most items graded A); (b) numbered general observations: mark hoisting points; monorails not painted yellow; a third item left empty; (c) a cross-cutting recurring issue (cable trays, with its own photo folder); (d) a statement that maintenance is feasible in all cases; (e) the author's root-cause opinion (lack of information flow between disciplines). — use: Ch. 6 template for closing a review: verdict, cross-cutting lessons and systemic cause, not only the item list. Add an action register (U2-106). — review: A+B (structure corrected by D from p. 48)
- [U2-036] (ch: 6) (loc: MR p. 11–47) Grade distribution of the 36 findings: equipment (26): B 11, C 3 (one C+), D 5 (one D+), F 7 (five F+); valves (10): B 9, F+ 1. — use: worked example of a realistic finding profile at mechanical completion: most findings are B, with a short tail of D/F. — review: added by D

### U2: maintainability report (site survey of a built plant): Findings and lessons

- [U2-071] (ch: 1,6) (loc: MR p. 11, 16, 22, 30, 41, 44, 48) Cable trays and their supports are the recurring obstruction: they block forklift sides, hoist paths and grating openings. The author estimates that in 9 of 10 cases tray placement could have avoided the hindrance if the electrical team had been mindful of maintainability, and found no case where optimal placement would cost more. Ratio is the author's estimate on one project; author to confirm before use as his rule. — use: Ch. 1 rule / Traps (electrical routing is a design-for-maintenance item; matches Ch. 1 Rule 5 on cable trays); Ch. 6 review checklist line for the electrical discipline. — review: A+B (locators merged by D)
- [U2-072] (ch: 1,6,7) (loc: MR p. 48) Root cause in the author's words ("In my opinion"): lack of information flow between disciplines leads to clashes, damaged trays and damaged maintenance equipment, which compromises safety. — use: Ch. 1 "Why bother"; Ch. 6 justification for multidiscipline model reviews; Ch. 7 the study as a living, shared document; author-voice candidate. — review: A+B
- [U2-075] (ch: 1,6,8) (loc: MR p. 12–13, 21) Redundancy broken by layout: a laydown zone, or a removal order, that requires dismantling or removing the spare defeats the purpose of the spare; graded F or D. — use: Ch. 1 worked example; Ch. 6 check "remove each unit of a pair with the other running". — review: A+B (locator p. 21 confirmed by D; B's p. 41 dropped)
- [U2-077] (ch: 1,5,6) (loc: MR p. 15, 23, 27, 28, 32) Built-in lifting defects: no hook point above the lugs; monorail too short (no laydown outside a containment); beam ends short of a lug; one monorail serving two items at an angle; no secondary point for a swing-control hoist; hoists rusted beyond use. — use: Ch. 5 built-in lifting checklist: covers every lug, reaches a laydown zone clear of obstacles, one per item, vertical lift, secondary point, maintained. — review: A+B (merged by D)
- [U2-082] (ch: 6,8) (loc: MR p. 17, 21, 29, 33) Vendor packages (containers, enclosures, skids) recur as problems: openings in the wrong place, roof must come off, parts hidden behind panels, one compressor blocking the other. — use: Ch. 6 vendor document review checklist; Ch. 8 package item type. — review: B only, confirmed
- [U2-084] (ch: 6) (loc: MR p. 48) Overall verdict "very good, majority A" despite the listed F items: findings are exceptions in a mostly good plant. — use: Ch. 6 example of a balanced reporting tone. — review: B only, confirmed

### U2: maintainability report (site survey of a built plant): Gaps or weaknesses noticed

- [U2-096] (ch: 1,6) (loc: MR p. 4–5 vs p. 8) Thresholds disagree: the work scale gives A 100–125 %, B 125–150 %, C 150–175 %, D 175–200 % of TM; the overall grades give A up to 150 %, B "over TM by 100–150 %" (literally 200–250 % of TM), C 150–200 %, D over 200 %. — use: the book must give one consistent scale. — review: A+B
- [U2-097] (ch: 1,6) (loc: MR p. 4–8) No combination rule in the report: four factor scales are defined, but not how they combine into one grade (worst-of, weighted, judgement); "weightage and grading thresholds vary depending on the context". The DT annex does have a numeric rule (base 5 = A, plus or minus steps; U2-100), which the report does not explain. — use: the book should state one combination rule, decided by the author. — review: A+B (DT cross-reference added by D)
- [U2-098] (ch: 1,6) (loc: MR p. 4–7) Notation: factor scales run A, B, C, D, F (no E, not explained); §1.4 says "scores A–D" relate to cost; and "the higher the score, the more the cost" is ambiguous when A is best (means "further down the scale"). — use: notation and wording clean-up. — review: A+B (A: cost wording; B: missing E; merged by D)
- [U2-099] (ch: 1,6,7) (loc: MR p. 5, §1.4.2) Risk section mixes ideas: frequency is binary (preventive / non-preventive), then non-preventive maintainability is "omitted in line with industry standards" (no standard cited), yet shutdown and overhaul tasks (pulleys, valves) are assessed and scored "higher" (ambiguous: better or worse; context says more leniently). The frequency factor is not visible in any per-item score. — use: Ch. 6 / Ch. 7: state which task frequencies are in scope; cite a standard or drop the claim. — review: A+B (merged by D)
- [U2-100] (ch: 1,6) (loc: MR p. 7, §1.4.5 vs DT p. 1) The report says each branch only keeps or lowers the score, but the DT evaluation box adds +0.5 for shutdown-only activities. Cross-check of the DT evaluation logic (labels Y/N are not printed on the side branches; the reading below follows the flow): (1) EVALUATE. (2) Is this activity done only in shutdown? main path → +0.5; bypass → 0. (3) Is the maintenance method safe and sound? side branch (read: N) → −0.5. (4) Is the actual [method] the best way to do it? side branch (read: N) → −0.5. (5) Is there a feasible way to make it better? branch → "++" (read: Y, the "+" marker). (6) Calculate by adding the result to 5 (A). Crane box: CRANE → Lifting in sight of the crane operator? side branch (read: N) → −1 → Close lifting? side branch → −1 (meaning of "close lifting" not defined) → EVALUATE. Scores are project values; author to confirm before use as his rule. Full rotating-equipment tree: settled in the DT unit. — use: the book needs one statement of how the tree moves the score, and a mapping from numbers to letters (5 = A, then?). — review: added by D
- [U2-101] (ch: 5,6,8) (loc: MR p. 31 vs DT p. 2–3) Manual-handling threshold differs between documents: the report's exchanger-cover TM uses 25 kg for "built-in solution or hoist point"; the DT's first gate sends items of 50 kg or less to MANUAL HANDLING. Both project values; author to confirm before use as his rule. — use: the book must give one threshold (or tie it to a cited manual-handling limit). — review: added by D
- [U2-102] (ch: 6) (loc: MR p. 2–4, 10, 11–47) Numbering and cross-references: the text calls the decision tree "Annex 1" and the review table "Annex 2", while the annex files number them the other way round; the contents omit one finding (the containerised generators); one equipment ID is used for two different findings; two IDs are missing from the sequence; conveyor findings share several IDs and the body and contents disagree on which. — use: Ch. 6 / Ch. 9 register discipline: unique, continuous IDs; cross-check annex references. — review: A+B (merged by D)
- [U2-103] (ch: 6) (loc: MR p. 8 vs p. 15, 31, 38–41) Grades vs definitions: several valve pages say "unsafe hoisting is possible" or "feasible, unsafe" yet are graded B, whose definition requires "no increase in risk"; explained only by the general valve shutdown leniency. The condenser covers (p. 15, B, only methods endanger piping or insulation) are debatable. The exchanger covers (p. 31, "Unsafe", C) are consistent with C ("elevated risk"), contrary to A's reading. — use: the book's scheme should state item-type adjustments explicitly and tie "unsafe method only" to a fixed minimum grade. — review: corrected by D (A included p. 31 wrongly; B valves only)
- [U2-104] (ch: 6) (loc: MR p. 42) A valve finding describes a conforming situation (well-placed monorails, grating drop route) yet is graded B with no deviation stated. — use: every finding needs an explicit deviation; check with the author before using U2-065 as a positive example. — review: A+B
- [U2-106] (ch: 6) (loc: MR p. 48) Conclusions: observation 3 is empty; the closing line "maintenance is feasible in all cases" contradicts items graded F or called "impossible" / "unmaintainable" (blocked blowers, return pulleys, unreachable valves); no action register (owner, action, due date) and no link to change proposals. — use: Ch. 6 / Ch. 7 template: conclusions match the findings; add an action register and the change-proposal reference. — review: A+B (merged by D)
- [U2-107] (ch: 6) (loc: MR p. 3, 9, 11–47) Solutions are promised ("wherever possible suggest a feasible solution"; "+" marks) but the finding pages in the Markdown copy hold no solution text, only TM and non-conformity; solutions may sit in the sketches or photos not carried over. Several "+" sit on F items whose fix is not obviously simple (e.g. burners needing structure cut). — use: the book's finding sheet should have explicit fields "Recommended fix" and "Change proposal ref.". — review: B only, confirmed (caveat on missing images added by D)
- [U2-108] (ch: 6) (loc: MR p. 3, 7) Judgement versus repeatability: the report rests on "expert judgement supported by the decision tree", yet drops the final judgement step "to produce a repeatable score"; repeatability is not tested (one assessor). — use: Ch. 6 should state one position; suggest a two-assessor check or calibration examples. — review: A+B
- [U2-109] (ch: 1,6,7) (loc: MR p. 4–8, 11–47) TM is a time-based ideal, but no TM time is given per item; the percentages are estimates. — use: the book should show how to estimate TM (e.g. reference durations from SAP PM task lists, Ch. 7) or present the scale as qualitative. — review: A+B
- [U2-110] (ch: 2,5,6) (loc: MR p. 9 vs p. 16, 21, 43, 44, 47) The declared fleet (forklift, transpallet, mobile davit, articulated crane) omits devices the findings rely on: forklift-mounted jib, trolley, man basket, cherry picker, larger cranes. — use: Ch. 2 / Ch. 5: the declared fleet must list every aid the scoring assumes. — review: added by D

### U2: maintainability report (site survey of a built plant): Item-type practice

- [U2-046] (ch: 6,8) (loc: MR p. 17) Containerised pump package with a single opening on one side: that side must stay accessible for motor, pump and valve removal. Found: the removable roof must come off and the whole package go to the workshop. Grade B. — use: Ch. 8 package item type; Ch. 6 vendor package review: check the opening against the access side. — review: A+B
- [U2-049] (ch: 1,6,8) (loc: MR p. 21) Nitrogen generation package with redundant compressors: TM = roof openings above every item needing maintenance, so either compressor can be removed separately with a forklift jib. Found: casing openings badly placed; one compressor can come out only after the other (redundancy broken); a side opening exists but faces a side no forklift can reach. Grade D. — use: Ch. 8 redundant pair inside a package; Ch. 6 vendor package review. — review: A+B
- [U2-064] (ch: 6,8) (loc: MR p. 38–41, 46) Valve findings on structures and racks: bracing removes any safe hoist point above and blocks lifting from below; no dedicated hoisting points; understructure keeps transport devices away; only angled hoisting; a valve must be lifted over a cable-tray support; piping must be dismantled first; unsafe hoisting from points on two levels or off-platform lifting after removing railing; PSVs cannot be dismantled safely from grade and are obstructed from safe lifting points. All graded B (valve shutdown leniency, U2-025). — use: Ch. 6 valve checklist: hoist point above every valve over the manual-handling limit, a path below, transfer to a trolley, route to USKY. — review: A+B
- [U2-066] (ch: 5,6,8) (loc: MR p. 43) Small control valves, USKY in principle, unreachable by any safe means for disassembly: neither a man basket nor a cherry picker can reach. Unmaintainable. Grade F+. — use: Ch. 6: check access for disassembly, not only for lifting; Ch. 5 MEWP / man-basket reach limits. — review: A+B

### U2: maintainability report (site survey of a built plant): Methods and logic

- [U2-001] (ch: 1,6) (loc: MR p. 3–4, §1.1, §1.2, §1.3.1) The decision tree is a guide, a "mental framework" for expert judgement, not an algorithm. It walks the maintenance engineer through the criteria, names the faulty items and gives the critical points for the final score. The tree was developed "to facilitate and standardize the scoring". — use: Ch. 6 method statement on how a scoring tree supports judgement without replacing it. — review: A+B
- [U2-002] (ch: 1,6) (loc: MR p. 7, §1.4.5) Qualitative evaluation: the report says each branch of the tree either leaves the entering score unchanged or lowers it. The method ends with an overall expert impression ("can the maintenance be carried out safely and proportionately?"). That step was deliberately left out of this report to keep the score repeatable. — use: Ch. 6 method note on the trade-off between repeatability and judgement; Traps (a subjective override undoes the scale). See U2-100: the DT annex also has a +0.5 step, so "only lowers" is not exact. — review: A+B (A merged this item with U2-001, B split it; locator corrected to p. 7 by D)
- [U2-003] (ch: 1,6,8) (loc: MR p. 4, §1.3.1) The tree differs by major object type: vessels, heat exchangers, rotating equipment and valves. For vessels and exchangers the key question is access for in-situ maintenance (no LTS/STL assessed), except removable tube bundles. For pumps, their motors and valves the assessment centres on removal and carrying to the workshop. — use: Ch. 8 split of item types into "maintained in place" and "removed to the workshop"; Ch. 6 points reviewers to the right question per type. — review: A+B
- [U2-004] (ch: 1,6,7) (loc: MR p. 3, §1.3) Seven phases of every maintenance activity: (1) Preparation: scaffolding, hoist placement, insulation removal; (2) Disassembly: isolation from the production environment (electrical and instrument disconnection, pipe disconnection, blinding, manhole opening, cover removal); (3) LTS: lifting, transportation, storage; (4) Maintenance: the core task; (5) STL: storage, transportation, lifting (the return trip); (6) Reassembly: reconnection to the production environment; (7) Post-maintenance: painting, insulation, scaffold removal, housekeeping. The study covers only disassembly/reassembly and LTS/STL. — use: core framework for Ch. 1 ("every removal is two jobs": LTS out, STL back), the scope statement of a review in Ch. 6, and the phase skeleton of a shutdown handling procedure or task list in Ch. 7; figure candidate. — review: A+B
- [U2-006] (ch: 1,6) (loc: MR p. 4, §1.4) Four maintainability factors: amount of work, risk, disturbance of surroundings, disturbance of redundant equipment. The report links the grades to maintenance cost (worse grade, higher cost). The cost proportions depend on crane availability, labour cost and scaffolding cost (owned or rented; if owned, the amortisation rate). — use: Ch. 1 "Why bother" (grade = cost, with a site-dependent mapping); Ch. 6 scoring template with four factor columns. — review: A+B
- [U2-007] (ch: 1,2,6,8) (loc: MR p. 4, §1.4) Redundant equipment is assessed more strictly, because its maintenance is assumed to happen while its pair runs. Each unit of a pair must be removable separately without disturbing the function of the other. — use: Ch. 1 rule ("the spare stays running"); Ch. 2 lifting matrix column "each unit of a pair removable independently Y/N" (B's proposal); Ch. 6 checklist item; Ch. 8 pump and compressor pairs. — review: A+B
- [U2-008] (ch: 1,6) (loc: MR p. 4, §1.4.1) Theoretical minimum [TM]: the reference for every item. TM assumes an item that can be dismantled without affecting its surroundings (no dismantling of obstacles "unless designed" [SDD]), with the lowest-risk disassembly method and, where applicable, the lowest-risk LTS the location permits, in the time a skilled professional team would need. It considers elevation, placement and item type, but not the local design under review. — use: central concept for Ch. 1 and Ch. 6: score the as-built or as-designed case against the ideal for that item type in that position; basis for a worked example. — review: A+B
- [U2-009] (ch: 1,6) (loc: MR p. 4–5, §1.4.1) Amount-of-work scale as % of TM: A 100–125 % (quick and easy); B 125–150 % (moderate effort, reasonable timeframe); C 150–175 % (significant, time-consuming or complex); D 175–200 % (labour-intensive, may need special skills or equipment); F excessive, excessively difficult or practically impossible. Project values; author to confirm before use as his rule. — use: table template for the work factor in a Ch. 6 scoring sheet (after fixing U2-096). — review: A+B
- [U2-010] (ch: 1,6,7) (loc: MR p. 5, §1.4.2) Risk = consequence × probability; in maintenance, frequency stands in for probability. Frequency is treated as binary: activities in preventive maintenance versus activities outside it (overhaul, corrective). The report then states that non-preventive maintainability is omitted "in line with industry standards" (no standard cited; see U2-099). — use: simple risk logic for handling tasks; link to SAP PM task-list frequency in Ch. 7. — review: A+B (A put the omission in the method, B flagged it as a contradiction; D keeps both: method here, gap in U2-099)
- [U2-012] (ch: 1,4,5,6) (loc: MR p. 5, §1.4.2) Consequence has two components: safety and lifting risk. — use: structure of the risk factor in the Ch. 6 scoring sheet. — review: A+B (locator corrected to p. 5 by D; A had p. 6)
- [U2-017] (ch: 1,6) (loc: MR p. 6, §1.4.2) Safety scale A–F: A low risk in lifting activities, minimal potential for accidents or hazards; B moderate, precautions necessary but manageable; C significant, careful planning and strict safety protocols; D high, specialised training and stringent measures; F extremely high or life-threatening, unsafe or practically impossible. — use: safety column of the Ch. 6 scoring sheet. — review: A+B (wording merged by D)
- [U2-018] (ch: 1,6) (loc: MR p. 6–7, §1.4.3) Disturbance-of-surroundings scale A–F: A minimal or none, surroundings unaffected; B minor, easily managed or mitigated; C moderate, affects nearby structures, needs coordination; D significant, affects structures and introduces risks to other equipment, may cause disruptions; F severe disturbance or damage to the surroundings. — use: scoring-sheet column. — review: A+B (wording merged by D)
- [U2-019] (ch: 1,6,8) (loc: MR p. 7, §1.4.4) Disturbance-of-redundant-equipment scale A–F (where a spare exists): A no impact; B minimal or negligible, easily managed; C some impact, temporary bypass or alternative arrangement needed; D significant, short shutdown of the redundant unit; F complex procedures, long shutdown or repairs. — use: scoring-sheet column; direct test of a redundant pair's layout (Ch. 8 pumps, compressors, blowers). — review: A+B
- [U2-020] (ch: 1,6) (loc: MR p. 7–9, §1.4.6) Overall grade A–F, "similar to school scores": A optimal: all variables (work, risk, surroundings) close to TM, up to 150 % of TM, low lifting risk, minimal or no disturbance, no impact on the spare. B suboptimal: work "over the theoretical minimum by 100–150 %", or extra requirements such as dismantling not directly connected to the item or lost disassembly time, but no increase in risk. C bad: more disciplines than optimal, dismantling of piping or structures not directly needed for disassembly, or disassembly time 150–200 % of TM; elevated risk; may need a temporary bypass. D poor: work over 200 % of TM, elevated risk, significant disturbance, possibly a short shutdown of the spare. F critical: impossible, or risk disproportionate to TM; extremely high or life-threatening risk; severe disturbance or damage; complex procedures, long shutdowns or repairs affecting the spare. The report says the weighting and thresholds "vary depending on the context". Project values; author to confirm before use as his rule. — use: grade-definition table for Ch. 6; Ch. 1 "Where we end up" could show the A–F scale. — review: A+B (F definition completed from p. 8–9 by D)
- [U2-021] (ch: 1,6) (loc: MR p. 8, §1.4.6) Qualitative downgrade triggers that need no time estimate: B = extra dismantling not directly connected to the item, or lost disassembly time, with no risk increase; C = more disciplines than optimal (e.g. a pump job that pulls in an electrician to disconnect the motor), or dismantling piping or structures not needed for disassembly. — use: test questions for a Ch. 6 review checklist ("does the job pull in another discipline?", "does it remove something unrelated to the item?"). — review: A+B
- [U2-022] (ch: 6,7) (loc: MR p. 9, §1.5) Score-improvement marker: a "+" after the grade (F+, D+, C+) flags items where a simple solution would raise the grade. In this report the marker sits on six F items, one D and one C. — use: Ch. 6 finding-register convention that separates quick fixes from accept-or-redesign; feeds change proposals (Ch. 7 life cycle). — review: A+B (count added by D)
- [U2-023] (ch: 1,6) (loc: MR p. 9, §1.6) Assumption 1: TM is based on maintenance experience and assumes teams that include trained professionals in every needed discipline. — use: assumptions block in a Ch. 6 report template. — review: A+B
- [U2-025] (ch: 4,6,7,8) (loc: MR p. 37, §3) Valve rule: valve maintenance is usually lower priority and done in shutdowns, so needing a crane does not lower a valve's score. — use: Ch. 8 valve item type; Ch. 7 shutdown logic; consistent with U2-011. — review: A+B (Ch. 8 tag added by D)
- [U2-026] (ch: 1,5,6) (loc: MR p. 16) Explicit fallback method: when the designed or ideal method is blocked, take "the next less risky lifting tool" (here a forklift-mounted jib reaching over cable trays). — use: Ch. 6 / Ch. 5 method: step down the lifting-risk list one rung at a time; the grade loss shows the cost of each rung. — review: B only, confirmed (generalised by D from B's item)
- [U2-027] (ch: 6,8) (loc: MR p. 20) Reuse a proven solution across similar items: the report proposes giving a diesel fire pump the same forklift access as the neighbouring electric fire pumps. — use: Ch. 6 review practice: compare like items in the same plant and harmonise to the best solution. — review: added by D

### U2: maintainability report (site survey of a built plant): Terms

- [U2-088] (ch: 1,6) (loc: MR p. 4) TM = Theoretical Minimum (U2-008). — use: glossary. — review: A+B
- [U2-089] (ch: 1,6) (loc: MR p. 4) SDD: appears once in brackets after "dismantling obstacles unless designed"; not expanded. Possible readings: "designed for dismantling" (A, B), and that designed-for-removal spools or structures count as part of the ideal (B's inference). [CHECK with the author.] — use: glossary only once the author defines it. — review: A+B (B's principle marked CHECK by D)
- [U2-091] (ch: 6) (loc: MR p. 9) "+" suffix on a grade = a simple solution exists to improve it. — use: register notation. — review: A+B
- [U2-092] (ch: 6) (loc: MR p. 2, 10, 11 ff.) "Non-conforming equipment / valves", "maintainability non-conformity": an item graded below A. — use: Ch. 6 terminology for findings. — review: A only, confirmed
- [U2-094] (ch: 6,9) (loc: MR p. 10–47) Finding IDs M-nn (equipment) and V-nn (valves); photo folders named by finding ID. — use: numbering convention for review findings (Ch. 6) and software (Ch. 9). — review: A+B

### U3: mechanical handling study r2: Findings and lessons

- [U3-059] (ch: 1, 6, 4) (loc: MHS-PDF pp. 22–23, 32, 40–41, 47–48, 60) "Shed opening" comes before every crane lift in the package: central span and bracings for the turbine and the gearbox; southern spans and bracings for the generator; northern span for the vacuum group and the gland condenser. — use: Ch. 1 worked example of a weather shelter that blocks under-sky access; Ch. 6 review point: design removable spans or hatches on the lift lines, or built-in lifting. — review: A+B
- [U3-060] (ch: 1, 5, 6) (loc: MHS-PDF pp. 25, 32, 48–49, 52, 56, 60–61, 65, 82) Scaffolding is needed for almost every item (2.5, 3, 3.5, 4.5 and 6 m; project values) just to reach flanges, supports and breathers before the lift. It is built again for reinstatement. — use: Ch. 5 scaffolding scope per item; Ch. 1 / Ch. 6 finding: scaffold needed for every routine removal points to a missing platform or a badly placed flange. — review: A+B
- [U3-061] (ch: 1, 6, 8) (loc: MHS-PDF pp. 23–27, 32–36, 41–43, 48–51, 60–64) Obstruction dismantling dominates. Piping (oil, steam, bleed, vent, water), insulation, coupling guards and breather pipes must be removed and blinded before the main item can be lifted. — use: Ch. 1 / Ch. 6 review point: count the pieces that must come off per item ("every removal is two jobs"). — review: A only, confirmed
- [U3-062] (ch: 1, 6) (loc: MHS-PDF pp. 50–51) Pipe supports block lift paths. Vent pipes must slide horizontally under the next support before they can be lifted. — use: Ch. 6 review question: does every removable spool have a clear vertical lift path? — review: B only, confirmed
- [U3-063] (ch: 1, 3, 6) (loc: MHS-PDF p. 14) Only one side of the package could take a crane: pavement capacity ruled out three sides and a tall structure the fourth. — use: Ch. 3 / Ch. 6 finding: a rated crane pad must be planned at layout stage, or the crane options shrink to one; Ch. 1 loopback. — review: A+B
- [U3-065] (ch: 6, 1, 8) (loc: MHS-PDF p. 81) Taking out roof spans can make the remaining structure bend. Remove only the spans required; if all spans come off, refit the central and end spans after the lift. — use: Ch. 6 review question on structural stability in the dismantled state; Ch. 1 trap. — review: A+B
- [U3-066] (ch: 1, 6, 8) (loc: MHS-PDF pp. 10, 36, 43, 64, 68, 82) A general rule (p. 10) says to use only the lifting points provided. The gearbox (lugs), generator (dedicated holes), gland condenser (lugs) and pump baseplate (lugs) have them; the enclosure panels do not, and the workaround is drilling and fitting eyelets on site. — use: Ch. 1 / Ch. 6 review item: every removable item, panels included, needs designed lifting points. — review: corrected by D
- [U3-068] (ch: 3, 6) (loc: MHS-PDF pp. 66–67, 72–73) Forklift travel paths, including a defined entrance under a platform, are part of the handling method for low items. — use: Ch. 3: routes and under-platform clearances for wheeled equipment; Ch. 6 review item. — review: A+B

### U3: mechanical handling study r2: Gaps or weaknesses noticed

- [U3-090] (ch: 1, 2, 6) (loc: MHS-PDF whole) No lifting matrix, item classification, decision tree or maintainability score. Apart from the monorails, the handling problems (roof over machines, panels without lugs, scaffold-dependent flanges, a single crane side, long radius) are handled as procedure steps, not raised as findings or change proposals. — use: Ch. 1 / Ch. 6 contrast: the same work done at FEED would produce design changes instead of dismantling steps; link the handling study to the maintainability review and change proposals. — review: A+B

### U3: mechanical handling study r2: Item-type practice

- [U3-053] (ch: 8, 5, 6) (loc: MHS-PDF pp. 54–57) Surface condenser tube bundle (shell stays). Build a 6 m scaffold at the front; drain; lift a bundle extractor into place and bolt it to the condenser; pull the bundle with a motorised winch fixed at the extractor end; unbolt and lift the extractor away; lift the bundle clear of the platform onto a truck. Reinsertion is the reverse, with the winch at the opposite end. The 50 t horizontal winch capacity (project value) appears only in the annex (p. 92). — use: Ch. 8 exchanger/condenser entry; Ch. 5 extractor and winch; Ch. 6 review of pulling space, extractor attachment and crane access to the pulled bundle. — review: A+B

### U3: mechanical handling study r2: Methods and logic

- [U3-008] (ch: 3, 4, 6) (loc: MHS-PDF p. 14) Criteria used to pick the crane pad. Avoid the side with a tall structure (~19.5 m high with a tank on top), which would add complexity and probably need dismantling. Prefer a position that lets the operator make "continuous and circular movements" to the storage and transport areas. Reject sides where pavement capacity is insufficient (three of four sides here). — use: Ch. 4 crane-pad checklist (obstructions in the slew path, slewing to laydown and road, pavement bearing); Ch. 6 model review question "is there a rated crane pad with slewing access to laydown and road?" — review: A+B
- [U3-026] (ch: 1, 5, 6) (loc: MHS-PDF p. 84) In-situ maintenance option: three overhead monorails are proposed. They let covers, bearings, the coupling spacer, a trip valve actuator, the turning gear and spools be handled without significant crane involvement and without removing the shed roof. They also speed up disassembly when a full removal with a large crane is needed. — use: Ch. 1 worked design-for-maintenance example (built-in aid in place of repeated roof removal and large-crane mobilisation); Ch. 6 model review item. — review: A+B

### U4: mechanical handling study r0: Findings and lessons

- [U4-051] (ch: 1, 6, 4) (loc: MHS-R0 §5.2.3, §5.3.4, §5.4.4, §5.5.3, §5.7.3) Every crane lift under the shelter first needs part of the roof opened; the roof had removable spans, which made the study possible, but each lift still adds panels, purlins, bracings and beams handled by MEWP and crane. The roof is the dominant obstruction-dismantling task. — use: Ch. 1 example of a building over rotating equipment that turns every lift into structural work (under-sky access); Ch. 6 review question "is the roof section above each heavy item designed as removable?"; Ch. 4 add the dismantling lifts to the crane scope. — review: A+B
- [U4-053] (ch: 1, 6) (loc: MHS-R0 §3.1 Rigging; §5.3.3, §5.4.6, §5.5.4, §5.7.4, §5.8.3, §5.2.6) Designed lifting points are used wherever they exist (gearbox lug rings, generator lifting holes, skid lugs, gland condenser lugs, baseplate lugs, rotor container lugs) under the rule "use only the specific lifting points indicated"; contrast with the enclosure panels (U4-052). — use: Ch. 1 / Ch. 6 check "every removable item has rated lifting points". — review: B only, confirmed
- [U4-061] (ch: 1, 6) (loc: MHS-R0 whole document) The study works around the existing design (roof opening, scaffolds, drilled eyelets, long-radius lifts, pipes slid under supports) but gives no design recommendations, observations or change proposals; the findings stay implicit. — use: Ch. 1 / Ch. 6 / Ch. 7 contrast: even a handling study for an operating plant should feed findings back as observations and change proposals (the design-for-maintenance loopback; the change-proposal practice is in the CP unit). — review: A+B

### U4: mechanical handling study r0: Methods and logic

- [U4-007] (ch: 3, 1, 6) (loc: MHS-R0 §4.2 Storage areas, TOC p. 15) Two segregated storage areas by handling mode: a platform-level area for items lifted and carried manually (chosen because free of piping and easily accessible) and a ground-level area for crane-lifted items (chosen because next to the crane, no motorised traffic through it, free of piping and cables). — use: Ch. 3 laydown selection criteria and split-laydown worked example (manual vs crane items, platform vs grade); Ch. 1 / Ch. 6 loopback: reserve these zones in the layout at the 30/60 % model reviews. — review: A+B
- [U4-011] (ch: 4, 6) (loc: MHS-R0 §3.1 Lifting procedure: Crane positioning and lifting) Crane set-up checklist: check the crane site for underground cables and pipes; mark the operating area with signs; outriggers fully extended and at least 1 m from manholes and trenches (project value; author to confirm before use as his rule); communication system between operator and riggers; do not exceed SWL; no operation in high wind or rain; barricade the slew radius; only one rigger signals. — use: Ch. 4 "On site" checklist (cite LOLER / ASME B30 / site rules for the generic lines; keep plant-specific points); Ch. 6 model review item: outrigger footprint clear of trenches and manholes. — review: A+B
- [U4-015] (ch: 4, 6) (loc: MHS-R0 §5.2.4, §5.4.5, §5.4.6) Required hook height stated per lift relative to a reference plane, from the rigging geometry: at least 3.89 m above the casing split plane (turbine upper casing); at least 2.3 m above the highest surface (generator water cooler); at least 4.9 m above the base plate (generator). Project values; author to confirm before use as his rule. — use: Ch. 4 lift-record field "minimum hook height above reference" (item height + rigging height + clearance) so the crane check includes it; Ch. 6 headroom check under roof and crane. — review: A+B (values verified)

### U5: mechanical handling study r2, author's draft: Deliverable structure

- [U5-035] (ch: 6,9) (loc: MHS-AD §2.1, TOC p. 7–18) Input document set: process basis of design, asset register, 3D model, general equipment layout key plan, mechanical data sheets (columns, drums, exchangers, filters, air coolers), engineering data books, vendor transportation arrangement drawing, fan data sheets, pump data sheets with seal data and pump GAs / outline drawings, motor data sheets, P&IDs, package P&IDs and GAs (compressors, dryers, nitrogen), lube oil system data sheet, turbogroup GA, electrical single line diagrams and switchgear / UPS data sheets, firefighting data sheets. — use: input-document checklist for Ch. 6 (what you need before a review) and the data model in Ch. 9. — review: A+B (A's fuller list kept; locator §2.1)
- [U5-040] (ch: 6) (loc: MHS-AD §5 intro, Figure 5-1, TOC p. 27) One common mark-up legend applies to all item studies (legend is an image, not in the text). — use: Ch. 6 should require one fixed text legend for all captures; ask the author for the legend content. — review: A+B
- [U5-042] (ch: 2,6) (loc: MHS-AD §5.3.17 Conclusions, TOC p. 131) Item verdict format: a statement that the contractor's proposed solution meets the requirements, plus a one-sentence route summary (components lifted by the monorails, laid down on the marked laydown areas, carried on by manual or motorised devices to an open-sky location). Only this sheet has a verdict. The source names the requirement holder as "Contractor Authority" (likely a slip for the company / client). — use: Ch. 6 review verdict per item (pass statement against a named requirement). — review: corrected by D (A read "company's requirements"; source says "Contractor Authority")

### U5: mechanical handling study r2, author's draft: Findings and lessons

- [U5-077] (ch: 4,6) (loc: MHS-AD §5.6.1 to §5.6.3) Walkway parapets / handrails can obstruct crane movement over vessel tops. — use: Ch. 6 model-review check item. — review: A+B
- [U5-085] (ch: 1,6) (loc: MHS-AD §5.1.1) Roof hatches in a pump shed, placed over the lift line, let the crane reach the pump through the roof. — use: Ch. 1 / Ch. 6 example of a building feature designed for handling. — review: A only, confirmed

### U5: mechanical handling study r2, author's draft: Gaps or weaknesses noticed

- [U5-101] (ch: 6,8) (loc: MHS-AD §3.1.1) Skids shown as black boxes in the 3D model are excluded rather than chased for vendor handling data, which leaves package internals unassessed. — use: Ch. 6 / Ch. 8 trap: require vendor handling data for skids. — review: A only, confirmed
- [U5-106] (ch: 2,6) (loc: MHS-AD §5 Table 5-1, Figure 5-1) Plant area table skips row 11 and repeats the compressor shelter row; the mark-up legend is an image only. — use: minor; the book's legend should be text. — review: B only, confirmed

### U5: mechanical handling study r2, author's draft: Methods and logic

- [U5-001] (ch: 2,6) (loc: MHS-AD §3 Methodology, TOC p. 19) "Handling Strategy Selection" (HSS) runs in four steps: (1) select equipment against the criteria of §3.1; (2) analyse the 3D model for the right maintenance, access and handling approach; (3) define maintenance access and approach (main maintenance steps); (4) print and mark up 3D model captures to show the most critical maintenance steps. — use: method box for Ch. 2 (how the matrix is built) and the backbone of Ch. 6 "How we get there" (the model is the working medium, mark-ups are the output). — review: A+B
- [U5-004] (ch: 2,6,8) (loc: MHS-AD §3.1.1 Main Exclusions, TOC p. 20) Exclusion filter before the matrix: (1) outside the battery limits (existing equipment); (2) not in the 3D model or shown only as a black-box footprint (skids); (3) composite electrical items maintained on hand-portable parts (UPS, electrical and instrument cabinets, monitoring panels); (4) items replaced by design (non-regenerative filters, oil filters, UPS batteries); (5) all items under 25 kg whatever their type; (6) all valves under 2 1/2 in, judged hand-portable by weight. 25 kg and 2 1/2 in are project values; author to confirm before use as his rule. — use: Ch. 2 exclusion table ("what does not go in the matrix, and why"); the valve size cut-off is a candidate Ch. 8 rule [CHECK with author]; the black-box skid exclusion is a Ch. 6 / Ch. 8 trap (see U5-101). — review: A+B
- [U5-019] (ch: 5,6,8) (loc: MHS-AD §5.3.17, TOC p. 131) Monorail adequacy check for horizontal pump-and-motor sets (8 points): (1) clearance between the equipment's highest points and the monorail allows a safe lift of motor and pump, and for the rear (rotor) hoists; (2) sling angle stays 75° to horizontal "given the distance of the lifting eyes", allowing a 2200 mm lift with no special rigging; (3) the pump (1300 mm high) can be lifted over the motor's highest point; (4) monorail centred on pump and motor; (5) monorail long enough to reach past the lifting points; (6) overhang over the laydown area at least the largest part's centre-to-end distance (motor needs 900 mm, monorail gives 1200 mm; rotors need 900 mm, hoists give 1800 mm); (7) cover laydown space meets the pump vendor's minimum disassembly space (3190 mm); (8) the transit way takes manual or motorised transport to the nearest under-sky point. All figures project values; author to confirm before use as his rule. — use: ready monorail model-review checklist (Ch. 6) and Ch. 5 method for any fixed lifting beam; strong worked example. — review: A+B (A's A-017/019/020/079 and B-022 merged; 8 points per source)
- [U5-021] (ch: 3,6) (loc: MHS-AD §5.3.17, Figures 5-16 and 5-17, TOC p. 131) Movement mark-up convention: lifting in dark blue, transport path in light blue ending at an oval for the nearest "under sky" position; laydown areas numbered to match their monorail (compressor sheet: monorails 2, 3, 4 with laydown areas 2, 3, 4; overhead crane 1). — use: figure convention for transport-route mark-ups (Ch. 3, Ch. 6). — review: A+B (merged)
- [U5-022] (ch: 6) (loc: MHS-AD §5.2.1 oil coolers, TOC p. 33) Sequence colour coding: disconnected pipe lifted and laid down (green), then heat exchanger (blue), then fans and motor. — use: Ch. 6 convention for showing removal order on captures. — review: A+B


## Real project review documents: register form and checklist form (RES, 2026-12-08)

Evidence: [A] author's practice. Read from real project documents that the author supplied (one 60 % model review checklist in two revisions, and model review comment registers at 30 % and 60 % of one offshore project). **Not citable.** Described by kind only; no client wording, check or comment numbers, project codes or names. Use: background for Table 6.1 (findings list) and Ch. 9 T9; EIC decides any change to the drafts.

**Comment register: columns.** One row per comment, with:
- item tag; unit or area; line or item number; document number;
- the comment, with a snapshot of the model at the comment;
- who raised it (client or contractor);
- the reply, with a snapshot of the model at the close-out;
- status;
- owner discipline;
- date raised and due date;
- contractor sign-off (person, date) and client sign-off (person, date);
- forecast and actual closing date;
- criticality: High, Middle or Low (60 % register).

**Observations.**
- **Both parties sign.** A comment closes only when the contractor and the client have both signed it. This matches the author's ruling that the client's and the EPC's maintenance engineering settle mechanical handling at the reviews.
- **Shared owners.** Owner disciplines are often shared, e.g. piping and handling, or outfitting and handling. Handling-only comments were about one in seven of the 60 % register; more were shared.
- **Typical comments.** One comment is written once and stated to apply to every similar location (all tanks of a kind, all valves of a size).
- **History in the cell.** Updates are typed into the comment and reply cells with a date in front, so one cell holds the whole history.
- **Reissued registers.** The register is reissued between stages with changed statuses; the pending count fell between two issues of the 30 % register. The 60 % checklist asks that the 30 % findings are closed or tracked before the 60 % review goes on.
- **Vendor dependence.** Many comments wait for vendor data: status "vendor" or "later phase", requests to a supplier for its list of removable components with weights, a valve weight taken from a vendor drawing, and bundle sizes and weights listed for several vendor and type options still in bidding.
- **File size.** With the snapshots embedded, each register is 80–145 MB.

**Typical handling findings (paraphrased, by kind).**
- A monorail or A-frame clashing with pipes, light fittings, a false ceiling or a handrail.
- Beam clamps or padeyes in place of a monorail where the headroom is too low.
- A monorail extended to cover an elbow.
- The turning radius of a pallet truck, and whether a ramp is needed.
- A transformer through a hatch: castors, coils handled one by one, hatch width.
- A whole pump lifted with several padeyes or a curved monorail.
- A request to the vendor for removable components, weights and access needs.

**Checklist form.** Each check has a code, an object type, the review phase, an operability or maintainability flag and an applicability (onshore, offshore or both). The checks are grouped by object type. Several checks ask that "handling volumes" are modelled according to the handling strategy. The checklist's general manual handling check uses a two-person band with an upper limit of 50 kg. That is client practice: the author's band W2 ends at 40 kg, and no text adopts 50 kg (EIC, 2026-12-08).
