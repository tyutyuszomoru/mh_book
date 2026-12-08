<!-- p:p001 -->
# 9 Software for Mechanical Handling Work

<!-- p:p002 -->
Chapters 1 to 8 set out a method: the rules of design for maintenance, the lifting matrix, the transportation philosophy, crane operations, lifting devices and other aids, the model reviews, the life cycle of the study and the practical approach by item type. Every step of that method produces data: weights, frequencies, zones, devices, routes, crane checks, findings and instructions. On a project of any size, that data runs to thousands of lines, and it changes with every revision of the model. This chapter states what a mechanical handling tool must do to carry that method, why each requirement exists, and which chapter owns the method behind it. It also gives a minimum register for a project that has no such tool.

<!-- p:p003 -->
The chapter states requirements, not products. Nobody knows which software plant projects will use in 10 years. In my view, one application has nevertheless been the model review application of plant projects for the last two decades: Navisworks. It is therefore used here as the example of the model review application, and its own functions are described where they serve a handling review. Other products are named only as examples of a category, in no order, and none is recommended over another. Product names and editions are given as of 2026. Every requirement is written so that a bought tool, a configured one or one written in-house can be tested against it.

<!-- p:p004 -->
> **Disclosure.** I have written a mechanical handling tool of this kind for my own studies. This chapter does not describe it; it states the requirements that any such tool must meet. `[CHECK: author (D5)]`

<!-- p:p005 -->
## 9.1 Requirements for a Mechanical Handling Tool

<!-- p:p006 -->
**Table 9.1 — Requirements T1–T12 for a mechanical handling tool, and the method each one carries**

<!-- p:p007 -->
| No. | The tool must… | Why | Method (chapter) |
|---|---|---|---|
| T1 | Hold one record per removable equipment part and maintenance activity, linked to its equipment tags: weight and dimensions, frequency, location, handling and transport class, zone, routine or shutdown, handling description | The part, not the tag, is what is lifted; one tag has several parts with different zones | Ch. 1; Ch. 2 §2.3.1 |
| T2 | Hold weight bands, frequency bands, zone grid, method classes and ranking scales as project data, and recompute zones when they change | Each project sets its own matrix; values in the code impose one project on the next | Ch. 2 |
| T3 | Link each part and device to its objects in the 3D model, and store views that open again on the revised model | The study is made in the model and must follow it through every revision | Ch. 6 |
| T4 | Hold handling, crane staging and laydown zones, routes, transfer points and hatches once, shared by every study that uses them | A zone or route serves many parts; held twice, it is changed once | Ch. 3, Ch. 4 |
| T5 | Hold registers of lifting devices and loose gear, with safe working load (SWL), and check each device against its load basis | The device carries everything that hangs below it, and it is examined for the life of the plant | Ch. 5 |
| T6 | Measure crane position, lift point and obstructions in the model, and record the crane basis and ground loads | The crane position is fixed by the layout and must be checked while the layout can change | Ch. 4 |
| T7 | Hold the handling sequence per part, each step with its device and its from–to, and the rigging, scaffolding and other aids it needs | The order of the work is what the operative follows | Ch. 3, Ch. 5, Ch. 7 |
| T8 | Mark every value with its source, and estimates as estimates until vendor data replace them | A zone computed from an estimate looks as firm as one from vendor data | Ch. 2 §2.3.2 |
| T9 | Hold stage checklists for 30, 60 and 90% and the as-built review, findings with owners, and a quality check before a study reaches a review | What reaches a review must have been checked; what is found must be closed | Ch. 6 |
| T10 | Keep study revisions, with as-planned and as-built states, and copy a reviewed study as the start of a similar one | The life cycle is visible only if the baseline is not overwritten | Ch. 6, Ch. 7 |
| T11 | Hold the task list key of each study, pass handling content to the computerised maintenance management system (CMMS), and produce the handling part of shutdown job cards and work packs | The study reaches the work only through the task list and the job card | Ch. 7 |
| T12 | Report open lines and export every record in an open, readable format at any time | The study belongs to the plant, not to the tool | All |

<!-- p:p008 -->
Table 9.1 is the output of this chapter: 12 requirements, T1 to T12, each stated as what the tool must do and why, and each tied to the chapter whose method it carries. The numbering T1–T12 is deliberate; F1 to F4 are the frequency bands of Chapter 2 and are never used for anything else. A team that writes a specification for a tool, compares existing tools or builds its own uses the table as the core of that specification. The register of removable equipment parts (T1) is the spine: every other requirement attaches its data to a record of that register. Any tool, or combination of tools, that meets all 12 meets the requirement.

<!-- p:p009 -->
Section 9.3 explains each requirement and what it needs, step by step. Section 9.4 runs the motor of pump P-201A, the pump of the lifting matrix example of Chapter 2 (§2.4), from its model object to its task list. A project without a tool still needs the register. Section 9.3.7 gives the minimum spreadsheet register (Table 9.4): its columns and the rules for keeping it, usable as it stands. The checklist in §9.7 is a form for testing any candidate tool against T1 to T12, whether it is bought, configured or written.

<!-- p:p011 -->
*The tool carries the method; it does not replace it. One register of removable equipment parts, tied to the model and to the task lists, from the philosophy to the work order.*

<!-- p:p012 -->
## 9.2 Why Bother

<!-- p:p014 -->
**Where the data lives without a tool.** The data of a mechanical handling study is produced by several disciplines in several systems. Weights come from vendor data and the equipment list, frequencies from the maintenance strategy, locations from the 3D model, devices from structural drawings and the lifting equipment register, and findings from the review minutes. None of the software categories of §9.3.1 is described as holding them together. The study is therefore assembled by hand, in a spreadsheet or a report, with screenshots of the model pasted in `[CHECK: author (9.2)]`. Each revision of the model makes part of that work obsolete, and the spreadsheet has no way of knowing which part.

<!-- p:p015 -->
**What is lost.** Chapter 7 traces the study from the philosophy to the work order and shows where it is lost: in construction, when changes are not checked against the as-planned study (§7.3), and before it reaches the work, when it never becomes an instruction attached to a task list (§7.3). Software does not prevent either loss by itself. A study held in a register, tied to the model and to the CMMS, makes both losses visible. A changed model object shows which parts it affects, and a part without a task list shows as an open line.

<!-- p:p016 -->
**Correct numbers, wrong answers.** Software also brings its own risk. Kovacevic warns that an analyst who enters data into software without understanding the model behind it may get an answer that is mathematically correct but unrealistic (Gullo & Dixon 2021, §15.5.3.5). Gullo makes the related point that a data system must record where its data come from and must keep bad data out (Gullo & Dixon 2021, §2.5.10). Both apply to the mechanical handling study. A zone computed from an estimated weight looks as firm as one computed from vendor data. The tool therefore marks the source of every value (T8), and the engineer, not the tool, selects the method.

<!-- p:p017 -->
## 9.3 How We Get There

<!-- p:p018 -->
A mechanical handling tool is specified, selected or configured in 10 steps. Steps 1 and 2 establish what the software already in use on a project does and where it stops. Steps 3 to 8 state the requirements of Table 9.1, grouped by the data they hold. Step 9 turns them into a specification for selecting or building a tool, with the exchange of data and identifiers. Step 10 gives the minimum register for a project that has no tool. Each step states what the tool must do and why; how a tool does it is left to the tool.

<!-- p:p019 -->
### 9.3.1 Steps 1 and 2: The Project's Software and the Gap

<!-- p:p020 -->
A plant project already runs several kinds of software, and each of them touches mechanical handling somewhere. Table 9.2 lists the categories, with examples, what each does for handling and where it stops. The descriptions rest on the vendors' own documentation as of 2026 and are stated as the vendors state them. Where a paragraph says what a category does not do, it means that the documentation checked for this book describes no such function. Product names change: the former Hexagon plant software is now sold under the Octave name, so the design system once called Smart 3D is now Forte 3D, and its review application is Forte Review (Octave n.d.).

<!-- p:p021 -->
**3D design and model review.** Plant design systems can treat clearance volumes differently from steel. AVEVA E3D, for example, marks a volume as a hard obstruction, such as a vessel envelope, or a soft obstruction, such as an access volume (AVEVA n.d.a), and its clash utility distinguishes between hard and soft clashing items (AVEVA n.d.c).

<!-- p:p120 -->
Model review applications go further. In Navisworks Manage, an object can be moved along keyframes, and the movement can be linked to a clash test, so that clashes of the moving object are found at each step (Autodesk 2026a). Of the functions found in the documentation checked, this is the closest to a check of a removal path. None of the systems checked records the reason for a volume: which part it is for, how heavy the part is, and what lifts it.

<!-- p:p091 -->
**Lift planning and crane selection.** Lift planning software checks a lift against the load charts of real cranes. Liebherr's Crane Planner, for example, gives load capacities, ground pressures and centre of gravity from the manufacturer's crane data, and, with its Pro licence, imports plant geometry as Industry Foundation Classes (IFC) or AutoCAD drawing (DWG) files (Liebherr n.d.). Other tools cover many makes: 3D Lift Plan states that it holds data for more than 900 cranes (3D Lift Plan n.d.), and craniMAX describes CRANEbee as manufacturer-independent, with a rigging configurator and ground pressure and mat planning (CRANIMAX n.d.).

<!-- p:p165 -->
These tools start from a known load and a known crane position. Deciding which parts need a crane rather than a monorail or a davit, and planning fixed lifting devices or the transport route, are not among the functions their makers describe.

<!-- p:p092 -->
**CMMS and enterprise asset management.** The CMMS holds the task lists. In the plant maintenance module of SAP (SAP PM), a task list describes a sequence of maintenance activities that are performed repeatedly (SAP n.d.a); its operations carry the work centre, the time and an operation text (SAP n.d.b), and its production resources and tools (PRTs) carry what the operation needs, with cranes among SAP's own examples (SAP n.d.c). IBM Maximo holds comparable content in job plans, whose components can be tasks, labour, materials, services or tools (IBM n.d.). In the documentation checked, no standard field for the handling method, the lifting device, the lift weight or the route was found, so handling content has to be written into the elements that exist.

<!-- p:p093 -->
**Document and engineering data management.** Engineering information systems keep the deliverables of the project under revision control and check them before handover. AVEVA states that its asset information management "can report on the quality, consistency, and completeness of data" and that its checks "flag missing or non-conforming deliverables" before handover; a separate module applies information standards such as the Capital Facilities Information Handover Specification (CFIHOS) and ISO 14224 (AVEVA n.d.b). The functions described check that a deliverable or an attribute exists. None of them is described as checking that a handling solution is right.

<!-- p:p094 -->
**Laser scanning and point clouds.** On an existing plant, a laser scan records the plant as built. Navisworks Manage can run clash tests between model geometry and scanned point clouds (Autodesk 2026b), and Leica states that its Cyclone 3DR compares the captured state with the design model (Leica Geosystems n.d.). A scan shows obstacles: the pipe support that was added, the cable tray that was rerouted. As a set of measured points, it carries no tags or weights, and it does not show what is removable. For revamps and as-built reviews, it gives the measured geometry against which routes, clear heights and crane positions can be checked.

<!-- p:p095 -->
**Simulation, virtual reality and digital twins.** Virtual reality (VR) lets maintenance personnel judge access at full scale. In one oil and gas design review reported by the contractor, 9 operations and maintenance staff identified 32 improvements or defects in an approved design, 15 of which, by the contractor's account, a conventional model review would not have found; two valve access findings were resolved by adding a monorail and an electric hoist (Kent 2021). Digital twin platforms bring the plant's information together: Bentley states that PlantSight consolidates schematics, drawings and 3D models from several sources under an ISO 15926 schema (Bentley Systems n.d.). In the documentation checked, neither kind of software carries a handling data model of its own.

<!-- p:p022 -->
**Table 9.2 — Software categories on a plant project and what each does for mechanical handling**

<!-- p:p096 -->
| Category | Examples | What it does for handling (verified for the product named in brackets) | Where it stops (documentation checked) |
|---|---|---|---|
| 3D plant design | AVEVA E3D; Octave Forte 3D (formerly Smart 3D); Bentley OpenPlant; Cadmatic | Models equipment, steel and piping; clearance volumes as soft obstructions (E3D) | No register of parts, weights or methods; a volume does not say what it is for |
| Model review | Autodesk Navisworks; AVEVA Review; Octave Forte Review | Aggregated model, views, clash tests, object movement linked to clash tests (Navisworks) | Checks a path that someone has drawn; holds no study |
| Lift planning | Liebherr Crane Planner; 3D Lift Plan; craniMAX CRANEbee | One lift against real load charts and ground pressure (Crane Planner); rigging (CRANEbee) | Starts from a known load and position; no fixed devices, no route |
| CMMS and enterprise asset management (EAM) | SAP PM; IBM Maximo | Task lists with operations and PRTs (SAP PM); job plans with tasks and tools (Maximo) | No standard field found for method, device, lift weight or route |
| Engineering data management | AVEVA asset information management; Octave InConcert; Bentley ProjectWise | Completeness checks before handover (AVEVA asset information management) | Checks that data exist, not that the handling solution is right |
| Laser scanning | Leica Cyclone; Autodesk ReCap; FARO SCENE | As-built geometry compared with the design model (Cyclone 3DR) | No tags or weights; a snapshot of one date |
| Simulation, VR, digital twins | Cadmatic eBrowser in VR; Bentley PlantSight; Kongsberg Kognitwin | Full-scale access checks (reported VR design review); consolidated plant information (PlantSight) | No handling data model found |

<!-- p:p097 -->
*Examples are named in no order and are not recommendations. Product names as of 2026.*

<!-- p:p024 -->
**Step 2: Find the gap.** **What the literature covers.** The maintainability literature knows the tools around the study. Sutton asks for a 3D model as early as possible, so that everyone can walk through the facility as if operating and maintaining it (Sutton 2017, Ch. 2). Kovacevic notes that virtual reality and animated computer-aided design (CAD) tools can be used for human factors analyses and for a quick check of proposed design changes (Gullo & Dixon 2021, §6.4.4). Sutton lists what a CMMS does, among it identifying the items that need routine maintenance and generating work orders (Sutton 2017, Ch. 9). None of the books reviewed for this one describes software for the mechanical handling study itself.

<!-- p:p025 -->
**What the software covers.** The gap is defined by Table 9.1 and Table 9.2. The model holds geometry and clearance volumes, the lift planning tool holds one lift at a time, the CMMS holds task lists, and the engineering data management system holds deliverables. In the documentation checked, none of them holds a register of removable equipment parts with maintenance lift weights, frequencies, zones and selected methods, and none of the exchange standards checked for this book defines such attributes (§9.3.7).

<!-- p:p121 -->
The weights that CFIHOS defines include dry and operating weights of equipment (IOGP 2025), not the heaviest maintenance lift. The mechanical handling study sits between these systems, and without a tool of its own it sits in a spreadsheet. McLeod observes that the outputs of the separate engineering disciplines often meet at the human interface and nowhere else (McLeod 2015, Ch. 15). The removal of a part is such a place, and the study is where it is recorded. Figure 9.2 shows where a mechanical handling tool sits: what it reads from the design systems, and what it passes to the CMMS, the shutdown project and the handover.

<!-- p:p170 -->
**Figure 9.2 — Where a mechanical handling tool sits between the project's systems** `[FIGURE: to be drawn; specification in figures/ch09-2.md]`

<!-- p:p026 -->
### 9.3.2 Steps 3 and 4: The Register of Removable Equipment Parts and Its Matrices (T1, T2, T8)

<!-- p:p027 -->
**The part, not the equipment.** The tool must hold one record, here called a study, per removable equipment part and maintenance activity, not one per equipment tag, for the reason given in Chapter 2 (§2.3.1). A pump set is removed as a motor, a bearing housing with its rotor, a mechanical seal and a complete set, each with its own weight and frequency. A register keyed on the equipment tag cannot hold 4 zones for one pump. Each study is linked to one or more equipment tags, and sub-equipment is shown under its parent, so that the register can still be read item by item.

<!-- p:p028 -->
**What each study holds.** Each study carries its location by area, structure and elevation; the maintenance activity and the removal frequency; the weight and dimensions to consider; the handling class and the transport class; the zone; whether the removal is routine or shutdown work (Chapter 7, §7.4.4); and a handling description with open doubts and comments. These are the inputs and results of the lifting matrix (Chapter 2, Figure 2.2). The tool must also hold what a paper matrix cannot: the source and history of each value. A weight that changes from estimate to vendor data is recorded with its date and source, so that the zone and the method are checked again.

<!-- p:p029 -->
**The records and their links.** Figure 9.1 shows the main records that a mechanical handling tool must hold and how they link. The project holds areas and structures, equipment, devices, zones and its matrices. Each study links to its equipment, to the lifting devices with the capacity that applies to that study, to the loose gear and to the zones it uses. It holds its own views, images, crane basis, handling sequence, job card steps and quality remarks. A device or zone that serves several studies is held once and linked to each, so that the safe working load of a device is checked against the heaviest load it carries (Chapter 5). How a tool stores these links is its own business; that it holds them is the requirement.

<!-- p:p030 -->
**Figure 9.1 — Main records of a mechanical handling tool and their links** `[FIGURE: to be drawn; specification in figures/ch09-1.md]`

<!-- p:p031 -->
| Record | Belongs to | Links to |
|---|---|---|
| Project | — | Catalogue copy (equipment types, cranes and load charts, weights, checklist and job card templates); matrices; areas and structures |
| Equipment | Project | Studies; model objects; stage checklists for 30, 60 and 90% and as-built |
| Study (removable equipment part and activity) | Project | Equipment; lifting devices; loose gear; zones; views and images; crane basis; handling sequence; job card steps; quality remarks; task list key |
| Lifting device | Project | Studies (capacity for each); model objects; views and images; zones; CMMS technical object |
| Loose gear | Project | Studies |
| Zone (handling, crane staging, laydown) | Project | Studies; devices; views and images |
| Route, transfer point, hatch | Project | Handling sequences |
| Matrix | Project | Zone or class from weight and frequency |

<!-- p:p032 -->
**Copies and catalogue.** Similar parts recur across a plant: a row of identical pumps, a set of control valves of one type. The tool must copy a reviewed study exactly, with its views, images, devices, crane basis and quality remarks, so that a similar part starts from a checked study and not from a blank line. Across projects, a catalogue holds equipment types, cranes with their load charts, indicative weights, and the checklist and job card templates. The catalogue is copied into each new project, and good entries from a project can be promoted back into it, so that the next project starts from the last one's experience.

<!-- p:p033 -->
**Weight aids (T8).** Before vendor data are available, a project works with estimated weights (Chapter 2, §2.3.2). The tool should provide indicative weights of valves and actuators by type, size and pressure class, and compute the weight of a pipe spool from its size, class or wall thickness, length and fittings. Every value taken from these aids must be marked as indicative, not vendor data. When vendor data arrive, the estimate is replaced and the mark is removed. A study still carrying an estimate at the 90% review must be visible as such, because it is a finding for the review (Chapter 6, §6.3.7).

<!-- p:p035 -->
**Step 4: The matrices as project data.** **No numbers in the code.** The bands, the zone grid, the method classes, the ranking scales and the weights of the lifting matrix are set by each project (Chapter 2, §2.3.8). A tool that holds them in its code imposes one project's values on every other project. The tool must therefore hold them as project data: tables that the project fills from its Mechanical Handling Philosophy (§7.1) and revises with it. The same holds for the transport classes of Chapter 3, for the weighting of crane positions in Chapter 4, for the crane margin, and for any client thresholds that a project must apply.

<!-- p:p036 -->
**What the tool computes.** With the matrices held as data, the tool computes the zone of every part from its weight and frequency, and lists the candidate classes of that zone (Chapter 2, Figure 2.1). It must not select the method. The selection depends on the site constraints of §2.3.7, which the engineer judges in the model, and on the ranking, which the project has scored. The tool records the result: the selected method, the methods ruled out with the reason, and the conditions that the design must meet.

<!-- p:p037 -->
**Recomputing after a change.** When the project revises a band or a grid cell, or when a weight changes, the tool must recompute the zones and list the parts whose zone has changed. Those parts are checked again; the others are not. This is the practical gain of holding the matrix as data. A paper matrix revised at the 60% review is checked line by line by hand, and lines are missed.

<!-- p:p038 -->
### 9.3.3 Step 5: Work in the Model (T3, T4)

<!-- p:p039 -->
**Why at the model.** The study is made in the model, part by part (Chapter 6, §6.3.3). A tool that works with the model review application keeps the engineer at the model while the data are entered, and brings the data back into the model at the next review. The requirements below hold for any model review application. Navisworks, the application of the last two decades in my experience, is the example used here, because its own functions show where the application stops and the tool must begin [CHECK: author (D75)].

<!-- p:p132 -->
**What Navisworks brings together.** Navisworks opens the models of the design disciplines without the design applications and combines them into one model for review: AVEVA models through review model (RVM) export files, Forte 3D models (formerly Smart 3D) through VUE files, the review format of that system, and IFC, DWG and MicroStation design (DGN) files among others (Autodesk n.d.-a), as well as laser scans in Leica and ReCap formats (Autodesk n.d.-f). Autodesk provides a .NET programming interface for add-ins in the Manage and Simulate editions (Autodesk n.d.-g). A mechanical handling tool can use such an interface, or work beside the application; either way it must meet T3.

<!-- p:p126 -->
**Readers without the full application.** Navisworks comes in three editions. Manage has clash detection, Simulate has not, and Freedom is a free viewer (Autodesk 2026b). Freedom users can open a published model and measure it, but cannot add comments or markups and cannot save selection or search sets (Autodesk n.d.-b). Many reviewers, planners and maintenance staff will never have the full application. The tool must therefore present the study, with its views, images and registers, outside the model review application as well, so that everyone who reviews or uses the study can read it without a design licence.

<!-- p:p040 -->
**Linking parts and devices to the model.** The engineer selects the objects of an item in the model and links them to its equipment tag or to a lifting device. Each link must store the model file, the object's path and its unique identifier, so that the link survives a reload of the model and works in a model assembled from many files. Matching tags to objects is the engineer's decision. The tool may propose links automatically, but a proposal counts only when a person has confirmed it. Equipment may also be entered as text first and linked when the model object exists.

<!-- p:p041 -->
**Views.** A view of a study must store the camera position, the colour isolation, the selected objects, a marker at their centre and an image with its colour key. The engineer adds a caption and marks one view as the main view. Restoring a view must return the camera, the colours and the selection on the current model, not on the model of the day the view was taken. Objects that cannot be found after a model revision must be named in a report, never dropped silently. The views belong to the study, so that people who never open the model can see them.

<!-- p:p042 -->
**Isolation.** For a chosen study, the tool must be able to show the equipment in one colour and its lifting devices in another, with the rest of the model see-through. It reports how many objects were found, which equipment is not yet linked and which model files are not loaded. These colours are temporary overrides in the review application; they must never be saved into the model files of the design disciplines. At a review, isolation lets the attendees see one removal at a time in a model of many thousands of objects.

<!-- p:p043 -->
**Old pictures matched to the model.** The tool should let a site photograph or an older screenshot be laid half-transparent over the 3D view, so that the engineer can move the camera until the model matches the picture and save the view with it. A photograph of an existing plant, taken during an earlier intervention, then becomes a view that can be opened again on the model. For revamps and as-built reviews, this links what was seen on site to the model that is being changed.

<!-- p:p044 -->
**Devices, zones and trial positions (T4, T5).** A lifting device, such as a monorail, a davit or a padeye, must be created from the selected model objects with its tag, type, SWL, permanent or portable status and location; its position and first view come from the model. Handling, crane staging and laydown zones are created in the same way, each with its own views, and linked to every study that uses them. The tool shows, for each zone, how many studies use it. To test a removal path or a laydown position, the engineer must be able to duplicate the item's objects in place, in a chosen colour, and move the copy.

<!-- p:p045 -->
**What the model review application does on its own.** Navisworks Manage has functions of its own that serve handling reviews. Clash Detective runs clash tests between objects, including scanned point clouds, as hard clashes or as clearance tests within a set distance. An object can be animated along keyframes, with linear interpolation between them, and the animation linked to a clash test, so that clashes of the moving object are found at each step; TimeLiner adds time-based clash checks against a project schedule (Autodesk 2026a; Autodesk 2026b).

<!-- p:p133 -->
These functions check a path that someone has drawn. Movement along a spline or path is not supported, and playback does not stop when the moving object first hits something (Autodesk 2026a). Because the movement between keyframes is linear, a curved removal route is built as short straight steps and checked by a stepped clash test, which needs Manage.

<!-- p:p122 -->
**Where the application stops.** Navisworks can display external data against model objects: its DataTools link a database through Open Database Connectivity (ODBC) to objects by a unique identifier and show the linked fields as a properties tab, where they can be used in searches and clash criteria (Autodesk n.d.-c). The help describes no calculation on them. A published Navisworks document (NWD) file is a snapshot of the model at one date (Autodesk n.d.-d), and the publisher can choose the NWD format version when exporting (Autodesk n.d.-e). A model kept as the record of a decision must be saved in a version that the plant's viewers can open.

<!-- p:p166 -->
A mechanical handling tool must not depend on these functions and does not replace them; a project may use them alongside it. None of the functions described in the help holds the study itself: a register of removable equipment parts, a matrix, a method selection, a crane basis or a life-cycle record. That is what the tool adds.

<!-- p:p071 -->
### 9.3.4 Step 6: Crane Basis, Rigging and Other Aids (T5, T6, T7)

<!-- p:p072 -->
**Measuring in the model (T6).** For a mobile crane lift, the engineer picks the crane centre, the lift point and, where needed, an obstruction point in the model. The tool must compute the working radius, the boom length and the boom angle by the geometry of Chapter 4 (§4.3.5), and take the part weight from the study to build the hook load (Eq. 4.1). It then checks the project's crane catalogue and proposes a crane whose load chart carries the required capacity, read on the safe side: at the next tabulated radius outward, without interpolation (§4.3.5). On acceptance, the crane joins the study, and a load chart marked with the lift is stored as a study image.

<!-- p:p073 -->
**What the result is.** The result is the preliminary lifting capacity calculation of Chapter 4: a check that a crane of a given size can make the lift from its staging area, made while the design can still change. The tool must label it as such, never as the plan for the lift itself, which the crane owner or the person responsible for the lift prepares before the work (§4.3.1). Any margin on the weight is project data (T2), not a constant of the tool. The tool must also record the ground loads of the crane at its staging area for the civil design, by the method of Chapter 4 (§4.3.6).

<!-- p:p074 -->
**Offshore.** On an offshore installation, the lift is made by the installation's pedestal crane from a fixed position, and there is no crane staging. The tool must hold whether a project is offshore or onshore. Offshore, it measures the radius from the selected pedestal crane and checks the load against that crane's table of capacity by radius, with a result of OK, not OK or incomplete, and the reason. A chart of the check can be stored as a study image.

<!-- p:p075 -->
**Devices, rigging and other aids (T5, T7).** The tool must check the SWL of each lifting device against its load basis in the form of Chapter 5 (Eq. 5.1): the heaviest part it serves plus the hoist and the rigging, and never below the rating of the hoist it carries. Below the hook, each study lists the loose gear it needs, such as slings, shackles and spreader bars, from a loose gear register with the type and SWL of each item; loose gear is examined on its own and is not in the 3D model. The study also holds the rigging of the lift and the scaffolding and other aids that the removal needs, by the access rule for band F1 (Chapter 5, §5.3.2.1).

<!-- p:p046 -->
### 9.3.5 Step 7: Reviews, Quality and Baselines (T9, T10)

<!-- p:p047 -->
**Checklists by stage.** Chapter 6 gives each model review its own checklist (§6.3.5 to §6.3.8). The tool must hold checklist templates per equipment type for the 30%, 60% and 90% reviews and for the as-built review, and give each equipment item its 4 checklists from its type. A pump receives the pump checklists, an exchanger the exchanger checklists. The engineer answers them at each review, and the answers stay with the item, so that the 90% review can see what was answered at 30%.

<!-- p:p048 -->
**Findings.** Chapter 6 records every review finding with its part, the rule or condition it breaks, the owner, the action and the review by which it must be closed (§6.3.4, Table 6.1). In the tool, a finding must be attached to the study it concerns and to a view that shows it. A finding record holds its owner discipline, or several where the finding is shared, its criticality, its due, forecast and actual closing dates, the contractor's and the client's sign-offs, each with name and date, and its views at the finding and at close-out. A typical finding, written once for every similar location, links to many items.

<!-- p:p184 -->
**Quality check.** Each study runs from draft, through submission, to accepted or rejected with remarks, and then to revision. Drafts stay out of the review lists and prints, so that what reaches a review has been checked. The tool must record who prepared and who accepted each study, and allow only the persons assigned to accept it to do so.

<!-- p:p049 -->
**Baselines.** At the 90% review, the study becomes the as-planned mechanical handling study (Chapter 6, §6.3.7; Chapter 7, §7.4.1). In the tool, the as-planned and the as-built studies must be revisions of the same studies, so that each part shows what was planned, what was built and what was decided about the difference (Chapter 6, §6.3.8; Chapter 7, §7.4.3). A spreadsheet overwritten at every revision cannot show this.

<!-- p:p050 -->
**Change during operation.** In operation, the study is kept alive through management of change (MOC) and operating feedback (Chapter 7, §7.4.7). A modification that moves an item, adds a pipe or removes a beam changes studies in the register. The tool must record the change with its MOC reference and flag the affected task lists for checking, as Chapter 7 requires (§7.4.5).

<!-- p:p051 -->
### 9.3.6 Step 8: From the Study to the Task List (T11)

<!-- p:p052 -->
**The point where the study reaches the work.** A task list is the ordered sequence of operations for one maintenance job, wherever it is kept: in a CMMS, in another tool, or on a shutdown job card. It is where the mechanical handling study meets the maintenance it was made for. Chapter 7 sets out the documents: a handling work instruction for each main or critical removable equipment part and maintenance activity, linked to its task list in the CMMS (§7.4.4 and §7.4.5), and a shutdown handling procedure for each item marked as shutdown work, issued to the shutdown project (§7.4.6). The tool must produce the handling content of both from the study.

<!-- p:p053 -->
**What the study gives the task list.** The study already holds everything that the handling operations of a task list need. Table 9.3 shows where each piece comes from. A study sheet, one per study, brings these data together with the pictures and the load chart, and the same data must be exportable for other systems (T12).

<!-- p:p054 -->
**Table 9.3 — Study data and the task list content it supplies**

<!-- p:p055 -->
| Study data | Task list or job card content |
|---|---|
| Item, equipment tag, activity, frequency | Header; task list key |
| Weight and dimensions to consider | Load data for each lift |
| Handling class, transport class, handling description | Operation texts: how the part is lifted and moved |
| Handling sequence (step, device, from–to) | Handling operations per phase, each with its device |
| Lifting devices with capacity; loose gear | Equipment and rigging list per operation |
| Zones (laydown, crane staging, handling) | Where the part is set down; where the crane stands |
| Crane proposal and load chart | Crane booking; preliminary lifting capacity calculation |
| Isolation, views, images | Pictures and model views attached to the operations |
| Job card steps | The ordered operations of the job |

<!-- p:p056 -->
**Job card templates.** Chapter 7 describes handling sequences built from templates, one per combination of maintenance activity, frequency and item type (§7.4.4). The tool must hold these templates in its catalogue. A template has a title, the maintenance activity, the frequency, the equipment type and its ordered steps. The steps follow the 7 phases of a maintenance activity (Chapter 1, §1.1.5), so that the handling steps of preparation, of lifting, transportation and storage (LTS) and of storage, transportation and lifting (STL) take their place in the order of the work.

<!-- p:p169 -->
Inserting a template into a study places its steps at the top of the handling description, where the engineer completes them for the part. The periodic cleaning of a floating-head heat exchanger, the example of Chapter 7, is such a template. The template gives the order of the work; the study adds the weights, devices and zones of the actual part.

<!-- p:p167 -->
**The key.** Chapter 7 links each instruction to its task list through a shared key: maintenance activity, frequency and object type (§7.4.5) `[CHECK: author (D39)]`. The tool must hold that key on every study and every template, so that the same key finds the task list to which each belongs, and a task list that involves a lift but has no handling content shows as a gap.

<!-- p:p057 -->
**The CMMS interface.** Chapter 7 (§7.4.5) sets out how the handling enters the CMMS: as handling operations of their own around the maintenance operation, those of phase 1 and of LTS before it and those of STL after it, each with its crew, number of people and duration `[CHECK: author (D40)]`; and with every permanent lifting device registered as a maintenance object of its own `[CHECK: author (D42)]`. The tool must supply both from the study: the handling operations per phase for each task list key, and the device register for the technical objects. A study with a selected method but no task list key is an open line, reported before the plant is handed over.

<!-- p:p098 -->
**Where handling sits in the task list.** In the documentation checked, the CMMS has no field made for handling, so the content is placed in the elements it has. In SAP PM, a lift can become an operation of its own, with the rigging crew as work centre, a duration and an operation text that names the method, the lift weight and the study; the control key of an operation can create a purchase order for external work, such as a hired crane (SAP n.d.b).

<!-- p:p123 -->
Lifting devices can be held as equipment PRTs, the category SAP gives for tools that have to be individually maintained, and the handling sheet, the rigging sketch and the preliminary lifting capacity calculation can be held as document PRTs (SAP n.d.c). A Maximo job plan can carry tasks and tools in the same way (IBM n.d.). When devices are held as PRTs, a where-used list finds every task list that relies on a device that is removed or re-rated (SAP n.d.d).

<!-- p:p058 -->
**Shutdown job cards and work packs.** A shutdown is run as a project, not from the CMMS (Chapter 7, §7.4.4). Its planners break the scope into job cards and work packs, and each one that involves a lift needs the handling of its item. Levitt notes that general project management software used for shutdowns may have to be configured to carry CMMS work order numbers on its activities, and that some vendors provide databases of pre-written work scopes (Levitt 2004, Ch. 18, pp. 142–143). In one example programme, Lenahan shows crane lifts and rigging being programmed at a daily site logistics meeting (Lenahan 2006, p. 180, Fig. 13.5).

<!-- p:p124 -->
The tool must produce the handling part of the shutdown job cards and work packs from the studies marked as shutdown work. That part covers the method, the crane basis and staging area, the laydown zones, the loose gear and the views. These are issued to the shutdown project as the input documents that Chapter 7 requires (§7.4.6), and they are revised after each shutdown with what was learnt.

<!-- p:p059 -->
**Permanent devices are maintenance items.** Each permanent lifting device in the register is itself lifting equipment, subject to periodic thorough examination (Chapter 5, §5.3.1.4; Chapter 7, §7.4.5). The tool must pass each device to the CMMS as the maintenance object that carries its examination plan, and name the device by its tag in the handling content of every task list that uses it. The maintenance operative can then check its examination status before use (Chapter 7, Figure 7.2, step 2).

<!-- p:p060 -->
### 9.3.7 Steps 9 and 10: Specify, Select or Build the Tool, or Keep a Minimum Register (T12)

<!-- p:p061 -->
**A requirement, not a product.** A project that needs a mechanical handling tool writes a specification from Table 9.1 and tests candidate tools against it with the form in §9.7. The candidates are of three kinds: a dedicated tool, a configuration of software the project already has, or a combination of both. The choice depends on the size of the project, on the software already in use, and on who will keep the study alive after handover. A study that will be handed to an operator is only useful if the operator can open and maintain it.

<!-- p:p062 -->
**Several projects, several people.** A study is written by engineers, checked by quality reviewers and read by many others. The tool must therefore control who may change a study, who may accept it and who may only read it, separately for each project (T9). A contractor working for several clients, or an operator with several plants, keeps each project's data apart, so that one project's studies, matrices and client thresholds never appear in another.

<!-- p:p063 -->
**Who owns the data (T12).** The study belongs to the plant, not to the tool. A tool is acceptable only if the studies, the registers, the matrices, the findings and the task list content can be exported at any time in an open, documented format that common spreadsheet and database software can read, and the studies as printed sheets. Gullo and Dixon ask that technical data from suppliers arrive in an electronic format that maintainers can use (Gullo & Dixon 2021, §1.4.9). A study locked in a format that the operator cannot read is lost at the first change of software.

<!-- p:p064 -->
**Data exchange and standards.** The tool reads from and writes to the other systems of the project, and the standards for exchanging plant data define the identifiers and attributes that make this possible. ISO 14224 gives the equipment taxonomy used for reliability and maintenance data in the oil and gas industries, down to the maintainable item, although the standard excludes complete equipment data sheets (ISO 14224:2016). Where a project uses that taxonomy, the tool must be able to map each removable equipment part to the equipment and maintainable item it belongs to.

<!-- p:p125 -->
CFIHOS, the handover specification of the International Association of Oil & Gas Producers (IOGP), defines properties such as dry weight, operating weight and the onboard and offboard lift capacity of cranes; no property for a lifting method, a lifting device or a removal route was found in its reference data library (IOGP 2025). The POSC Caesar Association (PCA) reference data library for ISO 15926 holds a few handling-related items, such as an upper limit for maintenance weight, centre of gravity and an indicator of whether a task needs the equipment removed; no lifting method, lifting point or removal route was found among the items searched (PCA n.d.).

<!-- p:p099 -->
**Identifiers.** The link between the tool, the model and the CMMS holds only if all three use the same identifiers for equipment and its parts. IEC 81346-1 sets the principles for reference designations of industrial systems and equipment (IEC 81346-1:2022). A project that applies one designation scheme across the model, the CMMS and the handling study can link them without a manual translation table; a project that does not needs one, and must keep it current.

<!-- p:p100 -->
**What the tool adds.** No category of Table 9.2 and none of the exchange standards checked defines a complete handling attribute set: the removable equipment part, its maintenance lift weight, its method, its device and its route. A mechanical handling tool therefore holds these data itself, keyed on the project's identifiers. It reads equipment tags, weights and model objects from the design systems; it passes handling content and task list keys to the CMMS; and it exports its registers and studies for the engineering data management system at handover. The weights, lifting points and centres of gravity it needs from vendors are requested through the project's supplier documentation requirements, for which NORSOK Z-018:2019, *Supplier's documentation of equipment*, is one standard.

<!-- p:p172 -->
**Step 10: Without a tool, a minimum register.** A project without a mechanical handling tool still needs the register; it then lives in a spreadsheet. Table 9.4 gives the minimum: one row per removable equipment part and maintenance activity, with 14 columns, each tied to the chapter that fills it. It is the T1 register reduced to what a spreadsheet can hold and a reviewer can check. It cannot link to the model, recompute after a change or keep its own history, so the rules below it do that work by discipline. A project that starts with the spreadsheet and later adopts a tool loses nothing: every column maps to a requirement of Table 9.1.

<!-- p:p173 -->
**Table 9.4 — Minimum spreadsheet register of removable equipment parts: columns** `[CHECK: author (D71)]`

<!-- p:p174 -->
| Col. | Column | What it holds | Rule | Filled by (chapter) |
|---|---|---|---|---|
| 1 | Item tag | Equipment tag as in the model and the CMMS | Same identifier in all three systems (§9.3.7) | Ch. 2 §2.3.1 |
| 2 | Part | Removable equipment part and maintenance activity | One row per part and activity; never one row per tag | Ch. 2 §2.3.1 |
| 3 | Weight | Weight to consider, kg or t, with source: (E) estimate or (V) vendor | No weight without its source; (E) at 90% is a finding | Ch. 2 §2.3.2 |
| 4 | Frequency band | F1 to F4, with the interval behind it | Band read from the project's band table, never typed by hand | Ch. 2 §2.3.3 |
| 5 | Matrix zone | Weight band and frequency band, e.g. W3-F2 | Computed by formula from columns 3 and 4 against the band sheet | Ch. 2 §2.3.4 |
| 6 | Method / class | Selected handling class and sub-class | Selected by the engineer; ruled-out methods and reason in column 13 | Ch. 2 §2.3.8 |
| 7 | Device tag | Tag of the lifting device or aid | Same tag as in the lifting device schedule | Ch. 5 Table 5.1 |
| 8 | SWL | SWL of the device | Not below the load basis of Eq. 5.1 | Ch. 5 |
| 9 | Crane position | Crane position reference, where the method uses a mobile crane | Same reference as the crane position sketch | Ch. 4 Figure 4.1 |
| 10 | LZ | Laydown zone (LZ) tag | One tag per zone, shared by every row that uses it | Ch. 3 |
| 11 | Status | Draft, submitted, accepted, rejected | Only accepted rows go to a review or a print | Ch. 9 §9.3.5 |
| 12 | Review stage | Last stage at which the row was checked: 30, 60, 90%, as-built, operation | Updated at every review; a row behind the current stage is open | Ch. 6 |
| 13 | Open actions | Findings, conditions on the design, ruled-out methods, doubts, each with owner and due review | Empty only when nothing is open | Ch. 6 Table 6.1 |
| 14 | CMMS task-list key | Key of the CMMS task list the row's instruction is linked to: activity, frequency, object type | Added when the CMMS master data are built, before handover | Ch. 7 §7.4.5 |

<!-- p:p175 -->
The rules for keeping the register replace what a tool would enforce. They are written so that a reviewer can check each one:

<!-- p:p176 -->
1. **One owner, one file.** The register has one owner in maintenance engineering and one master file per unit; every other copy is a print with its revision.
2. **Bands on their own sheet.** The weight bands, frequency bands and zone grid sit on a separate sheet of the same file, from the project's philosophy, and columns 4 and 5 are computed from them (T2). A band change is made there once.
3. **No row deleted.** A part that is no longer removed is marked retired in column 13, with the reason; its row stays.
4. **A dated copy at each stage.** At each review and at the as-built review, the file is saved as a revision and not overwritten. The as-planned copy at 90% is the baseline (T10).
5. **Views by name.** Saved views in the model review application are named with the item tag and part, so that the row needs no column for them and a view is found from the row (T3).
6. **Open lines filtered before every review.** Rows with an (E) weight, no method, no device, an empty stage or open actions are listed and sent with the review agenda.
7. **The task list key added at handover.** When the CMMS master data are built, column 14 holds the task list key of each row (§9.3.6, T11).

<!-- p:p065 -->
## 9.4 On Site: Pump P-201A from Model Object to Task List

<!-- p:p066 -->
The example follows the motor of pump P-201A from Chapter 2 (§2.4) and Chapter 7 (§7.5) through a mechanical handling tool, requirement by requirement. The method, the lifting device and the review findings are those of the chapters cited; this section shows only where each is held. All values are illustrative.

<!-- p:p076 -->
**At 30% (T1, T2, T3, T8).** The engineer opens the federated model in the review application and filters the studies by the pump area. A new study is created for the motor of P-201A, with the activity motor removal for workshop overhaul, every two years. The motor's objects are selected in the model and linked to the tag. The weight, 450 kg, is entered as an estimate and marked (E). The tool computes zone W3-F2 and lists its candidate classes. A first view is saved at the motor, with the study isolated. In the minimum register of Table 9.4, the same row reads: P-201A; motor, removal for overhaul; 450 kg (E); F2, 2 years; W3-F2; method open; review stage 30%; open action "select method by 60%".

<!-- p:p077 -->
**At 60% (T3, T4, T5, T9).** The engineer walks the removal and saves views along the route and at laydown zone LZ-2. The site constraint of Chapter 2 (§2.4.2) is recorded with the method it rules out, and the method selected in §2.4 is recorded with its conditions. Its lifting device, PE-201A on the transverse beam of the rack's lowest tier above the pump set (one shared padeye or two [CHECK: author (D16)]), is created from the model objects and linked to every study it serves; LZ-2 is linked as a shared zone. At the review, finding 60-07 (Chapter 6, Table 6.1) is attached to the motor study with its view, its owner and the review by which it must be closed.

<!-- p:p078 -->
**At 90% (T5, T8, T9, T10).** Vendor data replace the estimated weight, the mark (E) is removed and the tool rechecks the zone. The SWL of the device is checked against its load basis (Chapter 5, Eq. 5.1). Finding 60-07 is closed as Chapter 6 records (§6.4.3). The study passes the quality check and becomes part of the as-planned study, kept as a revision that later changes do not overwrite.

<!-- p:p079 -->
**After construction and in operation (T3, T10, T11).** The as-built review records deviation AB-04, a cable tray in bay 3 that was rerouted; the study is revised, and a site photograph of the rerouted and raised tray is matched to the model as a view. The job card template for motor removal is inserted into the study and completed. The handling content, with the devices, loose gear, route, laydown zone and views, becomes handling work instruction HWI-P-201A-M01 (Chapter 7, Figure 7.2). Through its task list key it is passed to the task list for the motor overhaul as handling operations per phase, and the device is passed to the CMMS as a maintenance object with its examination plan.

<!-- p:p067 -->
## 9.5 Traps

<!-- p:p068 -->
- **The spreadsheet as the study, without rules.** It holds the values but not their history, their source or their link to the model. Each revision overwrites the last.
- **The matrix in the code.** One project's bands and thresholds built into a tool and imposed on the next project.
- **One line per equipment tag.** The register cannot hold 4 removable equipment parts of one pump with 4 zones.
- **The tool selects the method.** The zone is computed; the method is selected by the engineer in the model, against the site constraints.
- **Links accepted without checking.** A proposed link between a tag and a model object counts only when a person has confirmed it.
- **Screenshots without views.** An image shows the model as it was; a stored view opens again on the revised model.
- **The crane check taken for the plan of the lift.** The crane result of the tool is a preliminary lifting capacity calculation.
- **No baseline.** The as-planned study is overwritten, and the as-built review has nothing to compare against.
- **The study stops at the 90% review.** The tool produces a report, but no handling content ever reaches a task list or a shutdown job card.
- **A tool bought for its product sheet.** Candidates are compared on their features, not tested against T1 to T12.
- **A format the operator cannot open.** The study is handed over and cannot be maintained.

<!-- p:p069 -->
## 9.6 Back to the Drawing Board

<!-- p:p080 -->
The tool feeds the design in the same way as the study: through the conditions of each selected method and the findings of each review. What the tool adds is speed and completeness. A changed model object shows which removable equipment parts it affects. A revised weight shows which zones have changed. A condition that the design does not yet meet shows as an open line for the discipline that must act. To use this while the design can still change, the register, in a tool or in the minimum spreadsheet, is started at the beginning of front-end engineering design (FEED), with estimated weights and estimated frequencies, and not at the 90% review, when the findings it would show can no longer be acted on cheaply.

<!-- p:p081 -->
The model properties that the tool reads, such as tag and weight, are written into the model by the design disciplines. The Mechanical Handling Philosophy (§7.1) asks for them early, together with model objects for lifting devices, laydown zones and staging areas. The tool then links to these objects, and the engineer does not draw them again.

<!-- p:p070 -->
## 9.7 Checklist

<!-- p:p082 -->
**Checklist 9 — Selection of a mechanical handling tool against T1–T12** (form; copy and fill in, one form per candidate tool; Y yes, N no, NA not applicable)

<!-- p:p177 -->
| Project | | Candidate tool (bought, configured or in-house) | |
|---|---|---|---|
| Stage | ☐ specification ☐ selection ☐ acceptance ☐ annual review | Revision | |
| Reviewer | | Date | |

<!-- p:p178 -->
| No. | Check | Req. | Y | N | NA | Evidence or reference | Remark |
|---|---|---|---|---|---|---|---|
| C9.1 | One record per removable equipment part and maintenance activity, linked to one or more equipment tags | T1 | | | | | |
| C9.2 | Each record holds location, activity, frequency, weight and dimensions, handling and transport class, zone, routine or shutdown, handling description | T1 | | | | | |
| C9.3 | Bands, zone grid, method classes, ranking scales, crane margin and client thresholds held as project data, not in the code | T2 | | | | | |
| C9.4 | Zone computed and candidate classes listed; method selected and recorded by the engineer with ruled-out methods and conditions | T2 | | | | | |
| C9.5 | Parts whose zone changes after a band or weight change listed for recheck | T2 | | | | | |
| C9.6 | Parts and devices linked to model objects by file, path and unique identifier; links survive a reload; proposed links confirmed by a person | T3 | | | | | |
| C9.7 | Views with camera, colours, selection and marker restorable on the revised model; missing objects reported | T3 | | | | | |
| C9.8 | Isolation colours never saved into the design model files | T3 | | | | | |
| C9.9 | Study, views and registers readable without the full model review application | T3 | | | | | |
| C9.10 | Handling, crane staging and laydown zones, routes, transfer points and hatches held once and shared | T4 | | | | | |
| C9.11 | Lifting device register with tag, type, SWL, permanent or portable, location; SWL checked against Eq. 5.1, never below the hoist rating | T5 | | | | | |
| C9.12 | Loose gear register with type and SWL; loose gear listed per study | T5 | | | | | |
| C9.13 | Crane position, lift point and obstruction measured in the model; radius, boom length and angle computed (Chapter 4) | T6 | | | | | |
| C9.14 | Load chart read at the next radius outward, without interpolation; result labelled preliminary lifting capacity calculation | T6 | | | | | |
| C9.15 | Ground loads at the staging area recorded; offshore pedestal crane check available | T6 | | | | | |
| C9.16 | Handling sequence per part, each step with device and from–to; rigging, scaffolding and other aids per study | T7 | | | | | |
| C9.17 | Every value marked with its source; estimates marked until vendor data replace them | T8 | | | | | |
| C9.18 | Stage checklists per equipment type for 30, 60 and 90% and as-built | T9 | | | | | |
| C9.19 | Findings attached to studies and views, with rule, owner(s), action, criticality, close-by review, dates and both sign-offs; a typical finding linked to many items | T9 | | | | | |
| C9.20 | Quality check (draft, submitted, accepted or rejected) before a study reaches a review or print; who may change and who may accept controlled per project | T9 | | | | | |
| C9.21 | As-planned and as-built revisions kept; changes in operation recorded with MOC reference; affected task lists flagged | T10 | | | | | |
| C9.22 | Reviewed study copied exactly as the start of a similar one; catalogue copied into each project | T10 | | | | | |
| C9.23 | Job card templates by activity, frequency and equipment type, steps in the 7 phases | T11 | | | | | |
| C9.24 | Task list key held per study; handling operations per phase and device register passed to the CMMS | T11 | | | | | |
| C9.25 | Handling part of shutdown job cards and work packs produced for the shutdown project | T11 | | | | | |
| C9.26 | Open lines reported: parts without method, without device, without task list key, or on estimated data | T12 | | | | | |
| C9.27 | Every record exportable at any time in an open, documented format; studies printable as sheets | T12 | | | | | |
| C9.28 | Projects kept apart; one project's data and thresholds never visible in another | T12 | | | | | |

<!-- p:p179 -->
Where several candidates are compared, the result of each form is carried to one line of the grid below: Y where every check of the requirement is met, N where any is not.

<!-- p:p180 -->
| Candidate tool | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 | T12 | Remark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | |
| | | | | | | | | | | | | | |
| | | | | | | | | | | | | | |

<!-- p:p181 -->
| Open items (requirement not met; workaround or condition of acceptance) | Owner | Due |
|---|---|---|
| | | |
| | | |

<!-- p:p182 -->
| Sign-off | Name and discipline | Signature | Date |
|---|---|---|---|
| Prepared (maintenance engineering) | | | |
| Checked (information management or IT) | | | |
| Accepted (operator's maintenance engineering, who will keep the study after handover) | | | |

<!-- p:p083 -->
## 9.8 Takeaways

<!-- p:p084 -->
- **The output is a requirement, not a product.** The 12 requirements T1 to T12, each tied to one method of this book, define what any mechanical handling tool must do.
- **The tool carries the method; it does not replace it.** The tool computes the zone; the engineer selects the method in the model against the site constraints.
- **The register of removable equipment parts is the spine.** One record per part and maintenance activity, with every other requirement attached to it.
- **Matrices are project data.** Bands, grids, margins and any client thresholds belong to the project's philosophy, not to the code of the tool.
- **The model link keeps the study current.** Studies linked to model objects show what a design change affects, and stored views open on the revised model.
- **A crane check in the tool is a preliminary lifting capacity calculation.** It shows that a crane of a given size can make the lift from its staging area while the layout can still change.
- **Baselines make the life cycle visible.** As-planned and as-built revisions show what was planned, what was built and what was decided.
- **The study reaches the work through the task list.** Handling operations keyed to CMMS task lists, and shutdown job cards issued to the shutdown project, are produced from the register.
- **The study belongs to the plant.** A tool is acceptable only if the whole study can be exported in an open, readable format.
- **Without a tool, a minimum spreadsheet register with strict rules still carries the study.** The register has 14 columns, one row per part and activity, a dated copy at each review.
- **Start the register at FEED.** A register started early shows open conditions while the design can still change.

<!-- p:p085 -->
## References

<!-- p:p089 -->
3D Lift Plan (n.d.). *3D Lift Plan* [product website]. https://www.3dliftplan.com/ (accessed 2026-12-07).

<!-- p:p136 -->
Autodesk (2026a). *Navisworks 2026 Help: Animate Objects* [online help]. https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks/files/GUID-DD38DF54-B0A6-4B80-86D3-D7C70584CCE7.htm (accessed 2026-12-07).

<!-- p:p137 -->
Autodesk (2026b). *Navisworks 2026 Help: Overview of Clash Detective Tool* [online help]. https://help.autodesk.com/cloudhelp/2026/ENU/Navisworks-Clash-Detective/files/GUID-36D9904E-12F3-4F82-8DD3-C2103DB0BC29.htm (accessed 2026-12-07).

<!-- p:p138 -->
Autodesk (n.d.-a). *Navisworks 2027 Help: Supported CAD File Formats* [online help]. https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-1DD9E13D-7FEC-4936-B45E-C59E4A3E96EC.htm (accessed 2026-12-07).

<!-- p:p139 -->
Autodesk (n.d.-b). *Navisworks Freedom 2027 Help*: comments and markups; selection and search sets; measure [online help]. https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Freedom/files/GUID-BD49E564-502F-4D57-9F9F-8761E09DF8D9.htm ; https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Freedom/files/GUID-8FD0DD39-EC51-4C2F-BD60-6F84A3540E52.htm ; https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks-Freedom/files/GUID-F792FBD7-E753-45B2-99DD-51DFACFD23F7.htm (accessed 2026-12-07).

<!-- p:p140 -->
Autodesk (n.d.-c). *Navisworks 2027 Help: DataTools* [online help]. https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-33F98F81-8B21-4355-A6B4-1F315E3FFA7F.htm (accessed 2026-12-07).

<!-- p:p141 -->
Autodesk (n.d.-d). *Navisworks 2027 Help: Native File Formats* [online help]. https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-C6936A0B-1597-4880-83F9-7041894A4204.htm (accessed 2026-12-07).

<!-- p:p142 -->
Autodesk (n.d.-e). *Navisworks 2027 Help: Export NWD* [online help]. https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/Output_Export_NWD.htm (accessed 2026-12-07).

<!-- p:p143 -->
Autodesk (n.d.-f). *Navisworks 2027 Help: Point cloud file formats* [online help]. https://help.autodesk.com/cloudhelp/2027/ENU/Navisworks/files/GUID-13CE4AC7-A431-4701-B009-0ECB5687C92D.htm (accessed 2026-12-07).

<!-- p:p135 -->
Autodesk (n.d.-g). *Navisworks API*; *Navisworks Publisher Center* [developer pages]. https://aps.autodesk.com/developer/overview/navisworks-api ; https://aps.autodesk.com/app-store/publisher-center/navisworks (accessed 2026-12-07).

<!-- p:p144 -->
AVEVA (n.d.a). *AVEVA Everything3D 2.1 Model Reference Manual: Obstruction Settings* [online help]. https://help.aveva.com/AVEVA_Everything3D/2.1/DRMPGC/DRMPCM23.08.06.html (accessed 2026-12-07).

<!-- p:p145 -->
AVEVA (n.d.b). *AVEVA Asset Information Management software* [product page]. https://www.aveva.com/en/products/asset-information-management/ (accessed 2026-12-07).

<!-- p:p146 -->
AVEVA (n.d.c). *AVEVA Everything3D 1.1: clash utility, hard and soft clashing items* [online help]. https://help.aveva.com/AVEVA_Everything3D/1.1/DCFUG/DCFUG13.14.04.html (accessed 2026-12-07).

<!-- p:p147 -->
Bentley Systems (n.d.). *PlantSight* [product page]. https://www.bentley.com/en/products/plantsight/ (accessed 2026-12-07).

<!-- p:p148 -->
CRANIMAX (n.d.). *Planning Crane Operations with CRANEbee* [product website]. CRANIMAX GmbH. https://www.cranimax.com/en/ (accessed 2026-12-07).

<!-- p:p086 -->
Gullo, L. J. and Dixon, J. (eds.) (2021). *Design for Maintainability*. Wiley.

<!-- p:p149 -->
IBM (n.d.). *Job plan conditions* [support technote, Maximo 7.5]. https://www.ibm.com/support/pages/node/216871 (accessed 2026-12-07).

<!-- p:p150 -->
IEC 81346-1:2022. *Industrial systems, installations and equipment and industrial products — Structuring principles and reference designations — Part 1: Basic rules*. Ed. 2.0. Geneva: IEC.

<!-- p:p151 -->
IOGP (2025). *Capital Facilities Information Handover Specification (CFIHOS)*, Version 2.0, November 2025. IOGP JIP36. https://www.jip36-cfihos.org/cfihos-standards/ (accessed 2026-12-07).

<!-- p:p152 -->
ISO 14224:2016. *Petroleum, petrochemical and natural gas industries — Collection and exchange of reliability and maintenance data for equipment*. 3rd ed. Geneva: ISO.

<!-- p:p153 -->
Kent (2021). *Delivering real value with virtual reality* [company article, 12 May 2021]. https://kentplc.com/news-insights/delivering-real-value-with-virtual-reality (accessed 2026-12-07).

<!-- p:p154 -->
Leica Geosystems (n.d.). *Cyclone 3DR BIM Analysis* [product page]. https://leica-geosystems.com/products/laser-scanners/software/leica-cyclone/leica-cyclone-3dr/powerful-bim-analysis (accessed 2026-12-07).

<!-- p:p155 -->
Lenahan, T. (2006). *Turnaround, Shutdown and Outage Management: Effective Planning and Step-by-Step Execution of Planned Maintenance Operations*. Oxford: Butterworth-Heinemann (released December 2005).

<!-- p:p156 -->
Levitt, J. (2004). *Managing Maintenance Shutdowns and Outages*. New York: Industrial Press.

<!-- p:p157 -->
Liebherr (n.d.). *Crane Planner 2.0* [product page]. https://www.liebherr.com/en-gb/mobile-and-crawler-cranes/service/crane-planner-2-0-4284206 (accessed 2026-12-07).

<!-- p:p087 -->
McLeod, R. W. (2015). *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*. Gulf Professional Publishing.

<!-- p:p158 -->
NORSOK Z-018:2019. *Supplier's documentation of equipment*. Lysaker: Standards Norway.

<!-- p:p159 -->
Octave (n.d.). *Forte 3D*; *Forte Review* [product pages]. https://www.octave.com/products/schematics-3d-modeling/forte/3d ; https://www.octave.com/products/schematics-3d-modeling/forte/review (accessed 2026-12-07).

<!-- p:p160 -->
PCA (n.d.). *PCA Reference Data Library* (legacy RDL, extends ISO 15926-4) [online database]. POSC Caesar Association. https://data.posccaesar.org/rdl/ ; item example https://data.posccaesar.org/rdl/RDS402389 (accessed 2026-12-07).

<!-- p:p161 -->
SAP (n.d.a). *SAP Library (R/3 4.6C), Customer Service (CS)/Plant Maintenance: Maintenance Task Lists* [online help]. https://help.sap.com/saphelp_46c/helpdata/en/c0/04c86a4ebb11d189110000e8322f96/content.htm (accessed 2026-12-07).

<!-- p:p162 -->
SAP (n.d.b). *SAP Library (R/3 4.6C), Customer Service (CS)/Plant Maintenance: Operation* [online help]. https://help.sap.com/saphelp_46c/helpdata/en/c0/04c81c4ebb11d189110000e8322f96/content.htm (accessed 2026-12-07).

<!-- p:p163 -->
SAP (n.d.c). *SAP Library (R/3 4.6C), Customer Service (CS)/Plant Maintenance: Production Resources/Tools* [online help]. https://help.sap.com/saphelp_46c/helpdata/en/c0/04c8434ebb11d189110000e8322f96/content.htm (accessed 2026-12-07).

<!-- p:p164 -->
SAP (n.d.d). *SAP Library (R/3 4.6C), Customer Service (CS)/Plant Maintenance: Replacing Production Resources/Tools* [online help]. https://help.sap.com/saphelp_46c/helpdata/en/c0/04cd8c4ebb11d189110000e8322f96/content.htm (accessed 2026-12-07).

<!-- p:p088 -->
Sutton, I. (2017). *Plant Design and Operations* (2nd ed.). Gulf Professional Publishing.

