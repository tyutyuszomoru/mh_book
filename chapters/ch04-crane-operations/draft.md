<!-- p:p001 -->
# 4 Crane Operations and the Preliminary Lifting Capacity Calculation

<!-- p:p002 -->
The 80 kg safety valve in the opening of Chapter 1 would need a 110 t mobile crane at every removal, because no crane staging area was planned near it. The valve is light; the crane is large because it cannot be set up close to the valve. The load is not the problem; the working radius is, and the radius is fixed by the layout. Once the layout is built, the crane size follows from it for the life of the plant, at every removal and at every shutdown.

<!-- p:p003 -->
The lifting matrix of Chapter 2, which sets the handling mitigation for each removable equipment part, assigns some parts to mobile cranes: handling classes D and E. This chapter decides where those cranes stand, what they must lift at what radius, and how large they must be. Its output is the preliminary lifting capacity calculation. It is not a lifting plan, and the difference between the two documents is set out first (§4.3.1). The chapter also reuses the quantification method of Chapter 2. Crane operations depend on many parameters that can be calculated, but entering and weighting them is a matter of judgement. That judgement is made explicit and recorded.

<!-- p:p004 -->
## 4.1 The Preliminary Lifting Capacity Calculation

<!-- p:p005 -->
**Figure 4.1 — Crane position sketch** (content specification: `figures/ch04-1.md`). Plot of the unit in §4.4 with the main road, the pipe rack, the south road and the west road; the selected crane position P1 with its outrigger footprint, mats and tail swing; the candidate positions P2 and P3; a circle at each working radius used; the lift points L1 to L5 and the hook path of each lift; the exclusion zone under each lift; the live pipe rack hatched as a no-lift zone.

<!-- p:p006 -->
**Table 4.1 — Preliminary lifting capacity calculation, lift table** (onshore unit, shutdown lift set, 60% model review; all values illustrative)

<!-- p:p007 -->
| Lift | Tag and removable equipment part | Hook load | Required capacity (+15%) | Position | Radius / chart radius | Crane set-up and boom | Chart capacity | Utilisation | Flags |
|---|---|---|---|---|---|---|---|---|---|
| L1 | E-301 tube bundle with crane-supported bundle extractor | 16.1 t | 18.52 t | P1 | 10 m / 10 m | 200 t class, 41 m | 55.0 t | 29% | — |
| L2 | E-301 channel cover | 3.3 t | 3.80 t | P1 | 9 m / 10 m | 200 t class, 41 m | 55.0 t | 6% | — |
| L3 | C-303 safety valve, column top at 38 m | 2.0 t | 2.30 t | P1 | 18 m / 20 m | 200 t class, 49 m | 25.0 t | 8% | — |
| L4 | A-305 air cooler tube bundle, on structure at 12 m | 8.8 t | 10.12 t | P1 | 22 m / 24 m | 200 t class, 41 m | 23.0 t | 38% | Crane class set by radius: at 20 m or less a 100 t class crane would serve the set (layout finding) |
| L5 | E-307 tube bundle with crane-supported bundle extractor (after relocation) | 14.1 t | 16.22 t | P1 | 11 m / 12 m | 200 t class, 41 m | 48.0 t | 29% | Layout change: E-307 moved south of the pipe rack |

<!-- p:p008 -->
*Hook load: part, rigging, the crane's hook block and any device carried by the crane (Eq. 4.1); the illustrative chart is gross, so the hook block counts, here 1.6 t for the 200 t class (illustrative). Required capacity: hook load plus the project's margin, here 15%, an arbitrary value chosen for illustration; the project sets its own margin and its basis. Chart radius: the next radius outward in the load chart; values are never interpolated. Boom: the shortest boom in the chart that is not shorter than the length the lift needs (Eq. 4.3). Chart capacity: from an illustrative gross load chart, not from any manufacturer's catalogue. Utilisation: hook load divided by chart capacity (§4.3.5).*

<!-- p:p009 -->
**Table 4.2 — Preliminary lifting capacity calculation, crane position summary** (same unit; illustrative)

<!-- p:p010 -->
| Position | Crane set-up | Lifts covered | Ground and access | Handling safety conditions | Parallel work | Findings to other disciplines |
|---|---|---|---|---|---|---|
| P1, main road east of the unit | 200 t class, full outrigger base (about 8.5 m × 9 m), 2.0 m × 2.0 m mats | L1–L5 | Paved road; axle loads and outrigger loads from the catalogue checked against the road design by civil | No lift over the live pipe rack; exclusion zone under each hook path; the main road is closed along the crane footprint and its exclusion zone; emergency access by the south road | One crane serves the exchanger front and the air cooler front | Layout: E-307 moved south of the rack; A-305 lift point within 20 m of P1 would allow a 100 t class crane (open). Civil: confirm road build-up at the outrigger positions. Piping: no new lines in the hook path of L4 or in the pull space of E-301 and E-307 |

<!-- p:p011 -->
Tables 4.1 and 4.2 are the output of this chapter. Together with the sketch in Figure 4.1, they form the **preliminary lifting capacity calculation** for a unit. It records the positions where cranes are set up and the radius and capacity of every lift from those positions. It also records the crane size selected and the lifts that each position covers. The calculation answers one question early in the design: whether a crane can do each job, and which crane is needed. It is made by maintenance engineering as part of the mechanical handling study, at a stage when the answer can still change the layout.

<!-- p:p012 -->
The lift table is read from left to right. Each line starts with a removable equipment part from the lifting matrix of Chapter 2. Its hook load is the weight that the crane actually carries. The project margin turns the hook load into a required capacity. The position and the radius come from the model. The crane set-up and its chart capacity at that radius show whether the lift is possible and with which crane. The utilisation shows how close the lift comes to the limit of the crane.

<!-- p:p169 -->
The last column flags three kinds of lift: those that need a written lifting plan for a complex or critical lift under the project's triggers, those whose crane is set by radius rather than by load, and those that forced a change to the layout. Every lift is planned under the procedures of the site, flagged or not. A line with no flag is a lift that the selected crane can do from a planned position, without crossing live plant, and that needs no more than the routine planning of the site.

<!-- p:p013 -->
The position summary is the part of the calculation that goes to the other disciplines. It records the staging area that layout and civil must keep free and build for, and the ground loads that the road or the hardstanding must carry. It also states the handling safety conditions under which each position was accepted. Finally, it records what the calculation changed or asks to change. In this example the exchanger E-307 was moved, because no crane position could reach it without a lift over the live pipe rack, and the air cooler A-305 goes to layout because its radius sets the crane class. The values in both tables are illustrative; the load chart used in them does not belong to any real crane.

<!-- p:p015 -->
> *This is not a lifting plan. It answers one question early: whether a crane can do the job, and which crane is needed.*

<!-- p:p016 -->
## 4.2 Why Bother

<!-- p:p017 -->
### 4.2.1 The Crane Is Sized by the Layout

<!-- p:p018 -->
A mobile crane does not have one capacity. Its capacity depends on the radius, the boom length and the set-up, and it falls as the radius increases. A crane that lifts many tonnes close to its slewing centre lifts a fraction of that at the end of a long boom. The radius, in turn, is set by where the crane can stand and where the load is. Both are layout decisions. When nobody checks them together during design, the crane size is discovered at the first lift, and it is whatever the layout demands. The 80 kg valve of Chapter 1 is the extreme case: a light load at a long radius, lifted by a crane chosen for its reach, not for its load.

<!-- p:p019 -->
The cost of that discovery is paid again at every lift. A larger crane costs more to hire and needs more space to set up. It brings heavier axle and outrigger loads, and it may need its own transport and assembly on site. Where a crane is needed only at the plant's shutdown cycle, the excess is paid once per shutdown. Where it is needed for a routine removal, it is paid every year or two.

<!-- p:p164 -->
The pattern repeats in the studies I have made, of packages in design and of plants already built [CHECK: author, project values in this paragraph (D31)]. In one package, a tall structure on one side and paving too weak for outrigger loads on the other three left a single side for the crane. Every lift was then made at a radius of about 20 to 34 m. Items of about 1 t, a safety valve and a small condenser among them, needed a crane of the 60 t class, and the crane classes within one package ranged from 60 to 700 t.

<!-- p:p223 -->
In a built plant, a diesel fire pump inside a building had been designed to be lifted through a removable roof section, far from any crane position. The radius demanded an unnecessarily large crane; forklift access, as the electric fire pumps beside it had, would have removed the crane altogether.

<!-- p:p175 -->
Neither finding needed a new calculation method. Both needed the crane position and the radius to be looked at while the layout could still change: a second side with crane access and paving for the outriggers, or a local handling aid for the light items that are maintained often (Chapter 5). A staging area is infrastructure of the kind that is noticed only in its absence (Raheja & Gullo 2012, cited in Gullo & Dixon 2021, §5.1). The preliminary lifting capacity calculation turns the place where the crane stands, the road that brings it there and the ground that carries it into design requirements while the plot plan is still open.

<!-- p:p021 -->
### 4.2.2 The Crane Position Decided on the Day, and Waiting for the Crane

<!-- p:p022 -->
Where crane positions are not planned, they are chosen on the day of the lift, by the crane operator and the lifting team, from what the site allows at that moment. The choice is then limited to what is left: a road that must be closed, a patch of ground of unknown capacity, a position from which the load must pass over operating equipment.

<!-- p:p176 -->
A small layout choice can also change the kind of lift. In one built plant, cable trays, their supports and piping blocked the only side of a lube oil skid that a forklift could reach [CHECK: author, project case (D31)]. The pump and the motor, which a forklift could have taken out from that side, then needed a crane lifting out of the operator's sight. In the risk ranking of lifting methods that my studies use, a crane lift out of the operator's sight carries the highest risk of all, for items at grade and for items under sky. The obstruction did not make the lift heavier. It made the lift blind, and it made it blind at every removal for the life of the plant.

<!-- p:p023 -->
A dropped or swinging load can strike a person or another item of equipment (Sutton 2017, Ch. 8). Sutton reports that one of the worst hydrogen fluoride releases in the United States began this way at a Texas refinery: a crane dropped a fired heater during a lift and sheared a nozzle on a storage tank (Sutton 2017, Ch. 8).[^1]

<!-- p:p024 -->
[^1]: Sutton gives the case without name or date. It is used here as he reports it, as a single example of a dropped load striking live plant.

<!-- p:p025 -->
Sutton's aim that construction should not need heavy lifts over equipment and piping in operation, and his guidance on placing crane access and laydown zones so that lifting and swing load damage is kept low, are cited in Chapter 3 (Sutton 2017, Ch. 2).

<!-- p:p026 -->
Maintenance lifts happen in a plant that is in operation, or in a unit that is shut down beside units that are not. The same requirement therefore applies to every maintenance lift for the life of the plant. It can be met only if the crane positions are chosen in the design with the lift paths in view. A crane position that forces a lift over live plant cannot be corrected on the day of the lift; it can be corrected only in the layout.

<!-- p:p028 -->
A crane that is too large, or that cannot be set up, also costs time. Besides the active work, maintenance downtime contains logistic delay: waiting for a resource the job needs, such as a part, a skill or an item of equipment (Dhillon 1999, Ch. 3; Gullo & Dixon 2021, §15.3.1.1). Waiting for a larger crane, for a road closure, or for ground preparation at an unplanned position is logistic delay in this sense.

<!-- p:p224 -->
During a shutdown it can lie on the critical path of the unit's return to operation. During routine work it extends the time an item is out of service. In both cases the delay follows from a decision that was not taken during design, where it would have cost a line in the calculation and a reserved space on the plot plan.

<!-- p:p030 -->
## 4.3 How We Get There

<!-- p:p031 -->
The method has 9 steps. Step 1 sets the boundary of the calculation: what it is, what it is not, and where a lifting plan by others takes over. Steps 2 to 6 build the calculation itself. They cover the lift list, the candidate crane positions and the handling safety check that decides which positions and lift paths are acceptable. They then cover the radius and capacity of every lift, and the ground loads and access of the crane.

<!-- p:p171 -->
Step 7 weights the candidate positions against each other, which is where expert judgement is made measurable. Step 8 deals with lifts that run in parallel. Step 9 selects the crane, flags what others must do, and sends every finding back to the design. Each step is described with what is done, what is needed and what is produced.

<!-- p:p032 -->
### 4.3.1 Step 1: Separate the Calculation from the Lifting Plan

<!-- p:p033 -->
**Two different documents.** A lifting plan is a legally binding document [CHECK: author (D15)]. It is made only by those who own the crane or who are responsible for the lifting and rigging. The preliminary lifting capacity calculation is a design document. It is made by maintenance engineering during design, and it shows that each lift the plant will need can be done, from which position and with which size of crane. It is the reason a lifting plan can be written later without finding that the lift is impossible. It never replaces that plan, and it is labelled so on its first page.

<!-- p:p034 -->
The distinction matters because the two documents look alike. Both name a crane, a radius and a load, and both may carry a sketch of the crane position. A calculation that is mistaken for a lifting plan can lead a site team to treat a design check as approval of an operation that nobody has yet planned. The opposite error is as harmful. A project that leaves lifting to the crane contractor also leaves the crane positions to chance, and the contractor then works with whatever the layout left. Table 4.3 sets the two side by side.

<!-- p:p177 -->
**The boundary in guidance and in practice.** UK guidance from the Health and Safety Executive (HSE), in its Approved Code of Practice (ACOP) and guidance on lifting operations, divides planning into two parts: initial planning, which makes sure the equipment is suitable for the range of tasks it will be used for, and the planning of each individual lift (HSE 2014, L113, guidance paragraph 215). The preliminary lifting capacity calculation belongs to the first part; the lifting plan to the second.

<!-- p:p225 -->
My studies state the same boundary on their first page [CHECK: author (D75)]: the study rests on data sheets, drawings and good practice, and it does not replace a detailed lifting plan made with the load chart of the crane on site, the environmental conditions and the company's safety procedures. Crane positioning, the plan of each lift and the responsibility for it lie with those who do the job.

<!-- p:p035 -->
**Table 4.3 — Preliminary lifting capacity calculation and lifting plan**

<!-- p:p036 -->
| | Preliminary lifting capacity calculation | Lifting plan |
|---|---|---|
| Made by | Maintenance engineering, as part of the mechanical handling study | The crane owner or those responsible for the lifting and rigging |
| When | During design, revised at each model review and through the life of the plant | Before the lifting operation it governs |
| Purpose | To show that each lift is possible, to size and position the crane, and to change the layout where it is not | To carry out a specific lift safely |
| Crane | A crane class and set-up from manufacturers' load charts | The crane that is on site, with its own documents |
| Status | Design input to layout, civil and the shutdown handling procedure; not for execution | Legally binding for the operation [CHECK: author (D15)] |

<!-- p:p037 -->
**Where the lifting plan takes over.** Every lifting operation is planned. The duty applies to every lift under the regulations at the site and the codes that support them (see "The operational frame" below), not only to the lifts that the calculation flags. The calculation does not plan lifts. What it can see in advance is which lifts will need a written lifting plan for a complex or critical lift under the project's triggers, and it says so.

<!-- p:p231 -->
Sutton gives one published set of such triggers: the conditions under which "a lift plan should be prepared" (Sutton 2017, Ch. 8).[^2] They include nonstandard lifts and lifts that pass within 5 m of unprotected energised electrical lines. A lift over live process lines or equipment, or one that could damage them, is also on the list; Sutton stresses this case where the lines cannot be isolated, or where isolation would itself bring new hazards. Lifts that need more than one crane, and lifts that take the crane or the rigging above 80% of its capacity, complete the list.

<!-- p:p038 -->
These conditions can be read off the calculation as soon as the lift path, the crane set-up and the utilisation are known. Each lift that meets one of the project's triggers is flagged "complex or critical lift" in the lift table. The flag tells the operator, years before the lift, which removals will need a written lifting plan and a competent lifting organisation. A lift without the flag is still planned, under the routine procedure of the site for lifting operations.

<!-- p:p039 -->
[^2]: The list and its thresholds are Sutton's, given as guidance for operations. A project sets its own triggers in the Mechanical Handling Philosophy (§7.1), from the client's lifting procedures and the regulations at the site; Sutton's list is one published set.

<!-- p:p040 -->
**Other documents with similar names.** In Norway, the petroleum regulations point to NORSOK R-003:2017+AC:2018 for lifting operations offshore and to NORSOK R-005:2024 for onshore plants (Havtil, Activities Regulations §92; Technical and Operational Regulations §62). Materials handling in design comes under the Facilities Regulations §13, whose guideline asks for materials handling by mechanical systems to the extent possible and refers to NORSOK R-002 Appendix B (Havtil, Facilities Regulations §13, guideline). These are operational and design documents in their own right. None of them is the preliminary lifting capacity calculation, and none replaces it.

<!-- p:p041 -->
Construction makes its own lift studies, such as the rigging studies for large lifts in the erection sequence (Barker 2017, §3.5). Those studies serve the erection of the plant, once. The preliminary lifting capacity calculation serves its maintenance, at every removal for the life of the plant, and the two are made by different parties for different lifts. A crane position chosen for erection may be built over, fenced or occupied by a later structure by the time the first maintenance lift is due.

<!-- p:p042 -->
**The operational frame.** How a lift is planned, controlled and carried out is set by the regulations at the site and by the codes that support them. The duty to plan lifting operations appears, for example, in the Lifting Operations and Lifting Equipment Regulations 1998 (LOLER), regulation 8, in Great Britain; in Directive 2009/104/EC, Annex II, 3.2.5, across the European Union (EU) and the European Economic Area (EEA); in the Norwegian petroleum regulations cited above; and, for specific cases such as lifts with more than one crane in construction, in the rules of the US Occupational Safety and Health Administration (OSHA), 29 CFR 1926.1432.

<!-- p:p226 -->
Practice is given in codes and recommended practices such as BS 7121-1:2016, BS 7121-3:2017+A1:2019, ASME P30.1-2024 and International Association of Oil & Gas Producers (IOGP) Report 376 (published 2006, last reviewed 2022). This book does not cover the operational side. It ends where those documents begin.

<!-- p:p043 -->
**What Step 1 produces.** A first page for the calculation that states what the document is and what it is not, the triggers that the project uses to flag a complex or critical lift, and the owner of the calculation.

<!-- p:p044 -->
### 4.3.2 Step 2: Build the Lift List

<!-- p:p045 -->
**Where the lifts come from.** The lift list is drawn from the lifting matrix of Chapter 2. Every removable equipment part whose selected method uses a mobile crane enters the list. These are class D, lifting with a mobile crane, and class E, lifting with several cranes. Class E includes sub-class E2, in which a dedicated device brings the part to a transfer point and a crane then lifts it (Chapter 3). The list also includes parts pulled with a bundle extractor supported by the crane (D1 with B4 in the lifting matrix). Each line of the lift list keeps the tag and the removable equipment part of the matrix line it comes from, so that a change in one is traced to the other.

<!-- p:p046 -->
**The hook load.** The crane does not lift the part alone. It carries everything below its boom head: the part, the slings and shackles, any lifting beam or spreader, any device carried with the part, and its own hook block. The load on a crane is defined in this way in US regulation, as the external load including the weight of the load-attaching equipment (OSHA 29 CFR 1910.180(a)(26); 29 CFR 1926.1401). The hook load is the sum:

<!-- p:p178 -->
$$W_{hook} = W_{part} + W_r + W_{block} + W_{dev} \qquad \text{(Eq. 4.1)}$$

<!-- p:p179 -->
where $W_{hook}$ is the hook load, $W_{part}$ the weight of the removable equipment part, $W_r$ the rigging (slings, shackles, lifting beam or spreader), $W_{block}$ the crane's hook block and $W_{dev}$ any device carried with the part, all in tonnes (t). No dynamic factor is added here; the margin of Eq. 4.5 covers the design-stage uncertainty. A crane-supported bundle extractor (Chapter 5) is the clearest case of $W_{dev}$: the crane carries the extractor and the bundle together (Stewart & Lewis 2012, Ch. 3). The calculation records what each term contains, so that the hook load can be rebuilt when one of them changes, and it states whether the load chart already deducts the hook block (§4.3.5).

<!-- p:p047 -->
**Weight, centre of gravity and source.** The weight is that of the heaviest single piece the crane lifts, named, not the weight of the equipment. In one of my studies a turbine package of about 89 t was served by a crane sized for a 46 t part, because the machine comes out in sub-assemblies [CHECK: author, project values (D31)]. The weight comes from the lifting matrix with its source: an estimate early in design, vendor data later. An estimate shows its arithmetic and is checked against an independent value, such as vendor data for a similar part; a contingency covers uncertainty in the data, not an error in the calculation.

<!-- p:p227 -->
The centre of gravity matters as much as the weight, because an offset centre of gravity changes the way a part hangs; its marking is requested from the vendor (Chapter 5; Dhillon 1999, Ch. 7).

<!-- p:p048 -->
**Geometry of the lift.** Each lift is located in the model. The lift point is recorded with its plan coordinates and elevation. The set-down point is a laydown zone or a transfer point (Chapter 3), recorded the same way. The highest obstacle that the part, the hook and the boom must clear along the way is recorded as well. My studies state the minimum hook height of every lift against a named reference, such as a base plate or a casing split plane, because it fixes the sling angles and the height of the boom tip [CHECK: author (D75)]. The hook height needed follows from these values:

<!-- p:p180 -->
$$h_{hook} = h_{ref} + h_p + h_r + c_h \qquad \text{(Eq. 4.2)}$$

<!-- p:p181 -->
where $h_{hook}$ is the hook height needed, $h_{ref}$ the higher of the lift point elevation and the top of the highest obstacle the part must pass over, $h_p$ the height of the part, $h_r$ the height of the rigging from the top of the part to the hook, and $c_h$ the clearance kept between the underside of the part and that obstacle, all in metres above grade [CHECK: author, formula (D30)]. These values decide the boom length in Step 5.

<!-- p:p049 -->
**Equipment type.** The equipment type can change the geometry. An induced-draft air cooler is one case: its bundles are more difficult to remove, as told in Chapter 8 (Stewart & Lewis 2012, Ch. 2). For such a lift, the parts above the bundle are recorded with the obstacles, together with any part that must be removed first to free the bundle. The item-type detail belongs to Chapter 8; the lift list records only what it means for the crane.

<!-- p:p050 -->
**Removal and reinstatement.** Every removal is two jobs, removal and reinstatement (Chapter 1, Rule 5). The crane must also set the part back, and the part that goes back may differ from the part that came out, in weight or in the route by which it arrives. The lift list therefore records both directions where they differ in load or in path.

<!-- p:p051 -->
**What Step 2 produces.** A lift list, one line per lift. Each line holds the tag, the removable equipment part, the hook load and its make-up, and the weight source. It also holds the lift and set-down points, the hook height needed, whether the lift is routine or shutdown work, and its frequency from the lifting matrix. It is the support-equipment record of a maintenance task analysis, made for mobile cranes (Gullo & Dixon 2021, §7.6.5).

<!-- p:p052 -->
### 4.3.3 Step 3: Identify Candidate Crane Positions

<!-- p:p053 -->
**Where a crane can stand.** A crane position, or staging area, is a place where a mobile crane can be driven to, set up on its outriggers and operated through the arc its lifts need. Chapter 1, Rule 4, names what it needs: hardstanding of sufficient bearing capacity, space for the outriggers, and clearance for the boom. To these the calculation adds the space for the tail swing of the superstructure and counterweight, and the route by which the crane reaches the position. It also adds the space in which the crane is rigged and, for larger cranes, in which its counterweight is assembled. Each candidate position is drawn in the model as a footprint with these spaces, not as a point.

<!-- p:p054 -->
**Where candidates are found.** Roads are the first candidates, because they are built for heavy vehicles. A layout in blocks, with roads that reach every critical item of equipment and at least two ways into and out of each unit, provides many of them (Sutton 2017, Ch. 2). The auxiliary roads beside the pipe rack, which give maintenance access to the vessels and drums along it (Barker 2017, §5.2), and the space behind a tower reached by an auxiliary road (Barker 2017, §11.10; Chapter 3) are natural candidates. Paved areas within a unit and hardstanding next to a module complete the list.

<!-- p:p055 -->
**How candidates are generated.** The search starts from the lifts, not from the roads. For each lift in the list, the positions from which the lift point can be reached within a reasonable radius are marked. Lifts that share candidate positions are grouped. The aim is a small number of positions, each covering as many lifts as possible, and in particular the lifts that matter most. A small number of candidates per group is enough for the weighting in Step 7. A lift with no candidate position at all is already a finding: it goes back to the layout in Step 9, before any capacity is calculated.

<!-- p:p182 -->
**How a position is preferred.** My studies fix the crane positions, the laydown zones and the transport area on the plot before any item is analysed, because every item result depends on them. Three criteria then guide the choice of a crane position [CHECK: author, rule (D31)]. A side with a tall structure is avoided, because it adds complexity and may need dismantling. A position from which the operator can slew in one continuous movement from the item to the laydown zone and the transport area is preferred. A side whose paving cannot carry the outrigger loads is ruled out unless it is reinforced. Each crane position is lettered on the plot, and each item carries the letter of the position that can reach and lift it safely.

<!-- p:p056 -->
**What the route must allow.** The route to the position must take the crane in its travel configuration: width, clear height and turning radius. Road classes and clear heights under overhead piping are set out for pickup vehicles in Chapter 3 (§3.3.7); a crane route uses the same project values, checked for the crane. Sutton asks for spacing and access areas to be compared with the dimensions and turning circles of the cranes that maintenance and shutdowns will bring (Sutton 2017, Ch. 2).

<!-- p:p058 -->
**What must be clear overhead.** Above the position, the boom must be raised and lowered clear of pipe racks and overhead lines. Sutton suggests at least 24 m between lateral racks that cross an accessway, so that a boom can be raised and lowered between them, and a separation of 15 m between process units and a bare power line (Sutton 2017, Ch. 2). These are his figures, not rules of this book. Machinery installation practice asks the same of the installer: layout sketches showing the crane near pipe racks and overhead lines, and a route checked for overhead clearance, turning radius and road bed (API RP 686:1996, 1.2.2; check current edition). A candidate position is therefore checked in three dimensions: along the route, at the position and above it.

<!-- p:p059 -->
**Why the search is made in design.** A candidate position found in the model can be reserved, connected to a road and kept clear of new equipment for the life of the plant. A position found on the day of the lift is limited to what the layout happens to leave free.

<!-- p:p060 -->
**Offshore.** On an offshore installation the pedestal cranes are fixed, and their reach and laydown zones are described in Chapter 3. The calculation is the same in kind. The distance from the crane centre to the lift point is measured in the model, and the capacity is read from the crane's capacity-by-radius chart, on which a radius further out never carries more than one nearer in. For light offshore cranes, of up to 15 t rated capacity, the standard's load chart separates lifts on board from lifts to and from a vessel, which depend on the sea state (EN 13852-3:2021, 3.13 and Fig. 1). The calculation names the chart line it uses, normally the on-board line for maintenance lifts [CHECK: author (D34)].

<!-- p:p230 -->
Offshore cranes themselves are designed to standards such as EN 13852-1:2025 and API Spec 2C, 8th edition (2020).

<!-- p:p061 -->
**What Step 3 produces.** A set of candidate crane positions, each with its footprint, its access route and the lifts it may cover, drawn in the model and listed in the calculation.

<!-- p:p062 -->
### 4.3.4 Step 4: Handling Safety as the Deciding Criterion

<!-- p:p063 -->
**A gate, not a score.** Handling safety defines crane staging. It is the deciding criterion for where a crane is staged and what area it needs, and it is applied before the candidate positions are compared. Each candidate position, and each lift path from it, is checked against the handling safety criteria of the project. A position or a lift path that fails a criterion is not a candidate for that lift, however well it scores on reach, crane size or cost. A safety criterion is not traded against convenience. This is the same logic as the site constraints in the lifting matrix, which rule a method in or out and are not scored (§2.3.7).

<!-- p:p064 -->
**The criteria.** The criteria are set by the project in the Mechanical Handling Philosophy (§7.1), from the client's requirements and the regulations at the site. Table 4.4 lists criteria that a project may adopt, with the published sources that support each one. The list is a starting point. Each criterion is phrased so that it can be checked in the model with a yes or a no, against the lift path, the footprint of the crane and the area around the load.

<!-- p:p065 -->
**Table 4.4 — Handling safety criteria for crane staging** (candidate list; the project sets its own)

<!-- p:p066 -->
| Criterion | Checked against | Published support |
|---|---|---|
| No lift path over live process equipment or piping | Hook path and boom arc of each lift, against the plant that stays in operation during the lift | Sutton 2017, Ch. 2 (build without lifting over operating equipment); Ch. 8 (a lift plan should be prepared for lifts over live plant; affected lines protected or bled down) |
| Clearance to overhead power lines | Boom and hook path, in every slewing and luffing position used | Sutton 2017, Ch. 8 (5 m lift plan trigger); Ch. 13 (watcher when a crane is moved near lines) |
| Exclusion zone under the load kept free of people | Area under the hook path and around the set-down point | HSE 2014, L113, ACOP paras 230–232 and guidance para. 234 (no loads over occupied areas where practicable; layout organised so that no one works under a suspended load); Havtil, Activities Regulations §92 (no personnel under suspended loads) |
| Equipment protected from dropped and swinging loads and from the boom | Equipment within the slewing arc and under the hook path | Sutton 2017, Ch. 18 (offshore platform layout) |
| Space for tag line handlers outside the exclusion zone | Positions around the load from which it is guided | Sutton 2017, Ch. 8 (tag lines on loads raised by mechanical equipment) |
| Load in sight of the crane operator, or the lift recorded as out of sight | Line of sight from the crane cab to the lift point and the set-down point | Author's practice (a crane lift out of sight ranked highest risk, §4.2.2) [CHECK: author (D31)]; Directive 2009/104/EC, Annex II, 3.2.3, and HSE 2014, L113, ACOP para. 237 (guidance by a competent or responsible person where the operator cannot see the load path) |
| Emergency access and escape routes kept open while the crane is set up | Roads and routes blocked by the crane footprint and the exclusion zone | Sutton 2017, Ch. 2 (blockage of access roads by construction equipment; two or more approaches and exits per unit) |
| Crane engine not an uncontrolled ignition source | Position of the crane relative to hazardous areas | Sutton 2017, Ch. 3 (mobile engines, including those of cranes, among the ignition sources) |
| Ground able to carry the crane | Outrigger and axle loads (Step 6) | Manufacturer's crane catalogue; civil design of the ground |

<!-- p:p067 -->
**Why a gate.** In a weighted score, good results on some criteria can compensate a bad result on another. A position that covers every lift with one small crane on a paved road would score well on every other criterion, even if one of its lift paths crossed a live pipe rack. If safety were one weighted criterion among several, that position would win on points. The gate prevents that. It also keeps the scoring in Step 7 to its purpose. The panel compares only positions that are already acceptable, and its judgement is spent on convenience and cost, where trade-offs are legitimate. A position that fails the gate for one lift may still pass it for the others; the gate acts per lift path, not per position.

<!-- p:p068 -->
**Lifts over live plant.** A crane position is acceptable only with the lift paths that go with it. A lift path over live process equipment brings the risk of the Texas refinery case (§4.2.2) into the design, and with it the precautions needed before every lift: lines that the lift could affect protected or bled down, hot work nearby stopped until the lift is over, and a work permit for the crane near in-service equipment (Sutton 2017, Ch. 8; Ch. 10). Each precaution is repeated at every removal, and each takes time from the shutdown or from production.

<!-- p:p069 -->
**Racks that stay live.** Where a unit is shut down and its neighbours are not, the pipe racks that serve the neighbours stay live. A lift path that crosses such a rack fails the criterion even during a shutdown. The way to meet the criterion is a position from which the lift path avoids the live plant, and finding one is a layout question.

<!-- p:p070 -->
**What Step 4 produces.** For each candidate position, the lifts it may cover with an acceptable lift path, the lifts it may not, and the reason. The excluded combinations are recorded, because they explain later why the selected position is where it is.

<!-- p:p071 -->
### 4.3.5 Step 5: Radius, Height and Capacity per Lift

<!-- p:p072 -->
**The radius.** The working radius of a lift is the horizontal distance from the slewing centre of the crane to the hook, with the hook over the lift point or the set-down point. It is measured in the model from the slewing centre on the candidate position, never read by eye from a drawing, because distances estimated by eye are often wrong (Chapter 6). In plan it is the elementary distance $R = \sqrt{(x_L - x_C)^2 + (y_L - y_C)^2}$, with $x_C$, $y_C$ the plan coordinates of the slewing centre and $x_L$, $y_L$ those of the lift point or the set-down point, in metres.

<!-- p:p184 -->
A lift has at least two radii, one at each end, and the hook path between them may pass through a larger one. For a bundle pulled with a crane-supported extractor, the radius changes as the bundle is withdrawn, so both ends of the pull are measured. The governing radius is the largest radius at which the crane carries the load.

<!-- p:p073 -->
**The height and the boom.** The boom must be long enough to bring the hook to the hook height of Eq. 4.2 at the governing radius. The tip of the boom stands above the hook by the height of the hook block and the boom head. This hook allowance grows with the crane class, because larger cranes carry larger blocks; the example of §4.4 takes 1.8 m for the 60 t class, 2.5 m for the 100 t class and 3.0 m for the 200 t class, all illustrative [CHECK: author, hook allowance per class (D30)]. For a straight boom, the geometry is a right triangle between the boom foot pivot, the boom tip and the ground (Figure 4.2):

<!-- p:p185 -->
$$h_{tip} = h_{hook} + a_{hb} \quad \text{and} \quad L_b \ge \sqrt{R_f^2 + (h_{tip} - h_0)^2} \qquad \text{(Eq. 4.3)}$$

<!-- p:p186 -->
where $h_{tip}$ is the boom tip height above grade, $a_{hb}$ the hook allowance, $L_b$ the boom length, $h_0$ the height of the boom foot pivot above grade, and $R_f$ the horizontal distance from the boom foot pivot to the boom tip, all in metres. $R_f$ is the radius corrected for the offset of the pivot from the slewing centre, taken from the crane's data. Where $h_0$ is not known, the lowest value in the catalogue is used, because it asks for the longer boom. The boom must also pass over the highest obstruction between the crane and the lift point:

<!-- p:p187 -->
$$\theta_b = \arccos(R_f / L_b) \quad \text{and} \quad h_0 + x_{obs} \cdot \tan\theta_b \ge h_{obs} + c_b \qquad \text{(Eq. 4.4)}$$

<!-- p:p188 -->
where $\theta_b$ is the boom angle above the horizontal in degrees (°), $x_{obs}$ the horizontal distance from the boom foot pivot to the obstruction, $h_{obs}$ its height and $c_b$ the clearance kept between the underside of the boom and the obstruction, all in metres. Pipe racks, structures and the equipment beside the lift point are the usual obstructions. The calculation records, for each lift, the lift point, the hook clearance, any obstruction point with its boom clearance, and the resulting boom length, boom angle and radius.

<!-- p:p189 -->
**Figure 4.2 — Boom geometry of a lift** (content specification: `figures/ch04-2.md`). Side view of a mobile crane on its outriggers with the slewing centre, the boom foot pivot at $h_0$, the boom at angle $\theta_b$ and length $L_b$, the boom tip at $h_{tip}$, the hook block allowance $a_{hb}$, the rigging and the part at the lift point, the radius $R$ and an obstruction at $x_{obs}$ with height $h_{obs}$ and clearance $c_b$.

<!-- p:p172 -->
A light part lifted at a great height can need a long boom and therefore a large crane. A safety valve at the top of a column is such a part: its weight is a fraction of the crane's capacity.

<!-- p:p074 -->
**The required capacity.** The required capacity of each lift is its hook load plus a margin, and it must not exceed the chart capacity at the radius and boom length used:

<!-- p:p190 -->
$$C_{req} = W_{hook} \times (1 + k_m) \le C_{chart} \qquad \text{(Eq. 4.5)}$$

<!-- p:p192 -->
where $C_{req}$ is the required capacity, $k_m$ the project margin as a fraction, and $C_{chart}$ the capacity read from the load chart for the set-up, boom length and chart radius used, in tonnes. The margin form is the method of this book [CHECK: author, formula (D30)]; the limit is the rated capacity, which lifting regulations do not allow to be exceeded (for example OSHA 29 CFR 1910.180(h)(1)(i)). The margin is the project's, set in the Mechanical Handling Philosophy with its reason. It keeps the preliminary calculation on the safe side of the uncertainty that exists at design stage, when weights are still estimates and the crane is still a class rather than a machine. The example uses $k_m$ = 0.15.

<!-- p:p075 -->
**Reading the load chart.** The capacity of a crane is read from the load charts of its manufacturer, such as the Liebherr mobile crane catalogues. A load chart gives the capacity for each combination of boom length and radius, for one set-up of the crane: its counterweight, its outrigger base and, where fitted, its jib. A crane on a position where its outriggers cannot be fully extended works from a different chart, with lower values.

<!-- p:p228 -->
The notes of the chart state what its values include. On a gross chart, everything below the boom head, the hook block included, must come out of the tabulated value, so all of it is counted in the hook load. Where the notes state that the hook block is already deducted, $W_{block}$ is left out of Eq. 4.1 [CHECK: author, chart convention of the catalogues used (D29)]. The calculation records which basis it used. Because the hook block belongs to the crane class, the hook load is final only once the class is chosen: the check is made with the block of the class first tried and repeated once with the block of the class selected.

<!-- p:p076 -->
**Reading on the safe side.** The chart is read conservatively. The boom length used is the shortest tabulated length that is not shorter than the length needed. At that boom length, the radius used is the next tabulated radius outward from the radius needed. Values are never interpolated between chart points, and where a chart gives the same point twice, the lower capacity is taken. Where a dimension of the crane that affects the geometry is not known, such as the height of the boom root above the ground, the value that gives the safe answer is used.

<!-- p:p077 -->
**From the chart to a proposal.** For each lift, every crane set-up in the catalogue whose chart meets the required capacity at the radius and boom length needed is a candidate. The candidates are ordered by nominal capacity, then by counterweight and jib, and the first that fits is proposed. The proposal is not a decision. It is accepted by a person, who knows things that the chart does not show. The person knows whether the set-up can be built on the position, whether that crane class is available in the region, and whether a slightly larger crane would also cover the next lift. The accepted proposal is recorded with an extract of the load chart that marks the lift: radius, height, boom and hook load against capacity.

<!-- p:p193 -->
**The record of each selection.** A crane class taken from a sample chart without its set-up recorded cannot be rechecked later. Each accepted proposal therefore names the chart, the set-up behind it (counterweight, outrigger base, boom and jib), the line read and what the hook load contains. Wind limits are not set by the calculation; they belong to the crane manufacturer and the lifting plan. The calculation does record the lifts of parts with a large wind area, such as an air cooler bundle, so that the shutdown plan allows for weather hold points, as my studies do for stack sections and flare tips [CHECK: author, project case (D31)].

<!-- p:p078 -->
**Utilisation.** For each accepted lift, the utilisation is the hook load divided by the chart capacity at the radius used, both on the basis stated for the chart: the elementary ratio $u = W_{hook} / C_{chart}$.

<!-- p:p195 -->
It shows how close the lift comes to the limit of the crane. A low utilisation at a long radius shows a crane chosen for reach. A high utilisation flags a lift as complex or critical if the project's trigger is a share of capacity, as in Sutton's 80% (§4.3.1).

<!-- p:p196 -->
**Two checks, two bases.** The margin and the trigger are two valid checks with different jobs. The margin acts on the required capacity (Eq. 4.5): it covers the uncertainty of design-stage weights and decides whether the crane class can do the lift at all. The trigger acts on the utilisation: it follows Sutton's 80% of crane capacity and decides whether the lift is flagged as complex or critical. With a 15% margin, a lift that passes Eq. 4.5 has a utilisation of at most 1/1.15, or 87%. A lift between 80% and 87% therefore passes the capacity check and is still flagged.

<!-- p:p197 -->
**The weight reserve.** A lift whose feasibility rests on an estimated weight also shows how much heavier the part may become before the crane class no longer fits:

<!-- p:p198 -->
$$\Delta W = C_{chart} / (1 + k_m) - W_{hook} \qquad \text{(Eq. 4.6)}$$

<!-- p:p199 -->
where $\Delta W$ is the weight reserve in tonnes. A reserve smaller than the uncertainty of the estimate is a flag: the lift is rechecked when the vendor weight arrives.

<!-- p:p079 -->
**What Step 5 produces.** For every lift and every candidate position that passed Step 4: the governing radius, the boom length, the boom angle and the hook height, the required capacity, the smallest crane set-up that meets it with its chart reference, the chart capacity, the utilisation and the weight reserve.

<!-- p:p080 -->
### 4.3.6 Step 6: Ground Loads and Access for the Crane

<!-- p:p081 -->
**Two loads, two checks.** A mobile crane loads the ground twice: through its axles while it travels to the position, and through its outriggers while it lifts. I take both from the manufacturers' crane catalogues, such as Liebherr's, which give the load per axle when travelling and the support loads on the outriggers during lifting [CHECK: author (D75)]. The two loads lead to two separate checks. The travel check covers the route: roads, culverts, pipe crossings, trenches and buried services along the way to the position. The lifting check covers the position itself. It checks the ground or the hardstanding under each outrigger, for the worst combination of load, radius and slewing angle in the lift set.

<!-- p:p082 -->
**The travel route.** A route that is wide and high enough for the crane may still be unable to carry it. Buried lines under roads are one such point. Sutton gives general guidance on minimum soil cover for underground piping, with larger cover for areas with heavy traffic and road crossings than for areas inaccessible to heavy traffic (Sutton 2017, Ch. 4). A buried line laid for normal traffic, crossed by a heavy crane, needs a check. The calculation lists each crossing on the route with the axle load from the catalogue, and the civil discipline confirms the crossing or specifies protection.

<!-- p:p083 -->
**The set-up position.** The outrigger loads are concentrated, and they are highest under the outriggers on the side of the load. The maximum support load of the selected set-up is calculated by the crane owner or supplier from the weight and radius of the lift; at design stage it is taken from the manufacturer's outrigger-load data for the worst lift of the set, not as the maximum support force of the crane class. The calculation turns it into a bearing pressure under the outrigger float, or under the mat placed beneath it, in the way the manufacturer's own worked method does (Liebherr 2022):

<!-- p:p200 -->
$$q = F_o / A \le q_{allow}, \quad \text{hence} \quad A_{req} = F_o / q_{allow} \qquad \text{(Eq. 4.7)}$$

<!-- p:p202 -->
where $F_o$ is the maximum outrigger load in kN, $A$ the bearing area of the float or mat in m², $q$ the resulting pressure in kN/m², $q_{allow}$ the allowable bearing pressure of the ground or hardstanding, and $A_{req}$ the mat area needed (Liebherr 2022). The manufacturer reduces the area of a float with rounded edges by 20%, because the outer edge carries no load, and gives typical ground values only as indications, with the advice to commission a ground study where in doubt (Liebherr 2022).

<!-- p:p229 -->
The equations assume a mat stiff enough to spread the load over its whole area. The civil discipline gives $q_{allow}$, confirms the mat and the ground or designs the hardstanding, and records the result against the position; ground loads from mobile cranes are also treated in BS 7121-3:2017+A1:2019, Annex C.

<!-- p:p084 -->
**What lies under the position.** A paved surface says little about what lies beneath it. The sewers, drains, firewater mains and buried cables of a process unit run below ground and take plot space of their own (Barker 2017, §3.7). My studies set two rules for the outriggers [CHECK: author, project values (D31)]. The outrigger plates are never placed over sewers, conduits or other buried services. The outriggers are fully extended, as the chart assumes, and kept at least 1 m from manholes and trenches.

<!-- p:p167 -->
Any of these can lie under the place where an outrigger will stand. The underground services are therefore overlaid on the footprint of each candidate position in the model. A service under an outrigger pad is a finding for civil and piping, in the same way as a crossing on the route. Found in design, it is resolved by moving the pad, protecting the service or routing the service elsewhere. Found on the day of the lift, it stops the lift or moves the crane to a longer radius.

<!-- p:p085 -->
**What happens without the check.** A crane that cannot reach its position, or cannot be set up on it, is a crane that has been mobilised for nothing. The lift waits while the route or the ground is reinforced, or the crane is moved to a position further away, where the radius grows and the capacity falls. In the worst case the ground gives way under an outrigger during the lift. Two lines in the calculation, the axle load and the outrigger load of the selected set-up, are enough to put the question to the civil discipline while the roads and the paving are still being designed.

<!-- p:p086 -->
**What Step 6 produces.** For each candidate position and its route: the axle loads and the maximum outrigger load of the selected set-up, the mat size and bearing pressure, the crossings and areas to be checked, and the civil discipline's confirmation or requirement.

<!-- p:p087 -->
### 4.3.7 Step 7: Weight the Positions

<!-- p:p088 -->
**Many parameters, one decision.** After Steps 4 to 6, each candidate position carries a set of results. These are the lifts it covers with an acceptable lift path, the crane it needs, the ground and access conditions, and what its staging blocks around it. Many of these can be parameterised and calculated. Entering them, and deciding how much each one counts, is a matter of judgement. The position that is chosen should be safe and should reach the most items, or the most important ones. Step 7 makes the judgement behind "most important" explicit. It uses the method set out in Chapter 2: criteria scored on anchored scales, weighted, and agreed by the members of a panel (§2.3.6).

<!-- p:p089 -->
**The criteria.** Handling safety is not among the weighted criteria, because it has already acted as a gate in Step 4. The positions that remain are compared on criteria such as the following:

<!-- p:p090 -->
- **Coverage:** the lifts that the option serves with an acceptable lift path, each counted by its importance. A lift served from a second position counts as covered; the second position is counted once, under crane fleet.
- **Crane fleet:** the size and number of cranes that the option needs for its lifts, including any second crane for lifts that one position cannot cover.
- **Ground and access:** the work needed to bring the crane to the position and to set it up: road crossings to be checked, hardstanding or mats to be provided, obstacles on the route.
- **Interference:** what the staging and its exclusion zones block while the crane is there: roads, emergency access, other work fronts, operating plant.

<!-- p:p091 -->
The project may add criteria, such as the margin between the lifts and the limits of the crane, which shows how sensitive a position is to a change in vendor weights.

<!-- p:p092 -->
**Importance of a lift.** Not every lift counts the same in the coverage criterion. A project may weight each lift by its frequency band and by the criticality of the part, both taken from the lifting matrix (§2.3.3, §2.3.4). A crane lift that recurs as routine work every year or two weighs more than a lift made once per shutdown cycle, because the position will be used for it many times. A part on the critical path of a production loss weighs more than a part whose removal can wait. The weighting is recorded, so that a reader of the calculation can see why a position that covers fewer lifts was preferred to one that covers more.

<!-- p:p093 -->
**Table 4.5 — Anchored scales for crane positions** (illustrative; the project sets its own anchors; levels 2 and 4 lie between the anchors, as in Chapter 2)

<!-- p:p094 -->
| Score | Coverage | Crane fleet | Ground and access | Interference |
|---|---|---|---|---|
| 1 | All lifts of the group, the important ones included | One crane of the smallest class that serves the group | Paved road or prepared hardstanding; no crossings to check | Nothing blocked that operations or other work needs |
| 3 | Most lifts; one lift of low importance not covered | One larger crane, or a second set-up of the same crane | Some crossings or ground to check; minor preparation | A road or work front blocked, with an alternative available |
| 5 | Important lifts not covered | Two or more cranes, or a crane far larger than the loads | Hardstanding to be built, or a route over buried lines to be protected | Emergency access or a live work area blocked with no alternative |

<!-- p:p095 -->
**Weights.** The criteria are combined with weights that express the priorities of the project, and the option with the lowest weighted total ranks first. The weights are agreed once per project and recorded in the Mechanical Handling Philosophy. The structure is that of a maintainability trade study: a decision matrix of design criteria against design options, with weighted criteria (Gullo & Dixon 2021, §2.5.5).

<!-- p:p096 -->
**The panel.** The scores are entered by the panel of §2.3.6. For crane positions the panel is joined by the civil and layout engineers, who know the ground and the access. A title alone does not make a member able to judge crane positions; that capacity is measured against the task, not against what the organisation happens to have (McLeod 2015, Ch. 13).

<!-- p:p097 -->
**Guarding the judgement.** The panel scores each position independently before the scores are compared, because the first crane size named in a meeting anchors every estimate that follows it (Kahneman 2012, cited in McLeod 2015, Ch. 12). The conditions under which intuitive judgement can be trusted are set out in §2.3.6. For crane positions, the panel is therefore chosen for its experience of setting up cranes on comparable plots and seeing the results, not for its position in the project.

<!-- p:p100 -->
**What Step 7 produces.** A ranking of the candidate positions for each group of lifts, with the scores, the weights, the reasons, and the position selected.

<!-- p:p101 -->
### 4.3.8 Step 8: Parallel Activities and the Crane Fleet

<!-- p:p102 -->
**The rule for parallel work.** If two operations run in parallel, and one needs a larger crane and the other a smaller one, the larger crane is used for both, rather than two cranes on site. One crane on site needs one mobilisation, one staging area, one set of ground checks and one lifting organisation, and its slewing arc cannot clash with a second crane's. The condition is that the larger crane can reach both sets of lifts, either from one position or with a planned move between two positions. Step 8 checks this condition and records the crane fleet that the lift set needs.

<!-- p:p203 -->
**The combination rule.** My studies write each item's handling procedure as if nothing else were dismantled at the same time. When several items are maintained together, the instructions of the largest and heaviest item lead, and the largest crane needed by any item of the combination serves the whole job, the lighter lifts included. The rule holds only if the large crane can make each lighter lift from its own set-up. Its chart is therefore read again at the radius of every light item from the position the large crane occupies, because that position may put a light item at a radius that no single-item check ever covered [CHECK: author, rule (D31)].

<!-- p:p103 -->
**Where parallel work comes from.** Parallel crane work arises at shutdowns, when many items of a unit are opened at the same time. Shutdowns are run as projects, not from the computerised maintenance management system (CMMS) (Chapter 7). Running maintenance tasks in parallel cuts downtime considerably (Gullo & Dixon 2021, §6.4.9), and it puts two crane work fronts side by side.

<!-- p:p104 -->
**Temporary risk.** Shutdowns are also periods of high temporary risk, in which some risks exist only while the work lasts (McLeod 2015, Ch. 12). A simultaneous operations (SIMOPs) plan is needed whenever two or more project or maintenance activities run at the same time (Sutton 2017, Ch. 9). Sutton's example of a heavy lift over the piping of a facility that has not been shut down is cited in Chapter 3.

<!-- p:p105 -->
**Recording which lifts may run together.** For a shutdown lift set, the calculation groups the lifts into work fronts and states which fronts are expected to need a crane at the same time. For each pair of fronts it records whether one crane can serve both, and from which positions. A crane matrix in the form of a SIMOPs matrix, with each combination of activities marked as allowed, restricted with additional controls, or prohibited (Sutton 2017, Ch. 9), shows where two cranes would work side by side. Where two cranes do work together, their overlapping radii are a collision hazard to be avoided (Directive 2009/104/EC, Annex II, 3.2.1). The crane matrix finds such conflicts while the layout can still change.

<!-- p:p107 -->
**Drawings for the shutdown.** A SIMOPs process starts from scale drawings of each step with the exclusion and restriction zones marked (Sutton 2017, Ch. 9). The crane position sketch of the calculation (Figure 4.1) is the design-stage version of such a drawing. It shows each crane footprint with its tail swing, the hook paths and the exclusion zone under each lift. Where two work fronts are planned side by side, the sketch shows whether their zones overlap, and whether a road or an escape route is closed by both at once. The shutdown project later draws its own plans for the actual cranes, but it starts from positions and zones that the design has already kept free.

<!-- p:p108 -->
**The crane fleet.** The result of Step 8 is the crane fleet for the lift set: the number of cranes, their classes and set-ups, the positions each one uses, and the order in which it moves between them. For a routine lift, the fleet is the crane hired for that task. For shutdown lifts, the fleet becomes an input to the shutdown handling procedure (Chapter 7), where the shutdown project plans the actual cranes. A shutdown crane that is on site for the whole event makes one more lift cheap (§2.3.3), and the fleet records which lifts it can take on.

<!-- p:p109 -->
**What Step 8 produces.** The crane fleet with its positions, the work fronts it serves, and the record of which lifts may run together.

<!-- p:p110 -->
### 4.3.9 Step 9: Select, Flag and Feed Back

<!-- p:p111 -->
**Selection.** For each position, the crane selected is the set-up that covers all the lifts accepted for that position at the required capacity, with the fleet decided in Step 8. The calculation records it in the position summary (Table 4.2), with the lifts covered, the ground and access conditions, and the handling safety conditions under which the position was accepted.

<!-- p:p112 -->
**Flags.** Each lift line then carries its flags. The first flag marks the lifts that will need a written lifting plan for a complex or critical lift under the project's triggers (§4.3.1); every other lift is still planned under the routine procedure of the site. The second marks lifts where the crane needed is far larger than the load, because of radius or height rather than weight. A project may define this flag by a ratio between the crane class and the hook load, or leave it to the panel. The third marks lifts that cannot be made from any position that passed the handling safety gate. A lift with the third flag has no acceptable solution in the current layout.

<!-- p:p113 -->
**Back to the layout.** The second and third flags are layout findings, raised for the discipline that can act, at the next model review (Chapter 6). Each states the crane that the current layout needs and the crane that the change would allow. The three ways to act on them are set out in §4.6.

<!-- p:p114 -->
**Weighing the change.** A layout change has a cost, and so does a larger crane at every lift. The two are compared by the life cycle costing of Chapter 2 (§2.4.3, Eq. 2.1–2.3), against a do-nothing baseline and with a test of sensitivity before the choice is made with the owner or operator (Gullo & Dixon 2021, §6.4.6).

<!-- p:p115 -->
**The crane case.** For a crane position, the do-nothing alternative is the larger crane at every lift for the life of the plant. The change is the cost of moving the item or building the staging area once. The downtime of each alternative is counted as well, because it usually weighs most when the benefits of design for maintainability are judged (Gullo & Dixon 2021, §6.4.6). For a crane lift, it is the time the larger crane adds to each removal: its longer mobilisation, its assembly on site, the road closure and the waiting described in §4.2.2. At a shutdown, where crane work can lie on the critical path, that time is production lost.

<!-- p:p116 -->
**A living calculation.** The calculation is first made at the 30% model review for the heaviest lifts and the main crane positions. It is complete for every crane lift by the 60% review, and closed at the 90% review, when it becomes part of the as-planned mechanical handling study (Chapter 6).

<!-- p:p168 -->
The early start matters. A prediction showing that a requirement will be missed goes back to the designers at once, while the change is still affordable (Gullo & Dixon 2021, §7.3.5). A crane finding at the 30% review moves a symbol on a plot plan; the same finding at the 90% review moves foundations, piping and cable routes.

<!-- p:p117 -->
**After the 90% review.** The calculation does not stop at the 90% review either. Construction changes are checked against the staging areas and lift paths in the as-built review (Chapter 6, §6.3.8). The shutdown lifts pass to the shutdown handling procedure, and the routine crane lifts to the handling work instructions (Chapter 7). When a lifting plan is later written for one of these lifts, it starts from a planned position. The ground has been checked, and the crane class has been shown to fit.

<!-- p:p118 -->
**What Step 9 produces.** The preliminary lifting capacity calculation as shown in §4.1: the lift table, the position summary, the crane position sketch, and the list of findings for the other disciplines.

<!-- p:p119 -->
## 4.4 On Site: A Shutdown Lift Set on an Onshore Unit

<!-- p:p120 -->
### 4.4.1 The Unit and Its Lift List

<!-- p:p121 -->
The example is an onshore process unit at the 60% model review. The main road runs north to south along the east side of the unit. The unit's main pipe rack runs east to west across its northern part and continues across the main road to the neighbouring units. Because it carries their lines, the rack stays live when this unit is shut down.

<!-- p:p122 -->
South of the rack stands a shell-and-tube exchanger, E-301, close to the main road. A column, C-303, stands west of E-301, with a safety valve at its top at 38 m. An air cooler, A-305, stands on its own structure in the north-west of the unit, south of the rack, with its tube bundles at 12 m. North of the rack, against the unit boundary, stands a second exchanger, E-307. A south road runs along the southern edge of the unit and a west road along its western edge, and a paved area at the southern edge can take a crane. All weights, dimensions and crane capacities in this example are illustrative.

<!-- p:p123 -->
The lifting matrix (Chapter 2) gives 5 crane lifts, all shutdown work. The E-301 bundle is pulled with a bundle extractor supported by the crane, and its channel cover is lifted before it. The safety valve of C-303 is lifted from the column top to grade. The A-305 bundle is lifted from its structure. The E-307 bundle, like that of E-301, is pulled with a crane-supported extractor. Every set-down point is a laydown zone beside the crane position, at a smaller radius than the lift point, so the lift point governs each radius. The exchanger work and the air cooler work form two work fronts that the shutdown plan runs at the same time.

<!-- p:p125 -->
**Table 4.6 — Lift list** (illustrative; first pass with the hook block of the 100 t class)

<!-- p:p126 -->
| Lift | Part | Part weight | Rigging | Hook block | Device on hook | Hook load (Eq. 4.1) | Required capacity (+15%) | Hook height needed (Eq. 4.2) |
|---|---|---|---|---|---|---|---|---|
| L1 | E-301 tube bundle | 9.0 t (vendor) | 0.5 t | 0.7 t | Bundle extractor 5.0 t[^4] | 15.2 t | 17.48 t | 9.0 m |
| L2 | E-301 channel cover | 1.5 t (vendor) | 0.2 t | 0.7 t | — | 2.4 t | 2.76 t | 6.0 m |
| L3 | C-303 safety valve | 0.3 t (vendor) | 0.1 t | 0.7 t | — | 1.1 t | 1.27 t | 41.3 m |
| L4 | A-305 tube bundle | 6.8 t (estimate) | 0.4 t | 0.7 t | — | 7.9 t | 9.09 t | 17.0 m |
| L5 | E-307 tube bundle | 7.0 t (vendor) | 0.5 t | 0.7 t | Bundle extractor 5.0 t | 13.2 t | 15.18 t | 9.0 m |

<!-- p:p127 -->
The hook block and the hook allowance are properties of the crane class. The example takes 0.5 t and 1.8 m for the 60 t class, 0.7 t and 2.5 m for the 100 t class, and 1.6 t and 3.0 m for the 200 t class, all illustrative [CHECK: author, hook block masses (D29); hook allowances (D30)]. A real calculation takes both from the crane's data. Table 4.6 is the first pass, with the 100 t class block; each class is checked with its own block in Table 4.8, and the selected class in Table 4.1. The chart of Table 4.7 is gross, so the block is part of every hook load. The A-305 bundle weight is still an estimate, marked for replacement when the vendor data arrive.

<!-- p:p204 -->
For L4, Eq. 4.1 and Eq. 4.5 give, first with the 100 t class block and then, once the 200 t class is selected (§4.4.2), with its block:

<!-- p:p205 -->
$$W_{hook} = 6.8\ \text{t} + 0.4\ \text{t} + 0.7\ \text{t} + 0\ \text{t} = 7.9\ \text{t}; \quad C_{req} = 7.9\ \text{t} \times 1.15 = 9.09\ \text{t}$$
$$W_{hook} = 6.8\ \text{t} + 0.4\ \text{t} + 1.6\ \text{t} + 0\ \text{t} = 8.8\ \text{t}; \quad C_{req} = 8.8\ \text{t} \times 1.15 = 10.12\ \text{t}$$

<!-- p:p174 -->
[^4]: The extractor weight is an illustrative value. It lies within the range that one maker states for its crane-suspended extractors, 5,000 to 13,500 kg (Peinemann n.d.-a). The project takes the weight of the extractor it will use from that extractor's data.

<!-- p:p128 -->
### 4.4.2 Candidate Positions and Capacity

<!-- p:p129 -->
Three candidate positions are found. P1 is on the main road, east of E-301. P2 is the paved area at the southern edge of the unit, south of E-301, reached from the south road across a culvert. P3, on the west road beside A-305, can serve the air cooler alone. Table 4.7 gives the illustrative load chart used for all three. Each lift is read at its own boom length: the shortest boom in the chart that is not shorter than the length Eq. 4.3 gives for the radius and hook height of the lift, with the hook allowance of the class. The lifts near grade are read on the shortest boom of each class; the safety valve L3 needs a long boom.

<!-- p:p206 -->
**Geometry of L3 from P1.** In plan, the safety valve lies 17.5 m west and 4.2 m south of the slewing centre at P1. The valve sits on the column top at 38.0 m; its height is 0.8 m, the rigging 1.5 m and the clearance kept above the column top 1.0 m (illustrative). The radius and Eq. 4.2 give:

<!-- p:p207 -->
$$R = \sqrt{17.5^2 + 4.2^2} = \sqrt{306.3 + 17.6} = \sqrt{323.9} = 18.0\ \text{m}$$
$$h_{hook} = 38.0\ \text{m} + 0.8\ \text{m} + 1.5\ \text{m} + 1.0\ \text{m} = 41.3\ \text{m}$$

<!-- p:p208 -->
**Boom of L3.** With the 3.0 m hook allowance of the 200 t class, and the boom foot pivot at 2.0 m and taken at the slewing centre (illustrative), Eq. 4.3 gives the boom length needed. The 41 m boom of Table 4.7 is too short, so the lift is read on the 49 m boom. At 49 m, Eq. 4.4 gives the boom angle and the clearance over the platform of E-301, 6.0 m high at 7.0 m from the pivot, with 2.0 m boom clearance:

<!-- p:p209 -->
$$h_{tip} = 41.3\ \text{m} + 3.0\ \text{m} = 44.3\ \text{m}$$
$$L_b \ge \sqrt{18.0^2 + (44.3 - 2.0)^2} = \sqrt{324.0 + 1789.3} = \sqrt{2113.3} = 45.97\ \text{m} \rightarrow 49\ \text{m}$$
$$\theta_b = \arccos(18.0 / 49) = 68.4^\circ$$
$$2.0\ \text{m} + 7.0\ \text{m} \times \tan 68.4^\circ = 2.0\ \text{m} + 17.7\ \text{m} = 19.7\ \text{m} \ge 6.0\ \text{m} + 2.0\ \text{m} = 8.0\ \text{m}$$

<!-- p:p232 -->
The boom needed, 45.97 m, lies within a few centimetres of 46 m. On a crane with a 46 m boom, the hook allowance alone would decide whether that boom passes, which is why the allowance is taken for the class and not as one value for every crane.

<!-- p:p130 -->
**Table 4.7 — Load chart extract** (capacity in t by boom length and radius, full outrigger base, full counterweight, 360° slewing; gross values, from which hook block, rigging and devices are deducted; illustrative and rounded down, not from any manufacturer's catalogue; – not used)

<!-- p:p131 -->
| Crane class | Boom | 8 m | 10 m | 12 m | 16 m | 20 m | 24 m | 28 m |
|---|---|---|---|---|---|---|---|---|
| 60 t class | 20 m | 20.0 | 14.0 | 11.0 | 7.5 | – | – | – |
| 60 t class | 31 m | 17.0 | 14.0 | 11.0 | 7.5 | 5.5 | 4.0 | 3.0 |
| 60 t class | 45 m | 7.0 | 7.0 | 7.0 | 6.0 | 4.5 | 3.5 | 2.5 |
| 100 t class | 31 m | 28.0 | 25.0 | 21.0 | 15.0 | 11.0 | 8.0 | 6.5 |
| 100 t class | 49 m | 11.5 | 11.0 | 10.0 | 8.5 | 7.5 | 6.5 | 5.5 |
| 200 t class | 41 m | 62.0 | 55.0 | 48.0 | 38.0 | 30.0 | 23.0 | 18.0 |
| 200 t class | 49 m | 39.0 | 39.0 | 36.0 | 29.0 | 25.0 | 21.0 | 18.0 |

<!-- p:p233 -->
The chart shows how strongly the boom length matters. At 10 m the 60 t class carries 14.0 t on its 31 m boom but only 7.0 t on its 45 m boom, and the 100 t class falls from 25.0 t to 11.0 t between its 31 and 49 m booms. A chart read at one long boom for every lift would understate the short lifts; one read at a short boom would overstate the high ones.

<!-- p:p132 -->
The handling safety gate is applied first. From P1, lifts L1 to L4 have lift paths south of the rack, inside the unit that is shut down. Lift L5, from P1 or from P2, must pass over the live pipe rack to reach E-307: it fails the gate from both positions. From P2, lifts L1 to L4 pass the gate. Table 4.8 gives the capacity check for the combinations that pass.

<!-- p:p133 -->
**Table 4.8 — Capacity check per position** (illustrative; each class with its own hook block and hook allowance: 60 t class 0.5 t and 1.8 m, 100 t class 0.7 t and 2.5 m, 200 t class 1.6 t and 3.0 m)

<!-- p:p134 -->
| Lift | Position | Radius / chart radius | Boom needed / read | Required capacity | Smallest class that fits | Chart capacity | Utilisation |
|---|---|---|---|---|---|---|---|
| L1 | P1 | 10 m / 10 m | 13.8 m / 31 m | 17.48 t | 100 t (60 t: 14.0 t against 17.25 t, too low) | 25.0 t | 61% |
| L2 | P1 | 9 m / 10 m | 10.7 m / 20 m | 2.53 t | 60 t | 14.0 t | 16% |
| L3 | P1 | 18 m / 20 m | 44.9 m / 45 m | 1.04 t | 60 t | 4.5 t | 20% |
| L4 | P1 | 22 m / 24 m | 28.4 m / 41 m | 10.12 t | 200 t (100 t: 8.0 t against 9.09 t, too low) | 23.0 t | 38% |
| L1 | P2 | 7 m / 8 m | 11.2 m / 20 m | 17.25 t | 60 t | 20.0 t | 75% |
| L2 | P2 | 7 m / 8 m | 9.1 m / 20 m | 2.53 t | 60 t | 20.0 t | 11% |
| L3 | P2 | 14 m / 16 m | 43.4 m / 45 m | 1.04 t | 60 t | 6.0 t | 15% |
| L4 | P2 | 26 m / 28 m | 31.6 m / 41 m | 10.12 t | 200 t (100 t: 5.5 t on its 49 m boom against 9.09 t, too low) | 18.0 t | 49% |
| L4 | P3 | 18 m / 20 m | 25.1 m / 31 m | 9.09 t | 100 t (60 t: 5.5 t against 8.86 t, too low) | 11.0 t | 72% |

<!-- p:p135 -->
From P1, a crane of the 100 t class covers L1 to L3 but not L4: the air cooler needs 9.09 t at a chart radius of 24 m on the 31 m boom, where the 100 t class offers 8.0 t. Even without its hook block (7.2 t × 1.15 = 8.28 t), L4 would not fit. From P1, one crane of the 200 t class covers all 4 lifts that pass the gate, its heavier block included (L4: 10.12 t against 23.0 t). From P2, a 60 t class crane covers the exchanger front on its shortest boom and the column on its 45 m boom, with L1 at 75%; L4 then needs either a 200 t class crane at P2 or a second crane of the 100 t class at P3.

<!-- p:p210 -->
For L4 at P1 with the 200 t class, and for comparison at P3 with the 100 t class, Eq. 4.5 and Eq. 4.6 and the utilisation give:

<!-- p:p211 -->
$$\text{P1, 200 t class: } 10.12\ \text{t} \le 23.0\ \text{t}; \quad u = 8.8\ \text{t} / 23.0\ \text{t} = 0.38; \quad \Delta W = 23.0\ \text{t} / 1.15 - 8.8\ \text{t} = 20.00\ \text{t} - 8.8\ \text{t} = 11.20\ \text{t}$$
$$\text{P3, 100 t class: } 9.09\ \text{t} \le 11.0\ \text{t}; \quad u = 7.9\ \text{t} / 11.0\ \text{t} = 0.72; \quad \Delta W = 11.0\ \text{t} / 1.15 - 7.9\ \text{t} = 9.57\ \text{t} - 7.9\ \text{t} = 1.67\ \text{t}$$

<!-- p:p212 -->
At P1, the estimate of the A-305 bundle can grow by more than 11 t before the 200 t class stops fitting, so the estimate no longer decides the crane. At P3, the reserve is 1.67 t, and the lift is rechecked when the vendor weight arrives.

<!-- p:p136 -->
### 4.4.3 Ground, Access and the Weighting of the Positions

<!-- p:p137 -->
The ground and access check of Step 6 is made for each candidate position before the positions are weighted. P1 stands on the main road, which is paved and built for heavy traffic, and the crane reaches it without leaving the road. The check therefore covers the outrigger positions. The underground services overlaid on the footprint show no line under the outrigger pads. The outrigger load is that of the worst lift of the set at the worst slewing angle, taken from the outrigger-load data of the 200 t class set-up; the example uses $F_o$ = 600 kN, about half the maximum support force of a crane of this class. The civil discipline gives $q_{allow}$ = 200 kN/m² for the road build-up. Both values are illustrative.

<!-- p:p213 -->
On the crane's own float, 0.6 m × 0.6 m with its area reduced by 20% for the rounded edges (0.288 m²), Eq. 4.7 gives a pressure more than 10 times the allowable value and the mat area needed, which a mat of 2.0 m × 2.0 m meets:

<!-- p:p214 -->
$$q = 600\ \text{kN} / 0.288\ \text{m}^2 = 2{,}083\ \text{kN/m}^2 > 200\ \text{kN/m}^2$$
$$A_{req} = 600\ \text{kN} / 200\ \text{kN/m}^2 = 3.0\ \text{m}^2$$
$$q = 600\ \text{kN} / (2.0\ \text{m} \times 2.0\ \text{m}) = 600\ \text{kN} / 4.0\ \text{m}^2 = 150\ \text{kN/m}^2 \le 200\ \text{kN/m}^2$$

<!-- p:p215 -->
The calculation sends the outrigger load, the mat size and the outrigger footprint to civil, which confirms the road build-up at those points.

<!-- p:p138 -->
P2 is reached from the south road across a culvert, and the overlay shows a buried firewater main close to the outrigger positions on its west side. Both are findings: the culvert must be checked for the axle loads of the crane in travel, and the firewater main protected or the pads moved. P3 lies on the west road itself, but a crane set up there blocks part of the road for the duration of the air cooler work. None of these findings rules a position out, because civil can resolve each of them. They are carried into the weighting as the ground and access criterion and the interference criterion.

<!-- p:p140 -->
The two work fronts run at the same time, so the choice is between three options. Option A is one 200 t class crane at P1 serving both fronts. Option B is a 100 t class crane at P1 for the exchanger front and the column, with a second 100 t class crane at P3 for the air cooler. Option C is a 60 t class crane at P2 and a 100 t class crane at P3. The panel scores the options independently on the scales of Table 4.5, with weights agreed for the project. Table 4.9 shows the result.

<!-- p:p141 -->
**Table 4.9 — Weighted comparison of positions** (scores 1 best to 5 worst; weights illustrative)

<!-- p:p142 -->
| Criterion | Weight | A: P1, one 200 t class crane | B: P1 and P3, two 100 t class cranes | C: P2 and P3, 60 t and 100 t class cranes |
|---|---|---|---|---|
| Coverage | 0.30 | 1: L1–L4 | 1: L1–L4, L4 from P3 | 1: L1–L4, L4 from P3 |
| Crane fleet | 0.25 | 3: one crane, its class set by the radius of L4, not by the loads | 5: two cranes on site | 5: two cranes on site |
| Ground and access | 0.20 | 1: paved main road; outrigger mats | 1: paved main road and west road | 4: culvert crossing on the access route; buried firewater main near the outriggers |
| Interference | 0.25 | 3: the main road is closed along the crane footprint and its exclusion zone; emergency access by the south road | 4: main road closed at P1 and west road partly blocked at P3 at the same time; the emergency alternative is narrowed | 3: west road partly blocked at P3; access by the main road |
| Weighted total | | 2.00 | 2.75 | 3.10 |

<!-- p:p143 -->
Option A ranks first, in line with the rule for parallel work (§4.3.8). Coverage does not separate the options; the second position of options B and C is counted under crane fleet. Against option B, the difference lies in the crane fleet (0.50) and in interference (0.25). Against option C, it lies in the crane fleet (0.50) and in ground and access (0.60). The outrigger base of a 200 t class crane, about 8.5 m × 9 m, closes a typical plant road. Interference still scores 3, because the south road keeps an alternative emergency access. The position summary records it: the main road is closed along the crane footprint and its exclusion zone; emergency access by the south road. The class question goes to layout (§4.4.4).

<!-- p:p144 -->
### 4.4.4 The Item That Moves and What the Calculation Hands On

<!-- p:p145 -->
Lift L5 has no acceptable position. E-307 stands north of the live pipe rack, 27 m from P1 and beyond the radii of the chart from P2. Every lift path to it crosses the rack. From P1, capacity is not the obstacle: at a chart radius of 28 m on the 41 m boom, the 200 t class offers 18.0 t against a required 16.22 t, a utilisation of 78% and a weight reserve of 1.55 t. The lift fails the handling safety gate all the same, because its load would pass over lines that stay in operation during the shutdown. L5 is flagged as a layout finding at the 60% model review: no position passes the gate in the current layout.

<!-- p:p146 -->
Three changes are considered. The first is to move E-307 south of the rack, next to E-301, 11 m from P1. The second is to add an auxiliary road and a staging area north of the rack. That would bring a second crane position into the shutdown and a road along the unit boundary. The third, to keep the layout and lift over the rack, is not an option, because it fails the handling safety gate. At the 60% review the piping of E-307 is still being routed, and its lines cross the rack in either location. The project selects the first change.

<!-- p:p147 -->
After the move, L5 is lifted from P1 at 11 m, read at 12 m on the 41 m boom, where the 200 t class crane offers 48.0 t against a required capacity of 16.22 t and a hook load of 14.1 t: a utilisation of 29%. The crane already selected for the set takes the lift; a 100 t class crane, at 21.0 t on its 31 m boom against 15.18 t, would also have taken it.

<!-- p:p149 -->
The final calculation is the one shown in §4.1. One position, P1, serves all 5 lifts with a crane of the 200 t class. No lift reaches Sutton's 80% trigger; the highest utilisation is that of L4, 38%. The A-305 weight remains an estimate, but with a weight reserve of 11.20 t it no longer decides the crane. What decides it is the radius of L4. At a radius of 20 m or less from P1, L4 would need 9.09 t against the 11.0 t of the 100 t class on its 31 m boom, a utilisation of 72%, and a 100 t class crane would serve the whole set, L1 and the relocated L5 included [CHECK: author (D32)].

<!-- p:p150 -->
The findings go to 4 disciplines. Layout moves E-307 south of the rack and receives the L4 finding: an A-305 lift point within 20 m of P1 would reduce the crane from the 200 t to the 100 t class at every shutdown. Civil confirms that the main road build-up at P1 carries the outrigger loads of the selected set-up on 2.0 m × 2.0 m mats. Piping keeps new lines out of the hook path of L4 and out of the pull space of E-301 and E-307. Operations and the shutdown planners receive the crane fleet, one crane for both work fronts, as an input to the shutdown handling procedure (Chapter 7).

<!-- p:p173 -->
Had the calculation been made only at the 90% review, E-307 could have been moved only at the cost of foundations, piping and cable routes. Without that change, every shutdown for the life of the plant would have had no acceptable lift for E-307: either a lift over a live pipe rack at 78% of the 200 t class chart, or a second staging area north of the rack.

<!-- p:p151 -->
## 4.5 Traps

<!-- p:p152 -->
- **The calculation called a lifting plan, or an unflagged lift treated as needing no plan.** A design check is taken on site as approval of an operation that nobody has planned; every lift is planned, flagged or not.
- **The crane sized lift by lift.** Parallel work is forgotten and a second crane arrives with nowhere to stand; or the large crane is assumed to do every light lift, and its chart is never read at their radii from its own position.
- **Ground and access ignored.** The crane fits the radius but cannot cross the culvert on its route, or its outriggers stand over a buried line.
- **Staging chosen first, handling safety checked afterwards.** The position is fixed before anyone sees that its lift paths cross live plant, often a pipe rack that stays live while the unit is shut down.
- **Hook load equal to part weight.** The rigging, the hook block, the lifting beam or the bundle extractor is left out. In §4.4 the hook block alone adds 0.5 to 1.6 t to every lift, more than the whole safety valve.
- **Geometry guessed.** The radius is read by eye from a plot plan, or the height is forgotten, and a light valve at the top of a column turns out to need a long boom and a larger crane.
- **Load charts read loosely.** The chart is interpolated, read at one boom length for every lift, read for full outriggers where they cannot be extended, or read without its basis and set-up recorded.
- **An estimated weight without its arithmetic, or near the limit and not flagged.** The vendor weight arrives later, and nobody rechecks the crane.
- **Staging deleted late, or the calculation made once.** A deleted staging area is the crane version of the permanent access removed late to reduce capital cost (Chapter 6; McLeod 2015, Ch. 21); a calculation issued in front-end engineering design (FEED) and never revised no longer matches the as-built plant.

<!-- p:p153 -->
## 4.6 Back to the Drawing Board

<!-- p:p154 -->
An oversized crane is a layout problem. When the calculation demands an extremely heavy crane because something obstructs the lift or sits in the wrong place, the layout changes while it still can. There are three ways: the item is moved closer to a crane position, the obstruction is removed or relocated, or a closer set-up area is added with its access route. Each finding states the crane that the current layout needs and the crane that the change would allow, so that the disciplines see what the change is worth. Items must be reachable in an efficient, economic way, not only accessible for maintenance.

<!-- p:p155 -->
The calculation also sends conditions to every discipline that shapes the space around the crane. Layout reserves the staging areas and keeps them free, and places items that need a crane within reach of them. Civil designs the roads, hardstanding and crossings for the axle and outrigger loads from the crane catalogue, and protects buried services along the routes. Piping keeps hook paths, boom arcs and pull spaces clear, and spaces racks so that booms can be raised and lowered. The electrical discipline keeps cable trays clear of crane positions and lift paths (Chapter 1, Rule 5), and overhead lines clear of boom arcs (§4.3.3).

<!-- p:p216 -->
**Roofs and shelters.** A shelter over equipment lifted by crane turns every lift into structural work unless it is designed for the lift. In one of my studies, every crane lift under a turbine shelter first needed roof spans, purlins and bracings removed, with a mobile elevating work platform (MEWP) and the crane itself [CHECK: author, project case (D31)]. The calculation therefore asks for a removable roof section above each crane lift line, sized for the part and its rigging, or for built-in lifting under the roof (Chapter 5).

<!-- p:p156 -->
Vendors mark the centre of gravity and the lifting points of the parts that cranes will lift. Gullo and Dixon's design checklist asks whether the design team identified all lifting and space restrictions and created requirements to reflect them (Gullo & Dixon 2021, App. A, item 4.133). The findings of the calculation are those requirements, raised and closed at the model reviews (Chapter 6).

<!-- p:p157 -->
The timing follows the layout. Setting equipment locations in the conceptual plot study needs construction input on erection sequences (Barker 2017, §3.2). Maintenance lifts need the same input at the same stage. The first crane positions and the heaviest lifts are known from the lifting matrix before the plot plan is fixed, and they are entered as early as the erection input is. A layout that has been agreed with construction but not with maintenance has been checked for one set of lifts, made once, and not for the lifts that recur for the life of the plant.

<!-- p:p158 -->
## 4.7 Checklist

<!-- p:p159 -->
**Checklist 4 — Preliminary lifting capacity calculation** (form; copy and fill in; Y yes, N no, NA not applicable)

<!-- p:p217 -->
| Project | | Unit or area | |
|---|---|---|---|
| Stage | ☐ 30% ☐ 60% ☐ 90% ☐ as-built ☐ operation | Revision | |
| Reviewer | | Date | |

<!-- p:p218 -->
| No. | Check (whole calculation) | Y | N | NA | Evidence or reference | Remark |
|---|---|---|---|---|---|---|
| C4.1 | First page states "not a lifting plan", that every lift is planned under the site regime, and the project's triggers for a complex or critical lift | | | | | |
| C4.2 | Lift list drawn from the lifting matrix: every class D and E line and every crane-supported device | | | | | |
| C4.3 | Crane positions, laydown zones and transport area fixed on the plot before the items | | | | | |
| C4.4 | Candidate positions drawn as footprints: outriggers, tail swing, rigging and counterweight space, access route | | | | | |
| C4.5 | No lift path over live process equipment or piping, racks that stay live at shutdown included | | | | | |
| C4.6 | All other handling safety criteria applied to every position and lift path; failures recorded with the reason | | | | | |
| C4.7 | Load chart basis stated: gross or net, set-up (counterweight, outrigger base, boom, jib), chart reference | | | | | |
| C4.8 | Route to each position checked for width, clear height, turning radius and crossings; axle loads sent to civil | | | | | |
| C4.9 | Underground services overlaid on every outrigger footprint; no plate over buried services; clear of manholes and trenches | | | | | |
| C4.10 | Outrigger load, mat size and bearing pressure (Eq. 4.7) confirmed by civil for each selected position | | | | | |
| C4.11 | Positions weighted; scores, weights and reasons recorded | | | | | |
| C4.12 | Parallel work considered; crane fleet recorded; the large crane's chart read at the radius of every lighter lift | | | | | |
| C4.13 | Crane set-up recorded in the position summary with the lifts it covers | | | | | |
| C4.14 | Oversized cranes and unreachable lifts raised as layout findings, with the crane needed now and the crane a change would allow | | | | | |
| C4.15 | Shutdown lifts passed to the shutdown handling procedure; routine lifts to the handling work instructions | | | | | |

<!-- p:p219 -->
| No. | Check (per lift; fill in the grid below) |
|---|---|
| C4.16 | Hook load built with Eq. 4.1: named part, rigging, hook block where the chart is gross, device |
| C4.17 | Weight source stated; an estimate shows its arithmetic |
| C4.18 | Centre of gravity known, or its marking requested from the vendor |
| C4.19 | Lift point, set-down point, hook height (Eq. 4.2) and highest obstruction taken from the model |
| C4.20 | Reinstatement lift recorded where it differs from the removal in load or path |
| C4.21 | Radius measured in the model; boom length read for this lift, angle and obstruction clearance recorded (Eq. 4.3, 4.4) |
| C4.22 | Required capacity with the project margin within the chart at the next radius outward, no interpolation (Eq. 4.5) |
| C4.23 | Utilisation and weight reserve (Eq. 4.6) recorded |
| C4.24 | Complex or critical lift flag set under the project's triggers |

<!-- p:p220 -->
| Lift / removable equipment part | C4.16 | C4.17 | C4.18 | C4.19 | C4.20 | C4.21 | C4.22 | C4.23 | C4.24 | Remark |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |
| | | | | | | | | | | |
| | | | | | | | | | | |

<!-- p:p221 -->
| Open items carried to the finding list | Owner | Due |
|---|---|---|
| | | |
| | | |

<!-- p:p222 -->
| Sign-off | Name and discipline | Signature | Date |
|---|---|---|---|
| Prepared (maintenance engineering) | | | |
| Checked | | | |
| Accepted (client maintenance engineering) | | | |
| Accepted (engineering, procurement and construction (EPC) contractor's maintenance engineering) | | | |

<!-- p:p160 -->
## 4.8 Takeaways

<!-- p:p161 -->
- **The preliminary lifting capacity calculation shows, for every crane lift, where the crane stands, what it lifts at what radius, and which crane is needed.** It is a plot sketch with a lift table and a position summary.
- **The preliminary lifting capacity calculation is not a lifting plan.** Every lift is planned on site by those responsible for the lifting; the calculation is a design document that flags the complex or critical lifts and makes their plans possible later.
- **The crane is sized by the layout.** Capacity falls with radius, so a light load at a long radius needs a large crane.
- **Handling safety decides where a crane may stand.** A position or a lift path that fails a safety criterion, such as a lift over live plant, is not a candidate, whatever else it offers.
- **The hook load is everything the crane carries.** Rigging, the hook block, lifting beams and crane-supported devices count, not only the part.
- **Load charts are read on the safe side, on a stated basis.** The chart is read for the actual set-up and the boom length of each lift, gross or net as its notes say, at the next radius outward, without interpolation.
- **The crane needs a route and ground as well as a position.** Axle loads in travel and outrigger loads in lifting come from the crane catalogue and are checked by civil.
- **The choice of crane position is judgement made measurable.** Candidate positions are scored on anchored scales by the members of a panel, weighted, and recorded with their reasons.
- **One larger crane can be better than two.** When two operations run in parallel, the larger crane serves both, where it can reach both sets of lifts.
- **An oversized crane is a layout problem.** The item is moved, the obstruction removed or a closer set-up area added, while the design can still change.

<!-- p:p162 -->
## References

<!-- p:p163 -->
Barker, G. B. (2017). *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*. Gulf Professional Publishing.
Dhillon, B. S. (1999). *Engineering Maintainability: How to Design for Reliability and Easy Maintenance*. Gulf Publishing.
Directive 2009/104/EC of the European Parliament and of the Council of 16 September 2009 concerning the minimum safety and health requirements for the use of work equipment by workers at work. Annex II, 3.2.1, 3.2.3, 3.2.5.
Gullo, L. J. and Dixon, J. (eds.) (2021). *Design for Maintainability*. Wiley.
Havtil (Norwegian Ocean Industry Authority). Activities Regulations §92 (last changed 1 January 2023); Technical and Operational Regulations §62 (last changed 1 January 2023); Facilities Regulations §13 with guideline (last changed 1 January 2011). havtil.no.
HSE (2014). *Safe use of lifting equipment. Lifting Operations and Lifting Equipment Regulations 1998. Approved Code of Practice and guidance*. L113, 2nd ed. (amended 2018). HSE Books. ISBN 978 0 7176 6586 0.
Kahneman, D. (2012). *Thinking, Fast and Slow*. Allen Lane/Penguin. Cited in McLeod (2015).
Liebherr (2022). Underground for safe crane jobs. *UpLoad* customer magazine 02/2022. liebherr.com.
Liebherr. Mobile crane catalogues (LTM range, among others): technical data, load charts and outrigger loads of all-terrain cranes. Manufacturer data, consulted December 2026.
Lifting Operations and Lifting Equipment Regulations 1998 (SI 1998/2307), reg. 8.
McLeod, R. W. (2015). *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*. Gulf Professional Publishing.
OSHA, 29 CFR 1910.180 (crawler, locomotive and truck cranes), (a)(26), (h)(1)(i); 29 CFR 1926.1401 (definitions); 29 CFR 1926.1432 (multiple-crane lifts).
Peinemann (n.d.-a). *Aerial bundle extractor* (brochure). peinemann.nl.
Raheja, D. and Gullo, L. J. (2012). *Design for Reliability*. Wiley. Cited in Gullo and Dixon (2021).
Stewart, M. and Lewis, O. T. (2012). *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*. Gulf Professional Publishing.
Sutton, I. (2017). *Plant Design and Operations* (2nd ed.). Gulf Professional Publishing.
Standards cited: API RP 686, *Recommended Practices for Machinery Installation and Installation Design*, 1st ed., 1996 (a later edition exists; check the clause in the current one). API Spec 2C, *Offshore Pedestal-Mounted Cranes*, 8th ed., 2020. ASME P30.1-2024, *Planning for Load Handling Activities*. BS 7121-1:2016, *Code of practice for safe use of cranes – General*. BS 7121-3:2017+A1:2019, *Code of practice for safe use of cranes – Mobile cranes*, Annex C. EN 13852-1:2025, *Cranes – Offshore cranes – Part 1: General-purpose offshore cranes*. EN 13852-3:2021, *Cranes – Offshore cranes – Part 3: Light offshore cranes*, 3.13. IOGP Report 376, *Lifting and hoisting recommended practice*, version 2.00. NORSOK R-002:2017+AC:2019, *Lifting equipment*. NORSOK R-003:2017+AC:2018, *Safe use of lifting equipment*. NORSOK R-005:2024, *Safe use of lifting and transport equipment in onshore petroleum plants*.

