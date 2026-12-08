# Ch. 3 — Transportation philosophy — Notes

Open questions, sources and `[CHECK]` items for this chapter. Open questions from the brief are settled in the section plan.

## Open questions

_See "Open questions for the author" in `brief.md`._

## [CHECK] items

- Current NORSOK R-002 / R-003 editions before citing clause numbers.
- Havtil regulations §11: current wording.

## Sources used

_None yet._

## Dhillon 1999: handling-related considerations (added 2026-12-07)

Source: B. S. Dhillon, *Engineering Maintainability*, Gulf, 1999. Local text in `references/dhillon-1999-engineering-maintainability/`. The book is US and defence-oriented, and its numbers are imperial and from 1999. Use it as a citation and an argument, never as design values; current standards govern. Items marked *(Claude's link)* are my reading of how the point applies to process plant, not Dhillon's words.

- **Pull out, not lift out (Ch. 5, Access location).** "Ensure that heavy units can be pulled out instead of lifted out."
- **Straight removal paths (Ch. 5 checklist).**
  - Units should be removable along a straight or moderately curved line.
  - Make provisions to support units during removal or installation.
- **Guides, stops and tracks (Ch. 7, Safety and maintainability design).** Provide guides, stops and tracks to make handling equipment easier.
- **Stability during moves (Ch. 7, Instability).** Design for stability when equipment is moved up an incline or lifted by crane, and mark the centre of gravity and jacking points.
- **Aperture sizes (Ch. 5, Tables 5.1 and 5.2).**
  - 36 in (about 0.9 m) for two people passing side by side;
  - 20 × 31 in (about 0.5 × 0.8 m) for a person crawling.

  These are 1999 US figures, so do not use them as design values. Walkways and access routes follow current standards [CHECK: NORSOK S-002, ISO 14122].

## Research context

Web research round 1 (2026-12-07) is in `research.md`, which opens in the audit tool's **Research** tab. Its evidence tags: **[V]** verified against the primary source; **[S]** read once, so treat it as `[CHECK]`; **[B]** cited in Gullo & Dixon or Dhillon but not read. Its "Author's practice: mh_navis" section is the author's own working method, not a citation. Client-typical thresholds in it are not book rules until the author confirms them.

## McLeod 2015: handling- and maintainability-related considerations (added 2026-12-07)

Source: R. W. McLeod, *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*, Gulf Professional Publishing, 2015. Local text in `references/mcleod-2015-designing-for-human-reliability/`. McLeod was an oil company's global discipline lead for human factors, and the book is written for oil, gas and process. He mostly writes about operators, but his cases and his project arguments also apply to maintenance and handling. Standards he quotes (NORSOK S-002, ISO 10438) are quoted from the editions current in 2015; check them against the current editions before citing. Items marked *(Claude's link)* are my reading, not McLeod's words.

- **Moving about with tools (Ch. 4, "Being able to move about easily, efficiently and safely").**
  - Moving around the asset while carrying the tools and resources needed is fundamental.
  - Walkways and routes need clearance for the largest body sizes (usually 95th percentile).
  - Equipment must not enter walkways or escape routes.
- **Why routes get eaten (Ch. 4).** Skid packages and modules are designed to fit transport limits (truck, canal, lift weight), and engineers are tempted to eat into walkways and access space to fit everything. *(Claude's link)* This is the reason the transportation philosophy must be fixed before skid and module layouts.

## Barker 2017: handling-related considerations (added 2026-12-07)

Source: G. B. Barker, *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*, Gulf Professional Publishing, 2017 (identified by RES). Local text in `references/barker-2017-plant-layout-and-piping-design/`. It is the layout designer's view (plot plans, equipment, piping), ASME B31.3-based, with US and metric units. The figures are not captured, so only the text and tables are available. Its numbers are typical practice of one author, not a standard: cite them as "typical" and keep project or client values separate. Items marked *(Claude's link)* are my reading.

- **Typical dimensions (Ch. 3, §3.7 table).**
  - Main plant roads: 7.3 m wide, 6.7 m headroom.
  - Secondary roads: 4.8 m wide, 4.3 m headroom.
  - Minor access roads: 3.0 m wide, 3.4 m headroom.
  - Walkways: 0.9 m; platform headroom: 2.1 m.
  - Operations and maintenance access ways: at least 3 m and unrestricted (§3.6).

  These are typical values, a useful benchmark for route widths. Projects and standards govern.
- **Plot plan contents (Ch. 3).** Roads, access and egress ways, **drop zones** around equipment and **laydown areas** are set once equipment is located, and shown on the layout drawings. *(Claude's link)* Barker places drop zones and laydown areas on the plot plan, which supports fixing the transportation philosophy at plot plan stage.
- **Tank farms (Ch. 15).** Access into diked areas is by stairways, stiles or a vehicle ramp of at most 15°. Pumps go outside the dike with access from the perimeter roads.

## Sutton 2017: handling-related considerations (added 2026-12-07)

Source: I. Sutton, *Plant Design and Operations*, 2nd ed., Gulf Professional Publishing, 2017 (ISBN 978-0-12-812883-1; edition confirmed by RES). Local text in `references/sutton-2017-plant-design-and-operations/`. It is a broad process-safety and operations handbook, US-oriented (OSHA, API), with typical values given as guidance ("site-specific analysis should be carried out"). Items marked *(Claude's link)* are my reading.

- **Clear heights (Ch. 2, Piping, under pipe racks).**
  - 6.0 m over railways and main roads;
  - 4.0 m for crane access and for truck access;
  - 2.7 m for forklift access;
  - 2.1 m over walkways and platforms.

  These are typical values. Compare them with Barker's road headrooms.
- **Access routes (Ch. 2).**
  - Main accessways are at least 6 m wide, so they also act as firebreaks.
  - Accessways run continuously from one end of the unit to the other and connect to the surrounding roads.
  - Roads are no more than 60 m apart in a block layout.
  - Lateral pipe racks crossing accessways are at least 24 m apart, to leave room for raising and lowering crane booms.
- **Overhead racks need protection from crane impacts (Ch. 2).**
- **Ch. 7 (Transportation) is about moving product** (tank trucks, rail cars, marine, helicopters, pipelines, pigging), not in-plant handling. Only the offshore cargo baskets and personnel transfer touch our scope.

## Stewart & Lewis 2012: handling-related considerations (added 2026-12-07)

Source: M. Stewart & O. T. Lewis, *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*, 1st ed., Gulf Professional Publishing, 2012 (ISBN 978-0-12-397016-9; identity and completeness confirmed by RES). Local text in `references/stewart-lewis-2012-heat-exchanger-field-manual/`. A training-course style field manual for upstream oil and gas, written in bullet notes, US units, ASME VIII and TEMA. Figures (photos) were lost in conversion. Items marked *(Claude's link)* are my reading.

- **Where the bundle goes (Ch. 3, Shop Work, Initial Cleaning; Cleaning Techniques).** Cleaning is done in the plant or at a repair facility. Often only the bundle and some parts (channel, heads) go to the shop; sometimes the whole exchanger is transported, but cost and environmental concerns limit this. A pulled bundle "must be moved to an isolated area before it can be cleaned", with proper disposal of wastewater. *(Claude's link)* Direct input for the transport philosophy: destination (on-site wash pad or off-site shop), what travels (bundle only or whole unit), and a contaminated load on the route.
- **Transport inside the shop (Ch. 3, OD Blasting; Grit Blasting).** Bundles sit on a rail car that rotates them in the OD bay, and are moved from the hydroblasting bay to the grit bay. Context only; this is shop handling.
- **Shipping requirements (Ch. 3, Preinspection Conferences).** Release for shipment and "special shipping requirements (e.g., monitoring impacts during transit)" are agreed before inspection of new exchangers and parts. *(Claude's link)* Impact monitoring in transit is a point for the transport chapter's checklist.

## Open items moved out of the draft (2026-12-07, first full draft by GhostWriter)

The draft is kept clean for reading. Every item below stands in the text without a marker, or was left out of the text, and is still open. Length: about 9,600 words of prose (about 10,000 including tables) against the ~8,400-word target (Editor's proposal, author to confirm); no padding was added, and §3.4 can be cut if the author wants the lower figure.

**Author input needed**
- §3.3 Why bother: main story slot, a part lifted off its foundation with no way out of the structure (rotor or motor on an upper level, no hatch, no deck capacity, lowered over a handrail). [ASK: anecdote]
- §3.4.6 or §3.6: optional From the field box, a transfer point or laydown zone that could not be used (deck rated for foot traffic, landing occupied, zone outside crane reach). [ASK: anecdote]
- §3.4.8: the author's handling safety criteria for defining laydown zones, transfer points and routes (brief point 8). The draft gives example tests only as "a project may…" (no lifting path over equipment in service, a drop zone that can be barriered, fall protection at openings, escape routes kept clear, transport separated from pedestrian routes). [ASK: criteria]
- §3.4.4: stability criteria for transport (brief open question: tall, narrow items). The draft names examples and remedies (cradle, frame, laid down) but no thresholds. [ASK]
- §3.4.3: "under sky" is defined in a bold paragraph at first use; the draft adds "no deck, no platform, no pipe rack, no cable tray and no roof" and "describes a position, not a method". Confirm wording, and whether it becomes a boxed definition (brief open question). [ASK]
- §3.4.1, Table 3.1: the transport classes 0–5 are taken from the author's practice (mh_navis fixed list), with class 4 renamed "Crane lift in the laydown zone". The draft reconciles "a philosophy, not a matrix" with them by treating a class as a label per leg, not a score. Confirm the classes for the book, including class 5 (helicopter). (RES question: transportation philosophy vs a per-study transport class.) [ASK]
- §3.4.9: the handling sequence (dismantle → lift → transport → laydown → off site/off board) and the deliverables (handling layout drawing with laydown zones, handling ways, hatches and SWL; list of parts too heavy or too large, to be dismantled) are taken from the author's practice (mh_navis), generalised. Confirm. [ASK]
- §3.4.2: main and local laydown zones (e.g. below each hatch) are generalised from the laydown types in the author's practice; the client-specific types were not used. Confirm. [ASK]
- Boundary questions kept minimal, not decided (MEMORY "Open questions"):
  - OQ 4, offshore pedestal cranes: the draft only places the laydown zone under the pedestal crane's reach and names the pickup to the supply vessel; no pedestal crane sizing or operations. [ASK]
  - OQ 12, NORSOK R-003 material handling plan: not mentioned in the draft (content and edition unread). Which chapter explains it? [ASK]
  - OQ 6, general layout: the draft touches layout only where the route needs it (equipment needing frequent removal at a structure edge or top level, §3.4.3). [ASK]
  - OQ 7, Barker's device-by-item table: not used in Ch. 3 (Ch. 2 uses it). [ASK]
  - OQ 10, bundle extractors: not covered; the bundle appears only as a destination case (cleaning area or shop). [ASK]
  - OQ 9, confined space: not covered. [ASK]
- New working terms used in the text, to accept or reject: **handling way** (from the author's practice), **removal envelope**, **route table**, **transport class**, **drop zone**, **main / local laydown zone**. "Removable part" (Proposed in MEMORY, Ch. 2) is used throughout. [ASK]
- The rule (§3.2) is the brief's wording unchanged. Confirm.

**Claude's proposals, now in the text without a marker; confirm or replace**
- Opening: the pump rotor on the second level hanging from a chain hoist; "the lifting point was designed in; the way out was not".
- §3.1: Figure 3.1 (to be drawn) and every value in Figure 3.2 and §3.5: P-301; rotating assembly 650 kg, 1.6 × 0.7 × 0.8 m; decks at +6.5 m and +13.0 m; 5-year removal (W3-F3, C1); 1.2 m clear floor; handling way 14 m, 1.5 m wide, 2.5 m clear height; 3 m grating strip changed to chequer plate; cable tray at 2.0 m raised; monorail extension 2.0 m, rated 1 t; 6.5 m lowering; instrument air line rerouted; DZ-1 3 × 3 m; forklift 40 m; pipe rack crossing 3.2 m; LZ-3 and truck with loader crane; offshore: landing moved 3 m off a produced water line, pallet truck to LZ-2, pedestal crane to the supply vessel.
- §3.1: the route table format (one line per leg; columns), and the statement that it extends the lifting matrix line by line.
- §3.3.1: the improvised actions (part lowered over a handrail with a rope, load landed on unrated grating, part carried down a stair).
- §3.3.2: "routes share the features that made that access easy to delete" and "a route that nobody owns has no one to defend it"; "where no one is asked to decide the route, it emerges from the layout".
- §3.3.3: "this book moves the question to design"; the transportation philosophy as the means to meet ABS and Havtil expectations item by item.
- §3.4 intro: the 8-step structure, Step 2 done per unit, routes designed from the destination backwards.
- §3.4.1: scope of "transportation" (to the laydown zone and back, not vendor logistics); the reasoning why the philosophy has no score (a route exists or not; a lifting method is chosen among several); the six contents of the transportation section of the Mechanical Handling Philosophy; route table as the plant equivalent of the ILS transport list.
- §3.4.2: "the laydown zone is fixed first"; the five provisions of a laydown zone (footprint, rated capacity, pickup access, rests or stands, containment); "a paved area that no pickup method can reach is not a laydown zone"; the philosophy reserves shutdown laydown space.
- §3.4.3: "under sky is not yet a crane lift" (staging, access road, boom path); a crane "several times larger than the load justifies"; placing frequently removed equipment at the edge or top level at plot plan stage.
- §3.4.4: the transport reading of the author's weight bands (hand carrying for small parts and short distances only; a device from the first leg after the lift for heavier parts); "pulling, rolling and sliding … usually simpler than lifting it again"; stability examples (vertical pump rotor, column internal, valve with actuator) and remedies; "fewer legs and fewer changes of method is simpler"; the two example preferences.
- §3.4.5: removal envelope (outline + rigging + device + clearance, checked against steel, supports, small-bore piping, instrument stands, cable trays, handrails); removable deck, handrail and beam sections designed with their own lifting points and set-down place.
- §3.4.6: the four elements of a transfer point (opening, lifting means, landing at each level, onward route); the five forms as a typology; vertical alignment of openings; discipline assignment (structural, layout); hatch design (guardrail or gate, removable cover, hold-open lock); landing area reserved in the model like a crane staging area.
- §3.4.7: handling way vs walkway ("the larger requirement governs"); escape-route crossing recorded; surfaces and obstacles list; "stairs are not a transport route for heavy parts".
- §3.4.8: the sequence argument (placed for convenience → restrictions); drop zone on a walkway or road as a finding; rigging access recorded; the example criteria (see Author input).
- §3.4.9: the four deliverables; what is in the model at 30/60/90%; routes go to handling work instructions and shutdown handling procedures.
- §3.6: all traps except the four from the brief.
- §3.7: the discipline feedback list; "a rectangle on a drawing" cost escalation.
- §3.9: takeaway wording.

**Sources to verify**
- Havtil guidance to the Facilities Regulations §13 ([V] in research.md: loading and unloading areas with provision for forklifts and trolleys; access to work sites): current wording and date of the guidance; reference entry has no year. Onshore equivalent (TOR §11) not cited.
- ABS, *Manual Materials Handling and Safe Lifting* (c. 2015): title and year [V, medium in research.md].
- HSE HSG221, *Technical guidance on the safe use of lifting equipment offshore*, 2nd ed., 2007: "strength and space of laydown areas" in lift procedures is [S]; not used. Would support §3.4.2 (rated capacity) once verified.
- In the brief's references but not cited, because their content has not been read: NORSOK R-002 Annex B, NORSOK R-003, NORSOK R-005:2024, Havtil TOR §11, Moran *Process Plant Layout*; also Lenahan 2005 (research.md, shutdown site logistics) [S].
- NORSOK S-002 hatch clearance 800 × 800 mm (2004 edition via McLeod, MC15-21-062) not used: personnel hatch, older edition.
- Secondary sources in the text: Gullo & Dixon §16.2.6 and §16.4 report the Defense Acquisition University IPS Element Guidebook (2019); Dhillon Ch. 5 items report AMCP 706-134 (1972) and Ch. 7 guides/stops report AMCP 706-133 (1976); Dhillon Ch. 7 hatch locks report AMCP 706-134; Sutton Ch. 13 drop zone precautions report Schueppert (2013, *Hydrocarbon Processing*). Originals not read.
- ~~Barker §3.6 (3 m access ways) is operator-specification wording reproduced without a cited source; the draft says so.~~ *(superseded: the inference is removed; fn 3 now reads only that the requirement gives no source (CQA R2-1, EIC 2026-12-07))*
- ~~Sutton and Barker dimensions are typical values (US-oriented); the draft says so.~~ *(superseded: 'typical' is removed, since neither source uses the word; the values are given to show the order of magnitude (CQA B5))* Sutton's ramp width (36 in printed as 950 mm) is not used.
- Page numbers for every citation [CHECK page].

**Register IDs behind the citations in the draft**
- Dhillon: DH99-05-021 (access is not maintainability, §3.3.1); DH99-05-024 (pull out, §3.4.4); DH99-05-034 (straight line, §3.4.5); DH99-07-005 (guides, stops, tracks, §3.4.5); DH99-07-012 (stability, §3.4.4); DH99-07-024 (hatch locks, §3.4.6).
- Gullo & Dixon: GD21-03-066 (weights neglected, §3.3.2); GD21-16-021, GD21-16-020 (handling definition, PHS&T, §3.4.1); GD21-16-036 (ILS transport list, §3.4.1); GD21-A-058 (rests and stands, §3.4.2); GD21-A-043 (access from above, §3.4.3); GD21-10-016 (centre of gravity, §3.4.4); GD21-A-031 (straight line, §3.4.5).
- McLeod: MC15-04-014 (modules eat access space, §3.3.2); MC15-21-035 (access removed at 90% review, §3.3.2); MC15-04-013 (equipment out of walkways and escape routes, §3.4.7).
- Barker: BA17-03-014 (plot development sequence, §3.3.2); BA17-03-002 (drop zones and laydown, §3.4.2); BA17-07-007 (vertical pump removal, §3.4.3); BA17-12-018 (headroom for monorails, §3.4.5); BA17-05-011 (mixer removal space, §3.4.5); BA17-08-013 (removable platform for console, §3.4.5); BA17-11-011 (tower drop area, §3.4.6); BA17-12-013 (elevators, §3.4.6); BA17-12-019 (catalyst loading monorail, §3.4.6); BA17-03-033 (road sizes, §3.4.7); BA17-03-018 (3 m access ways, §3.4.7).
- Sutton: SU17-13-007 (carrying on stairs, §3.3.1); SU17-09-022 (path of travel, §3.3.3); SU17-18-019 (offshore laydown quote, §3.4.2); SU17-18-006 (pedestal crane coverage, §3.4.2); SU17-02-019 (laydown and crane access location quote, §3.4.2); SU17-03-095 (temporary buildings at shutdown, §3.4.2); SU17-02-025 (clear heights, §3.4.3 and §3.4.7); SU17-02-077 (24 m rack spacing, §3.4.3); SU17-14-012 (fall protection at hoist areas, §3.4.6); SU17-02-103 (ramps, §3.4.7); SU17-02-090 (stair design load quote, §3.4.7); SU17-02-011 (no lifts over operating equipment, §3.4.8); SU17-18-022, SU17-18-007 (dropped loads offshore, barriers, §3.4.8); SU17-13-014 (drop zone precautions, Schueppert, §3.4.8); SU17-02-101 (guardrail mesh, §3.4.8); SU17-02-012 (roads, vehicles, crane impact, §3.4.8); SU17-09-046 (SIMOPs, §3.4.8).
- Stewart & Lewis: SL12-03-028, SL12-03-030 (bundle to isolated cleaning area, wastewater, §3.4.2); SL12-03-059 (bundle sent to shop, §3.4.2).
- research.md (not in a register): Havtil Facilities Regulations §13 guidance [V] (§3.3.3, §3.4.7); ABS c. 2015 [V, medium] (§3.3.3).

## Stage 2 finish (2026-12-07, GhostWriter)

The first full draft was read against the brief, the settled rules and the Editor's Ch. 2 hard rules. Every brief point (1–8), every template section, the four brief traps and the checklist items are present; no section was missing. The pass deepened Why Bother and Steps 3, 6 and 7 with cited sources, moved the source caveats out of the running text into footnotes, and softened sentences that read as unsourced general claims. Length after the pass: about 10,700 words including tables and footnotes (about 10,100 without tables and footnote text), against the ~8,400-word target. Nothing was added as padding; if the author wants the target, the cuts would come from §3.4 (Steps 1, 6 and 8 have the most room).

**Changes in this pass**
- §3.1: the paragraph that repeated the table was tightened; the route table owner sentence split.
- §3.3.1: everyday analogy added (a wardrobe in a fourth-floor flat: the stairwell, not the lift, decides how it leaves), as VOICE.md asks for an everyday case before the plant one. The improvised field actions (rope over a handrail, landing on unrated grating, carrying down a stair) are now written as possibilities ("may"), not as statements of fact.
- §3.3.2: "the cheapest correction is to accept a worse route" removed (unsourced); replaced by the consequence that follows from Barker's sequence (moving equipment means rerouting piping already stress-analysed). Added McLeod Ch. 5 (space and steelwork are the largest HFE cost on whole-facility layouts) and a new paragraph on ownership with McLeod Ch. 21 (workplace requirements scattered across disciplines; mechanical holds laydown areas and mechanical handling), ending with the settled rule that maintenance engineering carries out the mechanical handling study.
- §3.3.3: "The step is correct" (an evaluation of Sutton) replaced by "The step belongs in every handling work instruction". Sutton Ch. 2 quote added (equipment spacing should consider maintenance access, including transportation of equipment parts). The closing sentence no longer claims anything about what the sources omit.
- §3.4 intro: shortened.
- §3.4.1: footnote 1 added for the Defense Acquisition University definitions (secondary via Gullo & Dixon, defence logistics terms).
- §3.4.2: the two Stewart & Lewis paragraphs merged into one ("Where the part goes next").
- §3.4.3: "a crane several times larger than the load justifies" replaced by "the crane is then sized by that radius rather than by the weight of the part". New paragraph "Position is decided at plot plan stage" with Sutton Ch. 2 (pumps along the plot edge, not beneath vessels, air fin coolers or pipe racks, "so that the pumps can be safely removed") and Barker §7.4 (in structures pumps may sit under the equipment they serve).
- §3.4.4: footnote 2 added for Dhillon's secondary sources (AMCP 706-134, 1972; AMCP 706-133, 1976). "Pulling, rolling and sliding … usually simpler than lifting it again" (unsourced) replaced by what the pull-out rule means for the route. "Tip over" softened to "can tip over".
- §3.4.6: Barker §12.6 elevator wording corrected ("states that elevators must be included", not "requires"). Gullo & Dixon §4.4.2.5 (Franck: floor bearing and loading, door sizes) added to the deck capacity paragraph.
- §3.4.7: "reproduces, without naming its source" and "US-oriented sources" removed from the running text (evaluations of sources); the caveats now sit in footnote 3 (Barker imperial values, misaligned table rows, operator-specification wording of the 3 m access way; Sutton typical values). New paragraph "Space kept clear" with Sutton Ch. 2 (clearance for mobile equipment during operation and turnaround periods; area under pipe racks kept clear). Sutton Ch. 2 on stairs as routes for tools and as escape routes added.
- §3.4.9: as-planned study now cross-referenced to Chapters 6 and 7 (Ch. 2 §2.4.9 points to Chapter 7).

**Claude's proposals added in this pass, now in the text without a marker; confirm or replace**
- §3.3.1: the wardrobe analogy and "a process structure differs from the flat only in scale and in hazard".
- §3.3.1: "because the structure does not change, the same decision is taken again at the next removal".
- §3.3.2: "each discipline sees its own part, and none sees the whole path of a part from its seat to the truck"; "the route is then fitted into the space that is left"; routes "may not be used until years after handover".
- §3.3.3: "the step belongs in every handling work instruction".
- §3.4.3: "Both are layout choices made before the first model review"; edge or top-level placement starts the route under sky, centre placement needs a horizontal leg and a transfer point at every removal; the crane "sized by that radius rather than by the weight of the part".
- §3.4.4: "a heavy part is pulled, rolled or skidded along a prepared path wherever the structure allows, rather than lifted a second time" (Claude's reading of Dhillon's rule for the route).
- §3.4.7: "a handling way that runs under a pipe rack depends on that space staying clear after handover".

**Author input still needed (in addition to the list above)**
- §3.3.1: confirm the wardrobe analogy, or give one of his own. [ASK]
- §3.3.2: the ownership paragraph states the settled rule (maintenance engineering carries out the study) next to McLeod's observation that laydown and mechanical handling sit with mechanical engineering. Confirm the contrast is wanted. [ASK]
- The "From the field" slots stay empty: §3.3 main story and the optional transfer point box. [ASK: anecdote]
- Length: about 10,700 words against ~8,400. Keep, or cut §3.4? [ASK]

**Register IDs added in this pass**
- McLeod: MC15-05-047 (space and steelwork cost, §3.3.2); MC15-21-056 (requirements scattered across disciplines, §3.3.2).
- Sutton: SU17-02-042 (spacing should consider maintenance access and transportation of parts, §3.3.3); SU17-02-062 (pumps at plot edge, §3.4.3); SU17-02-063 (pumps not beneath other equipment, quote, §3.4.3); SU17-02-040 (clearance for mobile equipment, quote, §3.4.7); SU17-02-075 (area under pipe racks kept clear, §3.4.7); SU17-02-084 (stairs for tools; stairs as escape routes, §3.4.7).
- Barker: BA17-07-006 (pumps in structures under the equipment served, §3.4.3).
- Gullo & Dixon: GD21-04-064 (floor bearing and loading, door sizes, §3.4.6).

**Sources to verify (added)**
- Footnote 2 names AMCP 706-134 and 706-133 with the titles given in the DH99 register; the issuing body is given as the US Department of Defense, as in the register. Check the titles and issuer against Dhillon's reference list before print.
- Every new citation still needs a page number [CHECK page].

## Stage 4 finalise (2026-12-07, GhostWriter)

Two checker reports (sources and facts; voice and structure) were applied to the draft. All MUST-FIX items were applied; most suggestions too. Changes that remove or reword claims are reflected below; the earlier proposal lists stay valid except where noted here.

**Changes in this pass**
- Opening: now starts with the pump rotor; no longer pre-quotes the rule. "The way out was not" changed to "the route was not", and the Chapter 1 link now says the route and the laydown zone are two of the three elements of the way out (Rule 3), consistent with Ch. 1 §1.2.3.
- Figure 3.1: drawing placeholder removed from the caption; the figure brief is kept below.
- §3.3.2: Barker sequence split into short sentences; the piping inference now starts "In that sequence". Gullo & Dixon §3.11 quote given in full (ship passageways) and attributed to its chapter authors Franck and Meixner. "A route that nobody owns has no one to defend it" and "share the features that made that access easy to delete" removed (unsourced general claim; speculation about McLeod's case).
- §3.3.3: Sutton Ch. 2 layout quote merged into the "This book moves the question to design" paragraph. ABS now described as non-mandatory, marine and offshore; Havtil as the offshore regulator, cited "(Havtil n.d., ...)".
- §3.4.1: transport classes now apply to horizontal legs and the pickup; class 0 explained (maintained in place, no route). ILS sentence split.
- §3.4.2: pedestal crane sentence rebased on the author's brief rule (laydown zone offshore under the pedestal crane's reach), "therefore draws the map" removed. Stewart & Lewis paraphrase corrected to the register (two separate points, with "unless the shop can dispose of harmful chemicals"). Sutton temporary buildings: "guidance", trailers during shutdown. Shutdown laydown plan softened to "belongs with the shutdown handling procedure".
- §3.4.3: Sutton crane-access values (4.0 m clear height for crane access, SU17-02-025; 24 m rack spacing for booms, SU17-02-077) cut as Ch. 4 scope; offered to Ch. 4 via the orchestrator.
- §3.4.4: Ch. 2 weight bands no longer restated; cross-reference to W2/W3 and §2.4.2 only. Footnote 2 now covers Dhillon in §3.4.4 to §3.4.6.
- §3.4.5: monorail sub-class fixed: E2 only where the monorail hands over to a crane; C2 where it lowers the part itself, as at TP-1.
- §3.4.6: transfer point definition now "an opening or a clear edge". Step headings 6–8 made parallel imperatives.
- §3.4.7: "Each lift that the route avoids removes a rigging task ..." cut (unsourced; §3.4.4 "fewer legs" covers it). Device sentence split. Sutton ramp values now marked "as typical values"; footnote 3 adds the 600 mm = 24 in. conversion. Stairs moved to their own paragraph.
- §3.4.8: Schueppert given a year and footnote 4 (secondary, original not consulted). Example criteria set out as a bullet list.
- §3.4.9: handling work instructions limited to main or critical items (MEMORY terminology; Ch. 2 §2.4.9); "backbone" removed; model review sentence split.
- §3.5: forklift clear height now compared with an illustrative project value of 3.0 m; offshore comparison now names legs 3 and 4 and the pickup.
- §3.6: "two removals" trap reworded so it does not clash with Ch. 1's "every removal is two jobs".
- §3.7: split; instrumentation added (instrument stands, small-bore instrument lines; instrument air line at TP-1).
- §3.9: Takeaways 1, 3, 5 and 7 now define laydown zone, route table, the lifting-matrix contrast, transfer point and handling way within the bullet.
- References: "1st ed." dropped (Barker, Stewart & Lewis) to match Ch. 2; ABS entry starts "ABS (American Bureau of Shipping)" to match the in-text "(ABS c. 2015)" and is marked non-mandatory; Havtil entry "(n.d.)". Ch. 2 still lists ABS as "American Bureau of Shipping (c. 2015)": the orchestrator may want one form across chapters.

**Figure 3.1 brief (moved out of the caption)**
- Elevation of a three-level structure: decks at grade, +6.5 m and +13.0 m; the removable part at its working position on the +6.5 m deck; leg 1 vertical lift onto a trolley; leg 2 trolley along the handling way to the deck edge; transfer point TP-1 at the deck edge with a monorail beam extending beyond the structure; leg 3 lowering through the drop zone to grade, barriered; leg 4 forklift along the paved route to laydown zone LZ-3; truck pickup at LZ-3. Each leg labelled with its number, method and transport class.

**Claude's proposals added or confirmed as such in this pass, now in the text without a marker; confirm or replace**
- §3.3.2: "In that sequence, moving equipment to make room for a route means rerouting piping that has already been run and stress-analysed" (Claude's inference from Barker §3.5, BA17-03-014; Barker does not say it).
- §3.3.2: routes for maintenance handling "have no process function, occupy floor area that other disciplines want, and may not be used until years after handover"; the transportation philosophy writes each route down as a requirement of the Mechanical Handling Philosophy (§7.1), so that removing it is a recorded change.
- §3.4.1, Table 3.1: the whole "Typical use" column (all six rows); the author's practice gives only the class names. Also "Class 0 marks a part that is maintained in place and needs no route" and the use of classes for the pickup as well as horizontal legs.
- §3.4.2 offshore: "the crane's coverage limits where laydown zones can be placed" and "a part whose route cannot end inside that coverage needs a further transfer to leave the installation, and that transfer becomes a leg of its route" (resting on the author's brief rule, not on Sutton). Touches OQ 4 (pedestal cranes): kept minimal. [ASK]
- §3.4.2: "the shutdown's own laydown plan belongs with the shutdown handling procedure" (Ch. 7 boundary). [ASK: does the shutdown laydown plan sit in the shutdown handling procedure, or elsewhere in Ch. 7?]
- §3.4.5: the E2/C2 reading of monorail legs (hand-over to crane = E2; monorail lowering itself = C2), derived from Ch. 2 Table 2.4.
- §3.4.6: the transfer point definition "an opening or a clear edge".
- §3.4.8: "For maintenance the same reasoning applies at every removal, not once at construction" (Claude's extension of Sutton's construction rule, SU17-02-011, to maintenance).
- §3.4.9: routes for main or critical items go to handling work instructions; shutdown-only routes to the shutdown handling procedure.
- §3.5.2: the project's clear height for forklift access, 3.0 m (illustrative; not Sutton's 2.7 m).
- §3.7: the instrumentation sentence.
- §3.9: the definitions added to Takeaways 1, 3, 5 and 7.

**Offered to Ch. 4 (via orchestrator)**
- Sutton (2017, Ch. 2): 4.0 m clear height for crane access under overhead piping (SU17-02-025) and lateral pipe racks at least 24 m apart where they cross accessways, for crane booms (SU17-02-077); both typical values.

**Length**
- About 10,700 words including tables, footnotes and references, against the ~8,400-word target (author to confirm). No padding was added.

## CQA round 1 fixes (2026-12-07, qa/ch03-report.md + EIC owner list)

- B1/S1: p021 reduced to a back-reference to Ch. 6, and the source's discovery wording restored ("had been removed … discovered at the 90% model review").
- B2: fn 2 narrowed. Only the straight-line rule (§3.4.5) is attributed to the handbook; the Ch. 7 stability rule is Dhillon's own.
- B3: DAU attribution removed from the ILS plan (p039, fn 1).
- B4: hedges restored: "often lead" (p019), "often limited" (p047/168), "should not block" (p049), "where possible" (p056), "ease of movement" (p089). The p020 McLeod Ch. 21 point is now a back-reference to Ch. 6.
- B5: "typical" removed from the Barker roads, the Sutton dimensions and fn 3. Sutton's ramps are now stated as conditions for use.
- M1: 15 changes from "removable part" to "removable equipment part".
- M2: back-references, with Ch. 5 as owner: Gullo §10.2.2 (p064), Dhillon guides/stops/tracks (p071), Barker §12.10 (p073, p080). With Ch. 6 as owner: p020, p021.
- M3: the repeated Havtil §13 sentence is cut (p087).
- M4: p090 and p098 split.
- M5: FEED defined. CAPEX no longer appears in Ch. 3. ILS is spelled out at its only use.
- M6: Fig. 3.2 rows 2 and 5 reworded, and LZ-3 is consistent with the text.
- Stylecheck: two false positives remain ("2015)." inside the ABS entry). The 4 American spellings are all inside direct quotes.

## Pending pickup items (EIC, 2026-12-07, second owner list)

- Stewart & Lewis, the bundle moved to an isolated cleaning area / wastewater: Ch. 8 owns the case. Reduce it in Ch. 3 to "the case is told in Chapter 8", or cut it.
- Barker §5.8, the mixer removal space and removable platforming: Ch. 8 owns the case. Reduce it in Ch. 3 to a back-reference.
- Ch. 3 owns: the Sutton "without lifting heavy items over operating equipment" case and the Sutton "Lifting beams, crane and fork-lift truck access, and laydown areas…" quote, Barker §11.10, Gullo & Dixon §4.4.2.5, Sutton Ch. 9 "path of travel", Sutton Ch. 2 "pumps should not be located beneath…" and Gullo & Dixon App. A 4.20. Keep all in full.
- Dhillon Ch. 7, CoG and jacking-point marking (p064): Ch. 5 owns it. Reduce it in Ch. 3 to "told in Chapter 5". Ch. 3 owns the Sutton SIMOPs example (p101) and Sutton Ch. 18 platform cranes (p043).

## Pickup revision (2026-12-07; EIC unfroze Ch. 3)

- ~~Stewart & Lewis cleaning area / wastewater~~ done: p047 now has a one-sentence back-reference to Ch. 8. The next paragraph now names Stewart and Lewis (it used to start "They add").
- ~~Barker §5.8~~ done: back-reference to Ch. 8 in the §3.4.5 removable platforms paragraph. *(Log corrected after CQA: p073 is the headroom paragraph, which points to Ch. 5.)*
- ~~Dhillon Ch. 7 Instability (CoG)~~ done: p064 is a single back-reference to Ch. 5, covering both Gullo & Dixon §10.2.2 and Dhillon Ch. 7. Ch. 5 is being asked to tell the Dhillon bullet in full.
- Close-copy scan: p094 now reads "stairs usually play a critical role in escape", rewording Sutton's 9-word run. The other hit is a footnote title, so it is acceptable.

## Terminology unit (2026-12-07)

Author's terminology rulings of 2026-12-07 (MEMORY.md decision log) applied to `draft.md`. Ruling numbers as in the EIC brief: (1) W1 "below 25 kg"; (2) selection by frequency; (3) 3.5–5 t band; (4) lifting beam = below-the-hook spreader only; (5) access for frequent work; (6) CARD [ASK] items. DZ-1 / drop zone not touched (pending decision).

- p044 / new p151, ruling 4: the Sutton quote ("Lifting beams, crane and fork-lift truck access, and laydown areas should be located…", Sutton 2017, Ch. 2) is kept verbatim. In its source context (layout, "Hazardous Areas") the beams are located in the layout, so they are fixed beams. Added after the citation: "Sutton's lifting beams are located in the layout, so they are fixed beams: in this book's terms, monorail beams or structural beams with lifting points." The paragraph was then split for length: p044 ends at "(Step 7)."; p151 starts at "Sutton links the location…" (text otherwise unchanged).
- p055, ruling 4: "or a lifting beam above it with a route onward" → "or a monorail beam or a structural beam with lifting points above it, with a route onward".
- p079 (forms of transfer point), ruling 4: "a hatch in the deck, with a monorail or lifting beam above it" → "with a monorail beam or a structural beam with lifting points above it".
- p037 (Table 3.1 caption), ruling 6: added "[ASK: author to confirm]" (transport classes).
- Rulings 1, 2, 3, 5: no occurrences. p061 ("Manual handling ends at band W2…") names bands, not kg values: unchanged.
- Checks: `desk.py ids ch03` (1 ID added, p151); stylecheck: only the intended [ASK] marker and two pre-existing "numeral starts sentence" hits in citations; spelling mix unchanged from before the unit; copycheck: References hits plus one pre-existing hit at p062 (the AMCP 706-134 handbook title in a citation), not text changed in this unit.

## Rulings unit 2 (2026-12-07)

- **p007** (Fig. 3.2): leg 3 "To" now "Local laydown zone LZ-L1, grade"; handling safety "Drop zone barriered during lowering; fall protection at open edge". Leg 4 "From" now "LZ-L1, grade".
- **p121** (leg 3 paragraph): "The landing at grade, local laydown zone LZ-L1, is a 3 × 3 m paved area with sockets for the temporary barriers that close off the drop zone during lowering." **p122** (leg 4 paragraph): "At LZ-L1". No DZ-1 left. "Drop zone" now only in its hazard-area meaning (p099 Drop zones, checklist, l.449) and in Barker paraphrases (l.59, l.177), unchanged.
- **p003**: "The handling route is a design decision…". **p008**: "a handling route for every removable equipment part… In this chapter it is called the route, for short." This aligns the chapter's term with Ch. 7/9 "handling route" without rewriting ~136 uses of "route".
- **Not changed, reported**: "handling way" (§3.4.7, ~12 uses) is a defined physical path on a deck or paving for transport devices, one leg type of a route, not the whole transport route; it was left as is.
- **Ladder**: p100 "rigged from a fixed ladder or a temporary scaffold" (was "a ladder"); negative case only, no ladder offered as a solution.
- Outside my scope, still carry DZ-1: cards/drop-zone.md, cards/forklift.md, qa/ch03-report.md (for CARD/CQA).
- Checks: ids no new IDs; stylecheck and copycheck unchanged from before the unit (pre-existing numeral flags l.83, l.523; References hits only).

- p151 (CQA, 2026-12-07): Sutton's beams as fixed is now marked as the book's reading: "Because Sutton places them in the layout, this book reads his lifting beams as fixed beams…".

## Havtil stair-ladder guideline (2026-12-07)

- EIC task: back-reference to Ch. 5 (p105, Sutton's ramps > stairs > ladders and Havtil's guidance to §13 preferring stair ladders over vertical ladders for permanent solutions) where Ch. 3 discusses stairs vs ladders. Ch. 3 does not weigh stairs against ladders: p093 covers ramps, p094 stairs as a carrying route only, and p100 mentions a fixed ladder only as a negative case (rigging a transfer point from it). No natural place for a back-reference; draft not changed (CQA agreed).

## New-direction unit (2026-12-07/08)

Author's direction (MEMORY 2026-12-07, "Direction after the book critique") with EIC's brief: write from the author's practice, cut literature digest prose to end-of-sentence citations, add sourced or flagged equations, checklist as a form, figure specs, abbreviations. Backup before the unit: scratchpad `ch03-pre-newdir.md`. Final draft mtime 2026-12-08 01:30:54; 171 IDs, all unique.

**Marker list against the backup (EIC check).** Backup 151 IDs → now 171. (a) Kept: 142, each with its original ID, none renumbered. Kept IDs whose text was rewritten in place but keep the same slot and subject: p019 (late route: now practice cases), p021 (ownership, merged with p020), p043 (offshore), p054 (inside the structure → three starting positions), p055, p057 (F1), p145, p064, p074, p090, p092, p093, p094, p137 (checklist caption). (b) No ID reused for different content. Note on order: desk.py ids was run once before this list was built (the instruction arrived while it ran); it only adds IDs and never changes or reuses one, and the list above confirms that.
- **Retired (9):** p020 (merged into p021), p025 (ABS/Havtil merged into p024), p030 (logistics definition merged into p029), p039 (ILS precedent merged into p036), p071 (Dhillon guides/stops back-reference; Ch. 5 no longer tells it), p143 (Franck quote, cut), p144 (Stewart & Lewis merged into p047), p147 (Franck §4.4.2.5 merged into p083), p148 (Sutton clear heights merged into p090).
- **New (29):** p152 route table key; p153 Why Bother intro; p154 declared fleet; p155 areas come first; p156 laydown stated in numbers; p157 where the route starts; p158 hand-over point; p159 material access; p160 marked on the structure; p161 forklift paths; p162–p164 width and Eq. 3.1; p165 departure from Barker's 3 m; p166–p168 wheel loads and Eq. 3.2; p169–p171 ramps and Eq. 3.3; p172 heavy part on a ramp; p173 On site leg 2 checks (split from p120); p174 ramp comparison; p175–p180 checklist form (header, Part A list, Part A grid, Part B, open items, sign-off).

**Written from practice (APD items of research.md; never named; every case and value `[CHECK: author, …]`):** p153, p014 (U2-053, U2-040, U2-060), p019 (U3-063, U2-048), p154 (U2-024), p155 (U3-007, U4-005, U4-008, U3-075), p156 (U3-088, U4-080, U1-089), p048 (U4-007, U3-009), p054 (U2-015, U2-087, U2-085, U2-086), p157 (U2-005), p074 (U1-047, U1-041, U1-066), p158 (U5-072, U5-073, U5-050), p159 (U2-060, U1-055), p160 (U2-070), p161 (U3-068, U4-056, U1-039, U2-041, U1-040), p093 (U2-079), p166 (U5-030). Not used: observations-report item U1-068 (needs the author's approval per use).

**Digest prose cut to end-of-sentence citations:** p014 (Dhillon), p016 (Sutton Ch. 13), p019 (McLeod), p021 (McLeod Ch. 21), p024 (Sutton Ch. 2, ABS, Havtil), p029 (Gullo §16.2.6), p036 (Gullo §16.4), p043 (Sutton Ch. 18), p047 (Stewart & Lewis), p049 (Sutton Ch. 3), p055 (Gullo App. A 4.49, Barker §7.4), p145 (Dhillon), p064 (now §5.4.1.2), p070 (Dhillon straight-line rule dropped; Gullo 4.20 quote kept, owned by Ch. 3), p073 (Barker headroom list → §2.4.7 and §5.4.1.2), p074 (Barker §5.8, §8.11), p080 (Barker §12.10, no deferral), p083 (Gullo §4.4.2.5), p084 (Dhillon hatch locks), p089 (McLeod), p092 (Sutton; "turnaround" paraphrased as shutdowns), p094 (Sutton stair load quote → paraphrase), p098 (Sutton Ch. 18 quote → paraphrase, hedge "may be needed" kept), p099 (Sutton/Schueppert), p100, p101 (Sutton Ch. 9 SIMOPs example, owned by Ch. 3). Kept in full as owned by Ch. 3: p018 Barker §3.5; p023 Sutton Ch. 9 path of travel; p056 Sutton pumps; p079 Barker §11.10 drop area; p084 Sutton Ch. 14; p151 wording unchanged. Barker §3.1 (drop zones and laydown) dropped from p048. "Told in Chapter N" deferrals cut from 8 to 3 (p021 → Ch. 6; p047 → Ch. 8; p074 → Ch. 8).

### Critique item → ID

| Critique / CQA item | ID | Fix |
|---|---|---|
| BLOCKER: checks never quantified (wheel load, width) | p162–p168, p173 | Eq. 3.1 width, Eq. 3.2 wheel load, worked for P-301 |
| BLOCKER: 1.5 m against Barker's 3 m | p165, p164, p120 | Width from Eq. 3.1 (0.9 + 2 × 0.3 = 1.5 m); departure from a single 3 m figure named; project or site minimum governs; no width in research.md → `[CHECK: author, handling-way width]` |
| BLOCKER: Fig. 3.1 caption only | p005, figures/ch03-1.md | Content spec written |
| MAJOR / CQA 9: Sutton ramp limit without caveat | p169–p172, p174 | Conditions are for hand carts and say nothing of the load; Eq. 3.3 worked; winch, powered device, flatter slope or transfer point `[CHECK: author, rule]` |
| MAJOR: two code systems in one route table | p152 | Key: sub-class for lifts, transport class for horizontal legs and pickup, never both |
| MAJOR: safety "first" but Step 8 | p027 | Step 8 described last, criteria stated in Step 1 and applied in Steps 2, 6, 7 |
| MAJOR: Why Bother quotations only | p153, p014, p019 | Practice cases |
| Missing: inbound route for spares and reinstatement | p159, p123, C3.8 | Material route serves phase 5; return route in reverse |
| Missing: deck load values | p166–p168, p083 | Wheel load check; landing capacity as a value |
| Missing: offshore pedestal crane chart | p043 | Capacity at the radius of each laydown zone and the vessel side `[CHECK: author]`; sea state not added |
| (d) As-built pointer | p111 | "(Chapter 7)" → "(§6.4.10)" |
| (e) Access and ladders | p094, p100, C3.23 | One-sentence ladder ruling with §5.4.3.2; access rule by reference to §5.4.2.1, not restated |
| Checklist as form | p137, p175–p180 | C3.1–C3.25, header, part × check grid, Y/N/NA, evidence, remark, open items, sign-off |
| Abbreviations | p024 ABS, p029 LTS and STL, p031 IPS, p112 FEED, p152 TP and LZ, p180 EPC | Expanded at first use; AMCP is a designation |
| Frequent = F1 only | p057, p133 | "removed in band F1" |

Not addressed (out of brief, for EIC): ATEX-rated forklifts and vehicle entry permits; sea state (D28 open).

### Equations

| Eq. | Formula | Para | Source | Worked (illustrative) |
|---|---|---|---|---|
| 3.1 | W_hw ≥ w_t + 2 c_s | p163/p164 | `[CHECK: author, formula]`; c_s project value | 0.9 + 2 × 0.3 = 1.5 m (p120) |
| 3.2 | P_w = (m_p + m_f + m_t) g / n_w ≤ P_allow | p167/p168 | `[CHECK: author, formula]`; n_w = 3 for a 4-wheeled trolley `[CHECK: author, n_w]`; P_allow from manufacturer's load table or structural | 750 × 9.81 / 3 = 2453 N ≈ 2.5 kN > 1.5 kN grating → chequer plate ≥ 2.5 kN (p173) |
| 3.3 | F = m g (sin θ + μ_r cos θ); down: m g (sin θ − μ_r cos θ) | p170/p171 | `[CHECK: author, formula]`; push limit: ISO 11228-2 candidate `[CHECK: author, source and limit values]` (not read; not in References) | Level: 750 × 9.81 × 0.02 = 147 N (p120); 15°: 7358 × 0.2781 = 2046 N, part alone 1650 N, ×14 the level force, ≈ 209 kg held; down 1762 N (p174) |

Inputs labelled illustrative: cradle 40 kg, trolley 60 kg, trolley width 0.9 m, c_s 0.3 m, μ_r 0.02, grating 1.5 kN.

### Anecdote slots

No `[ASK: anecdote]` slot was in the text. A5 (§3.3 main story) and A6 (transfer point or laydown zone box) stay on chapters/author-asks.md list A, optional; Why Bother now stands on the practice cases.

### Checks

- desk.py ids ch03: 29 IDs added (p152–p180), 171 IDs, no duplicates.
- stylecheck: only "numeral starts sentence" false positives (key line, ABS "c. 2015)." in p024 and References), one backtick-parenthesis false positive (p005), "750 × 9.81 / 3" spacing in an equation, editorial markers (intended); the one American form is "minimize" inside the p151 quote.
- copycheck: References entries and the AMCP 706-134 handbook title in fn 2 only.
- Banned terms: no lifting plan, dead legs, mh_navis, APD, MHS-AD, turnaround, "up to 25 kg", "frequent", one-off; "lifting beams" and "laydown areas" only inside the p151 Sutton quote.
- Paragraphs over 130 words: none (p021, p036, p048, p074, p083 trimmed).
- Markers: 28 `[CHECK]`, 1 `[ASK]` (Table 3.1).

### Open for the author (new in this unit)

- Every `[CHECK: author, project case(s)/values/method]` on the practice paragraphs: p153, p014, p019, p154, p155, p156, p048, p054, p157, p074, p158 (×2), p159, p160, p161 (×2), p093, p166.
- Eq. 3.1–3.3 formulas; side clearance c_s; n_w = 3; handling-way width rule and the departure from Barker's 3 m (p162, p165).
- Ramp rule for heavy parts and the permissible push force source (p172, p174).
- Offshore pickup: pedestal crane capacity at laydown radius (p043).
- Position classes under sky / on the ground / elevated enclosed (p054): wording for the book.

## CQA return R1 (new-direction unit, 01:32:44) — fixes at 04:15:50, 177 IDs
- M1 p014: the Dhillon citation is dropped; the sentence is the book's own.
- M2: the formula CHECKs on Eq. 3.1–3.3 are removed (p164, p168, p171); Eq. 3.1 keeps its D52 marker at p162; n_w stays at D52.
- M3 p172: the ISO 11228-2 mention is cut ("say less"); the D50 marker stays.
- M4: the ABS year waits for RES (c. 2015 unchanged).
- M5: all author markers are tagged D48–D53 (EIC); Table 3.1 [ASK] is tagged D53.
- S1: Eq. 5.1 lines for Leg 1 (675 kg, 1 t point) and TP-1 (715 kg ≤ 1 t, with the cradle). S2: p094 and p100 reduced to one pointer to §5.4.3.2.
- S3: p014, p168, p173 and p174 split. Leg 1 and Leg 3 split after S1. 6 new IDs.

## Restructure 2026-12-08 (template change)

New heading outline:

- 3.1 The Route Sketch and Route Table (output, Figures 3.1–3.2, and the rule p011 at the end)
- 3.2 Why Bother
  - 3.2.1 Access Is Not a Way Out
  - 3.2.2 The Route Is Decided Too Late (former 3.3.2 + 3.3.3)
- 3.3 How We Get There
  - 3.3.1 Step 1: State the Philosophy
  - 3.3.2 Step 2: Fix the Destination
  - 3.3.3 Step 3: Classify the Starting Position
  - 3.3.4 Step 4: Choose the Preferred Method
  - 3.3.5 Step 5: Bring the Part Out Under Sky
  - 3.3.6 Step 6: Lower the Part Through Transfer Points
  - 3.3.7 Step 7: Move the Part Horizontally
  - 3.3.8 Step 8: Define the Areas by Handling Safety
  - 3.3.9 Recording the Route and Keeping It Alive
- 3.4 On Site: A Pump Inside a Process Structure (former 3.5.1 The Unit is its intro)
  - 3.4.1 The Route, Onshore
  - 3.4.2 The Same Route, Offshore
- 3.5 Traps
- 3.6 Back to the Drawing Board
- 3.7 Checklist
- 3.8 Takeaways
- References

Old → new map:

§3.1 → §3.1
§3.2 → §3.1
§3.3 → §3.2
§3.3.1 → §3.2.1
§3.3.2 → §3.2.2
§3.3.3 → §3.2.2
§3.4 → §3.3
§3.4.1 → §3.3.1
§3.4.2 → §3.3.2
§3.4.3 → §3.3.3
§3.4.4 → §3.3.4
§3.4.5 → §3.3.5
§3.4.6 → §3.3.6
§3.4.7 → §3.3.7
§3.4.8 → §3.3.8
§3.4.9 → §3.3.9
§3.5 → §3.4
§3.5.1 → §3.4
§3.5.2 → §3.4.1
§3.5.3 → §3.4.2
§3.6 → §3.5
§3.7 → §3.6
§3.8 → §3.7
§3.9 → §3.8

Retired heading IDs: p010 (3.2 The Rule), p022 (3.3.3 Maintenance Planning Is Too Late to Find a Route), p114 (3.5.1 The Unit). IDs 177 → 174; desk.py ids added 0.

Heading renames: 3.1 "Where We End Up" → "The Route Sketch and Route Table"; 3.3.2 "The Route Is Decided Late, or Not at All" → "The Route Is Decided Too Late" (covers both merged subsections).

Wording fixes in paragraphs: none. No run-in labels added (no cut heading was a named step). No [ASK] added.

Notes for the central remap:
- In-text references written as "Section 3.x" (not "§") were left unchanged and need the same map: p009 "Section 3.5" (→ 3.4), p027 "Section 3.4.9" (→ 3.3.9), p164 and p171 "Section 3.5.2" (→ 3.4.1).
- "§3.5", "§3.6", "§3.7" inside "(Barker 2017, §…)" in p018, p165 and p090 are Barker's sections, not this chapter's: they must not be remapped.

Under four paragraphs:
- 3.1 The Route Sketch and Route Table: 2 prose paragraphs (p008, p009) plus figures, table key and the rule quote. Nothing to merge into it without moving content out of its place; left as is, for the author.
- Parent intros 3.2 (1), 3.3 (2), 3.4 (1): carried by their subsections.
- Exempt: 3.5 Traps, 3.6 Back to the Drawing Board (3), 3.7 Checklist, 3.8 Takeaways, References.

Checks: stylecheck flags unchanged (same set, line numbers shifted). Script check: all 174 remaining IDs present; content paragraph text identical; only heading lines changed.
