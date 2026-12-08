# Ch. 4 — Crane operations and preliminary lifting capacity — Notes

Open questions, sources and `[CHECK]` items for this chapter. Open questions from the brief are settled in the section plan.

## Open questions

_See "Open questions for the author" in `brief.md`._

## [CHECK] items

- Current NORSOK R-002 / R-003 editions before citing clause numbers.

## Sources used

_None yet._

## Dhillon 1999: handling-related considerations (added 2026-12-07)

Source: B. S. Dhillon, *Engineering Maintainability*, Gulf, 1999. Local text in `references/dhillon-1999-engineering-maintainability/`. The book is US and defence-oriented, and its numbers are imperial and from 1999. Use it as a citation and an argument, never as design values; current standards govern. Items marked *(Claude's link)* are my reading of how the point applies to process plant, not Dhillon's words.

- **Life cycle cost comparison (Ch. 8, Life cycle costing and Discounting formulas).**
  - Steps: estimate useful life, all operating and maintenance costs, and terminal value.
  - Bring the costs to present value, add the procurement cost, and compare the alternatives.
  - *(Claude's link)* This is the method for the argument "permanent crane staging (hardstanding, access road) vs a large mobile crane every n years". It gives a cited calculation without inventing figures. Example numbers must come from the author.
- **Stability and marked points (Ch. 7, Instability; Safety checklist).** For equipment lifted by crane, mark the centre of gravity and jacking points. Hoisting and jacking points must be clearly identified.

## Research context

Web research round 1 (2026-12-07) is in `research.md`, which opens in the audit tool's **Research** tab. Its evidence tags: **[V]** verified against the primary source; **[S]** read once, so treat it as `[CHECK]`; **[B]** cited in Gullo & Dixon or Dhillon but not read. Its "Author's practice: mh_navis" section is the author's own working method, not a citation. Client-typical thresholds in it are not book rules until the author confirms them.

Cross-links found while merging:
- **Ground loads (author, 2026-12-07, recorded by the research session).** Mobile crane axle loads in travel and outrigger loads during lifting are taken from the Liebherr crane catalogues, and the book may cite Liebherr by name. The scope of ground conditions in Ch. 4 is still open.
- **Ground bearing guidance.** CIRIA C703 has not been checked.

## McLeod 2015: handling- and maintainability-related considerations (added 2026-12-07)

Source: R. W. McLeod, *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*, Gulf Professional Publishing, 2015. Local text in `references/mcleod-2015-designing-for-human-reliability/`. McLeod was an oil company's global discipline lead for human factors, and the book is written for oil, gas and process. He mostly writes about operators, but his cases and his project arguments also apply to maintenance and handling. Standards he quotes (NORSOK S-002, ISO 10438) are quoted from the editions current in 2015; check them against the current editions before citing. Items marked *(Claude's link)* are my reading, not McLeod's words.

- **Temporary access replacing permanent access (Ch. 21, Who should "own" an HFE capability?).** At a 90% model review, a project found that every permanent access route (stairs, walkways, platforms) had been removed to save CAPEX. It planned to rely on boom lifts instead. Boom lifts become unstable at large horizontal reach, which is exactly how the plant would have needed them, and operations had not been consulted. The decision was challenged before construction. *(Claude's link)* This is the same pattern as relying on a large mobile crane where permanent crane staging was dropped. Possible use in §4 Traps; the story also fits Ch. 6.
- **Crane operations (Ch. 5, citing G. Miller).** HFE gave better vision from the crane cab and access to boom tips for maintenance. This is background only.

## Barker 2017: handling-related considerations (added 2026-12-07)

Source: G. B. Barker, *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*, Gulf Professional Publishing, 2017 (identified by RES). Local text in `references/barker-2017-plant-layout-and-piping-design/`. It is the layout designer's view (plot plans, equipment, piping), ASME B31.3-based, with US and metric units. The figures are not captured, so only the text and tables are available. Its numbers are typical practice of one author, not a standard: cite them as "typical" and keep project or client values separate. Items marked *(Claude's link)* are my reading.

- **Crane space behind towers (Ch. 11, §11.10).** Where a crane is used for tower items, a clear space must be provided at the back of the tower, reachable by an auxiliary road. Items come down from platforms through a "drop area" to grade.
- **Equipment on both sides of racks (Ch. 5).** Vessels and drums usually sit either side of pipe racks and are served by auxiliary roads for maintenance and access. *(Claude's link)* This is where mobile crane positions are decided in practice.

## Sutton 2017: handling-related considerations (added 2026-12-07)

Source: I. Sutton, *Plant Design and Operations*, 2nd ed., Gulf Professional Publishing, 2017 (ISBN 978-0-12-812883-1; edition confirmed by RES). Local text in `references/sutton-2017-plant-design-and-operations/`. It is a broad process-safety and operations handbook, US-oriented (OSHA, API), with typical values given as guidance ("site-specific analysis should be carried out"). Items marked *(Claude's link)* are my reading.

- **When a lift plan is needed (Ch. 8, Cranes and rigging).** A lift plan is prepared for non-standard lifts, and in particular when:
  - the lift passes within 5 m of unprotected live electrical lines;
  - the lift goes over, or could damage, live process lines or equipment;
  - more than one crane is used;
  - the load exceeds 80% of crane or rigging capacity.

  *(Claude's link)* This is the operational boundary of Ch. 4. The preliminary lifting capacity calculation is not a lift plan, but it can flag which lifts will need one later, as the author's tool does with its "critical or heavy lifting plan required" flag. Sutton's 80% rule is a published reference point for that flag.
- **Lifting over live plant (Ch. 8).** Pipelines and equipment that the lift could affect are protected or bled down. Pig traps are not opened during lifts, hot work stops, and swing restriction devices are fitted where needed. Example: a refinery HF release followed a dropped fired-heater lift that sheared a tank nozzle. A strong case for crane positions and lift paths that avoid live plant.
- **Crane access in layout (Ch. 2).** Lifting beams, crane and forklift access and laydown areas are placed to minimise lifting and swing-load damage, especially to equipment that needs regular maintenance. Spacing and access are checked against the size and turning radii of the cranes needed for maintenance and shutdowns.
- **Offshore (Ch. 18).**
  - Platform cranes should reach the operating and storage areas.
  - Laydown areas lie between the boat and the item's final location.
  - Pressurised equipment is protected from dropped loads, swinging loads and booms, with barriers if spacing is not enough.
  - The effect of turbine exhaust plumes on crane operations is assessed.

## Stewart & Lewis 2012: handling-related considerations (added 2026-12-07)

Source: M. Stewart & O. T. Lewis, *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*, 1st ed., Gulf Professional Publishing, 2012 (ISBN 978-0-12-397016-9; identity and completeness confirmed by RES). Local text in `references/stewart-lewis-2012-heat-exchanger-field-manual/`. A training-course style field manual for upstream oil and gas, written in bullet notes, US units, ASME VIII and TEMA. Figures (photos) were lost in conversion. Items marked *(Claude's link)* are my reading.

- **Crane-supported bundle extractor (Ch. 3, Heat Exchanger Bundle Removal).** A large portable bundle extractor "can be positioned and supported by a large crane and is capable of removing large bundles from exchangers installed far above ground level". The operator works alone at a safe distance. *(Claude's link)* The crane load in such a lift is extractor plus bundle, and the pull force acts on the crane while the extractor is attached; a point for the preliminary lifting capacity calculation. The book gives no weights or capacities.

## Open items moved out of the draft (first full draft, 2026-12-07, GhostWriter)

The draft is kept clean for reading. Every item below stands in the text without a marker, or is missing from it, and is still open. Draft length: about 11,200 words with tables (about 9,700 words of prose outside tables).

**Author input needed**
- [ASK: anecdote] §4.3 Why Bother: a From the field box, e.g. a crane that arrived and could not be set up, a crane far larger than the load because of radius, or a lift that had to cross live plant. No box is written.
- [ASK: anecdote] §4.4.8 or §4.5: a shutdown where two cranes were brought for parallel work and one larger crane would have served both (or the reverse).
- [ASK] §4.4.4 Handling safety criteria for crane staging. The brief says criteria come from the author. Table 4.4 is a candidate list built from Sutton (no lift over live plant, power lines, exclusion zone, dropped/swinging loads, tag line space, emergency access, ignition sources, ground). Which criteria does the author apply, and are any of them numeric?
- [ASK] §4.4.5 Project margin on the hook load. The draft leaves it to the project and uses 10% only as an illustration in §4.1 and §4.5. research.md (mh_navis) records "required capacity = weight × 1.10 (10% margin, author 2026-11-07)". Is 10% the author's rule, to be written as his?
- [ASK] §4.4.5 The load chart reading rule (shortest boom not shorter than needed; next radius outward; no interpolation; lower value of duplicated points; safe-side value for unknown boom root height) is taken from the author's mh_navis practice and written impersonally as the method. Confirm it as the book's rule.
- [ASK] §4.4.5 Proposal ordering (by nominal capacity, then counterweight, then jib; first that fits; accepted by a person) is from mh_navis. Confirm.
- [ASK] Brief open question: include a worked capacity calculation with a load chart, or keep it qualitative? The draft includes an illustrative chart (Table 4.7) and check (Table 4.8). Keep or cut.
- [ASK] Brief open question: how deep the scoring goes here vs Ch. 2. MEMORY says Ch. 4 reuses Ch. 2; the draft reuses it with crane-specific criteria (coverage, crane fleet, ground and access, interference) and its own anchored scales (Table 4.5). Confirm the criteria.
- [ASK] §4.4.6 Scope of ground conditions (MEMORY open question 1, crane pads still open). The draft gives the two catalogue loads and hands bearing capacity and hardstanding design to the civil discipline. No pad design, no mats, no CIRIA C703. Confirm this boundary.
- [ASK] §4.4.3 Offshore pedestal cranes (MEMORY open question 4: Ch. 3 or Ch. 4?). The draft keeps one short paragraph (capacity by radius, horizontal distance crane centre to lift point, from mh_navis practice) and points to Ch. 3. Not decided here.
- [ASK] §4.4.1 NORSOK R-003 material handling plan (MEMORY open question 12: which chapter explains it?). The draft names it in two sentences and points to Ch. 3. Not decided here.
- [ASK] §4.2 The rule reworded to the impersonal register: brief "can a crane do the job, and which crane do we need?" became "whether a crane can do the job, and which crane is needed" (no question mark, per the no-question rule). Confirm.
- [ASK] §4.4.9 The "oversized crane" flag: the draft lets the project define it (ratio of crane class to hook load) or leave it to the panel. Does the author use a rule of thumb?
- [ASK] §4.4.8 Is "one larger crane for parallel work" conditional on the larger crane reaching both work fronts from one position or with a planned move? The draft states that condition.
- [ASK] Title: draft uses "4 Crane Operations and the Preliminary Lifting Capacity Calculation" (brief: "Crane operations and preliminary lifting capacity"). Confirm.

**Claude's proposals, now in the text without a marker; confirm or replace**
- Opening: "That case holds the subject of this chapter in one line"; reuse of the Ch. 1 PSV case, reworded as conditional ("would need").
- §4.1: the whole sample (Tables 4.1, 4.2, Figure 4.1 description), and the column set of the lift table and position summary (hook load, required capacity, chart radius, utilisation, flags; ground and access, safety conditions, parallel work, findings).
- §4.3.1: "a larger crane costs more to hire, needs more space, brings heavier axle and outrigger loads, may need its own transport and assembly"; excess paid per shutdown vs every year or two.
- §4.3.2: chosen "on the day" by the crane operator and lifting team; "can be corrected only in the layout"; applying Sutton's construction sentence to maintenance lifts.
- §4.3.3: waiting for a crane as logistic delay in Dhillon's sense (Claude's link, also in the register note DH99-03-005); "can lie on the critical path" of the shutdown.
- §4.4: the 9-step structure.
- §4.4.1: Table 4.3 (comparison of calculation and lifting plan), except the author's definition of the lifting plan and of who makes it; the two errors (calculation taken as approval; lifting left to the crane contractor); "labelled so on its first page"; operational lifting left out of the book.
- §4.4.2: lift list drawn from classes D and E and crane-supported devices; hook load make-up; "the crane carries the extractor and the bundle together" (Claude's link from Stewart & Lewis, also in notes); geometry fields; recording both directions of removal and reinstatement (extension of "every removal is two jobs").
- §4.4.3: footprint elements (tail swing, rigging space, counterweight assembly); roads as first candidates; search starts from the lifts; grouping; "a small number of candidates"; Barker's vessel placement read as making auxiliary roads natural crane positions.
- §4.4.4: safety as a yes/no gate before weighting (author: "deciding criterion"; the gate form is Claude's); live pipe rack through a shut-down unit fails the gate.
- §4.4.5: definitions of working radius and governing radius; boom/obstruction geometry; same margin for every lift; "a crane on a position where its outriggers cannot be fully extended works from a different chart"; person's knowledge (availability in the region etc.); utilisation as hook load / chart capacity and what low and high values show.
- §4.4.6: the split into travel check and lifting check (Claude's link in research.md); "outrigger loads highest on the side of the load"; civil discipline confirms; "the crane position is that floor" (link to Franck's floor bearing).
- §4.4.7: the criteria (coverage, crane fleet, ground and access, interference; optional margin); importance weighting by frequency band and criticality; Table 4.5 anchors; lowest total ranks first; panel make-up; scoring independently before comparison (Claude's application of anchoring); "the first crane size named in a meeting is such a number".
- §4.4.8: reasons for the parallel rule (one mobilisation, one staging area, one set of ground checks, no clash of slewing arcs); crane matrix in Sutton's SIMOPs format; "for routine lifts the fleet is usually one crane"; fleet as input to the shutdown handling procedure.
- §4.4.9: the three flags; LCCA used for staging area vs larger crane; the 30/60/90% coverage of the calculation; as-built check of staging areas; hand-over to shutdown handling procedure and handling work instructions.
- §4.5: the whole unit and every value: E-301 (9.0 t bundle, 1.5 t cover), extractor 4.0 t, rigging allowances, C-303 valve 0.3 t at 38 m, A-305 bundle 6.8 t at 12 m, E-307 bundle 7.0 t; radii; Table 4.7 load chart (invented, not from any catalogue); weights 0.30/0.25/0.20/0.25 and all scores in Table 4.9; the relocation of E-307 and its reasons; "about 0.5 t heavier" (arithmetic: 8.5 / 1.10 = 7.73 t max hook load).
- §4.6: all traps except the four from the brief (called a lifting plan; one lift and parallel work; ground and access; staging before safety). The McLeod boom-lift trap is Claude's link to crane staging.
- §4.7: discipline-by-discipline conditions (layout, civil, piping, electrical, vendors).
- §4.8: checklist items beyond the brief's list.

**Sources to verify**
- NORSOK R-003: edition and the material handling plan definition (from REFERENCES.md, not read) [CHECK]. Footnote 3 holds the edition marker.
- Liebherr mobile crane catalogues: exact title and form of the reference (author's practice, MEMORY 2026-12-07) [CHECK].
- Sutton Ch. 8 HF case: no name or date in Sutton; register note suggests Marathon, Texas City, 1987 [CHECK]; used only as Sutton reports it.
- Kahneman 2012, French et al. 2011, Nertney & Bullock 1976, Raheja & Gullo 2012, Barringer & Weber 1996: cited through McLeod, Dhillon and Gullo & Dixon; originals not read.
- Gullo & Dixon §6.4.12.2 (LORA quote): chapter author not confirmed in the register; the draft writes "the same handbook".
- Not cited in the draft because [S] or unread: IOGP Report 376, NORSOK R-005:2024, BS 7121, HSE COMAH lifting guidance, Havtil RNNP, Turton et al. (very tall crane from poor placement), CIRIA C703, API RP 2D. Candidates for Step 1 and §4.3 once verified.
- Page numbers for every citation [CHECK page].

**Register IDs behind the citations in the draft**
- Sutton 2017: Ch. 8 SU17-08-020 (lifting hazards quote), SU17-08-021 (HF release), SU17-08-023 (lift plan triggers), SU17-08-024 (80% quote), SU17-08-035 ("a lift plan should be prepared"), SU17-08-025 (pre-lift precautions: nobody near the lift path), SU17-08-027 (protect or bleed down, hot work stopped), SU17-08-029 (tag lines); Ch. 2 SU17-02-011 (build without lifting over operating equipment), SU17-02-012 (blockage of access roads), SU17-02-020 (turning radii quote), SU17-02-025 (4.0 m clear heights), SU17-02-077 (24 m rack spacing); Ch. 3 SU17-03-077 (engines on cranes, gas checks); Ch. 4 SU17-04-015 (buried pipe cover); Ch. 9 SU17-09-046, -047 (SIMOPs, lifting over unshut piping), SU17-09-049 (SIMOPs matrix); Ch. 10 SU17-10-014 (barrier tape); Ch. 13 SU17-13-015 (power lines, watcher); Ch. 18 SU17-18-004 (SIMOPs layout), SU17-18-006 (pedestal crane coverage), SU17-18-007 / -022 (dropped loads, swinging loads, booms).
- Barker 2017: §3.7 BA17-03-033 (road sizing); §5.2 BA17-05-003 (vessels either side of racks, auxiliary roads; register our_ch 3, 8); §11.10 BA17-11-011 (tower crane space, drop area).
- Gullo & Dixon 2021: §5.1 GD21-05-001 (infrastructure quote, secondary, Raheja & Gullo 2012); §7.6.5 GD21-07-033 (crane capacity per task); §2.5.5 GD21-02-025 (weighted decision matrix, pair-wise); §3.8 GD21-03-056 (weighting methods); §6.4.12.2 GD21-06-058 (LORA quote); §6.4.6 GD21-06-024 (LCCA steps, Barringer & Weber); §4.4.2.5 GD21-04-064 (floor bearing); App. A GD21-A-077 (lifting and space restrictions, item 4.133).
- Dhillon 1999: Ch. 3 DH99-03-005 (downtime, logistic delay); Ch. 6 DH99-06-031 (distance misjudgement, secondary); Ch. 7 DH99-07-012, -013 (stability, centre of gravity quote).
- McLeod 2015: Ch. 12 MC15-12-007 (anchoring, via Kahneman), MC15-12-026 (transient risk, turnarounds, SIMOPs); Ch. 13 MC15-13-001 (conditions for expert intuition); Ch. 19 MC15-19-011 (French et al. quote); Ch. 21 MC15-21-035 (boom lifts replacing removed permanent access; register our_ch 6, 1, 3, 5).
- Stewart & Lewis 2012: Ch. 3 SL12-03-113 (crane-supported extractor; quote "can be positioned and supported by a large crane" from notes.md wording).
- Author (not a register): lifting plan definition (brief), Liebherr ground loads (MEMORY 2026-12-07), handling safety defines crane staging (MEMORY 2026-12-07), parallel operations rule (brief, MEMORY key examples), feedback to layout and "efficient, economic way" (brief), mh_navis method items (research.md).

**Style checker notes**
- `tools/stylecheck.py` flags "utilisation" as a word-choice hit. Kept: it is the trade term for the share of crane capacity used.
- The one American-form word is "center" inside the Dhillon quote, kept as the source spells it.

## Stage 2 finish (2026-12-07, GhostWriter)

The draft was read in full against the brief, the scope map and the settled rules, then deepened and tightened. Draft length after this pass: about 13,000 words with tables, about 11,400 words outside tables (target 9,800). The overshoot comes from cited depth and one new On Site sub-section; the Editor may cut "Drawings for the shutdown" (§4.4.8) and "The timing follows the layout" (§4.7) first if the length must come down. Everything listed in the section above still stands, except where corrected below.

**Corrections to the first draft**
- §4.4.2: the Stewart & Lewis crane-supported extractor sentence was in quotation marks, but register SL12-03-113 is a paraphrase. Now a paraphrase without quotation marks (rule g).
- §4.4.4: removed the unsourced claim "the first criterion is the one that most often decides a position" (rule c); the paragraph now opens "The first criterion ties each position to its lift paths".
- §4.3.2: "Sutton asks for lift paths that avoid operating plant from the start" reworded to "Sutton sets the aim for construction", which is what SU17-02-011 says.
- §4.4.7: panel composition aligned with Ch. 2 §2.4.6 (maintenance engineer, rigging or lifting specialist, operations representative, where possible a maintenance operative), joined by civil and layout for crane positions.
- §4.4.8: "For routine lifts, the fleet is usually one crane" (unsourced "usually") changed to "For a routine lift, the fleet is the crane hired for that task". "Typical of shutdowns" changed to "arises at shutdowns". McLeod's "turnarounds" paraphrased as "shutdowns", so "turnaround" appears once in the chapter (§4.4.8).
- §4.4.9: "Back to the layout" shortened to a pointer to §4.7, which said the same thing in full.
- §4.5.7 (was §4.5.6): "a bundle about 0.5 t heavier would take L4 beyond the chart" was arithmetically wrong (7.2 + 0.5 = 7.7 t hook load, × 1.10 = 8.47 t, still within 8.5 t). Now "more than about 0.5 t heavier" (limit 8.5 / 1.10 = 7.73 t hook load).
- §4.4.3: footnote 4 moved directly under its paragraph; that paragraph split into "What the route must allow" and "What must be clear overhead".

**Added in this pass (all cited; register IDs)**
- §4.3.1: Franck, support infrastructure first (GD21-04-007), applied to crane staging. "A process plant is in the second position" (existing cranes, missing staging) is Claude's reading.
- §4.3.2: Sutton quote on locating crane access and laydown areas to minimise lifting and swing-load damage (SU17-02-019).
- §4.3.3: Kovacevic's administrative and logistics delay time, lack of equipment (GD21-15-015).
- §4.4.1: Barker, plot plan used for construction rigging studies for large lifts (BA17-03-050), as a further document that is not the calculation. "A crane position chosen for erection may be built over ... by the first maintenance lift" is Claude's.
- §4.4.2: Stewart & Lewis, induced-draft air coolers: "More difficult to remove bundles for maintenance" (SL12-02-057). Recording the parts above the bundle as obstacles is Claude's.
- §4.4.3: Sutton block layout, roads to all critical equipment, two or more approaches per unit (SU17-02-022); protect pipe racks from crane impacts (SU17-02-012); 15 m bare power line to process units, typical (SU17-02-083); space and overhead clearance for mobile equipment in operation and at shutdowns (SU17-02-040, paraphrased; source says "turnaround periods").
- §4.4.4 Table 4.4: new row "load in sight of the crane operator, or the lift recorded as out of sight" (SU17-08-025, boom cameras for out-of-sight lifts); emergency access row adds SU17-02-022. New paragraph "Why a gate" (Claude's reasoning, consistent with Ch. 2 §2.4.7). Sutton's general work permit for cranes near in-service equipment (SU17-10-010).
- §4.4.6: new paragraphs "What lies under the position" (Barker, underground services and footings take plot space, BA17-03-044; the overlay of services on the outrigger footprint is Claude's method proposal) and "What happens without the check" (Claude's consequences: crane mobilised for nothing, longer radius, ground failure under an outrigger).
- §4.4.7: McLeod, experts appointed relative to needs (MC15-13-004).
- §4.4.8: maintenance activities block diagram, parallel paths cut downtime (GD21-06-032, original MIL-HDBK-470A); "Drawings for the shutdown": Sutton's SIMOPs kick-off scale drawings with exclusion and restriction zones (SU17-09-050), with Figure 4.1 as their design-stage version (Claude's link).
- §4.4.9: Kovacevic, downtime and lost opportunity cost per alternative (GD21-06-025); early prediction and changes before costs become prohibitive (GD21-07-015, original MIL-HDBK-472); "A crane finding at the 30% review moves a symbol on a plot plan; at 90% it moves foundations, piping and cable routes" is Claude's.
- §4.5.4 Ground and Access (new sub-section; later sub-sections renumbered 4.5.5–4.5.7): runs Step 6 on the example. Every finding is illustrative (P1 on the paved main road, no service under the pads; P2 culvert and firewater main; P3 blocks part of the south road). No outrigger or axle load values are given.
- §4.7: Barker, conceptual plot study needs construction input on erection sequences (BA17-03-004); maintenance lifts need the same input at the same time (Claude's link).
- §4.8 Checklist: two boxes added (route width, headroom, turning radius and crossings; underground services overlaid on every outrigger footprint).
- References: US Department of Defense 1966 (MIL-HDBK-472) and 1997 (MIL-HDBK-470A), both cited via Gullo & Dixon.

**New open items**
- [ASK] Crane types: the chapter speaks of crane classes and set-ups only. Should it describe mobile crane types (all-terrain, crawler, truck-mounted) and when each is used? No source in the registers covers this; not drafted.
- [ASK] Table 4.4, line-of-sight criterion: is an out-of-sight lift a staging criterion for the author, or an operational matter for the lifting plan?
- [ASK] §4.4.6 "What lies under the position": overlaying underground services on the outrigger footprint touches crane pads (MEMORY open question 1). Kept to a finding for civil and piping; pad design not covered.
- [CHECK] NORSOK R-002 is in the brief's reference list but is not cited: its content (Annex B) has not been read (MEMORY decision log, research gaps). To be read before it is cited.
- Style checker: one further American-form word, "minimize", inside the Sutton quote in §4.3.2, kept as the source spells it.

## Stage 4 finalise (2026-12-07, GhostWriter)

The two checker reports (sources-and-facts; voice and template) were applied. Where an item below contradicts an earlier entry in this file, this section wins.

**Corrections made**
- Opening: "110-tonne" now "110 t" (house unit form); "That case holds the subject of this chapter in one line" deleted; "because the two documents are often confused" (unsourced) replaced by a pointer to §4.4.1.
- §4.4.1: heading now "Step 1: Separate the Calculation from the Lifting Plan". The clause "and it governs one lifting operation, or a set of them, as it will be carried out" was cut; the lifting-plan definition is now the author's words only. Sutton's lift-plan list split into short sentences, with "especially where these cannot be isolated" restored from SU17-08-023.
- §4.4.1 NORSOK R-003: reduced to two neutral sentences ("sets out a material handling plan for the movement of loads on an installation ... not the preliminary lifting capacity calculation"). The clause linking it to the Ch. 3 transportation philosophy was removed (MEMORY open question 12 is not decided here). Footnote 3 (edition marker) deleted; the old footnote 4 is now footnote 3. Reference line now "Standards cited: NORSOK R-003." The edition [CHECK] stays under "Sources to verify" above; it is no longer held in the text.
- §4.4.2: load-chart sentence rephrased as method ("The calculation records which items the values of the load chart already include, and builds the hook load to match"). Crane-supported extractor lifts tied to Ch. 2 classes (D1 with B4).
- §4.4.3: "laydown zones kept clear for the purpose" removed from the crane-position candidates (a laydown zone must stay free for set-down; Ch. 3). Offshore paragraph cut to Sutton's pedestal-crane coverage sentence and a pointer to the laydown zones of Chapter 3; the pedestal-crane reach check is no longer described (MEMORY open question 4 not decided here; the [ASK] above stands).
- §4.4.4: Table 4.4 power-line row now marks Sutton Ch. 13 as US regulatory context. "A weighted score can be outvoted" reworded.
- §4.4.5: the margin is now a project option ("a project may use one margin for every lift of the study"), not the method (hard rule b).
- §4.4.7: heading now "Step 7: Weight the Positions". The McLeod/Kahneman expert-intuition sentence was replaced by a cross-reference to §2.4.6 (Ch. 2 owns it, with the Kahneman and Klein attribution). The panel list now points to §2.4.6. Pun "in the same position" removed.
- §4.4.8: "Shutdowns are run as projects, with their own cranes and resources" now "Shutdowns are run as projects, not from the CMMS (Chapter 7)" (author, MEMORY 2026-12-07). "Work runs in parallel because the duration of the shutdown is production lost" deleted (unsourced causal claim); Kovacevic's MABD sentence carries the point. Sutton's SIMOPs matrix marked as an offshore format (register caveat).
- §4.4.9: the Barringer and Weber steps now named as 10 and given in full, including acquisition and sustaining costs, break-even charts and the Pareto of the vital few (GD21-06-024). The duplicate "(§4.3.3)" removed. MIL-HDBK-472 Procedure V named with its date (register caveat "old standard").
- §4.5.3: "Two candidate positions" corrected to three.
- §4.5.5 Table 4.9 rescored against the anchors of Table 4.5: P1 crane fleet 2 → 1 (the 100 t class is the smallest class that serves L1–L4 from one position); P2/P3 crane fleet 4 → 5 (anchor 5: two or more cranes); P2/P3 interference 2 → 3 (anchor 3: a road blocked, with an alternative). New totals: P1 0.30 + 0.25 + 0.20 + 0.75 = 1.50; P2/P3 0.90 + 1.25 + 0.80 + 0.75 = 3.70. The driver sentence now follows the arithmetic: crane fleet 1.00 of the 2.20 difference, coverage and ground and access 0.60 each, interference 0.
- §4.5.6: E-307 "30 m from P2" replaced by "beyond the range of the load chart from P2" (Table 4.7 ends at 28 m).
- §4.5.7: counterfactual reworded: at 90% E-307 "could have been moved only at the cost of foundations, piping and cable routes". "Pull space of E-301 and E-307" added to the Piping finding in Table 4.2 so that the two match.
- §4.6: the radius trap now states the consequence, not the remedy.
- §4.7: electrical sentence corrected: Ch. 1 Rule 5 covers cable trays only; overhead lines now point to §4.4.3. "Same seat at the same table" replaced by plain wording.
- §4.8: two checklist boxes added: crane set-up selected per position (from the brief's checklist); reinstatement lift recorded where it differs (Rule 5).
- §4.9: Takeaways 2, 6 and 8 rewritten to stand alone.
- Long sentences and paragraphs split throughout (mean sentence length now about 18 words; no running-text paragraph above about 135 words). New bold paragraph leads introduced by the splits: "Equipment type", "Reading on the safe side", "The panel", "The record", "Temporary risk", "The crane case", "After the 90% review", "Conflicts in the layout".

**Claude's proposals added to the list above (now in the text without a marker; confirm or replace)**
- §4.4.1 fn 2, §4.4.4, §4.4.5, §4.4.7: the lifting-plan triggers, the handling safety criteria, the margin and the weights are recorded in the Mechanical Handling Philosophy (§7.1). For the Ch. 7 worker and the author to confirm as §7.1 content.
- §4.4.2: "the centre of gravity matters as much as the weight for the rigging"; centre-of-gravity marking requested from the vendor (Claude's application of Dhillon Ch. 7). The method sentence on what the load chart values include and the hook load built to match [CHECK against the Liebherr catalogues].
- §4.3.1: "A process plant is the second case: the infrastructure, the mobile cranes, already exists" (Claude's reading of Franck, GD21-04-007).
- §4.4.3: hardstanding next to a module as a candidate crane position.
- §4.5.5: the rescored Table 4.9 values (all illustrative), including the reasons "access by the main road" for P3 and "the smallest class that serves L1–L4 from one position" for P1.
- §4.7: "overhead lines clear of boom arcs" as a condition for the electrical discipline (not part of Ch. 1 Rule 5).
- §4.8: the two new checklist boxes.

**Sources to verify (added)**
- Sutton Ch. 13 power-line guidance cites OSHA 29 CFR 1926.550, since replaced by Subpart CC [CHECK] (register SU17-13-015 caveat). Table 4.4 marks it as US regulatory context.
- MC15-13-001 (conditions for expert intuition) is no longer cited in Ch. 4; it is used in Ch. 2 §2.4.6.

**Checker findings not applied, with reasons**
- None rejected outright. The checker's suggestion to keep "110-tonne" for consistency with Ch. 1 was not taken: house style asks for "110 t"; the orchestrator may align Ch. 1.
- Line 171 (author's first-person Liebherr sentence): kept unchanged, as both checkers advised; it matches MEMORY 2026-12-07.

**Style checker, after this pass**
- "utilisation" (11 hits) kept as the defined crane term (hook load / chart capacity).
- MIXED spelling: "minimize" (Sutton quote, §4.3.2) and "center" (Dhillon quote, §4.4.2) are inside quotes and keep the source spelling.

**Open items carried forward (unchanged)**
- [ASK: anecdote] slots in §4.3 and §4.4.8/§4.5; [ASK] project margin (10%?); [ASK] handling safety criteria; [ASK] load-chart reading rule; [ASK] open questions 1, 4 and 12; [ASK] oversized-crane flag; [CHECK] NORSOK R-003 edition and wording; [CHECK page] for every citation.

## Source-fidelity pass (2026-12-07)

Paragraph IDs as in draft.md; source locators are references/<book>/<file>:<line>. Five edited paragraphs exceeded 130 words and were split; the new halves received IDs p164–p168.

1. p020 — dropped condition / "must". Old: Franck says an existing infrastructure "must be made part of the design requirements". New: a new product without support infrastructure is "doomed to failure"; where infrastructure is already well established (military, automotive), awareness of it helps as long as its considerations are made part of the requirements. gullo-dixon-2021/ch04-maintenance-concept.md:26–28.
2. p037 — dropped condition. Old: lifts over live lines "especially where these cannot be isolated". New: adds "or where isolating them creates another set of hazards". sutton-2017/ch08-operations.md:380.
3. p051 — hedge and wording. Old: equipment "is listed per task step with its capacity". New: "should be defined with the number required, its specification … and its estimated use time per task". gullo-dixon-2021/ch07-predictions-task-analysis.md:414.
4. p054 — context shift. Old: block layout "with each unit having two or more approaches and exits" as an access feature. New: block pattern with roadways to critical equipment; two or more approaches and exits stated as an emergency provision (escape, emergency equipment). sutton-2017/ch02-siting-and-layout.md:222–224.
5. p056 — invented "typical". Old: "typical clear heights under overhead piping". New: "guidance on the elevation of the bottom of overhead piping above grade … should be supplemented with site-specific analyses". Barker: "typical road widths" → "tabulates road widths, headroom and inside turning radii". sutton-2017/ch02-siting-and-layout.md:234–240; barker-2017/ch03-…plot.md:601–616.
6. p057 (footnote 3) — invented "typical". Old: "Sutton's and Barker's figures are typical values from their practice". New: Sutton gives his as guidance to be supplemented with site-specific analyses, Barker as tabulated sizes; neither is a rule of this book. Same locators as 5.
7. p058 — invented "typical" and modal. Old: "typical spacing of at least 24 m". New: lateral racks "should be at least 24 m apart if the laterals cross the accessways". sutton-2017/ch02-siting-and-layout.md:874.
8. p166 (split from p058) — invented "typical", dropped condition, wording. Old: "typical distance of 15 m … protects the unit if the line falls". New: "Where bare power lines are used … in general a distance of 15 m should be provided … will protect the building were the line to fall while still energised". sutton-2017/ch02-siting-and-layout.md:968–974.
9. p068 — hedge. Old: hot work "is to be stopped". New: "All hot work in the area should be stopped". sutton-2017/ch08-operations.md:398.
10. p074 — attribution on reference marker. Old: distance-estimation statement attributed to Nertney & Bullock alone. New: Dhillon's list of typical human behaviours, marker [4, 5] covers Nertney & Bullock 1976 and Dhillon 1996; both named, Dhillon 1996 added to the reference list. dhillon-1999/ch06-human-factors-considerations.md:24, 42, 471–473.
11. p082 — invented "typical". Old: "typical minimum soil cover". New: "general guidance on minimum soil cover for underground piping". sutton-2017/ch04-piping.md:300.
12. p084 — dropped conditions. Old: underground cabling, sewers and drains "all take plot space". New: "most process units" have the sewers and drains; cabling space applies "where the project specifications allow" cabling below ground. barker-2017/ch03-…plot.md:692–704.
13. p095 — context shift (two items). Old: Gullo's decision matrix presented generally; Franck/Meixner weights presented generally. New: the matrix is from the maintainability trade studies task of the original MIL-STD-470 programme; the 1–9 weights are for cost-effectiveness evaluations. gullo-dixon-2021/ch02-history.md:67, 96, 129–131; ch03-program-planning.md:260, 286.
14. p096 — dropped hedge; quote. Old: organisations appoint "experts" relative to their needs. New: appointing someone as the "expert" "can be relative" to the company's needs and colleagues' knowledge, "rather than to any absolute benchmark". mcleod-2015/ch13-expert-intuition-and-experience.md:76–78.
15. p099 — abbreviation. "level of repair analysis (LORA)" defined before the quote uses LORA.
16. p103 — attribution on reference marker. Old: Kovacevic "drawing on MIL-HDBK-470A" on parallel activities, cited as US DoD 1997. New: Kovacevic's own statement, cited to Gullo & Dixon §6.4.9; marker [2] covers only the sentence on using the MABD throughout design. MIL-HDBK-470A reference entry removed (no longer cited). gullo-dixon-2021/ch06-analysis-modeling.md:327–329, 501.
17. p104 — dropped hedges. Old: complex operations "carry short-term, transient risks"; Sutton "One of his examples is the lifting …". New: some risks "can be short-term and transient" (turnarounds and SIMOPs among examples); "One example … could be the lifting …". mcleod-2015/ch12-operationalizing-some-system-1-biases.md:170; sutton-2017/ch09-maintenance.md:689.
18. p105 — context. Old: "an offshore format". New: "oriented towards offshore work but usable in other situations". sutton-2017/ch09-maintenance.md:729.
19. p115 — wording. Old: "plays a large role in showing the benefit". New: "will usually play a large role in truly understanding the benefits". gullo-dixon-2021/ch06-analysis-modeling.md:261.
20. p168 (split from p116) — context shift. Old: "Procedure V of MIL-HDBK-472 (1966)"; "When an early estimate shows …". New: Procedure V was added by Change Notice 1 in 1984 for military avionics, ground-based systems and shipboard electronics; "When it appears from the prediction that the maintainability design requirements will not be met, the designers are informed …". gullo-dixon-2021/ch07-predictions-task-analysis.md:20, 238–240.
21. Traps (McLeod boom-lift bullet, no ID) — owner rule and discovery-vs-action. Old: "permanent access was removed at the 90% model review to cut CAPEX … replaced by boom lifts". New: one-sentence back-reference: case "discovered only at the 90% model review, is told in Chapter 6". mcleod-2015/ch21-implementing-hfe-in-projects.md:216–218.
22. Traps ("made once" bullet) — abbreviation. FEED defined at first use: "front-end engineering design (FEED)".

Checked and left unchanged: Sutton quotes in p023, p025, p037, p056; Raheja & Gullo quote (p019); Dhillon CoG/jacking quote with its shipping context (p047); Stewart & Lewis (p046, p049); French et al. quote (p098); LORA quote (p099); Barker §3.2, §3.5, §5.2, §11.10; G&D §4.4.2.5, §6.4.6 (Barringer list), §15.3.1.1, App. A 4.133; Kahneman anchoring (p097); Table 4.4 sources (Sutton Ch. 2, 3, 8, 10, 13, 18).

Not verifiable in references/: NORSOK R-003; Liebherr crane catalogues; MIL-HDBK-472 original (cited via Gullo & Dixon only).

Cross-chapter repeats (not cut; for the orchestrator to assign an owner):
- Sutton "It should be possible to build a unit without lifting heavy items over operating equipment and piping" — Ch. 3 and Ch. 4 (p025). Proposed owner: Ch. 4.
- Sutton "Lifting beams, crane and fork-lift truck access, and laydown areas …" — Ch. 3 and Ch. 4 (p025). Proposed owner: Ch. 3.
- Sutton "Spacing and access areas should be checked against the size and turning radii …" — Ch. 4 (p056) and Ch. 6. Proposed owner: Ch. 4.
- Barker §11.10 tower drop area and clear space at the back of the tower — Ch. 3 and Ch. 4 (p165). Proposed owner: Ch. 3.
- Gullo & Dixon §4.4.2.5 floor bearing and loading — Ch. 3 and Ch. 4 (p083). Proposed owner: Ch. 3.
- Stewart & Lewis portable bundle extractor supported by a crane — Ch. 4 (p046) and Ch. 8. Proposed owner: Ch. 8.
- Stewart & Lewis "More difficult to remove bundles for maintenance" (induced draft) — Ch. 4 (p049) and Ch. 8. Proposed owner: Ch. 8.
- Sutton SIMOPs plan definition and McLeod Ch. 12 transient risks — Ch. 4 (p104) and Ch. 7. Proposed owner: Ch. 4 (crane matrix, drawings); Ch. 7 back-reference.

## Owner back-references (2026-12-07)

Editor's cross-chapter repetition rule applied: a source case or quote is told in full once, in its owning chapter; here it is a one-sentence back-reference. Owners confirmed by grep of the owner's draft.md.

- p025 — cut both Sutton Ch. 2 quotes (no lifting over operating equipment; location of lifting beams, crane access and laydown). New: "As cited in Chapter 3, Sutton sets the aim that it should be possible to build a unit without lifting heavy items over operating equipment and piping, and that crane access and laydown areas should be located to minimise lifting and swing load damage (Sutton 2017, Ch. 2)." Owner Ch. 3.
- p046 — cut the Stewart & Lewis paraphrase of the crane-supported portable extractor. New: "A crane-supported bundle extractor, told in Chapter 5, is the clearest case: the crane carries the extractor and the bundle together, and the hook load is the sum of both with the rigging (Stewart & Lewis 2012, Ch. 3)." Owner Ch. 5.
- p047 — cut the Dhillon Ch. 7 quote on marking the centre of gravity and jacking points. New: "Dhillon's advice to mark the centre of gravity and the jacking points of equipment lifted by crane is told in Chapter 5 (Dhillon 1999, Ch. 7)." Owner Ch. 5. Note: Ch. 5 currently cites Dhillon Ch. 7 for "clear identification of jacking and hoisting points" and Dixon §10.2.2 for the marked centre of gravity, not this exact quote; Ch. 5 is being restructured.
- p049 — cut the Stewart & Lewis quote "More difficult to remove bundles for maintenance". New: "An induced-draft air cooler is one case: its bundles are more difficult to remove, as told in Chapter 8 (Stewart & Lewis 2012, Ch. 2)." Owner Ch. 8.
- p165 — cut Barker's tower drop-area case. New: "The space Barker asks for at the back of a tower, accessible by an auxiliary road where a crane is used, is a further candidate, as cited in Chapter 3 (Barker 2017, §11.10)." Owner Ch. 3.
- p060 — cut Sutton Ch. 18 on platform crane reach. New: "Their reach, which Sutton says should generally cover the operating and storage areas, and the laydown zones within it are described in Chapter 3 (Sutton 2017, Ch. 18)." Owner Ch. 3.
- p072 — cut the Dhillon Ch. 6 human-behaviour quote (and its Nertney & Bullock citation). New: "Dhillon's finding that people often estimate distance and clearance poorly is told in Chapter 6 (Dhillon 1999, Ch. 6). A radius read by eye from a drawing is such an estimate, so the radius is measured in the model and never estimated." Owner Ch. 6 (Editor correction; "told in" used because Ch. 6 is later).
- p083 — cut the Franck/Gullo & Dixon attribution. New: "Floor bearing and loading is a facility design aspect of logistic support, as cited in Chapter 3 (Gullo & Dixon 2021, §4.4.2.5); for a process plant, the crane position is that floor." Owner Ch. 3.
- p104 — kept McLeod Ch. 12 and the SIMOPs plan definition (Ch. 4 owns them); cut only Sutton's example. New ending: "…run at the same time; his example of a heavy lift over the piping of a facility that has not been shut down is cited in Chapter 3 (Sutton 2017, Ch. 9)." Owner of the example Ch. 3.
- Kept in full (Ch. 4 owns): Sutton spacing against crane turning radii (p056); Sutton Ch. 9 SIMOPs plan and McLeod Ch. 12 transient risk (p104–p107).
- NOT changed: p096 (McLeod Ch. 13, appointing an "expert") and p097 (Kahneman anchoring, McLeod Ch. 12). The Editor assigns them to Ch. 2, but Ch. 2's draft tells neither; it has only the Kahneman–Klein conditions for trusting intuition (McLeod Ch. 13, Ch. 2 p074), which p097 already back-references. Left for the EIC to decide.
- Ladder rule check: no ladder text in Ch. 4.

## CQA pre-check fixes (2026-12-07)

Rule: no source text copied unquoted. Each passage is now a short marked quote or a true paraphrase with its hedges, checked against `references/`.

- p020 (Gullo & Dixon §4.1, ch04:26–28) — reworded; "doomed to failure" kept as a marked quote; "as long as … design requirements" kept as "provided that".
- p028 (Dhillon Ch. 3, ch03:116; Gullo & Dixon §15.3.1.1, ch15:152) — reworded.
- p037 (Sutton Ch. 8, ch08:376–380) — the "isolated … another set of hazards" parenthesis reworded: "Sutton stresses this case where the lines cannot be isolated, or where isolation would itself bring new hazards."
- p046 — now a Ch. 5 back-reference (see above).
- p051 (Gullo & Dixon §7.6.5, ch07:414) — reworded; "may be required" restored. Locator confirmed.
- p054 (Sutton Ch. 2, ch02:224) — reworded with Sutton's reason (roads closed or blocked by debris): "he also wants at least two ways into and out of each unit, for escape and for emergency vehicles".
- p058 (Sutton Ch. 2, ch02:874) — 24 m lateral racks reworded; "should" kept as "suggests".
- p059 (Sutton Ch. 2, ch02:370) — reworded; "turnarounds" as in the source.
- p166 (Sutton Ch. 2, ch02:974) — both 15 m sentences reworded; "in general … should" kept as "As a general guide, Sutton suggests".
- p068 (Sutton Ch. 8, ch08:394, :398) — "adequately protected or bled down" kept as a marked quote; the hot-work sentence paraphrased.
- p072 — now a Ch. 6 back-reference (see above).
- p084 (Barker §3.7, ch03:700–704) — sewers and cabling reworded. Locator confirmed (§3.7).
- p096 (McLeod Ch. 13, ch13:76–78) — reworded; only "expert" quoted. Not turned into a Ch. 2 back-reference, because Ch. 2's draft does not tell this point (only the Kahneman–Klein conditions, Ch. 2 p074).
- p104 — Sutton's SIMOPs example is now a Ch. 3 back-reference (see above).
- p115 (Gullo & Dixon §6.4.6, ch06:261) — reworded: "Kovacevic asks that the downtime or lost opportunity cost of each alternative be counted as well, since it usually weighs heavily when the benefits of design for maintainability are judged."
- p165 — now a Ch. 3 back-reference (see above).
- p168 (Gullo & Dixon ch07:20, :240) — reworded and locator split: Change Notice 1 (1984) and its scope cited to §7.2; the "designers informed at once" point to §7.3.5.
- Table 4.4 row 1 — "need a lift plan" corrected to "a lift plan should be prepared for lifts over live plant" (Sutton ch08:376).
- Table 4.4 row 3 — condition added: barrier tape "when many people are in the area" (Sutton ch10:454).
- Table 4.4 row 8 — corrected to what the source says: "mobile engines, including those of cranes, listed among the internal combustion engines that are ignition sources" (Sutton ch03:1209, :1215). The gas-check restriction applies to highway vehicles (ch03:1217) and is removed from this row.
- References — Liebherr: "(LTM range, among others)" added from research.md; appended [CHECK: date or edition of the catalogues used]. NORSOK R-003: research.md has no title, edition or year; appended [CHECK: title, edition, year; research [S]].
- Stylecheck: only the existing "utilisation" word-choice hits (a defined term) and the two new [CHECK] markers. Paragraph IDs unchanged.

## Margin change to 15% (author, 2026-12-07; EIC conditions)

The author chose option 1: an arbitrary 15% margin. 10% was client practice (MEMORY:204) and does not appear anywhere now. The caption appears once, in the Table 4.1 note: "an arbitrary value chosen for illustration; the project sets its own margin and its basis". p127 refers back to it.

Required capacity = hook load × 1.15, rounded half up to 0.01 t:

| Lift | Hook load | × 1.15 | Shown | Was (10%) |
|---|---|---|---|---|
| L1 | 13.5 t | 15.525 | 15.53 t | 14.85 t |
| L2 | 1.7 t | 1.955 | 1.96 t | 1.87 t |
| L3 | 0.4 t | 0.46 | 0.46 t | 0.44 t |
| L4 | 7.2 t | 8.28 | 8.28 t | 7.92 t |
| L5 | 11.5 t | 13.225 | 13.23 t | 12.65 t |

Changed in Table 4.1 (§4.1), Table 4.6 (§4.5), the Table 4.1 note and p127.

p149, the L4 sensitivity: the chart capacity at P1 is 8.5 t, so the hook load may reach 8.5 / 1.15 = 7.391 t. The current hook load is 7.2 t, giving 7.391 − 7.2 = 0.19 t. The text now reads "about 0.2 t" (was 0.5 t: 8.5 / 1.1 − 7.2 = 0.527).

Utilisation is hook load ÷ chart capacity and does not depend on the margin. 56%, 7%, 3%, 85%, 48%, 79% and Table 4.8 are therefore unchanged.

Crane selection rechecked at 15%, as required capacity against chart capacity at chart radius (Table 4.7):
- P1: L1 15.53 vs 60 t@12 m 13.0 (too low) and 100 t 24.0 (OK). L2 1.96 vs 60 t 13.0 (OK). L3 0.46 vs 60 t@20 m 6.0 (OK). L4 8.28 vs 60 t@24 m 4.5 (too low) and 100 t 8.5 (OK).
- P2: L1 15.53 vs 60 t@8 m 22.0 (OK). L2 1.96 vs 22.0 (OK). L3 0.46 vs 60 t@16 m 8.5 (OK). L4 8.28 vs 100 t@28 m 6.5 (too low) and 200 t 14.5 (OK).
- P3: L4 8.28 vs 60 t@20 m 6.0 (too low) and 100 t 11.5 (OK).
- L5 (200 t, 28 m): 13.23 vs 14.5 (OK).
Every selected crane class is unchanged.

Also fixed: l.199, Sutton paraphrase "turnarounds" → "shutdowns", missed in the term pass.

## CQA round 2 fixes (2026-12-07, qa/ch04-report.md)

- B1 copying, reworded in the book's own words with hedges kept:
  - p025: back-reference to Ch. 3, reworded;
  - p037: the 80% condition;
  - p054: Sutton's block layout and Barker §5.2 auxiliary roads;
  - p056: clear height under overhead piping;
  - p103: Kovacevic on parallel activities;
  - p166: Sutton on the 15 m bare power line.
  The p168 noun list is accepted by CQA. Scanner: the only hit left is p168, outside References.
- M1: "laydown areas" at p025 is gone; the reworded text uses "laydown zones".
- M2: p136 NORSOK R-003 is now "is reported to…", with [CHECK] in the text.
- M3: splits at p012 (before "The last column"), p019 (before Gullo & Dixon), p031 (before Step 7), p073 (before "A light part"), p150 (before "Had the calculation"). p072 is shortened instead: the duplicated "measured in the model" sentence is removed.
- M4: EIC assigned p096 and p097 to Ch. 4 as owner, so both stay in full.

## Pending: "expert" (EIC, 2026-12-07)

The author has asked for a proper definition of "expert" (proposal in MEMORY "Proposed", awaiting him). Until it is approved, "expert" is not used as a job title in the book's own voice. To fix after CQA's verdict, without editing during the review:
- l.112 "expert judgement";
- l.311 "agreed by several experts";
- l.339 heading "Weights and experts";
- l.345 "expert intuition";
- l.611 Takeaway "by several experts".
l.342 is McLeod's "expert", quoted, so it is exempt. p096 is to refer back to Ch. 2 §2.4.6 once the definition is approved.

## Terminology unit (2026-12-07)

Author's terminology rulings of 2026-12-07 (MEMORY.md decision log) checked against `draft.md`: (1) W1 "below 25 kg"; (2) selection by frequency; (3) 3.5–5 t band; (4) lifting beam = below-the-hook spreader only; (5) access for frequent work; (6) CARD [ASK] items.

- No changes needed. Ch. 4 has no weight-band values, no restatement of the matrix selection rule (p160 takes the class D and E lines as selected; the lift-importance weighting by frequency band does not contradict ruling 2), and no 3.5–5 t band text.
- "Lifting beam" occurs four times (hook load paragraph, Trap, Checklist, Takeaway), each as rigging carried on the crane hook, i.e. the below-the-hook spreader: correct under ruling 4, unchanged.
- Checks: `desk.py ids ch04` (no IDs added); stylecheck: pre-existing "utilisation" word-choice hits and [CHECK] markers only; copycheck: hits only in References.

## EIC line-by-line fixes (2026-12-07)

**(a) Bundle extractor self-weight 4.0 t → 5.0 t.** 4.0 t was below the only verified range for a crane-suspended extractor of this type: Peinemann ABE, 5,000–13,500 kg (ch05 research.md, §1 table; cited as Peinemann n.d.-a in Ch. 5). Footnote [^4] (p174) added at Table 4.6 L1; Peinemann (n.d.-a) added to References with the Ch. 5 key and wording.

Required = hook × 1.15, rounded up to 0.01 t. Utilisation = hook ÷ chart capacity (Table 4.7, next radius outward).

| Lift | Part + rigging + extractor | Hook (old → new) | × 1.15 | Required (old → new) | Check | Utilisation (old → new) |
|---|---|---|---|---|---|---|
| L1, P1, 100 t @ 12 m = 24.0 t | 9.0 + 0.5 + 5.0 | 13.5 → 14.5 t | 16.675 | 15.53 → 16.68 t | 16.68 ≤ 24.0 OK; 60 t @ 12 m 13.0 too low | 56% → 60% (14.5/24.0 = 60.4%) |
| L1, P2, 60 t @ 8 m = 22.0 t | same | same | same | same | 16.68 ≤ 22.0 OK | 61% → 66% (14.5/22.0 = 65.9%) |
| L5 after move, P1, 100 t @ 12 m = 24.0 t | 7.0 + 0.5 + 5.0 | 11.5 → 12.5 t | 14.375 | 13.23 → 14.38 t | 14.38 ≤ 24.0 OK | 48% → 52% (12.5/24.0 = 52.1%) |
| L5 before move (p145), P1, 200 t @ 28 m = 14.5 t | same | same | same | same | 14.38 ≤ 14.5 OK (0.12 t spare); 100 t @ 28 m 6.5 too low | 79% → 86% (12.5/14.5 = 86.2%) |

Changed: Table 4.1 (L1, L5 rows), Table 4.6 (L1, L5 rows), Table 4.8 (L1 at P1 and P2), p145 (79% → 86%), p147 (11.5 t → 12.5 t; 48% → 52%).

Checked, unchanged:
- p127 "L1 the heaviest hook load": 14.5 t > L5 12.5 t > L4 7.2 t. Holds.
- p149 L4 sensitivity (8.5 / 1.15 − 7.2 = 0.19 t, "about 0.2 t"): L4 has no extractor. Unaffected.
- Crane classes: no selection changes. P1 100 t for L1–L5; P2 60 t still serves L1; L5 before the move still needs the 200 t class. Table 4.9 and p135, p143 unaffected.
- Note for EIC: before the move, L5 at 86% is now above Sutton's 80% lifting-plan trigger, and its required capacity clears the 200 t chart by only 0.12 t. p145 prose left as is apart from the percentage.
- Remaining "11.5 t" hits are chart capacities (Table 4.1 L3, Table 4.8 L4 at P3), correct.

**(b) Uncited references removed.** Grep for "1996", "Nertney", "Bullock", "ERDA": Dhillon (1996) and Nertney & Bullock (1976) appeared only in References. Both removed. "1996" in the text is Barringer & Weber (kept).

Checks: `desk.py ids ch04`: 1 ID added (p174, the footnote); no existing ID changed. Stylecheck: only the pre-existing "utilisation" word-choice hits (defined term) and the 3 existing [CHECK] markers.

- p145 (EIC, 2026-12-07): added "At 86% it would also exceed Sutton's 80% trigger (§4.4.1) and need a lifting plan at every shutdown, with only 0.12 t between the required 14.38 t and the chart's 14.5 t." Follows from Table 4.7 and §4.4.1; no new source.

- p145 area (l.145) and Standards cited (l.635), EIC/RES 2026-12-07: NORSOK R-003 current edition R-003:2017+AC:2018 (also AC:2019); content claim keeps [CHECK] (research [S]).
- p003 (EIC, 2026-12-07): opening sentence now "The lifting matrix of Chapter 2, which sets the handling mitigation for each removable equipment part, assigns some parts to mobile cranes: handling classes D and E." (risk-mitigation reading of Ch. 2).

## New-direction unit (2026-12-07)

Author's direction (MEMORY 2026-12-07, "Direction after the book critique") applied with EIC's brief and EIC's equation-source message. Backup before the unit: scratchpad `ch04-pre-newdir.md`.

**Written from practice.** New or rewritten from the APD items of research.md: one usable crane side, long radii, 60–700 t classes in one package and the diesel fire pump (p164, p223; U4-055, U3-003, U2-048); blocked forklift side turns a lift blind (p176; U2-038, U2-080, U2-016); study disclaimer as the boundary (p225; U3-036, U4-032); governing named piece, estimate arithmetic (p047; U3-005, U4-060, U4-073); minimum hook height against a named reference (p048; U3-014); areas first and crane-position criteria, lettered positions (p182; U4-005, U4-006, U5-016); 1.5 m hook allowance (p073; U3-002); chart set-up recorded, weather hold points (p193; U3-081, U4-074, U5-079); outrigger rules (p084; U5-076, U4-011); combination rule with chart re-read (p203; U4-004, U3-082); roof sections (p216; U4-051). Offshore capacity-by-radius from the author's tool practice (p060). All project values carry `[CHECK: author, …]`.

**Digest prose cut** to the author's sentence with a citation at its end: p023, p028, p051, p054, p056, p058, p059, p068, p095, p098, p099, p103, p104, p105, p107, p114, p115, p157, p168. Retired: p020 (Franck), p170 (Raheja quote, now one citation in p175), p029 (merged into p028, later split again as p224), p165 (merged into p054), p166 (merged into p058), p106 (merged into p105). Dropped references: US DoD MIL-HDBK-472 (no longer cited).

**[ASK: anecdote] slots:** none were in the Ch. 4 text (grep: 0). Nothing removed; A7 and A8 stay on author-asks list A. Why Bother now stands on the author's practice cases (p164, p223, p175, p176).

**Standards (jurisdiction-neutral, at the edition and clause read):** p177 L113 guidance para. 215 (initial vs individual planning); p040 Havtil §92 / TOR §62 / Facilities §13 → NORSOK R-003, R-005:2024, R-002 App. B (replaces the unverified [S] "material handling plan" claim; author-asks D6 to be updated by EIC); p042 + p226 LOLER reg. 8, Directive 2009/104/EC Annex II 3.2.5, OSHA 1926.1432, BS 7121-1/-3, ASME P30.1, IOGP 376 (titles and editions only); Table 4.4 L113 ACOP 230–232, 237, guidance 234, §92, Directive 3.2.3; p105 Directive 3.2.1; p060 EN 13852-3:2021 3.13, EN 13852-1:2025, API Spec 2C 8th ed.; p046 OSHA 1910.180(a)(26), 1926.1401; p192 1910.180(h)(1)(i); p083/p202 Liebherr UpLoad 02/2022 [V], BS 7121-3 Annex C by name only. **"Legally binding" unchanged** (p033, Table 4.3 p036, Takeaway p161) until the author rules on RES's wording (author-asks D-list).

### Equations and sources

| Eq. | Formula | Para | Source |
|---|---|---|---|
| 4.1 | W_hook = W_part + W_rig + W_block + W_dev | p178 | OSHA 1910.180(a)(26), 1926.1401 [V] (load includes load-attaching equipment); no dynamic factor |
| 4.2 | h_hook = h_ref + h_part + h_rig + c_h | p180 | [CHECK: author, formula]; practice U3-014 |
| 4.3 | R = √((x_L−x_C)² + (y_L−y_C)²) | p183 | [CHECK: author, formula]; tool practice (XY distance) |
| 4.4 | h_tip = h_hook + a_hb; L_b ≥ √(R_f² + (h_tip−h_0)²) | p185 | [CHECK: author, formula] |
| 4.5 | θ = arccos(R_f/L_b); h_0 + x_obs·tanθ ≥ h_obs + c_b | p187 | [CHECK: author, formula] |
| 4.6 | C_req = W_hook × (1 + m) | p190 | [CHECK: author, formula]; m = 0.15 illustrative (author ruling) |
| 4.7 | C_req ≤ C_chart | p191 | OSHA 1910.180(h)(1)(i) for not exceeding rated load; margin [CHECK: author] |
| 4.8 | u = W_hook / C_chart | p194 | [CHECK: author, formula]; 80% trigger Sutton 2017 Ch. 8 |
| 4.9 | ΔW = C_chart/(1+m) − W_hook | p198 | [CHECK: author, formula] |
| 4.10 | q = F/A ≤ q_allow | p200 | Liebherr 2022 [V] (worked method, 20% edge reduction, indicative ground values) |
| 4.11 | A_req = F/q_allow | p201 | Liebherr 2022 [V] |

Not used here: sling leg T = W/(n·sin β) (Ch. 5). No CPA 75% rule.

### Number changes (illustrative hook block 1.0 t added to every lift; gross chart)

Basis: W_block = 1.0 t, one value for all classes, stated as illustrative for a 100 t class block [CHECK: author]. C_req = W_hook × 1.15, rounded to 0.01 t; u = W_hook / C_chart.

| Lift | W_hook old → new | C_req old → new |
|---|---|---|
| L1 | 14.5 → 15.5 t | 16.68 → 17.83 t |
| L2 | 1.7 → 2.7 t | 1.96 → 3.11 t |
| L3 | 0.4 → 1.4 t | 0.46 → 1.61 t |
| L4 | 7.2 → 8.2 t | 8.28 → 9.43 t |
| L5 | 12.5 → 13.5 t | 14.38 → 15.53 t |

**Table 4.8 (per position):**

| Lift/pos | Class old → new | Chart old → new | u old → new |
|---|---|---|---|
| L1 P1 | 100 t (unchanged) | 24.0 | 60% → 65% |
| L2 P1 | 60 t | 13.0 | 13% → 21% |
| L3 P1 | 60 t | 6.0 | 7% → 23% |
| L4 P1 | **100 t → 200 t** (9.43 > 8.5) | 8.5 → 18.5 | 85% → 44% |
| L1 P2 | 60 t | 22.0 | 66% → 70% |
| L2 P2 | 60 t | 22.0 | 8% → 12% |
| L3 P2 | 60 t | 8.5 | 5% → 16% |
| L4 P2 | 200 t | 14.5 | 50% → 57% |
| L4 P3 | 100 t | 11.5 | 63% → 71% |

Column "Required capacity" added to Table 4.8.

**Table 4.1 (final, all at P1):** set-up 100 t → **200 t class** for all lifts. Chart: L1 24.0 → 46.0; L2 24.0 → 46.0; L3 11.5 → 24.0; L4 8.5 → 18.5; L5 24.0 → 46.0. u: L1 60% → 34%; L2 7% → 6%; L3 3% → 6%; L4 85% → 44%; L5 52% → 29%. Flags: L4 "lifting plan required (>80%)" → "crane class set by radius; ≤ 20 m allows 100 t class (layout finding)"; L5 unchanged.

**Table 4.2:** set-up 100 t → 200 t class with 2.0 × 2.0 m mats; findings add the A-305 radius item.

**Table 4.6:** new column Hook block 1.0 t; hook loads and required capacities as above.

**Table 4.7:** values unchanged; caption now states boom 46 m and gross basis.

**Table 4.5:** coverage anchor 3 "one lift of low importance needs another position" → "… not covered" (removes the double count with crane fleet, critique); caption notes levels 2 and 4.

**Table 4.9:** two options → three. Old: P1 100 t 1/1/1/3 = 1.50; P2+P3 3/5/4/3 = 3.70. New: A P1 200 t 1/3/1/3 = 0.30+0.75+0.20+0.75 = **2.00**; B P1+P3 two 100 t 1/5/1/4 = 0.30+1.25+0.20+1.00 = **2.75**; C P2+P3 1/5/4/3 = 0.30+1.25+0.80+0.75 = **3.10**. Ranking unchanged in kind (one crane at P1 first). p143 differences: A–B 0.75 (fleet 0.50, interference 0.25); A–C 1.10 (fleet 0.50, ground 0.60).

**Prose values:** p135 new (L4 without block 8.28 ≤ 8.5, 0.22 t spare); p145 L5 before move: 200 t class at 86% with 0.12 t spare → beyond the chart (15.53 > 14.5); p147 L5 after move 100 t 24.0 t, 52% → 200 t 46.0 t, 29%; p149 L4 85% flag and "about 0.2 t" → no lift ≥ 80%, L4 44%, ΔW 7.89 t; 100 t class fits all if L4 radius ≤ 20 m (9.43 ≤ 11.5, u 71%); p173 "200 t class" → "beyond the 200 t class". Crane-class changes: L4 at P1 (100 → 200 t), hence the selected crane (100 → 200 t); L5-before-move (200 t → none in chart).

**New worked numbers:** L3 geometry: R = √(16.2² + 7.8²) = 17.98 → 18.0 m; h_hook = 38.0+0.8+1.5+1.0 = 41.3 m; h_tip 42.8 m; L_b ≥ √(18.0² + 40.8²) = 44.59 → 46 m; θ = 66.96° → 67.0°; boom over E-301 at 7.0 m: 2.0 + 16.49 = 18.5 m ≥ 8.0 m. L4 reserve: 18.5/1.15 = 16.09; −8.2 = 7.89 t; P3: 11.5/1.15 = 10.00; −8.2 = 1.80 t. Mats: 0.6 × 0.6 × 0.8 = 0.288 m²; 600/0.288 = 2,083 kN/m²; A_req = 600/200 = 3.0 m²; 600/4.0 = 150 kN/m². Illustrative inputs: F 600 kN, q_allow 200 kN/m², float 0.6 m, h_0 2.0 m, valve 0.8 m, rigging 1.5 m, clearances 1.0 m and 2.0 m.

### Abbreviations expanded at first use (cards/glossary-seed.md part 2)
HSE, ACOP (p177); LOLER, EU, EEA, OSHA (p042); CMMS (p103); SIMOPs (p104, kept); MEWP (p216); FEED (Traps, kept); EPC and Y/N/NA (Checklist). Designations not expanded: NORSOK, BS, EN, ISO, ASME, API, IOGP, CFR, EC, AC. LORA no longer used (written in full in p099). UK/US exempt. Liebherr LTM is a product name.

### Other
- Margin vs trigger sentence: p196. Chart basis: p008, p228, Table 4.7 caption.
- Figures: specs `figures/ch04-1.md` (Fig. 4.1, was "to be drawn"), `figures/ch04-2.md` (new Fig. 4.2, boom geometry).
- Checklist 4 is a form (p159 + p217–p222): header, C4.1–C4.15 rows with Y/N/NA, evidence, remark; C4.16–C4.24 per-lift key with a lift × check grid; open items; sign-off.
- Critique MAJORs not in the CQA list, handled partly: one boom length now explained as a stated simplification with [CHECK] (p129); set-down radii stated (p123); q = F/A, mat sizing, allowable value (p200–p215); wind one sentence (p193); double count fixed (p090, Table 4.5). Not handled: tandem lifts and derating for class E (author input needed).
- IDs: 55 added (p175–p229); retired p020, p029, p106, p165, p166, p170. No existing ID changed.
- Words 13,726 → 17,106 (equations, worked numbers, checklist form and practice text; digest prose cut).

### Open author questions
1. Hook load and chart convention: does he count the hook block (gross charts) for the catalogues he uses, and a typical block mass for the 100 t class?
2. Confirm Eq. 4.2–4.6, 4.8, 4.9 as his method; the 1.5 m hook allowance; reading all example lifts at one boom length.
3. Confirm the practice cases and project values (p164, p223, p176, p047, p084, p182, p203, p216).
4. The example's crane is now 200 t class (L4 radius); accept the reworked story, with the A-305 finding open?
5. Tandem lifts (class E) and derating: what goes in Ch. 4?
6. Offshore: on-board chart line for maintenance lifts (p060).
7. "Legally binding" wording (D-list, pending).

## CQA return fixes (23:16:44 version)

qa/ch04-report.md, last section: 0 BLOCKER, 5 MUST-FIX, 3 SUGGESTION. Backup: scratchpad `ch04-pre-cqa-return.md`.

| Item | ID | Fix |
|---|---|---|
| EIC-M1 hook block by class | p127, p228, p008, p125, p133, p007, p134, p204, p205, p135, p211, p212, p145, p147, p149 | Block is a class property: 100 t class 1.0 t, 200 t class 1.6 t (illustrative, [CHECK: author, hook block masses]); 60 t rows keep 1.0 t on the safe side. Method sentence in p228: the hook load is final only once the class is chosen; the check is repeated once with the selected class's block. Table 4.6 = first pass (100 t block, caption says so). |
| M1 EN 13852-3 scope | p060, p230 | "For light offshore cranes, of up to 15 t rated capacity … (EN 13852-3:2021, 3.13 and Fig. 1)". Design-standard sentence split off as p230. |
| M2 LCC owner | p114 | Points to Chapter 2 (§2.5.4, Eq. 2.1–2.3); Gullo & Dixon §6.4.6 kept for baseline, sensitivity, downtime (p115). Barringer & Weber no longer cited; reference removed. |
| M3 | p193 | [CHECK: author, project case] added. |
| M4 | p163 | References sorted alphabetically; "Standards cited" line last. |
| S1 | p096, p097, p098 | McLeod/Kahneman/French digest reduced to end-of-sentence citations. |
| S2 | p218 | C4.5 "All other handling safety criteria…". |
| S3 | p226 | IOGP Report 376 "(published 2006, last reviewed 2022)". |

**Values old → new (200 t class lines, block 1.0 → 1.6 t):**

| Place | Value | Old → new |
|---|---|---|
| Table 4.1 L1 | hook / C_req / u | 15.5 → 16.1 t / 17.83 → 18.52 t / 34% → 35% |
| Table 4.1 L2 | hook / C_req / u | 2.7 → 3.3 t / 3.11 → 3.80 t / 6% → 7% |
| Table 4.1 L3 | hook / C_req / u | 1.4 → 2.0 t / 1.61 → 2.30 t / 6% → 8% |
| Table 4.1 L4 | hook / C_req / u | 8.2 → 8.8 t / 9.43 → 10.12 t / 44% → 48% |
| Table 4.1 L5 | hook / C_req / u | 13.5 → 14.1 t / 15.53 → 16.22 t / 29% → 31% |
| Table 4.8 L4 P1 | required / u | 9.43 → "9.43 t (100 t block); 10.12 t (200 t block)" / 44% → 48% |
| Table 4.8 L4 P2 | required / u | same / 57% → 61% (8.8/14.5 = 60.7%) |
| Table 4.8 L1, L2, L3 (P1, P2), L4 P3 | — | unchanged (60 and 100 t classes, 1.0 t block) |
| p205 | second line added | W_hook 8.8 t; C_req 10.12 t |
| p211 P1 | C_req / u / ΔW | 9.43 → 10.12 t / 0.44 → 0.48 / 7.89 → 7.29 t (16.09 − 8.8) |
| p211 P3 | — | unchanged (9.43 t, 0.71, 1.80 t) |
| p212 | text | "almost 8 t" → "more than 7 t" |
| p145 L5 before move | C_req | 15.53 → 16.22 t (> 14.5 t: still beyond the chart) |
| p147 L5 after move | C_req / hook / u | 15.53 → 16.22 t / 13.5 → 14.1 t / 29% → 31%; 100 t comparison "at 24.0 t against 15.53 t" |
| p149 | u L4 / ΔW | 44% → 48% / 7.89 → 7.29 t |
| p135 | text | adds "its heavier block included (L4: 10.12 t against 18.5 t)" |

Conclusions hold: no class changes; 200 t class at P1 still selected; no lift ≥ 80%; L4 ≤ 20 m would allow the 100 t class (100 t block values unchanged); L5 before the move still beyond the chart. Unaffected: Table 4.9 (scores, no numbers from hook loads), p152 trap ("the hook block alone moved L4 into the next crane class": 8.28 ≤ 8.5 without block, 9.43 > 8.5 with the 100 t block), mat and ground pressure (F = 600 kN is an illustrative catalogue value, not derived from the hook load), L3 geometry.

Checks: desk.py ids (1 ID added, p230; 224 IDs); stylecheck known hits only; copycheck only References; no prose paragraph over 130 words.

## EIC line-by-line fixes, round 2 (2026-12-07)
- EIC-M1 p117: "as-built review (Chapter 6, §6.4.10)".
- EIC-S1 checklist: C4.5 and C4.6 texts swapped (live plant first, then all other criteria); IDs unchanged.

## Reopen 2026-12-08 (EIC rulings after BookCritique round 2)

Backup before edits: `/tmp/claude-1000/s/651561425372/scratchpad/ch04-pre-reopen.md`. Calculation script (re-runnable by CQA): `/tmp/claude-1000/s/651561425372/scratchpad/ch04calc.py`; all its inputs and results are copied below so the scratchpad can be deleted.

### Fix → ID

| Ruling | IDs | Change |
|---|---|---|
| B1 every lift is planned | p169, p037, p231 (new), p038, p043, p112, p195, p196, C4.1/C4.24 (p218, p219), p152 trap 1, p161 takeaway 2 | Every lift is planned under the site regime; the flag marks lifts needing a written lifting plan for a complex or critical lift under the project's triggers; Sutton's list is "one published set" (p231). Flag label now "complex or critical lift". Output never called a lifting plan. |
| 1 Load chart | p129, p130, p131, p232 (new), p008, p007, p134 | Table 4.7 rebuilt: per class, 2–3 boom lengths × 7 radii; each lift read at its own boom (Eq. 4.3). "One boom length for all" sentence and its [CHECK: author] removed. |
| 2 Hook block per class | p127, p126, p133, p205 | 60 t 0.5 t; 100 t 0.7 t; 200 t 1.6 t, illustrative, [CHECK … (D29)]. |
| 3 Hook allowance per class | p073, p127, p208, p209, p233 (new) | 60 t 1.8 m; 100 t 2.5 m; 200 t 3.0 m, [CHECK … (D30)]. L3 boom redone: 45.97 m needed → 49 m read (was 44.6 → 46 m). |
| 4 Recompute | p007, p126, p134, p135, p205, p210–p212, p145, p147, p149, p173, p152 | See value tables below. |
| 5 Road closure | p010 (Table 4.2), p142 (Table 4.9), p143, figures/ch04-1.md | One wording: "the main road is closed along the crane footprint and its exclusion zone; emergency access by the south road". Base about 8.5 m × 9 m stated in Table 4.2 and p143. Interference A stays 3 (reason in p143: road closed, but alternative emergency access = anchor 3 of Table 4.5). B stays 4, reason reworded (main road closed + south road partly blocked = emergency alternative narrowed). |
| 6 F = 600 kN | p083, p137 | Kept; stated as the worst lift of the set at the worst slewing angle, from the set-up's outrigger-load data, "about half the maximum support force of a crane of this class", not the class maximum. Mat equation rechecked: unchanged values. |
| 7 Equations | p072, p183 (retired), p184, p073, p185, p187, p190, p191 (retired), p192, p078, p194 (retired), p195, p196, p198, p199, p200, p201 (retired), p181, p186, p188, p008, p204, p206, p208, p210, p213, p218, p219, figures/ch04-2.md | 11 → 7 numbered; map below. CHECK removed from Pythagoras (now inline, elementary), C ≤ C_chart (rated capacity, OSHA example, merged into Eq. 4.5), u (inline, elementary ratio), q = F/A and A_req (Eq. 4.7, Liebherr 2022). "the regulator's rule" → "lifting regulations … (for example OSHA …)" (critique minor). |
| 8 L113 ISBN | p163 | ISBN 978 0 7176 6586 0. |
| 9 Repetition | p056 (shortened, points to §3.4.7), p057 (retired footnote), p098, p099 (retired: repeat Ch. 2 p129 "relative not absolute" and p073 "recorded with reason"), p152 traps 15 → 9 (merged pairs), p140/p143 (parallel-work rule moved after the scores, critique minor on anchoring) | French et al. (2011) reference removed (only cited in p098). |
| 10 Gate | whole draft, p163 | All remaining [CHECK]s are author items with D tags. Catalogue CHECK closed with "consulted December 2026" (RES table option 2). |
| Extra (critique minor) | p184 | Extractor lift: the radius changes as the bundle is withdrawn; both ends of the pull measured. |
| Coordinator: cherry picker ruling | — | Ch. 4 mentions a MEWP only in p216 (roof spans removed under a turbine shelter), with no set-up surface; no change needed. |

Cut-list items not applied, with reason: §4.3 Texas case (p023/p024) is told only here and p068 refers back to it; p034, p040–p042 do not repeat another chapter (p042 now carries the B1 legal frame); Table 4.4 "Published support" column holds the sources of each criterion (removing it would leave criteria unsourced); p114–p115 already point to Ch. 2 and keep only the crane-specific downtime; takeaways kept at 10 (VOICE.md requires 6–10, not 5).

### Equation renumbering

| Old | New |
|---|---|
| 4.1 hook load | 4.1 |
| 4.2 hook height | 4.2 |
| 4.3 radius (Pythagoras) | inline in p072, unnumbered |
| 4.4 boom tip and length | 4.3 |
| 4.5 boom angle and obstruction | 4.4 |
| 4.6 required capacity + 4.7 C_req ≤ C_chart | 4.5 (`C_req = W_hook × (1 + m) ≤ C_chart`) |
| 4.8 utilisation | inline in p078, unnumbered |
| 4.9 weight reserve | 4.6 |
| 4.10 q = F/A + 4.11 A_req | 4.7 |

Other chapters cite only Eq. 4.1 (Ch. 5 p028, :375, :450, :547, C5.41; Ch. 8 :446, C8.6.8): number unchanged.

### Inputs (all illustrative)

- Classes: block 0.5 / 0.7 / 1.6 t; hook allowance 1.8 / 2.5 / 3.0 m (60 / 100 / 200 t). Pivot h_0 = 2.0 m at the slewing centre (R_f = R). Margin m = 0.15. C_req rounded up to 0.01 t.
- Hook heights needed (Eq. 4.2): L1 9.0, L2 6.0, L3 41.3, L4 17.0 (12.0 + 1.0 part + 3.0 rigging + 1.0 clearance), L5 9.0 m.
- Boom read = shortest tabulated boom ≥ L_b from Eq. 4.3; chart radius = next tabulated radius ≥ R.

### New Table 4.7 and its basis

| Class | Boom | 8 | 10 | 12 | 16 | 20 | 24 | 28 m |
|---|---|---|---|---|---|---|---|---|
| 60 t | 20 m | 20.0 | 14.0 | 11.0 | 7.5 | – | – | – |
| 60 t | 31 m | 17.0 | 14.0 | 11.0 | 7.5 | 5.5 | 4.0 | 3.0 |
| 60 t | 45 m | 7.0 | 7.0 | 7.0 | 6.0 | 4.5 | 3.5 | 2.5 |
| 100 t | 31 m | 28.0 | 25.0 | 21.0 | 15.0 | 11.0 | 8.0 | 6.5 |
| 100 t | 49 m | 11.5 | 11.0 | 10.0 | 8.5 | 7.5 | 6.5 | 5.5 |
| 200 t | 41 m | 62.0 | 55.0 | 48.0 | 38.0 | 30.0 | 23.0 | 18.0 |
| 200 t | 49 m | 39.0 | 39.0 | 36.0 | 29.0 | 25.0 | 21.0 | 18.0 |

Basis: research.md "Calibration for worked examples" [V] tables, every value at or below the calibration value for the comparable boom (60 t: L60 31.2/45.1 m; 100 t: L100 31/49.1 m; 200 t: L230 40.9/48.9 m), rounded down; EIC anchors met (60 t: 7.0 @10 on 45 m, 14.0 @10 on 31 m, 20.0 @8 on short boom ≤ 21; 100 t: 25/11 @10/20 on 31 m, 11/7.5 on 49 m; 200 t: 55/30 on 41 m, 39/25 on 49 m, 39 being rounded down from "about 40"). The 60 t 20 m row has no calibration beyond 8 m: its 10–16 m values are set equal to the 31 m row (conservative, since capacity falls as the boom extends); its 20–28 m cells are "–" (not used). The 200 t class follows the L230 (EIC anchors); the older LTM 1200-5.1 reprint [S] is lower on the 49 m boom (29.3 @10, 12.8 @28): the 200 t 49 m row is only used for L3 (2.30 t needed vs 25.0 t), so the conclusion does not depend on it. Script asserts the chart is monotone (non-increasing with radius and with boom length).

### Computations (script output)

| Lift @ pos. | Class | W_hook | C_req | L_b needed | Boom read | Chart | Fits | u | ΔW |
|---|---|---|---|---|---|---|---|---|---|
| L1 @P1 R10→10 | 60 | 15.0 | 17.25 | 13.32 | 20 | 14.0 | no | — | — |
| | 100 | 15.2 | 17.48 | 13.79 | 31 | 25.0 | yes | 60.8% | 6.54 |
| | 200 | 16.1 | 18.52 | 14.14 | 41 | 55.0 | yes | 29.3% | 31.73 |
| L2 @P1 R9→10 | 60 | 2.2 | 2.53 | 10.71 | 20 | 14.0 | yes | 15.7% | |
| | 200 | 3.3 | 3.80 | 11.40 | 41 | 55.0 | yes | 6.0% | |
| L3 @P1 R18→20 | 60 | 0.9 | 1.04 | 44.87 | 45 | 4.5 | yes | 20.0% | |
| | 100 | 1.1 | 1.27 | 45.51 | 49 | 7.5 | yes | 14.7% | |
| | 200 | 2.0 | 2.30 | 45.97 | 49 | 25.0 | yes | 8.0% | |
| L4 @P1 R22→24 | 60 | 7.7 | 8.86 | 27.68 | 31 | 4.0 | no | | |
| | 100 | 7.9 | 9.09 | 28.11 | 31 | 8.0 | no | | |
| | 200 | 8.8 | 10.12 | 28.43 | 41 | 23.0 | yes | 38.3% | 11.20 |
| L5 after move @P1 R11→12 | 100 | 13.2 | 15.18 | 14.53 | 31 | 21.0 | yes | 62.9% | 5.06 |
| | 200 | 14.1 | 16.22 | 14.87 | 41 | 48.0 | yes | 29.4% | 27.64 |
| L5 before move @P1 R27→28 | 100 | 13.2 | 15.18 | 28.62 | 31 | 6.5 | no | | |
| | 200 | 14.1 | 16.22 | 28.79 | 41 | 18.0 | yes | 78.3% | 1.55 |
| L1 @P2 R7→8 | 60 | 15.0 | 17.25 | 11.24 | 20 | 20.0 | yes | 75.0% | 2.39 |
| L2 @P2 R7→8 | 60 | 2.2 | 2.53 | 9.09 | 20 | 20.0 | yes | 11.0% | |
| L3 @P2 R14→16 | 60 | 0.9 | 1.04 | 43.42 | 45 | 6.0 | yes | 15.0% | |
| L4 @P2 R26→28 | 100 | 7.9 | 9.09 | 31.34 | 49 | 5.5 | no | | |
| | 200 | 8.8 | 10.12 | 31.62 | 41 | 18.0 | yes | 48.9% | 6.85 |
| L4 @P3 R18→20 | 60 | 7.7 | 8.86 | 24.62 | 31 | 5.5 | no | | |
| | 100 | 7.9 | 9.09 | 25.10 | 31 | 11.0 | yes | 71.8% | 1.67 |
| L4 @P1 at 20 m | 100 | 7.9 | 9.09 | 26.58 | 31 | 11.0 | yes | 71.8% | 1.67 |

L3 geometry (200 t): R = √(16.2² + 7.8²) = √(262.44 + 60.84) = 17.98 → 18.0 m; h_hook 41.3; h_tip 44.3; L_b ≥ √(324.0 + 42.3² = 1789.29) = √2113.3 = 45.97 → 49 m; θ = arccos(18/49) = 68.4°; boom over E-301 platform 2.0 + 7.0 × tan 68.4° (2.526) = 19.7 m ≥ 8.0 m; tip reached 2.0 + 49 sin 68.4° = 47.6 m ≥ 44.3 m.
L4 without block (100 t): 7.2 × 1.15 = 8.28 > 8.0 t, so the old claim "the block alone moves L4 into the next class" no longer holds; p135 and the trap are rewritten.
Ground: float 0.6 × 0.6 × 0.8 = 0.288 m²; 600/0.288 = 2,083 kN/m² > 200; A_req = 600/200 = 3.0 m²; 600/4.0 = 150 ≤ 200. F plausibility [B]: a 200 t class crane with full counterweight weighs about 130 t (carrier ≈ 60 t + 72 t counterweight, research.md calibration) ≈ 1,300 kN, an even quarter share ≈ 330 kN; the set's largest load moments (L4 8.8 t × 24 m ≈ 211 tm; L1 16.1 t × 10 m ≈ 161 tm) are well below chart limits, so a worst-pad value near 600 kN, about half the class maximum of about 1,110 kN [V L230], is plausible as an illustrative value.
Table 4.9 totals unchanged: A 0.30 + 0.75 + 0.20 + 0.75 = 2.00; B 0.30 + 1.25 + 0.20 + 1.00 = 2.75; C 0.30 + 1.25 + 0.80 + 0.75 = 3.10.

### Old → new values

| Place | Item | Old | New |
|---|---|---|---|
| Table 4.1 L1 | hook / C_req / radius / boom / chart / u | 16.1 / 18.52 / 10→12 m / 46 / 46.0 / 35% | 16.1 / 18.52 / 10→10 m / 41 / 55.0 / 29% |
| Table 4.1 L2 | same | 3.3 / 3.80 / 9→12 / 46 / 46.0 / 7% | 3.3 / 3.80 / 9→10 / 41 / 55.0 / 6% |
| Table 4.1 L3 | same | 2.0 / 2.30 / 18→20 / 46 / 24.0 / 8% | 2.0 / 2.30 / 18→20 / 49 / 25.0 / 8% |
| Table 4.1 L4 | same | 8.8 / 10.12 / 22→24 / 46 / 18.5 / 48% | 8.8 / 10.12 / 22→24 / 41 / 23.0 / 38% |
| Table 4.1 L5 | same | 14.1 / 16.22 / 11→12 / 46 / 46.0 / 31% | 14.1 / 16.22 / 11→12 / 41 / 48.0 / 29% |
| Table 4.6 (100 t block) | block; hook / C_req L1–L5 | 1.0 t; 15.5/17.83, 2.7/3.11, 1.4/1.61, 8.2/9.43, 13.5/15.53 | 0.7 t; 15.2/17.48, 2.4/2.76, 1.1/1.27, 7.9/9.09, 13.2/15.18; hook-height column added |
| Table 4.8 L1 P1 | C_req / class / chart / u | 17.83 / 100 t (60 t 13.0) / 24.0 / 65% | 17.48 / 100 t (60 t 14.0 vs 17.25) / 25.0 / 61% |
| Table 4.8 L2 P1 | | 3.11 / 60 / 13.0 / 21% | 2.53 / 60 / 14.0 / 16% |
| Table 4.8 L3 P1 | | 1.61 / 60 / 6.0 / 23% | 1.04 / 60 / 4.5 / 20% |
| Table 4.8 L4 P1 | | 9.43; 10.12 / 200 (100 t 8.5) / 18.5 / 48% | 10.12 / 200 (100 t 8.0 vs 9.09) / 23.0 / 38% |
| Table 4.8 L1 P2 | | 17.83 / 60 / 22.0 / 70% | 17.25 / 60 / 20.0 / 75% |
| Table 4.8 L2 P2 | | 3.11 / 60 / 22.0 / 12% | 2.53 / 60 / 20.0 / 11% |
| Table 4.8 L3 P2 | | 1.61 / 60 / 8.5 / 16% | 1.04 / 60 / 6.0 / 15% |
| Table 4.8 L4 P2 | | 9.43; 10.12 / 200 (100 t 6.5) / 14.5 / 61% | 10.12 / 200 (100 t 5.5 on 49 m) / 18.0 / 49% |
| Table 4.8 L4 P3 | | 9.43 / 100 (60 t 6.0) / 11.5 / 71% | 9.09 / 100 (60 t 5.5 vs 8.86) / 11.0 / 72% |
| p205 | L4 first pass | 8.2 t; 9.43 t | 7.9 t; 9.09 t (200 t line unchanged 8.8; 10.12) |
| p211 P1 | chart / u / ΔW | 18.5 / 0.48 / 7.29 | 23.0 / 0.38 / 11.20 |
| p211 P3 | C_req / chart / u / ΔW | 9.43 / 11.5 / 0.71 / 1.80 | 9.09 / 11.0 / 0.72 / 1.67 |
| p212 | | "more than 7 t"; 1.80 t | "more than 11 t"; 1.67 t |
| p135 | L4 100 t | 9.43 vs 8.5; without block fits (8.28, 0.22 spare) | 9.09 vs 8.0; without block 8.28 still does not fit |
| p209 L3 | a_hb / h_tip / L_b / boom / θ / boom height at obstruction | 1.5 / 42.8 / 44.6 / 46 / 67.0° / 18.5 | 3.0 / 44.3 / 45.97 / 49 / 68.4° / 19.7 |
| p145 L5 before move | | 16.22 > 14.5 "beyond the chart" | 16.22 ≤ 18.0, u 78%, ΔW 1.55: within the chart; still fails the safety gate |
| p147 L5 after move | chart / u / 100 t alternative | 46.0 / 31% / 24.0 vs 15.53 | 48.0 / 29% / 21.0 vs 15.18 |
| p149 | u L4 / ΔW / L4 at 20 m | 48% / 7.29 / 9.43 vs 11.5, 71% | 38% / 11.20 / 9.09 vs 11.0, 72% |
| p173 | | "a crane beyond the 200 t class" | "a lift over a live pipe rack at 78% of the 200 t class chart, or a second staging area" |
| Table 4.9 | scores / totals | A 2.00, B 2.75, C 3.10 | unchanged (wording of interference cells only) |
| Final crane | | 200 t class at P1, option A | unchanged |

Conclusion changes: (1) L5 before the move is now within the chart (78%) and is ruled out by the gate alone, not by capacity; (2) L4 no longer fits the 100 t class even without its block, so the "block alone moves L4" example is gone (trap now states the block adds 0.5–1.6 t per lift, more than the 0.3 t valve); (3) option C stays feasible with L1 at 75% on the 60 t short boom. Selected option, class and position unchanged.

### Checks
- desk.py ids: 220 IDs, unique; retired p057, p098, p099, p183, p191, p194, p201; new p231, p232, p233.
- stylecheck: only baseline hits (utilisation word choice, parentheses spacing at :14/:305, numeral at References "8.") plus [CHECK] markers.
- copycheck: only reference titles in p163.
- No paragraph over 130 words (References block excepted). No "turnaround", no mh_navis.

### Open for the author (D tags; ask EIC to update chapters/author-asks.md)
- D29: block masses per class 0.5/0.7/1.6 t, chart convention. D30: equations 4.2–4.6 (renumbered) and the class hook allowances 1.8/2.5/3.0 m; the "one boom length" part of D30 is obsolete. D32: worked example values changed as above (conclusion unchanged). D34 offshore chart line. D31 practice cases; p193 (stack sections and flare tips) is tagged D31 but is not in the D31 ID list. D15 "legally binding" (p033, Table 4.3, MEMORY terminology) still open, untouched. D33 tandem lifts still open.
- For EIC: Ch. 5 p547 still uses "a hook block of 1.0 t, illustrative for the crane class (§4.5.2)"; Ch. 4 now has 0.7 t (100 t) and 1.6 t (200 t). Critique items outside this reopen and not applied: EN 13000 / ISO 4301 / ASME B30.5 and the dynamics wording at p179 (no edition read by RES).

## 2026-12-08: CQA RETURN M1–M2 and EIC line-by-line
- M1 p135: the 60 t class reaches the column only on its 45 m boom; sentence corrected.
- M2: "formula" CHECK removed from Eq. 4.3, 4.4 and 4.6 (elementary geometry and algebra); D30 kept on Eq. 4.2, the Eq. 4.5 margin and the hook allowance.
- M3 (figures/ch04-2.svg stale): EIC owns it; redraw after sign-off.
- CQA PASS at 04:36:16 (220 IDs). EIC line-by-line: all values recomputed and correct; added `[CHECK: author (D15)]` to "legally binding" at p033 and Table 4.3 (04:37:29).

## 2026-12-08: Plan coordinates of the §4.5 example (illustrative; EIC figure finding)

Origin at the slewing centre of P1; x east, y north; metres. Every radius and position stated in §4.5 follows from this set (check: `figures/ch04-1.md` and the radius table below). Radii in Table 4.8 are the actual radii rounded to the whole metre.

| Point | x | y | Note |
|---|---|---|---|
| P1 | 0.0 | 0.0 | Main road (centre line x = 0; west road edge x = −5) |
| P2 | −7.0 | −13.5 | Paved area at the southern edge, south of E-301; south road centre line y = −16 |
| P3 | −36.0 | 0.6 | West road (centre line x = −36; unit edge x = −32) |
| L1 E-301 bundle | −7.6 | −6.5 | |
| L2 E-301 channel cover | −6.2 | −6.5 | |
| E-301 platform (Eq. 4.4 obstruction) | −6.8 | −1.6 | On the line P1–L3, 7.0 m from the pivot |
| L3 C-303 safety valve | −17.5 | −4.2 | 17.5 m W, 4.2 m S of P1 |
| L4 A-305 bundle | −20.1 | 9.0 | North-west of the unit, south of the rack |
| Pipe rack | — | 13 to 19 | East–west, live at shutdown |
| L5 E-307 bundle, before the move | −12.0 | 24.2 | North of the rack |
| L5 E-307 bundle, after the move | −10.6 | −2.9 | Next to E-301, south of the rack |

| Radius | Computed | Stated |
|---|---|---|
| P1–L1 / L2 / L3 / L4 | 10.00 / 8.98 / 18.00 / 22.02 | 10 / 9 / 18 / 22 |
| P1–L5 before / after | 27.01 / 10.99 | 27 / 11 |
| P2–L1 / L2 / L3 / L4 | 7.03 / 7.05 / 14.03 / 26.04 | 7 / 7 / 14 / 26 |
| P2–L5 before | 38.03 | beyond the chart (> 28) |
| P3–L4 | 17.98 | 18 |

Wording changed to fit (no radius or capacity changed): C-303 "in the middle of the unit" → "west of E-301"; A-305 "south-west corner" → "north-west of the unit, south of the rack"; a west road added (p122); P2 "between E-301 and C-303" → "south of E-301"; P3 "on the south road below A-305" → "on the west road beside A-305" (p129, p138, Table 4.9 three cells, Figure 4.1 caption); L3 offsets 16.2 W / 7.8 S → 17.5 W / 4.2 S and the radius line √(17.5² + 4.2²) = 18.0 m (p206, p207). Check script: /tmp/claude-1000/s/651561425372/scratchpad/geo/coords.py.

## Restructure 2026-12-08 (template change)

New heading outline:
- 4.1 The Preliminary Lifting Capacity Calculation (output, Figure 4.1, Tables 4.1–4.2, then the rule, p015, at the end)
- 4.2 Why Bother
  - 4.2.1 The Crane Is Sized by the Layout
  - 4.2.2 The Crane Position Decided on the Day, and Waiting for the Crane
- 4.3 How We Get There
  - 4.3.1 Step 1: Separate the Calculation from the Lifting Plan
  - 4.3.2 Step 2: Build the Lift List
  - 4.3.3 Step 3: Identify Candidate Crane Positions
  - 4.3.4 Step 4: Handling Safety as the Deciding Criterion
  - 4.3.5 Step 5: Radius, Height and Capacity per Lift
  - 4.3.6 Step 6: Ground Loads and Access for the Crane
  - 4.3.7 Step 7: Weight the Positions
  - 4.3.8 Step 8: Parallel Activities and the Crane Fleet
  - 4.3.9 Step 9: Select, Flag and Feed Back
- 4.4 On Site: A Shutdown Lift Set on an Onshore Unit
  - 4.4.1 The Unit and Its Lift List
  - 4.4.2 Candidate Positions and Capacity
  - 4.4.3 Ground, Access and the Weighting of the Positions
  - 4.4.4 The Item That Moves and What the Calculation Hands On
- 4.5 Traps
- 4.6 Back to the Drawing Board
- 4.7 Checklist
- 4.8 Takeaways
- References

Old → new section map:
§4.1 → §4.1
§4.2 → §4.1
§4.3 → §4.2
§4.3.1 → §4.2.1
§4.3.2 → §4.2.2
§4.3.3 → §4.2.2
§4.4 → §4.3
§4.4.1 → §4.3.1
§4.4.2 → §4.3.2
§4.4.3 → §4.3.3
§4.4.4 → §4.3.4
§4.4.5 → §4.3.5
§4.4.6 → §4.3.6
§4.4.7 → §4.3.7
§4.4.8 → §4.3.8
§4.4.9 → §4.3.9
§4.5 → §4.4
§4.5.1 → §4.4.1
§4.5.2 → §4.4.1
§4.5.3 → §4.4.2
§4.5.4 → §4.4.3
§4.5.5 → §4.4.3
§4.5.6 → §4.4.4
§4.5.7 → §4.4.4
§4.6 → §4.5
§4.7 → §4.6
§4.8 → §4.7
§4.9 → §4.8

Retired heading IDs (never reuse): p014 (The Rule), p027 (Waiting for the Crane), p124 (The Lift List), p139 (Weighting the Positions), p148 (What the Calculation Hands On). All their content paragraphs are kept with their IDs.

Wording fixes: none needed. No run-in labels added (no step heading was cut). No [ASK] added.

Headings still under 4 paragraphs: the H1 chapter intro (2, opening text), 4.2 Why Bother and 4.4 On Site (0 of their own; subsections carry the content), 4.3 How We Get There (2 of its own; step subsections carry the content), and the exempt Traps, Checklist, Takeaways, References. 4.1 has 4 prose paragraphs plus the rule quote.

Checks: desk.py ids ch04 added 0 IDs (220 → 215 markers, 5 heading IDs retired); every content paragraph ID and text unchanged; stylecheck flags identical to the pre-restructure backup. No § reference changed: the central remap must still update the in-chapter references (e.g. §4.4.1 in p003, §4.5 in p005, §4.4.5 in p008, §4.5.3 in p204, §4.4.8 and §4.5.7 in p143, §4.1 in p149) and references from other chapters.
