# Ch. 3 — Research context

Research context gathered 2026-12-07 (deep-research workflow + targeted checks + the reference lists of Gullo & Dixon 2021 and Dhillon 1999). **Context for the author, not his claims.** Nothing here goes into `draft.md` without his agreement; standards are paraphrased, never copied.

**Evidence tags**
- **[V]** verified: confirmed by 3 independent checks against the primary source.
- **[S]** sourced: read on the cited page, not cross-checked. Treat as `[CHECK]` before citing.
- **[B]** cited in Gullo & Dixon or Dhillon's reference lists; not read by us. Edition status checked online only where noted.
- *(link)* = Claude's suggestion of where it fits, not a fact.

The content of the two local books is already mapped section by section in this chapter's `notes.md` ("Dhillon 1999" section) and in `references/README.md`; it is not repeated here.

## Regulator: routes, loading areas, access

- **[V]** Havtil guidance to Facilities Regs §13 (offshore) / TOR §11 (onshore): handling design should consider **loading and unloading areas, with provision for forklifts and trolleys**, and access to areas and work sites for operations and maintenance. The guideline wants work sites designed so they can be serviced and maintained "without the use of temporary equipment such as scaffolding, ladders, etc." (verbatim core only; havtil.no §13 guideline, checked 2026-12-07; the §11 TOR wording not rechecked).
- **[S]** The §13 guidance also points to **NORSOK S-002** (Ch. 6.1–6.3 and 8.1, as cited on the page for the then-current edition), **NORSOK C-002** (Ch. 5 and 6) and **NORSOK C-001** for transport and access routes, and NORSOK S-001 for escape routes. Clause numbers refer to older editions; recheck against S-002:2025.
- **[S]** TOR §11: routes between levels used daily should normally have a stairway or ramp. *(link: transfer points between levels are a separate provision from personnel routes.)*

## Outside description of the transport leg

- **[V, medium]** ABS *Manual Materials Handling and Safe Lifting* (c. 2015): the design-stage materials handling study covers the **transport method within the installation and off it**, for all lifting, carrying and transport in operations and maintenance, in all modes of operation. Where no study was done at design, the same factors apply when planning tasks on the existing installation. *(link: supports "lifting off the foundation is only half the job".)*

## Laydown areas

- **[S]** HSE HSG221 (2007): written lift procedures must cover the **strength and space of laydown areas** and clearances. *(link: Trap "transfer points without deck capacity or clear space".)*

## Material handling plan (NORSOK R-003 / R-005)

- **[S]** **NORSOK R-005:2024** (safe use of lifting and transport equipment at **onshore** petroleum facilities) is the first significant revision since 2007/2008, in Norwegian and English, harmonised with R-003 where relevant. Standards Norway notes the **Annex B** changes as the main ones; their content was not found. Excludes personnel lifts, fall protection and manual lifting without equipment. — standard.no/en/news/norsok-r-005-now-available-in-english
- NORSOK R-003 (offshore, safe use; defines the material handling plan): current edition and wording **not verified** this round.

## Nearest equivalent in the maintainability literature

- **[B]** Blanchard, B.S., *Logistics Engineering and Management*, 6th ed., Pearson, 2004 (G&D Ch. 3–6, 16): packaging, handling, storage and transportation (PHS&T) as an ILS element. G&D Ch. 16.2.6 (local) already covers PHS&T; see `references/README.md`.

## Turnaround logistics

- **[S]** Lenahan, T., *Turnaround, Shutdown and Outage Management: Effective Planning and Step-by-Step Execution of Planned Maintenance Operations*, 1st ed., Butterworth-Heinemann (Elsevier), 2005, ISBN 978-0-7506-6787-6. Has a "Site logistics" chapter and a logistics case study (Case Study 5). The publisher's description does not mention lifting. Relevance: the turnaround is where laydown and routes are used.


## Author's practice: mh_navis (side reference, added 2026-12-07)

Source: the author's own tool for mechanical handling studies, `/home/zrb/Projects/mh_navis/` (Navisworks plugin + web database). Main files: `docs/domain/mechanical-handling.md` (domain note, generalised from a typical client FPSO Mechanical Handling Philosophy), `project_spec.md`, `docs/help/page-help-texts.md`, migrations in `app/sql/`. This shows **how he works in practice**; it is not a citation. Client names, client standards, users and project codes in that repo stay out of the book. Figures marked *client-typical* change per client and are not the author's rules until he says so.

- **Transport classes**, fixed list:
  - 0: Maintenance in place
  - 1: Manual transfer
  - 2: Manual transport device
  - 3: Forklift, towed trolley
  - 4: Crane lift in the laydown area
  - 5: Helicopter
- **Transportation matrix**: same principle as the lifting matrix, for the horizontal move (by hand, hand trolley, platform/pallet truck, powered trolley). Note: the book's brief says the transportation philosophy is "a philosophy, not a matrix"; his tool has a class per study. *(To reconcile with the author: a class per item inside a philosophy?)*
- **Objects he models:** handling way (main or local route; width × height, floor type, ramps, SWL, areas connected), **laydown area** (main, catering, fore, flare tip, below each hatch; footprint, allowable load, crane reach), **hatch** (dimensions, clearance, SWL, hinged/removable, lifting means above), transport device (type, capacity, manual/powered).
- **Handling sequence** per item: dismantle → lift → transport → laydown → off board, each step with a device, from/to.
- **Zones** in the tool: handling, crane staging and laydown (landing) zones, shared by many studies; **no crane staging zone offshore**. Each study stores up to two laydown coordinates (grid style, e.g. "AA503").
- **Deliverables:** handling layout (maintenance areas, laydown areas, handling ways with dimensions and SWL); hatches with dimensions and SWL; off-board transfer (crane reach, supply boat side) and the list of items too heavy or too large, which must be dismantled.

## Clear heights for transport routes: Sutton 2017 (added 2026-12-07)

- **[V, local]** Sutton, 2nd ed., 2017, Ch. 2 "Siting and Layout", §"Piping": minimum elevation of the bottom of overhead piping above grade (to be supplemented by site-specific analysis): 6.0 m over railways and main roads; **4.0 m for crane access**; 4.0 m for truck access; **2.7 m for fork-lift truck access**; 2.1 m over walkways and platforms. Compare Barker 2017 Ch. 3 §3.7 road headroom (main roads 6700 mm, secondary 4300 mm, minor access 3400 mm). *(link: the route check in the transportation philosophy needs the clear height of each leg for its transport method.)*


## Author's practice: firm study documents (settled 2026-12-07)

Source: the author's practice documents (APD), project deliverables written by him and his colleagues at his firm. They are "not perfect" (author, 2026-12-07). They went through A+B → C → D extraction; the scratch copies are not tracked. Client, firm, site and project names and codes are removed. **Every number is a project value; the author must confirm it before it becomes his rule.** The manual handling threshold is W1 below 25 kg (author: "it's an old tree, threshold was still higher. 25Kg is the correct").
Locator keys: DT decision tree annex; REV review annex; LAY layout annex; CP change proposal; OBS observations report; MR maintainability report; MHS-PDF handling study r2; MHS-R0 handling study r0; MHS-AD handling study r2 (author's draft). Item IDs are the settled unit IDs.

### U1: decision tree, review and layout annexes, observations report, change proposal: Findings and lessons

- [U1-058] (ch: 1,3) (loc: REV M04.2, M22, V04) Cable trays and their support columns obstruct forklift and valve access. — use: Ch. 1 / Ch. 3; matches the cable-tray point already in Ch. 1. — review: A+B
- [U1-059] (ch: 1,3) (loc: DT p. 2; REV M17) Laydown zone: obstruction-free route from the item, laydown under sky (crane reachable), and outside the containment (from M17). — use: Ch. 3 laydown rules. — review: B only, confirmed
- [U1-060] (ch: 1,3,4) (loc: DT p. 2, 4; CP p. 19, p. 21; REV V07) Under-sky point: its absence on a platform or lower level leaves lifting unresolved (CP p. 21, V07); creating one (pulling the item out under sky) turns F into B (CP p. 19). — use: Ch. 1 / Ch. 3 rule: every level and area needs an under-sky point reachable from each item; Ch. 4 crane access. — review: A+B
- [U1-068] (ch: 3,5,7) (loc: OBS p. 1, §1.1) Lifting tools overused where safer ground transport was viable (a construction habit); ad-hoc devices, notably scaffolding used as makeshift lifting rigs. — use: Ch. 3 prefer ground transport; Ch. 5 "scaffold is not a lifting structure"; Ch. 7 shutdown supervision. — review: A+B

### U1: decision tree, review and layout annexes, observations report, change proposal: Gaps or weaknesses noticed

- [U1-089] (ch: 3,6) (loc: DT p. 2, R10) "Laydown zone USKY?" N → EVALUATE without a penalty or an onward transport question, while Y → CRANE collects crane penalties. — use: define what happens to a laydown zone that is not crane-reachable. — review: added by D

### U1: decision tree, review and layout annexes, observations report, change proposal: Item-type practice

- [U1-039] (ch: 3,8) (loc: REV M04.2, M14) Removal sequence and forklift limits: pump B removable only after its motor; motor needs at least a 3.5 t forklift, and under the stack structure the forklift height is limited to 3000 mm. Project values. — use: Ch. 8 / Ch. 3 checks: motor-before-pump sequence; forklift capacity vs clearance under structures. — review: A+B
- [U1-040] (ch: 3,8) (loc: REV M15) Skid that cannot be approached from the paved road because piping blocks the way. — use: Ch. 3 rule: every skid needs a clear approach from a paved road. — review: A+B
- [U1-041] (ch: 1,3,8) (loc: CP p. 10-12; REV M07) Firewater pump under a shed: forklift blocked by a brace and the driver position; shed roof not designed to open, so it must be dismantled to lift pump and motor. Proposal: remove the containment curb (or make that section a removable beam) so a forklift can enter; add a flanged joint so a long spool can be removed and the pump reached without removing the motor. — use: Ch. 8 worked example; Ch. 3 forklift entry over curbs; Ch. 1 loopback: break flanges and removable curb sections at design stage. — review: A+B
- [U1-047] (ch: 3,8) (loc: CP p. 18-19; REV M13) Blowers in a bunded area behind stairs and handrails. Proposal: ramp on the stairs and removable handrails so the blowers are pulled out under sky and taken away whole or in parts; containment no worse than now; stated result F → B. — use: Ch. 3 low-cost access fix; Ch. 8 worked example. — review: A+B
- [U1-055] (ch: 3,8) (loc: REV M29, M30) Compact generator package: apart from filter changes all maintenance D to impossible. Bagging machines: parts and spares cannot be transported to level 1. — use: Ch. 8 vendor packages need a maintainability review at bid stage; Ch. 3 vertical spares route. — review: A+B

### U1: decision tree, review and layout annexes, observations report, change proposal: Methods and logic

- [U1-007] (ch: 2,3,5,8) (loc: DT p. 2, R3-R5) OTG first steps: designed for lifting? → built-in monorail or davit; if not designed for lifting → mobile davit / forklift / pallet truck access. Not accessible for mobile aids → marker 1 → is removal of the obstruction designed? This routing is logical (no access because something is in the way), not reversed. — use: Ch. 5 order of preference among aids; Ch. 3 ground-transport access check. — review: A+B, corrected by D (B-087 "reversed" rejected)
- [U1-009] (ch: 3,8) (loc: DT p. 2, R8-R10) Route to laydown, scored separately from the lift: obstruction-free route to the laydown zone (else marker 2, then is obstruction removal designed? else marker 3 → evaluate both branch); laydown zone under sky → CRANE, not under sky → EVALUATE. — use: Ch. 3 transport philosophy: route to laydown and laydown position are separate checks. — review: A+B
- [U1-013] (ch: 3,4,8) (loc: DT p. 2, R30-R39) LxC stage 2 (bring it to grade): already on ground → EVALUATE; built-in lifting to OTG → EVALUATE; under-sky laydown → CRANE; obstruction-free route to OTG → safe hoisting (else 11, unsafe; else 12); no free route → dismantle structure (impossible → F; not designed → 9; not bolted → 8; needs crane → 17 → CRANE). — use: Ch. 3 / Ch. 4 two-phase view for elevated items: free it, then lower it to grade or to an under-sky point. — review: A+B

### U1: decision tree, review and layout annexes, observations report, change proposal: Terms

- [U1-074] (ch: 2,3,4) (loc: DT p. 2, 4) USKY = under sky: open above, crane reachable. Branch label only; not defined in the DT (defined in the maintainability report, outside this unit). — use: glossary candidate if the author confirms. — review: A+B
- [U1-075] (ch: 2,3,4) (loc: DT p. 2) OTG = on the ground (grade), reachable by forklift, pallet truck or other wheeled device; "solution to OTG" = getting the item down to grade. Not defined in the DT (defined in the maintainability report). — use: glossary candidate. — review: A+B
- [U1-076] (ch: 2,3,4) (loc: DT p. 2, 4) LxC = elevated enclosed position (an elevated level with structure above). Not defined in the DT; the maintainability report gives "Elevated Enclosed [LxC]" but not what the letters stand for ("level x, covered" is a guess). — use: ask the author for the expansion. — review: A+B

### U2: maintainability report (site survey of a built plant): Findings and lessons

- [U2-079] (ch: 1,3) (loc: MR p. 19, 25, 26, 36) Route blockers: containment kerbs, a single wall opening blocked by equipment, forklift height limits, sheds not designed to be dismantled, a building floor with no access from above or below. — use: Ch. 3 transport-route checklist. — review: A+B (locators merged by D)

### U2: maintainability report (site survey of a built plant): Item-type practice

- [U2-040] (ch: 3,8) (loc: MR p. 19) Electric fire pumps under a shed: shed not designed to be dismantled, a containment kerb (threshold) blocks wheeled access, and one pump's piping blocks free access. Grade F+. — use: Ch. 3 example: kerbs, bunds and sheds as route blockers. — review: B only, confirmed
- [U2-041] (ch: 3,8) (loc: MR p. 26) Scrubber circulation pump with a redundant pair: only a small forklift fits (height limit 3,000 mm, project value; author to confirm before use as his rule), so the pump can come out only after the motor. Grade B. — use: Ch. 3 headroom check on the transport route. — review: B only, confirmed (item kind from A)
- [U2-048] (ch: 3,4,8) (loc: MR p. 20) Diesel fire pump in a building, designed to be lifted through a removable roof portion: the lifting point is far from the crane position, so an unnecessarily large crane is needed; giving it forklift access like the electric fire pumps would remove the crane. Grade B. — use: Ch. 4: radius drives crane size in the preliminary lifting capacity calculation; Ch. 3: prefer ground transport. — review: A+B
- [U2-053] (ch: 3,8) (loc: MR p. 25) Blowers in a water-treatment building (same TM as U2-050): the only entry/exit in the containment wall is blocked by other equipment, so maintenance is impossible. Grade F+. — use: Ch. 3 route example: a single route blocked by equipment placed later. — review: A+B
- [U2-060] (ch: 3,5,8) (loc: MR p. 34) Bagging machines on an elevated platform: parts and spares must reach the platform easily; found only stair access and no built-in lifting device. Grade B. — use: Ch. 3 vertical material route to platforms (man access is not material access); Ch. 5 built-in hoist. Bulk-solids item, use generalised (U2-112). — review: A+B
- [U2-070] (ch: 3,4,5) (loc: MR p. 37) Platform area with a single crane-reachable point, unmarked, whose railing must be removed first: maintainability judged good but debatable because the markings are missing. — use: Ch. 3 / Ch. 4: mark crane access points and removable railing sections as design items. — review: A+B

### U2: maintainability report (site survey of a built plant): Methods and logic

- [U2-005] (ch: 1,3,4) (loc: MR p. 4, §1.3) Where LTS starts: when the item is free to be moved and is either under sky (reachable by crane), on the ground (reachable by forklift or another wheeled device) or already on the device that will carry it. This holds even when the same device does disassembly and transport. — use: hand-off between dismantling and handling; Ch. 3 start of a transport route, Ch. 4 where the crane takes over; links the position classes USKY / OTG / on-device. — review: A+B
- [U2-015] (ch: 1,3,5) (loc: MR p. 6, §1.4.2) Lifting-risk list for Elevated Enclosed items [LxC]: (1) built-in lifting, then to a USKY point: low to moderate; (2) safe single hoisting on the structure, then USKY: low to moderate; (3) unsafe double hoisting or hoisting at an angle, then USKY: moderate to high. An LxC item always has a two-stage route: a local lift out of the enclosure, then a move to a USKY point for the crane. — use: Ch. 3 two-stage route (local lift, then transfer to a crane point); Ch. 5 monorail / hoist requirement for elevated enclosed items. — review: A+B
- [U2-024] (ch: 2,3,5) (loc: MR p. 9, §1.6) Assumption 2: the handling fleet is declared before scoring: 2.5 t forklift, 2.5 t transpallet (pallet truck), 2.5 t mobile davit, 5 t articulated mobile crane. Capacities are project values; author to confirm before use as his rule. — use: method step "state the assumed device fleet before you score" (Ch. 2, Ch. 3); Ch. 5 list of standard aids. See U2-110 (fleet incomplete). — review: A+B

### U2: maintainability report (site survey of a built plant): Terms

- [U2-085] (ch: 1,2,3,4) (loc: MR p. 4–5) OTG = On The Ground: item reachable by forklift or another wheeled device. Defined. — use: glossary; lifting-matrix position class. — review: A+B
- [U2-086] (ch: 1,2,3,4) (loc: MR p. 4, 6, 44) USKY = Under Sky: item reachable by crane from above; the text also says "open sky position". Defined. — use: glossary; position class. — review: A+B
- [U2-087] (ch: 1,2,3,5) (loc: MR p. 6, 27, 32) LxC = Elevated Enclosed: an elevated item (on a structure, a base or in a containment) not reachable by crane or ground device; needs a local lift, then transfer to a USKY point. The letters are not expanded beyond "Elevated Enclosed". — use: glossary; ask the author what "LxC" stands for. — review: A+B

### U3: mechanical handling study r2: Findings and lessons

- [U3-063] (ch: 1, 3, 6) (loc: MHS-PDF p. 14) Only one side of the package could take a crane: pavement capacity ruled out three sides and a tall structure the fourth. — use: Ch. 3 / Ch. 6 finding: a rated crane pad must be planned at layout stage, or the crane options shrink to one; Ch. 1 loopback. — review: A+B
- [U3-068] (ch: 3, 6) (loc: MHS-PDF pp. 66–67, 72–73) Forklift travel paths, including a defined entrance under a platform, are part of the handling method for low items. — use: Ch. 3: routes and under-platform clearances for wheeled equipment; Ch. 6 review item. — review: A+B

### U3: mechanical handling study r2: Gaps or weaknesses noticed

- [U3-088] (ch: 3, 4) (loc: MHS-PDF pp. 14–16) No ground-bearing values, outrigger loads, laydown dimensions or laydown load capacity are given. Pavement capacity is a reason in the text but is never quantified. — use: Ch. 3 / Ch. 4 checklist must ask for these. — review: A only, confirmed

### U3: mechanical handling study r2: Item-type practice

- [U3-048] (ch: 8, 3) (loc: MHS-PDF pp. 28–29) Rotor care and transport. Remove the upper journal-bearing halves and the thrust bearing; protect the lower halves. Set the rotor on supports with protected, greased contact areas (grease compatible with the lube oil). For workshop transport: put it in its container in the temporary storage area, fix it, close the container and purge it with inert gas per the container procedure, then lift the container by its own lugs onto a transport vehicle of stated capacity (60 t; project value). — use: Ch. 8 rotor handling and preservation checklist; Ch. 3 transport of sensitive parts. — review: A+B
- [U3-055] (ch: 8, 3) (loc: MHS-PDF pp. 66–69) Condensate extraction pumps (~2.52 t per pump-motor block; project value). Equipment: 3.5 t forklift, jib 3 t at 1.5 m, 3.5 t spreader, four 1.5 t × 2 m nylon slings. The forklift follows a defined path. Remove spools by hand and the condensate pipes by forklift; blind with the old gaskets; sling at the baseplate lugs; remove the 8 anchor bolts; carry the block to the workshop. — use: Ch. 8 pump entry; Ch. 3 forklift route as part of the handling route. — review: A+B
- [U3-056] (ch: 8, 3) (loc: MHS-PDF pp. 70–77) Lube oil console items. The main and standby pumps and motors are reached along a forklift path. For the emergency pump and motor, the forklift drives under the platform through a defined entrance. Steps: drain, loosen flanges, take pipes off one at a time on slings (one pipe on four slings to the jib hook, balanced), blind, remove coupling guard and coupling, loosen the anchors, lift items one by one. Filter elements: drain, unbolt the cover, lift the element with the forklift jib. Reassembly: align pump and motor before the final anchor torque; keep each pipe hung while bolting the flange. — use: Ch. 8 console/package entry; Ch. 3 under-platform access route. — review: A+B

### U3: mechanical handling study r2: Methods and logic

- [U3-007] (ch: 3, 4) (loc: MHS-PDF pp. 14–16) Areas come first. Before any item is analysed, three areas are identified on the plant layout and shown on figures: (1) crane positioning area, (2) storage areas, (3) transportation area. — use: Ch. 3 step 1 ("define crane pad, laydown and pick-up point, then route each item"); Ch. 4 input. — review: A+B
- [U3-008] (ch: 3, 4, 6) (loc: MHS-PDF p. 14) Criteria used to pick the crane pad. Avoid the side with a tall structure (~19.5 m high with a tank on top), which would add complexity and probably need dismantling. Prefer a position that lets the operator make "continuous and circular movements" to the storage and transport areas. Reject sides where pavement capacity is insufficient (three of four sides here). — use: Ch. 4 crane-pad checklist (obstructions in the slew path, slewing to laydown and road, pavement bearing); Ch. 6 model review question "is there a rated crane pad with slewing access to laydown and road?" — review: A+B
- [U3-009] (ch: 3) (loc: MHS-PDF pp. 15–16) Laydown is split by handling mode into two storage areas. A **platform storage area** takes items that can be lifted and carried by hand; it was chosen because it is free of piping and easy to reach. A **ground-level storage area** takes crane-lifted items; it lies between the road and the heavy-paved crane area and was chosen because the crane stands next to it, no motorised vehicles pass through it, and it is free of piping and cables. — use: Ch. 3 laydown rule and criteria list for a laydown area. — review: A+B
- [U3-010] (ch: 3) (loc: MHS-PDF pp. 18–19, 23, 25, 43) Removed parts go by two routes. Light pipes, guards and covers are carried by hand to the platform storage area. Heavy pipes, valves and equipment are craned to ground storage or straight onto the transport vehicle. — use: Ch. 3: classify every removed part by route (manual/platform, crane/grade, truck). — review: B only, confirmed
- [U3-012] (ch: 5, 3) (loc: MHS-PDF pp. 8, 66, 71, 92) Forklift with jib crane, used where a mobile crane cannot reach (under platforms, inside the console). Its capacity is set by the distance from the mast ("tower") and the item weight plus the jib's own weight. Examples: jib 3 t at 1.5 m on a 3.5 t forklift for a 2.52 t pump-motor block; jib 1.1 t at 2 m for the console items. Project values; author to confirm before use as his rule. — use: Ch. 5 "other aids" entry with its sizing logic (capacity at a stated outreach); Ch. 3 wheeled-equipment routes. — review: corrected by D (A lacked the 1.1 t / 2 m rating)

### U3: mechanical handling study r2: Terms

- [U3-075] (ch: 3, 4) (loc: MHS-PDF pp. 14–16) Area vocabulary. "Crane positioning area": the heavy-paved area where the mobile crane stands. "Platform storage area": manually handled items. "Ground-level storage area": crane-lifted items at grade. "Transportation area": "a space where a means of transport can be parked to receive the item for transportation to the workshop". — use: Ch. 3 / Ch. 4 vocabulary; map to MEMORY laydown terms before adoption. — review: A+B

### U4: mechanical handling study r0: Findings and lessons

- [U4-056] (ch: 3, 1) (loc: MHS-R0 §5.8.3, §5.9.2) Forklift paths and standing positions are drawn per item, including a path under the platform through a named entrance. — use: Ch. 3: forklift routes as a reviewed deliverable; headroom and clear entrances under structures as design criteria. — review: A+B

### U4: mechanical handling study r0: Gaps or weaknesses noticed

- [U4-080] (ch: 3) (loc: MHS-R0 §4.2) The storage-area paragraph is cut off mid-sentence ("ensured that items were stored and handled in"); no capacity check of the storage areas is stated (footprint, ground bearing for the heavy items). — use: Ch. 3 trap: laydown areas need footprint and bearing checks, not only a location. — review: B only, confirmed

### U4: mechanical handling study r0: Item-type practice

- [U4-040] (ch: 8, 3, 7) (loc: MHS-R0 §5.2.6 Rotor transportation) Rotor transport: rotor into its transport container prepared in the temporary storage area; fix on the supports and untie; protect and grease contact areas with grease compatible with the lube oil; close and purge with inert gas per container procedure; lift the container by its own lugs onto a transport vehicle of stated capacity (60 t, project value). — use: Ch. 8 rotor transport checklist; Ch. 3 transport of sensitive items; Ch. 7 task list. — review: A+B
- [U4-047] (ch: 8, 3, 1) (loc: MHS-R0 §5.8 Condensate extraction pumps) Pump and motor on a common baseplate (~2.5 t) moved whole to the workshop, no on-site disassembly: spools carried manually to storage, condensate pipes taken by forklift; blinds and plugs; forklift follows a defined path to a defined standing position (figures); jib with 3.5 t spreader, four nylon slings to baseplate lugs; eight anchor bolts. — use: Ch. 8 pump entry (whole-unit removal by forklift + jib); Ch. 3 forklift route in the transport philosophy; Ch. 1 loopback: baseplate lugs and forklift access path. — review: A+B
- [U4-048] (ch: 8, 3) (loc: MHS-R0 §5.9 Lube oil console) Lube oil console (~38 t, not lifted whole): main and standby pump-motor sets removed by forklift jib (2 m outreach) along a defined path, pipes tied one at a time with nylon slings; the emergency set needs the forklift to drive under the platform through a defined entrance, its T-pipe carried by hand and the second pipe hung on four slings from the jib, balanced; filter element: drain, unbolt cover, hook element with the forklift jib. Project values; author to confirm before use as his rule. — use: Ch. 8 console/package entry; Ch. 3 forklift access under structures (headroom, entrance) as a design requirement. — review: corrected by D (the four-sling step applies to one emergency-set pipe, not to all pipes)

### U4: mechanical handling study r0: Methods and logic

- [U4-005] (ch: 3, 4) (loc: MHS-R0 §4 Crane Positioning, Storage and Transportation Areas, TOC p. 14) Method order: before any item analysis, first fix (1) crane positioning area(s), (2) storage areas, (3) transportation area on the plant layout; the study calls this "of primary importance". — use: Ch. 3 / Ch. 4 first method step ("fix the areas, then do the items"); checklist item. — review: A+B
- [U4-006] (ch: 4, 3, 1) (loc: MHS-R0 §4.1 Crane positioning areas, TOC p. 14) Crane position criteria in the worked case: (a) avoid the side with a tall structure (19.5 m with a tank on top, project value) that would add complexity and probably need dismantling; (b) choose the position that lets the operator make continuous slewing movements to storage and transport areas; (c) the other three sides were excluded for pavement capacity. — use: Ch. 4 checklist "crane position selection" (obstructions and their height, slew path to laydown and truck, ground/pavement bearing); Ch. 1 loopback: pavement designed for outrigger loads at the chosen pad. — review: corrected by D (A gave ~20 m; source says 19.5 m)
- [U4-007] (ch: 3, 1, 6) (loc: MHS-R0 §4.2 Storage areas, TOC p. 15) Two segregated storage areas by handling mode: a platform-level area for items lifted and carried manually (chosen because free of piping and easily accessible) and a ground-level area for crane-lifted items (chosen because next to the crane, no motorised traffic through it, free of piping and cables). — use: Ch. 3 laydown selection criteria and split-laydown worked example (manual vs crane items, platform vs grade); Ch. 1 / Ch. 6 loopback: reserve these zones in the layout at the 30/60 % model reviews. — review: A+B
- [U4-008] (ch: 3) (loc: MHS-R0 §4.3 Transportation area, TOC p. 16) "Transportation area": the place where a means of transport parks to receive the item for the workshop; here the street next to the ground-level storage area. — use: Ch. 3 three-zone model (crane area, storage area, transportation area) and route from item to workshop. — review: A+B
- [U4-010] (ch: 5, 3) (loc: MHS-R0 §3; §5.8.2; §5.9.2; §8 table 3) Forklift with jib attachment as a lifting means "from above": capacity defined by distance of the load from the mast ("tower"), item weight and the jib's own weight. Worked values (project values; author to confirm before use as his rule): 3.5 t forklift; jib 3 t at 1.5 m from the mast for the 2.52 t pump/motor block, with a 3.5 t spreader; jib 1.1 t at 2 m outreach for console pumps and motors up to ~1 t. — use: Ch. 5 device entry (forklift + jib, capacity always stated at an outreach); Ch. 3 where a forklift path is the transport route. — review: A+B (A's values verified; B gave only the rule and the 2 m outreach)

### U4: mechanical handling study r0: Terms

- [U4-062] (ch: 3) (loc: MHS-R0 §4, §4.2, §4.3, §5.2.6) "Crane positioning area", "storage area" (split into "platform storage area" and "ground level storage area"), "temporary storage area" (used for the rotor container), "transportation area" (where the means of transport parks). Defined in the text, except "temporary storage area". — use: Ch. 3 glossary candidates (check against MEMORY.md terms such as laydown). — review: A+B
- [U4-064] (ch: 3, 7) (loc: MHS-R0 §4.1, §5.x) "Mean of transport" (sic): the vehicle that takes the item to the workshop; written correctly as "means of transport" once in §4.3. — use: book uses "means of transport" or "transport vehicle". — review: A+B

### U5: mechanical handling study r2, author's draft: Findings and lessons

- [U5-072] (ch: 1,3) (loc: MHS-AD §5.2.3, §5.3.8, §5.3.17) Valves and parts under a superstructure cannot be lifted out directly: they need hoists above, a trolley on the platform and a laydown zone in crane reach. That laydown zone is the hand-over point between in-structure handling and the crane. Items in open air are a single crane lift. — use: Ch. 1 "under-sky access" lesson; Ch. 3 hand-over principle. — review: A+B (merged)
- [U5-073] (ch: 3,5) (loc: MHS-AD §5.2.3, §5.3.8) The trolley must first be craned onto the platform. The source does not state a platform load or landing-area check; that check is the worker's inference. — use: Ch. 3 / Ch. 5 checklist item to add in the book: platform rated for trolley plus load, with a landing area for the trolley. — review: corrected by D (load check marked as inference, not source)
- [U5-074] (ch: 3) (loc: MHS-AD §5.3.17, Figure 5-16 and Conclusions) Every transport path ends at the nearest "under sky" (open-sky) position, where a crane can pick the load; the transit way must suit both manual and motorised devices. — use: Ch. 3 definition of the transfer end point (MEMORY.md term "under sky"). — review: A+B

### U5: mechanical handling study r2, author's draft: Gaps or weaknesses noticed

- [U5-103] (ch: 3,5) (loc: MHS-AD §4, §4.1) Editorial: the selection-considerations list has no lead-in sentence; §4.1 lists jacks under "lifting from above". — use: editorial; the book's versions must be complete. — review: A+B
- [U5-105] (ch: 3,4) (loc: MHS-AD §5.1.1, §5.2.1, §5.3.4, §5.3.7, §5.3.8, §5.3.14) Units mixed: "3mt truck", "3.5t truck", "3,5t trolley", "1.5mt chain hoists", "20t+", "40t+". — use: house-style point; state units consistently. — review: A only, confirmed

### U5: mechanical handling study r2, author's draft: Item-type practice

- [U5-044] (ch: 8,3,5) (loc: MHS-AD §5.2.1, TOC p. 33) Feed gas compressor in a building (sheet says "turbocompressor"; the steps name a motor and a motor monorail; the reference list names a gas-turbine-driven compressor: driver to confirm): overhead crane for the whole building (1); dedicated monorails with their own laydown areas for coupling, compressor and motor (2, 3, 4); a three-level platform for people. Steps: lift spools and elbows with the overhead crane; take the coupling out with its monorail to its laydown area, then by transpallet / forklift to the lifting area; lift the compressor with its monorail; disconnect and lift the motor if needed with its monorail, then transpallet / forklift; at the lifting area a 20 t crane and a 3.5 t trolley take parts to the workshop. Compressor 14 t; C/3; 40 000 running hours. All values project values. — use: Ch. 8 compressor worked example; Ch. 3 transfer chain (overhead crane → monorail → laydown → forklift → outdoor crane); Ch. 5 fixed devices. — review: corrected by D (driver ambiguous in source; both detail sets merged)
- [U5-050] (ch: 8,3) (loc: MHS-AD §5.2.3, TOC p. 53) Actuated valves (motor-operated, temperature control and shutdown valves; > 250 kg) on a two-level platform: valves in open air lifted straight off by a crane of 40 t minimum from either side; valves under the upper platform taken down with hoists fixed above, carried on a trolley (itself first craned onto the platform) to a laydown zone at the platform end in crane reach. C/4; MOV 3 years, SDV 2 years. All values project values. — use: Ch. 8 valves; Ch. 3 platform-level transfer to a crane pick-up point. — review: corrected by D (valve types per source; class C/4)

### U5: mechanical handling study r2, author's draft: Methods and logic

- [U5-010] (ch: 2,3) (loc: MHS-AD §5 intro, TOC p. 24–27) Transfer class scale: 1 = manual transfer; 2 = transpallet / forklift movement; 3 = crane lifting movement; 4 = transpallet / forklift and crane lifting movement. Lifting and moving are rated separately. — use: Ch. 3 transport axis; with U5-009 a two-axis notation (e.g. "C/2" = fixed lift, then forklift); supports "every removal is two jobs: lift and move". — review: A+B
- [U5-011] (ch: 2,3,8) (loc: MHS-AD §5.1.1 to §5.6.3, TOC p. 28–220) Class pairs as assigned in the item sheets: D/3 for most vessels, drums, columns with crane-lifted valves, air coolers, fired heaters, ground-level shell-and-tube exchangers, flare tips, receivers and one vertical pump set; D/2 for compressor drums, a small lube oil pump, crane-lifted pit pumps, one vessel with platform trolley transfer, and an expander-compressor; D/4 for dryers (valves at height) and for elevated exchangers and kettle reboilers; C/2 for horizontal pumps under monorails; C/3 for a compressor in a building with overhead crane and for two towers with top davits; C/4 for actuated valves under a platform (hoist + trolley + crane); B/3 for two filters opened by installed davits. Class A and transfer class 1 are used by no item. — use: worked example of the combined classification (Ch. 2, Ch. 3); the book can build a 4x4 matrix with typical item types per cell, after fixing the inconsistencies in U5-097. — review: corrected by D (actuated valves are C/4, not D/4; exchangers split D/3 ground vs D/4 elevated; full list checked against every sheet)
- [U5-021] (ch: 3,6) (loc: MHS-AD §5.3.17, Figures 5-16 and 5-17, TOC p. 131) Movement mark-up convention: lifting in dark blue, transport path in light blue ending at an oval for the nearest "under sky" position; laydown areas numbered to match their monorail (compressor sheet: monorails 2, 3, 4 with laydown areas 2, 3, 4; overhead crane 1). — use: figure convention for transport-route mark-ups (Ch. 3, Ch. 6). — review: A+B (merged)
- [U5-025] (ch: 3) (loc: MHS-AD §4, TOC p. 21) Trolleys normally carry equipment from its installed position to the davit or monorail; mobile transfer equipment is to be defined and optimised per plant area by load weight and size. — use: Ch. 3 statement of the transfer link between in-situ position and the lifting point. — review: A only, confirmed
- [U5-030] (ch: 3,5) (loc: MHS-AD §4, TOC p. 22) Selection considerations (a bare list): permitted wheel loads for accessways; ease of operation; standard interchangeable units; space requirements. — use: criteria for transfer devices (Ch. 3: wheel loads on accessways) and lifting devices (Ch. 5). — review: A+B

### U5: mechanical handling study r2, author's draft: Terms

- [U5-087] (ch: 2,3) (loc: MHS-AD §5 intro) "Handling class" (A–D) and "transfer class" (1–4) as in U5-009 and U5-010. — use: candidate terms for the lifting matrix and the transport philosophy. — review: A+B
- [U5-088] (ch: 3) (loc: MHS-AD §5.3.17 Figure 5-16; §5.3.26) "Under sky" / "open sky location": the open position at the end of the transport path where a crane can pick the item up; also used for an item at grade with clear overhead ("it's under sky"). Not formally defined in the document. Matches the MEMORY.md term "under sky". — use: Ch. 3 term, defined in the book. — review: A+B
- [U5-089] (ch: 3,5) (loc: MHS-AD §4, §5 passim) Location and data words used without definition: laydown area / lay-down zone (numbered, tied to a monorail or crane), lifting area (outdoor crane pick-up point), collection point, dropout area, transit way, "weight / dimensions to be handled". — use: Ch. 3 should define one set and use it consistently. — review: A+B


## Web check: ISO 11228-2 and the ABS discussion paper (2026-12-08)

A single worker fetched these official pages on 2026-12-08.
- **ISO 11228-2:2007** *Ergonomics — Manual handling — Part 2: Pushing and pulling*, edition 1, 2007-04, amended by **ISO 11228-2:2007/Amd 1:2022**. Last reviewed and confirmed 2021; stage 90.92 "to be revised" [V]. A 2nd edition (ISO/CD 11228-2, stage 30.60) "will replace" it and is not yet published [V]. Cite it as ISO 11228-2:2007 + Amd 1:2022. https://www.iso.org/standard/26521.html ; https://www.iso.org/standard/89268.html
- **ABS, "Manual Materials Handling and Safe Lifting"**: the header says "Discussion Paper", and the footer says "Document generated in conjunction with the ABS Mariner Personal Safety Project" [V]. It is not Guidance Notes or a Guide. It recommends that "a materials handling study is undertaken during the design stage of a vessel or offshore installation" where loads of 40 kg or more are expected [V]. That figure is the source's value, never the author's rule (the author's one-person limit is below 25 kg, ISO 11228-1). The PDF prints no date; its metadata says created 2015-03-03, modified 2022-03-14. A search snippet shows "Issue # 14 • November 2015" [S, URL now 404]. **Year not fixed from an official page:** cite it as n.d. with an access date, or 2015 [CHECK]. https://ww2.eagle.org/content/dam/eagle/rules-and-resources/Safety-and-Human-Factors-Design/workplace-design/ergonomic-and-safety-resources/MMHandSafeLifting.pdf (public host; byte-identical copy also on cloudqa.eagle.org)
