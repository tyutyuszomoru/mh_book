<!-- p:c001 -->
# CMMS task list

<!-- card: cmms-task-list -->
<!-- p:c002 -->
**Group:** Method and study · **Home:** Ch. 7 · **In drafts:** Ch. 2, Ch. 4, Ch. 7, Ch. 8, Ch. 9, Ch. 10 · **mh:** I4 · **Aliases:** `\bCMMS\b`, `task lists?`, `SAP PM`, `work orders?`

<!-- p:c021 -->
## Reader card

<!-- p:c020 -->
**CMMS task list** — the ordered sequence of operations for one maintenance job, held in the computerised maintenance management system (CMMS).

<!-- p:c022 -->
- The task list is where the mechanical handling study reaches routine maintenance. Each [handling work instruction](handling-work-instruction.md) is linked to its task list, so that it arrives with the work order. An instruction not linked to the task list never reaches the job.

<!-- p:c023 -->
- Routine maintenance runs through the CMMS; shutdowns do not. Shutdowns are projects and receive shutdown handling procedures as input documents.

<!-- p:c024 -->
- The link is kept current in both directions: when a task list changes, the instruction is checked, and when the instruction changes, the task list is checked.

<!-- p:c025 -->
- Every permanent lifting device is itself a maintenance item, and its periodic thorough examination is a task in the CMMS.

<!-- p:c026 -->
**Basis (for review; removed before publication):** Def.: Ch. 9 §9.4 p052 (draft text, narrowed to the CMMS; the draft also counts task lists in other tools and on shutdown job cards). 1: MEMORY.md Terminology, Handling work instruction (author); Ch. 7 brief, point 5 and Traps (author / agreed brief). 2: MEMORY.md decision log 2026-12-07 Routine maintenance vs shutdowns (author). 3: Ch. 7 §7.5.8 p118 (draft). 4: Ch. 7 §7.5.8 p206 (draft). `[DRAFT for author approval, Claude 2026-12-07]`

<!-- auto:see -->
<!-- p:G-see -->
**In the book:** Ch. 2 §2.3.3 Step 3: Frequency Bands, Dimension 2 · Ch. 4 §4.3.8 Step 8: Parallel Activities and the Crane Fleet · Ch. 7 §7.2 The Life Cycle of the Study · Ch. 7 §7.4.5 Step 8: Link the Instructions to the CMMS · Ch. 9 §9.3.6 Step 8: From the Study to the Task List (T11)
<!-- /auto:see -->

<!-- p:c003 -->
## Definition

<!-- p:c004 -->
`[ASK: the author's working definition of “CMMS task list”]` Candidate published definitions, if any, are listed below.

<!-- auto:definitions -->
<!-- p:G-definitions -->
_No published definition from RES yet._
<!-- /auto:definitions -->

<!-- p:c005 -->
## What the author has said

<!-- p:c006 -->
Verbatim lines from the record of the author's decisions (MEMORY.md, the briefs, the “Author decisions” in the chapters' notes) and from his review notes, each with its source. Copied as written, never reworded; unsettled lines are labelled; process notes about the workers are left out. The drafts are under “In the chapters”.

<!-- auto:author -->
<!-- p:A-167bba34 -->
- “| Handling work instruction | Per main/critical item, issued with the maintenance activity, linked to the CMMS task list. |” — `MEMORY.md:57`

<!-- p:A-e08283e5 -->
- “| Shutdown handling procedure | Handling procedure for shutdown/turnaround work. Shutdowns are projects, not run from the CMMS; the procedure is an input document to the shutdown project (author, 2026-12-07). |” — `MEMORY.md:58`

<!-- p:A-11d64a9a -->
- “Are job card keys the same as SAP PM task list keys?” — `MEMORY.md:155`

<!-- p:A-df8f7ff4 -->
- “2026-12-07 — **Routine maintenance vs shutdowns in the handling study (author).** The study differentiates routine maintenance from shutdowns/turnarounds: shutdowns are the single largest maintenance events, a different type of maintenance, and are run as projects, not from the CMMS.” — `MEMORY.md:166`

<!-- p:A-b91811e4 -->
- “2026-12-07 — **Ch. 9 task lists (author, given to RES):** the task list concept (CMMS task lists, other tools, shutdown job cards) must stand out in Ch. 9; job cards are described as a function of the recommended tool (superseded "planned, not built" by the author's rule of the same day: everything in the spec is handled as done).” — `MEMORY.md:207`

<!-- p:A-0b6f3bfd -->
- “(2) The recommended tool also includes: a CMMS interface (task list keys, upload), shutdown work packs, ground bearing loads, scaffolding and rigging calculations.” — `MEMORY.md:211`

<!-- p:A-f51882e8 -->
- “A **life-cycle flow** of the mechanical handling study, from the Mechanical Handling Philosophy written before design to the handling work instruction in the CMMS, with three sample documents at its ends:” — `Ch. 7 brief.md:9`

<!-- p:A-2c844b2b -->
- “a **handling work instruction** for one critical item, as the maintenance operative receives it with the work order (end of the life cycle, routine maintenance);” — `Ch. 7 brief.md:12`

<!-- p:A-b1670537 -->
- “**Into the CMMS:** each instruction linked to its maintenance task list, e.g. in SAP PM, so it arrives with the work order.” — `Ch. 7 brief.md:42`

<!-- p:A-e8251803 -->
- “they are **not run from the CMMS**: they are projects.” — `Ch. 7 brief.md:46`

<!-- p:A-395e7963 -->
- “Routine maintenance runs through the CMMS (points 4–5); shutdown handling goes to the shutdown project as input.” — `Ch. 7 brief.md:48`

<!-- p:A-4ef45d87 -->
- “**Life cycle:** starts in design for maintenance, ends in the hands of maintenance people: the operative with the work order, and the shutdown project team.” — `Ch. 7 brief.md:49`

<!-- p:A-13e0d824 -->
- “Instructions not linked to the task list, so they never reach the job.” — `Ch. 7 brief.md:64`

<!-- p:A-cad44dbb -->
- “Shutdown handling treated like routine maintenance, or left in the CMMS, so it never reaches the shutdown project as an input document.” — `Ch. 7 brief.md:65`

<!-- p:A-b7761240 -->
- “Life cycle: As-planned study issued · as-built review done · deviations recorded and resolved · instructions written for critical items · instructions linked to CMMS task lists · routine and shutdown handling separated · shutdown handling procedures issued as input documents to the shutdown project.” — `Ch. 7 brief.md:75`

<!-- p:A-921fcef5 -->
- “`[ASK]` Proposed: the reader can specify, select or set up software support for a mechanical handling study: what the tool must hold, which chapter method each function carries out, how it connects to the 3D model and the CMMS, and where today's general tools stop.” — `Ch. 9 brief.md:13`

<!-- p:A-51472268 -->
- “**The landscape:** categories the MH engineer meets (3D design and model review, lift planning and crane selection, CMMS/EAM, document and engineering data management, laser scanning and point clouds, simulation/VR/digital twins): what each does for handling and where it stops.” — `Ch. 9 brief.md:21`

<!-- p:A-54cc9dea -->
- “**The task list concept** (author, via RES, 2026-12-07: must stand out): handling steps carried into CMMS task lists, other tools, and shutdown job cards.” — `Ch. 9 brief.md:24`

<!-- p:A-c2964faa -->
- “The recommended tool is described with all its specified functions, plus (author, 2026-12-07) a CMMS interface, shutdown work packs, ground bearing loads, scaffolding and rigging calculations.” — `Ch. 9 brief.md:31`
<!-- /auto:author -->

<!-- p:c007 -->
## In the chapters

<!-- p:c018 -->
Where the drafts use the keyword, by section, with the paragraph IDs of the audit tool.

<!-- auto:chapters -->
<!-- p:G-chapters-status -->
Drafts are written by Claude (ghostwriter) with the author and are not his words until he has reviewed them. Status in the audit tool: Ch. 2 author review · Ch. 4 author review · Ch. 7 author review · Ch. 8 author review · Ch. 9 author review · Ch. 10 author review.
<!-- p:W-1bd372c5 -->
- **Ch. 2 §2.3.3 Step 3: Frequency Bands, Dimension 2** (1 paragraph: p050) — “Shutdowns are run as projects and not from the computerised maintenance management system (CMMS), and they bring their own cranes, rigging crews and resources to site.”

<!-- p:W-4bb0ae22 -->
- **Ch. 4 §4.3.8 Step 8: Parallel Activities and the Crane Fleet** (1 paragraph: p103) — “Shutdowns are run as projects, not from the computerised maintenance management system (CMMS) (Chapter 7).”

<!-- p:W-00a98fa2 -->
- **Ch. 7 §7.2 The Life Cycle of the Study** (3 paragraphs: p041, p042, p045) — “| Stage | Project phase | Document | Held by | Goes to | |---|---|---|---|---| | 1 Philosophy | Before design | Mechanical Handling Philosophy, Rev A (§7.1) | EPC contractor's maintenance engineering, on the client's philosophy; agreed by the client's maintenance engineering | All disciplines and vendors | | 2 Study …”

<!-- p:W-0430cff4 -->
- **Ch. 7 §7.3 Why Bother** (2 paragraphs: p059, p061) — “A study filed among the engineering documents of the project is not part of the work order that the operative receives to remove a motor.”

<!-- p:W-7116a433 -->
- **Ch. 7 §7.4 How We Get There** (1 paragraph: p064) — “Steps 6 to 9 turn the as-built study into the documents that reach the work, along two branches: handling work instructions for routine maintenance, linked to the CMMS, and shutdown handling procedures for the shutdown project.”

<!-- p:W-3787130a -->
- **Ch. 7 §7.4.4 Steps 6 and 7: Separate Routine Maintenance and Shutdowns, and Write Handling Work Instructions** (3 paragraphs: p099, p101, p107) — “They are also not run from the CMMS: they are projects, with their own organisation, budget, schedule and resources.”

<!-- p:W-858fcddf -->
- **Ch. 7 §7.4.5 Step 8: Link the Instructions to the CMMS** (8 paragraphs: p112, p202, p203, p205, p206, p207 …) — “**With the work order.** Each handling work instruction is linked to its maintenance task list in the CMMS, so that it arrives with the work order.”

<!-- p:W-30f380cf -->
- **Ch. 7 §7.8 Checklist** (2 paragraphs: p167, p218) — “| ID | Part B: life cycle of the study (whole unit) | Y | N | NA | Evidence or reference | Remark | |---|---|---|---|---|---|---| | C7.11 | Study scope lists its items; exclusions and isolation boundary stated (§7.4.1) | | | | | | | C7.12 | Every weight and dimension carries its source reference; estimates marked | | …”

<!-- p:W-5a9e36b1 -->
- **Ch. 9 §9.1 Requirements for a Mechanical Handling Tool** (3 paragraphs: p007, p009, p011) — “Ch. 2 §2.3.1 | | T2 | Hold weight bands, frequency bands, zone grid, method classes and ranking scales as project data, and recompute zones when they change | Each project sets its own matrix; values in the code impose one project on the next | Ch. 2 | | T3 | Link each part and device to its objects in the 3D model, …”

<!-- p:W-85c71a73 -->
- **Ch. 9 §9.3.1 Steps 1 and 2: The Project's Software and the Gap** (5 paragraphs: p092, p096, p024, p025, p121) — “**CMMS and enterprise asset management.** The CMMS holds the task lists.”

<!-- p:W-d23595f4 -->
- **Ch. 9 §9.3.6 Step 8: From the Study to the Task List (T11)** (10 paragraphs: p052, p053, p054, p055, p167, p057 …) — “**The point where the study reaches the work.** A task list is the ordered sequence of operations for one maintenance job, wherever it is kept: in a CMMS, in another tool, or on a shutdown job card.”

<!-- p:W-a4950946 -->
- **Ch. 9 §9.3.7 Steps 9 and 10: Specify, Select or Build the Tool, or Keep a Minimum Register (T12)** (5 paragraphs: p063, p099, p100, p174, p176) — “A tool is acceptable only if the studies, the registers, the matrices, the findings and the task list content can be exported at any time in an open, documented format that common spreadsheet and database software can read, and the studies as printed sheets.”

<!-- p:G-chapters-more -->
_…and 16 more sections; search the audit tool for the keyword._
<!-- /auto:chapters -->

<!-- p:c019 -->
## Author's practice (his study tool, via research.md)

<!-- auto:practice -->
<!-- p:X-cc13c5fd -->
- [U2-109] (ch: 1,6,7) (loc: MR p. 4–8, 11–47) TM is a time-based ideal, but no TM time is given per item; the percentages are estimates. — use: the book should show how to estimate TM (e.g. reference durations from SAP PM task lists, Ch. 7) or present the scale as qualitative. — review: A+B
  _Source: Ch. 1 research.md, “Author's practice: firm study documents (settled 2026-12-07) › U2: maintainability report (site survey of a built plant): Gaps or weaknesses noticed”, line 139. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._

<!-- p:X-90b8eb6d -->
- [U2-004] (ch: 1,6,7) (loc: MR p. 3, §1.3) Seven phases of every maintenance activity: (1) Preparation: scaffolding, hoist placement, insulation removal; (2) Disassembly: isolation from the production environment (electrical and instrument disconnection, pipe disconnection, blinding, manhole opening, cover removal); (3) LTS: lifting, transportation, storage; (4) Maintenance: the core task; (5) STL: storage, transportation, lifting (the return trip); (6) Reassembly: reconnection to the production environment; (7) Post-maintenance: painting, insulation, scaffold removal, housekeeping. The study covers only disassembly/reassembly and LTS/STL. — use: core framework for Ch. 1 ("every removal is two jobs": LTS out, STL back), the scope statement of a review in Ch. 6, and the phase skeleton of a shutdown handling procedure or task list in Ch. 7; figure candidate. — review: A+B
  _Source: Ch. 1 research.md, “Author's practice: firm study documents (settled 2026-12-07) › U2: maintainability report (site survey of a built plant): Methods and logic”, line 157. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._

<!-- p:X-a916289e -->
- [U2-010] (ch: 1,6,7) (loc: MR p. 5, §1.4.2) Risk = consequence × probability; in maintenance, frequency stands in for probability. Frequency is treated as binary: activities in preventive maintenance versus activities outside it (overhaul, corrective). The report then states that non-preventive maintainability is omitted "in line with industry standards" (no standard cited; see U2-099). — use: simple risk logic for handling tasks; link to SAP PM task-list frequency in Ch. 7. — review: A+B (A put the omission in the method, B flagged it as a contradiction; D keeps both: method here, gap in U2-099)
  _Source: Ch. 1 research.md, “Author's practice: firm study documents (settled 2026-12-07) › U2: maintainability report (site survey of a built plant): Methods and logic”, line 163. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._

<!-- p:X-ab48100a -->
- [U4-054] (ch: 1, 7) (loc: MHS-R0 §5.2.4, §5.3.3, §5.5.4, §5.7.4, §5.9.3) Piping is the bulk of the work: most steps in each procedure remove, blind and store pipes, spools, bleed valves, breather and vent lines (oil, steam, bleed, vent, water) before the main item can move; some go by hand to platform storage, others need the crane or forklift. — use: Ch. 1 "every removal is two jobs" and spools/supports designed for removal; Ch. 7 task lists count piping removals per item. — review: A+B
  _Source: Ch. 1 research.md, “Author's practice: firm study documents (settled 2026-12-07) › U4: mechanical handling study r0: Findings and lessons”, line 229. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._

<!-- p:X-1f9ef391 -->
- [U4-023] (ch: 1, 8, 7) (loc: MHS-R0 §5.10.3 Shed disassembly) Partial roof removal rule: dismantle only the spans needed, to prevent the outer structure from bending; if all spans have to go, refit the central span and the end spans after the lifts. — use: Ch. 1 / Ch. 8 design point: the structural designer checks the shelter for partial-removal cases; Ch. 7 caution in the task list. — review: A+B
  _Source: Ch. 1 research.md, “Author's practice: firm study documents (settled 2026-12-07) › U4: mechanical handling study r0: Methods and logic”, line 250. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._

<!-- p:X-f915e5bb -->
- [U4-040] (ch: 8, 3, 7) (loc: MHS-R0 §5.2.6 Rotor transportation) Rotor transport: rotor into its transport container prepared in the temporary storage area; fix on the supports and untie; protect and grease contact areas with grease compatible with the lube oil; close and purge with inert gas per container procedure; lift the container by its own lugs onto a transport vehicle of stated capacity (60 t, project value). — use: Ch. 8 rotor transport checklist; Ch. 3 transport of sensitive items; Ch. 7 task list. — review: A+B
  _Source: Ch. 3 research.md, “Author's practice: firm study documents (settled 2026-12-07) › U4: mechanical handling study r0: Item-type practice”, line 161. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._

<!-- p:X-ab0715d7 -->
- [U3-017] (ch: 4, 5, 7) (loc: MHS-PDF pp. 10–11) Tensioning and floating. Before lift-off, do a tension test for a stable, horizontal weight distribution: a load lifted at an angle overloads the shorter slings. Before lifting above head height, let the load float 50–90 cm off its position to confirm stability (project value; author to confirm before use as his rule). — use: lift-sequence step in Ch. 7 task lists and Ch. 4 "On site". — review: A+B
  _Source: Ch. 4 research.md, “Author's practice: firm study documents (settled 2026-12-07) › U3: mechanical handling study r2: Methods and logic”, line 157. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._

<!-- p:X-8181c202 -->
- [U1-069] (ch: 5,7) (loc: OBS p. 2, §1.4) Monorails throughout the plant unused during the shutdown: no hoists installed, no wear marks; lifting and hoist attachment points not marked anywhere, although by standard practice they are marked during maintenance planning and at the latest by the first maintenance execution. — use: Ch. 7 handover/operations: mark and register lifting points, fit hoists, put them in task lists; Ch. 1 a designed aid nobody knows about is wasted. — review: A+B
  _Source: Ch. 5 research.md, “Author's practice: firm study documents (settled 2026-12-07) › U1: decision tree, review and layout annexes, observations report, change proposal: Findings and lessons”, line 861. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._

<!-- p:X-632997f3 -->
- [U1-033] (ch: 6,7) (loc: CP p. 3, 7) Lifting proposals include the full maintenance sequence: build scaffold → fix temporary hoist on the beam → tie covers → unbolt → lower to ground → maintain → lift back → bolt → remove scaffold (west side: one cover at a time, moved sideways before lowering). — use: Ch. 7 task-list template: handling steps wrap the maintenance step; a proposal is not finished until its task list exists. — review: A+B
  _Source: Ch. 6 research.md, “Author's practice: firm study documents (settled 2026-12-07) › U1: decision tree, review and layout annexes, observations report, change proposal: Deliverable structure”, line 241. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._

<!-- p:X-96bc15fa -->
- **Study print = the work order of the study** (PDF per study): location, maintenance and handling description, devices with capacity, loose gear, pictures and model views. *(link: this is the handling work instruction of Ch. 7.)*
  _Source: Ch. 7 research.md, “Author's practice: mh_navis (side reference, added 2026-12-07)”, line 45. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._
<!-- /auto:practice -->

<!-- p:c008 -->
## Literature (settled citation registers)

<!-- p:c009 -->
Selected by keyword match from `citations/*.jsonl`; phrased as the source's view, never the author's rule.

<!-- auto:literature -->
<!-- p:L-DH02-03-013 -->
- **DH02-03-013** (Dhillon 2002, Ch. 3) · quote · secondary — “A work order authorizes and directs an individual or a group to perform a given task.”  
  _Maintenance Management and Control > Elements of Effective Maintenance Management > Work Order System, PDF p. 41, p. 30_ · original: Dhillon, B.S., Engineering Management, Technomic, 1987; ERHQ-0004, Maintenance Manager's Guide, Energy Research and Development Administration, 1976 (Ch. 3 … `[CHECK page]`

<!-- p:L-DH02-03-014 -->
- **DH02-03-014** (Dhillon 2002, Ch. 3) · checklist · secondary — Dhillon says a well-defined work order system should cover all maintenance jobs requested and done, repetitive or one-time, and that a work order should at least contain: requested and planned completion dates, work description and reasons, planned start date, labour and material costs, item(s) affected, work category (preventive maintenance, repair, installation, etc.) and approval signatures.  
  _Maintenance Management and Control > Elements of Effective Maintenance Management > Work Order System, PDF p. 41, p. 30_ · original: Dhillon, B.S., Engineering Management, 1987; ERHQ-0004, 1976 (Ch. 3 refs 6, 8) `[CHECK page]`

<!-- p:L-IMR-01-015 -->
- **IMR-01-015** (Smith & Mobley 2003, Ch. 1) · quote · primary — “Write corrective maintenance procedures to attach to specific work order tasks in a computerized maintenance management system (CMMS).”  
  _Introduction, PDF p. 24, p. 7, numbered list item 1_ `[CHECK page]`

<!-- p:L-IMR-15-010 -->
- **IMR-15-010** (Smith & Mobley 2003, Ch. 15) · checklist · primary — Smith and Mobley's example PM task list for a hydraulic system: change return or pressure filter; take fluid sample; filter fluid; check actuators; clean reservoir inside and outside; check and record pressures, pump flow, suction vacuum, proportional/servo valve voltage and main motor amperage; check hoses, tubing and fittings; record machine cycle time.  
  _Hydraulics > Preventive Maintenance, PDF pp. 336-337, pp. 319-320, bullet list_ `[CHECK page]`

<!-- p:L-LV04-10-023 -->
- **LV04-10-023** (Levitt 2004, Ch. 10) · checklist · primary — Levitt's detailed job planning steps (part 3): coordinate other groups through cross work orders, or add unique tasks to the same work order for minor support; consider disposal (liquids, solids, asbestos, oils); estimate total cost; perform a risk analysis of scope change and uncovered work with a contingency plan; conduct a risk assessment or JSA with a contingency section.  
  _Detailed Job Planning, PDF p. 73, p. 70, bullet list_ `[CHECK page]`

<!-- p:L-LV04-G-004 -->
- **LV04-G-004** (Levitt 2004, Ch. G) · definition · tertiary — Levitt defines a work order as the maintenance document describing a job and authorising it, also used to collect details of what happened and parts used, for history.  
  _Glossary > Work Order, PDF p. 241, p. 241_ `[CHECK page]`

<!-- p:L-PM4-09-035 -->
- **PM4-09-035** (Bloch & Geitner 1997, Ch. 9) · table · primary — Table 9-2 ('Inspection/Maintenance Task List') in Jacobson's chapter assigns 14 actions to combustor inspection and/or major overhaul: inspect fuel nozzles, ignitors, combustors and cross flame tubes, transition pieces, 1st stage nozzles and blades; check field transducers; replace faulty thermocouples; check control calibration; check back-up systems (UPS, lube/control oil, fire protection); inspect compressor IGVs, all compressor and turbine stages; check bearings and seals; inspect and check alignment.  
  _Inspection/Overhaul/Repair, PDF p. 469, p. 454, Table 9-2_ `[CHECK page]`

<!-- p:L-SU17-09-004 -->
- **SU17-09-004** (Sutton 2017, Ch. 9) · checklist · primary — According to Sutton, a Maintenance Management System (MMS/CMMS) helps to: identify items needing routine maintenance and their schedule; generate and prioritise work orders; give guidance on hazards (confined space entry, hot work); manage spare-parts inventory; schedule tasks incl. parts, duration, failure cause, cost and personnel; manage in-house and contractor schedules; record work done and hours; provide data for planning future work of the same type.  
  _Maintenance > Maintenance Management System, bullet list_ `[CHECK page]`

<!-- p:L-DH02-10-019 -->
- **DH02-10-019** (Dhillon 2002, Ch. 10) · quote · secondary — “In such cases, it is more appropriate to use a job ticket or a work order that can be designed to make readily available all hours recorded for specific maintenance jobs.”  
  _Maintenance Costing > Cost Data Collection, PDF p. 167, p. 162, bullet 1_ · original: Jordan, J.K., Maintenance Management, American Water Works Association, Denver, Colorado, 1990 (ref. 14) `[CHECK page]`

<!-- p:L-IMR-02-019 -->
- **IMR-02-019** (Smith & Mobley 2003, Ch. 2) · paraphrase · primary — Smith and Mobley describe procedure media: a reusable plastic-covered card pulled from file and returned with the completed work order, a preprinted form, or a computer printout produced with each work order; the procedure is issued with the work order. The computer version gives single-point control so a headquarters engineer's change is instantly available in the latest version.  
  _Fundamental Requirements of Effective Maintenance > Planning and Estimating, PDF p. 37, p. 20, para 1_ `[CHECK page]`

<!-- p:L-IMR-02-032 -->
- **IMR-02-032** (Smith & Mobley 2003, Ch. 2) · paraphrase · primary — Smith and Mobley want a formal record of every inspection and PM job, a checklist for detailed work returned to the maintenance office, open work orders kept on report until the supervisor checks quality and signs off, and field data entered into a computer system; paper is often still most practical in the field.  
  _Fundamental Requirements of Effective Maintenance > Assuring Completion, PDF p. 41, p. 24_ `[CHECK page]`

<!-- p:L-IMR-02-034 -->
- **IMR-02-034** (Smith & Mobley 2003, Ch. 2) · paraphrase · primary — Smith and Mobley conclude that basic tasks must be the foundation of every maintenance programme and that tools such as CMMS and predictive maintenance cannot replace them.  
  _Back to Basics, PDF p. 42, p. 25_ `[CHECK page]`

<!-- p:L-IMR-23-012 -->
- **IMR-23-012** (Smith & Mobley 2003, Ch. 23) · paraphrase · primary — Smith and Mobley's PM steps generate follow-up work: if a leak source of oil, grease or chemical is found, or a worn sheave, the inspector writes a corrective maintenance work order to repair it or change the sheave at a later date, rather than doing it within the inspection.  
  _V-Belt Drives > Preventive Maintenance Procedures, PDF pp. 475-476, pp. 458-459, bullets 2 and 4_ `[CHECK page]`

<!-- p:L-LE06-09-013 -->
- **LE06-09-013** (Lenahan 2006, Ch. 9) · example · primary — Lenahan's case: a chemical company ran three adjacent shutdowns with a CMMS that few could use competently, while forty two people could input work and material requests. Material was pre-ordered under many cost codes and mixed with routine maintenance stock, so the cost estimate never stabilized and he calls it 'fictitious'; six months after completion the final bill was still unknown. Errors: no cost policy, no single cost code, no penalty for unapproved orders.  
  _Cost control > Case study, PDF p. 137, p. 133_ · caveat: single example `[CHECK page]`
<!-- /auto:literature -->

<!-- p:c010 -->
## Research notes

<!-- p:c011 -->
Web research filed in the chapters' `research.md`. [S] and [B] items count as `[CHECK]`.

<!-- auto:research -->
<!-- p:R-bd99abf5 -->
- **[V]** LOLER intervals (6/12 months, or an examination scheme) and **[S]** the scheme covering foundations and anchor points give the recurring inspection tasks that sit in the CMMS for every fixed lifting device. *(link: SAP PM task list / maintenance plan per lifting device; the handling work instruction references the device and its certificate.)*
  _Source: Ch. 7 research.md, “Into the CMMS”, line 26._

<!-- p:R-09e7c735 -->
- SAP task lists "describe a sequence of individual maintenance activities which must be performed repeatedly within a company". Three types: equipment, functional location, general. Elements: operations, sub-operations, material components, maintenance packages, PRTs, relationships. [V] https://help.sap.com/saphelp_46c/helpdata/en/c0/04c86a4ebb11d189110000e8322f96/content.htm
  _Source: Ch. 9 research.md, “B. The software landscape › B.3 CMMS / EAM”, line 709._

<!-- p:R-a3a81aaf -->
- An operation "specifies the time, work center and other control information required for the maintenance task"; "You can describe how the task is to be performed in the operation text." The control key sets internal or external processing, including "whether a purchase order will be created". [V] https://help.sap.com/saphelp_46c/helpdata/en/c0/04c81c4ebb11d189110000e8322f96/content.htm
  _Source: Ch. 9 research.md, “B. The software landscape › B.3 CMMS / EAM”, line 710._

<!-- p:R-5a2d4395 -->
- PRTs are "the capacities you require to perform an operation at a certain work center"; SAP's examples include "Cranes". Categories: Material, PRT master (other), Document, Equipment; Equipment suits PRTs that "have to be individually maintained". [V] https://help.sap.com/saphelp_46c/helpdata/en/c0/04c8434ebb11d189110000e8322f96/content.htm (fourth category called "Miscellaneous" on [V] https://help.sap.com/saphelp_46C/helpdata/EN/89/a42719461e11d182b50000e829fbfe/content.htm)
  _Source: Ch. 9 research.md, “B. The software landscape › B.3 CMMS / EAM”, line 711._

<!-- p:R-73520fbd -->
- Several PRTs per operation, one PRT on several operations. [V] https://help.sap.com/saphelp_46C/helpdata/EN/5b/ae35634b8611d182ba0000e829fbfe/content.htm ; S/4HANA 1610 routing page: https://help.sap.com/doc/7205b753128eb44ce10000000a174cb4/1610%20002/en-US/9902b753128eb44ce10000000a174cb4.html
  _Source: Ch. 9 research.md, “B. The software landscape › B.3 CMMS / EAM”, line 712._

<!-- p:R-d049a0fc -->
- PRT bulk replacement first "generates a where-used list" of task lists using the PRT. [V] https://help.sap.com/saphelp_46c/helpdata/en/c0/04cd8c4ebb11d189110000e8322f96/content.htm
  _Source: Ch. 9 research.md, “B. The software landscape › B.3 CMMS / EAM”, line 713._

<!-- p:R-d30e2725 -->
- The maintenance BOM "describes the structure of a technical object" and is used "to assign spares"; task list operations can take materials from the object's BOM. [V] https://help.sap.com/saphelp_46C/helpdata/EN/c4/e51386a2f211d19dae0000e8323350/content.htm
  _Source: Ch. 9 research.md, “B. The software landscape › B.3 CMMS / EAM”, line 714._

<!-- p:R-4e855c63 -->
- Maximo: a job plan is "a detailed description of work that is performed for a work order", applied to PM records, routes and work orders. [V] https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mbs.doc/jobplan/t_create_job_plans.html
  _Source: Ch. 9 research.md, “B. The software landscape › B.3 CMMS / EAM”, line 715._

<!-- p:R-1786d440 -->
- "The job plan component can be a task, labor, materials, services, or tools"; a component is copied to the work order only when its conditions are met. IBM's example picks a tool set by pump model. [V] https://www.ibm.com/support/pages/node/216871
  _Source: Ch. 9 research.md, “B. The software landscape › B.3 CMMS / EAM”, line 716._

<!-- p:R-1acde3ab -->
- SAP PM: *equipment* and *functional location* task lists belong to one object; *general* task lists are templates applied through maintenance items. Each holds operations (work centre, time, control key, text), PRTs (examples include "Cranes") and BOM components. [V] B.3 pages.
  _Source: Ch. 9 research.md, “B. The software landscape › B.7 Task lists and job cards”, line 809._

<!-- p:R-f4aab6ff -->
- Maximo job plan: tasks, labor, materials, services, tools; conditions decide what is copied to the work order. [V] https://www.ibm.com/support/pages/node/216871
  _Source: Ch. 9 research.md, “B. The software landscape › B.7 Task lists and job cards”, line 810._

<!-- p:R-92043db3 -->
- *Where-used:* if devices are PRTs, a where-used list finds every task list relying on a removed or re-rated device. [V] B.3
  _Source: Ch. 9 research.md, “B. The software landscape › B.7 Task lists and job cards”, line 817._
<!-- /auto:research -->

<!-- p:c012 -->
## Standards and other references

<!-- auto:standards -->
<!-- p:G-standards -->
_None yet. Requested from RES._
<!-- /auto:standards -->

<!-- p:c013 -->
## Open items

<!-- p:c014 -->
- `[ASK]` What should the book say about “CMMS task list” that the sources above do not?

<!-- p:c015 -->
## Related cards

<!-- auto:related -->
<!-- p:G-related -->
[Design for maintenance](design-for-maintenance.md) · [Rigging tools](rigging-tools.md) · [Ground loads](ground-bearing-pressure.md) · [Lifting plan (boundary of Ch. 4)](lifting-plan.md) · [Scaffolding](scaffolding.md) · [Mechanical handling study](mechanical-handling-study.md) · [Mechanical Handling Philosophy](mechanical-handling-philosophy.md) · [Model review (30/60/90%)](model-review.md) · [As-built review](as-built-review.md) · [Handling work instruction](handling-work-instruction.md)
<!-- /auto:related -->

<!-- p:c016 -->
## Sources

<!-- auto:sources -->
<!-- p:G-sources -->
- **DH02**: Dhillon, B. S. (2002). *Engineering Maintenance: A Modern Approach*. Boca Raton, FL: CRC Press. ISBN 1-58716-142-7.
- **IMR**: Smith, R. and Mobley, R. K. (2003). *Industrial Machinery Repair: Best Maintenance Practices Pocket Guide*. Amsterdam: Butterworth-Heinemann (Elsevier Science). ISBN 0-7506-7621-3.
- **LV04**: Levitt, J. (2004). *Managing Maintenance Shutdowns and Outages*. 1st ed. New York: Industrial Press. ISBN 0-8311-3173-X.
- **PM4**: Bloch, H. P. and Geitner, F. K. (1997). *Practical Machinery Management for Process Plants, Vol. 4: Major Process Equipment Maintenance and Repair*. 2nd ed. Houston, TX: Gulf Publishing. ISBN 0-88415-663-X.
- **SU17**: Sutton, I. (2017). *Plant Design and Operations*. 2nd ed. Gulf Professional Publishing. ISBN 978-0-12-812883-1.
- **LE06**: Lenahan, T. (2006). *Turnaround, Shutdown and Outage Management: Effective Planning and Step-by-Step Execution of Planned Maintenance Operations*. Oxford: Butterworth-Heinemann (Elsevier). ISBN 0-7506-6787-7. [CHECK: year; the e-book record gives Dec 2005]
<!-- /auto:sources -->
