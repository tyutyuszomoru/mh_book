# Ch. 8 — Practical approach by item type — Notes

Open questions, sources and `[CHECK]` items for this chapter. Open questions from the brief are settled in the section plan.

## Open questions

_See "Open questions for the author" in `brief.md`._

## [CHECK] items

- Bloch & Soares, *Process Plant Machinery*: edition. Not yet in REFERENCES.md.

## Sources used

_None yet._

## Dhillon 1999: handling-related considerations (added 2026-12-07)

Source: B. S. Dhillon, *Engineering Maintainability*, Gulf, 1999. Local text in `references/dhillon-1999-engineering-maintainability/`. The book is US and defence-oriented, and its numbers are imperial and from 1999. Use it as a citation and an argument, never as design values; current standards govern. Items marked *(Claude's link)* are my reading of how the point applies to process plant, not Dhillon's words.

- **Interchangeability (Ch. 5).**
  - Physical interchangeability (same mounting and connections) vs functional interchangeability (same function).
  - Avoid differences in mounting, size and shape.
  - Ask whether mounting holes and brackets will take parts from different manufacturers.

  *(Claude's link)* This is relevant to duty/standby pairs and to replacing pumps or valves with another vendor's.
- **Easy disconnection (Ch. 5, Modularization guidelines).**
  - Design linkages for easy disconnection.
  - Match functional division to removable units.
  - Items that must be removed first (bolts, hoses) are designed for easy removal (checklist).

  These support removable spools.
- **Access height (Ch. 5, Access location).** For restricted openings, the lower edge is at least 24 in (about 0.6 m) and the top edge at most 60 in (about 1.5 m) above the floor or work platform. These are 1999 US values; check them against NORSOK S-002 before use.
- **Hold-open devices (Ch. 5, Ch. 7).**
  - Large access doors need a device to hold them open.
  - Hatches need open-position positive locks.
  - Struts and latches secure hinged and sliding parts.
- **Stored energy (Ch. 7, Safety checklist).** "Inadvertent dislodging of heavy springs". *(Claude's link)* This may be relevant to PSV spring handling; author to confirm.
- **Pipeline labelling (Ch. 7, Safety checklist).** Liquid, gas and steam pipelines are labelled. This links to isolation and blinding.
- **Inspection openings (Ch. 5).** Inspection openings on gearboxes and housings.
- **Split line design (Ch. 5 checklist).** "Consider using split line design" is listed without explanation, so do not cite it beyond the phrase.

## Research context

Web research round 1 (2026-12-07) is in `research.md`, which opens in the audit tool's **Research** tab. Its evidence tags: **[V]** verified against the primary source; **[S]** read once, so treat it as `[CHECK]`; **[B]** cited in Gullo & Dixon or Dhillon but not read. Its "Author's practice: mh_navis" section is the author's own working method, not a citation. Client-typical thresholds in it are not book rules until the author confirms them.

## McLeod 2015: handling- and maintainability-related considerations (added 2026-12-07)

Source: R. W. McLeod, *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*, Gulf Professional Publishing, 2015. Local text in `references/mcleod-2015-designing-for-human-reliability/`. McLeod was an oil company's global discipline lead for human factors, and the book is written for oil, gas and process. He mostly writes about operators, but his cases and his project arguments also apply to maintenance and handling. Standards he quotes (NORSOK S-002, ISO 10438) are quoted from the editions current in 2015; check them against the current editions before citing. Items marked *(Claude's link)* are my reading, not McLeod's words.

- **Heavy flange at height (Ch. 4, Fig. 4.18).** A CO2 suction pump was placed so high and at such an angle that three people were needed to hold a heavy flange for tightening. The result was a history of leaks from badly tightened flanges, and dropped tools at height. A monkey ladder next to it made the space more congested.
- **Large valves (Ch. 4, Fig. 4.19).** 24 in valves operated from a walkway in an awkward posture. Operators stepped onto the insulation to get leverage.
- **Valve in a pit (Ch. 4, Fig. 4.15).** A blow-down valve in a water-filled pit, operated standing on a slippery pipe, sometimes up to twice per shift.
- **Package removal times (Ch. 5, citing Curole et al., OTC 1999):**
  - After vendor HFE audits, gas turbine removal from a compressor package enclosure fell from about 10 hours to about 3½ hours.
  - Removing tensioner support cylinders meant overhead work with 87 lb (about 39 kg) impact wrenches, from scaffolding on a temporary structure over the open well bay. The design was changed so the work is done at waist level, with no scaffolding, saving an estimated $200,000.

  These are strong, citable handling cases for rotating equipment and packages.
- **Valve status and isolation (Ch. 6, Table 5.1).** A valve wrench that can be refitted in the wrong orientation led an operator to think a valve was closed when it was open. The result was fire and explosion, with about $13 million of damage. Relevant to Rule 9 (isolation designed in).
- **Goal-oriented clauses in equipment standards (Ch. 21).** ISO 10438 (lubrication, shaft-sealing and oil-control systems), para 6.1.6: controls and instruments arranged for visibility and for "accessibility for tests, adjustments and maintenance". These are typical of how equipment standards state maintenance access without dimensions.

## Barker 2017: handling-related considerations (added 2026-12-07)

Source: G. B. Barker, *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*, Gulf Professional Publishing, 2017 (identified by RES). Local text in `references/barker-2017-plant-layout-and-piping-design/`. It is the layout designer's view (plot plans, equipment, piping), ASME B31.3-based, with US and metric units. The figures are not captured, so only the text and tables are available. Its numbers are typical practice of one author, not a standard: cite them as "typical" and keep project or client values separate. Items marked *(Claude's link)* are my reading.

- **Exchangers (Ch. 6).**
  - Allow space to remove channel heads and shell covers.
  - Piping to channel head nozzles gets break flanges.
  - Piping to spiral and plate exchangers must allow covers to open and plates to come out.
  - Air cooler piping stays off tube banks, fans and motor maintenance spaces.
  - Handling: davits, hitch points, pulling posts, trolley beams, gantry cranes, cranes with hydraulic bundle extractors.
- **Compressors (Ch. 8).**
  - Grade-mounted vs elevated (see Ch. 1 notes).
  - Every line that must come off for maintenance gets break-out flanges, and the inlet strainer needs its own extra flange set.
  - An intercooler below the machine needs good access for tube removal.
  - A lube oil console under a platform needs removable platforms.
  - A horizontally split casing comes off vertically; barrel-type internals come out axially without removing process piping.
- **Pumps (Ch. 7).** Vertical pumps need vertical removal space. Temporary strainers are replaced by a pipe spool after start-up. *(Claude's link)* The spool must then be removable too (Rule 8).
- **Vessels and drums (Ch. 5).** Maintenance is limited to exterior components (large relief valves) and internal mixers, handled by davits or mobile equipment. Mixers need removal space above the vessel; in a structure, consider removable platforms.
- **Reactors (Ch. 10).** Catalyst loading and removal of relief valves and valve drives use fixed or mobile handling devices. Catalyst is unloaded through the bottom nozzle at shutdowns.
- **Towers (Ch. 11).**
  - Items that need maintenance: relief valves, control valves, trays, packing, internals. They are removed by davit, trolley beam or crane, and must be reachable from a platform.
  - Instruments above a platform no higher than 1.9 m.
- **Relief valves (Ch. 12).** They must be accessible and removable from a deck or permanent platform, with the stem vertical.
- **Valve choice for isolation (Ch. 2).** A lug or wafer butterfly valve cannot serve as the isolation valve at equipment, because it cannot be removed without losing isolation. Relevant to Rule 9.
- **Lap-joint flanges (Ch. 2).** Used where frequent dismantling is needed.

- **Barker as the default per item (RES, 2026-12-07, `research.md`).** RES proposes Barker's §3.7 table as the "typical method" line on each Ch. 8 item sheet, with the author's practice overriding it. Author to decide.

## Sutton 2017: handling-related considerations (added 2026-12-07)

Source: I. Sutton, *Plant Design and Operations*, 2nd ed., Gulf Professional Publishing, 2017 (ISBN 978-0-12-812883-1; edition confirmed by RES). Local text in `references/sutton-2017-plant-design-and-operations/`. It is a broad process-safety and operations handbook, US-oriented (OSHA, API), with typical values given as guidance ("site-specific analysis should be carried out"). Items marked *(Claude's link)* are my reading.

- **Isolation levels (Ch. 10, Step 4).** A seven-level ladder of isolation, from least to most secure:
  1. closed valve;
  2. closed valve with an open bleeder;
  3. double block and bleed;
  4. block and bleed with line break;
  5. block, bleed and spectacle blind;
  6. double block and bleed with blind;
  7. double block and bleed with line break.

  Blinds are required when the cavity cannot be proven at zero energy, when nobody is in control of the valves on site, and for confined space entry. Sutton adds that, for all but small lines, blinds are heavy and can injure or damage if dropped or allowed to swing, so their installation and removal must be planned. *(Claude's link)* Strong support for Rule 9 and for the spade/spectacle question in the Ch. 1 notes. Sutton uses "spectacle blind" and "blind".
- **Valve gear operators (Ch. 16, citing API RP 14E).** Lever-operated ball and plug valves get manual gear operators from 10 in at Class 150–400, from 6 in at Class 600–900, and from 4 in at Class 1500 and above. Chain operators are discouraged. This is an equipment-standard input for valve weight and access.
- **Control valve bypasses (Ch. 10).** A bypass allows maintenance on the control valve while operating, but some companies forbid them. A control valve is never an isolation device.
- **Pumps (Ch. 2).** Not under other equipment, so that they can be removed safely. At least 1.5 m apart. Suction and discharge piping arranged for easy access.
- **Exchangers (Ch. 2).** Bundle removal without moving adjacent piping or valves.

## Stewart & Lewis 2012: handling-related considerations (added 2026-12-07)

Source: M. Stewart & O. T. Lewis, *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*, 1st ed., Gulf Professional Publishing, 2012 (ISBN 978-0-12-397016-9; identity and completeness confirmed by RES). Local text in `references/stewart-lewis-2012-heat-exchanger-field-manual/`. A training-course style field manual for upstream oil and gas, written in bullet notes, US units, ASME VIII and TEMA. Figures (photos) were lost in conversion. Items marked *(Claude's link)* are my reading.

- **Shell-and-tube exchangers (Ch. 2 and Ch. 3).** Core source for the heat exchanger section:
  - type decides handling: fixed tube sheet has no bundle removal; U-tube and floating head bundles are removable (Ch. 2);
  - pull holes in the tube sheet as a component detail (Ch. 2, Picking Components);
  - bundle removal by stationary or portable extractor, the portable one crane-supported for elevated exchangers (Ch. 3, Heat Exchanger Bundle Removal);
  - stuck bundle sequence up to cutting the shell (Ch. 3, Bundle Removal Procedures, Tube Bundle Removal);
  - bundle moved to an isolated cleaning area or shop; only bundle and parts usually travel (Ch. 3, Cleaning Techniques, Shop Work);
  - leaf seals replaced every time the bundle is removed (Ch. 3, Baffle Repair).
- **Channel covers (Ch. 3, Damage to Tube Sheet Gasket Area; Channel Cover Alteration).** Covers are damaged in field removal and refit; one example cover is 5 in (125 mm) thick. *(Claude's link)* Heavy covers need their own lifting point and laydown, separate from the bundle.
- **Double-pipe and hairpin exchangers (Ch. 2, Double-Pipe; Ch. 3, Pulling the Pipe from the Exchanger).** Ch. 2 says the inner tube cannot be removed; Ch. 3 shows a double-pipe assembly being pulled from its shell after removal of the inlet manifold. **Author (2026-12-07): both types exist, removable and non-removable.** If removable, the inner pipe is pulled, so the study needs pull space and a handling method. If not removable, the head (return bonnet) must be reachable and there must be space for cleaning in place.
- **Plate-and-frame exchangers (Ch. 2).** Gasketed plates on carrying bars between two covers, used offshore for seawater service (titanium plates). No handling content.
- **Air coolers (Ch. 2, Air-Cooled Exchangers).** Forced draft: bundles easy to remove, drives accessible. Induced draft: bundles harder to remove, fan work harder. Tube lengths 6–50 ft [S]. See also Ch. 6 notes.

## Open items moved out of the draft (first full draft, 2026-12-07, GhostWriter)

The draft is kept clean for reading. Every item below stands in the text without a marker and is still open. Length: about 27,700 words in total, of which about 22,700 are running text and about 5,000 are tables and checklists (target about 22,000, EIC proposal). EIC to decide whether to trim, and where.

### Author input needed

**Structure and scope**
- [ASK] Order of the item types (brief open question). The draft follows the brief's list order; alternatives were by frequency of handling, by weight, or by discipline.
- [ASK] Which types deserve most pages (brief open question). Current balance follows the available material: exchangers, rotating machinery, piping and valves longest; electrical and fired heaters shortest.
- [ASK] Further types (brief open question; MEMORY open question 5, not decided in the draft). Compressors are treated inside §8.5 Rotating machinery, as part of the agreed type; a separate compressor sheet is possible. Tanks, cooling towers, reactors as a type, towers and pipe racks have no sheet. Reactors and columns appear only through §8.12 (internals and catalyst).
- [ASK] Template of the sheets. The draft adds **Back to the Drawing Board** to VOICE.md's short per-item template (Where we end up → The rule → How we get there → Traps → Back to the drawing board → Checklist), because the brief says "each sheet ends with what the type typically demands from layout, piping and structure". It also adds a chapter frame before the sheets: §8.1 Where We End Up (sheet layout, Table 8.1), §8.2 The Rule (the brief's rule), §8.3 Using the Item Sheets. Steps inside "How we get there" are bold paragraph leads ("Step 1: What comes out" … "Step 5: The crane"), not "### 8.x.3.1" headings, to avoid a fourth heading level. Confirm or change.
- [ASK] Opening, second paragraph: the sheets are proposed as the source of the item-specific requirements of the Mechanical Handling Philosophy (§7.1). Confirm.
- [ASK] The term **removable part** (MEMORY "Proposed", from Ch. 2 §2.4.1) is used throughout and defined again in §8.1. If the author rejects it, Ch. 8 needs a global replacement.

**Typical data per item type (brief: "how often (typical), and typical weights")**
- [ASK] The brief asks for typical removal frequencies and typical weights per item type. The draft gives **no frequency or weight figures of its own**: only cited source values (Sutton's PSV test split and 10-year maximum, Sutton's instrument loop schedule, Barker's 900 kg / 135 kg handling-device limits, Stewart & Lewis air cooler dimensions). The mh_navis frequencies (filters 6 months, pumps 2 years, bundles 5–10 years) are client-typical and are not used. The author's own typical frequencies and weight ranges per type are wanted, or confirmation that the sheets stay without numbers.
- [ASK] The "Routine or shutdown (usual case)" column of every removable-parts table is Claude's assignment. Confirm per row; the author's rule (shutdown cycles differ per plant) means a project may move parts between the two.
- [ASK] Barker §3.7 as the "typical method" line on each sheet (RES proposal, earlier in these notes). The draft cites Barker's table in each Step 3 as a comparison only, with the Chapter 2 handling classes as the "usual candidate classes". Author to decide.

**Boundary questions (MEMORY open questions; not decided in the draft, kept minimal)**
- [ASK] OQ 10, bundle extractors: §8.6 names the extractor as sub-class B4 (as in Ch. 2) and points to Ch. 3 for bundle removal and route; it does not place the extractor as a device in Ch. 5.
- [ASK] OQ 9, confined space: §8.4 and §8.12 mention vessel entry only as a condition of the work (internals are freed inside the vessel; Sutton's points on trapped liquid, pyrophoric scale and inert entry are given as handling consequences). No confined space procedure is described.
- [ASK] OQ 3, isolation as work practice: §8.8 names a rated blank for the open PSV flange in the handling work instruction (from Sutton's Piper Alpha account); §8.13 lists Sutton's electrical isolation steps as "the site's electrical safety rules". Confirm that this level is acceptable, or cut to the design side only.
- [ASK] OQ 2, rigging gear: §8.10 mentions a spreader or lifting beam for long air cooler bundles; no other rigging gear.
- [ASK] OQ 6, general layout: platforms, ladders and valve access appear per item type (valve access in §8.7, following the brief's NORSOK S-002 reference). Confirm that Ch. 8 may carry them.

**Author's practice to confirm (from mh_navis, used as method without client values)**
- §8.3.1: the five steps follow the handling sequence of a study (dismantle → lift → transport → laydown → dispatch), taken from the mh_navis domain note. Confirm.
- §8.7.3 "Weights early in design": indicative weight tables by valve type, nominal size and pressure class, actuator added, a double block and bleed valve with two actuators, the manufacturer's data sheet governing for a critical lift. Confirm as his method.
- §8.9.3 Step 3: early spool weight from pipe size, wall thickness for the class and flange weights (mh_navis pipe weight check); "replaced by the isometric weight" is Claude's addition.

**Item types where the author's knowledge is needed most (sources thin)**
- [ASK] §8.10 Air coolers: how fan motors and drives at height are handled in his practice (monorail to the structure edge is Claude's proposal); whether induced draft fans and plenums must be removed before a bundle lift.
- [ASK] §8.13 Electrical equipment: scope (large motors and transformers only, per brief; switchgear, withdrawable breakers and cables not covered); how transformers are removed in his practice (crane, jacking and skidding); whether the "route by which it arrived" rule is his.
- [ASK] §8.14 Fired heater parts: burner withdrawal (below a floor-fired heater, beside a wall-fired one), planned openings for tube and coil removal, soot blower lance space. All handling content in §8.14 apart from the cited items is Claude's proposal.
- [ASK] §8.12: whether internals are always planned for full removal at a shutdown (draft: "a project may…").

**Anecdote slots ("From the field" boxes are not written)**
- [ASK: anecdote] §8.4 Vessels: a manway cover or mixer removed without a davit, hinge or removal space.
- [ASK: anecdote] §8.5 Rotating machinery: a pump under a rack or a compressor whose piping had to come off.
- [ASK: anecdote] §8.6 Heat exchangers: a blocked pull space or a stuck bundle.
- [ASK: anecdote] §8.7 Valves and instruments: a heavy valve with no lifting point, or a valve reached only by scaffolding.
- [ASK: anecdote] §8.8 Safety valves: the 80 kg PSV and the 110-tonne crane (Ch. 1) or another PSV removal from his work.
- [ASK: anecdote] §8.9 Piping: a spool that did not free the item, a blind that could not be reached, or a line that dropped when an item was removed.
- [ASK: anecdote] §8.10, §8.11, §8.12, §8.13, §8.14: one each if he has them.

**Firm lines to confirm as his**
- §8.5.2 rule "Pull the part, not the machine"; §8.8.3 Step 5 "A mobile crane is the method of last resort for a routine safety valve removal"; §8.9.2 rule "Piping stays. Spools, blinds and bellows come out…" (built on VOICE.md's "Piping does not get removed" and Ch. 1 Rule 7); every other sheet rule (§8.4.2, §8.6.2, §8.7.2, §8.8.2, §8.10.2, §8.11.2, §8.12.2, §8.13.2, §8.14.2) is Claude's wording.

### Claude's proposals, now in the text without a marker; confirm or replace

**Chapter frame (§8.1–8.3)**
- Opening paragraph examples (bundle pull space, PSV platform and lowering line, tray section through a manway).
- Figure 8.1 sheet layout and Table 8.1 main removable parts per type.
- §8.3.2: "where the sheets give no weight, an indicative figure would suggest a precision that does not exist".
- §8.3.3: each part treated once, on the sheet of its own type.

**All removable-parts tables (Figures 8.2–8.12)**
- Every row, every "why it comes out", every routine/shutdown assignment, every "weight to consider" source and every candidate handling class. Captions say "typical entries; illustrative, each project sets its own".

**§8.4 Vessels**
- The vessel is not a removable part; the sheet starts from a list of attachments.
- Each manway cover as its own matrix line; covers in class C3 (davit or hinge), B3 or D1; "a manway on an enclosed platform … usually leaves only the device fixed to the vessel".
- Removal space for mixers = longest part plus height stack-up; drive and shaft as separate lines.
- Davit arc, cover path and landing drawn in the model; top-head davit lowering line and platform cut-outs; platform as laydown zone; gasket face protection.
- Hold-open device on hinged covers (Dhillon's door guideline applied by analogy).
- Traps and Back to the Drawing Board in full.

**§8.5 Rotating machinery**
- Seal repair driving the frequent removals ("the parts dismantled to reach it are removed as well").
- Back pull-out with spacer coupling: casing and motor stay (general engineering knowledge, not cited).
- Spared pump = routine work next to live equipment; unspared = critical path; link to Ch. 2 criticality option.
- The temporary-strainer spool as a permanent removable part; grade-mounted compressor = two jobs per casing opening.
- Motor electrical isolation as a separate job (Rule 5 extended to cables).
- Heavy flanges, guards and spacers held during the task entered in the matrix (from McLeod's case).
- Axial pull space drawn in the model; vertical pump removal height = full length plus stack-up.
- Compressor house laydown bay sized for casing half or rotor on its stand; overhead crane rated for the heaviest part from vendor data.
- Offshore: turbine plume affects the platform crane for all modules downwind (extension of Sutton's point).
- Traps and Back to the Drawing Board in full.

**§8.6 Heat exchangers**
- Exchanger type as a point on the Ch. 1 cost curve.
- Front-end distinction: removable channel with flat cover vs bonnet (nozzles on the head), and its consequence for piping and supports.
- Pull space as a volume (bundle length, extractor, people); list of typical obstructions (valve, support, cable tray, lighting pole, kerb, hydrant).
- Shell-side blinds outside the pull space; spare parts (leaf seals, seal bars) in the shutdown handling procedure.
- Planning the pull for a force well above the bundle weight (from the stuck-bundle sequence).
- Exclusion zone along the pull line as part of the Ch. 3 area definition.
- Crane at the channel end, combined load of crane-supported extractor and bundle, staging in line with the pull axis.
- Laydown for covers at the exchanger and for spare bundles.
- Traps and Back to the Drawing Board in full (incl. "removable bundle where the shell side fouls; removable cover where the tube side is cleaned often").

**§8.7 Valves and instruments**
- Access first, lift second; bypass arrangement recorded in the matrix (no bypass moves removal towards shutdown work).
- Actuator, bonnet and trim as a separate removable part with its own stack-up.
- Gear operators and actuators changing weight, centre of gravity and envelope.
- Spool next to ring joint and wafer valves in rigid runs.
- Supports placed to carry each side with the valve removed and not in the lift path.
- "Where a heavy valve has no lifting point above it, the pipe above it is the nearest substitute" (extension of the ASTM F1166 point from standing to lifting).
- Lifting point over actuator axis vs combined centre of gravity.
- Crane exceptions for valves (large-bore with heavy actuators at height, in racks, at shutdowns).
- Traps and Back to the Drawing Board in full.

**§8.8 Safety valves**
- Safety valves fall in bands F1 and F2 "with intervals such as those of Sutton's representative split".
- Where block valves are prohibited, removal waits for the equipment to be out of service and belongs to the shutdown handling procedure.
- Rated blank as a removable part named in the handling work instruction.
- Outlet line on its own supports; stem vertical places the lifting point above the bonnet.
- Davit at the relief valve platform; shared monorail or davit for several valves, rated for the heaviest valve with flanges and disc holder.
- Handling work instruction linked to the CMMS test task; "natural candidate" for a work instruction.
- Mobile crane as last resort; valve under sky near a staging area where a crane cannot be avoided.
- Traps and Back to the Drawing Board in full.

**§8.9 Piping**
- Flange count as a cost-curve trade-off; "place flanges where a removal needs them and nowhere else".
- Bellows as a removable part handled like a spool; pig as a removable part with a device at the trap door.
- Spool freedom by an angled joint or a jacking provision where the line cannot spread.
- Lines supported from a removable item lose their support with it; spring supports: travel stops or temporary support for the removed condition (Claude's link; Barker describes spring supports only).
- Removable insulation at opened joints.
- Blinds as removable parts with tag, size, rating, weight, method and local laydown; blind list as input to the shutdown handling procedure.
- Lifting provision designed in where no structure is above a heavy flange (padeye, davit socket, support designed for the lift).
- Small-bore connections checked against the lift path.
- Traps and Back to the Drawing Board in full.

**§8.10 Air coolers**
- "Two item types in one structure": drives routine, bundles shutdown.
- Bundle length decides crane, rigging and laydown as much as weight.
- Plug vs cover-plate header consequence for in-place cleaning.
- Space above the bay clear; induced draft fans and plenum removed or moved clear; two-point lift with spreader or lifting beam; lifting points on the bundle frame.
- Motor moved along a monorail or trolley beam to the edge of the structure and lowered outside the rack.
- Fan work in place; access out of the hot air stream.
- Farthest bay sets the crane; more than one staging area along a long bank; fire-side location checked against the crane road.
- Traps and Back to the Drawing Board in full.

**§8.11 Filters and strainers**
- Frequency fixed or on differential pressure, recorded as the expected average.
- Status of each duplex body, vent and drain visible from the cover position; sample point where samples are needed.
- Gaskets and seals listed with the element in the handling work instruction and the CMMS task list.
- Candidate devices (hinge, davit on the filter, fixed lifting point); element withdrawal space along the axis; spent element heavier and wet; spent weight as the weight to consider.
- Laydown zone as part of the filter footprint; access way along a row of filters.
- Traps and Back to the Drawing Board in full.

**§8.12 Internals and catalyst**
- Internals handled twice (inside and outside); laydown zone keeping parts in order.
- "A project may plan the handling of all removable internals" at a shutdown.
- Internals specified to pass the manway with their piece weight.
- Davit at each manway platform or a top davit with one lowering line.
- Space under the reactor kept clear as a laydown zone for unloading; crane, staging and catalyst laydown planned together.
- Traps and Back to the Drawing Board in full.

**§8.13 Electrical equipment**
- Large motors and transformers leave as one load along the route by which they arrived (rule).
- Handling facilities among Dhillon's "repair facilities" (Claude's link).
- Cable disconnection as a separate job; cables routed clear of lift path and pull space; terminal box placement.
- Transformer: basin, fence, cable entries arranged for removal; crane, two cranes or jacking and skidding; road, gate and turning space; hardstanding designed for crane ground loads (author's Ch. 4 decision on crane catalogue loads referenced generically).
- Building doors and hatches sized for the largest motor; overhead crane rated with the motor included.
- Traps and Back to the Drawing Board in full.

**§8.14 Fired heater parts**
- Routine vs shutdown split of heater parts.
- Burner position decides withdrawal direction; working space and elevation under floor-fired heaters; burner connections with their own isolation, fuel header not broken.
- Tube orientation decides removal direction; planned openings in roof or end wall; tube laydown within crane radius.
- Soot blower lance withdrawal space; fan platforms with lifting points.
- Space around heaters available for crane staging, shown on the plot plan.
- Traps and Back to the Drawing Board in full.

**§8.15 Takeaways**
- All bullets are Claude's wording of points in the chapter; "Light parts handled often deserve as much attention as heavy parts handled rarely" is a synthesis to confirm.

### Sources to verify

- **Page numbers** for every citation and quote [CHECK page] (all registers).
- **EEMUA 101** (2nd ed., 2013): only scope verified (research.md [V]); content not read. Cited in §8.4 for "design guidance for lifting points on process plant, including their rated loads and marking" only.
- **NORSOK S-002:2025** valve access requirements (clause 7.7) [S]: content not read; §8.7 footnote 6 only states that the edition contains them.
- **API RP 14E (2000)** and **API RP 576**: cited through Sutton only; old edition for RP 14E.
- **ASTM F1166**: quoted through McLeod (F1166-07, para 4.2.2.14) and Sutton (2013, adapted); edition to settle.
- **Barker, relief valves "stem vertical"** (§8.8, Step 2): taken from the Barker mapping in these notes and the register note on BA17-12-007, not from the register text; check §12.2.
- **Sutton Ch. 4, flanges**: the source prints "with the need for cutting or welding" (misprint); §8.9 paraphrases it as "without cutting or welding". Check the printed text.
- **Stewart & Lewis air cooler dimension ranges** (SL12-02-059): register says [V] local, but the Stewart & Lewis mapping above marks tube lengths 6–50 ft as [S]. Reconcile.
- **Barker §3.6** shall-wording (rods and bundles access; fin fan fire location; furnace spacing): reproduced by Barker without a named source; cited with that caveat (footnotes 2 and 11, §8.10 text).
- **Secondary sources not read**: Curole et al. 1999 (OTC 10878) via McLeod; Cullen 1990 via Sutton (Sutton gives three Piper Alpha passages, Ch. 9, 10 and 11, that differ in emphasis; §8.8 uses Ch. 11); Murti 2016a via Sutton; White & Smith 2013 via Sutton; AMCP 706-134 (1972) via Dhillon.
- **McLeod 24 in manway** (typical value, imperial) and the "more than 30 specifications" footnote (single example).
- **Not used, pending**: Bloch & Soares, *Process Plant Machinery* (edition [CHECK]); Turton et al. and Bausbacher & Hunt [S]; API 610/617/660/661 (not read; research.md "to research next").

### Register IDs behind the citations in the draft

- **§8.3**: Barker §3.7 BA17-03-038 (general).
- **§8.4 Vessels**: SU17-03-007 (vessels long-lived); BA17-05-010 (quote, vessel maintenance scope); BA17-03-039 (vertical vessel devices); MC15-04-043 (manway definition, 24 in); MC15-04-008 (30 specifications, footnote 1); MC15-04-006 (cover weight factor); BA17-05-011 (mixer removal space); MC15-19-006 (flange access requirements); MC15-04-020 (no platform under manway); SU17-09-034 (blind at nearest flange); SU17-02-095 (ladders quote); SU17-02-094 (hinged covers swing away); DH99-05-029 (hold-open devices); MC15-06-014 (davit strikes light); BA17-05-006 (top-head platforms); SL12-03-040 (plywood protectors quote); GD21-A-058 (rests and stands); SU17-02-057 (horizontal vessel side access); EEMUA 101 from REFERENCES.md / research.md.
- **§8.5 Rotating machinery**: SU17-03-041 (seal failures quote); SU17-03-036 (sparing); SU17-03-038 (individual pump isolation); BA17-08-005 (horizontally split); BA17-08-006 (barrel); BA17-03-019 (rods, footnote 2); MC15-05-026 (gas turbine quote, Curole); MC15-05-027 (vendor HFE audit); BA17-08-008 (lube oil console); BA17-08-013 (removable platforms); BA17-08-012 (intercooler tube removal); BA17-08-015 (intercoolers on or over); SU17-04-010 (piping at machines quote); BA17-08-018 (break-out flanges quote); BA17-08-017 (suction strainer); BA17-07-009 (temporary strainer); BA17-08-010 (grade vs elevated); SU17-04-031 (blinds not at equipment flanges); BA17-03-041 (pumps and compressors devices); SU17-02-063 (pumps not under equipment quote); SU17-02-066 (compressor layout); BA17-07-006 (pump location); DH99-05-024 (pull out quote, AMCP); GD21-A-031 (straight removal path quote); SU17-18-010 (rotor removal quote); BA17-07-007 (vertical pumps); MC15-04-026 (heavy flange); SU17-03-091 (buildings quote); SU17-18-009 (turbine plume).
- **§8.6 Heat exchangers**: SL12-02-027 (cannot replace bundle quote); SL12-02-028 (fixed tube sheet); SL12-02-020 (U-tube quote); SL12-03-109 (U-bend cleaning); SL12-02-030 (floating head, 25%); BA17-06-019 (cleaning in place); SU17-11-016 (bundles removed quote); BA17-06-023 (cleaning timing); SL12-02-003 (cannot remove tube quote); SL12-03-134 (inner pipe pulled); BA17-06-012 (plate and spiral space); BA17-03-040 (exchanger devices, 900 kg, plates manual); SL12-02-005 (plate-and-frame carrying bars); SL12-03-076 (channel cover damage quote); BA17-06-016 (break flanges quote); BA17-06-015 (piping checklist); SU17-02-028 (piping allows removal); SU17-02-067 (pull space quote); SU17-04-031 (tube-side blinds); SL12-02-025 (pull holes); SL12-03-116 (eyebolts quote); SL12-03-038 (leaf seals quote); SL12-03-079 (seal bars); SL12-03-114, SL12-03-115, SL12-03-117 (stuck bundle sequence); BA17-06-020 (fixed handling devices quote); SL12-03-110 (portable extractor quote); SL12-03-113 (crane-supported extractor); SL12-03-111 (shop extractor); BA17-12-014 (half bundle weight, footnote 3); SL12-03-120 (slow pull); SL12-03-121 (choker quote); BA17-06-011 (stacked 3.6 m); BA17-12-017 (removal allowance quote); SL12-03-028, SL12-03-030 (cleaning area); SL12-03-025 (hydroblasting); SL12-03-059 (bundle and heads to shop); SL12-03-049 (whole exchanger rare); SL12-03-078 (prefabricated bundles); SL12-03-006 (replacement bundle clearance).
- **§8.7 Valves and instruments**: SU17-10-023 (control valves need maintenance, bypasses forbidden by some); SU17-05-002 (control valve removal quote); SU17-05-029 (dismantling clearance quote); SU17-16-037 (turnaround-only valves); SU17-05-018 (globe heavier); SU17-05-012 (butterfly lighter); SU17-16-016 (gear operators, API RP 14E, footnote 4); GD21-03-066 (weights neglected quote); SU17-09-011 (instrument schedule, footnote 5); SU17-06-020 (detector access quote); BA17-02-017 (orifice jack screws); BA17-02-011 (ring joint quote); SU17-05-024 (wafer long bolts); BA17-02-022 (butterfly isolation quote); SU17-05-013 (butterfly not primary block, API RP 14E); BA17-19-006 (pipe weight stress); SU17-16-018 (three categories); SU17-16-036 (critical valves quote); SU17-16-021 (noncritical, 6 months, footnote 6); SU17-16-022 (nonoperational); MC15-05-056 (VCA widely used); BA17-03-043 (access table); BA17-11-012 (1.9 m, footnote 7); MC15-06-021 (standing on pipes); SU17-16-009 (ASTM quote via Sutton); BA17-03-042 (hoist trestle 135 kg); SU17-02-030 (no valves above roads or in racks); BA17-12-006 (rack valve access).
- **§8.8 Safety valves**: BA17-04-022 (last line quote); SU17-19-031 (routine removal, paraphrased); GD21-09-013 (functional test); SU17-11-023 (workshop testing, 30/60/10%); SU17-11-024 (interval guidelines, footnote 8); SU17-05-006 (API RP 576); SU17-05-041 (rupture disc); SU17-05-043 (disc under valve); SU17-19-017 (block valves allowed or prohibited); SU17-19-019 (block valve details); SU17-19-018 (spare valves); SU17-11-005 (Piper Alpha, Cullen); SU17-05-036 (sizes, White & Smith); BA17-12-007 (removal from deck quote; stem vertical, see Sources to verify); BA17-03-043 (access table); BA17-03-042 (4–6 in devices); BA17-05-008 (relief valve platform).
- **§8.9 Piping**: SU17-04-017 (welded joints); SU17-04-025 (flanges, paraphrased); SU17-12-004 (fewer flanges); BA17-04-038 (crevice corrosion); SU17-02-029 (minimum dismantling quote); SU17-02-028 (piping allows removal); BA17-02-015 (lap-joint quote); SU17-04-023 (bellows); SU17-04-022 (axial joints); SU17-19-008 (pig lifting quote); SU17-07-022 (pig space quote); SU17-19-010 (pig trap door); BA17-02-019 (gasket 1/8 in); BA17-02-011 (ring joint); BA17-05-007 (vessel piping supports); BA17-17-005 (spring supports); BA17-16-003 (tracer unions); SU17-04-029 (blind locations); SU17-10-021 (isolation levels); SU17-10-028 (blind handling quote); SU17-04-033 (blind space quote); SU17-04-036 (spectacle blind); SU17-04-034 (supports at blinds quote); SU17-04-030 (horizontal lines); SU17-04-037 (blind accessibility); SU17-04-032 (platforms quote); BA17-03-042 (hoist trestle); MC15-06-027, SU17-16-009 (ASTM F1166); SU17-04-024 (small bore); SU17-19-014 (small bore leaks); SU17-10-029 (blind problems at shutdowns).
- **§8.10 Air coolers**: BA17-06-010 (location above racks); SL12-02-052 (definitions); SL12-02-054 (forced draft advantages); SL12-02-057 (induced draft quote); SL12-02-058 (fan assembly heat); SL12-02-051 (typical 30 ft); SL12-02-059 (ranges, headers; footnote 9); SL12-02-062 (fin maintenance); SL12-02-055, SL12-02-056 (cleaning); BA17-06-017 (piping clear); SU17-03-062 (flanges beneath, 2.5 m, footnote 10); SU17-02-069 (nothing under air coolers); BA17-03-040 (air cooler tube removal by crane); BA17-03-025 (fin fan fire).
- **§8.11 Filters and strainers**: BA17-03-006 (minor items); BA17-03-042 (filters and strainers devices); BA17-07-009 (temporary strainers); SU17-03-032 (suction strainer isolation); BA17-08-017 (compressor suction strainer); BA17-08-003 (gas turbine inlet filters); MC15-06-032 (duplex strainer fire); MC15-06-033 (filter sampling fire); MC15-06-053 (five handle positions); SU17-09-014 (wrong gasket fire).
- **§8.12 Internals and catalyst**: SU17-03-023 (internals through manway quote); SU17-11-015 (internals removed for inspection); BA17-11-009 (tower maintenance items); BA17-10-003 (reactor internals); SU17-19-003 (tray damage); BA17-10-006 (catalyst at shutdowns); BA17-10-001 (reactor layout drivers); BA17-10-004 (reactor elevation); SU17-10-065 (trapped liquid); SU17-17-004 (pyrophoric scale); SU17-10-047 (inert entry); SU17-19-021 (isolation for catalyst change); MC15-04-043 (24 in); MC15-04-007 (manway weld cost); BA17-11-003 (tower manway location); SU17-03-013 (split flange, Murti); BA17-03-039 (vertical vessel devices); BA17-12-019 (catalyst monorail quote).
- **§8.13 Electrical**: DH99-04-012 (motor repair fault tree); SU17-03-081 (transformers); SU17-10-040 (electrical isolation steps); GD21-10-014 (lockable main switch); SU17-03-080 (marking of disconnects); GD21-10-016 (centre of gravity quote); DH99-07-023 (jacking and hoisting points quote, AMCP); SU17-03-087 (substations at edge of process area).
- **§8.14 Fired heaters**: BA17-09-003 (burners in wall, roof, floor); BA17-09-002 (furnace types, reformers); SL12-02-046, SL12-02-047 (vertical and horizontal tube heaters); SL12-02-048 (tube failure); BA17-03-041 (coil removal by mobile crane); BA17-09-005 (ID fan platforms); BA17-09-004 (air preheating); SU17-03-068 (air preheaters at grade); BA17-03-027 (spacing by shutdown, footnote 11); SU17-02-071 (spacing with vessel entry, footnote 11).

## Stage 2 finish (GhostWriter, 2026-12-07): changes and new open items

The draft was read in full against the brief, MEMORY.md, VOICE.md and the Editor's hard rules. Length after this pass: about 28,300 words including tables and checklists (running text about 23,700). Nothing was padded; the increase comes from new cited points and from splitting long paragraphs. The author's ruling of 2026-12-07 (length targets are guidance only) applies; EIC decides on cuts.

### Fixes against the rules

- **Prepared beam-clamp positions (author's rule, MEMORY 2026-12-07).** Every B3 candidate in the running text now reads "beam clamp at a prepared position" (§8.4.3, §8.5.3, §8.7.3, §8.9.3, §8.14.3), and §8.3.1 Step 3 states the rule once for all sheets. The B3 entries in the removable-parts tables are read under that rule.
- **Arithmetic (§8.8.3).** The draft said Sutton's PSV split puts most valves in "F1 and F2". Under Ch. 2 Table 2.3, F2 takes intervals from 1 up to 2 years, so valves tested every year and every 2 years are both F2 (30% + 60% = about 90%). Corrected.
- **Ch. 1 cross-reference (§8.8.1).** The 80 kg PSV example now says "no crane staging area was provided nearby", as Ch. 1 does; "or davit" removed.
- **Barker "relief valve stem vertical" (§8.8.3).** The citation was removed (not in the register text, only in its note). The sentence now stands as Claude's proposal: "With the stem vertical, the outlet leaves at the side and the space directly above the bonnet is free for the lifting point." Still to check in Barker §12.2 if the author wants it cited.
- **Sutton's "with the need" misprint (§8.9.3).** The paraphrase no longer relies on the misprinted clause: it now cites only that welded joints cannot be disassembled and that a flange, as a breakable joint, is a potential leak source.
- **Barker on pumps under racks (§8.5.3).** Barker allows pumps directly under the equipment they serve in structures, not under racks (BA17-07-006). The sentence now says so.
- **Unsourced general claims removed or reworded:** "the item type with the most removable parts per tag and the most frequent removals" (§8.5.1); compressor parts "weigh several times as much as a pump set" (§8.5.1); "the most numerous items" (§8.7.1); "the heaviest electrical items in a process unit" (§8.13.1); "Few valves need a mobile crane" (§8.7.3).
- **Ch. 2 grid wording.** "A dedicated device is justified" (§8.8.3, §8.11.3) became "a dedicated device is a candidate", as in Ch. 2 §2.4.4; §8.5.3 now names band W3 and the illustrative grid instead of "a few hundred kilograms" and "usually justifies".
- **Terms.** "Turnaround" now appears once (§8.7.3, Sutton's term, glossed as the book's shutdown); the Stewart & Lewis plywood quote is paraphrased with "shutdowns". "A crew member" in McLeod's davit case became "a person".
- **Captions.** The removable-parts tables are now Tables 8.2–8.12 (were "Figures"), in line with Ch. 2; Figure 8.1 (sheet layout) and Table 8.1 are unchanged.
- **Paragraphs over 130 words.** About 60 paragraphs were split at their natural break (VOICE 80–130 rule, EIC ruling 2026-12-07). Sentences over about 45 words that carried two or more points were split.

### New content in this pass

**Author's content, cross-referenced (no new claims):**
- §8.3.1: the prepared beam-clamp rule (MEMORY, beam clamps, 2026-12-07; Ch. 2 §2.4.5).
- §8.3.2, new paragraph "Reading the tables against Chapter 2": the author's weight bands (25 kg / 40 kg) and frequency bands F1–F4 (Ch. 2 §2.4.2–2.4.3), and the routine/shutdown column tied to the handling work instruction and the shutdown handling procedure.

**New citations (register IDs):**
- §8.4.3 Step 4: McLeod's narrow platform where three people may need to work during maintenance (MC15-04-025).
- §8.5.3, new paragraph "Access to inspect and repair": Antonovsky et al. pump at the bottom of a 30 m drop, quoted via McLeod (MC15-05-040, MC15-05-066). Secondary: the 2010 HFES proceedings version, as McLeod cites it; REFERENCES.md lists the 2014 *Human Factors* journal version. Reference list entry added. [CHECK] whether to cite the 2014 version once the original is read.
- §8.7.3 Step 4: Sutton, fall protection required at open accessways for hoist areas (SU17-14-012).
- §8.8.3 Step 2: Barker's checklist on block valves at relief valves car sealed or locked open (BA17-03-057; Barker §3.6 specification wording, source not named by Barker).
- §8.10.3: Barker's description of air cooler bundles, header boxes and single- vs double-pass arrangement (BA17-06-009).
- §8.14.3 Step 1: Sutton names API Standard 560 (2016) as the design standard for fired heaters (SU17-03-065, SU17-B-012); not read, not summarised. Reference list entry added.
- §8.14.3 Step 3: Barker sets furnace elevation by burner location and air preheat ducts (BA17-09-005).

### Claude's proposals added in this pass; confirm or replace

- §8.5.3 "Access to inspect and repair": "The same position that blocks the lift blocks the inspection, so reach for inspection is checked together with the removal path (Chapter 1, Rule 2)."
- §8.8.3: "With the stem vertical, the outlet leaves at the side and the space directly above the bonnet is free for the lifting point" (replaces the unverified Barker citation).
- §8.8.3: "The arrangement at least doubles the number of safety valves to be handled at that location" (spare valves).
- §8.7.3: "A hatch is an opening in a working floor" as the link to Sutton's fall protection point.
- §8.10.3 Step 2: "On a double-pass bundle the piping is broken at one header only; on a single-pass bundle it is broken at both ends, and both ends need access" (Claude's consequence of Barker's description).
- §8.14.3 Step 3: the link from Barker's elevation drivers to the burner working space under a floor-fired heater.
- §8.5.1, §8.7.1, §8.13.1: the reworded opening sentences of the sheets ("several removable parts under one tag"; "appear in large numbers on the list of removable parts of any unit"; "the items that leave as one heavy load").

### Still open (unchanged from the first draft, listed above)

All [ASK] items, anecdote slots and sources to verify in "Open items moved out of the draft" stand. In particular: the author's typical frequencies and weights per type; confirmation of every sheet rule; boundary questions OQ 2, 3, 5, 6, 9, 10 (not decided); thin sources for §8.10 drives, §8.13 and §8.14; page numbers.

## Stage 4 finalise (GhostWriter, 2026-12-07): checker findings applied

Two independent checks (sources and facts; voice, template and terms) were applied to the draft. Summary of what changed and what is now open.

### Corrections against the sources

- §8.7.3 Step 2: the long-bolt point is Sutton's on flangeless (wafer) valves only and is secondary (CCPS 2010, cited in Sutton 2017, Ch. 5; SU17-05-024). "Lug" removed from it; Barker's lug/wafer isolation point stays separate. CCPS (2010) added to the References.
- §8.7.3 Step 3: the ASTM F1166 quote is now attributed as Sutton's adapted wording ("adapted from ASTM F1166 (2013)", Sutton 2017, Ch. 16; SU17-16-009), not as ASTM's own text. References list both versions: F1166-07 (2013) para 4.2.2.14 via McLeod; F1166 (2013, adapted) via Sutton.
- §8.8.3 Step 2: full-port gate valves are Sutton's preference ("preferred"), not a requirement (SU17-19-019). The Barker §3.6 checklist now carries its caveat (specification wording, footnote 2).
- §8.8.3 Step 2: White & Smith now covers only the opening-loads point; the size list is Sutton's own (SU17-05-036).
- §8.6.3: "authorised inspectors do not check" the replacement-bundle clearance (SL12-03-006), no longer "not checked by default".
- §8.6.3: Stewart & Lewis's 25% cost figure now attributed in place ("in Stewart and Lewis's comparison"); Barker's 3.6 m stacked-exchanger maximum marked "typical practice in US units".
- §8.6.3 Step 3: Barker's list now reads "fixed structures with trolley beams, travelling gantry cranes and cranes with hydraulic bundle extractors" (BA17-06-021; add this ID to the §8.6 register list above).
- §8.5.3: "the two common casing types" removed; Barker describes horizontally split and barrel casings (BA17-08-005, -006).
- §8.10.3: Stewart & Lewis only *show* plug and cover-plate headers (SL12-02-059). The tube length now "follows from the pipeway width, as in Stewart and Lewis's typical cooler" instead of the unsourced "known as soon as the rack width is fixed".
- §8.12.3 Step 2: Sutton's pyrophoric point now carries its context (oxygen-deficient H₂S service; SU17-17-004) and attributive phrasing; inert-vessel entry also attributed. Step 4: the extension to spent catalyst is now Claude's link (listed below), not a Sutton citation.
- §8.14.3: Barker's box furnaces have horizontal or vertical tubes with a downstream convection section; circular furnaces vertical or helical tubes (BA17-09-002).
- Footnote 6: NORSOK S-002:2025 "introduces valve access requirements (clause 7.7)". Still [S]; keep under Sources to verify until the clause is read.
- Curole et al. reference aligned with Ch. 5 ("paper 10878 (as given in McLeod 2015; number unconfirmed)").

### Rules applied (voice and Editor's hard rules)

- Unsourced general claims removed: the bundle as "the item that most often decides the layout" (§8.6.1); "space beside heaters is often available for crane staging" (§8.14.3 Step 5); "the pipe above it is the nearest substitute" (§8.7.3, now "invites a hoist hung from the pipe above"); the Takeaways bullet "Light parts handled often deserve as much attention…" (replaced by "Routine removals recur for the life of the plant…", taken from §8.8.1 and §8.11.1).
- Repeated citations replaced by back-references per the author's rule (MEMORY 2026-12-07): Barker §12.10 catalyst monorail (Ch. 5); Gullo §10.2.2 centre of gravity and Dhillon jacking and hoisting points (Ch. 5); Sutton Ch. 14 hoist areas (Ch. 3); McLeod davit and light fitting (Ch. 5 §5.3.1); Dhillon "pulled out instead of lifted out" (Ch. 3). In-chapter repeats shortened: the ASTM F1166 observation in §8.9.3, McLeod's 24 in manway in §8.12.3, "crane capacity falls as the radius increases" in §8.8.3 and §8.10.3.
- Handling work instructions: no longer one per safety valve or per routine removal; "where the item is selected for one" (Chapter 7) in §8.3.1, §8.3.2 and §8.8.3. CMMS spelled out at first use (§8.8.3).
- §8.13.3 Step 2: Sutton's lock-out/tag-out steps removed (OQ 3 not decided); only the design side stays. The [ASK] OQ 3 above stands; Sutton Ch. 10 (SU17-10-040) is no longer cited in §8.13.
- §8.5.3: the extension of Sutton's turbine-plume point to all modules downwind removed (OQ 4 not decided).
- "Laydown bay" now "laydown zone" (first use glossed as the laydown bay of the compressor house); "laydown" and "laydown position" now "laydown zone"; "shop" now "workshop" in Claude's text.
- Sheet rule §8.5.2 no longer an imperative ("The part is pulled, not the machine.").
- Class ranges ("A1 to B3", "A1 to C3") replaced by explicit lists; Table 8.2 manway entry "C3 davit on the vessel, or a hinge".
- "Routine or shutdown" column: every entry now routine, shutdown, or "routine or shutdown, by project"; triggers moved to "Why it comes out" (gas turbine module, rupture disc, temporary strainer, transformer).
- Takeaways define "removable equipment part" and "shutdown handling procedure" in the bullet; the shutdown bullet now includes the permanent devices of the building (consistent with Tables 8.3 and 8.4).
- Footnotes 1, 5 and 8 now follow the paragraph that carries their marker. Two long sentences split (§8.5.5, §8.12.3). "HFE" expanded inside the McLeod quote with square brackets. "Sulfide" now "sulphide" in Claude's paraphrase.
- Term: "removable equipment part / equipment part" (author, MEMORY Terminology 2026-12-07) is used throughout; the [ASK] on "removable part" above is superseded. Ch. 2 §2.4.1 still says "removable part" until it is aligned at pickup.

### Claude's proposals, now in the text without a marker; confirm or replace (added in Stage 4)

- §8.6.1: "so it sets the space around the exchanger" (the bundle's pull space).
- §8.6.3 Plate and spiral exchangers: "The space needed is the length of the carrying bars beyond the plate pack, where plates are slid back one by one, and the space at the side of the frame for the person who handles them."
- §8.10.3: "On a plug header, each tube is reached through its own plug; on a cover-plate header, the plate is removed to expose all tube ends at once. The header type therefore decides whether tube-side cleaning is done in place … or needs a heavier part removed." (Description from general knowledge; the source only shows the two header types.)
- §8.10.3: "the length decides the crane, the rigging and the laydown zone as much as the weight does"; tube length following from the pipeway width is read from Stewart & Lewis's typical cooler (30 ft over a pipeway).
- §8.11.3 Large filters: "A filter house of this kind has many elements, changed from platforms inside or outside the house, and the elements are carried in and out along the house's access ways. Where a process filter is large, its cover is treated like a manway cover (§8.4)." Barker (BA17-08-003) says only that the filters can be very large and affect turbine orientation.
- §8.12.3 Step 4: applying Sutton's "keep pyrophoric deposits wet" to spent catalyst and internals from such services.
- §8.7.3: "a heavy valve with no lifting point above it invites a hoist hung from the pipe above" (extension of the ASTM F1166 point from standing to lifting; replaces the earlier wording listed above).
- §8.14.3 Step 5: "The spacing around a heater can serve as crane staging only if it is reserved for it."
- §8.15: the Takeaways bullet "Routine removals recur for the life of the plant…" (replaces the synthesis listed above).

### Questions added in Stage 4

- [ASK EIC] Antonovsky et al.: the quote is taken via McLeod from the 2010 HFES proceedings; REFERENCES.md says to cite the 2014 *Human Factors* journal version (56(2):306–321). Keep the 2010 secondary citation for the quote, add the 2014 version as well, or switch? The [CHECK] above stands.
- [ASK EIC] Other quotes that earlier chapters already carry in full and that are not on MEMORY's owner list (Sutton's ladder quote, Barker §5.8 removable platforming, Sutton's "pumps should not be located beneath…", Gullo's straight-line quote, Barker §6.6 "Tube bundles and both the head-and-shell covers…", Stewart & Lewis "Must be moved to an isolated area", Gullo's "weights and balances are often neglected", the eyebolt and stuck-bundle sequence): which chapter owns each? Ch. 8 keeps them in full until the EIC decides; the stuck-bundle sequence is shared by Ch. 5, 7 and 8.
- [ASK] OQ 4 (offshore pedestal cranes): §8.5.3 now ends with Sutton's turbine-plume point only.

## Source-fidelity pass (2026-12-07)

Every citation in the draft was checked against the local source texts in `references/`. Paths below are relative to `references/` (B = barker-2017-plant-layout-and-piping-design, D = dhillon-1999-engineering-maintainability, G = gullo-dixon-2021-design-for-maintainability, M = mcleod-2015-designing-for-human-reliability, SL = stewart-lewis-2012-heat-exchanger-field-manual, S = sutton-2017-plant-design-and-operations). Fault types: 1 dropped hedge; 2 invented "typical"; 3 attribution without a reference marker; 4 action for discovery; 5 dropped condition; 6 context shift; 7 quote not verbatim; 8 inference presented as the source's statement; L wrong locator. A parallel revision of this draft (Stage 4) ran at the same time; changes it had already made are not listed here.

| ID | Fault | Old sense | New sense | Source |
|---|---|---|---|---|
| p018 | 2 | Literature assigns a "typical" handling device | Assigns a handling device | B/ch03:648–671 (table, no "typical") |
| p025 | 2 | Barker's values "typical practice"; Sutton's "typical values, given as guidance" | This book treats them as one author's guidance, not rules | B/ch03 (no "typical" in §3.7); S has no such statement |
| p036 | 1 | Pressure vessels are long-lived; the original vessels remain | Often long-lived; many of the original vessels remain | S/ch03:107 |
| p388 (split from the Step 2 manway paragraph) | 4, 6, 8 | Audit of "bulk tanks"; an operator "would have had to" hang on | Bulk cement storage tanks on a jack-up drilling rig; asked how he would open it, one operator said he would wrap a leg over a rung and hang on | M/ch04:174, 182 |
| p045 | 2 | Barker's table "as typical practice" | Removed | B/ch03:648–651 |
| p047 | 8 | "Dhillon's checklist" calls for hold-open devices on large doors | His guidelines for access openings call for a device to hold large access doors securely open | D/ch05:296–309 |
| p052 | 1 | Sutton "requires" one side accessible | Should have at least one side accessible | S/ch02:612 |
| p073, p074 | 8, 7 | Barker "reproduces an operator's specification" | Barker states, in specification wording, "Maintenance access shall be provided to allow for dismantling of equipment" (verbatim); footnote: "shall" wording, no source named | B/ch03:390 |
| p075 | 7, 6 | "HFE [human factors engineering]" inserted in the quote; "an offshore project" | Quote verbatim; HFE defined outside it; deep-water projects in the Gulf of Mexico | M/ch05:206, 210 |
| p076 | 4 | Modifications "were made at the vendors" | An HFE specialist visited the vendors, audited products and, where appropriate, suggested changes | M/ch05:210 |
| p072 | 5 | Isolation valve on each pump "so that one can be shut down while the other runs" | So the valves can be tested in operation; if one pump is shut down but not leaking, the other can still run | S/ch03:605 |
| p082 | 2 | Barker's table "gives typical practice" | Gives handling devices | B/ch03:663–665 |
| p084 | 1, 5 | No equipment placed over compressors; intercoolers "must not" restrict maintenance access | Should not be located over; should not restrict access for maintenance and emergency response | S/ch02:756, 758 |
| p085 | 1 | Vendors "sometimes mount" intercoolers over the compressor | Can be mounted on and directly over by the vendor, though usually located close to the machine | B/ch08:350–352 |
| p086 | 3, 1, 6 | "Dhillon's rule that heavy units are pulled out" | The guideline (that they "can" be pulled out) is from a 1972 US DoD handbook, AMCP 706-134 (marker [3]), as cited in Ch. 3 | D/ch05:246, 262, 459 |
| p087 | 6 | "For a process plant, Sutton states" | For offshore facilities (Sutton's offshore layout list) | S/ch18:132–142 |
| p089 | 8 | "The location had a history" | The plant had a history | M/ch04:226 |
| p110 | 1, 5 | Hard deposits "are very difficult" to clean in U-bends | In a service where hard deposits might be expected, cleaning may be very difficult | SL/ch03:2280 |
| p112 | 1 | Calculating U "to see when" cleaning is attractive | To estimate when | B/ch06:242 |
| p122 | 1 | Bundles can become so fouled … even after repeated attempts | On occasion …; multiple efforts with a large machine may not prove successful | SL/ch03:2304–2306 |
| p123 | 8 | "A sequence of escalating attempts" (general method) | The sequence of attempts made on one fouled bundle | SL/ch03:2316–2340 |
| p124 | 2 | Barker's table "gives typical practice" for exchangers | Gives a handling device | B/ch03:652–659 |
| p128 | 6 | Stuck bundle pulled very slowly | Shell already cut, pulled at the bundle extractor station ever so slowly, under a very large force, to lessen stress | SL/ch03:2390–2402 |
| p129 | 2 | Footnote 3: "typical practice of one author" | One author's guidance | B/ch12:305 |
| p130 | 2 | 12 ft "as typical practice in US units" | Removed | B/ch06:156 |
| p154 | 1 | Ball and plug valves above a size "receive" gear operators | API RP 14E "suggests, as a general guideline", for manually operated valves, that they should be provided | S/ch16:226–229 |
| p161 | 3 | Wafer valves held by long bolts (CCPS 2010, cited in Sutton) | (Sutton 2017, Ch. 5); the CCPS marker belongs to the next paragraph (long-bolt fire vulnerability). The CCPS entry in the reference list now has no in-text citation: remove or reuse | S/ch05:207, 211 |
| p164 | 8 | Pipe weight "one of the main causes" of pipe stress | Among the causes | B/ch19:663–669 |
| p166 | 1 | Noncritical valves, used less than about once every 6 months, "still receive" permanent access | For example those used less than about once every 6 months (Sutton: "say"); should still have permanent access | S/ch16:251–257 |
| p168, p169 | 2 | Barker's access table "given as typical practice"; footnote 7 "typical practice" | Removed; one author's guidance | B/ch03:672–684; B/ch11:166 |
| p170 | 8, 6 | "Fatal fall from wet pipes"; Sutton "gives, adapted from ASTM F1166 (2013)" | Pipes can be wet and slippery, real potential for a fatal accident; one of the principles of human behaviour Sutton takes from ASTM F1166, a standard practice for marine systems | M/ch06:232–236; S/ch16:42, 49, 102 |
| p172 | 2 | Barker's table "as typical practice" (valves) | Removed | B/ch03:675–677 |
| p193 | 1 | Interval "is lengthened" after good shop findings, "shortened" when fouled | May be increased on observed conditions; must be decreased when heavily fouled or inoperative at the last inspection | S/ch11:446–456 |
| p196 | 5 | With verified disc integrity the interval may be increased | Where the disc isolates the valve from a particularly corrosive process and its integrity is verified | S/ch05:409 |
| p198 | 1 | Bleed valve "is fitted"; gate valves "preferred, installed horizontally"; block valves "locked or car-sealed open" | Should be installed; preferred type; should be installed horizontally so a gate falling off the stem would not block the line; must be locked open (car-sealed or locked elsewhere) | S/ch19:549–553, 561 |
| p199 | 1 | Capacity test "can be deferred" | Can sometimes be deferred | S/ch11:428 |
| p201 | 2, 3 | "Typical" inlet/outlet sizes; opening loads attributed to White and Smith | Outlet generally larger; ratios that frequently apply; Sutton's own statement that a relief valve "can" place considerable stress, with White and Smith as his reference for detail. Paragraph split (over 130 words) | S/ch05:319–325; S/bibliography:384 |
| p202 | 8 | Closed-system relief valves "in his layouts" sit on a common platform | He states they should be located on a dedicated common relief valve platform or one adjacent to the vessel, above the main relief header | B/ch05:174 |
| p231 | 8 | Variable and constant spring supports both "used where pipe weight must not transfer" | Constant supports are used where pipe weight load transfer to connected equipment is to be prevented | B/ch17:158–172 |
| p239 | 2 | Barker's table "as typical practice" (blinds) | Removed | B/ch03:676 |
| p241 | 8, 1 | Sutton "requires" small-bore connections short, braced, protected | Lists, among ways to minimise failures, attachments as short as possible, bracing, protection | S/ch04:416–442 |
| p266 | 1, 5 | Flanges and valves beneath air coolers "are minimised" | Number in hydrocarbon lines beneath an air cooler should be minimised | S/ch03:868 |
| p270, p271 | 2 | "As typical guidance" 2.5 m; footnote "typical value" | Where the cooler is above a process-unit pipe rack the clearance should be 2.5 m minimum; his guidance | S/ch03:867 |
| p275 | 8, 7 | "In the specification wording that Barker reproduces", bundles vulnerable "to fire damage" | Barker states bundles are highly vulnerable to damage within a few minutes under fire exposure; fin fans should preferably be on the opposite side of the module | B/ch03:458 |
| p295 | 6, 4 | A technician "opened" the vent plug | On an offshore production platform, attempted to open | M/ch06:318–322 |
| p317 | 6, 1 | "All internals should be removable through the hatch or manway" as a general vessel rule; inspection "is limited" otherwise | For atmospheric storage tanks; inspection may have to be limited | S/ch03:400–411; S/ch11:290 |
| p320 | L | Reactor elevation (Barker 2017, §10.4) | §10.5 Support and Elevation | B/ch10:54–70 |
| p372 | 8 | "In the specification wording that Barker reproduces" (heater spacing) | Barker states, in specification wording | B/ch03:476 |
| p390 (split) | 1 | Substations "in buildings at the edge of the process area" | Grouped in a building or MCC, which should preferably be at the edge of the process area. Paragraph split (over 130 words) | S/ch03:1493–1497 |

Checked and left unchanged (source matches): all other Barker, Dhillon, Gullo & Dixon, McLeod, Stewart & Lewis and Sutton citations in §§8.3–8.14, including Barker §3.7 rows, §5.8, §6.3, §6.5, §6.6, §7.4, §7.5, §8.5, §8.8, §8.10–8.12, §9.3–9.6, §10.1, §10.3, §10.8, §11.5, §11.8, §11.10, §12.2, §12.6, §12.10, §16.5, §2.1; Sutton Ch. 2–19 quotes (verbatim); Stewart & Lewis Ch. 2–3 quotes (verbatim; "typical air cooler" is the source's own heading, SL/ch02:1560). The beam clamp is used only at a prepared position (B3) throughout. No "lifting plan", no tool or client names.

Back-references per the owner rule: Barker §12.10 catalyst monorails and Gullo & Dixon §10.2.2 centre of gravity already pointed to Ch. 5, Sutton Ch. 14 hoist areas to Ch. 3, AMCP "pulled out" to Ch. 3. None of the other owner-list cases appears in this chapter.

Not verifiable from `references/` (unchanged): EEMUA Publication 101 (EEMUA 2013), §8.4.3; NORSOK S-002:2025, footnote 6; API RP 14E, API 560, API RP 576, ASTM F1166, Cullen 1990, Murti 2016a, White and Smith 2013 (all only as cited in Sutton; the Sutton passages were checked); Antonovsky et al. 2010 and Curole et al. 1999 (only as quoted in McLeod; the McLeod passages were checked).

Cross-chapter repeats not on the owner list (not cut; for the orchestrator): McLeod Ch. 6 davit striking a light fitting (Ch. 5 §5.3.1 and §8.4.3; proposed owner Ch. 5); Sutton Ch. 2 "pumps should not be located beneath other equipment…" (Ch. 3, §8.5.3; proposed owner Ch. 3); Stewart & Lewis bundle "Must be moved to an isolated area" with wastewater disposal (Ch. 3, §8.6.3; proposed owner Ch. 8); Gullo & Dixon App. A 4.20 straight-line removal quote (Ch. 3, §8.5.3; proposed owner Ch. 3); Barker §5.8 mixer removal space and removable platforming (Ch. 3, §8.4.3; proposed owner Ch. 8); Stewart & Lewis stuck-bundle case with the choker-cable quote (Ch. 5, §8.6.3; proposed owner Ch. 8); Barker §12.6 bundle removal load at half the bundle weight (Ch. 5, §8.6.3; proposed owner Ch. 5); Stewart & Lewis crane-supported portable bundle extractor (Ch. 4, §8.6.3; proposed owner Ch. 4); Sutton Ch. 2 ladders "should not be attached to removable items" (Ch. 5, §8.4.3; proposed owner Ch. 8); Sutton/McLeod valve criticality analysis (Ch. 2 §2.3.3, Ch. 5, §8.7.3; proposed owner Ch. 2); Barker §3.7 maintenance-requirements table (Ch. 2, per row in Ch. 8; proposed owner Ch. 2 for the table as a whole, Ch. 8 rows by item type).

## Owner back-references (2026-12-07)

Editor's cross-chapter repetition rule applied. Owners confirmed by grep of the owner's draft.md. Supersedes the "Cross-chapter repeats not on the owner list" proposals above.

- p018 — Barker §3.7 table as a whole. New: "Where the published layout literature assigns a handling device to the item type, the relevant row of Barker's table of maintenance requirements, as cited in Chapter 2, is given as a comparison (Barker 2017, §3.7)." Owner Ch. 2. Row citations by item type (p037, p045, p082, p124, p168, p172, p239, relief valves, air coolers, filters, columns, furnaces) are kept.
- p044 — cut Sutton's full ladder quote. New: "Sutton's rule that vertical ladders should not be attached to removable items such as manways, or interfere with the removal of any item, is cited in Chapter 5 (Sutton 2017, Ch. 2)." The hinged-cover ladder sentence and the Traps/Checklist lines are kept. Owner Ch. 5.
- Davit striking a light fitting (§8.4.3) — was already a back-reference; removed the Ch. 5 section number "§5.3.1" (Ch. 5 is being restructured). Owner Ch. 5.
- p084 — Sutton's pump quote turned into a paraphrase back-reference. New: "As cited in Chapter 3, Sutton states that pumps should not be located beneath other equipment, such as vessels, air fin coolers or pipe racks, so that they can be safely removed for maintenance (Sutton 2017, Ch. 2)." Compressor guidance kept. Owner Ch. 3.
- p086 — cut the Gullo & Dixon App. A 4.20 quote. New ending: "…applies to each of them, as does Gullo and Dixon's checklist item on removal along a straight or slightly curved line, also cited in Chapter 3 (Gullo & Dixon 2021, App. A, item 4.20)." Owner Ch. 3.
- p122 — cut the Stewart & Lewis "so fouled" paraphrase. New: "The case of a fouled bundle that resisted every method until its shell was cut is cited in Chapter 5 (Stewart & Lewis 2012, Ch. 3)." Owner Ch. 5.
- p123 — cut the four-step stuck-bundle sequence; kept the book's own point. New: "For the handling study, the case means that the pull space, the crane and the pulling point must be planned for a force well above the bundle's weight." Owner Ch. 5.
- p126 — cut the portable extractor quote and paraphrase. New: "The portable bundle extractor, which a large crane can position and support to remove large bundles from exchangers installed far above ground level, is cited in Chapter 5 (Stewart & Lewis 2012, Ch. 3)." Owner Ch. 5.
- p127 — cut the sentence on the shop extractor and higher-tonnage equipment (part of the Ch. 5 case); the B4 class and Chapter 3 sentences remain.
- p128 — cut Barker §12.6 and the Stewart & Lewis slow-pull / choker-cable quote. New: "Barker's bundle removal load on structures, half the weight of the tube bundle, is cited in Chapter 5 (Barker 2017, §12.6).[^3] So is the slow pull of a stuck bundle, with the risk of a broken choker cable that keeps people clear of the pull line (Stewart & Lewis 2012, Ch. 3)." Footnote 3 kept. Owner Ch. 5.
- p165 — cut the valve criticality description and the critical-valve quote. New: "Sutton's valve criticality analysis, with its critical, noncritical and nonoperational categories and permanent access without ladders or scaffolding for critical valves, is cited in Chapter 2 (Sutton 2017, Ch. 16)." Owner Ch. 2.
- p166 — cut McLeod Ch. 5 ("most widely used human factors design analysis techniques"); noncritical/nonoperational access detail kept (Ch. 2 does not tell it).
- Dhillon Ch. 7 centre of gravity / jacking points: only one citation in Ch. 8 (§8.10, "as cited in Chapter 5"), already a back-reference. The other mentions (Traps, Interfaces, Checklist) are the book's own requirements and stay.
- Kept in full (Ch. 8 owns): Stewart & Lewis "More difficult to remove bundles"; isolated cleaning area / wastewater; Barker §5.8 mixer removal space.

### Ladder and isolation rule (author, 2026-12-07)

- p168 — added after Barker's ladder acceptance: "Where the valve or instrument is removed and carried, a ladder serves bolting access and isolation only; the removal needs a platform, stairs or another aid (Chapter 5)." (Editor's sentence.)
- p236 — added the W1 rule once in the chapter, where blind and spade access is discussed: "Isolation from a ladder is acceptable only where every blind, spade or part handled is within weight band W1, up to 25 kg for one person (Chapter 2); a heavier blind needs a platform or another aid (Chapter 5)." Vessel blinding points (p043) already refer to §8.9.
- Checked for contradictions: p043, p233–p241 require blinding from grade, platforms or walkways; Traps "cover unbolted from a ladder", "valve reachable only from a ladder", "parts passed down ladder by ladder" describe faults. Open point for the author: p166 (Sutton) accepts for noncritical valves "a small platform at the top of a fixed ladder, with space for … tools and parts", which implies parts carried up a fixed ladder to the platform.

## Close-copy fixes (2026-12-07)

A mechanical scan found unquoted runs of 9+ words identical to the source texts. Each was turned into a marked short quote or a genuine paraphrase; citations unchanged.

- p388 (McLeod 2015, Ch. 4) — first sentence paraphrased ("an audit of a jack-up drilling rig whose bulk cement storage tanks had no work platform under the inspection manway"); the operator's answer is now a verbatim quote: "wrap a leg over a rung and hang on with one hand while loosening the dogs on the manway cover with the other hand" (the earlier near-copy had shortened the source wording).
- p043 (Sutton 2017, Ch. 9) — paraphrase: "the blind goes on the flange nearest to the vessel, tank or other equipment concerned".
- p052 (Sutton 2017, Ch. 2) — paraphrase: "should be reachable on at least one side from a road or accessway".
- p072 (Sutton 2017, Ch. 3) — paraphrase: valves "tested while the plant runs normally"; "a pump that must be shut down although it is not leaking can be isolated while its partner stays in operation".
- p075 (McLeod 2015, Ch. 5) — framing paraphrased ("deep-water Gulf of Mexico projects"); the Curole et al. quote is unchanged.
- p084 (Sutton 2017, Ch. 2) — paraphrase: "vessels, air fin coolers, pipe racks and other equipment should not be placed above pumps"; intercoolers "should not obstruct access for maintenance or for emergency response".
- p085 (Barker 2017, §8.11) — paraphrase: "the vendor can mount intercoolers on the compressor, directly above it, although they are usually placed close to the machine".
- p086 (AMCP 706-134, cited in Dhillon 1999, Ch. 5) — paraphrase: "The design guideline to make heavy units removable by pulling rather than by lifting".
- p110 (Stewart & Lewis 2012, Ch. 3) — paraphrase, "might" and "may" kept: "where hard deposits might be expected inside the tubes, the 180° bends may be very difficult to clean".
- p112 (Barker 2017, §6.6) — paraphrase: "can be cleaned without removal, by rodding or with high-pressure water or steam".
- p119 (Sutton 2017, Ch. 4) — paraphrase: "the tube-side blinds of shell-and-tube exchangers should not be placed at the flanges of the exchanger itself".
- p126 (Stewart & Lewis 2012, Ch. 3) — paraphrase: "to take large bundles out of exchangers mounted high above grade".
- p131 (Stewart & Lewis 2012, Ch. 3) — paraphrase: "the cleaning area must allow the wastewater to be disposed of properly".
- p162 (API RP 14E 2000, cited in Sutton 2017, Ch. 5) — paraphrase: "unsuitable as the main block valves of vessels and tanks".
- p198 (Sutton 2017, Ch. 19) — paraphrase of the bleed valve and gate valve sentences: "Between the block valve and the relief valve, a bleed valve should be fitted. The preferred block valve is a full-port gate valve, and it should be installed horizontally: a gate that came loose from its stem would then not close off the line."
- p223 (Sutton 2017, Ch. 2) — paraphrase with the list reordered: "should leave room to maintain or remove tube bundles, shell and channel covers, valves and in-line instruments, particularly where cranes are used".
- p270 (Sutton 2017, Ch. 2 and Ch. 3) — paraphrase: "the only equipment placed directly beneath air-cooled exchangers should be equipment belonging to the exchanger system"; the number condition is now a quote: clearance from the lowest part of the cooler to the top pipe "2.5 m minimum".
- p275 (Barker 2017, §3.6) — paraphrase, "preferably" kept: bundles "highly vulnerable to fire, which can damage them within a few minutes"; fin fans "should preferably go on the far side of the module from any fire source".
- p317 (Sutton 2017, Ch. 11) — paraphrase, "may" kept: "taking out catalyst packing, demisters, trays, manways and other removable internals … where they stay in, the inspection may be restricted to what can be seen through a manway or nozzle".
- p318 (Barker 2017, §10.3) — list regrouped: "catalysts and inert materials, bed supports and screens, and inlet baffles and outlet connectors".
- p390 (Sutton 2017, Ch. 3) — paraphrase: "preferably placed at the edge of the process area".
- p367 (Barker 2017, §9.4) — paraphrase, "usually" kept: "burners in the wall, the roof or the floor heat the process streams, which usually flow in vertical tubes".
- p370 (Barker 2017, §9.6) — paraphrase: "where an induced draft fan is needed, the platforms should be designed to allow adequate operation and maintenance".
- p372 (Sutton 2017, Ch. 2) — paraphrase: "where a neighbouring vessel is to be entered for maintenance with the heater in operation".

## Research consistency fixes (2026-12-07)

Editor's consistency points applied to Ch. 8 against Ch. 5 research ("Tube bundle extractors and bundle transport", "Part C sources", "Blind (line blank) weights and the ladder limit") and the MEMORY.md decision log. Ch. 5 owns bundle extractors; Ch. 8 keeps back-references.

| ID | Before (sense) | After (sense) | Research item |
|---|---|---|---|
| p118 | Pull space runs for at least the bundle length and "includes the extractor" | At least the bundle length, or the (longer) extractor length where one is used (Chapter 5); trimmed to 123 words | Ch. 5 research §2 "Pull space = extractor length, not bundle length" [V] |
| p123 | Pull space, **crane** and pulling point planned for a force well above bundle weight (implied the crane takes the pull) | Pulling point and reacting support planned for that force; API 660 (2001) 4.11.3 lugs "at least 150% of the bundle weight" and 4.3.1 fixed support 150 % longitudinal force, with [CHECK: API 660 edition; 2001 superseded]; crane planned for the weight it carries, not the pull | §2 Pulling provisions, Support loads [V]; §4 Force limits [V]; [B1] crane carries weight |
| p129 (fn 3) | Design load set by structural engineer "with the extractor's maximum force from the extractor data" | Barker's half-weight is not a basis for the fixed support (API 660 4.3.1, 150 %, [CHECK] edition); pull limited by the exchanger and supports, not the extractor rating (Chapter 5) [CHECK: inference in Ch. 5 research] | §2 Support loads [B]: "set the pull limit from the exchanger and its supports"; §4 [B] |
| p135 | Crane carries "the extractor and the bundle together" | Extractor, bundle and rigging, for the whole cycle; combined hook load (Chapter 4; Chapter 5) | §2 Hook load [B] bundle + extractor + frame + rigging; extractor on the hook for the whole cycle [V] |
| p142 | Checklist: "combined load of crane-supported extractor and bundle" | "hook load of crane-supported extractor, bundle and rigging" | as p135 |
| p167 (fn 6) | NORSOK S-002:2025 clause 7.7 cited bare | + [CHECK: NORSOK S-002:2025 clause] | Part C §2: S-002:2025 text not read; clauses not found |
| p031 (vessel table, row "Nozzle blinds") | "Blind weight per size and rating" | "Blind weight about, per size and rating; vendor drawing governs" | Blinds: weights indicative only; vendor drawing / line blank data sheet governs |
| p216 (Table 8.7 blind row) | "By size and pressure rating" | "About, by size and pressure rating; vendor drawing governs" | as above |
| p238 | Blind weight "follows from its size and pressure rating" | Known only approximately from size and rating; vendor drawing or line blank data sheet governs | as above |
| p385 (Takeaways) | "Indicative tables for valves, spools and blinds" (implied a blind table) | "Indicative weights for valves, spools and blinds" | No NPS-by-class blind table pending author confirmation |
| p387 (References) | API 660 not listed | Added API Std 660, 2001, 6th ed., with [CHECK: API 660 edition; 2001 superseded] | §0 standards read locally |

Checked, no change needed:
- Ladder rule (p166, p168, p236) already states the author's W1 rule (isolation from a ladder only where every blind, spade or part is within W1, up to 25 kg). No ISO 14122-4 citation in Ch. 8.
- No NPS-by-class blind weight table in Ch. 8, so no [ASK] placeholder was needed. If one is added later, it needs the author's confirmation that the full spectacle blind governs.
- No multi-leg sling passage implies equal sharing between legs (p268 names a spreader or lifting beam for long air cooler bundles only). The LEEA COPSULE qualifier was not needed.
- No offshore container, BS EN 12079-1 or 25,000 kg reference in Ch. 8. Catalyst "containers" are not offshore containers.
- Pre-existing paragraphs over 130 words, not touched by this fix: p024, p168, p205, p262. Left for the next revision.
- Splits before CQA (2026-12-07): p024, p168, p205 and p262, each split at a natural break with new IDs. The wording is unchanged, including the 25 kg wording, which waits for the author's terminology ruling.

## Terminology unit (2026-12-07)

Author's terminology rulings of 2026-12-07 (MEMORY.md decision log) applied to the draft. Earlier entries in these notes quote the old wording as a record and are not changed.

Ruling 1, W1 "below 25 kg":
- p024 — "A part up to 25 kg is handled by one person, a part above 25 kg up to 40 kg by two persons" → "A part below 25 kg is handled by one person, a part from 25 kg up to 40 kg by two persons". W2 upper wording kept.
- p166 — "Where a part heavier than weight band W1 (up to 25 kg) is removed" → "Where a part outside weight band W1 (below 25 kg) is removed".
- p236 — "within weight band W1, up to 25 kg for one person" → "within weight band W1, below 25 kg for one person".

Ruling 2, selection depends on frequency:
- p396 (new, split from p023 to stay under 130 words) — "The method selected in the lifting matrix depends on frequency. For frequent activities a fixed solution is always preferred when possible; otherwise the top-ranked method, permanent or portable, is selected (Chapter 2)." p023 unchanged.

Ruling 3, 3.5–5 t band: Ch. 8 does not describe this band anywhere. No change.

Ruling 4, "lifting beam" = below-the-hook spreader only:
- p202 — "A davit or a lifting beam on that platform can serve all the valves on it" → "A davit or a monorail beam on that platform …" (fixed on the platform, so structural sense; p204 already names a short monorail).
- p344 — "a crane runway, a lifting beam or a staging area" → "a crane runway, a monorail beam or a staging area" (a handling facility of the building; read as structural). Uncertain: if the spreader was meant, revert.
- p178 (Traps, valves) — "The lifting points and beams are fixed" → "The lifting points and the steel that carries them are fixed" (avoids reading "lifting … beams").
- p385 (Takeaways, "Weights are needed early") — "let lifting points and beams be designed" → "let lifting points and the steel that carries them be designed".
- p383 (Checklist 8.14) — "Lifting point or beam near heavy burner bodies" → "Lifting point or prepared beam-clamp position near heavy burner bodies" (matches p374: B3 or C1).
- Kept: p268 "spreader or lifting beam" for long air cooler bundles and p282 (Checklist 8.10) "spreader or lifting beam for long bundles" (below-the-hook sense). "Trolley beam" (Barker's term, p082, p125, p318; also p270 "a monorail or a trolley beam") kept: not "lifting beam".

Ruling 5, access for frequent work (Ch. 5 §5.4.2.1 owns the hierarchy; pointed to, not restated):
- p395 (new, §8.11.3 after p298) — "**Access for the element change.** Where the element change at one filter recurs more often than once a year, the reach comes from the design: grade or a permanent platform sized for that frequency, with room for the person, the cover and the element. Scaffolding is not the planned access, and a mobile aid is only the fallback set out in §5.4.2.1."
- p305 — "Layout places filters at grade or on platforms" → "Layout places filters at grade or on permanent platforms sized for the element change frequency".
- Checklist 8.11 (p308) — new line "☐ Permanent access (grade or fixed platform) where the element change recurs more often than once a year".
- p167 (footnote 6, Sutton's valve access categories) — added "Work at one place more often than once a year gets its reach from the design, whatever the valve's category (Chapter 5)." Sutton's scheme accepts mobile platforms, lift cages or scaffolding for nonoperational valves (p166); the footnote keeps that from reading as normal access for frequent work.
- Checked, no change: valves (p175, Traps p178: scaffolding shown as the fault), safety valves (platform access; trap "every test begins with scaffolding or a crane"), instruments (reachable for calibration), air coolers (drives get permanent access and a platform), vessels (blinding without scaffolding), piping (Rule 9). No MEWP mention in Ch. 8; no text ranks scaffold above a MEWP. Barker's "access from temporary facilities" for isolation valves (p175) is a cited source statement and kept.

## CQA pre-check fixes and rulings (2026-12-07)

Findings of `qa/ch08-report.md` (pre-check on the 20:49:29 version, line numbers mapped to IDs after the terminology unit) and the author's rulings of 2026-12-07 on ladders, the manual handling source and the philosophy owner. Quotes and source wording checked against `references/`.

R1, ladder rule (fixed ladders; book-wide wording, Ch. 5 owner):
- p166 — rewritten. Sutton's noncritical/nonoperational access paraphrased (close copy "space for the necessary personnel, tools, and parts" and "mobile platforms, lift cages, or scaffolding … (but not portable ladders)" removed); the sentence implying that parts within W1 may be carried on a ladder is removed. Ends by pointing to the book's rule in p397.
- p168 — "accepts a ladder" → "accepts a fixed ladder"; the rule sentence moved into new p397.
- p397 (new, split from p168) — the book rule: "A fixed ladder serves bolting access. It is not acceptable when the valve, the instrument or any other equipment part is carried, with one stated exception: isolation, where every blind, spade or part is within weight band W1, below 25 kg (Chapter 5)." Adds that portable ladders are not a means of access in this book (author's ladder-scope ruling).
- p236 — Sutton's blind location paraphrased with his hedge ("He advises placing … from grade, a platform or a walkway, and not in vertical pipes"); the W1 sentence moved to p237 (p236 was 135 words).
- p237 — departure stated as Ch. 5 p129 does for Barker: "This book departs from Sutton on one point. A fixed ladder is also accepted for isolation, where every blind, spade or part is within weight band W1, below 25 kg (Chapter 2; Chapter 5). A heavier blind needs a platform or another aid."
- Checked, no change: p044 (Sutton's vertical ladders, cited in Ch. 5), traps p055, p178, p330 and checklist p212 show ladder access as the fault. No portable ladder is offered anywhere in Ch. 8.

R2, SWL basis (heaviest part plus hoist and rigging; no margin figure):
- p204 — "its rating is set by the heaviest valve with its flanges" → "Its rating covers the heaviest valve with its flanges, plus the hoist and the rigging (Chapter 5)."
- p212 (Checklist 8.8) — "…with flanges and disc holder, plus hoist and rigging".
- p099 — padeyes, monorails and runways "rated for the heaviest removable equipment part plus the hoist and the rigging".
- p280 — lifting points or monorail above the motors "rated for the heaviest motor or fan part plus the hoist and the rigging".
- Not changed: overhead travelling crane ratings (p094, p101, p354, p358), where the hoist is the crane's own. For EIC: say whether "with its rigging" should be added there.

Hedges:
- p151 — "tends to become permanent" → Sutton's words quoted: forbid bypasses because of "a temptation to turn this temporary operation into something more permanent" (Ch. 10, verified). Last sentence shortened to keep the paragraph at or below 130 words.
- p323 — "must be open to atmosphere" → "Sutton states that it must then be given another means of pressure relief, or should be open to the atmosphere."
- p270 — "sets the clearance … at" → "states that the clearance … should be "2.5 m minimum"".
- p367 — "names API Standard 560 as the design standard" → "notes that API Standard 560 provides guidance on the design and operation of fired heaters".

Inferences:
- p198 — "specification wording that he reproduces (footnote 2)" removed: "A checklist question in Barker's §3.6 covers the same point".
- p043 — the pressure-test citation (Sutton Ch. 9, "Installing Blinds") replaced by his isolation guidance in Ch. 10: the correct location of a blind is "usually the flange closest to the equipment being worked on" (quoted, verified). Inference to the vessel marked "normally".
- p324/p398 — Murti attribution limited to the "many practical problems" point; the split-flange advice attributed to Sutton. Paragraph split (138 words): new p398 from "Barker places tower manways".
- p156 — attributed to Franck and Meixner and back-referenced: "Franck and Meixner's observation that weights and balances are often left until late in design is cited in Chapter 3 (Gullo & Dixon 2021, §3.11)." The unmarked 12-word run flagged by the scanner is gone.
- p344 — presented as the book's reading: "This book reads the handling facilities of a large motor as among those facilities, although the example does not name them".

Copying (reworded into paraphrase):
- p047 Dhillon Ch. 5 — "include a hold-open device for large access doors, which could otherwise close and cause damage".
- p202 Barker §5.6 — "He recommends a relief valve platform shared by the closed-system valves, or a platform next to the vessel, and in either case requires the valves to sit above the main relief header so that no pockets form."
- p221 Sutton Ch. 4 — "a welded joint cannot be taken apart, while a flange lets the pipe be opened without cutting or welding and, for that same reason, is a possible source of leaks".
- p266 Sutton Ch. 3 — "hydrocarbon lines under an air cooler should carry as few flanges and valves as possible".
- p241 Sutton Ch. 4 and Ch. 19 — both sentences reworded (fatigue and mechanical damage, keeping them short, bracing, out of harm's way; a valve torn from its pipe by a person working on it, usually where corrosion has weakened the joint).
- Borderlines: p036 (Sutton Ch. 3, refineries), p081 (Sutton Ch. 4, blinds at rotating equipment), p119 (same Sutton bullet, exchangers), p131 (Stewart & Lewis wash-water disposal; the quoted "Must be moved…" kept), p166 (above), p256 (Barker §6.3, air cooler location), p369 (Stewart & Lewis hot spots and tube metallurgy). p125 see owners.
- p243 — own attribution for each Sutton point (Ch. 10); "turnaround" written as "shutdown" in the paraphrase (book term).

Owners and repetition:
- p130 — Barker §12.10 quote replaced by "is cited in Chapter 5 (Barker 2017, §12.10)".
- p125 — Barker §6.6 quote and device list replaced by a back-reference to Chapter 5 (EIC, fifth owner list: Ch. 5 owns it); the item point kept: a device fixed at the exchanger is a candidate beside the mobile crane, compared in the lifting matrix.
- p073 — Barker §3.6 "Maintenance access shall be provided…" quote replaced by "is cited in Chapter 6" (EIC, fifth owner list: Ch. 6 owns it). Footnote 2 (p074) kept.
- p116/p223 — Sutton Ch. 2: the fuller paraphrase kept in p223 (piping); p116 shortened to a back-reference "(§8.9.3; Sutton 2017, Ch. 2)".

References and editorial:
- References: CCPS (2010) removed (uncited); "ASTM F1166-07 (2013), para 4.2.2.14, cited in McLeod (2015)" removed from the standards line (the text cites F1166 only via Sutton).
- p090 — ellipsis added at the end of the Antonovsky quote (verified against McLeod Ch. 5).
- p051 — "(Gullo & Dixon 2021, App. A, item 4.84)" (verified).
- p031, p216 — weight cells: "Approximate, from size and (pressure) rating; vendor drawing governs".

Author rulings (2026-12-07):
- Ladders: applied above (fixed ladder named wherever the rule is stated; portable ladders never offered).
- Manual handling source: Ch. 8 cites no source for W1 itself; W1 is referred back to Chapter 2 (p024, p391, p237). No kg figure attributed to OHSAS 18001 or ISO 45001; none of HSE, NIOSH or EN 1005-2 is cited in Ch. 8. No change needed.
- Philosophy owner: Ch. 8 does not say who issues the Mechanical Handling Philosophy (p003, p025, p167 refer to §7.1 only). No change needed.

CQA S1 (filter interval, p291): the 6-month filter cover removal is the Ch. 2 §2.5 example, labelled "as illustrative values"; it is not presented as a rule. No change.

Checks: stylecheck shows only [CHECK] markers and the spelling count (American forms are "Defense" in the DoD title, "defense" inside the Barker quote and "flow meter": false positives). Close-copy scanner: hits only in the References list. No paragraph over 130 words. `review/desk.py ids ch08`: p397 and p398 added.

### Coordinator additions (EIC/author, 2026-12-07)

1. API 660 skid bars:
   - p120 now ends with: "So is the sliding surface of a heavy bundle: API 660 requires a continuous sliding surface on every removable bundle heavier than 12,000 lb (5450 kg), to ease its removal; where skid bars form it, they are welded to the transverse baffles and support plates (API 660, 2001, 4.6.6.1) [CHECK: API 660 current edition]." p120 is now 130 words.
   - Checklist 8.6 (p142) has a new line: "Continuous sliding surface (skid bars) on removable bundles above 5450 kg (API 660)".
   - Wording checked against `references/api-660-2001`: 4.6.6.1 requires a *continuous sliding surface*; skid bars are one way to form it ("If skid bars are used…"). So the text does not say that skid bars themselves are mandatory. EIC to note for other chapters.
2. Air cooler belt-check MEWP example: Ch. 8 never contained it. The air cooler sheet names belts only as drive parts (p255 table). Ch. 8 has no cherry picker, MEWP or mobile scaffold tower mention, so no change.
   - p395 says only that "a mobile aid is only the fallback set out in §5.4.2.1". It names no device and defers to Ch. 5, so I kept it.
   - p170 reports McLeod's "mobile platform or steps" as source wording. Kept.

Checks after these additions: stylecheck clean apart from the known false positives; copy scanner hits only in References; no paragraph over 130 words; no new IDs.

### EIC rulings (2026-12-07, after the skid-bar and belt-check items)

1. Overhead travelling crane rating: the rated capacity covers the part and its rigging. The hoist is part of the crane.
   - p094 — "its rating is set by the heaviest part it must lift with its rigging, which is usually a casing half or a rotor and not the complete machine; the hoist is part of the crane."
   - p101 (Checklist 8.5) — "Overhead crane rated for the heaviest removable equipment part with its rigging, from vendor data".
   - p354 (Traps 8.13) — "The motor with its rigging is the heaviest load, and the crane cannot lift it."
   - p358 (Checklist 8.13) — "Overhead crane rated for the heaviest part with its rigging, motor included".
2. p397 — the statement "Portable ladders are not a means of access in this book." is replaced by a back-reference: "For portable ladders, see Chapter 5."
3. Owners confirmed by EIC: Barker §6.6 → Ch. 5 (p125 refers back) and Barker §3.6 → Ch. 6 (p073 refers back), as already applied. No further change.

Checks: `desk.py ids ch08`, no new IDs; stylecheck only the known false positives; copy scanner hits only in References; no paragraph over 130 words.

## CQA return fixes (21:05:29 version)

Report: qa/ch08-report.md, full review of draft 21:05:29. Delta only; no other ID touched. Draft now 21:12:31, 398 IDs, none added or reused.

- **B1 p198** — Sutton's 14-word bullet (sutton ch19:557) paraphrased: "Each block valve is secured open for as long as its relief valve is in use; elsewhere he names car sealing as the alternative to the lock." Locator unchanged (Sutton 2017, Ch. 19).
- **B2 p398** — hedge restored with Barker's wording: "Barker usually places tower maintenance access (manways) in the bottom, intermediate and top sections" (barker ch11:98–100, "the usual locations").
- **M1 p142** — checklist line now: "Continuous sliding surface on removable bundles over 5,450 kg (12,000 lb); skid bars are one way to form it (API 660) [CHECK: current edition]".
- **M2 p120** — "5,450 kg (12,000 lb)". Paragraph is 130 words.
- **M3 p396** — "For activities in band F1, more often than once a year, a fixed solution is always preferred when possible".
- **M4 p083, p269** — "the most frequent removal(s)" (F1-only ruling; pump motor is F2 in Ch. 2 Table 2.4). Fan motors at F1 stay for the author to confirm, if he wants it.
- **M5 p090** — "McLeod reports … (McLeod 2015, Ch. 5, reporting Antonovsky et al. 2010)". The quoted words are McLeod's text (mcleod ch05:282). Note: in the source the passage is set off and followed by "Ref. [13], p. 1298", so it may be McLeod quoting the study; the new attribution is right either way.
- **M6 p156** — "[ASK: author to confirm]" after the double block and bleed two-actuator clause (weight-table convention from the author's tool, notes :153).
- **M7 p101, p354, p358** — "overhead travelling crane" in all three.
- **M8 p397** — "carried up or down"; departure from Barker stated: "This departs from Barker's table, which excludes the fixed ladder for blinds of any weight (Barker 2017, §3.7); this book allows blinds within W1 (Chapter 5)."; last sentence now "A portable ladder is never a handling or access solution (Chapter 5)."
- **M9 p216** — "(Chapter 1, Rule 8)".
- **S1 p116** — Barker run reworded: "his checklist for exchanger piping asks for room to take off the channel heads and shell covers".
- **S2 p367** — "[ASK: author to confirm burner withdrawal direction]" added.
- **S3 p167** — "is reported to contain valve access requirements (clause 7.7)", [CHECK] kept.
- **S4** — Ch. 6 item (§3.5–3.6 → §3.6), for EIC pickup; not a Ch. 8 change. p073 already says §3.6.

Checks: `desk.py ids ch08` — 398 IDs, no duplicates, none new. Stylecheck: only [CHECK]/[ASK] markers and the known spelling flags ("meters" in "flow elements and meters", p160; "organizational" in a reference title), both pre-existing. Copycheck: hits only in References (p387). Edited paragraphs all ≤130 words (p120 = 130).

- p096 (CQA suggestion, after PASS 21:12:31): "An overhead crane" → "An overhead travelling crane"; also "the frequent removal" → "the most frequent removal" (F1-only ruling, as M4).

## Havtil stair-ladder guideline (2026-12-07)

- EIC task: back-reference to Ch. 5 (p105, Sutton's ramps > stairs > ladders and Havtil's guidance to §13 preferring stair ladders over vertical ladders for permanent solutions). Ch. 8 does not compare stairs with ladders as a preference; its ladder paragraphs (p166, p397, p168, ladder rule for valves and blinds) already point to Chapter 5, p397 three times. Another "(Chapter 5)" would add nothing; draft not changed.

## New-direction unit (author-practice rework, unit 6 of 9), 2026-12-08

Backup before the unit: scratchpad `ch08-pre-newdir.md` (draft mtime 2026-12-07 21:14:27, 398 IDs, 28,465 words). After: 303 IDs, about 18,100 words (sheets about 900–1,700 words each including their tables and forms; prose 600–1,300).

**What changed.** Rewritten from the author's practice (practice documents and tool practice in research.md, MEMORY rulings); literature digest prose cut to end-of-sentence citations where a source supports, adds a number or marks a departure. Per-sheet template is now VOICE's short one: Where we end up → The rule → How we get there (guideline lists by step) → Traps → Checklist (form). The 11 per-sheet "Back to the drawing board" sections are replaced by one chapter-level §8.15 with Table 8.15 (asks by discipline). Takeaways move to §8.16. Weight column dropped from the sheet tables (one rule in §8.3.2). New §8.3.4 (blind purposes, the chapter's one statement), §8.3.5 (form header and sign-off), Table 8.3 (project values from the author's studies, flagged). Figure 8.1 (old, a table) renamed Table 8.1; tables renumbered so that each sheet's table carries its section number (Table 8.4 … 8.14).

### Critique → ID table

| Critique / CQA item | Fix | IDs |
|---|---|---|
| BLOCKER: no typical weights; "vendor data" 44× | §8.3.2 states the indicative-then-vendor rule once; Table 8.3 gives project values from the author's studies, flagged `[CHECK: author, project values]`; Eq. 8.2/8.3 give early weights for spools and blinds; "vendor data" now rare | p023, p025, p399, p400, p448–p453 |
| BLOCKER 7a: blind location contradictory (vessels vs pumps/exchangers) | Two purposes defined once (entry isolation: nozzle flange, Sutton Ch. 10; removal isolation: nearest flange not broken for the removal, Sutton Ch. 4); each sheet names which applies | p402–p405 (§8.3.4); p042, p078, p116, p161, p197, p266, p294, p321, p447; checklists C8.4.8, C8.5.3, C8.6.5, C8.9.6 |
| MAJOR 7b: air cooler drives "at the top" vs "between cooler and rack"; API 661 not cited | Draught type and drive position set out (forced: drive below; induced: drive on fan deck or below with long shaft) with handling meaning of each; API 661 (2002; check current edition) 7.3.1.5, 7.3.6.1; Figure 8.3 | p256, p258, p260, p458, p459, p266, p268, p461, p273, p462, p277, p282/p464 |
| MAJOR: sheets 7–10 pages, Sutton/Barker digest | Sheets cut to guideline lists; literature down to citations (sheets ~900–1,700 words incl. tables and forms) | all sheets |
| MAJOR: no worked case (bundle pull) | Eq. 8.1 worked on E-205 (8.7 m); Eq. 5.6 applied to E-205 (132 kN); Eq. 8.2 spool on E-205's 8 in line (111 kg) | p425–p428, p429, p448–p450 |
| MAJOR: missing types (compressors, turbines, gearboxes, packages…) | Folded into §8.5 from the author's studies (turbine, gearbox, generator, enclosures, sheds); no new sheets. See author questions | p065, p069, p082, p093 |
| MINOR: transformers "usually not serious" | Dropped | p345 retired |
| MINOR: Piper Alpha 167 | Number dropped; case kept in one sentence | p440 |
| MINOR: imperial first | SI first throughout; most imperial values removed | — |
| Critique: 23 × "cable tray", 17 "cited in Chapter N" deferrals | Deferrals replaced by one-line pointers to owners; cable tray kept only where it is the obstruction | — |
| Repetition 8a: access rule restated | Pointer "§5.4.2.1" only | p165/p435, p273/p462, p298/p467 |
| Owners: lifting matrix and W1 (Ch. 2), access rule (§5.4.2.1), as-built (§6.4.10), seven phases (Table 1.1) | Pointers | p015, p024, p396, p485 |
| CQA M-items (F1 ruling, overhead travelling crane, ladder wording, SWL) | Kept: F1 above W1 (p396); "overhead travelling crane"; ladder rule with exception (p405); SWL per Eq. 5.1 | p396, p405, p045, p202 |
| Coordinator (a): p237 "departs from Sutton" | Paragraph retired; the one statement (p405) names only Barker §3.7 and points to §5.4.3.2 | p237 retired, p405 |
| Coordinator (b): p055 trap read as banning bolting from a ladder | Trap reworded: bolting from a fixed ladder is acceptable; holding and carrying the cover from it is not | p055 |
| Abbreviations | Expanded at first use: PSV, CMMS (also LTS/STL); designations API kept; HFE, AMCP, ASTM, RP, ANSI, NORSOK, EEMUA no longer used | p015, p187, p205 |
| Checklists as forms | 11 forms C8.4.x–C8.14.x with Y/N/NA, evidence, remark; header and sign-off once in §8.3.5 | p406–p410 and one table per sheet |

### Retired IDs (184)
p017 p018 p019 p020 p021 p037 p038 p039 p040 p041 p043 p044 p046 p047 p048 p049 p051 p052 p056 p057 p058 p070 p071 p072 p073 p074 p075 p076 p077 p079 p080 p081 p083 p084 p085 p086 p087 p088 p089 p090 p092 p094 p097 p098 p099 p111 p112 p113 p114 p115 p117 p118 p119 p120 p121 p122 p123 p125 p126 p127 p128 p129 p130 p132 p133 p134 p138 p139 p140 p152 p153 p154 p155 p156 p157 p158 p159 p160 p162 p163 p164 p166 p167 p168 p169 p170 p171 p172 p173 p175 p179 p180 p181 p193 p194 p195 p196 p198 p199 p200 p201 p203 p204 p209 p210 p222 p223 p224 p225 p226 p227 p229 p230 p231 p232 p233 p234 p235 p236 p237 p239 p240 p241 p243 p247 p248 p249 p261 p262 p263 p264 p265 p267 p269 p270 p271 p272 p275 p278 p279 p280 p292 p293 p295 p296 p297 p299 p304 p305 p306 p318 p319 p320 p322 p323 p325 p327 p331 p332 p333 p345 p347 p348 p350 p355 p356 p368 p369 p370 p372 p373 p375 p380 p381 p388 p389 p390 p391 p392 p393 p394 p395 p397 p398

### New IDs (89)
p399–p487 (Table 8.3; §8.3.4; §8.3.5 form header/footer; one guideline list per step where the step lead kept the old ID; Eq. 8.1–8.3 and their symbol paragraphs; Figures 8.1–8.3 captions; the 11 checklist form tables; §8.15).

### Equations
- **Eq. 8.1** pull space length $L_{ps} \ge \max(L_b, L_x) + L_w$ (p426). `[CHECK: author, formula]`. Worked E-205: $L_b$ 6.0 m, $L_x$ 7.7 m, $L_w$ 1.0 m (illustrative) → 8.7 m.
- **Eq. 8.2** spool mass $m_s = m'_p L_p + n_f m_f + m_i$ (p449), from the author's pipe weight check practice. `[CHECK: author, formula]`. Worked: 42.6 × 1.2 + 2 × 30 = 111 kg → W3.
- **Eq. 8.3** spade mass $m_{bl} \approx \rho (\pi/4) d^2 t$ (p452). `[CHECK: author, formula]`. Worked: 0.27 m × 0.02 m → 9.0 kg (W1); 0.38 m × 0.03 m → 26.7 kg (W2, not from a ladder).
- Eq. 5.6 applied to E-205: 1.5 × 9.0 × 9.81 = 132 kN (p429), as in Ch. 5 §5.5.

### Cross-chapter finding (for EIC; not edited here)
- **Ch. 2 p042 (Table 2.x row E-205):** "Pull space 7 m" with a bundle extractor. Ch. 5 says the extractor sets the pull space, and the shortest crane-suspended extractor cited there is 7,710 mm; Eq. 8.1 gives 8.7 m with illustrative values. Either Ch. 2's 7 m is revised, or E-205's bundle and extractor values are fixed so that both chapters agree.

### Removed slots
- No `[ASK: anecdote]` slots were in the pre-unit draft; none removed. The two `[ASK: author to confirm]` markers (burner withdrawal direction, old p367; double block and bleed actuators, old p156) are now `[CHECK: author, burner withdrawal direction]` (p479) and dropped with p156 (the weight-table detail is no longer in the text).
- New `[ASK]`: stack-section set-down (p481 area): vertical, on a wheeled surface, or both and in which order (research U5-104).

### Citations kept (register IDs)
SU17-10-027 (blind at the flange closest to the equipment); SU17-04-031 (blinds not at rotating equipment / tube-side flanges); SU17-04-030, SU17-04-032 (horizontal blinds; platforms for regular blinds); SU17-10-029 (hundreds of blinds at a shutdown); SU17-02-029 (minimum dismantling of piping); SU17-05-002, SU17-05-029 (bypass; clearance above actuator); SU17-11-023, SU17-11-024 (relief valve testing; 10-year maximum); SU17-19-017, SU17-19-019 (block valves under relief valves); SU17-11-005 (Piper Alpha); SU17-03-023 (internals through manway); SU17-03-032 (suction strainer); SU17-19-021 (relief during change-out); BA17-03-043 (access table, departure); BA17-02-011, BA17-02-022 (ring joints; wafer butterfly as isolation valve); BA17-06-016 (break flanges at channel head); BA17-06-017 (air cooler piping); BA17-08-010, BA17-08-018 (compressor piping; break-out flanges); BA17-06-010 (air coolers above racks); BA17-03-025 (fin fan fire); BA17-09-005 (furnace elevation, ID fan platforms); BA17-10-004, BA17-10-006 (reactor elevation; catalyst unloading); BA17-12-005 (relief valves from deck or platform; check locator §12.2); SL12-02-052, SL12-02-054, SL12-02-057, SL12-02-058 (draught types; forced/induced handling); SL12-03-028/030 (isolated cleaning area); SL12-03-038 (leaf seals); MC15-06-032, MC15-06-033 (duplex filter incidents). Also kept without register lookup: Barker §5.8 (mixer removal space), §11.5 (tower manways), §16.5 (tracer unions), §3.6 (heater spacing); Sutton Ch. 17 (pyrophoric); Dhillon 1999 Ch. 5 (hold-open device); API 660 (2001) 4.6.6.1; API 661 (2002) 7.3.1.5, 7.3.6.1. `[CHECK]` register IDs for these before editorial status.

### Open [CHECK] items (52 in the draft)
- `author, project practice` 17; `author, project case` 11; `author, project cases` 5; `author, project values` 5; `author, rule` 5: all statements "in my studies" drawn from the practice documents (research.md U1–U5). Every number in them is a project value until the author confirms.
- `author, formula` 3 (Eq. 8.1–8.3); `author, drive position` 2 (air cooler drives); `author, method` 1 (top-deck drives lifted by davit or crane); `author, wording of the two purposes` 1 (§8.3.4); `author, burner withdrawal direction` 1; `author, rule; the project value used was 2½ in` 1 (valve size cut-off).
- Standards: API 660/661 cited at 2001/2002 editions with "check current edition".

### Author questions
1. Is the two-purpose blind rule (§8.3.4) in his words, and, in his studies, are closing blinds fitted on the old gaskets only where the line stays isolated (rated closing blind otherwise, p440)?
2. Air coolers: confirm drive positions (forced: below fan; induced: fan deck or below with long shaft) and how top-deck drives are lifted in his practice (davit or crane).
3. Covers outside band W1 always get a built-in davit, hinge or hoist point (vessels, exchangers, filters): his rule, or project practice?
4. Valve size cut-off for hand-portable valves (project value 2½ in): keep as a rule checked against W1, or drop?
5. Eq. 8.1–8.3: confirm the formulas and the working allowance $L_w$.
6. Stack-section set-down orientation (refractory care).
7. Burner withdrawal direction by firing position.
8. New sheets wanted for flare tips, cooling tower screens, tanks, conveyors (practice documents have cases), or keep them out?
9. Table 8.3: may these project values appear as "from the author's studies"?


## Restructure 2026-12-08 (template change)

Applied the new chapter template (VOICE.md, Chapter template; minimum four paragraphs per heading). Merge only: no content added, no § references changed (central remap runs from the map below).

### New heading outline

```
# 8 Practical Approach by Item Type
## 8.1 The Item Sheet
## 8.2 Using the Item Sheets
## 8.3 Vessels
### 8.3.1 Vessel Parts and Their Way Out
### 8.3.2 How We Get There
### 8.3.3 Traps
### 8.3.4 Checklist
## 8.4 Rotating Machinery
### 8.4.1 Rotating Machinery Parts and Their Way Out
### 8.4.2 How We Get There
### 8.4.3 Traps
### 8.4.4 Checklist
## 8.5 Heat Exchangers
### 8.5.1 Heat Exchanger Parts and Their Way Out
### 8.5.2 How We Get There
### 8.5.3 Traps
### 8.5.4 Checklist
## 8.6 Valves and Instruments
### 8.6.1 Valve and Instrument Parts and Their Way Out
### 8.6.2 How We Get There
### 8.6.3 Traps
### 8.6.4 Checklist
## 8.7 Safety Valves
### 8.7.1 Safety Valve Parts and Their Way Out
### 8.7.2 How We Get There
### 8.7.3 Traps
### 8.7.4 Checklist
## 8.8 Piping
### 8.8.1 Piping Parts and Their Way Out
### 8.8.2 How We Get There
### 8.8.3 Traps
### 8.8.4 Checklist
## 8.9 Air Coolers
### 8.9.1 Air Cooler Parts and Their Way Out
### 8.9.2 How We Get There
### 8.9.3 Traps
### 8.9.4 Checklist
## 8.10 Filters and Strainers
### 8.10.1 Filter and Strainer Parts and Their Way Out
### 8.10.2 How We Get There
### 8.10.3 Traps
### 8.10.4 Checklist
## 8.11 Column and Vessel Internals, Including Catalyst
### 8.11.1 Internals, Catalyst and Their Way Out
### 8.11.2 How We Get There
### 8.11.3 Traps
### 8.11.4 Checklist
## 8.12 Electrical Equipment
### 8.12.1 Electrical Equipment Parts and Their Way Out
### 8.12.2 How We Get There
### 8.12.3 Traps
### 8.12.4 Checklist
## 8.13 Fired Heater Parts
### 8.13.1 Fired Heater Parts and Their Way Out
### 8.13.2 How We Get There
### 8.13.3 Traps
### 8.13.4 Checklist
## 8.14 Back to the Drawing Board
## 8.15 Takeaways
## References
```

### Old → new section map

§8.1 → §8.1
§8.2 → §8.1
§8.3 → §8.2
§8.3.1 → §8.2
§8.3.2 → §8.2
§8.3.3 → §8.2
§8.3.4 → §8.2
§8.3.5 → §8.2
§8.4 → §8.3
§8.4.1 → §8.3
§8.4.2 → §8.3
§8.4.3 → §8.3.1
§8.4.4 → §8.3.2
§8.4.5 → §8.3.3
§8.5 → §8.4
§8.5.1 → §8.4
§8.5.2 → §8.4
§8.5.3 → §8.4.1
§8.5.4 → §8.4.2
§8.5.5 → §8.4.3
§8.6 → §8.5
§8.6.1 → §8.5
§8.6.2 → §8.5
§8.6.3 → §8.5.1
§8.6.4 → §8.5.2
§8.6.5 → §8.5.3
§8.7 → §8.6
§8.7.1 → §8.6
§8.7.2 → §8.6
§8.7.3 → §8.6.1
§8.7.4 → §8.6.2
§8.7.5 → §8.6.3
§8.8 → §8.7
§8.8.1 → §8.7
§8.8.2 → §8.7
§8.8.3 → §8.7.1
§8.8.4 → §8.7.2
§8.8.5 → §8.7.3
§8.9 → §8.8
§8.9.1 → §8.8
§8.9.2 → §8.8
§8.9.3 → §8.8.1
§8.9.4 → §8.8.2
§8.9.5 → §8.8.3
§8.10 → §8.9
§8.10.1 → §8.9
§8.10.2 → §8.9
§8.10.3 → §8.9.1
§8.10.4 → §8.9.2
§8.10.5 → §8.9.3
§8.11 → §8.10
§8.11.1 → §8.10
§8.11.2 → §8.10
§8.11.3 → §8.10.1
§8.11.4 → §8.10.2
§8.11.5 → §8.10.3
§8.12 → §8.11
§8.12.1 → §8.11
§8.12.2 → §8.11
§8.12.3 → §8.11.1
§8.12.4 → §8.11.2
§8.12.5 → §8.11.3
§8.13 → §8.12
§8.13.1 → §8.12
§8.13.2 → §8.12
§8.13.3 → §8.12.1
§8.13.4 → §8.12.2
§8.13.5 → §8.12.3
§8.14 → §8.13
§8.14.1 → §8.13
§8.14.2 → §8.13
§8.14.3 → §8.13.1
§8.14.4 → §8.13.2
§8.14.5 → §8.13.3
§8.15 → §8.14
§8.16 → §8.15

### Retired heading IDs

- p011 (## 8.2 The Rule; its rule quote p012 now closes §8.1)
- p014, p022, p026, p401, p406 (### 8.3.1–8.3.5; content now under §8.2 with bold run-in labels)
- p033, p066, p107, p148, p189, p218, p257, p288, p314, p341, p364 (### 8.4.2 … 8.14.2 The Rule; each rule quote now closes the item's output subsection x.1)

Retained heading IDs renamed: p004 (8.1 Where We End Up → The Item Sheet); p029, p062, p103, p144, p185, p214, p253, p284, p310, p337, p360 (x.1 Where We End Up → "<Item> Parts and Their Way Out"; internals: "Internals, Catalyst and Their Way Out").

### Wording fixes and run-in labels

- Run-in labels added from cut headings: p015 "**The 5 steps.**" (numeral per house style; heading was "The Five Steps"), p023 "**Weights, frequencies and project values.**", p027 "**Order of the sheets.**", p402 "**Blinds: entry isolation and removal isolation.**", p407 "**The checklist forms.**".
- Table 8.1 (p006): rows "Where we end up" and "The rule" merged into one row "Parts and their way out, with the rule" (contents and references joined unchanged).
- No other wording changed. No [ASK] added.

### Headings still under 4 paragraphs

- §8.1 The Item Sheet: 2 prose paragraphs (p009, p010) + Tables 8.1, 8.2 + rule quote. Not padded.
- §8.3.1 … §8.13.1 (each item's output+rule subsection): 1 prose paragraph each + parts table + rule quote. Not padded. Option for the author/EIC: cut these subsection headings so table, paragraph and rule sit as the intro of the item heading (§8.x), which the rule allows for a parent intro.
- Item parent headings §8.3–§8.13 have no own text (subsections carry content): allowed.
- Exempt: Traps, Checklist, §8.14 Back to the Drawing Board, §8.15 Takeaways, References.

### Not remapped by the § script (needs attention)

- Table 8.2 (p008), column "Section", holds bare section numbers 8.4 … 8.14 (no §). Left unchanged per instruction; they should become 8.3 … 8.13.
- Checklist numbers C8.4.x … C8.14.x and "Checklist 8.4 … 8.14" kept as instructed; they no longer match section numbers (p407 explains "numbered by sheet (C8.4.1, C8.4.2…)").

### Follow-up 2026-12-08 (EIC ruling)

The 11 item output subsections ("x.1 <Item> Parts and Their Way Out") were cut. Each item's parts table and rule are now the intro of its item heading, followed by How We Get There x.1, Traps x.2 and Checklist x.3. The map above has been updated to match. Retired heading IDs: p029, p062, p103, p144, p185, p214, p253, p284, p310, p337, p360. The checklists were renumbered to Checklist 8.3–8.13 and C8.3.x–C8.13.x, and Table 8.2's Section column was renumbered.
