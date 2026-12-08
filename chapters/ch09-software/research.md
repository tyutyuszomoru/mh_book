# Ch. 9 — Research: software for mechanical handling work

**Status:** RES, 2026-12-07. All parts settled under the book review method (A+B → C → D): A, D and the literature (tool and books), C (Navisworks), B (software landscape).

**Naming rule (author, 2026-12-07).** The book calls the software "the recommended tool". The repository name appears below only in source pointers (paths), never as a name the chapter could pick up. The book carries one line disclosing that the author wrote a tool of this kind.

**Status rule (author, 2026-12-07).** "Consider all what's in the software as done", and "if you find reference in the spec to future development, handle it as done". So every function in the tool's code, specification, documents or plans is described below as a function of the recommended tool, without built/planned tags. Five functions that the tool's documents do not describe were confirmed by the author and are described in A.7.

**Terms:** "removable equipment component", "removable equipment part" and "equipment part" (author). "Preliminary lifting capacity calculation", never "lifting plan" (CLAUDE.md).

**Confidentiality.** Client names, client document codes, client-typical thresholds, project codes, user names, hosts and database names in the tool repository were stripped. They were reported to EIC by kind and location only, never copied here.

**Source pointer:** `/home/zrb/Projects/mh_navis/`, read only, read on 2026-12-07. Paths below are relative to it. Spec sections use the form "C1.4" for `project_spec.md`.

---

## A. The recommended tool, in general functional terms

### A.1 Purpose and scope

The recommended tool holds the mechanical handling study of a plant as **live data, not a report**. It covers every maintainable item: an equipment item, or a removable equipment component such as a motor, bundle, valve or spool. For each one it records:
- how the item is removed, lifted, moved to a laydown zone and brought back;
- which devices do each step, and what they can carry.

Source: `docs/domain/mechanical-handling.md` §1.

The study starts at the early 3D model reviews and stays current into operation and shutdowns.

The core idea is that **every study is tied to the 3D model**. A reviewer, a planner or a maintenance crew sees the handling in the model, not only on paper (C1.10).

Two parts, one shared multi-project database behind both (`README.md`):
- an add-in in the model review software, for the engineer at the 3D model (see Part D);
- a web application, for the registers, quality review, prints and reports.

### A.2 Components and modules

1. **Study register (item register).**
   - One study per maintainable item, or group of items, and per maintenance activity.
   - It holds:
     - location (area, structure, elevation);
     - maintenance activity and its frequency, and removal frequency;
     - handling class (the lifting method) and transport class;
     - handling zone code;
     - collision risk and corrective action;
     - weight and dimensions to consider;
     - a free-text handling description, open doubts and comments.
   - A study can be copied exactly, with all its views, images, devices, crane check and QC remarks, so a similar item starts from a reviewed one.
   - Sources: C1.4; C2.6 item 11.
2. **Equipment register.**
   - Equipment tags with object type, area and weight; sub-equipment is shown under its parent.
   - A study links one or more tags.
   - Source: C1.4.
3. **Lifting device register.**
   - Installed and mobile devices: monorails, davits, pad-eyes, jib cranes, mobile and pedestal cranes.
   - Each device has a rated capacity, permanent or portable status, location, elevation, a position in the model and pictures.
   - Devices are picked in the model or from the list. They are never deleted, only deactivated, so the register keeps its history.
   - Each study lists the devices it uses, with the capacity that applies to that study.
   - Source: C1.8.
4. **Loose gear register.**
   - Slings, shackles, spreader bars and similar gear, which are tested separately and are not in the 3D model.
   - Each item has a type, SWL and specification. A study lists the loose gear it needs.
   - Source: C2.6 item 14.
5. **Model views, images and markup.**
   - A study has any number of model views. Each view keeps the camera, the colour isolation, the highlighted items and a pin in the model, and may carry a screenshot.
   - Old site pictures can be traced back into the model by overlaying them on the 3D view.
   - A web image editor marks pictures with arrows, shapes, text and measurement markers, and keeps the original.
   - Sources: C1.10; C2.6 item 22; `plugin/CHANGELOG.md`.
6. **Isolation sets.** For a chosen study, the add-in isolates its equipment and devices in the model and hides or ghosts the rest. It reports any items it cannot find. Source: C1.6.
7. **Model links.**
   - A person links equipment and devices to model items. Links survive a model reload.
   - The tool can suggest links automatically (AI-suggested), and a person confirms them.
   - Sources: C1.7; C2.5.
8. **Crane calculation and crane proposal (onshore mobile crane).**
   - In the model, the engineer clicks the crane centre and the lift point, and adds hook clearance and any obstruction. The tool computes boom length, radius and angle.
   - It proposes the first crane in the project catalogue whose load chart carries the load with a margin. The check uses the next chart point outward and never interpolates.
   - On acceptance:
     - the crane becomes a device of the study;
     - a load chart marked with this lift is drawn as a study image;
     - a flag records whether a formal lifting plan by others will be needed.
   - In book terms this is the **preliminary lifting capacity calculation** of Ch. 4, not a lifting plan.
   - Source: C1.11.
9. **Pedestal crane check (offshore).**
   - A project is flagged offshore or onshore.
   - Offshore, the radius is measured from the pedestal crane and there is no crane staging. A stepped radius/capacity table per crane gives an OK / NOT OK result and a generated chart.
   - Source: `plugin/docs/plans/2026-11-20-pedestal-chart.md` §2.
10. **Zones.**
    - Handling, crane staging and laydown zones are shared project records, each with its own views and images.
    - Many studies and devices can link to the same zone. The tool counts the studies that use each zone.
    - Sources: C1.13; `docs/plans/2026-12-02-zones-shared.md`.
11. **Handling ways, transfer points and hatches.** These are modelled as project records along which items move. Source: `docs/domain/mechanical-handling.md` §2, §5.
12. **Lifting and transport matrices.** Per-project matrices set the handling zone or class from weight × frequency. Source: domain note §5.
    - [CHECK, for EIC: the matrix logic must be the author's Ch. 2 method. The domain note's class limits are client-typical thresholds and are not used here.]
13. **Handling sequences.** These are ordered steps, each with a device and a from/to position. Source: domain note §2, §5.
14. **Weight aids.**
    - Valve and actuator weights by type, size and class.
    - Pipe spool weight from size, class or wall thickness, length and fittings; the result table goes into the study as an image.
    - The tool states that these weights are indicative, not vendor data.
    - Sources: C2.6 items 19, 27; `docs/reference/valve-actuator-weights-057.md`.
15. **Model review checklists by stage.**
    - Checklist templates per object type, one each for the 30%, 60%, 90% and final stages.
    - Each equipment item gets its four checklists automatically from its object type.
    - Source: C2.6 item 17.
16. **Quality workflow.**
    - Study status runs: draft → submitted for QC → QC rejected / QC OK → on hold → revision A → revision B.
    - Quality reviewers write remarks that change the status. Drafts stay out of QC lists and prints.
    - An on-hold equipment register has its own report.
    - Sources: C2.1; C2.6 item 8.
17. **Task lists and job cards.** See A.4 below; the author wants this to stand out.
18. **Reports, dashboard and prints.**
    - Per-project print templates.
    - A one-sheet study print, with a fuller version that adds zone views, the crane set-up and utilisation, and whether the model was used.
    - List prints and report views, with CSV and Excel export.
    - A dashboard with study and QC statistics, plus plain facts such as total weight handled and the heaviest and highest lift.
    - Sources: C2.6 items 9, 21, 24, 26; C2.9; `docs/plans/2026-11-09-study-sheet-details.md`.
19. **Multi-project, catalogue and roles.**
    - One installation serves many projects, and the database itself keeps each project's data apart.
    - Roles:
      - engineer: writes studies, images, devices and links;
      - quality: QC remarks;
      - viewer: reads and comments;
      - administrator: projects, users and the catalogue.
    - A central catalogue is copied into each new project: object types, cranes and load charts, weights, checklist and job card templates. Good project entries can be promoted back into the catalogue.
    - Sources: C2.1; §2.1–2.2; C2.6 item 7; C2.7.

### A.3 Data model at concept level

```
Project ─┬─ Areas, Structures
         ├─ Catalogue copy: object types; cranes → set-ups → load chart points;
         │                  weights (valve, actuator, pipe, flange); checklist templates; job card templates
         ├─ Equipment (tag, type, weight) ── model links ── 3D model items
         │      └─ stage checklists 30 / 60 / 90 / final
         ├─ Lifting devices (type, capacity, position) ── model links, images
         │      └─ radius/capacity bands (pedestal crane)
         ├─ Loose gear (type, SWL)
         ├─ Zones (handling / crane staging / laydown) ── views, images
         ├─ Handling ways, transfer points, hatches
         ├─ Matrices (weight × frequency → zone or class)
         └─ Studies (item, activity, frequency, weight, classes, handling description, status)
                ├─ n:m Equipment, Lifting devices (capacity for this study), Loose gear, Zones
                ├─ Views (camera, isolation, items, pin) ── Images (screenshots, uploads, generated charts)
                ├─ Crane calculation ── Crane proposal (accepted → device + load chart image)
                ├─ Handling sequence (ordered steps: device, from, to)
                ├─ Job card steps (from a template)
                └─ QC remarks
Users ── Memberships (project, role)
```

Sources: C1.4–C1.13; C2.1; `docs/plans/2026-12-02-zones-shared.md` §2; domain note §2, §5.

### A.4 Task lists and job cards (the author's emphasis)

**The concept.** A **task list** is the ordered sequence of operations for one maintenance job, wherever it lives:
- a CMMS task list, for example in SAP PM;
- another tool;
- a **shutdown job card**.

The handling study is the source of the handling operations in it. The study already holds everything those operations need:
- the item and its weight;
- the lifting method and device;
- the route and zones;
- the crane;
- the isolation;
- the images and model views.

**Job card templates in the tool:**
- A job card is a handling guideline for one maintenance activity. It has a title, the activity, the frequency and object type, and ordered steps.
- The spec's example is the yearly cleaning of a floating-head heat exchanger, from isolation and spool removal through bundle transport and cleaning to reassembly.
- Job cards live in the catalogue and are picked into a project.
- "Insert template" puts the steps at the top of a study's handling description.
- Sources: C2.6 items 13, 18.
- Status for EIC only: the author said job cards "weren't developed". Under his rule they are described as functions; see the EIC note at the end.

**How study data feeds a task list or job card:**

| Study data | Task list / job card content |
|---|---|
| Item, equipment tag, activity, frequency | Header |
| Weight and dimensions to consider | Load data for each lift step |
| Handling class, transport class, handling description | Operation texts (lift and move method) |
| Handling sequence (step, device, from/to) | Ordered operations, each with its device |
| Lifting devices with capacity; loose gear | Equipment and rigging list per operation |
| Zones (laydown, crane staging, handling) | Where to set down; where the crane stands |
| Crane proposal and load chart | Crane booking; preliminary capacity check |
| Isolation set, views, images | Pictures and model views attached to the operations |
| Job card steps | The job's ordered operations |

The carrier today is the study print (called "work order" in the tool). It brings the study's fields, equipment, devices with capacities, loose gear, handling description, pictures and generated load chart onto one sheet. Report views export the same data as CSV or Excel. Sources: C2.6 items 9, 14; C2.9.

### A.5 Working method across the project stages

1. **Set-up (administrator).** Creates the project, flagged onshore or offshore, which copies the catalogue. Adds members and roles. Source: C2.7.
2. **Early design, FEED and the 30% review (engineer).**
   - Creates studies from the model, picks the activity and equipment, saves views with isolation, links equipment and devices to the model, and records zones.
   - Answers the 30% checklist for each equipment item.
   - Sources: C1.4, C1.10, C1.13; C2.6 item 17; domain note §1.
3. **60% and 90% reviews (engineer, quality).**
   - Weights firm up through the weight aids, the crane check and the pedestal check.
   - Studies go to QC; quality accepts or rejects them with remarks.
   - The stage checklists are filled.
   - Sources: C1.11; C2.6 items 17, 19, 27.
4. **As-planned and as-built.** Revision A and revision B statuses, and a "final" checklist stage. Sources: migration `012`; C2.6 item 17. `[ASK: is revision B or the "final" checklist the as-built review?]`
5. **Operations.** The study stays live into operation. Its print, job card steps and data feed the task lists for routine maintenance (A.4). Source: domain note §1.
6. **Shutdowns.** The zone, crane and study data feed the shutdown project's job cards (A.4). A pattern for scoping data to a maintenance event exists as a reference sample. Source: C2.7 (reference package). Shutdown work packs: A.7 item 2.

`[ASK: how the QC states map onto the 30/60/90% reviews]`: the docs don't say.

### A.6 Inputs, outputs and mapping onto Ch. 1–8

**Inputs:**
- the federated 3D model (views, items, positions, measurements);
- the equipment list with tags and weights;
- the crane catalogue with load charts, and pedestal crane radius bands;
- indicative valve, actuator, pipe and flange weights;
- vendor data for critical lifts;
- site and model pictures.

**Outputs:**
- study prints and PDFs;
- registers: devices, loose gear, zones with use counts;
- generated load charts, pedestal charts and pipe weight tables;
- in the model: isolation sets, saved views and pins;
- dashboard statistics and the on-hold report;
- CSV/Excel report views;
- job card steps and the task list content (A.4).

| Book chapter | Tool function that carries out its method |
|---|---|
| 1 Design for maintenance as a philosophy | Studies from early design, fed back through QC remarks; collision risk and corrective action fields |
| 2 The lifting matrix | Handling class, removal frequency, weight × frequency matrices per project |
| 3 Transportation philosophy | Transport class; handling ways, transfer points, hatches; laydown and handling zones |
| 4 Crane operations and preliminary lifting capacity | Crane calculation and proposal against load charts; crane staging zones; offshore pedestal check; ground bearing loads per crane position (A.7) |
| 5 Lifting devices, scaffolding and other aids | Lifting device register with model position and pictures; loose gear register; rigging calculations; scaffolding needs per job (A.7) |
| 6 Model reviews at 30, 60 and 90% | Stage checklists per equipment; views and isolation in the model; QC workflow |
| 7 Life cycle of the mechanical handling study | Statuses and revisions; exact copy; study print; job cards and task list content; CMMS interface; shutdown work packs (A.7) |
| 8 Practical approach by item type | Object types drive checklists and job card templates; weight aids (valve, actuator, pipe); heat exchanger job card example |

### A.7 Functions added by the author (answers to the earlier `[ASK]`, 2026-12-07, via EIC)

The tool's documents do not describe the five functions below. The author confirmed that the recommended tool has them. They are described at function level only. Sources cover the general practice, never the tool.

1. **CMMS interface.**
   - Each study, and each job card, carries the key of the matching CMMS task list, e.g. an SAP PM task list group and counter, or a Maximo job plan.
   - The tool uploads or exports the handling operations into that task list:
     - operation texts;
     - lifting devices and loose gear as production resources/tools;
     - prints, images and model views as attached documents.
   - When the study changes, the task list is updated from the study, so maintenance always plans from the current handling data.
   - Sources (general practice): Part B.7, task lists and job cards; GD21-09-047, packaging tasks into CMMS job plans; SU17-09-004.
2. **Shutdown work packs.**
   - From the shutdown worklist, the tool collects the studies and job cards of the equipment in scope. For each scope item they give the handling steps, devices, cranes, zones and loads.
   - It bundles them into shutdown work packs:
     - combined crane use and crane positions across parallel jobs;
     - shared laydown and crane staging zones, with their load;
     - device and loose gear demand across the shutdown;
     - the handling sequence per job.
   - The work pack is the "shutdown handling procedure", the term the book uses for the input documents to a shutdown project (Ch. 7).
   - Sources (general practice): Part B.7, shutdown job cards and work packs built from a frozen worklist; SL12-03-040, SL12-03-078, SU17-16-037.
3. **Ground bearing loads.**
   - For each accepted crane position, the tool records the crane's support loads: outrigger or crawler loads in the lift configuration, and axle loads in travel.
   - It records the support area (pad or mat) and the resulting bearing pressure, and compares it with the allowable ground or deck capacity at that zone.
   - Crane staging zones carry their allowable bearing capacity.
   - Sources (general practice): CIRIA C703, *Crane stability on site*, 2nd edn (2003); BS 7121-3:2017+A1:2019; 29 CFR 1926.1402. All are in `cards/_res/res-cards.jsonl`, card ground-bearing-pressure. Also the author's Liebherr practice (MEMORY.md).
   - Home in the book: Ch. 4 (OQ 1).
4. **Scaffolding.**
   - Studies record where scaffolding, or another access aid, is needed for the job. For scaffolding they record:
     - the type and extent;
     - the footing and the tie-in points;
     - its conflict with the removal path and laydown zone.
   - Scaffolding demand rolls up per job and per shutdown work pack.
   - Sources (general practice): BS EN 12811-1:2003; the Work at Height Regulations 2005, reg. 2(1); 29 CFR 1926.450. All are in card scaffolding.
   - Home in the book: Ch. 5, "Lifting devices, scaffolding and other aids".
5. **Rigging calculations.**
   - For each lift step, the tool calculates the rigging from the load, the centre of gravity and the lifting points:
     - sling leg loads at the sling angle;
     - the choice of slings, shackles and spreaders or lifting beams from the loose gear register, against their working load limits.
   - Sources (general practice): ASME B30.9-2025 (slings); ASME B30.26 (rigging hardware); BS EN 818-4, BS EN 13414-1, BS EN 1492-1/-2; BS EN 13155:2020+A1:2025 (lifting beams); LOLER 1998 reg. 7 (marking of safe working loads). All are in cards sling, rigging-tools, lifting-beam and safe-working-load.
   - Home in the book: Ch. 5 (OQ 2).

**Rule (EIC, 2026-12-07):** the fixed weight margin in the tool's crane checks is client practice. It never appears as a value or as the author's rule. A.2 item 8 says only "with a margin".

---

## Literature: what the six books say about software and digital tools

A search of the six citation registers found about 80 hits for software, CMMS, 3D model, CAD, simulation, VR, database and related terms. About 25 are relevant. **No book describes software for mechanical handling.** That is a gap the chapter fills. Items to connect to:

**3D model and model review**
- SU17-02-007. Sutton: a 3D model should be created as early as possible, so everyone can walk through the facility as if operating and maintaining it.
- BA17-03-014, BA17-03-052. Barker: the 3D model sequence from P&IDs through the plot plan to the model.
- BA17-04-029. Barker: the 30/60/90% stages, with the MTO extracted from the model at 90%.
- MC15-21-035. McLeod: the 90% model review case.

**CAD, VR and simulation for maintainability**
- GD21-06-019. Kovacevic: animated CAD tools and virtual reality can perform human factors analyses and quickly verify design changes.
- GD21-10-079, GD21-10-061. Dixon: CAD human model programs for checking reach, sight and lift.
- GD21-12-014, GD21-12-065. Franck: modelling and simulation as forms of maintainability verification and as review inputs.

**CMMS and task packaging (the task list link)**
- SU17-09-004, SU17-09-005. Sutton: what a CMMS does. It identifies routine maintenance, generates work orders, gives hazard guidance and keeps data for planning future work of the same type.
- GD21-09-047. Gullo and Kovacevic, after Gulati: packaging tasks into job plans for the CMMS, which they call often the most critical step; CMMS failure codes feed a living RCM.
- GD21-08-007. Gabbar et al. (via Gullo): a computer-aided RCM maintenance system built on a CMMS.
- DH99-09-024. Dhillon: RCM worksheets as a maintenance database.
- DH99-10-016. Dhillon: maintenance management systems as a source of reliability data.
- GD21-07-025. Gullo and Kovacevic: maintenance task analysis, in which the analyst visualises the steps and resources of each task.

**Data, handover and the limits of software**
- GD21-12-018. Franck: the LSAR database of logistics data per part; small products can use a spreadsheet.
- GD21-16-025. Kovacevic: product data includes 3D CAD models as the authoritative configuration source.
- GD21-01-037. Gullo and Dixon: supplier data must arrive in an electronic format maintainers can use.
- GD21-02-032. Gullo: integrated data with recorded pedigree; "garbage in, garbage out".
- GD21-15-032. Kovacevic: software used without understanding the model gives mathematically correct but unrealistic answers. This supports the draft rule that "the software carries the method".
- MC15-15-008. McLeod: the human interface is often the only place where the disciplines' products meet.

**Equipment-specific programs (context only)**
- SL12-01-037. Stewart and Lewis: HTRI simulation programs for exchanger design.

---

## D. The recommended tool's Navisworks plugin

Source pointer: `/home/zrb/Projects/mh_navis/plugin/` and `project_spec.md` C1, read only, 2026-12-07. Author's status rule applies: everything in the code, spec or plans is described as a function. [CHECK, for EIC: the spec has a "hide the rest" isolation mode, but the plugin code shows only see-through (ghosting). Verify before the text says the engineer can hide the rest of the model.]

### D.1 What the plugin does for the engineer at the model

**Login and project.** The engineer logs in from a "Mechanical handling" ribbon tab and picks a project. The plugin then shows only the buttons that the person's role allows, so a viewer sees no write commands (`project_spec.md` C1.2, C1.9 items 3, 6; `plugin/src/MhNavis.Navis/Plugin/RibbonDefinition.xaml`). Offshore projects change the measuring and crane functions (see below) (`plugin/CHANGELOG.md` 0.3.5).

**Studies pane.** A docked pane lists the project's studies with filters (active, area, status, free text on study code, description and equipment tag). Drafts and inactive studies are marked. Selecting a study shows all its data: status with its QC revision, weight, size, removal frequency, handling zone, handling, access and doubt texts, its equipment (marked linked or not linked to the model), lifting devices, loose gear, zones, views and pictures. The engineer creates new studies as drafts, edits drafts, sends them to QC, edits the comment, and adds or removes devices. Equipment may be typed as free text and linked later (`plugin/CHANGELOG.md` 0.2.0, 0.3.4, 0.3.5; `plugin/docs/plan.md` §3). "Open in application" jumps from the study to the same study in the web application (`plugin/CHANGELOG.md` 0.3.4).

**Views, screenshots and pins.** *Add view* captures, in one click, the screenshot, the camera, the colour isolation, the selected items and a pin at their centre. The colour key is drawn into the picture. A dialog asks for a caption, whether to upload the picture, whether to keep the colours, and whether this is the main view. *Show view* restores camera, colours and selected items. Choosing a study goes to its main view at once. Items are found again after a model reload, and items that cannot be found are named, never dropped silently. The pins of the selected study's views are drawn in the 3D view (`plugin/CHANGELOG.md` 0.3.0, 0.3.2, 0.3.3; `project_spec.md` C1.10). Local picture files can be added too (`plugin/docs/plan.md` §4).

**Picture overlay (tracing old pictures).** A picture that has no model view, such as a site photo or an older screenshot, can be laid half-transparent over the 3D view. The engineer moves the camera until the model matches, then saves the view to that picture. Placed pictures can be traced again or have their view replaced (`plugin/CHANGELOG.md` 0.3.5; `plugin/src/MhNavis.Navis/Navis/TraceOverlay.cs`).

**Isolation.** *Isolate study* shows the study's equipment in one colour and its lifting devices in another, always together. The rest of the model is ghosted (see-through) or hidden, at the person's choice. A report then says how many items were found, which equipment is not linked, and which model files are not loaded. Ribbon buttons isolate any selection, switch see-through, colour the selection in seven colours and clear the colours. These are temporary overrides, never saved into the model file (`plugin/docs/plan.md` §6; `project_spec.md` C1.6, C1.9 item 7; `RibbonDefinition.xaml`).

**Picking items and model links.** The engineer selects items in Navisworks and links them to an equipment tag or a lifting device. Each link stores the model file, the item's path, its GUID, its name and its display path, so the link survives reloads and federated models. Tag matching is done by a person. The tool also proposes links by AI, which a person confirms before they count (`plugin/docs/plan.md` §5, §8; `project_spec.md` C1.7, C2.5; `plugin/CHANGELOG.md` 0.3.0).

**Lifting device register.** *Add lifting device* creates a device from the selected model items (monorail, davit, pad-eye and so on). Its position is the centre of the selection, and its first view is taken from the current camera. The dialog asks for tag, type (only lifting-device types), safe working load, description, permanent or not, area, location and elevation. The Devices tab lists devices with pictures and views. A click jumps to the device's saved view or position. Devices are edited, never deleted (`plugin/docs/plan.md` §7; `plugin/CHANGELOG.md` 0.3.1–0.3.4).

**Measurements.** *Add measurements* picks the crane centre and the lift point in the model. It writes the horizontal distance and the height difference to the study. Offshore, it takes one click and measures from the chosen pedestal crane, with the nearest crane preselected (`project_spec.md` C1.10 "Measurements"; `plugin/CHANGELOG.md` 0.3.5).

**Crane calculation (onshore).** *Calculate crane* picks the crane centre, the lift point and, if needed, an obstruction point in the model, with temporary markers. The plugin computes boom length, radius and angle and pre-fills the weight from the study. It then goes through the server's candidate cranes and proposes the first whose load chart carries the lift. The engineer accepts it, and the crane becomes a device of the study, with a generated load chart as a study picture. The result is a preliminary lifting capacity calculation, not a lifting plan (`plugin/docs/plans/2026-11-08-crane-calculator.md`; `project_spec.md` C1.11).

**Pedestal crane check (offshore).** For a study in an offshore project the engineer confirms the weight and runs the check against the pedestal crane's radius/capacity bands. The result is OK, NOT OK or incomplete, with the reason. A simple pedestal chart can be generated as a study picture (`plugin/docs/plans/2026-11-20-pedestal-chart.md`; `plugin/CHANGELOG.md` 0.3.5).

**Zones.** A Zones tab lists the project's handling, crane staging and laydown zones with "used by n studies" and the number of devices. *Add zone* saves a zone with its first view from the current camera. The zone pane can show a view, add or replace a view, open the zone in the web application and link a lifting device. On the Studies tab, *Link zones* attaches shared zones to a study (`plugin/CHANGELOG.md` 0.3.6; `project_spec.md` C1.13).

**Generated charts.** Load charts, pedestal charts and pipe weight tables drawn by the server appear in the study's pictures as chart tiles. They open in their own window and can be saved (`plugin/CHANGELOG.md` 0.3.5).

**Duplicate equipment.** Copies selected items in place, in a chosen colour and transparency, with their properties, as a new file in the selection tree. The engineer can then move the copy to try a removal or laydown position. A warning appears when such copies would be lost by saving as NWF (`plugin/CHANGELOG.md` 0.3.7; `plugin/src/MhNavis.Navis/Navis/EquipmentCopier.cs`, `NwfWarning.cs`).

**Working on slow connections.** An optional local copy of the project's studies, zones and thumbnails, synchronised in the background and deleted at sign-out. An update notice shows when a newer plugin version is released (`plugin/CHANGELOG.md` 0.3.5, 0.3.6).

**Feeding task lists, job cards and handling sequences.** Every view, pin, isolation set, device and crane result the plugin saves becomes part of the study. The web application turns the study into the single-study handling sheet, the job card steps and the handling sequence, and links them to CMMS task lists (e.g. SAP PM). The plugin is where the model evidence for those operations is captured (`project_spec.md` C2.6 items 9, 13; `docs/domain/mechanical-handling.md` §2, §5).

### D.2 Data exchanged with the web application (concept level)

- **Reads:** the user's projects and role; project lists (areas, structures, activities, object types, handling and transport classes); studies with their equipment, devices, zones, views and pictures; model links and isolation sets; the lifting device register; crane candidates with full load charts; pedestal crane bands and check results; generated charts; the latest plugin version.
- **Writes:** new and edited studies (drafts), submission to QC, comments; views (camera, isolation, items, pin) and screenshots; model links; devices with position and views; study ↔ device, study ↔ zone and zone ↔ device links; measurements; the crane calculation, the proposal and its acceptance; pedestal chart requests; zones and their views.
- **Never:** recomputing geometry on the server, or asking the user for model file names. Those are filled from the model (`project_spec.md` C1.5, C1.11).

### D.3 Workflow at a model review

1. Open the federated model in Navisworks and log in on the Mechanical handling tab; choose the project.
2. Pick the area under review; filter the studies pane; select a study. The model goes to its main view.
3. *Isolate study*: the item and its devices stand out, the rest ghosted. Check the report for unlinked equipment or files that are not loaded, and link what is missing.
4. For a new item: *New study* (draft), then select the equipment in the model and link it.
5. Walk the removal: *Add view* at each relevant spot (item, lifting point, route, laydown zone), with a caption and the colours kept. Mark the main view.
6. Lifting device: select the monorail, davit or pad-eye and run *Add lifting device*, or link an existing one to the study.
7. Zones: link the study to existing laydown, crane staging or handling zones, or add a new one from the current view.
8. Crane: *Add measurements*, then *Calculate crane* (onshore) or the pedestal crane check (offshore). Accept the proposed crane.
9. Optionally duplicate the item to test a removal path or laydown position.
10. Send the study to QC. Reviewers open it in the web application, or jump back to the same views in the model from the plugin.

### D.4 Navisworks features used or extended (from the code)

- **Plug-in types:** a custom dock pane, a ribbon tab with command handler, a tool plug-in for picking points in the model, and a render plug-in that draws pins over the 3D view (`plugin/src/MhNavis.Navis/Plugin/MhDockPane.cs`, `RibbonCommands.cs`, `PinRenderPlugin.cs`; `Navis/PickPointTool.cs`).
- **Viewpoints:** reads and sets the current viewpoint camera, perspective and orthographic. Views are stored in the tool's database, not as Navisworks saved viewpoints (`Navis/ViewpointMapper.cs`).
- **Selection:** reads the current selection for views, links, devices and zones; clears the selection after colouring (`plugin/CHANGELOG.md` 0.3.5).
- **Item identity and properties:** model path ids, instance GUIDs, display names and class names; property categories copied for duplicates (`plugin/docs/plan.md` §5; `src/MhNavis.Core/Duplication/PropertySelection.cs`).
- **Temporary colour and transparency overrides** for isolation and see-through (`Navis/ColourIsolation.cs`).
- **Bounding boxes** for device positions and pins; **geometry triangles** through the COM API for duplicating items (`Navis/ItemGeometry.cs`).
- **Screenshot generation** with the scene and overlay (`Navis/ViewScreenshot.cs`).
- **Appending a model file** to the document for duplicates (`Navis/EquipmentCopier.cs`).
- **Saved selection sets** are read by a helper that can colour a set; the ribbon no longer offers this (`Navis/SetColouring.cs`; `plugin/docs/plan.md` §6.3).
- Not used: clash detection, TimeLiner, redlines and comments, Navisworks saved viewpoints.

## C. Navisworks

Settled 2026-12-07 (worker D) against Autodesk primary pages.

Tags: **[V]** page fetched and the statement confirmed on it. **[S]** secondary source, search snippet, or an Autodesk page that returned HTTP 403 (www.autodesk.com, forums.autodesk.com). **[B]** inference. **[OLD]** source published before December 2024. The 2025 help set came out in spring 2024, so it counts as [OLD]. All 2025 help citations were re-checked and replaced by the 2026 or 2027 page.

### C.1 What it is and where it sits in a project

**Role.**
- Autodesk describes Navisworks as "project review software for 3D coordination, 4D planning" and visualization. [V] https://aps.autodesk.com/node/3101
- It opens native CAD formats "without having the CAD applications installed". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-1DD9E13D-7FEC-4936-B45E-C59E4A3E96EC.htm
- It does not author the design; it sits downstream of the plant design system and hosts the 30/60/90% model reviews. [B]

**Native formats** (2027 Native File Formats page). [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-C6936A0B-1597-4880-83F9-7041894A4204.htm
- **NWC (cache).** "A cache file is created in the same directory and with the same name as the original file". Navisworks reads the cache "if it is newer than the original file", and converts the source again if it is not. [V]
- **NWF (working file).** It "contains links to the original native files" plus Navisworks data. "No model geometry is saved with this file format." [V] A hidden NWF that goes with a Model Coordination view holds "model appearance settings, search sets, viewpoints, Clash Detective data". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/Open_Models_Addin.htm
- **NWD (published file).** It "contains all model geometry together with Navisworks-specific data, such as review markups", and is "a snapshot of the current state of the model". [V]
- **NWL (new in 2027).** "A simple text file that can be used to load a list of files" (NW-1062). [V] Same page, and https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Release-Notes/files/Navisworks_2027_enhancements.htm
- **Publishing tools.**
  - 2026 added Output > Export Scene > Export NWD, with options such as excluding hidden objects (NW-59749). [V] https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks-Release-Notes/files/Navisworks_2026_enhancements.htm
  - 2026 also added a "Default Format Version" option (NW-58249) [V], and the 2027 Export NWD and Publish dialogs have a "Navisworks Version" field to "select the file format version you want to save the NWD file as". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/Output_Export_NWD.htm ; https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-B32A25FE-9928-4D69-A448-58E0C31A9191.htm
  - 2027 added the command-line switches `-ExportNWD` (NW-60884) and `-Publish` (NW-60013). [V] 2027 enhancements.
- **2027 file format.**
  - An Autodesk forum post says 2027 "has a new file format in order to facilitate the changes added this year". [S] https://forums.autodesk.com/t5/navisworks-forum/product-update-navisworks-2027-what-s-new/m-p/14121733
  - The 2027 fix list refers to "Published 2027 NWD files" (NW-62802). [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Release-Notes/files/Navisworks_2027_fixes.htm
  - So the new format is a new NWD/NWF version, separate from NWL [B]. No Autodesk page says whether older Freedom opens a 2027-format NWD; publishers can save an older version.

**Plant design system routes** (2027 Supported CAD File Formats table). [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-1DD9E13D-7FEC-4936-B45E-C59E4A3E96EC.htm
- **AVEVA E3D/PDMS: RVM.**
  - The reader takes "Binary and ASCII RVM files exported from AVEVA's 3D applications", "Dump Attributes and Data" files (.att, .attrib, .txt) and RVS files. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-8C4487C7-7DD0-457D-BC08-B3628F33C173.htm
  - Attributes on groups are read; "Attributes stored on primitives" are not. No version limits are given. [V] Same page.
- **Hexagon Smart 3D: VUE.**
  - The reader "supports Intergraph files exported from SmartPlant 3D". Properties come from MDB2 or XML files, and scenes can be transformed with IOP files. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/VUE_File_Reader.htm
- **PDS** (.dri), **IFC**, **DWG/DXF**, **MicroStation DGN**, **STEP**, **JT** and **Revit** are in the table. **CATIA V6 (.3DXML)** and **USD** are new in 2027 (NW-62513, NW-61551). [V] Table and 2027 enhancements.
- **AutoCAD Plant 3D.**
  - Plant 3D is not named in the table. It enters through the DWG/DXF reader. [V]
  - Custom objects show as "proxy graphics (wireframe geometry), unless the required OE is installed". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-BA7FE308-D8D8-4723-9804-E70274178C1A.htm
  - That page names no Plant 3D Object Enabler; an Autodesk support article covers Plant 3D objects showing as wireframe. [S] https://autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Navisworks-object-showing-in-wireframe-model-Or-missing-elements.html
  - The 2027 fixes include "Plant 3D properties are now localized" (NW-62492), so 2027 reads Plant 3D properties. [V] 2027 fixes.

**Point clouds.**
- Formats: ASCII (.asc, .txt), Leica (.pts, .ptx), ReCap (.rcs, .rcp). "Native Trimble file format is not supported". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-13CE4AC7-A431-4701-B009-0ECB5687C92D.htm
- The ReCap reader "makes a link to the RCS/RCP file", which loads on demand. Manage and Simulate can embed RCS/RCP when publishing an NWD, and Freedom can open such NWDs. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-7F1C93E2-66A8-4884-85E1-15B180E0C46F.htm
- Clash Detective can test "traditional 3D geometry (triangles), and laser-scanned point clouds", using a "(laser) points" geometry option. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Clash-Detective/files/GUID-36D9904E-12F3-4F82-8DD3-C2103DB0BC29.htm ; https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Clash-Detective/files/GUID-5B9E814A-A77E-45F1-B7C7-14BF67BB75B5.htm

### C.2 Functions for MH reviews

**Clash Detective (Manage only).** "This feature is available for Autodesk Navisworks Manage users only." [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Clash-Detective/files/GUID-36D9904E-12F3-4F82-8DD3-C2103DB0BC29.htm
- **Test types.** The Clash Detective Window page gives plain definitions. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Clash-Detective/files/GUID-5B9E814A-A77E-45F1-B7C7-14BF67BB75B5.htm
  - Hard: "two objects actually intersect".
  - Hard (Conservative): "treated as intersecting even though the geometry triangles do not".
  - Clearance: "within a specified distance of each other"; it "also detects any hard clashes".
  - Duplicates: "identical both in type and position".
- **Tolerance.** The Glossary gives the tolerance-based definitions. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-27EA59E6-1A15-4372-9D7D-90508936B512.htm
  - Hard: an intersection "by a distance of more than the set tolerance".
  - Clearance: "within a distance of less than the set tolerance".
  - Duplicates: same geometry "within a distance of between zero and the set tolerance".
- **Settings.** Link ("to a TimeLiner schedule"), Step (interval size), Self-Intersect; "Hidden items are not included in a clash test." [V] Same Window page.
- **Animated objects.**
  - A clash test linked to an animation highlights "clashes for both static and moving objects during the animation". Autodesk's example is a crane rotating through a building. [V] Overview page.
  - Clash tests run "at specific steps through an animation" to check "animated versus animated or animated versus static" clashes. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-DD38DF54-B0A6-4B80-86D3-D7C70584CCE7.htm
- **Recent changes.**
  - 2026 added default assignee, priority and Resolved By/date [V]; 2027 redesigned the tool, with test folders and multi-test creation [V] (enhancements pages).
- **MH use.** Clearance test of a removal envelope against steel, piping and cable trays; stepped test of the equipment part animated along its removal path; laydown zones and crane footprints as dummy solids. [B]
- **Limits.** Geometry only, no load logic [B]; the animated test checks at step intervals, not continuously [V] (Animate Objects page).

**TimeLiner (4D).**
- **What it does.** Tasks are attached to model items by selection, search, sets or rules. The schedule is imported through Data Sources and refreshed. It exports images or AVI. "Navisworks Freedom can play back simulations once they have been set up." [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Timeliner/files/GUID-96D92B8A-CD9D-4E25-A549-0EB2BF15B5CE.htm
- **Schedule sources** listed in the 2027 help: MS Project 2007–2013, MPX, Primavera PPM 6–8, Primavera P6 (Web Services) and Asta Power Project 11–12. The listed versions are old, but the page is in the 2027 set. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Timeliner/files/GUID-1879F810-B3D3-419A-A138-0D2F02A8BFBA.htm
- **MH use.** Sequencing a shutdown removal (scaffold, isolate, lift out, lay down) with a time-based clash test. [B]

**Animator and Scripter.**
- **Scope.**
  - Keyframes "with linear interpolation between keyframes".
  - Camera, section plane and object animation.
  - Several animations on one object ("moving a crane, and then lifting its arm").
  - Links to TimeLiner and Clash Detective.
  - [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-DD38DF54-B0A6-4B80-86D3-D7C70584CCE7.htm (same text in 2026).
- **Not supported** (same page):
  - "spline or path" animation, and animation of lights. [V]
  - "Real-time collision checking where you turn it on, play an animation and have animation stop when moving object first hits something." [V]
- **Scripter events.** "On Collision - event triggers a script when the camera collides with a specific object". An animated object cannot trigger a script on contact. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-CB862D98-ECDF-409A-B670-BFCC03AA6B4F.htm
- **2027.** Scripter and Animator "are no longer treated as legacy plug-ins" (NW-62106). [V] 2027 enhancements.
- **MH use.** The removal is keyframed (lift, slide out, turn, lower to the laydown zone); a curved route is split into straight steps; contact is found only by the linked, stepped clash test. [B]

**Item Tools: Transform and Hold.**
- The Item Tools tab has Transform, Hold, Appearance and Links panels. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Quick-Start/files/GUID-31D95B7F-A6D0-4ADE-9F58-B56DF366214E.htm
- Hold lets the user "pick up" items that "move with you" during Walk or Pan. Reset Transform puts them back. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-6F10776D-A458-4060-9F1A-CDD6A88CE0F2.htm
- **MH use.** A quick "will it come out" check in a live review [B]; the help is silent on whether a held item collides.

**Measure.**
- Tools: Point to Point, Point to Multiple Points, Point Line, Accumulate, Angle, Area, Single Point, Shortest Distance, Convert to Markup, Clear, and Transform Selected Items. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Freedom/files/GUID-F792FBD7-E753-45B2-99DD-51DFACFD23F7.htm
- 2026 redesign with Save Measurement (NW-59699). [V] 2026 enhancements.
- **MH use.** Headroom under a beam or monorail, minimum gap to steel, hook height; Convert to Markup keeps the evidence. [B]

**Viewpoints, markups, comments.**
- Comments attach to "viewpoints, viewpoint animations, selection and search sets, clash results, and TimeLiner tasks". "When you add a markup, a viewpoint is automatically attached to it." [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-BD49E564-502F-4D57-9F9F-8761E09DF8D9.htm
- Section settings are kept only if "you save the current viewpoint with sectioning enabled". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-661F4DEB-B2C2-458E-9F5C-2892793CFD4B.htm
- **Export.**
  - Image Export writes JPEG, PNG or Windows Bitmap. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-2ABA163B-FDF0-4750-AA21-7BA7E926460A.htm
  - Output > Export Data exports "Clash, TimeLiner, search and viewpoint data". [V] Ribbon reference.
- **MH use.** One viewpoint per removal step or finding, with a markup and a comment. [B]

**Selection and search sets.**
- Selection sets are "static groups of items". Search sets are "dynamic groups" that re-run on a revised model. "It is also possible to export search sets". The page does not say the same for selection sets. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-8FD0DD39-EC51-4C2F-BD60-6F84A3540E52.htm
- **MH use.** A search set such as "all PSVs" or "all exchanger bundles", reused for clash tests, profiles and TimeLiner. [B]

**Properties, DataTools, Property Sets.**
- CAD properties "cannot be edited, with the exception of color, transparency, and links". Custom > Add New User Data Tab adds String, Boolean, Float or Integer properties. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-23C2693B-E459-43CD-A14A-F82A3F959189.htm
- **DataTools.** [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-33F98F81-8B21-4355-A6B4-1F315E3FFA7F.htm
  - Any ODBC database works. Items need "unique identifiers to the data in the database".
  - Connections use SQL statements.
  - Links are saved in NWF/NWD, can be embedded on publish, and can be used in searches and clash criteria.
  - The link name becomes a tab in Properties. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-971088F3-0A5C-4095-A3D7-F802AB76D529.htm
- **Property Sets (2026).** Filter, display and CSV export; "This has replaced the need to create Quick Property definitions". [V] 2026 enhancements.
- **MH use.** DataTools can show weight, handling method or lifting matrix row by tag: the closest native hook to a removal register, but it only displays data and applies no logic. [B]

**Walk and fly.**
- Collision makes the viewer "a collision volume in Walk and Fly modes". Gravity works "in conjunction with Collision". Auto Crouch lets the viewer "crouch under objects that are too low to pass under". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-B9B5164F-C8E9-491E-BDAA-2EC24D858051.htm
- Radius, Height and Eye Offset set the volume. Third Person shows an avatar. [V] Same page.
- In 2026 the Collision settings merged into Edit Viewpoint. [V] 2026 enhancements.
- **MH use.** Walk an access route with a person-sized volume; the cylinder is not a load envelope. [B]

**Sectioning.**
- Up to six planes, which can be linked into a slice. Box mode with move, rotate and scale gizmos. Section planes and boxes can be animated. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-B327300C-E224-41B1-95B8-547A2ED2BD2A.htm ; https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-FACFB100-E8B1-40BE-8A10-7F643907874D.htm
- Freedom has a sectioning topic. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Freedom/files/GUID-661F4DEB-B2C2-458E-9F5C-2892793CFD4B.htm
- **MH use.** Isolate a bay; plan cuts for drop zones and laydown zones. [B]

**Appearance Profiler.**
- Profiles are based on "sets (search and selection) and property values" and colour-code objects. [V][OLD] https://blog.autodesk.io/setting-appearance-profiler-dat-file-via-navisworks-api/
- 2026 redesign (NW-60149). [V]
- 2027 added refresh, reordering of selectors, a count of affected items, a Visibility list ("Hidden, Unchanged, and Shown") and XML import. [V] Enhancements pages.
- **MH use.** Colour by handling method or review status, once those values exist as properties. [B]

**Links.** Item Tools > Links panel [V] (ribbon reference); used to link a datasheet or rigging sketch to the equipment part [B].

**Autodesk Forma / BIM 360 (formerly ACC naming).**
- The Coordination Issues Add-In opens models and views from Model Coordination and syncs issues, including clash issues. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-92D8E626-BB61-4CB8-AA46-D9E5A9517D65.htm ; https://help.autodesk.com/cloudhelp/ENU/Coord-Issues/files/issues-add-ins/Model_Coord_Navis_Issues_Addin.html
- The 2027 help says it supports "Autodesk Forma and BIM 360-based projects", with models in Forma Data Management. The 2026 page said ACC and Autodesk Docs. Navisworks 2020 or later is required. [V] Same 2027 page, and https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks/files/GUID-92D8E626-BB61-4CB8-AA46-D9E5A9517D65.htm
- **Simulate.** If a view's NWF holds clash data and a member saves changes in Simulate, "saving those changes will cause the clash data to be lost". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/Open_Models_Addin.htm
- **Desktop Connector.** "Only NWD files can be opened". [V] Same page.
- **Data Exchange Connector.** Generally available on 1 April 2026 for Manage 2024–2026, with 2027 "Coming soon". [V] https://aps.autodesk.com/node/3917

### C.3 API and plug-in model

**Components.** [V] https://aps.autodesk.com/developer/overview/navisworks-api ; https://aps.autodesk.com/node/3101
- **.NET API**: plug-ins; automation, to "drive the product from outside … invoke plug-ins"; controls, to embed a viewer. "New development should use the .NET API whenever possible."
- **COM API**: "a legacy API", reached from .NET through an interop layer. **NWcreate**: C/C++ for writing models ("geometry, properties, text, viewpoints, selection sets, materials and textures, and lights").
- The SDK installs in the "api\ folder for Autodesk Navisworks Manage and Simulate".
- **Automation.** `NavisworksApplication.AppendFile`, `ExecuteAddInPlugin` and `SaveFile`. [V][OLD] https://blog.autodesk.io/setting-appearance-profiler-dat-file-via-navisworks-api/
- **New in 2026.** `NwdExportOptions`, with `TryExportToNwd()` and `ExportToNwd()`. [V] https://blog.autodesk.io/navisworks-api-introducing-nwdexportoptions-in-navisworks-2026/ (17 Aug 2025)
- In 2026 the Plugin Manager replaced the App Manager. [V] 2026 enhancements.

**Plug-in types** (`Autodesk.Navisworks.Api.Plugins`). The only reference is the 2017 API reference mirror. [S][OLD] https://apidocs.co/apps/navisworks/2017/N_Autodesk_Navisworks_Api_Plugins.htm
- AddInPlugin: a command on an add-ins ribbon tab (current tab name not confirmed).
- DockPanePlugin: a dockable pane.
- CommandHandlerPlugin: commands and custom ribbons.
- EventWatcherPlugin: loaded early, application and document events.
- InputPlugin: mouse and keyboard.
- RenderPlugin: drawing in the view.
- ToolPlugin: input plus render. New in the 2014 API. [V][OLD] https://blog.autodesk.io/navisworks-2014-api-new-feature-toolplugin/

**Custom ribbon.**
- Autodesk's developer blog says the "Ribbon API allows developers to add custom Ribbon (Tab)" through CommandHandlerPlugin, a .xaml layout and attributes. [V][OLD] https://blog.autodesk.io/add-custom-panel-and-button-to-built-in-tab-of-navisworks-ribbon/ (2016)
- The 2018 reference points to the CustomRibbon sample. [S][OLD] https://apidocs.co/apps/navisworks/2018/T_Autodesk_Navisworks_Api_Plugins_CommandHandlerPlugin.htm
- The staff remark ("a bit of trick added for internal use") comes from a 2015 thread about sharing one tab between several plug-ins, not about custom ribbons in general. [S][OLD] https://forums.autodesk.com/t5/navisworks-api-forum/use-same-tab-with-different-plugins/m-p/5762841

**Read and write by area.**

| Area | Read | Write | Tag and source |
|---|---|---|---|
| Model items and properties | ModelItem property categories | Not through .NET. Custom tabs through COM `SetUserDefined` via the bridge. A crash was reported in 2025. | [V][OLD] https://blog.autodesk.io/add-custom-properties-to-all-desired-model-items/ ; [S] https://forums.autodesk.com/t5/navisworks-api/navisworks-25-custom-properties-crashing-com-api/td-p/13122517 |
| Selections and sets | `CurrentSelection`, `SelectionSets.RootItem` | Set the selection; the method for writing sets is not confirmed | [V][OLD] https://blog.autodesk.io/attach-search-or-selectionset-to-a-timeliner-task/ |
| Viewpoints | `SavedViewpoints`, `CurrentSavedViewpoint` | `SavedViewpoints.AddCopy`. Colour overrides are reportedly not stored. | [S][OLD] https://forums.autodesk.com/t5/navisworks-api/save-viewpoint-with-colours/m-p/4976814 |
| Clash | `Document.GetClash()` → `DocumentClash.TestsData` → tests and results | `TestsRunAllTests`, `TestsRunTest`. Result status edits (`TestsEditResultStatus`) and COM-only rules are reported. | [V][OLD] https://blog.autodesk.io/navisworks-net-api-2013-new-feature-clash-1/ ; [S] https://forums.autodesk.com/t5/navisworks-api/create-clash-test-from-search/m-p/5909090 |
| TimeLiner | `DocumentTimeliner` tasks | `TaskReplaceWithCopy`; the task gets a search or set attached | [V][OLD] blog above (attach search) |
| Transforms and colour | – | `OverridePermanentTransform` (additive; internal units feet) and `OverridePermanentColor`. Resets are reported to be unreliable. | [S][OLD] https://forums.autodesk.com/t5/navisworks-api-forum/override-transform-rotation-api/m-p/10847704 |
| Image export | – | .NET `GenerateImage` (section planes reported missing in 2024); COM `lcodpimage` with width and height | [S] https://forums.autodesk.com/t5/navisworks-api-forum/bug-with-function-generateimage-on-navisworks-manage-2024/m-p/13669689 ; https://teocomi.com/image-resolution-of-viewpoints-exported-via-navisworks-api/ |

**Editions and the API.**
- "Navisworks Manage and Navisworks Simulate support apps." [V] https://aps.autodesk.com/app-store/publisher-center/navisworks
- "The .NET API is only compatible within one major version". Use "v22 for Navisworks 2025 binaries, v23 for 2026". So one build per release. [V] Same page.
- **Freedom.** "Navisworks Freedom does not provide support for plug-ins" (2017 reference mirror). [S][OLD] https://apidocs.co/apps/navisworks/2017/87317537-2911-4c08-b492-6496c82b3ed5.htm
  - Current Autodesk pages name only Manage and Simulate [V] (APS pages above); a 2023 thread asks why the API DLL ships with Freedom [S][OLD] https://forums.autodesk.com/t5/navisworks-api-forum/can-we-create-plugin-for-nw-freedom-current-versions-2023-24/td-p/12314079
- **Clash API.** It needs Clash Detective, so it works only in Manage. [B] The reported "exception due to licensing" in Simulate has no source URL; see C.6.

### C.4 Limits for handling work, and what projects do by hand

Autodesk lists none of these as limits. The gaps are [B]; the mechanisms are [V] as cited in C.1–C.3.

1. **No register of removable equipment components.** There is no object type for an equipment part with weight, handling method, lifting points, route and laydown zone. Data enters only as source attributes, user data tabs or DataTools links. [B]
2. **No lifting matrix.** Search sets and profiles can show a classification held elsewhere, but cannot work one out. [B]
3. **No crane or lifting capacity check.** No load charts, radius against capacity, or rigging logic. The Autodesk crane example is a geometric clash. [V] (Clash overview); the gap is [B].
4. **No path animation, and no stop on first contact.**
   - "Spline or path" animation is unsupported. [V] (C.2)
   - There is no real-time collision stop during playback. [V] (C.2)
   - Scripter's On Collision reacts to the camera only. [V] (C.2)
   - Removal routes are built from keyframes and checked by stepped clash tests. [B]
5. **No life-cycle record.** NWD is a snapshot and NWF a link file. [V] There is no asset register, no CMMS (e.g. SAP PM) link and no revision history of handling decisions. Clash status and assignee (2026) are coordination tracking. Format changes (C.1) add a risk for NWDs kept as long-term records. [B]
6. **Freedom reviewers cannot record findings.**
   - "You cannot add any comments, markup annotations or tags in Autodesk Navisworks Freedom". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Freedom/files/GUID-BD49E564-502F-4D57-9F9F-8761E09DF8D9.htm
   - Freedom users "cannot save any selection or search sets". [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Freedom/files/GUID-8FD0DD39-EC51-4C2F-BD60-6F84A3540E52.htm
   - Freedom has no plug-ins. [S][OLD]
7. **Property edits are local.** User data and DataTools do not flow back to E3D, Smart 3D or Plant 3D. [B]

**Done by hand around it** (practice, to be confirmed by the author) [B]: removal register and lifting matrix in Excel keyed on tag, with weights typed from datasheets; screenshots of saved viewpoints with markups pasted into review reports; clash reports archived per review; issue lists in Excel or Forma/BIM 360; one NWD per milestone as the frozen record; dummy envelope solids clash-tested; the preliminary lifting capacity calculation done outside Navisworks with a screenshot as geometric evidence; custom plug-ins to push register data, rebuilt each major release ([V] for the rebuild, APS publisher page).

### C.5 Editions and versions

| Capability | Manage | Simulate | Freedom | Tag and source |
|---|---|---|---|---|
| Open and append CAD, save NWF/NWD | Yes | Yes | Opens NWD, DWF, RCP | [S] https://autodesk.com/support/technical/article/What-is-Autodesk-Navisworks-Freedom (403; date not verified) |
| Clash Detective | Yes | No | No | [V] Clash overview 2027 |
| TimeLiner | Create | Create | Playback | [V] TimeLiner workflow 2027; Simulate [S] compare page |
| Animator, Scripter | Create | Create [B] | Freedom help lists "Object Animation"; Scripter not confirmed | [V] https://help.autodesk.com/view/NAVFREE/2027/ENU/ |
| Quantification | Yes | Yes | No | [S] compare page; Freedom [B] (no topic in Freedom 2027 help) |
| Measure, sectioning, walk and collision | Yes | Yes | Yes | [V] Freedom 2027 topics (measure, sectioning, collision) |
| Comments, markups, tags | Add | Add | View only | [V] Freedom 2027 page |
| Save sets | Yes | Yes | No (uses saved sets) | [V] Freedom 2027 sets page |
| Coordination Issues Add-In | Yes | Partial: saving in Simulate loses clash data | No [B] | [V] Open_Models_Addin 2027; issues integration marketed as Manage [S] compare page |
| .NET/COM plug-ins, Marketplace apps | Yes | Yes | No | [V] APS; Freedom [S][OLD] |

The compare page (https://www.autodesk.com/products/navisworks/compare/compare-products) returned 403. Its snippet lists Simulate as "Model review, Simulation and analysis, Quantification". Manage adds "Coordination and clash detection" and ACC/Revit issues integration. [S]

**Current release and cadence.**
- **Current release.** Navisworks 2027, with 2027 help sets for Manage/Simulate and Freedom. [V] https://help.autodesk.com/view/NAV/2027/ENU/ ; https://help.autodesk.com/view/NAVFREE/2027/ENU/
- **No point update yet.** On 2026-12-07 the 2027 Release Notes index lists only "2027 Release", so no 2027.x update has been published. [V] https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Release-Notes/files/Navisworks_2027_release_notes.htm
- **2027 changes.** Clash Detective redesign, Appearance Profiler changes, NWL, `-ExportNWD`/`-Publish`, CATIA V6/3DXML, USD, and Scripter/Animator no longer legacy. [V] 2027 enhancements. A new file format version. [S] (C.1)
- **2027 fixes.** The fixes page lists 142 numbered fixes. [V] 2027 fixes page. The forum figure "more than 250 resolutions" is [S] only.
- **Release date.** No Autodesk page gives the 2027 release date.
  - Freedom 2027 (2027.24.0.145324) was listed on Chocolatey on 2 April 2026 [S] https://community.chocolatey.org/packages/navfree, so the release was about late March or early April 2026 [B].
  - The APS "coming soon" of 1 April 2026 refers to the Data Exchange Connector for 2027, not to Navisworks 2027 itself. [V] https://aps.autodesk.com/node/3917
- **2026 point updates.** 2026 had 2026.1, 2026.2 and 2026.3. [V] https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks-Release-Notes/files/Navisworks_2026_release_notes.htm ; https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks-Release-Notes/files/Navisworks_2026.3_fixes.htm
- **Cadence.** One major release a year, in spring, named for the next year, with point updates during the year. [B]
  - Chocolatey Freedom package dates: 2022-04 (2023), 2023-04 (2024), 2024-04 (2025), 2025-07 (2026), 2026-04 (2027). Package dates follow the maintainer, not Autodesk. [S] Chocolatey page above.
- **Next work.** An Autodesk post names "Navisworks 2027 Update 1 and Navisworks 2028" as next. [S] forum URL in C.1.

**Freedom.**
- Free viewer, versioned every year, with a 2027 help set [V] https://help.autodesk.com/view/NAVFREE/2027/ENU/. No end-of-life notice was found [B]. Compatibility with 2027-format NWDs is unconfirmed (C.6).

### C.6 Open checks

1. Can Freedom 2026 or older open a 2027-format NWD? Which "Navisworks Version" values do the 2027 Export NWD and Publish dialogs offer? Test with a sample file. This matters for NWDs kept as records.
2. A current statement on plug-ins in Freedom. The only explicit text is the 2017 reference [OLD]. Check the 2026/2027 SDK Developer's Guide.
3. Does Simulate raise a licensing exception when a plug-in calls the Clash API? No source URL was found.
4. Read the compare page (403) to confirm the Simulate rows for TimeLiner, Animator/Scripter and Quantification, and Scripter in Freedom.
5. In the 2027 SDK reference, confirm the plug-in type list, the current add-ins ribbon tab name, the method for writing selection sets, `TestsEditResultStatus`, clash report export, the TimeLiner task methods, `OverridePermanentTransform` units, and the `GenerateImage` overloads.
6. Does a held or transformed item take part in walk collision?
7. Do user data tabs survive a refresh of the source NWC?
8. Is a Plant 3D Object Enabler available for Navisworks 2027? Autodesk support pages returned 403.
9. Current AVEVA and Hexagon export routes and version limits for RVM/ATT and VUE/MDB2. The PDMS 12.0 SP5 claim and the Smart Interop Publisher route were dropped as unsourced or 404.
10. Which clash test types and tolerances apply to point clouds?
11. Which licence (BIM Collaborate / Forma) the Coordination Issues Add-In needs, now that the help uses Forma names.
12. The exact release date of 2027, and whether 2027.1 appears.

## B. The software landscape

Settled 2026-12-07; every source re-checked. Tags: [V] primary page fetched (vendor pages: vendor's claim only); [S] secondary or primary page unreachable; [B] inference. Products are examples, in no order.

Renamed products: former Hexagon plant software is now sold by Octave (Smart 3D → Forte 3D, CADWorx Plant Professional → Forte 3DWorx, Smart Review → Forte Review, HxGN SDx → InConcert Core, HxGN SDx2 → InConcert, HxGN EAM → Attune EAM). [V] https://www.octave.com/products/schematics-3d-modeling/forte/3d ; https://www.octave.com/products/schematics-3d-modeling/forte/review ; https://www.octave.com/products/engineering-information-management/inconcert/core ; https://www.octave.com/products/asset-performance-management/attune/eam

---

### B.1 3D plant design systems and model review viewers

**What it does for MH**
- Clearance volumes can be clashed differently from steel. AVEVA E3D's OBSTRUCTION attribute marks a primitive as "Soft obstruction (access volumes etc.)", "Hard obstruction (vessel 'envelopes' etc.)" or no obstruction. [V] https://help.aveva.com/AVEVA_Everything3D/2.1/DRMPGC/DRMPCM23.08.06.html
- The E3D clash utility distinguishes "between hard and soft clashing items" and ignores any primitive whose obstruction value is set to zero. [V] https://help.aveva.com/AVEVA_Everything3D/1.1/DCFUG/DCFUG13.14.04.html
- Smart 3D (now Forte 3D) documentation reportedly defines a "maintenance envelope" as "a rectangular box around the part for clearance during maintenance operations". [S] snippet; page not renderable: https://docs.hexagonppm.com/r/en-US/Intergraph-Smart-3D-Geometry-Analysis-and-Repair/13.1/g_91030
- Review tools can clash-check an object moved along keyframes, the closest standard feature to a removal-path check. Navisworks object animation is "specified by keyframes with linear interpolation between keyframes" and can be linked to Clash Detective "to run clash tests at specific steps through an animation". [V] https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks/files/GUID-DD38DF54-B0A6-4B80-86D3-D7C70584CCE7.htm
- Autodesk names the use: models "can include the dynamic representation of temporary items, such as work packages, ships, cranes, installations". [V] https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks-Clash-Detective/files/GUID-2BE9E7F0-72A3-47A9-9A53-D775BD9FB9A6.htm
- Linked to an animation, Clash Detective "would automatically highlight clashes for both static and moving objects"; TimeLiner adds "time-based clash checks". Navisworks Manage only. [V] https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks-Clash-Detective/files/GUID-36D9904E-12F3-4F82-8DD3-C2103DB0BC29.htm

**Where it stops**
- Not supported: animation "specified by anything other than objects, for example spline or path", and real-time collision checking that stops the object at first contact. [V] 2026 GUID-DD38DF54 page above.
- It checks a drawn path; it does not find one. [B]
- An envelope reserves space; it does not say what lifts the equipment part or what it weighs, and nothing forces every removable equipment component to have one. [B]
- Clash-free is not lift-feasible: reach, capacity and rigging height are outside the tool. [B]
- Model weights are whole-unit dry or operating weights, not the heaviest maintenance lift (bundle, rotor, motor) plus rigging. [B]

**The gap (by hand or spreadsheet)**
- The register of removable equipment components with maintenance lift weights, linked to tags. [B]
- Drawing envelopes, drop zones, laydown zones and pull spaces, and checking none was missed. [B]
- Building removal animations one by one; turning review comments into handling actions against each item. [B]

**Examples:** design systems: AVEVA E3D Design; Octave Forte 3D (formerly Intergraph Smart 3D); Octave Forte 3DWorx (formerly CADWorx Plant Professional); Bentley OpenPlant Modeler; Cadmatic Plant. Review tools: Autodesk Navisworks Manage; AVEVA Review; Octave Forte Review (formerly Intergraph Smart Review); Cadmatic eBrowser.

**Sources:** inline; OpenPlant [V existence] https://www.bentley.com/en/products/brands/openplant

---

### B.2 Lift planning and crane selection software

**What it does for MH**
- Liebherr states Crane Planner 2.0 gives "Exact load capacities, ground pressures/ground forces and centre of gravity calculations based on original LML and LICCON data of Liebherr mobile and crawler cranes", warns of collisions, and with the Pro licence imports "BIM files (.ifc) and Autodesk 3D files (.dwg)". [V] https://www.liebherr.com/en-gb/mobile-and-crawler-cranes/service/crane-planner-2-0-4284206
- A1A Software, maker of 3D Lift Plan, states its tools "Use OEM lift charts and crane dimensions to support planning", build "lift, jobsite and rigging plans in one place", and select "outrigger pads or mats". [V] https://www.a1asoftware.com/
- 3D Lift Plan states it has "data and graphics for more than 900 cranes", some manufacturer-sponsored (Link-Belt, Manitowoc, Grove). [V] https://www.3dliftplan.com/ (2026-12-07; a trade-press "1,400" is dropped)
- craniMAX states its CRANEbee software searches "over 470 crane models", manufacturer-independent, with 3D results, CAD transfer, a rigging configurator (wire ropes, spreaders, anchor points), ground pressure and mat planning. [V] https://www.cranimax.com/en/
- kranXpert plans crane lifts against load charts. [V] https://www.kranxpert.de/
- Böcker LiftPlanner is for Böcker truck and trailer cranes, using the crane control's load diagrams. [V] https://boecker.de/en/products/details/liftplanner

**Where it stops**
- One lift, one crane, from a known load and position. They do not decide which equipment parts need a crane rather than a monorail, davit or beam clamp. [B]
- Single-OEM tools cover that OEM's cranes only (Liebherr, Böcker, as quoted above). [V]
- Plant geometry comes in as IFC or DWG [V, Liebherr above], without its maintenance data; keeping it current is manual. [B]
- Fixed lifting devices (monorails, davits, padeyes) and the ground transport route are outside scope. [B]

**The gap (by hand or spreadsheet)**
- The preliminary lifting capacity calculation for each crane-handled item: weight, rigging allowance, radius from the crane position, chart capacity, utilisation. Usually a design-stage spreadsheet; the crane owner's lift plan comes later, at execution. [B]
- Crane positions, pads and ground bearing assumptions, kept in step with the plot plan and with weight changes. [B]
- The lifting device schedule (fixed and portable): SWL, coverage, test status. [B]

**Examples:** Liebherr Crane Planner 2.0; A1A 3D Lift Plan; craniMAX CRANEbee; kranXpert; Böcker LiftPlanner.

**Sources:** inline.

---

### B.3 CMMS / EAM

**What it does for MH**
- SAP task lists "describe a sequence of individual maintenance activities which must be performed repeatedly within a company". Three types: equipment, functional location, general. Elements: operations, sub-operations, material components, maintenance packages, PRTs, relationships. [V] https://help.sap.com/saphelp_46c/helpdata/en/c0/04c86a4ebb11d189110000e8322f96/content.htm
- An operation "specifies the time, work center and other control information required for the maintenance task"; "You can describe how the task is to be performed in the operation text." The control key sets internal or external processing, including "whether a purchase order will be created". [V] https://help.sap.com/saphelp_46c/helpdata/en/c0/04c81c4ebb11d189110000e8322f96/content.htm
- PRTs are "the capacities you require to perform an operation at a certain work center"; SAP's examples include "Cranes". Categories: Material, PRT master (other), Document, Equipment; Equipment suits PRTs that "have to be individually maintained". [V] https://help.sap.com/saphelp_46c/helpdata/en/c0/04c8434ebb11d189110000e8322f96/content.htm (fourth category called "Miscellaneous" on [V] https://help.sap.com/saphelp_46C/helpdata/EN/89/a42719461e11d182b50000e829fbfe/content.htm)
- Several PRTs per operation, one PRT on several operations. [V] https://help.sap.com/saphelp_46C/helpdata/EN/5b/ae35634b8611d182ba0000e829fbfe/content.htm ; S/4HANA 1610 routing page: https://help.sap.com/doc/7205b753128eb44ce10000000a174cb4/1610%20002/en-US/9902b753128eb44ce10000000a174cb4.html
- PRT bulk replacement first "generates a where-used list" of task lists using the PRT. [V] https://help.sap.com/saphelp_46c/helpdata/en/c0/04cd8c4ebb11d189110000e8322f96/content.htm
- The maintenance BOM "describes the structure of a technical object" and is used "to assign spares"; task list operations can take materials from the object's BOM. [V] https://help.sap.com/saphelp_46C/helpdata/EN/c4/e51386a2f211d19dae0000e8323350/content.htm
- Maximo: a job plan is "a detailed description of work that is performed for a work order", applied to PM records, routes and work orders. [V] https://www.ibm.com/docs/SSLPL8_cd/com.ibm.mbs.doc/jobplan/t_create_job_plans.html
- "The job plan component can be a task, labor, materials, services, or tools"; a component is copied to the work order only when its conditions are met. IBM's example picks a tool set by pump model. [V] https://www.ibm.com/support/pages/node/216871

**Where it stops**
- No standard field for handling method, device, lift weight or route was found in the pages checked. [B]
- The SAP equipment master is reported to have one Weight field. [S] https://www.slideshare.net/Windux/sap-pmmasterdata It cannot hold dry, operating and heaviest-lift weight at once. [B]
- No geometry: a route or crane position exists only as an attached document. Nothing flags affected task lists after a plant change. [B]

**The gap (by hand or spreadsheet)**
- Converting the handling study into operations, PRTs and documents per removable equipment component, by manual load. [B]
- Creating master records for fixed lifting devices and linking them to the task lists that use them. [B]
- Agreeing a classification or user-field convention for handling data. Operation user fields reportedly exist [S] https://help.sap.com/saphelp_erp60_sp/helpdata/en/84/dfb65334e6b54ce10000000a174cb4/content.htm (page did not render).

**Examples:** SAP S/4HANA Asset Management (PM); IBM Maximo; IFS; Oracle EAM; Infor EAM; Octave Attune EAM (formerly HxGN EAM).

**Sources:** inline. See B.7.

---

### B.4 Document and engineering data management

**What it does for MH**
- Keeps handling study, certificates and drawings under revision control. [B]
- AVEVA states Asset Information Management "can report on the quality, consistency, and completeness of data" and checks "flag missing or non-conforming deliverables" before handover; its Information Standards Manager imposes "(CFIHOS, ISO 15926, ISO 14224, etc.)". [V] https://www.aveva.com/en/products/asset-information-management/
- Octave describes InConcert Core (formerly HxGN SDx) as "a SaaS and on-premise solution for asset lifecycle management". [V] https://www.octave.com/products/engineering-information-management/inconcert/core
- Oracle states Aconex "is part of Oracle's common data environment (CDE)". [V] https://www.oracle.com/construction-engineering/aconex/
- Oracle P6 Work Products and Documents "enables you to catalog and track all project-related documents and deliverables" and assigns them to activities. [V] https://docs.oracle.com/cd/F88968_01/client_help/en_US/work_products_and_documents.htm

**Where it stops**
- They check that a deliverable or attribute exists, not that the handling solution is right. [B]
- No handling attribute in the handover specification means none delivered. [B]

**The gap (by hand or spreadsheet)**
- Writing tag-level handling data (lift weight, method, device) into the information requirements. [B]
- Linking each removable equipment component's handling sheet to its tag so it can be found from the CMMS. [B]

**Examples:** AVEVA Asset Information Management; Octave InConcert / InConcert Core; Bentley ProjectWise and AssetWise; Oracle Aconex; Siemens Teamcenter (CFIHOS handover blog, 2021 [V] https://blogs.sw.siemens.com/teamcenter/asset-information-handover-and-cfihos).

**Sources:** inline.

---

### B.5 Laser scanning and point clouds

**What it does for MH**
- Checks brownfield routes and crane positions against the plant as built. [B]
- Navisworks Manage can "conduct clash tests between traditional 3D geometry (triangles), and laser-scanned point clouds". [V] https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks-Clash-Detective/files/GUID-36D9904E-12F3-4F82-8DD3-C2103DB0BC29.htm
- Leica states Cyclone 3DR finds clashes between models and that BIM Inspection "compares as-built conditions captured through reality capture with the original design models". [V] https://leica-geosystems.com/products/laser-scanners/software/leica-cyclone/leica-cyclone-3dr/powerful-bim-analysis
- Registration is a separate product, Cyclone REGISTER 360 PLUS ("Point Cloud Registration Software"). [V] https://leica-geosystems.com/products/laser-scanners/software/leica-cyclone/leica-cyclone-register
- CloudWorx plug-ins: AutoCAD, BricsCAD, Navisworks, Revit, Ultimate, Viewer. [V] https://leica-geosystems.com/products/laser-scanners/software/leica-cloudworx A legacy PDMS version page offers "clash checking & reporting". [V] https://leica-geosystems.com/products/laser-scanners/software/leica-cloudworx/leica-cloudworx-pdms

**Where it stops**
- A point cloud has no objects, tags or weights. It shows obstacles, not what is removable. [B]
- Temporary items need interpretation; raw clash hits are judged by hand; a scan is a snapshot. [B]
- Combining object animation with point cloud clash in one test was not confirmed. [B]

**The gap (by hand or spreadsheet)**
- Choosing which areas to scan for handling (routes, crane pads, drop zones) before brownfield FEED. [B]
- Measuring clear heights, door and route widths into a route register. [B]
- Modelling removal envelopes as solids to clash against the scan; re-scanning after modifications. [B]

**Examples:** Leica Cyclone REGISTER 360 PLUS, Cyclone 3DR, CloudWorx; Autodesk ReCap with Navisworks; FARO SCENE; Trimble RealWorks.

**Sources:** inline.

---

### B.6 Simulation, VR and digital twins

**What it does for MH**
- VR lets maintainers judge access at full scale. In one oil and gas review (contractor's article, 12 May 2021) nine O&M staff "identified 32 actionable improvements or defects in the approved design"; "15 items would not have been identified during a conventional 3D model review". Two valve-access findings were resolved by "Add monorail and electric hoist" (USD 50K each, as stated). [V] https://kentplc.com/news-insights/delivering-real-value-with-virtual-reality
- Cognite states that an operator (named in the vendor's customer story) linked "equipment tags to 3D models of the installations", "reducing the time needed to perform scheduled maintenance on multiple valves". [V, vendor customer story] https://www.cognite.com/en/customers_stories/dataops-oil-gas-3d-visualization
- Bentley states PlantSight can "Consolidate 1D schematics, 2D drawings, and 3D models from multiple sources" and uses "an out-of-the-box ISO 15926 compliant schema". [V] https://www.bentley.com/products/plantsight

**Where it stops**
- VR shows reach and headroom, not loads or device ratings; findings depend on who attends. [B]
- No twin platform checked ships a handling data model (removable equipment component, method, device, route); it would be custom attributes. [B]
- Full lift-sequence simulation (rigging, tilt, hand-over) is not standard. [B]

**The gap (by hand or spreadsheet)**
- Writing handling scenarios for VR and recording findings against tags. [B]
- Feeding handling data into the twin per tag, the same gap as B.3 and B.4. [B]

**Examples:** Autodesk Workshop XR [S, page refused fetch] https://www.autodesk.com/eu/products/workshop-xr ; Cadmatic eBrowser with a VR headset (customer story [V] https://cadmatic.com/?p=2282); HTC VIVE Business [V existence] https://business.vive.com/us/verticals/heavy-industry/ ; Cognite Data Fusion [V] https://www.cognite.com/en/product/cognite_data_fusion_industrial_dataops_platform ; Bentley PlantSight and iTwin; Kongsberg Kognitwin [V existence] https://www.kongsbergdigital.com/products/kognitwin ; AVEVA and Octave twin offerings.

**Sources:** inline.

---

### B.7 Task lists and job cards

Here handling decisions reach the crew or are lost. The software offers several places for them, none made for them.

**What a task list or job plan holds**
- SAP PM: *equipment* and *functional location* task lists belong to one object; *general* task lists are templates applied through maintenance items. Each holds operations (work centre, time, control key, text), PRTs (examples include "Cranes") and BOM components. [V] B.3 pages.
- Maximo job plan: tasks, labor, materials, services, tools; conditions decide what is copied to the work order. [V] https://www.ibm.com/support/pages/node/216871

**Where handling data can sit (none is a dedicated field)**
- *As its own operation:* "Rig and lift bundle to laydown zone L2 with 50 t crane at position C3", with the rigging crew as work centre and a duration. Operation text holds method, lift weight and the handling study reference. [V mechanism; B use]
- *Crane hire as external processing:* an external-processing control key can create a purchase order for crane and crew. [V mechanism, B.3; B use]
- *Lifting devices as Equipment PRTs or Maximo tools:* a lifting beam, chain block or bundle extractor with its own inspection history; certification can be checked before release. [V mechanism; B use]
- *Handling documents as Document PRTs:* handling sheet, rigging sketch, preliminary lifting capacity calculation, route drawing. [V mechanism; B use]
- *Where-used:* if devices are PRTs, a where-used list finds every task list relying on a removed or re-rated device. [V] B.3
- *Structured values:* classification or user fields, by local configuration only. [B]

**How shutdown job cards and work packs are built**
- Typical flow: worklist from CMMS notifications and orders; job list frozen under change control; work packs with drawings, tools, materials, safety and QA/QC steps; one schedule, often Primavera P6, linked to the ERP/CMMS. [S, workflow-software vendor guide] https://kissflow.com/workflow/shutdown-turnaround-management-software/
- A 2005 refinery turnaround (1,341 SAP PM work orders) linked SAP and Primavera because manual updates were costly and soon outdated. [S, trade press] https://www.plantservices.com/articles/2006/248/
- Prometheus Group states its STO tool "evaluates and ranks work package templates by best fit for equipment type and job, then auto-populates activities, resources, materials, and crew sizes"; connects to SAP PM, Maximo and electronic permitting; and "pushes updates back to P6 automatically". [V] https://www.prometheusgroup.com/solutions/shutdown-turnaround-and-outage
- The same page does not mention cranes, lifting, rigging or scaffolding. [V, absence on page]
- IAMTech states iPlan4.0 generates "structured work packs embedding labour steps, materials, isolations, permits", location details and QA requirements, with integrations to SAP, Maximo, IFS and Primavera P6. [V, vendor brochure] https://a.storyblok.com/f/296304157655942/x/140a55ea68/iamtech-iplan4-0-sto-brochure-2026.pdf
- Other STO suites: Cleopatra Enterprise, Massetic STOP4, MobideoSTO. [S] https://kissflow.com/workflow/shutdown-turnaround-management-software/ ; https://reliamag.com/topics/guides/best-shutdown-turnaround-sto-software
- P6 activities carry steps (weighted for physical percent complete, with user-defined fields) and Global, EPS or Project activity codes. [V] https://docs.oracle.com/cd/F88968_01/client_help/en_US/activity_steps.htm ; https://docs.oracle.com/cd/G18294_01/p6help/en/46503.htm A lift becomes a step or a separate activity with a crane resource and a "heavy lift" code. [B]

**What is done by hand**
- The planner reads the MH study or handling sheet, if found, and types the rigging and lifting steps into operation text. [B]
- Cranage and rigging needs are pulled from each job card into a crane schedule and lift list; crane positions and SIMOPS are deconflicted on the plot plan, outside the tool; crane resources are loaded into P6. [B]
- Lifting devices are checked for certification and booked; the crane owner's lift plans and lifting permits are prepared separately and attached. [B]
- Corrections after the turnaround (heavier bundle, new crane position, blocked route) rarely flow back to the task list, work pack template or MH study. [B]

---

### B.8 Standards and data exchange

| Standard | Title | Edition | Publisher | Relevance to MH data | Tag | URL |
|---|---|---|---|---|---|---|
| ISO 14224:2016 | Petroleum, petrochemical and natural gas industries — Collection and exchange of reliability and maintenance data for equipment | Ed. 3, 2016-09 (corrected 2016-10); confirmed 2022 (stage 90.93) | ISO/TC 67 | Taxonomy (cl. 8.2), equipment, failure and maintenance data (9.4–9.6), Annex A "Equipment-class attributes" (pp. 46–175). Excludes "complete equipment data sheets". Maintainable item level fits removable equipment components [B]. | [V] record and exclusion; [V] TOC | https://www.iso.org/standard/64076.html ; TOC: https://www.din.de/de/mitwirken/normenausschuesse/noeg/veroeffentlichungen/wdc-beuth:din21:263246508/toc-2581490/download |
| ISO 15926-1:2004 | … Integration of life-cycle data for process plants including oil and gas production facilities — Part 1: Overview and fundamental principles | Ed. 1, 2004-07; confirmed 2019; under review (90.60) | ISO/TC 184/SC 4 | Overview of the series. | [V] | https://committee.iso.org/standard/29556.html |
| ISO 15926-2:2003 | … Part 2: Data model | Ed. 1, 2003-12; confirmed 2023; "to be revised" (90.92); ISO/AWI 15926-2 approved 2025-11-10 | ISO/TC 184/SC 4 | Could carry handling attributes as reference data; defines none [B]. | [V] | https://committee.iso.org/standard/29557.html ; https://committee.iso.org/standard/93280.html |
| ISO 15926-100:2026 | … Part 100: Vocabulary | Ed. 1, 2026-06; already "to be revised" (90.92), ISO/AWI 15926-100 under development | ISO/TC 184/SC 4 | Terminology only. | [V] | https://committee.iso.org/standard/89678.html |
| CFIHOS | Capital Facilities Information Handover Specification (C-TP-001, C-SP-001, Data Dictionary C-DM-002, CORE/EXTENDED RDL C-ST-001) | V2.0, "November 2025 – Major release: Version 2.0 with Extended RDL"; previous V1.5.1, V1.5, V1.4.1 | IOGP JIP36 ("JIP36 is managed by IOGP") | RDL v2.0 has "dry weight" ("excluding any operating or process fluids"), "operating weight" ("including process fluids etc."), "shell dry weight", "total weight", and crane "onboard lift capacity"/"offboard lift capacity". No lifting method, lifting device, bundle weight or removal route property seen [B; list completeness not confirmed]. Which classes carry dry weight: third-party mirror only [S]. | [V] | https://www.jip36-cfihos.org/cfihos-standards/ ; https://posccaesar.org/cfihos/v2.0/CFIHOS-40000494 ; …-40000516 ; …-40000664 ; mirror [S]: https://cfihos.kraken.im/properties/dry-weight |
| DEXPI | DEXPI Specification (Data Exchange in the Process Industry) | 2.0.1, released 30 September 2026, replaces 2.0 | DEXPI e.V. | "The current focus … is on the exchange of piping and instrumentation diagrams (P&IDs)". Tag and equipment lists only for MH [B]. | [V] | https://dexpi.org/ ; https://dexpi.org/dexpi-2-0-1-specification-published-the-update-replacing-dexpi-2-0/ |
| ISO 16739-1:2024 | Industry Foundation Classes (IFC) for data sharing in the construction and facility management industries — Part 1: Data schema | Ed. 2, 2024-03; replaces 2018 | ISO/TC 59/SC 13 | Route for plant geometry into crane tools (B.2) [B]. | [V] | https://committee.iso.org/standard/84123.html |
| ISO 19650-1:2018 | Organization and digitization of information about buildings and civil engineering works, including building information modelling (BIM) — Information management using building information modelling — Part 1: Concepts and principles | Ed. 1, 2018-12; confirmed 2024; "to be revised" (90.92); to be replaced by ISO/DIS 19650-1 | ISO/TC 59/SC 13 | Information-requirements pattern could carry handling data [B]. Building scope. | [V] | https://committee.iso.org/standard/68078.html |
| IEC 81346-1:2022 | Industrial systems, installations and equipment and industrial products — Structuring principles and reference designations — Part 1: Basic rules | Ed. 2.0, 2022-03-30; stability date 2030; replaces 2009 | IEC (also on ISO catalogue, ISO/TC 10) | Consistent identifiers for equipment and equipment parts across model, CMMS and MH register [B]. | [V] | https://webstore.iec.ch/en/publication/64021 ; https://committee.iso.org/standard/82229.html |
| NORSOK Z-018:2019 | Supplier's documentation of equipment | Ed. 1, published 10 November 2019; replaces 2013; corrigendum AC:2022 | Standards Norway | Possible lever to require weights, lifting points and handling instructions from suppliers; content not read [B]. | [V] record | https://online.standard.no/en/norsok-z-018-2019 |
| NORSOK Z-008:2024 | Risk based maintenance and consequence classification | Ed. 1.0, published 20 December 2024; replaces 2017 | Standards Norway | Criticality decides which maintenance tasks exist, hence which items need handling [B]; content not read. | [V] record | https://online.standard.no/en/norsok-z-008-2024 |

---

### B.8a ISO 15926 / PCA reference data library: handling-related items (refcheck, 2026-12-07)

Queried live through the PCA legacy RDL SPARQL endpoint (https://data.posccaesar.org/rdl/fuseki/rdl/sparql). This RDL "extends ISO 15926-4 reference data". Each item page is https://data.posccaesar.org/rdl/<ID>. The ISO 15926-2 types come from the RDL record. The status and definition quotes were read on the item pages. Cite the source as "the PCA reference data library", because it is not settled whether these items sit in ISO/TS 15926-4:2024 core or only in the PCA extension.

| ID | Label | ISO 15926-2 type | Status | Definition / note | Tag | URL |
|---|---|---|---|---|---|---|
| RDS402389 | UPPER LIMIT MAINTENANCE WEIGHT | single property dimension | Qualified | "the maximum allowed weight for a equipment in a maintenance operation" (sic) | [V] | https://data.posccaesar.org/rdl/RDS402389 |
| RDS403874 | ROTOR ASSEMBLY WEIGHT | single property dimension | Recorded |  | [V] | https://data.posccaesar.org/rdl/RDS403874 |
| RDS15379445 | CENTRE OF GRAVITY | class of functional object | Qualified |  | [V] | https://data.posccaesar.org/rdl/RDS15379445 |
| RDS14134345 | X COORDINATE FOR CENTRE OF GRAVITY RELATIVE TO LOCAL DATUM POINT | single property dimension |  | There are Y and Z siblings, and estimated, calculated and weighed variants. | [V] | https://data.posccaesar.org/rdl/RDS14134345 |
| RDS358334 | DRY WEIGHT | single property dimension |  | Also weighed dry, operating and shipping weights; e.g. WEIGHED DRY WEIGHT RDS14132365 | [V] | https://data.posccaesar.org/rdl/RDS358334 |
| RDS14660400 | EQUIPMENT REMOVAL NEED INDICATOR | document definition | Recorded | "whether a task on a part requires the equipment to be removed from the spot or not" | [V] | https://data.posccaesar.org/rdl/RDS14660400 |
| RDS1465580191 | INSTALLATION AND REMOVAL PROCEDURE REFERENCE | class of relationship with signature |  |  | [V] | https://data.posccaesar.org/rdl/RDS1465580191 |
| RDS1323370681 | MECHANICAL HANDLING REFERENCE DATA ITEM | class | Incomplete (2010) | "referenced by the mechanical handling discipline" | [V] | https://data.posccaesar.org/rdl/RDS1323370681 |
| RDS9662237 | LIFTING | class of activity |  |  | [V] | https://data.posccaesar.org/rdl/RDS9662237 |
| RDS17985869 | WEIGHT DATA SHEET | class of information object |  |  | [V] | https://data.posccaesar.org/rdl/RDS17985869 |
| RDS1323371531 | MECHANICAL HANDLING EQUIPMENT CLASS |  |  |  | [V] | https://data.posccaesar.org/rdl/RDS1323371531 |
| RDS1287852211 | LIFTING APPLIANCE |  |  |  | [V] | https://data.posccaesar.org/rdl/RDS1287852211 |

- **Not found** in the legacy RDL: lifting method, lifting point or padeye attribute, removal route, laydown zone [V: queried, no match].
- **PCA PLM-RDL v0.9.1** (https://rds.posccaesar.org/): device classes only (Lifting Device, Crane, overhead, monorail, pedestal and mobile cranes, hoist, winch) and generic mass quantities. No handling properties [V].
- **Keep CFIHOS separate** (B.8 above): dry and operating weight, and crane onboard and offboard lift capacity.
- **Consequence for Ch. 9:** "no exchange standard defines a *complete* handling attribute set". The PCA RDL defines maintenance weight, CoG and a removal-need indicator, but no method, device assignment or route. Reference entry: POSC Caesar Association, *PCA Reference Data Library*, https://data.posccaesar.org/rdl/ (accessed 2026-12-07).

### B.9 Cross-cutting gaps

- **No category owns the register of removable equipment components** (lift weight, method, device, route); it lives in a spreadsheet or report. [B]
- **No standard handling attribute set.** CFIHOS defines dry, operating and total weight and crane lift capacities [V, B.8], and ISO 14224 excludes data-sheet data [V, B.8]; no lifting method or device property was found [B].
- **Heaviest maintenance lift is not dry weight.** The figure that sizes a monorail or crane is often a sub-item (bundle, rotor, motor) plus rigging; no class library checked defines it. [B]
- **Fixed lifting devices fall between tools.** Nothing links a device's rated load and coverage to the items it serves. [B]
- **Route and laydown zone data has no home**: drawings or volumes, not managed objects. [B]
- **No change trigger.** A modification that blocks a route or removes a monorail flags nothing in any system; PRT where-used [V, B.7] helps only where devices are PRTs. [B]
- **Handover is document-level.** The MH study goes over as a report; handling steps reach task lists and job cards only as free text. [B]

---

### B.10 Open checks

1. ISO 14224 Annex A: crane class? weight or handling attributes? Nine-level names (cl. 8.2): secondary only.
2. CFIHOS V2.0 RDL (C-ST-001): search the full file for lifting, SWL or maintenance-weight properties; confirm which classes carry dry weight (official download refused automated fetch).
3. ISO/TS 15926-4:2024: edition not verified; left out of the table.
4. ISO 16739-1:2024 = IFC 4.3: not stated on the ISO record; confirm on buildingSMART.
5. NORSOK Z-018 and Z-008 contents (vendor weights, centre of gravity, lifting points).
6. Smart 3D / Forte 3D "maintenance envelope" definition and whether envelopes take part in clash.
7. SAP: equipment Weight field; operation user fields; confirm the 4.6C facts in current S/4HANA help.
8. Maximo: document attachment at job plan or task level.
9. Navisworks: object animation and point cloud clash in one test.
10. Features of AVEVA Review, Octave Forte Review, Autodesk Workshop XR, FARO SCENE, Trimble RealWorks.
11. The Cognite story names an operator; decide whether a customer name may appear in the book.
12. Absence findings rest on the pages checked, not exhaustive searches.

## Author's practice: firm study documents (settled 2026-12-07)

Source: the author's practice documents (APD), project deliverables written by him and his colleagues at his firm. They are "not perfect" (author, 2026-12-07). They went through A+B → C → D extraction; the scratch copies are not tracked. Client, firm, site and project names and codes are removed. **Every number is a project value; the author must confirm it before it becomes his rule.** The manual handling threshold is W1 below 25 kg (author: "it's an old tree, threshold was still higher. 25Kg is the correct").
Locator keys: DT decision tree annex; REV review annex; LAY layout annex; CP change proposal; OBS observations report; MR maintainability report; MHS-PDF handling study r2; MHS-R0 handling study r0; MHS-AD handling study r2 (author's draft). Item IDs are the settled unit IDs.

### U1: decision tree, review and layout annexes, observations report, change proposal: Deliverable structure

- [U1-030] (ch: 6,9) (loc: LAY p. 1) Layout annex: grey plot plan; each finding's REF in a coloured box at the margin with a leader line to the item; colour = grade (green B, yellow C, orange D, red F); section insets at the top for elevated items. No legend on the drawing. — use: Ch. 6 figure type "maintainability heat map on the plot plan"; Ch. 9 software output. — review: A+B

### U1: decision tree, review and layout annexes, observations report, change proposal: Gaps or weaknesses noticed

- [U1-095] (ch: 6,9) (loc: LAY p. 1 vs REV p. 1) Layout colours disagree with the register: M05 red (REV B), M08 yellow (REV B), M29 yellow (REV D). M15, M16, M17, M27, M28 and all valve rows are missing from the layout. — use: generate the location map from the register (Ch. 9 argument). — review: A+B

### U1: decision tree, review and layout annexes, observations report, change proposal: Methods and logic

- [U1-014] (ch: 6,9) (loc: DT p. 2 vs p. 3) The annex holds two versions of the rotating tree: p. 2 has the redundant-pair questions in both "evaluate both branch" legs, p. 3 has none; logic and marker numbers are otherwise the same. Which is the later version is not stated. — use: evidence of method refinement; Ch. 9 argument that the tree should be versioned data. — review: A only, confirmed (B-085 "layout only" corrected)

### U2: maintainability report (site survey of a built plant): Deliverable structure

- [U2-031] (ch: 6,9) (loc: MR p. 10, §2) Two-layer reporting: a comprehensive annex table holds all assessed items; the body reports only non-conforming ones. — use: register plus exceptions (Ch. 6); data model hint for Ch. 9. — review: B only, confirmed
- [U2-032] (ch: 6,9) (loc: MR p. 11–47) One-page finding sheet: maintainability score (with optional "+"); finding ID (M-nn for equipment, V-nn for valves); tags involved; item description and location; THEORETICAL MINIMUM (how this item type in this position should be removed or maintained; on many pages it starts with the position class OTG / USKY / LxC); MAINTAINABILITY NON-CONFORMITY (what prevents it on site); PHOTOS (contact sheet; high-resolution photos in a folder named by the finding ID). — use: finding-sheet template for Ch. 6 ("expected versus found") and fields for the Ch. 9 software data model (ID, grade, improvement flag, tags, position class, TM, non-conformity, photos). — review: A+B (position-class detail B only, corrected by D: stated on many pages, not all)

### U2: maintainability report (site survey of a built plant): Terms

- [U2-094] (ch: 6,9) (loc: MR p. 10–47) Finding IDs M-nn (equipment) and V-nn (valves); photo folders named by finding ID. — use: numbering convention for review findings (Ch. 6) and software (Ch. 9). — review: A+B

### U3: mechanical handling study r2: Deliverable structure

- [U3-037] (ch: 7, 9) (loc: MHS-PDF pp. 2–4) Table of contents: 1 Scope (general, disclaimer); 2 The plant (scope list); 3 Tools and procedures (lifting procedure; safety procedures; work safety in handling and in lifting); 4 Crane positioning, storage and transportation areas; 5 Material handling procedures (one subsection per item); 6 In-situ maintenance (monorails; methods; limitations); 7 References; 8 List of figures; 9 List of lifting tools. — use: reference outline for a mechanical handling study (Ch. 7) and the report generator (Ch. 9). — review: A+B
- [U3-042] (ch: 4, 5, 9) (loc: MHS-PDF pp. 91–92) "List of lifting tools" annex with three tables. (a) Lifting means: type, nominal capacity "at least", items served (forklift 3.5; cranes 60/150/230/450/700 t). (b) Slings: quantity, capacity, length, material, usage. (c) Special equipment with required characteristics: spreader beam 60 t, protective sleeves 40 mm × 1500 mm, H-spreader 100 t, 4 swivel rings at 40 t, motorised winch 50 t horizontal, spreader 3.5 t, jib cranes 3 t at 1.5 m and 1.1 t at 2 m (project values). — use: table template for a consolidated mobilisation list (Ch. 5, Ch. 7); a natural software output, aggregating per-item device needs (Ch. 9). — review: A+B (values from B, checked)

### U3: mechanical handling study r2: Gaps or weaknesses noticed

- [U3-084] (ch: 7, 9) (loc: MHS-PDF pp. 19–20, 30, 38, 45, 52–53, 55, 57, 60, 64–65, 69, 76, 82–83) Copy-paste errors. "Using the crane lift the gearbox in operating position" appears in the PSV, vacuum group, gland condenser, roof and enclosure preambles. "Lift the generator" appears in the pump and console preambles, though those items use a forklift. The close-out check "painting of the gearbox and couplings" appears for every item. The condenser lists "steel ropes… for the generator". The gland condenser shed opening says "to access the vacuum group". — use: Ch. 7 trap (adapt template text per item); Ch. 9 argument for generated, item-specific task lists. — review: A+B
- [U3-086] (ch: 7, 9) (loc: MHS-PDF pp. 2–4, 11, 46, 78–79, 88–90) Editorial defects. Broken cross-references ("Error! Reference source not found.") make the vacuum group and roof data untraceable. The list of figures mixes "Figure 5-x" and "6-x", and gives the sling-tension chart as "Figure 4-1" (Figure 3-1 in the body), the same number as the plant layout. Under §5.3.3 "Gearbox handling" there is only one sentence; all the handling text sits under §5.3.4 "Shed opening". — use: Ch. 9 argument for tool-managed references and numbering; traceability check before issue. — review: A+B
- [U3-087] (ch: 5, 9) (loc: MHS-PDF pp. 22, 39–40, 46, 91–92) Item sections and the annex do not match. The H-spreader (100 t) and swivel rings (4 × 40 t) have capacities only in the annex. The protective sleeves are "40 mm and 50 mm diameter" in the turbine section but "thickness 40 mm" in the annex. The balancing sling (5 t, 18 m) and the vacuum-group spreader (6 t, 6 m) do not show in the annex as extracted. One sling row carries chapter numbers in the item name. The tables are partly garbled in extraction. — use: Ch. 5 consistency check between item sections and the summary; Ch. 9 automatic aggregation. — review: corrected by D (A-082 extended)

### U4: mechanical handling study r0: Deliverable structure

- [U4-029] (ch: 7, 2, 9) (loc: MHS-R0 Table of Contents) Outline of the r0 study: 1 Scope of the document (1.1 General, 1.2 Disclaimer); 2 The plant (scope item list, combination rule); 3 Tools and procedures (3.1 Lifting procedure; 3.2 Safety procedures with 3.2.1 Work safety during mechanical handling and 3.2.2 Work safety during lifting operations); 4 Crane positioning, storage and transportation areas (4.1–4.3); 5 Material handling procedures, one subsection per item; 6 References; 7 List of figures; 8 List of lifting tools. — use: Ch. 7 / Ch. 9 outline of a shutdown-oriented handling study for one package; compare with the FEED-stage study and later revisions to show the life cycle. — review: A+B
- [U4-030] (ch: 7, 9) (loc: MHS-R0 §5 intro and §5.x) Per-item section layout: producer and machine type; physical parameters (weight, L, W, H, each with a bracketed source reference; sub-assemblies such as rotor or cooler listed separately); lifting equipment (crane block per U4-002, slings, special gear, figure triplet); shed opening; handling steps (numbered, a photo or model view per step); reassembly (preamble + steps); checks. The §5 intro states the logic: introduction / mechanical disassembly incl. piping removal / mechanical assembly incl. piping reinstatement. — use: Ch. 7 item-procedure template; Ch. 9 data model (fields per item). — review: A+B
- [U4-031] (ch: 5, 4, 9) (loc: MHS-R0 §8 List of lifting tools, TOC p. 88) Lifting-tools annex in three tables: (1) lifting means — type, minimum nominal capacity, items served (forklift 3.5 t; cranes 60 / 150 / 230 / 450 / 700 t); (2) slings — quantity, capacity, length, material, usage; (3) special equipment — item, characteristics (spreader beam 60 t; protective sleeves 40 mm × 1500 mm; H-spreader 100 t; four swivel rings 40 t; motorised winch 50 t horizontal; spreader 3.5 t; jibs 3 t at 1.5 m and 1.1 t at 2 m from the forklift mast). Project values; author to confirm before use as his rule. — use: Ch. 5 table template "lifting tools register" feeding procurement and the shutdown plan; Ch. 9 software output generated from item records (see U4-075 for the inconsistencies). — review: A+B
- [U4-036] (ch: 7, 9) (loc: MHS-R0 §5.x physical parameters; §6 References) Every physical parameter carries a bracketed reference to its source (OEM drawing, data sheet, vendor manual, crane load chart); the reference table lists them. — use: Ch. 7 / Ch. 9 traceability requirement: every weight and dimension tied to a source document (a field in the tool). — review: A+B

### U4: mechanical handling study r0: Gaps or weaknesses noticed

- [U4-068] (ch: 7, 9) (loc: MHS-R0 §5.1.4, §5.5.5, §5.6.2, §5.7.3, §5.7.5, §5.8.4, §5.9.6, §5.10.5, §5.10.6) Copy-paste errors: "Using the crane lift the gearbox in operating position" in the PSV, vacuum group, gland condenser, roof and acoustic enclosure reassembly preambles; "lift the generator" in the condensate pump and lube oil console preambles (forklift items); "painting of the gearbox and couplings" in every close-out check; condenser steel ropes "for the generator"; gland condenser shed opening says "To access the vacuum group". — use: Ch. 7 review checklist; Ch. 9 argument for item sections generated from structured data, not copied boilerplate. — review: A+B
- [U4-069] (ch: 7, 9) (loc: MHS-R0 §3.1, §5.5.1, §5.10.1, §7 List of figures) Broken cross-references ("Error! Reference source not found.") in place of source citations for vacuum group and roof data. Figure numbering is inconsistent: the sling-tension caption is "Figure 31", the text refers to "Figure 41", and the list of figures uses 41 both for sling tensions and for the plant layout; captions in §5 mix 5xx and 6xx numbers against the list. — use: Ch. 7 traceability of weights; Ch. 9 benefit of a tool that keeps sources and figure references consistent. — review: corrected by D (A had the direction of the 31/41 mismatch reversed)
- [U4-075] (ch: 5, 9) (loc: MHS-R0 §5.2.2, §5.4.3, §5.5.2, §5.10.2 vs §8) Device lists in the body and the annex do not agree: protective sleeves "40 mm and 50 mm diameter" in the text vs "thickness 40 mm" in the annex; H-spreader capacity 100 t only in the annex; text says swivel sling hooks, annex says swivel rings; the "2 pcs 1 t 5 m nylon" slings are listed for turbine, gearbox, generator and vacuum group (text shows them for gland condenser and roof, and the roof is not listed); the turbine's 18 m, 5 t balancing sling and the vacuum group's 6 t, 6 m spreader are missing from the annex; usage cross-references to section numbers are wrong ("5.9", "6.9"). — use: Ch. 5 / Ch. 9 argument for one source of device lists, generated from the item records. — review: corrected by D (merges A and B; D added the missing balancing sling, vacuum spreader, swivel term and roof slings)

### U5: mechanical handling study r2, author's draft: Deliverable structure

- [U5-035] (ch: 6,9) (loc: MHS-AD §2.1, TOC p. 7–18) Input document set: process basis of design, asset register, 3D model, general equipment layout key plan, mechanical data sheets (columns, drums, exchangers, filters, air coolers), engineering data books, vendor transportation arrangement drawing, fan data sheets, pump data sheets with seal data and pump GAs / outline drawings, motor data sheets, P&IDs, package P&IDs and GAs (compressors, dryers, nitrogen), lube oil system data sheet, turbogroup GA, electrical single line diagrams and switchgear / UPS data sheets, firefighting data sheets. — use: input-document checklist for Ch. 6 (what you need before a review) and the data model in Ch. 9. — review: A+B (A's fuller list kept; locator §2.1)
- [U5-037] (ch: 2,7,9) (loc: MHS-AD §5 intro TOC p. 27; every §5.x.y) Per-item sheet fields: tag; equipment and sub-items; equipment description; weight to be handled (per sub-item); dimensions to be handled; category (sub-item) with maintenance frequency each; handling class; transfer class; then three text blocks: Maintenance access, Maintenance steps, Handling figures (marked-up 3D captures with captions). Some sheets add a valves list by tag. — use: item-sheet template (Ch. 2, Ch. 7) and record structure for Ch. 9. — review: A+B

### U5: mechanical handling study r2, author's draft: Gaps or weaknesses noticed

- [U5-093] (ch: 2,7,9) (loc: MHS-AD §5.2.1, §5.2.2, §5.3.1, §5.3.5, §5.3.6, §5.3.7, §5.3.9, §5.3.12, §5.3.18, §5.3.20, §5.3.21) Copy-paste errors: a feed gas compressor sheet describes a residue gas compressor (§5.2.1); a drums-and-filter sheet describes a lube oil pump (§5.2.2); a column sheet's valve tags differ between tag field and text (§5.3.1); sheet tags do not match the heading on two vessels (§5.3.5, §5.3.6); a pit vessel sheet sends its pump to the wrong paragraph (§5.3.7, should be §5.3.4); a KO drum is called "feed gas expander" (§5.3.9); a reflux drum text names another drum (§5.3.12); sibling pump tags differ between heading and sheet (§5.3.18); a filter tag typo (§5.3.20); the dryer sheet carries the dry gas filter description (§5.3.21). — use: argument for generating item sheets from one database (Ch. 9) and for a QA check (Ch. 7). — review: A+B (each error pinned by D)
- [U5-094] (ch: 2,9) (loc: MHS-AD §5 sheets) Placeholder data: many weights are "> 150 kg (valves and flanges)" or "-", many dimensions "-", one dimension is a model code ("150-665/2", §5.3.17); frequencies (2, 3, 5, 10 years; 40 000 running hours) given without a source and mixing units. Values project values. — use: Ch. 2 data-quality rule (real weight and size, with a source column, or flag it); Ch. 9. — review: A+B (frequency list corrected: 2 years also used)


## Real project review registers: what a tool must hold (RES, 2026-12-08)

Evidence: [A] author's practice, **not citable**. The full description is in Ch. 6 research.md, "Real project review documents: register form and checklist form". It is described by kind only. Points for T9, T10 and T12:
- **Findings.** A findings record needs structured fields for the owner discipline (one or more), criticality, due, forecast and actual closing dates, and two sign-offs (contractor and client, each with person and date). It needs a dated reply thread in place of history typed into one cell.
- **Snapshots as views.** The comment and close-out snapshots are best held as model views, so a finding reopens in the model.
- **Typical comments.** A typical comment links one record to many items and studies.
- **Issues.** A register issue is a frozen copy (T10). A stage gate lists earlier-stage findings that are still open.
- **Client's layout.** Clients impose their own register layout, so the export must follow a per-project template with pictures (T12). The tool keeps each picture once and generates the large file on demand.
- **Vendor data.** Vendor dependence shows up as statuses, as requests to suppliers and as options per vendor until award (T8).
