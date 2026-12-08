# Ch. 5 — Lifting devices — Notes

Open questions, sources and `[CHECK]` items for this chapter. Open questions from the brief are settled in the section plan.

## Open questions

_See "Open questions for the author" in `brief.md`._

## [CHECK] items

- EEMUA 101 current edition.
- NORSOK R-002 current edition.
- Which national regulations and EN standards to cite for cranes, hoists and lifting points.

## Sources used

_None yet._

## Dhillon 1999: handling-related considerations (added 2026-12-07)

Source: B. S. Dhillon, *Engineering Maintainability*, Gulf, 1999. Local text in `references/dhillon-1999-engineering-maintainability/`. The book is US and defence-oriented, and its numbers are imperial and from 1999. Use it as a citation and an argument, never as design values; current standards govern. Items marked *(Claude's link)* are my reading of how the point applies to process plant, not Dhillon's words.

- **Capacity marking (Ch. 7, Safety and maintainability design).** Indicate the weight-lifting or weight-holding capacity on hoists, lifts and jacks.
- **Hoisting points (Ch. 7, Safety checklist).** "Clear identification of jacking and hoisting points". Mark the centre of gravity on equipment that will be lifted (Instability).
- **Hoist rope inspection (Ch. 9, Condition monitoring).** Eddy current testing is listed for hoist ropes. This is a minor point for the inspection section; the governing inspection regime comes from standards and regulation.
- **Standardisation (Ch. 5, Standardization goals).** Minimise the number of different models and makes of equipment in use. *(Claude's link)* For lifting devices this could mean the same beam sizes, trolley types and lifting lug designs across a unit. Author to confirm whether this is real practice.
- **Support during removal (Ch. 5 checklist).** Make provisions to support units during removal or installation.

## Research context

Web research round 1 (2026-12-07) is in `research.md`, which opens in the audit tool's **Research** tab. Its evidence tags: **[V]** verified against the primary source; **[S]** read once, so treat it as `[CHECK]`; **[B]** cited in Gullo & Dixon or Dhillon but not read. Its "Author's practice: mh_navis" section is the author's own working method, not a citation. Client-typical thresholds in it are not book rules until the author confirms them.

Cross-links found while merging:
- **Capacity and point marking.** Dhillon's rules (capacity marked on hoists and jacks, hoisting points identified) match HSG221 paras 244 and 249 [V], which are the current, citable ones. Cite HSG221 and use Dhillon only as background.

## McLeod 2015: handling- and maintainability-related considerations (added 2026-12-07)

Source: R. W. McLeod, *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*, Gulf Professional Publishing, 2015. Local text in `references/mcleod-2015-designing-for-human-reliability/`. McLeod was an oil company's global discipline lead for human factors, and the book is written for oil, gas and process. He mostly writes about operators, but his cases and his project arguments also apply to maintenance and handling. Standards he quotes (NORSOK S-002, ISO 10438) are quoted from the editions current in 2015; check them against the current editions before citing. Items marked *(Claude's link)* are my reading, not McLeod's words.

- **Device clashes with its surroundings (Ch. 6, Hard truth 2, Fig. 6.3).** A davit arm on top of a tank, used to lift a heavy manway cover, regularly struck a light fixture. The bulb then had to be changed often, and a crew member was photographed standing on the handrails to do it. *(Claude's link)* A permanent lifting device needs its swing and load path checked against nearby fittings, otherwise it creates new work at height.
- **Removed covers need support (Ch. 4).** Manual vs assisted support for heavy manway covers.

## Barker 2017: handling-related considerations (added 2026-12-07)

Source: G. B. Barker, *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*, Gulf Professional Publishing, 2017 (identified by RES). Local text in `references/barker-2017-plant-layout-and-piping-design/`. It is the layout designer's view (plot plans, equipment, piping), ASME B31.3-based, with US and metric units. The figures are not captured, so only the text and tables are available. Its numbers are typical practice of one author, not a standard: cite them as "typical" and keep project or client values separate. Items marked *(Claude's link)* are my reading.

- **Size the device for the heaviest item (Ch. 11, §11.10).** The davit or trolley beam must be designed for the heaviest item to be removed.
- **Structure loads from handling (Ch. 12).** Structure design includes exchanger bundle removal loads, taken as half the weight of the tube bundle. Monorails, davits and hitch points must be located to allow removal of heavy equipment, and headroom between floors must allow for monorail clearance and cable trays. *(Claude's link)* This links to Rule 5 and cable trays.
- **Fixed devices for exchangers (Ch. 6).** Davits, hitch points, pulling posts, fixed structures with trolley beams, travelling gantry cranes, and cranes with hydraulic bundle extractors.
- **Catalyst handling (Ch. 12).** Top head platforms need monorails with access to grade. Elevators may be needed for catalyst sacks and pallet trucks.

## Sutton 2017: handling-related considerations (added 2026-12-07)

Source: I. Sutton, *Plant Design and Operations*, 2nd ed., Gulf Professional Publishing, 2017 (ISBN 978-0-12-812883-1; edition confirmed by RES). Local text in `references/sutton-2017-plant-design-and-operations/`. It is a broad process-safety and operations handbook, US-oriented (OSHA, API), with typical values given as guidance ("site-specific analysis should be carried out"). Items marked *(Claude's link)* are my reading.

- **Inspection and tagging (Ch. 8, Lifting precautions; Wire ropes, chains and slings).**
  - All lifting equipment is tested and inspected, and some companies use a colour code per inspection period.
  - Slings are checked before use and inspected regularly; defective ones are destroyed.
  - Tag lines are non-conductive, at least 2 m long.

  This is operational background for the device register; HSG221 and LOLER govern.
- **Ladders must not obstruct removal (Ch. 2, Ladders).** Vertical ladders are fixed to permanent structures, never to removable items such as manways or handrails, and must not interfere with removing any item. *(Claude's link)* The same rule applies to monorail beams and davits.

## Stewart & Lewis 2012: handling-related considerations (added 2026-12-07)

Source: M. Stewart & O. T. Lewis, *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*, 1st ed., Gulf Professional Publishing, 2012 (ISBN 978-0-12-397016-9; identity and completeness confirmed by RES). Local text in `references/stewart-lewis-2012-heat-exchanger-field-manual/`. A training-course style field manual for upstream oil and gas, written in bullet notes, US units, ASME VIII and TEMA. Figures (photos) were lost in conversion. Items marked *(Claude's link)* are my reading.

- **Bundle extractors (Ch. 3, Heat Exchanger Bundle Removal).** Two kinds are shown: a stationary shop extractor that removes most bundles, and a larger portable extractor for large or stuck bundles. Figures are photos only (lost in conversion).
- **Pulling points on the tube sheet (Ch. 3, Bundle Removal Attempts; Ch. 2, Picking Components).** The normal method is pulling on eyebolts threaded into the tube sheet; the threads "often ... strip out during first attempts", after which pulling eyes and jacking lugs are welded on. Ch. 2 lists "include pull holes for bundle extraction" as a component detail. *(Claude's link)* Pull holes are a design item to specify; welding lugs on a tube sheet during a shutdown is the field fix when they fail.
- **Pulling hazards (Ch. 3, Extraction of Tube Bundle from Shell).** A stuck bundle is pulled "ever so slowly", "using many tons of force", because "a broken choker cable here could lead to serious injury". *(Claude's link)* Supports the device chapter's point on rated slings and exclusion zones during pulls.
- **Tube extraction (Ch. 3, Removing Tubes from a Cage).** In the shop, tubes are clamped and pulled from the cage with a cable winch. Shop context only.

## Open items moved out of the draft (first full draft, 2026-12-07, GhostWriter)

Stage 1 skeleton, written under the Editor's Ch. 5 special rule: the brief is still Claude's proposal, so the draft gives the full template, the cited literature on each device type and on scaffolding (attributed, with caveats), and short neutral paragraphs where the author's content is missing. Nothing in the draft is presented as the author's method. Body text about 3,850 words (target about 3,500). The draft is kept clean; every item below stands in the text without a marker and is still open.

**Author input needed**
- Scope and length: confirm the device types in Table 5.2 and the depth per type; confirm the chapter target (brief: 30–35 pages; this skeleton: about 3,500 words). [ASK]
- §5.1 output: device record for the unit (Table 5.1) or a data sheet per device; its name ("device record", "lifting device schedule" or "register"); its columns. Table 5.1 combines the brief's proposal with the attributes he keeps in his own register in practice (tag, type, SWL, permanent/portable, manual/powered, location, certification). [ASK]
- §5.1 scaffolding output (e.g. scaffolding needs per item and the design provisions that reduce them). [ASK]
- §5.2 the rule: the text only says what the rule covers. Brief's candidate wording (Claude's): "A lifting device is equipment, not an accessory: it is designed, rated, installed, certified and inspected like any other item, and the structure it hangs on is designed for it." [ASK]
- §5.3 main story: [ASK: anecdote] a device or access provision that could not be used as designed (brief's prompts: a monorail that ends short of the item, a lifting lug nobody can certify, a davit with no space to swing). The two McLeod cases stand in until then.
- §5.3–5.7: From the field boxes, at most one or two: [ASK: anecdote] (e.g. a stuck bundle, a scaffold that stayed for years).
- ~~§5.4 structure: the template asks for numbered steps ("Step 1: …"). The draft uses topics because the method is not yet the author's. His steps for producing the device record are needed. [ASK]~~ *(superseded: the draft uses Step 1–5 headings, see notes below)*
- §5.4.1: whether floor cranes, A-frames and below-the-hook devices are in scope. [ASK]
- §5.4.1, open question 10 (bundle extractors in Ch. 5): kept to one sentence each (Barker, Stewart & Lewis), not decided. [ASK]
- Open question 2 (rigging gear: slings, shackles, loose gear): not mentioned in the text and not decided. His practice keeps loose gear as a separate list after the devices because it is not in the 3D model; whether the book covers it is his call. [ASK]
- §5.4.2: his rules for the load basis (any margin of device SWL over the heaviest part), the load case issued to structural engineering, and the headroom check. The client-typical margin and test load in his mh_navis tool are not used. The HSG221 load-case composition (hook load + slings + hoist/trolley + hand-chain pull) is [S] in research.md and is not used. [ASK]
- §5.4.3: load testing at installation (test load, who witnesses); which design standards the book names (EN, ASME B30, NORSOK R-002); jurisdictions beyond Great Britain. [ASK]
- §5.4.4: his rule on access for the examiner; examination schemes in practice; who keeps the device record after handover (link to Ch. 7). [ASK]
- §5.4.5: his rule for permanent versus portable at device level (when a portable device with permanent attachment points beats a fixed device); whether standardising device types across a unit is real practice (Dhillon link). [ASK]
- §5.4.6 scaffolding, all content: what the design gives scaffolding (erection space, footing, tie-in points); when permanent access beats scaffolding; scaffolding in the handling study and in shutdowns (shutdown handling procedure); its output, traps and checklist lines. Also whether scaffolding stays as §5.4.6 inside the template or becomes its own numbered section. [ASK]
- §5.4.6: "one of the most common aids to maintenance and an extension of it" paraphrases his words in MEMORY (2026-12-07); confirm the wording. [ASK]
- §5.5 On Site: the worked example (brief's prompts: a monorail serving a row of pumps, or a davit for a PSV linked to the Ch. 1 opening) and its values. The text only says what the example will cover. [ASK]
- §5.6: his traps. The brief's three proposed traps (lifting points added late with no structural load case; monorails that do not reach the item or the laydown point; devices nobody can inspect without scaffolding) are not in the text. [ASK]
- §5.7: confirm that scaffolding needs space, footing and tie points that the design can give or deny (brief: "[ASK: confirm]"). [ASK]
- §5.8: his checklist lines, and the scaffolding lines (none in the text). [ASK]
- Open questions not decided and kept out of the text: 2 (rigging), 6 (general layout: platforms, ladders), 9 (confined space), 10 (bundle extractors), 12 (NORSOK R-003). [ASK]

**Claude's proposals, now in the text without a marker; confirm or replace**
- Opening: the framing "Ch. 2 selects the method, Ch. 5 designs the device in" (from the 2026-12-07 restructure in MEMORY) and its wording.
- §5.1: the term "device record" and the eight columns of Table 5.1 (caption marked illustrative).
- §5.1: "kept next to the lifting matrix of Chapter 2".
- Table 5.2: the mapping of each device to a Ch. 2 sub-class (Table 2.4 is itself still a proposal); the floor crane row has no source.
- §5.3.1: the reading of McLeod's case ("its swing path crossed a light fitting, and the clash created a recurring task at height").
- §5.3.2: "about 40 kg" (conversion of 87 lb).
- §5.4.1: "a device can serve several removable parts, and one removable part can need two devices in sequence" (E2 example).
- §5.4.2: "the heaviest of them is read from the matrix"; "a device has a working envelope as well as a rating"; linking cable trays (Rule 5) to the ladder rule; "some lifting provisions belong to the item, not to the structure".
- §5.4.3: "the device record holds the same SWL as the marking on the steel".
- §5.4.4: the 30-year life and "about 30 examinations" (illustrative; arithmetic from the LOLER 12-month interval for lifting equipment, labelled illustrative in the text); "lifting devices carry the same kinds of cost, with the periodic examination in place of calibration"; the examiner access paragraph; "the device record is handed over with the plant".
- §5.4.5: "applied to lifting devices, these points favour a small set of device types and portable gear specified and bought with the plant"; "a project may set the conditions … and record them in the Mechanical Handling Philosophy".
- §5.4.6: "scaffolding is work at height"; "an anchor point is not a lifting point, and its rating does not apply to lifting"; "the lifting matrix applies the same logic to lifting".
- §5.4.7: the whole discipline-ownership paragraph (structure, layout, piping, electrical, vendors via the skid specification and vendor drawing review).
- §5.6: the choice and wording of the seven traps (each rests on a cited source).
- §5.7: the whole paragraph.
- §5.8: all checklist lines (derived from the cited sources and Ch. 2).
- §5.9: all takeaways.

**Sources to verify**
- HSG221 (HSE 2007, 2nd ed.), paras 231, 243, 244, 249, 250, 251, 258: [V] in research.md; page numbers [CHECK page].
- LOLER 1998 through the HSE guidance page: examination before first use, after installation, after exceptional circumstances; 12-month / 6-month intervals or an examination scheme: [V] in research.md. Regulation numbers not cited [CHECK].
- EEMUA 101, 2nd ed., 2013: scope from the publisher's summary only; clauses unread. Machinery Directive 2006/42/EC is replaced by Machinery Regulation (EU) 2023/1230 from 20 January 2027; check for an EEMUA revision before publication [CHECK].
- ASME BTH-1-2023 and ASME B30.20: scope from the ASME product page [V, medium]; B30.20 edition [CHECK].
- NORSOK R-002: cited only through the Havtil Facilities Regulations guidance to §69 [V]; edition to state before publication (REFERENCES.md: R-002:2017+AC:2019) [CHECK]. Annex B unread.
- NORSOK S-002: 2004 wording via McLeod; 2025 clause unread [CHECK].
- Curole et al. 1999 (OTC 10878): cited through McLeod; original unread.
- Not used in the text (unverified or not in the registers): HSG221 load-case composition and examination scheme covering foundations and attachment points [S]; HSE on competent-person independence [S]; PM55 [S]; EN 13001, EN 14492-1/-2, EN 15011, EN 13157, ASME B30.2/.11/.16/.17/.26 editions, API Spec 2C / RP 2D, DNV-ST-0378, LEEA guidance; EN 12811-1 and OSHA 1926.450 for scaffolding (named in LITERATURE.md from card research, not seen in a register).
- Page numbers for every book citation [CHECK page].

**Register IDs behind the citations in the draft**
- Barker 2017: §3.2 BA17-03-005 (unobstructed areas); §3.7 BA17-03-039 (vertical vessels), BA17-03-040 (exchangers, 900 kg), BA17-03-041 (pumps and compressors, 900 kg); §6.6 BA17-06-020 (fixed devices quote), BA17-06-021 (trolley beams, gantries, extractors); §11.10 BA17-11-010 (heaviest item quote); §12.6 BA17-12-012 (location quote), BA17-12-014 (half bundle weight, typical); §12.10 BA17-12-018 (headroom), BA17-12-019 (catalyst monorail quote).
- Sutton 2017: Ch. 2 SU17-02-095 (ladders quote); Ch. 8 SU17-08-026 (colour code); Ch. 11 SU17-11-011 (wear and tear quote); Ch. 14 SU17-14-009 (2 m, anchor points, maintenance consulted), SU17-14-010 (anchor point definition, 5000 lb / 2250 kg), SU17-14-012 (not generally required on proper scaffolds); Ch. 16 SU17-16-019 (critical valves, permanent access).
- McLeod 2015: Ch. 5 MC15-05-025 (Curole et al., secondary), MC15-05-048 (valve criticality analysis), MC15-05-050 (platforms vs scaffolding), MC15-05-051 (temporary scaffolding, footnote 21); Ch. 6 MC15-06-014 (davit clash); Ch. 21 MC15-21-035 (90% review, boom lifts), MC15-21-079 (NORSOK S-002 2004 quote).
- Gullo & Dixon 2021: §4.4.2.3 GD21-04-060 (common vs special), GD21-04-061 (justify special equipment), GD21-04-097 (lifetime cost drivers); §5.7 GD21-05-037 (material handling equipment quote), GD21-05-039 (hoist fittings quote); §7.6 GD21-07-022 (procure with the asset); §10.2.2 GD21-10-016 (centre of gravity quote); App. A GD21-A-057 (item 4.83 quote).
- Dhillon 1999: Ch. 5 DH99-05-006 (standardisation goals); Ch. 7 DH99-07-005 (guides, stops, tracks; AMCP 706-133, 1976), DH99-07-006 (capacity marking; AMCP 706-133, 1976), DH99-07-023 (hoisting points; AMCP 706-134, 1972).
- Stewart & Lewis 2012: Ch. 2 SL12-02-024 (pull holes quote); Ch. 3 SL12-03-111 (shop extractor), SL12-03-115 (escalating attempts, threads strip), SL12-03-116 (eyebolts normal method).
- No register (research.md, [V]): HSG221 paras; LOLER via HSE guidance; EEMUA 101 scope; ASME BTH-1-2023 / B30.20 scope; Havtil §69 guidance on NORSOK R-002.

## Stage 2 finish (2026-12-07, GhostWriter)

Revision of the stage 1 skeleton against the brief, MEMORY, the scope map and the current Ch. 2 draft. Still a skeleton under the Editor's Ch. 5 special rule: no method is presented as the author's. Body text now about 4,080 words without headings, tables and references (target about 3,500). The extra length comes from gaps Ch. 2 hands to Ch. 5 (beam clamps, manual or powered, device heights) and three new citations; other paragraphs were cut to make room. Everything listed under "Open items moved out of the draft" above still applies unless superseded here.

**What changed**
- **Output name.** "Device record" replaced by **"lifting device schedule"** throughout, because Ch. 2 §2.4.8 now sends every selected device to "the lifting device schedule" and the brief proposes that name. The [ASK] on name and form (schedule or per-device data sheet) stays open. Table 5.1 gains a "Manual or powered" column (his register keeps this attribute, research.md).
- **Beam clamps (author's rule, MEMORY 2026-12-07).** New paragraph in §5.4.1, a Table 5.2 row reworded to "at a prepared beam-clamp position", a trap, a checklist line, a takeaway, and mentions in §5.4.7 and §5.7. Cross-referenced to Ch. 2 §2.4.5, which states the rule in full. "Stiffeners" follows the Terminology table; the MEMORY [CHECK] on "nerves" = welded web stiffeners is still open.
- **Manual or powered (gap from Ch. 2 §2.4.5, "Chapter 5 covers the choice").** New paragraph in §5.4.5; the text repeats Ch. 2's line (weight, travel distance, frequency; set in the MH Philosophy) and says only that the criteria complete the topic.
- **Device heights (gap from Ch. 2 §2.4.7, "the values of each element depend on the device and are covered in Chapter 5").** Added to the headroom paragraph of §5.4.2: the two device elements of the height stack. No values given.
- **Repetition with Ch. 2 reduced.** Barker's §3.7 table shortened to one sentence with a pointer to §2.3.3; the HSG221 para 249 paragraph shortened with a pointer to §2.4.5; the LOLER interval kept (device-level home) but the 30-year illustrative arithmetic removed (Ch. 2 §2.3.2 already gives the arithmetic). Sutton's "wear and tear" quote removed (already in Ch. 2 §2.3.2).
- **§5.3:** "Two published cases" corrected to "Three"; boom lifts "linked to many fatalities" added from the register (MC15-21-035).
- **§5.4.2 split:** "Travel and end stops" is now its own paragraph, with the monorail end at a transfer point or laydown zone (Ch. 3).
- **§5.4.6:** "Three sources tie permanent access to frequency and criticality" corrected to "frequency or criticality" (Sutton's critical-valve rule is about criticality only).
- **Removed to keep length:** Barker §3.2 quote (BA17-03-005); Gullo & Dixon App. A item 4.83 (GD21-A-057); Dhillon capacity-marking quote (DH99-07-006; HSG221 para 244 carries the point); Franck's lifetime cost drivers (GD21-04-097). Remove them from the register-ID list above.

**New citations (register IDs)**
- GD21-04-088, Gullo & Dixon 2021, §4.2.2.1 (Franck): support structures strengthened for anticipated weight increases. Used in §5.4.2 "Margin for later change", with the caveat that his context is equipment design in general.
- MC15-21-061, McLeod 2015, Ch. 21: NORSOK S-002 (2004) "where frequent access is necessary or easy access is critical, the access shall be permanent". Secondary; 2004 edition; footnote 5 covers the 2025 revision.
- SU17-14-012, Sutton 2017, Ch. 14: open accessways for hoist areas need fall protection (US basis). §5.4.2 "Clearance around the device".
- SL12-03-121, Stewart & Lewis 2012, Ch. 3: "a broken choker cable here could lead to serious injury". §5.4.2 "Pulling points". The pull touches rigging (open question 2); kept to one sentence on the hazard.
- GD21-04-061 locator in §5.4.5 checked: §4.4.2.3 (design reviews verify that special tools and unique support equipment are documented and justified). GD21-04-058 (multi-function, industry-standard equipment, §4.4.2.1) was tried and cut for length; not cited.
- DH99-07-023 is now dated in the text as from a 1972 US defence handbook (AMCP 706-134), per the register.

**Claude's proposals now in the text without a marker; confirm or replace (additions to the list above)**
- §5.1: "During design the schedule carries the load cases, heights and clearances that other disciplines must provide; after handover it lists the equipment to be examined."
- §5.1: Table 5.1 "Manual or powered" column.
- §5.4.1 Beam clamps: "the prepared position is entered in the lifting device schedule like a padeye" (brief lists "entry in the lifting device schedule" with his beam-clamp rule; confirm), and "the clamp itself is portable gear, kept in the maintenance store and examined there" (matches Ch. 2 §2.5 / Figure 2.2 wording, itself a proposal).
- §5.4.2 Margin: "a project may decide whether a device and its structure carry a margin over the heaviest part, and record it in the MH Philosophy" (option only; his SWL-margin rule is still [ASK]; the 125% client-typical value is not used).
- §5.4.2 Headroom: "two elements of that stack belong to the device … both come from the data of the selected device and are carried in the schedule". [ASK] his typical values or sources for device heights per type.
- §5.4.2 Travel: "a monorail ends where the load is handed over, at a transfer point or a laydown zone".
- §5.4.3 Marking: "so that the schedule, the drawing and the device agree".
- §5.4.4: "however rarely it lifts"; "the schedule records the interval for each device"; "the code suits portable gear, such as beam clamps and chain hoists, which moves between locations"; "where that access needs scaffolding, every examination carries the cost of the scaffold" (brief trap "devices nobody can inspect without scaffolding").
- §5.4.5 Manual or powered: "a powered hoist or trolley brings an electrical supply and controls to the device, and with them an interface with the electrical discipline".
- §5.4.7 and §5.7: electrical discipline supplies powered hoists and trolleys; prepared beam-clamp positions owned by structural engineering (Ch. 2 §2.4.5 names structural as owner).
- §5.6: the trap wording "A beam clamp will do; nothing to design" (paraphrases his words in MEMORY, "they will use beamclamp so nothing to do").
- §5.8: new lines on beam clamps, device heights, and manual or powered.
- §5.9: new takeaway on beam clamps; LOLER takeaway reworded to "default interval … 12 months".

**Author input still needed (new or sharpened)**
- §5.4.5 Manual or powered: his criteria for the line (weight, travel distance, frequency of use), and what a powered device needs from the design (supply, controls, hazardous-area rating). [ASK]
- §5.4.2: typical device heights (beam and trolley, clamp, padeye and shackle, closed hoist height) or where he takes them from. [ASK]
- §5.4.3: load testing at installation (test load, witness) is now named in the text as completing the topic; content still [ASK].
- ~~§5.4 headings: the settled template asks for "Step N" headings; this skeleton keeps topic headings because the steps would be a method the author has not given. Editor to confirm this exception for Ch. 5, or the author to give his steps. [ASK]~~ *(superseded: the draft uses Step 1–5 headings, see notes below)*
- §5.3: [ASK: anecdote] main story still open; the three McLeod cases stand in.

## Stage 4 finalise (2026-12-07, GhostWriter)

Applied the sources-and-facts audit and the voice audit. Still a skeleton under the Editor's Ch. 5 special rule. Running text about 4,000 words without headings, tables, checklist and references (whole file about 4,670 words before References). Everything listed above still applies unless superseded here.

**Superseded or removed**
- §5.2 now states a rule (see proposals below); the old "the text only says what the rule covers" item is superseded, but his wording is still [ASK].
- §5.4 headings are now "Step 1" to "Step 5" (Identify the Device Types; Define What Each Device Needs from the Design; Rate, Mark and Test; Set the Inspection Regime; Decide Permanent or Portable), with §5.4.6 Scaffolding and §5.4.7 Interfaces unnumbered. The earlier request for an Editor exception is withdrawn; the step names and order are Claude's proposal (below).
- §5.5 On Site now has a short worked example; the earlier "text only says what the example will cover" item is superseded. The brief's prompts (monorail along a row of pumps; davit for a PSV) are still open if he prefers them. [ASK]
- Removed from the text: the scaffolding output forward reference in §5.1; "load testing … completes this topic" (§5.4.3); "the criteria … complete this topic" (§5.4.5); the scaffolding-provisions placeholder at the end of §5.4.6; the Barker §3.7 assignments (now a pointer to §2.3.3); the NORSOK S-002 quotes and Sutton's critical-valve rule in §5.4.6 (now a pointer to §2.3.3; old footnote 5 deleted, the 2025 revision stays in the References line); "how scaffolding enters the study and the shutdown handling procedure" from the §5.4.6 scope. The [ASK]s for all of these stay open (see list above and below).
- Register IDs no longer cited in the text: BA17-03-039/-040/-041 (now via §2.3.3), MC15-21-079 and MC15-21-061 (NORSOK S-002, now via §2.3.3), SU17-16-019 (critical valves, now via §2.3.3).
- "One of the most common aids to maintenance" replaced by his recorded words "a very common aid to maintenance and an extension of it" (MEMORY 2026-12-07). The earlier [ASK] on that wording is closed.
- Beam-clamp trap now quotes his recorded words, normalised: "They will use a beam clamp, so nothing to do." (MEMORY 2026-12-07). Ch. 2 uses "We'll use a beam clamp, nothing to do." (with a contraction); the Editor should align Ch. 2. Not edited here.

**Claude's proposals, now in the text without a marker; confirm or replace (additions)**
- §5.2 the rule: "A lifting device is designed into the plant like any other item of equipment. It is designed, rated, installed, certified and inspected, and the structure it hangs on is designed for it." Adapted from the brief's candidate; "equipment, not an accessory" dropped because "lifting accessory" is a LOLER category (slings, shackles) and the contrast would mislead. [ASK] his rule, and whether it should also cover access aids.
- Opening: "scaffolding, the main access aid: temporary access for maintenance work" (definition from the MEMORY term "access aid").
- §5.1 Table 5.1: the two illustrative rows (tags LP-201 and LP-203, "Manual", "not less than 700 kg / 180 kg; value per the project's margin", design provisions, "periodic thorough examination; interval per the project's examination regime"). Weights, locations, the 2.5 m and the two-point rigging come from Ch. 2 §2.5 (illustrative there too).
- §5.4 intro: "Each step adds columns to the lifting device schedule of Table 5.1"; the five step names and their order.
- §5.4.5: "this step covers the device-level side"; the "project may set the conditions…" sentence moved into "What the guidance prefers".
- §5.4.7: "The lifting device schedule is where those needs are written down for each discipline."
- §5.5 On Site, the whole example: the padeyes carried from Ch. 2 §2.5 into schedule entries, step by step; "the matrix notes a two-point rigging … the schedule carries that note"; "if the beam-clamp alternative is chosen, the entry changes to class B3, and the stiffened, checked and marked position becomes the structural work"; "SWL not less than the load basis, at the value the project's margin gives" (no margin value given; his rule is [ASK]); "periodic thorough examination at the interval of the project's examination regime" (no interval stated; whether a fixed padeye is examined as lifting equipment or as an accessory under LOLER is not settled here [CHECK]); "permanent devices with portable hoists, bought with the plant"; manual chain hoists. All values illustrative.
- §5.6: the beam-clamp trap wording; the reworded pulling-point trap.
- §5.7: the added vendor sentence (skid specification and vendor drawing review, Chapter 1, Rule 6).
- §5.8: new lines "Monorail ends at a transfer point or laydown zone", "Centre of gravity marked on items to be lifted"; reworded examiner-access line.
- §5.9: reworded takeaways 1, 4, 6 and 7.
- §5.4.3: "lifting equipment is in general thoroughly examined before it is first used" ("in general" added for the reg. 9 exception, see below).

**Author input still needed (new or sharpened)**
- §5.4.6 scaffolding: everything the design gives scaffolding (erection space, footing, tie points), scaffolding in the mechanical handling study and in the shutdown handling procedure, the scaffolding output, traps and checklist lines. The text now only covers permanent versus temporary access and working at height. [ASK]
- §5.4.3: load testing at installation (test load, witness). [ASK]
- §5.4.5: his criteria for manual versus powered. [ASK]
- §5.5: confirm the example (carry Ch. 2 §2.5 devices) or give his own (monorail along a row of pumps; davit for a PSV). [ASK]
- [ASK: anecdote] for §5.3 and at most one or two From the field boxes; none written.

**Sources to verify (additions)**
- LOLER reg. 9(1): exception from examination before first use for new equipment with a recent declaration of conformity that is not assembled on site [CHECK]. The text says "in general"; after checking, either add the exception to footnote 4 or confirm the plain statement.
- Curole et al. 1999: the OTC paper number 10878 comes only from McLeod's reference list (MC15-05-025) and conflicts with REFERENCES.md (number unconfirmed; OSTI 483709 closest). Confirm on OnePetro [CHECK]. The reference now says "number unconfirmed".
- NORSOK R-002:2017+AC:2019 named in the References from REFERENCES.md; confirm this is the edition the Havtil guidance refers to [CHECK]. Havtil Facilities Regulations guidance: record the version or date consulted [CHECK].
- ASME BTH-1-2023: the old gloss "without regular revision" on stabilised maintenance was removed (only "remains in effect" is [V]).

**Audit findings not applied, with reason**
- Gullo & Dixon "§5.7" read as this chapter's §5.7: kept "§" for consistency with Ch. 2's citation form for Gullo & Dixon. Book-wide convention for source section locators to be set by the Editor.
- HSG221 "para." form: applied. Stylecheck now flags "para. 231)" etc. as "numeral starts sentence"; these are false positives (abbreviation full stop).

## CQA round 1 fixes (2026-12-07, qa/ch05-report.md)

- B1: p016 now has "Through HFE intervention", "estimated to be in excess of $200,000", and "this and other changes".
- B2 + M1: the boom-lift case in p018 is now one back-reference sentence, "is told in Chapter 6", and its Trap is cut.
- B3: p055 now names the "construction engineering manager", the note locator is now Ch. 5, n. 21, and the wording follows the note: "usually hired", "in reality has become". The Trap and the Takeaway are aligned with it.
- B4: Barker §12.6 is now a must-allow load, with no "typical".
- B5: Sutton's condition is restored: "only when working inside the guardrail system".
- M1: the Sutton hoist-area point now reads "as cited in Chapter 3".
- M2: §5.7 now has its product context, packaging, handling and storage. §10.2.2 now has its stability context.
- M3: the SWL basis is held for EIC and the author.
- M4: p031, p038 and p070 are split.
- M5: CAPEX and OPEX are defined at first use. HFE is defined.
- M6: notes :84 and :181 are struck through.
- S1 ("struck", not "swing") and S2 ("citing") are applied. S3 and S4 are left open.

## Restructure (2026-12-07)

Restructure under the author's title and three-part structure (MEMORY 2026-12-07), the SWL basis rule, the Editor's owner lists and the author's ladder rule. Draft before the restructure: `/tmp/claude-1000/s/651561425372/scratchpad/ch05-draft-before-restructure.md` (scratch copy; git holds the committed version).

### New outline

- 5 Lifting Devices, Scaffolding and Other Aids (p001; title changed)
- 5.1 Where We End Up (Table 5.1 extended with a Part B row and a Part C bundle-extractor row)
- 5.2 The Rule
- 5.3 Why Bother: 5.3.1 A Device That Creates New Work (A) · 5.3.2 Access Left Out or Cut (B) · 5.3.3 Reach Left to Improvisation (C, new)
- 5.4 How We Get There
  - 5.4.1 Part A: Lifting Devices — 5.4.1.1 Step 1 Identify the Device Types · 5.4.1.2 Step 2 Define What Each Device Needs from the Design · 5.4.1.3 Step 3 Rate, Mark and Test (SWL basis + load testing, new) · 5.4.1.4 Step 4 Set the Inspection Regime · 5.4.1.5 Step 5 Decide Permanent or Portable
  - 5.4.2 Part B: Scaffolding — 5.4.2.1 Permanent or Temporary Access · 5.4.2.2 Working at Height · 5.4.2.3 Scaffolding in the Work (new) · 5.4.2.4 What the Design Gives Scaffolding ([ASK] slots)
  - 5.4.3 Part C: Other Aids — 5.4.3.1 MEWPs and Boom Lifts · 5.4.3.2 Ladders and Rope Access · 5.4.3.3 Lifting Aids · 5.4.3.4 Tube Bundle Extractors
  - 5.4.4 Interfaces (all three parts)
- 5.5 On Site (LP-201, LP-203, E-205 extractor) · 5.6 Traps · 5.7 Back to the Drawing Board · 5.8 Checklist (5A, 5B, 5C) · 5.9 Takeaways · References

Numbering choice: parts are level-3 headings (5.4.1–5.4.3) so they have equal rank; steps and topics are level 4 (5.4.1.1 …), as Gullo & Dixon use four levels. Internal cross-references updated (§5.4.6 → §5.4.2; §5.4.7 → §5.4.4; "Step 3/§5.4.3" references now §5.4.1.3; pulling points → §5.4.3.4).

### IDs

- No ID deleted. All p001–p079 kept with their paragraphs.
- Moved: p028 and its footnote p029 (below-the-hook devices) from Step 1 to §5.4.3.3; p038 (pull holes) and p078 (stuck bundle, rewritten in full per owner list) from Step 2 to §5.4.3.4; p052 (heading) now "5.4.2 Part B: Scaffolding"; p058 now "5.4.4 Interfaces"; p021/p030/p039/p044/p048 headings renumbered 5.4.1.1–5.4.1.5.
- Footnotes relabelled in order of appearance (text unchanged): p041 [^3]→[^2], p043 [^4]→[^3], p057 [^5]→[^4], p029 [^2]→[^5]. p043 now names the HSE page by its settled title "Thorough examinations and inspections of lifting equipment".
- New IDs p080–p128 assigned by desk.py.

### SWL basis (author's rule, Ch. 5 owns it)

Stated in §5.4.1.3 "The SWL basis". Table 5.1: LP-201 "covers the heaviest part served (rotor, 700 kg) plus hoist and rigging; 1 t selected" (consistent with Ch. 6 p114); LP-203 "covers the valve with actuator (180 kg) plus hoist and rigging; value selected by the project" (no value invented). On Site p065 rewritten accordingly. No margin or percentage given; p032 now says a project may set a margin over the SWL basis. Trap, checklist line and takeaway added. Claude's sentences in the rule paragraph, to confirm: "the lifting point carries everything that hangs below it, not only the part"; "A lifting point rated for the part alone is therefore underrated by the weight of its own equipment."

### Load testing (cards/load-test.md)

Used in text: LOLER reg. 2(1) (testing where appropriate); L113 para. 310 (quote) and 311 (overload tests can damage some designs); HSE thorough-examination page (quote); OSHA 29 CFR 1910.179(k)(2); 29 CFR 1926.251(a)(4); 29 CFR 1910.184(b) (proof test definition, quote); ILO C152 Art. 22. **The 125% values of the two OSHA rules are deliberately not stated** (the Editor's rule on client-typical values; the text says "limits the test loads" and "to a stated percentage"). Not used: DNV-ST-0378 Table 14-2 ([S], not seen) [CHECK]; the card's literature items SU17-06-006 (SIS proof tests) and SL12-03-104 (hydrostatic tests) are not about lifting equipment. ILO C152: card says check the wording on NORMLEX before citing [CHECK]; the text paraphrases only. L113 ISBN (6586 0 vs 6588 0) [CHECK].

### Editor's owner list (Ch. 5 tells these in full; other chapters back-reference)

1. Stewart & Lewis 2012, Ch. 3, crane-supported portable bundle extractor: §5.4.3.4 "Shop and portable extractors" and "On the plant" (stewart…/ch03:2284–2300).
2. Stewart & Lewis, stuck-bundle sequence: §5.4.3.4, p078 + new paragraph — eyebolts, tube ID cutter, welded pulling eyes and jacking lugs (threads "often" strip), lugs and jacking bolts fail, fouled bundles extremely difficult if not impossible to remove by normal methods (heavier equipment "may" have to be brought in, ch03:2288–2290), shell and body flange cut with chains around the shell, extractor station, pulled "ever so slowly" "using many tons of force", choker-cable quote, sledgehammers (ch03:2306–2310, 2318–2336, 2385–2404). The pointer "also treated in Chapters 7 and 8" is dropped.
3. McLeod 2015, Ch. 6, davit striking the light fixture: p014 (mcleod…/ch06:172); "on an offshore platform" added from the figure caption.
4. Barker 2017, §12.6, bundle removal load at half the bundle weight: p077 (barker…/ch12:305).
5. Sutton 2017, Ch. 2, ladders "should not be attached to removable items … or interfere with the removal of any item": p036 (sutton…/ch02:1122), quote verified verbatim.

### Ladder rule (author)

Stated as the author's rule in §5.4.3.2 "Ladders and carried parts": a ladder is acceptable for bolting access and for isolation, where no equipment part is carried, and not acceptable when parts are carried up or down. Support: ISO 14122-4:2016, cl. 4.2.3 h cited without quotation, `[CHECK: clause wording]` (its wording is only in citations/brief-proposals/ch05.md, not in a settled register; full title of ISO 14122-4 in References [CHECK]); Barker §3.7 access table, register BA17-03-043 (barker…/ch03:670–690), "typical practice" kept. Blinds settled by the author (2026-12-07): "the manual handling limit is 20-25Kg. for isolation as well. if blinds are heavier, ladder is not acceptable". Stated in §5.4.3.2 "Isolation from a ladder": isolation from a ladder only where every blind, spade or part handled is within weight band W1 (up to 25 kg, one person; Table 2.1, §2.4.2); heavier blinds need a platform or another aid; site legal limits govern where lower (Ch. 2 §2.4.2). Checklist 5C line added. The former [ASK] on spades and blinds is closed. Trap, checklist line and takeaway added.

### New [ASK] slots (31 in the draft)

Table 5.1 scaffolding row; Table 5.1 extractor SWL/ratings; Table 5.1 extractor examination regime; which aids enter the schedule and with which columns; a rule covering B and C; main anecdote; load tests at installation (when, test load, witness, record); output of Part B; what the design gives scaffolding (footing, load on decks or grade, erection space, tie points, material laydown); criteria for permanent access over scaffolding; scaffolding in the MH study and shutdown handling procedure; whether a scaffold may carry a lifting load; boom lift definition; criteria for MEWP or boom lift over scaffolding and permanent access; what the design gives a MEWP; ladder rule for portable ladders; rope access (use, anchor points, rescue space, handling study); H-beams; special and custom-made cages; movement tools; multi-leg chains and rigging depth; extractor types and supplier; what the design gives an extractor; extractor inspection and certification; extractor anecdote; discipline ownership for scaffolding, MEWP and rope access provisions; illustrative scaffolding and other-aid entries for §5.5; confirm the §5.7 scaffolding demands list; author's traps for B and C; checklist lines for scaffolding; checklist lines for rope access, cages and movement tools.

### New citations (source locator)

- McLeod 2015, Ch. 6, Fig. 6.6, operators on pipes, quote "should really have obtained either a mobile platform or some steps" (MC15-06-021; mcleod…/ch06:232–236). Context named: operators, not maintenance.
- Stewart & Lewis 2012, Ch. 3 (SL12-03-110/-111/-112/-113/-114/-120): stewart…/ch03:2284–2310, 2385–2404; quotes verbatim.
- Barker 2017, §12.10, "Allowances must be made on each platform level for maintenance and equipment removal such as tube bundle extraction" (barker…/ch12:347). Ch. 5 owns §12.10.
- Barker 2017, §3.7 access table (BA17-03-043; barker…/ch03:670–690).
- Sutton 2017, Ch. 2: ramps/stairs/ladders quote (SU17-02-085; sutton…/ch02:980); ladders not work platforms, "a work platform should be provided so that workers can safely use both hands" (SU17-02-092; ch02:1066–1072); lifting beams location quote (SU17-02-019; ch02:216).
- Sutton 2017, Ch. 7, cargo baskets, Table 7.5 (SU17-07-018; ch07:569–577). Context named: offshore supply-boat transfers.
- Sutton 2017, Ch. 8, wires, chains and slings (SU17-08-028; ch08:406–418); scaffolding dismantled once no longer needed (SU17-08-004; ch08:81).
- Sutton 2017, Ch. 9, close-out, scaffolding dismantled (SU17-09-027; ch09:357).
- Sutton 2017, Ch. 10, general work permits, scaffolding near in-service equipment (SU17-10-010; ch10:328–336).
- Sutton 2017, Ch. 13, watcher quote near power lines (SU17-13-016; ch13:326).
- Sutton 2017, Ch. 16, nonoperational valves: mobile platforms, lift cages or scaffolding, not portable ladders (SU17-16-022; ch16:280).
- Not in references/ (from settled cards, cited as settled): HSG221 para. 78 (cards/safe-working-load.md) and para. 29 (cards/loose-gear.md); L113 paras 29, 310, 311 (cards/lifting-beam.md, cards/load-test.md); HSE thorough-examination page (cards/load-test.md, thorough-examination.md); HSE MEWP page (cards/mewp.md); LOLER regs 2(1), 5, 9(3) (cards/load-test.md, mewp.md, thorough-examination.md); OSHA 1910.179(k)(2), 1910.184(b), 1926.251(a)(4); ILO C152 Art. 22 (cards/load-test.md); BS EN 280-1:2022, BS 8460:2025 (cards/mewp.md); Work at Height Regulations 2005 reg. 2(1), BS EN 12811-1:2003 (cards/scaffolding.md); BS EN 13155:2020+A1:2025 (cards/lifting-beam.md); Havtil guidance to Facilities Regs §13, work sites serviceable without temporary equipment such as scaffolding or ladders (research.md [V], Ch. 1 research.md:16; cards/scaffolding.md) — exact English wording of the guidance [CHECK]; the text paraphrases and does not quote.

### Claude's proposals now in the text (confirm or replace)

- p003/p005: "so that every aid that maintenance relies on … is in one list"; Table 5.1 device type column carries the part letter.
- Table 5.1 extractor row: "Powered"; "E-205 extractor" as tag; "pulling points on the tube sheet specified to the vendor" (from Stewart & Lewis component detail).
- §5.3.3 last sentence (why Part C treats reach as design).
- §5.4.3 definition of "other aids".
- §5.4.3.1: "The interval belongs in the schedule"; "conditions that the design can give or deny".
- §5.4.3.3: lifting aids "are portable gear … kept and examined in the maintenance store, as the beam clamp is"; "made for one task or one item".
- §5.4.4 new paragraph and §5.7 new paragraph (other aids' demands; "recorded in the schedule and checked at the model reviews").
- §5.5 extractor paragraph; Checklists 5B and 5C lines; takeaways 4, 5, 8, 9.
- p065: "the project selects an SWL of 1 t" (Ch. 6 value, illustrative).
- p012 now "There is one for each part"; boom-lift case remains a back-reference to Ch. 6 (owner).

### Ch. 8 back-reference proposal (Ch. 8 not edited)

Ch. 5 now owns bundle extractors and the Stewart & Lewis extractor and stuck-bundle cases, and Barker §12.10 and §12.6. In `chapters/ch08-item-types/draft.md` (§8.6.3):
- line ~454 "Stuck bundles." (Stewart & Lewis fouled bundles): replace by a back-reference, "the stuck-bundle sequence is told in Chapter 5 (§5.4.3.4)".
- line ~466 "Bundle extractors." (portable extractor quote, crane support, operator at a distance) and line ~469 (shop extractor, higher-tonnage equipment, B4): replace by one sentence pointing to §5.4.3.4, keeping only what the exchanger sheet needs (B4 with a crane).
- line ~472 "Pulling loads on the structure." (Barker §12.6 half bundle weight; Stewart & Lewis slow pull): "as cited in Chapter 5 (§5.4.1.2, §5.4.3.4)"; footnote [^3] can stay if it carries Ch. 8 content.
- line ~478 Barker §12.10 platform allowance quote: back-reference to Chapter 5 (§5.4.3.4).
- line ~442 pull space as a volume stays in Ch. 8 (Ch. 5 points to it).
Ch. 7 should likewise point to §5.4.3.4 for the stuck-bundle sequence; Ch. 2 p134 and Ch. 4 extractor lines can point to §5.4.3.4.

## CQA restructure round fixes (2026-12-07)

Reply to qa/ch05-report.md, "RESTRUCTURE unit" (20:34). Scanner (copycheck.py) after the fixes: hits only in the References block (p076, book titles). Paragraphs over 130 words split (new IDs p130–p132); p129 is new (B1).

- **B1** (Barker §3.7 blinds row vs W1). Author decided (via EIC): keep the rule and name the difference. p124 now says a ladder serves bolting access and isolation is the one stated exception (W1). New p129 after p125: Barker's table is stricter, quoted as table entries ("Yes" under "Platform or Grade", "No" under "Fixed Ladder" for blinds and figure-8s, no weight limit) (Barker 2017, §3.7; barker ch03 table, l. 670–676); the book allows blinds and spades within W1 to be fitted and removed from a ladder for isolation; `[ASK: author, why light blinds are acceptable from a ladder]` left open, no reason supplied. Blinds removed from the Barker list in p124 (now in p129).
- **B2** copying. p016: HFE redesign reworded ("worked on from the top of the riser arm, at waist height … no longer needed") (McLeod ch05:208). p055: n. 21 rewritten as a paraphrase ("rented and charged by the time it stands"; "reflect on how much scaffolding put up as 'temporary' … has stayed in place as the permanent way to reach work sites, at a lasting cost to OPEX") (McLeod ch05:445). Trap and Takeaway repeats reworded to match ("warns of scaffolding put up as 'temporary' that has stayed on as permanent access"). p110: "in which equipment and supplies are moved between supply vessels and platforms"; also corrected to "reproduces the table of contents" (Sutton ch07:571). p078: whole paragraph rewritten (see B4) (Stewart & Lewis ch03:2304–2334).
- **B3** hedges. p077 "advises … should not be rated lower" (HSG221 para. 231); p040 "should be designed" (para. 243); p042 "states … should be clearly marked … should be identified" (para. 244); p035 "states that mechanical end stops should be fitted" (para. 250); p032 Franck now "lists strengthened support structures … among the factors that make added margin advantageous" (Gullo & Dixon ch04:190).
- **B4** inferences. p056 "on a US basis" removed. Fn 4 now only "Sutton gives 5000 lb or 2250 kg per person attached. These are the source's values, not a rule of this book." p078/p127: recast as the source's procedure ("set out a sequence of methods"; "illustrate it with photographs of at least two exchangers"; "the last resort they give"; "In the case they show"); "The account is a single example" removed (ch03:2304–2404, Figs 3.78–3.85, "yet another exchanger" l. 2362). Trap "Threaded pulling points" aligned ("in the stuck bundle they show"). p014: "one of three examples (Figs 6.1–6.3) of workplace layouts that invite unsafe behaviour" (McLeod ch06:156–174).
- **B5** p054 now quotes the [V] record: "Work sites should be serviceable without scaffolding or ladders" (Havtil n.d., guidance to §13) with `[CHECK: English wording on havtil.no]` (cards/scaffolding.md:239). p101 BS EN 280-1 quote ends before "(MEWP, see 3.1)", rest outside the quote; BS EN 280-1 and BS 8460 attributed to "BSI's summary", locator "publisher's summary" (cards/mewp.md:148, 153). p053 (now p130) BS EN 12811-1 and p028 BS EN 13155 likewise attributed to BSI's summary (cards/scaffolding.md:268; cards/lifting-beam.md:156).
- **M1** p124, Trap "Parts carried on a ladder", Checklist 5C and Takeaway now say the same: ladders serve bolting access; no equipment parts carried; isolation is the stated exception, only where every blind, spade or part is within W1 (up to 25 kg) (MEMORY ladder rule, 2026-12-07).
- **M2** p109: Sutton quote replaced by "As cited in Chapter 3, Sutton includes lifting beams among the provisions to be located so as to limit lifting and swing load damage (Sutton 2017, Ch. 2)" (owner Ch. 3, ch03:155).
- **M3** p121 cut to "The other aids send their demands to the same disciplines, as listed in §5.4.4." plus the schedule/model-review sentence; p117 keeps the content.
- **M4** ASME B30.20 now B30.20-2025 in Table 5.2 (p024), p028 and a full References entry; removed from the "Standards cited" line (cards/lifting-beam.md:162). p128 ILO C152 Art. 22: `[CHECK: Art. 22 wording on NORMLEX]` added (cards/load-test.md:138).
- **M5** (EIC, consistency with Ch. 7 and Ch. 9): padeye tags renamed LP-201 → PE-201A and LP-203 → PE-203 throughout (Table 5.1 p007, On Site p063–p065). No other occurrences.
- **S1** p049: "As cited in Chapter 2 (§2.4.5), HSG221 prefers permanently installed lifting points to portable ones such as beam clamps (HSE 2007, para. 249)"; device-level point kept.
- **S2** "a very common aid to maintenance and an extension of it" kept only in p053; removed from p003 and the Takeaway (header now "Scaffolding costs money for as long as it stands", supported by McLeod n. 21 — confirm). "three main parts of equal rank" kept in p003; p020 now "three parts".
- **S3** ISO 14122-4 cl. 4.2.3 h `[CHECK]` kept.
- "expert" as a job title: none in Ch. 5 (checked).
- Stylecheck: only false positives (paragraph and clause numbers read as sentence-initial numerals; "in fact", "six", "tons" inside quotes; mixed spelling from quotes and proper names) plus the open [ASK]/[CHECK] markers.
- **Dhillon "Instability" bullet (EIC third list, owned by Ch. 5; Ch. 3 and Ch. 4 p047 say "told in Chapter 5").** Added as new p133 ("Stability and marking"), split from p037 so both stay under 130 words (p037 63, p133 ~113). Paraphrase: instability a proven cause of accidents; design for maximum stability, in particular equipment moved up a slope (cargo ramp) or lifted by cranes for shipping. Short verbatim quote with the source's hedge: "it is advisable to mark the equipment's center of gravity and jacking points" (Dhillon 1999, Ch. 7; references/dhillon-1999-engineering-maintainability/ch07-safety-considerations.md:74). Reference marker: the bullet carries none. The preceding mechanical-hazards paragraph ends with [6] (AMCP-706-134, 1972) and the next-but-one bullet has [6, 7], so AMCP attribution is not stated for this bullet and is not given in the text [CHECK in the print edition]. Dixon's two CoG sentences and the pulling-points pointer moved with it into p133. Scanner clean for p133.

## Research unit A (2026-12-07): tube bundle extractors → §5.4.3.4

Source: research.md, "Tube bundle extractors and bundle transport (settled 2026-12-07)". Extends the Stewart & Lewis extractor and stuck-bundle text (p113, p114, p078, p127, p132); nothing duplicated.

- **New:** p161 types of extractor; p162 pull space and hook load; p163 wheeled extractors; p164 pulling loads on the exchanger; p165 pull force vs exchanger design load; p166 stored energy (2005 refinery case); p167 bundle laydown and transport; p168 air-cooler bundles.
- **Changed:** p038 (API 660 4.11.3 pulling points added); p116 (new [ASK] on pull-limit basis); p119 On Site (hook load = extractor + bundle + rigging; pull space set by extractor length); p007 Table 5.1 E-205 row (same two provisions); p068 Trap "A hook load without the extractor"; p067 intro (hook-load trap named); p123 Checklist 5C (two bundle lines rewritten, isolation line added); p074 Takeaway 8 support sentence.
- **Citations:** MAUS Italia n.d.-a Mef Express HT (types, step 6 set-down, 7,710–13,420 mm vs 6,500–11,300 mm, 125 t + 21,000 kg, 1722/65 at 22 t with 400 kN) §1–2 [V]; MAUS n.d.-b Mef Mobil (outriggers, width, min. height) [V]; MAUS n.d.-c BundleTutor ("release the extractor", baffle grip) §3 [V]; Peinemann n.d.-a ABE §1 [V]; Peinemann n.d.-b straddle carrier §3 [V]; Calder 2015 BundlePro (40 t min / 25 t max height; Idrojet same line, note A) §1 [V]; Qingwei 2026 vendor checklist (ground quote; "Mark the danger zone…") §2, §4 [V, vendor]; API 660 2001 4.3.1, 3.1.1 h, 4.11.3 §2 [V] with `[CHECK: API 660 edition; 2001 superseded]`; TEMA 2020 Inquiry 313 §2 [V]; API 661 2002 7.3.1.5, 7.3.6.1 §2 [V] with `[CHECK: API 661 edition; 2002 superseded]`; Basco n.d. (isolation quote; laydown quote) §2–4 [V]; Cesarini 2005 (re-hosted slides) §4 [V, re-host].
- **Hook load rule** (Editor point 5): stated as a rule, "the extractor plus the bundle plus the rigging", supported by MAUS (extractor stays on the hook) [V]; the 146 t arithmetic is the catalogue's two values added. The check at two radii is "a project may" (research [B]).
- **[B] items carried as "a project may" or [CHECK]:** check at exchanger and set-down radius (p162); record bundle elevation (p163); pull limit from exchanger, not machine (p165, `[CHECK: research inference; no source states the rule]`); laydown supports at baffle pitch, drip tray, covers (p167). The 324 kN figure in p165 is Claude's arithmetic (22 t × 9.81 × 1.5).
- **Claude's sentences to confirm:** p161 last sentence ("The type decides what the extractor needs from the design…"); p164 last sentence (Barker's half-weight allowance vs API 660's 150 % as different figures for different elements).
- **[ASK]:** new in p116: pull-limit basis. Existing p116 ASKs kept.
- **Not used:** skid bars, sealing strips, collar bolts (API 660 4.6.x; Ch. 8 exchanger detail); BSEE and IChemE analogues; vendor "up to 20 %" fouling claim (unsourced, per research); the Baiyun guide.
- **Reference titles to check:** Basco guide title (taken from the file name "Installation Guide Shell and Tube R9"); Cesarini first name and proceedings reference (research open check 9); API 660/661 titles of those editions.

## Research unit B (2026-12-07): ladders, rope access, lifting aids → §5.4.3.2, §5.4.3.3

Source: research.md, "Part C sources: other aids and lifting accessories (settled 2026-12-07)".

- **Changed:** p124 — ISO 14122-4 cl. 4.2.3 h removed as support (Editor point 1; it covers only the choice of fall protection). Rule now stated as "the author's, from practice", supported by HSE ladder guidance in its own words: "Only carry light materials and tools", "Avoid holding items when climbing" (HSE n.d.-c) [V]. ISO 14122-4 removed from References (no longer cited). Barker p129 departure paragraph and its [ASK] unchanged. p106 (rope access [ASK] reworded); p109 (see Terminology unit); p111 (multi-leg [ASK] reworded).
- **New:** p152 fixed ladders in the layout; p153 rope access; p154 what the design gives rope access; p155 lifting beams and spreaders in the design; p156 BTH-1 categories and storage; p157 multi-leg slings; p158 what the design gives a multi-leg lift; p159 offshore containers and cargo baskets; p160 baskets for people.
- **Citations:** HSE n.d.-c ladders [V]; OSHA 29 CFR 1910.23(b)(4), (d)(13) and 1910.28(b)(9)(i)(B) [V] (US values, stated as the regulation's, not the book's); HSE n.d.-f "Assessing all work at height" [V]; WAHR 2005 Sch. 5 Pt 1 para 3, Pt 3 para 1(a) [V]; ISO 22846-1/-2 [V]; BS 7985:2013 publisher's summary [V]; IRATA 2024 Annex R [V]; BS 8681:2024 publisher's summary [V]; LEEA COPSULE Ed. 10 §21.5.2, 21.5.3, 21.6, 21.8.2, 1.A5.4.3.2, 14.5.2 [V]; ASME BTH-1-2023 contents [V ToC] with `[CHECK: BTH-1 definitions and values not read]`; BS EN 818-4 publisher's summary [V]; BS EN 12079-1 withdrawn 2018 [V]; BS EN ISO 10855-1:2024 [V]; DNV-ST-E271 [V]; BS EN 14502-1:2010 [V]; HSE n.d.-g lifting people [V]; 29 CFR 1926.1431(a), (d)(1) [V].
- **Editor point 3 (LEEA qualifier):** p157 opens with it; p158, Trap and Checklist 5C carry "not rated on 4 legs". No other Ch. 5 text implies all legs share the load (Table 5.1 and p064 "two-point rigging" do not).
- **Editor point 4:** p159 names BS EN 12079-1 as withdrawn and states the 25 000 kg of BS EN ISO 10855-1 as a scope ceiling, not a laydown design load. Not claimed that 10855-1 covers cargo baskets (research: not found).
- **[B] items carried as "a project may":** regime choice for fixed ladders (p152); anchor ratings on drawings (p154); BTH-1 category in the specification, storage near point of use (p156); 2- or 3-leg design basis (p158, in the Mechanical Handling Philosophy); laydown zones rated for containers (p159). NORSOK S-002 excerpt clauses not cited (Editor point 6; [S]).
- **Claude's sentence to confirm:** p158 "A wider spread of the lifting points needs more height for the same leg angle" (geometry).
- **[ASK]:** p106 rope access use, limited to inspection and light work, handling study; p111 multi-leg depth. Rope access "not a handling method" (research [B]) moved into the p106 [ASK], not stated.
- **Reference titles to check:** BS 1139-6, BS 7985, BS 8681, BS EN 818-4, BS EN 1004-1, BS EN 14502-1, BS EN ISO 10855-1, ISO 22846-1/-2 titles were written from the research descriptions and memory of the catalogue; check each against the BSI/ISO page. IRATA ICOP full edition not confirmed (research open check 6).

## Research unit C (2026-12-07): blind weights and the ladder limit → §5.4.3.2

Source: research.md, "Blind (line blank) weights and the ladder limit (settled 2026-12-07)".

- **New:** p150 blind weights; p151 blinds in the isolation guidance. Placed after p125 and before the Barker departure p129.
- **Changed:** p125 W1 wording (see Terminology unit); Checklist 5C line "Blind weights taken from the vendor drawing or the line blank data sheet".
- **Citations:** ASME B16.48-2005, dimensions only, no weights (Basis) [V] with `[CHECK: B16.48 edition; 2005 read, later edition current]`; HSE 2006 HSG253 para. 122 (quote) and para. 41 (paraphrase, hedge "should" kept) [V]; HSE 2020 INDG143 rev4 ("do not set specific weight limits"; "easily grasped with both hands"; "a stable body position") [V].
- **Editor point 2:** "about"; vendor drawing / line blank data sheet governs; raised face, thickness tolerance and handle can push a borderline blind over the limit; no NPS-by-class table and no indicative sentence. The Editor's "over 20 kg" is written "over it" (the limit), to avoid a third variant of the W1 wording while the term ruling was pending; the rule itself now reads "below 25 kg".
- **[ASK]:** `[ASK: author to confirm that the full spectacle blind governs before a size table is given]` (p150).
- **[CHECK]:** p151 last sentence, "A blind worked from a ladder meets neither assumption fully" — `[CHECK: inference from INDG143; L23 guideline values not read]`.
- HSG253 para. 41 uses "lifting beams" for a fixed provision; paraphrased without the term ("provision should be made for attaching portable lifting appliances, or access for cranes") so that "lifting beam" keeps its one meaning.

## Research unit D (2026-12-07): MEWPs and their limitations → §5.4.3.1

Source: research.md, "Mobile working platforms (MEWPs) and their limitations (settled 2026-12-07)", and the author's later ruling "Access for frequent work" (MEMORY).

- **New:** p138 the rule for MEWPs (author's rule; refers to the access hierarchy p136); p139 [ASK]; p140 basket load; p141 MEWP in the lifting matrix (access aid only); p142 height and outreach; p143 ground and deck bearing; p144 wind; p145 hazardous areas; p146 congestion and entrapment; p147 route, set-up space and rescue; p148 offshore; p149 towers and scissor lifts.
- **Changed:** p131 (hired MEWP: evidence of last thorough examination, INDG401); p103 ASK list (rewritten, see below); p117 interfaces (rated ground, route, area classification); Traps p068 (MEWP as handling method; standard MEWP in a zoned area; control shrouds); Checklist 5C p123 (5 MEWP lines); Takeaway "Other aids" (MEWP an access aid only).
- **Editor point 7 wording carried:** WAHR reg 6 / INDG401 Fig. 1 put permanent access above all three; scaffold, tower and MEWP equal below it; no regulation ranks scaffold above a MEWP (p137, p138). IPAF 80 % "in specific configurations" (p143, quoted). FOD 3-2014 "Covers/shrouds on machine controls do not protect against entrapment" (p146, quoted; Trap paraphrases it). EN 280-1:2022 exclusion of explosive atmospheres (p145). Pyroban: "Category 3G explosion protection is typically required" for Zone 2, "typically" attributed to Pyroban by quotation; silence on Zone 1 stated. "A MEWP is therefore an access aid only, never a handling method for equipment parts" (p140, p141).
- **Citations:** WAHR 2005 reg. 6 and HSE n.d.-d INDG401 Fig. 1 (D-12) [V]; Niftylift n.d.-a/-b, manufacturer states 250 kg "lifts two people and their tools", 227 kg, 18.8 m / 13 m (§1–2) [V]; OSHA n.d. aerial lifts fact sheet ("Do not use the aerial lift as a crane"; "Do not exceed vertical or horizontal reach limits") [V]; IPAF 2022 TE-1095 §6.8, §6.10, netting [V]; IPAF 2025 TE-2003 §6.10 [V]; IPAF 2020 TE-1092 wind quote, scissor example [V]; BS EN 280-1:2022 Annex B heading [V] with `[CHECK: EN 280-1:2022 clause text; only the Annex B heading was seen]` (D-05); HSE n.d.-b MEWP page (maximum safe wind speed; rescue plan) [V]; Pyroban n.d. [V, manufacturer states] (D-08); HSE n.d.-e FOD 6-2010, FOD 3-2014 [V] (D-09); HSE 2022 RR1180 [V]; 29 CFR 1926.453 [V]; PASMA n.d.-a (EN 1004-1 heights) [V]; PASMA n.d.-b 7.6 m/s [V] with `[CHECK: against the current PASMA Code of Practice]` (open check 7); INDG401 hired MEWP examination evidence [V].
- **"The design provides…" used only where the research's design list supports it** (set-up position checked against a named machine class; paved areas rated for wheel/outrigger load, no covers; area classification overlay and route per zoned set-up point; clear space above and beside; route sized for a machine class, footprint clear of escape routes and laydown zone, rescue space). **[B] items as "a project may" or [CHECK]:** weather downtime and fixed access at exposed points (p144); offshore deck rating, space, motion (p148, motion sentence `[CHECK: no source; research inference]`).
- **Not used:** IPAF "restricted drop zone" around the MEWP — "drop zone" is under the author's term ruling, so the footprint sentence (p147) says "keeps escape routes clear, stays apart from the laydown zone" without the term; IPAF wind 50 % at 20 m ([S]); Zone 1 conversion ([S]); Airo scissor ([S]); the 5.3 t per wheel arithmetic ([B]).
- **[ASK]:** p139 confirm the belt-check reading under the once-a-year rule; p103: boom lift definition / cherry picker; hot-work permit route for non-Ex MEWPs in Zone 2 (or Zone 1); what the design gives a MEWP beyond the provisions above; `[ASK: anecdote …]`; p148 offshore practice. The research question "what counts as very frequent" is answered by the author's "Access for frequent work" ruling (more often than once a year) and is not asked again.
- **Removed from p103:** the [ASK] on criteria for a MEWP over scaffolding and permanent access (answered by the author's rule and the access hierarchy).
- **Claude's sentences to confirm:** p140 "A rating stated as two people and their tools leaves no allowance for an equipment part"; p141 "A valve actuator or a motor … is lifted by a davit, a monorail, a structural beam with lifting points or a crane, as the matrix selects, and not in the basket".

## Terminology unit (2026-12-07)

Author's rulings relayed by the coordinator (MEMORY, Terminology and decision log 2026-12-07).

- **(1) W1 = "below 25 kg".** Changed: p125 ("weight band W1: below 25 kg, handled by one person"), Trap p068 ("within W1 (below 25 kg)"), Checklist 5C p123 ("within weight band W1 (below 25 kg, one person)"). No other occurrence in Ch. 5 ("up to 25 kg" and "20–25 kg" now absent; checked by grep). New text in units B–D adds no kg figure for W1; p150 says "over the limit".
- **(4) "Lifting beam" = below-the-hook spreader only.** Grep of the chapter: Table 5.2 p024, p108, p028, p155, p156, Checklist 5C, p120 — all below-the-hook, unchanged. One structural or ambiguous use fixed: p109, Sutton's layout sentence ("Lifting beams, crane and fork-lift truck access, and laydown areas should be located…", Sutton 2017, Ch. 2) now paraphrased as "the provisions for lifting, crane access and laydown" — Sutton's sense of "lifting beams" in a layout context is likely structural `[CHECK: Sutton's sense; Ch. 3 owns the citation]`. HSG253 para. 41 (structural sense) paraphrased without the term (p151). New text uses "structural beam with lifting points" once (p141).
- **(3) 3.5–5 t, "monorail of that capacity or an overhead travelling crane".** Ch. 5 does not refer to the band; no change.
- **(5) Access for frequent work.** Ch. 5 owns the access hierarchy: new p136 "The access hierarchy" (more often than once a year → reach from the design, fixed platform or permanent access; scaffolding never erected at one place more often than once a year; mobile scaffold tower or boom MEWP a fallback, less safe than a fixed platform, only where the design cannot provide the reach or the need is found too late, typically at the 90% review; filter element removal as the author's example) and p137 (legal note: WAHR reg 6 / INDG401 rank permanent access first; scaffolding, towers and MEWPs equal; no regulation ranks scaffold above a MEWP; the hierarchy is the author's). Both at the head of §5.4.2.1. MEWP section p138 applies it and states the earlier MEWP preference as reconciled by Claude: scaffolding preferred to a MEWP, except work more often than once a year with no weight carried (air cooler belt checks), because scaffolding is not erected at one place more often than once a year — reading put to the author in p139 [ASK]. Checklist 5B new line; Checklist 5C first MEWP line; Takeaway "Work needed at one place more often than once a year gets its reach from the design" (merged with the former "Scaffolding costs money…" bullet to keep 10 bullets; McLeod's "temporary" scaffolding stays in Traps and p055).
- **(2) Permanent or portable in the matrix.** p049 now: "For frequent activities, fixed is always preferred when possible; otherwise the top-ranked method, permanent or portable, is selected (Chapter 2)."
- **A-frame and hoist trestle:** new p134 `[ASK: author's physical description of the A-frame]` and p135 `[ASK: author's physical description of the hoist trestle]`, after Table 5.2. No definition repeated.
- Load testing p088 unchanged (the competent person decides).

## Ladder scope, W1 basis, access rule unit (2026-12-07)

Author's rulings via the coordinator (MEMORY decision log: "Ladders, scope", "Manual handling limit source", "Access for frequent work", "Owner of the Mechanical Handling Philosophy"; "drop zone" ruling) and CQA/RES additions.

- **Ladders.** p126: the [ASK] ("does the rule cover portable ladders") is replaced by the author's answer and moved to the head of §5.4.3.2 as the scope paragraph: the ladder rules apply to fixed (marine) ladders, tolerated but poor access ("a useful wrong, very bad for access and generally unsafe", author); portable ladders usually forbidden in O&G plants, never a handling or access solution ("definitely not a solution for a handling device", author); emergency use out of scope; general ladder guidance cited only where it applies to a fixed ladder. "Fixed" added in p124 (heading and rule), p125, p129, p151, p117, Trap "Parts carried on a fixed ladder", Checklist 5C (4 lines), Takeaway. p124: HSE n.d.-c (ladders and stepladders) now "cited only for its advice on climbing, which holds for a fixed ladder too" (no endorsement of portable ladders). New Trap "A portable ladder planned as access"; new Checklist 5C line "No portable ladder planned as access or as a handling aid"; p067 trap intro now names "the two ladder traps". p084: McLeod's "mobile platform or some steps" kept as his quote; added "portable steps are not an access solution in this book (§5.4.3.2)". Trap "Reach left to the nearest pipe" reworded to "no platform was provided" (no longer implies steps were the fix). p102 Sutton (mobile platforms, not portable ladders) unchanged: consistent.
- **W1 basis.** p125 now refers to Chapter 2 (§2.4.2) for the basis, ISO 11228-1:2021, and its lower values for other groups. p151: INDG143 framed as "not the basis of W1 (Chapter 2, §2.4.2)"; its quotes kept as context. Checklist 5C isolation line: "basis in Chapter 2". No kg figure attributed to OHSAS 18001 or ISO 45001 anywhere in Ch. 5 (grep). "up to 25 kg": none.
- **Philosophy owner.** Ch. 5 never says who issues the Mechanical Handling Philosophy (p032, p049, p051, p158 only "record it in the Mechanical Handling Philosophy (§7.1)"); no change.
- **Access for frequent work.** p136 and p137 checked: consistent with the ruling; no text ranks scaffold above a MEWP as law (p137, p138 say so explicitly). p138 rewritten: the once-a-year rule governs (reach from the design; boom MEWP a fallback where the design cannot give reach or the need is found late, typically at 90%); O&G preference for scaffolding over a MEWP for temporary access kept as the author's practice; the belt-check example stated as "pending under this rule". p139 [ASK] kept and sharpened (options a/b/c). Not resolved.
- **Drop zone.** No occurrence in Ch. 5 (grep "drop zone", "drop area"); no change.
- **CQA/RES additions (coordinator).** (a) p133 attributes the Instability bullet to Dhillon only; no AMCP attribution or [CHECK] in the draft (the AMCP [CHECK] note in "CQA restructure round fixes" above is closed: not needed). (b) ISO 14122-4: absent from draft and References (grep). (c) WAHR reg 6 / INDG401: p137 ranks permanent access above scaffold, tower and MEWP, the three equal; p138 repeats that no regulation ranks scaffold above a MEWP. (d) NORSOK S-002: the only text use (p054, via McLeod, owned by §2.3.3) now carries `[CHECK: NORSOK S-002 against the current edition, S-002:2025+AC:2026]`; References line unchanged. (e) p150 keeps "about" and "the vendor drawing or the line blank data sheet governs"; no NPS table.
- **Lengths:** p124 129, p126 125, p138 130, p084 130 words (incl. heading and citations).

## CQA unit list (2026-12-07)

All IDs new or changed since CQA PASS (restructure round 2, draft.md 20:45:58). Sources as in the unit sections above; research.md sections named there.

| ID | Status | Unit | Source(s) |
|---|---|---|---|
| p007 | changed | A | MAUS n.d.-a (hook load, pull space) |
| p038 | changed | A | Stewart & Lewis 2012 Ch. 2; API 660 (2001) 4.11.3 [CHECK edition] |
| p049 | changed | Term | author ruling (fixed preferred for frequent work); HSG221 para. 249 |
| p054 | changed | this | NORSOK S-002 via McLeod; [CHECK] added |
| p067 | changed | A, this | — (trap intro) |
| p068 | changed | A, D, Term, this | OSHA n.d.; BS EN 280-1 summary; HSE FOD 3-2014; LEEA 1.A5.4.3.2; author ladder rulings; McLeod Ch. 6 |
| p074 | changed | A, D, Term, this | author rulings (access, ladders); chapter content |
| p084 | changed | this | McLeod 2015 Ch. 6; author ladder ruling |
| p103 | changed | D | [ASK]s only |
| p106 | changed | B | [ASK] only |
| p109 | changed | B, Term | Sutton 2017 Ch. 2, Ch. 8; HSG221 para. 29 |
| p111 | changed | B | [ASK] only |
| p116 | changed | A | [ASK] only |
| p117 | changed | D, this | IPAF; area classification (D); author ladder ruling |
| p119 | changed | A | MAUS n.d.-a; §2.5.2 |
| p122 | changed | Term | author ruling, access for frequent work |
| p123 | changed | A–D, Term, this | as the lines' paragraphs |
| p124 | changed | B, this | author ladder rulings; HSE n.d.-c; Barker 2017 §3.7 (ISO 14122-4 removed) |
| p125 | changed | C, Term, this | author W1 ruling; ISO 11228-1:2021 via Ch. 2 §2.4.2 |
| p126 | changed ([ASK] → text; moved to head of §5.4.3.2) | this | author, "Ladders, scope" ruling (quoted) |
| p129 | changed | this | Barker 2017 §3.7 ("fixed ladder") |
| p131 | changed | D | LOLER regs 5, 9(3); HSE n.d.-b; HSE n.d.-d |
| p134, p135 | new | Term | [ASK] only |
| p136 | new | Term | author ruling, access for frequent work |
| p137 | new | Term | WAHR 2005 reg. 6; HSE n.d.-d (INDG401) Fig. 1 |
| p138 | new, changed | D, Term, this | author rulings (MEWP; access for frequent work) |
| p139 | new, changed | D, this | [ASK] only |
| p140 | new | D | Niftylift n.d.-a/-b; OSHA n.d. |
| p141 | new | D | Chapter 2 (matrix); Claude's sentence to confirm |
| p142 | new | D | Niftylift n.d.-a; OSHA n.d. |
| p143 | new | D | IPAF 2022 §6.8; IPAF 2025 §6.10 |
| p144 | new | D | IPAF 2020, 2022; BS EN 280-1:2022 Annex B [CHECK]; HSE n.d.-b |
| p145 | new | D | BS EN 280-1:2022 summary; Pyroban n.d. |
| p146 | new | D | HSE n.d.-e (FOD 6-2010, 3-2014); HSE 2022 RR1180 |
| p147 | new | D | 29 CFR 1926.453; HSE n.d.-b; IPAF 2022 §6.10 |
| p148 | new | D | none found; [CHECK], [ASK] |
| p149 | new | D | PASMA n.d.-a, n.d.-b [CHECK]; IPAF 2020 |
| p150 | new | C | ASME B16.48-2005 [CHECK edition] |
| p151 | new, changed | C, this | HSE 2006 (HSG253) paras 41, 122; HSE 2020 (INDG143, mentioned only; basis Ch. 2) |
| p152 | new | B | 29 CFR 1910.23(b)(4), (d)(13); 1910.28(b)(9)(i)(B) |
| p153 | new | B | HSE n.d.-f; WAHR 2005 Sch. 5; ISO 22846-1/-2; BS 7985 summary |
| p154 | new | B | IRATA 2024 Annex R; BS 8681:2024 summary |
| p155 | new | B | LEEA COPSULE 21.5.2, 21.5.3, 21.6, 21.8.2 |
| p156 | new | B | ASME BTH-1-2023 contents [CHECK] |
| p157 | new | B | LEEA 1.A5.4.3.2, 14.5.2; BS EN 818-4 summary |
| p158 | new | B | LEEA 1.A5.4.3.1, 14.5.2; Claude's geometry sentence to confirm |
| p159 | new | B | BSI (BS EN 12079-1 withdrawn); BS EN ISO 10855-1:2024 summary; DNV-ST-E271 |
| p160 | new | B | BS EN 14502-1 summary; HSE n.d.-g; 29 CFR 1926.1431 |
| p161 | new | A | MAUS n.d.-a, n.d.-b; Peinemann n.d.-a |
| p162 | new | A | MAUS n.d.-a |
| p163 | new | A | Calder 2015; MAUS n.d.-b; Qingwei 2026 |
| p164 | new | A | API 660 (2001) 4.3.1, 3.1.1 h [CHECK]; TEMA 2020 Inq. 313; Barker §12.6 |
| p165 | new | A | MAUS n.d.-a; [CHECK] research inference |
| p166 | new | A | Cesarini 2005; Basco n.d.; Qingwei 2026 |
| p167 | new | A | Basco n.d.; MAUS n.d.-c; Peinemann n.d.-b |
| p168 | new | A | API 661 (2002) 7.3.1.5, 7.3.6.1 [CHECK] |

## Delta: cherry picker / tower ruling (2026-12-07)

Author ruling via EIC (MEMORY decision log, "Cherry picker vs mobile scaffold tower" and "'Frequent' … F1 only"; ruling box at the head of the MEWP section in research.md), CQA delta list (draft 21:02:57), and RES fact checks via EIC.

- **Removed:** p139 (the belt-check [ASK]; ID retired, not reused). p138 belt-check sentence removed. No "belt", "air cooler", "access aid" or bare "frequent" left in Ch. 5 (grep; "infrequently" in Sutton's paraphrase p126 only).
- **p138:** cherry picker stands at grade and extends from there; fallback under the access hierarchy (wording "more often than once a year" unchanged); new last sentence: a mobile scaffold tower serves different work and is never interchangeable with it. Air coolers out of reach of a cherry picker (author) not added to the text: the example is withdrawn, so no air cooler sentence is needed.
- **p140:** heading now "Basket load: people, tools and parts below 25 kg". Niftylift (250 kg, "lifts two people and their tools"; 227 kg) and OSHA "Do not use the aerial lift as a crane" kept as they stand. Author's rule stated as his: parts each below 25 kg (W1), handled manually from the cage; no equipment part lifted with the MEWP itself; the basket rating covers people, tools and parts together. OSHA is not said to allow parts. Removed: "A rating stated as two people and their tools leaves no allowance…" and "access aid only".
- **p141:** parts below 25 kg go from the cage, by hand; the line records that people, tools and parts carried at one time fit within the rated load of the basket; heavier parts (actuator, motor) keep their own method; "and not in the basket" removed; `[CHECK: author to confirm]` on the actuator/motor sentence (was "Claude's sentence to confirm" in notes).
- **p149:** tower half of the ruling added: not a cherry picker, never mixed; stands on grating (author's practice), cherry picker from grade; climbed by internal ladders, so hand tools only. "Compared here only briefly" removed. PASMA/BS EN 1004-1/scissor content unchanged.
- **p158:** `[CHECK: author to confirm]` after the geometry sentence (was "Claude's sentence to confirm" in notes).
- **p136:** "frequent work whose reach…" → "work needed more often than once a year, whose reach…".
- **p049:** "For frequent activities" → "For activities in frequency band F1 (more often than once a year)" (Ch. 2 Table 2.4).
- **Traps p068:** "A MEWP planned as a handling method" → "Parts above W1 planned in the basket"; new trap "A tower and a cherry picker treated as interchangeable".
- **Checklist 5C p123:** first MEWP line rewritten (cherry picker at grade; parts below 25 kg by hand within the basket rating; heavier parts own method); new line for the mobile scaffold tower (fallback; hand tools only; not interchangeable). The other MEWP lines (ground, envelope, zones, footprint, examination) are consistent and unchanged.
- **Takeaways p074:** "access aid only, never a handling method" replaced (cherry picker never lifts a part itself, carries only parts below 25 kg by hand within the basket rating; tower hand tools only; not interchangeable). Access bullet ("more often than once a year") unchanged.
- **"More often than once a year"** identical in p136, p138, Checklist 5B p122, Takeaways p074; p049 ties F1 to the same wording.
- **RES fact checks (via EIC):** (1) p137: Havtil Facilities Regulations §13 quoted, "There shall be a stairway or ramp where access between different levels is used daily", framed as Norwegian offshore regulation, not a general rule; `[CHECK: official English wording on havtil.no]` (quote taken from EIC's message; RES text not found in research.md or qa/source-tracking.md). Reference already in the list (Havtil n.d., §13 and §69). (2) ISO 14122-4 4.2.3 h): left out (preferred); not in draft or References; the ladder rule stays the author's. (3) NORSOK S-002:2025+AC:2026: no clause content in the draft; p054 keeps its `[CHECK]`. (4) p128: ILO C152 Art. 22(1) locator; Art. 23(1) added with the quote "at least once in every 12 months" (text from cards/loose-gear.md, RES settled, jus.uio.no copy); `[CHECK: Arts 22 and 23 wording on NORMLEX]`.
- **Lengths (words incl. markers):** p136 129, p137 133 (128 without the [CHECK]), p138 130, p140 129, p141 110, p149 130, p128 99.
- **Checks:** desk.py ids ch05 run; stylecheck: no new findings (only existing citation-numeral false positives and markers); copycheck: hits only in the reference list (p076), none in edited paragraphs.
- p137: trimmed "a national rule and not a general one" → "a national rule" for length (GhostWriter).

## CQA return fixes (21:08:49 version)

CQA report qa/ch05-report.md, section "Research unit (21:02:57) + cherry picker / tower delta". No new content mined; quotes checked against references/ and research.md only. IDs unchanged (167, unique).

- **B1 p054** Havtil §13 guidance: quote cut to the verbatim core given by CQA/RES [V, havtil.no]: "without the use of temporary equipment such as scaffolding, ladders, etc."; lead-in paraphrased; "(unofficial English translation)" added; [CHECK] closed. Note: research.md (ch01:16, cards/scaffolding.md:265) paraphrases this as "without temporary equipment such as scaffolding or ladders"; the coordinator's verbatim wording was used. Stylecheck flags "such as … etc." (inside the quote; left as is).
- **B2 p109** Sutton ch02:216: replaced by a genuine paraphrase ("placed where a lift or a swinging load cannot damage equipment, above all equipment that needs regular maintenance").
- **B3 p167** Basco: second clause paraphrased ("asks for protection of the faces where the gasket and the packing seat").
- **B4 p123** Checklist 5C pull-limit line: `[CHECK: research inference; no source states the rule]` carried into the line (the [ASK] at p116 stays open).
- **B5 p168** API 661 7.3.1.5 (full.md:2966–2968): "unless the purchaser specifies otherwise" restored; "without removing the platforms" now given for induced-draught bundles.
- **B6 p146** "no clear boom path → fixed access": now "a project may give the location fixed access" with `[CHECK: research inference; author to confirm]` (not in MEMORY as an author rule).
- **M1 p140 / p074 / p068 / p123**: p140 now "The MEWP is never used as a crane: nothing is slung from the boom or the basket", then the author's rule: parts below 25 kg each handled by hand from the cage within the basket rating. OSHA quoted only for "not as a crane". Takeaway (p074), tower trap (p068) and Checklist 5C (p123) aligned; "carry/lifts a part" wording removed.
- **M2 p149** "It is climbed" → "The tower is climbed".
- **M3 p138** "(see …)" → "(§5.4.3.1, Towers and scissor lifts)".
- **M4 p167** "release the extractor" now cited to MAUS Italia n.d.-a (Mef Express HT p. 21); lifters to n.d.-c, carriers to Peinemann n.d.-b.
- **M5 p161** Types cited from settled research [V] items (research.md:86–95): self-propelled and truck-mounted (MAUS Italia n.d.-b; Calder 2015), light crane-lifted frames and stationary extractors (Idrojet n.d.; MAUS Italia n.d.-d). References added: Idrojet (n.d.) *Pull and Push*; MAUS Italia (n.d.-d) *Mef Fixed NAVY*.
- **M6 p067** Trap intro now lists the two MEWP/tower traps and the two ladder traps (portable ladder as access; parts on a fixed ladder) as rule-based, and adds §5.4.3.1.
- **M7 p150** B16.48 scope: tabulates figure-8 blind dimensions, spades and spacers similar to its ends; raised-face/tolerance/handle sentence gets `[CHECK: research inference]`.
- **M8 p151** HSG253 para. 41: "fixed beams for attaching portable lifting appliances, or access for cranes, should be provided".
- **M9 p163** "falls" → "can fall with height", "one maker's product line" (Calder 2015).
- **M10 p148** both offshore inferences now under one `[CHECK: no source; research inference for both]`, with "are likely to apply".
- **S1 p137** Havtil §13 [CHECK] closed with "(unofficial English translation)".
- **S2 p128** NORMLEX [CHECK] kept (no change).
- **S3 p125** ISO 11228-1 no longer named; basis left to Chapter 2 (§2.4.2).
- **S4 p084** "a real potential for a fatal accident" → "could lead to a fatal fall"; **p147** → "a rescue plan for anyone stranded in a MEWP basket".
- **S5 p144** "Netting or sheeting" → "Netting".
- Length trims to keep paragraphs ≤130 words: p138, p140, p144, p150, p161 (wording only).

- p109 (CQA round 2): Sutton paraphrase keeps "minimize" ("do as little damage as possible") and drops "lifting beams" for his layout beams ("the provisions for lifting").

## Havtil stair-ladder guideline (2026-12-07)

- EIC task, [V via RES, unofficial translation]. p105 (§5.4.3.2, "Ladders.") now sets Havtil's guidance next to Sutton's ramps > stairs > ladders ordering: "For permanent solutions, stair ladders should be chosen over vertical ladders" (Havtil n.d., guidance to §13; unofficial English translation) `[CHECK: official English wording on havtil.no]`, framed as Norwegian offshore guidance, a national text; "Both are guidance; the ladder rules of this book follow."
- p105 would have exceeded 130 words; split. p105 keeps Sutton's ordering + Havtil (75 words); new p169 takes the rest unchanged except "He lists" -> "Sutton lists" (97 words).
- Sutton's ordering is owned here (p105), not in Ch. 3. Reference list unchanged: "Havtil (n.d.). Facilities Regulations, with guidance, §13 and §69" already covers it.
- Open: whether the book should say what a stair ladder is (steep stair with treads, Norwegian "trappeleider") [CHECK]; not glossed in the text.
- Checks: desk.py ids (1 added, p169); stylecheck no new finding in p105/p169 (the [CHECK] marker is intentional); copycheck no hit outside the reference list.

## New-direction unit (2026-12-07)

Author's direction (MEMORY 2026-12-07, "Direction after the book critique"), with EIC's brief: write from the author's practice, cut digest prose, remove anecdote slots, give the access rule one home, fix the MEWP contradiction, add sourced equations, turn the checklist into a form, apply the standards pass under EIC's rulings, expand abbreviations. Backup before the unit: scratchpad `ch05-pre-newdir.md`. Final draft mtime 2026-12-07 23:36; 186 IDs, all unique.

**Written from practice (APD items of research.md; every project value and case carries `[CHECK: author, …]`).** Why Bother rewritten on the surveys and studies: p171 (U1-057, U2-077, U2-058, U2-054, U2-044, U2-051), p172, p173 (U3-060, U4-025), p174 (U2-045, U1-045, U2-066; MR quote "Undefined maintainability result[s] in unsafe ideas"). Part A: p005 register attributes (tool practice), p170 loose gear and special gear lists (U3-042, U3-071, U3-087, U4-075), p022 lifting from above/below (U5-023), p175 built-in davits (U5-071, U5-052, U5-048), p033 retrofit structural beam anchored to slab (U1-043), p034 measured gap (U1-023, U1-024), p035 overhang to drop zone, one monorail per item, secondary point (U2-047, U2-054), p176/p177 monorail 8-point check (U5-019, numbers left out), p037 integral handling appliances in the package scope (U5-029), p042 yellow rated eye with maximum load (U2-074), p181 durability and wet service (U1-050, U1-025, U2-051, U2-078), p182 portable preconditions and declared fleet (U5-027, U2-024, U2-110), p051 hoist ladder (U5-028). Part B: p184/p185 scaffolding listed per task (U4-025, U3-060). Part C: p188 rotor lift with spreader and turnbuckle, frame for long pumps, balancing sling, shaped supports (U3-020, U5-054, U3-021, U5-080), p157/p158 tension test, sling lengths part of the calculation, angle convention (U4-013, U3-019, U3-080), p196 sling material rule and forklift jib at outreach (U3-011, U4-009, U4-010), p197 extractor bolted to the condenser with a motorised winch; decision order space → safety → crane (U3-053, U4-045, U1-016), p167 shaped carriages and trailer templates (U5-080). Not used: observations-report items (U1-068, U1-069), which need the author's approval per use.

**Digest prose cut** (to the author's sentence with a citation at its end, or removed): p027, p031, p032, p033, p036, p037, p040, p045, p049, p053, p054, p056, p088, p095, p105, p108, p109, p110, p113, p128, p133, p137, p143–p146, p151, p153, p154, p155, p159–p162, p164, p166–p169. Dropped sources: McLeod davit and operators-on-pipes as cases (davit kept as one clause in p036), McLeod tensioner $200k footnote, Sutton colour code, Franck/Gullo §4.2.2.3 and §7.6, Dhillon standardisation, Dhillon 1976 guides/stops, Sutton hot-tap valves, Sutton Step Change table, LOLER reg. 2(1), OSHA 1910.184, 1926.453, 1910.23, 1910.28, HSE RR1180, Pyroban (marketing page), Qingwei (vendor web article), DNV-ST-E271, BS EN 12079-1, BS 8460 and BS 8681 (competence standard wrongly used for anchors; replaced by BS 7985 Cl. 2 → BS 7883), Niftylift n.d.-b, Work at Height Regulations reg. 2(1) definition.

**Retired IDs (26):** p014, p016, p017, p018, p025, p046, p050, p055, p060, p077 (merged into p031), p080, p081, p082 (anecdote slot), p084, p089 (merged into p088), p091, p101, p102 (merged into p143), p114 (merged into p113), p130 (merged into p053), p131 (merged into p141), p132 (merged into p127), p147 (merged into p143), p152, p156 (merged into p155), p163 (merged into p161). **New IDs (44):** p170–p213. Headings renamed, IDs kept: p013 "5.3.1 A Device That Does Not Reach the Part", p015 "5.3.2 Access Left Out", p092 "5.4.2.1 The Access Rule", p093 "5.4.2.2 Scaffolding per Task", p094 "5.4.2.3 Working at Height and the Permit", p100 "5.4.3.1 Cherry Pickers and Mobile Scaffold Towers".

**Anecdote slots removed** (they stay on chapters/author-asks.md list A; file not edited): A9 p082 (chapter's main story; paragraph retired), A10 p103 (boom MEWP accepted or refused; bullet removed, p103 keeps three question bullets), A11 p116 (a bundle extraction; bullet removed, p116 keeps four question bullets). Why Bother now stands on the practice cases p171–p174.

**Other [ASK] slots resolved from practice (for EIC to update author-asks, as "answered from practice documents, confirm"):** 5.4 p080 (retired: the schedule's register attributes and separate loose-gear/special-gear lists are now in p005/p170), 5.5 p081 (retired: The Rule p010 now covers access; second sentence is the author's access rule in short form, to confirm), 5.7 p091 and 5.10 (retired: Part B output = scaffolding listed per task, p184/p185). 5.26 p116 reworded (the extractor-and-winch case is now in the text). p097 now has three asks (5.8, 5.9 reworded to "outside band F1", 5.11).

**Access rule: one home, §5.4.2.1** (p136 rule; p183 the two fallbacks, never interchangeable; p137 not a legal ranking; Figure 5.2). Elsewhere in Ch. 5: The Rule p010 (pointer only, no restatement), one checklist line (C5.17, p122), one Takeaway (p074). MEWP and tower sections back-reference §5.4.2.1 without restating it. Other chapters should cross-reference "§5.4.2.1".

**MEWP fix (CQA 4):** p143 now "paved set-up areas at grade"; the deck/grating point-load sentence and the IPAF suspended-floor quote are gone; Checklist C5.26 "rated for the maximum wheel or outrigger load", no "or deck"; C5.25 "Cherry picker at grade". Towers stand on grating (p149, p183). Offshore p148 reduced to the [ASK] (no grade offshore; inference [CHECK] removed).

**Hook load (CQA 8b, 3c):** stated once in the body (p162: the extractor is the device carried in Eq. 4.1, with bundle, rigging and hook block); Table 5.1 E-205 row now "extractor counted in the hook load (Eq. 4.1)"; On site p119 works it in numbers; Trap, Checklist C5.41 and Takeaway by template. Lifting beams p155 also go into Eq. 4.1.

### Equations and sources

| Eq. | Formula | Para | Source | Worked (On site, illustrative) |
|---|---|---|---|---|
| 5.1 | W_SWL ≥ W_p,max + W_h + W_r | p178/p179 | Author's rule (MEMORY 2026-12-07, SWL basis); HSG221 para. 28 lists the same loads for the structure [V] | PE-201A: 700 + 15 + 10 = 725 kg → 1 t selected (p200–p202); PE-203: 180 + 10 + 10 = 200 kg, value selected by the project (p064) |
| 5.2 | m_pers + m_tools + Σ m_part,i ≤ m_rated; each m_part,i < 25 kg | p186/p187 | `[CHECK: author, formula]`; author's ruling (cherry picker, parts below 25 kg by hand, within platform load) | Worked in p187 (no MEWP task on the running unit yet, ask 5.31): 2 × 90 + 20 + 2 × 18 = 236 kg ≤ 250 kg (Niftylift n.d.-a rating) |
| 5.3 | T = W/(n sin β), β to horizontal | p189/p190 | Geometry `[CHECK: author, formula]`; n per COPSULE 1.A5.4.3.2 (4-leg as 3-leg) [V] | Motor 450 kg, 2 legs, β = 60°: T = 450/1.732 = 260 kg (p203/p204) |
| 5.4 | WLL_sling = K_L × WLL_leg | p191–p193 | LEEA COPSULE ed. 10, 1.A5.4.3.2, .3, .5 [V]: K_L 1.4/1.0 (2-leg), 2.1/1.5 (3-, 4-leg) | 450/1.4 = 321 kg per leg → 0.5 t leg rating (p205) |
| 5.5 | F_min = Z × WLL | p194/p195 | Regulation (EU) 2023/1230, Annex III §4.1.1 (definition), §4.1.2.5 "as a general rule" Z = 5 rope, 4 chain and metallic components, 7 textile; §4.1.2.3 static 1.5, dynamic 1.1 [V] | Chain 4 × 0.5 = 2.0 t; textile 7 × 0.5 = 3.5 t (p205) |
| 5.6 | F_pull ≤ 1.5 m_b g | p198/p199 | Factor: API 660 (2001) 4.3.1 and 4.11.3 [V]; the limit itself `[CHECK: author, formula]` (research inference, ask 5.29) | E-205: 1.5 × 9.0 × 9.81 = 132 kN (p119) |

Also worked in p119: Eq. 4.1 hook load for E-205, 9.0 + 0.3 + 1.0 + 6.0 = 16.3 t (extractor 6.0 t, rigging 0.3 t, hook block 1.0 t, all illustrative). Symbols defined beside each equation. Ch. 2 Eq. 2.4/2.5 referenced for the height stack and β convention (to the horizontal); COPSULE's angle to the vertical is stated as 90° − β.

### Standards pass applied (EIC rulings: edition and clause read or tagged; values only with clause and edition; jurisdiction-neutral)

- Table 5.2 now names the standards per device with editions: EN 1993-6 (2007 and 2026) + EN 1991-3:2006 + BS 2853:2011 (test); ASME B30.17 (B30.11 withdrawn); EN 13157:2004+A1:2009, BS EN 14492-2:2019, ASME B30.16-2022; BS EN 15011:2026, ASME B30.2-2022, 29 CFR 1910.179; BS EN 13155:2020+A1:2025, BTH-1-2023 + B30.20-2025; EN 13414-1, EN 818-4, EN 1492-1/-2, EN 1677, EN 13889 (2008 consolidated editions), ASME B30.9-2025, B30.26-2026.
- p040: EN 1993-6:2026 Cl. 1.1 includes monorail hoist blocks [V]; BS 2853 1957 edition withdrawn 2011, not cited as design standard.
- p180 (new): test load as a design input, HSG221 para. 248 [V]; BS 2853:2011 bottom-flange governance and span/600 (EN 1993-6:2007, SCI worked example) kept as `[CHECK]` [S].
- p088: OSHA 1910.179(k)(2) 125 % as a maximum, regulator's value.
- Upgraded from publisher's summary to Clause 1: BS EN 12811-1 (p053), BS EN 13155 (p028), BS EN 280-1 Cl. 1.2 a) (p145, trap), BS EN ISO 10855-1 (p159), BS 7985 Cl. 1 and Cl. 2 (p153, p154). Still publisher's summary: BS EN 14502-1 (p160, cited by designation only), ASME BTH-1 (footnote p029), EEMUA 101 (title and edition only, footnote p041).
- Machinery Regulation (EU) 2023/1230 applicable from 20 January 2027, Arts 51(2), 52(1) (footnote p041).
- API 660/661: 2001/2002 clauses kept; text tells the reader the current editions (660 9th ed. 2015 + Add. 1 2020; 661 7th ed. 2013, reaffirmed 2024) and to check the clause there (p164, p038, p168); `[CHECK: … edition]` markers replaced by that statement. API 661 wording as corrected (B5) unchanged.
- Jurisdiction-neutral examination: p045 names LOLER as the GB regime, ILO C152 for dock work (p128), "the project names the regime that applies" (footnote p043).

### Critique and CQA items

| Item | ID | Fix |
|---|---|---|
| Critique BLOCKER: 37 [ASK], 17 [CHECK]; Why Bother empty | p012, p171–p174; whole chapter | Why Bother from practice; [ASK] 37 → 30 (anecdotes and resolved asks removed); [CHECK] 18 → 42, because every practice value and case is now flagged for the author's confirmation as the direction requires |
| Critique BLOCKER: On site has no calculation | p200–p205, p064, p119 | Eq. 5.1, 5.3, 5.4, 5.5, 5.6 and 4.1 worked with illustrative inputs |
| Critique MAJOR: no design factor, dynamic factor, proof-test %, deflection limit | p180, p193, p195, p088 | Working and test coefficients (2023/1230), COPSULE factors, OSHA 125 % max, span/600 [CHECK]; padeye design factor: none found, stated by omission (BTH-1 / EEMUA 101 / HSG221 in Table 5.2) |
| Critique MAJOR: missing standards | p024 (Table 5.2), p040 | As above |
| Critique MAJOR: publisher's-summary citations, vendor article, marketing page | see standards list | Upgraded or dropped; Qingwei and Pyroban removed |
| Critique MAJOR / CQA 4: MEWP at grade vs deck loads | p143, p123 (C5.25, C5.26) | Grade only |
| Critique MAJOR: Takeaway 8 run-on | p074 | Split into three bullets (cherry picker/tower; ladders; extractor) |
| Critique: no Step headings | Part A Steps kept; Part B restructured into 5.4.2.1–5.4.2.4 | — |
| CQA 3c: hook block | p162, p119, p155 | Hook load by Eq. 4.1 (block included) |
| CQA 8a: access rule ×9 in Ch. 5 | p136 home; C5.17; Takeaway | Traps and other sections no longer restate it |
| CQA 8b: hook-load phrase ×6 | p162 body once; table, trap, checklist, takeaway, On site numbers | Done |
| Checklists as forms | p206 caption, p207 header, p072 Part A, p208 device grid, p122 Part B, p123 Part C, p209 open items, p210 sign-off | C5.1–C5.43, Y/N/NA, evidence, remark |
| Abbreviations | p003 MEWP, p005 SWL, p031 HSE, p045 LOLER, p128 ILO, p041 EU, p143 IPAF, p146 FOD, p149 PASMA, p154 IRATA, p155 LEEA and COPSULE, p191 WLL, p210 EPC | Expanded at first use; product and company names not expanded |

Note: CAPEX no longer appears in Ch. 5 (p055 retired).

### Figures (specs in figures/)

- Figure 5.1 monorail check (p211; `figures/ch05-1.md`), Figure 5.2 access rule (p212; `figures/ch05-2.md`), Figure 5.3 two-leg sling geometry (p213; `figures/ch05-3.md`).

### Kept as instructed

W1 below 25 kg (basis §2.4.2); F1 = more than once a year; lifting beam = below-the-hook only (p108 states it); fixed (marine) ladder rule with the isolation exception, portable ladders never (p126, p124, p125); Barker departure p129 with its [ASK]; Havtil quotes as verified (p137, p054, p105); ILO C152 Arts 22(1), 23(1) (p128); API 660/661 wording; bundle extractor content (types, pull space, pulling loads, pulling points, stuck bundle, stored energy, laydown, air coolers); hook load includes the extractor. PE-201A padeye wording unchanged (D16 pending): Table 5.1 "Pipe rack beam above P-201A"; p063 "share one padeye on the pipe rack beam above the pump". Ch. 2 now places it "above the coupling, between motor and bearing housing" (ch02 Table 2.x line 37): to align at D16.

### Word count

wc -w draft.md: 15,755 before, 15,755 after (forms and three figure captions added). Body without references, ID markers, table rules and display equations: 13,910 → 13,427.

### Open for the author (new in this unit)

- Every `[CHECK: author, …]` on a practice item (p012, p170, p033, p034, p035, p037, p042, p051, p173, p174, p175, p176, p181, p182, p184, p188, p157, p158, p196, p197, p167): confirm the case or the rule as his.
- Eq. 5.2, 5.3 geometry and 5.6 limit: `[CHECK: author, formula]`.
- The Rule p010 second sentence (access in the rule): confirm.
- MR quote in p174 ("Undefined maintainability result[s] in unsafe ideas."): may it be quoted?
- p202: the illustrative reserve (73 % of the 1 t SWL) is the project's choice, no margin from the author: confirm wording.

## CQA return R1 on the new-direction unit (23:36:07) — fixes applied at 23:42:59, 186 IDs, no ID changes
- M1 p063, Table 5.1 PE-201A: lifting point "at" the rack beam; the example takes one shared padeye; if D16 gives two, each is rated by Eq. 5.1 for its part [CHECK: author (D16)]. Table location: "positioned so that each part hangs plumb (D16)".
- M2 p049: the F1 preference applies "wherever a device is needed (above W1)".
- M3 p035, C5.10: one monorail per item where the item is removed along it; a row of vessels shares a beam where each lift is vertical under it (consistent with p175).
- M4 p119: hook block "illustrative for the crane class (§4.5.2)"; "checked by the method of Chapter 4".
- M5 p113, p078, p127: the stuck-bundle sequence is rewritten as the book's own short numbered procedure, with an end citation and one quote; the safety points are kept.
- M6 p115: Barker's half-bundle allowance (platform/structure) is separated from API 660's 150% (the exchanger's fixed support and pulling points); both go to structural [CHECK: author].
- S1 p205: rotor check 700/1.4 = 500 kg against the 0.5 t leg. S2 p174: attributed to a maintainability review, [CHECK: author, quote and attribution]. S3 p203: "regular coating inspection".
- S4/S5: the [ASK] rows in the form and the E-205 row stay tracked (author-asks Ch. 5).

## Reopen 2026-12-08 (EIC fix list after BookCritique round 2)

Backup before edits: /tmp/claude-1000/s/651561425372/scratchpad/ch05-pre-reopen.md. IDs: 190 (p128 retired, not reused; p218 new, split from p119). No duplicates.

| Fix | IDs | Change |
|---|---|---|
| B1 hoist-rating floor | p087, p178, p179, p031, p200, p201, p202, p064, p007, p072 (C5.3), p068 (trap), p074 (takeaway) | Eq. 5.1 is now $W_{SWL} \ge \max(W_{p,max} + W_h + W_r,\ SWL_{hoist})$; first term the author's rule, floor from HSG221 para. 231; hoist's own mass on top of the rating open `[CHECK: author (D46)]`. "Chapters 2, 6 and 7 follow it" removed (they use the old form; orchestrator aligns). PE-201A: max(725, 1000) = 1,000 kg, 1 t; hoist carries 710 kg (rotor + rigging); with D46 "plus own mass" 1,015 kg → next standard rating above 1 t. The 73 % statement is cut: 1 t is the floor, no reserve; margin is the project's (Step 2). D36's p202 question is obsolete. |
| M1 design factors | p180, p195 | p180: the 1.5/1.1 Machinery Regulation coefficients set test loads, not design factors; design factors from the design standard (ASME BTH-1 design category; EN 13001 series and EN 1991-3 dynamic factors), no numbers. The unverified BS 2853 bottom-flange and span/600 claims are cut (two non-author CHECKs gone); test load and deflection limit attributed to BS 2853:2011 and EN 1993-6 with its NA. p195 points to §5.4.1.3. BS EN 13001 series added to References. |
| M2 PE-203 SWL | p064, p007 | Illustrative hoist 0.5 t of 10 kg, rigging 10 kg: max(200, 500) = 500 kg → 0.5 t selected. |
| M3 D16 | p063, p007 | Neutral wording already in place; unchanged. PE-201A location wording unchanged (awaits Ch. 2). |
| HSE n.d.-a → 2024 | p088, p045, p043, References | Updated 29 October 2024, full URL. Other HSE n.d. letters (b–g) left as they are. |
| ISO 12944-2:2017 | p181, References | CHECK closed; full reference added; removed from "Standards cited" line. |
| E-205 pull space | p115, p119, p218 | Bundle 6.0 m, extractor 7.7 m, working allowance 1.0 m → 8.7 m (Eq. 8.1), illustrative. Ch. 5 never cited a 7 m figure. p119 split (153 words) into p119 + p218. |
| Gate: non-author CHECKs | p128 cut (ILO C152, NORMLEX wording unverified; critique called it padding; ILO reference removed); p054 NORSOK S-002 (now: revised, project applies current edition); p149 PASMA (current code governs); p105 Havtil (already marked unofficial translation); p150 B16.48 edition and blind-weight inference cut; p146 → 5.13; p165 → 5.29; p215 → 5.37 | No non-author `[CHECK]` remains. |
| D tags on author CHECKs | p141 (5.12), p158 (5.21), p174 (D47; quote D36, D47), p187/p190/p199/C5.41 (D35), p179 (D46), p063 (D16) | Other `[CHECK: author, …]` items kept as they are (no D number in author-asks). |

Checks: all paragraphs ≤ 130 words; stylecheck: new flags only false positives ("max(" in LaTeX, "para. 231)"); copycheck: hits only in reference titles (p076).

Cross-chapter (for the orchestrator, not edited here): Ch. 3 (draft :464, :482), Ch. 7 (:521) and Ch. 8 (:211, :663, C8.4.6, C8.8.5) use the old Eq. 5.1 form (part + hoist + rigging only). Ch. 7's "705 kg ≤ 1,000 kg" stands numerically but the governing term is now the hoist rating. Ch. 3 TP-1 (1 t) needs the hoist rating stated.

Author questions: D46 (hoist own mass on top of rating); D16; D36 p202 now obsolete (73 % cut).

### Reopen addendum: EIC calibration rulings and coordinator additions (draft 04:21:50, 191 IDs)

Source: research.md "Calibration for worked examples (2026-12-08)".

- **Eq. 5.1 (p179, p202, p007):** D46 is answered from HSG221: para. 28 counts the hoist's weight in the load on the point; para. 231 compares capacity with capacity. The D46 CHECK and the "+15 kg → 1,015 kg" sentence are removed. PE-201A max(725, 1,000) = 1 t stands. PE-203 (p064): hoist chosen first (0.5 t, 10 kg), then rated: max(200, 500) = 0.5 t.
- **Design factors (p180, p195):** EIC's sentence is used (BTH-1 design category; EN 1991-3 dynamic factor). EN 13001 and its reference are removed. 1.25 is verified in Annex III §4.1.2.3 (EUR-Lex, cards/loose-gear.md:193), so 1.5, 1.25 and 1.1 are named and p195 gains "1.25 for other machinery". BS 2853 % and span/600 stay out.
- **Havtil:** "unofficial English translation" dropped at p105 and p054 (official English guideline to §13). p137 (regulation text §13) is unchanged: not covered by the calibration.
- **PASMA (p149):** the CHECK tail is dropped. BS 1139-6 stays **2022**: research.md :665/:691 shows that the BSI catalogue lists 2022 as current and "2021" as a draft for comment (PASMA's FAQ says 2021).
- **B16.48 (p150, References):** current edition B16.48-2025, no weight tables. The blind-weight additions return as an author statement (raised face dropped: it is within the B16.48 dimensions), tagged `[CHECK: author (D4, 5.19)]`. D4 (spectacle-blind weight basis, p150) fits better than D35 or D59 (D59 is Ch. 8 item specifics).
- **Pull limit (p165):** `[CHECK: author (D35, 5.29)]`.
- **NORSOK S-002 (p054, References):** 2004 text via McLeod; current edition S-002:2025+AC:2026.
- **ILO C152:** restored under the new ID **p219** (p128 not reused), with "before being put into use for the first time", Art. 23(1) quoted, no CHECK. ILO (1979) reference restored.
- **Cherry picker at road level (author ruling):** p183, p138 ("stands at road level, never on grating"); p143 ("paved set-up areas at road level"); trap p068 and Takeaway 7 ("works only from road level"); C5.25, C5.26; also p212 (Figure 5.2 caption), p117 (interfaces), p148 (offshore: "no road level"), and figures/ch05-2.md. No other MEWP/man basket "grade" wording remains.
- Checks: all paragraphs ≤ 130 words; stylecheck adds only false positives (para./Art. numbers); copycheck hits only in reference titles.
- EIC 2026-12-08: the remaining author markers are tagged D60 (rules), D61 (method), D62 (project cases) and D63 (project values). EIC accepted BS 1139-6:2022, because the BSI catalogue lists 2022 as current and 2021 was the draft for comment (research.md :665, :691). p137 keeps "unofficial translation" because it quotes the regulation text.
- C5.43 removed from the form: the author's checklist lines for rope access, cages and movement tools are an open ask (author-asks Ch. 5), and the row returns once he answers.

## Restructure 2026-12-08 (template change)

Template change of VOICE.md (2026-12-08): opening section named after the output and absorbing the rule; minimum four paragraphs per heading, short subsections merged, never padded. No new content, no new claims, no paragraph IDs changed or created; no "§" reference touched (central remap runs from the map below).

### New heading outline

- 5.1 The Lifting Device Schedule
- 5.2 Why Bother
- 5.3 How We Get There (interfaces now in its introduction)
  - 5.3.1 Part A: Lifting Devices
    - 5.3.1.1 Step 1: Identify the Device Types
    - 5.3.1.2 Step 2: Define What Each Device Needs from the Design
    - 5.3.1.3 Step 3: Rate, Mark and Test
    - 5.3.1.4 Steps 4 and 5: Set the Inspection Regime and Decide Permanent or Portable
  - 5.3.2 Part B: Scaffolding
    - 5.3.2.1 The Access Rule
    - 5.3.2.2 Scaffolding per Task, Working at Height and the Design
  - 5.3.3 Part C: Other Aids
    - 5.3.3.1 Cherry Pickers and Mobile Scaffold Towers
    - 5.3.3.2 Ladders and Rope Access
    - 5.3.3.3 Lifting Aids
    - 5.3.3.4 Tube Bundle Extractors
- 5.4 On Site
- 5.5 Traps
- 5.6 Back to the Drawing Board
- 5.7 Checklist
- 5.8 Takeaways
- References (unnumbered, unchanged)

### OLD → NEW section map

§5.1 → §5.1
§5.2 → §5.1
§5.3 → §5.2
§5.3.1 → §5.2
§5.3.2 → §5.2
§5.3.3 → §5.2
§5.4 → §5.3
§5.4.1 → §5.3.1
§5.4.1.1 → §5.3.1.1
§5.4.1.2 → §5.3.1.2
§5.4.1.3 → §5.3.1.3
§5.4.1.4 → §5.3.1.4
§5.4.1.5 → §5.3.1.4
§5.4.2 → §5.3.2
§5.4.2.1 → §5.3.2.1
§5.4.2.2 → §5.3.2.2
§5.4.2.3 → §5.3.2.2
§5.4.2.4 → §5.3.2.2
§5.4.3 → §5.3.3
§5.4.3.1 → §5.3.3.1
§5.4.3.2 → §5.3.3.2
§5.4.3.3 → §5.3.3.3
§5.4.3.4 → §5.3.3.4
§5.4.4 → §5.3
§5.5 → §5.4
§5.6 → §5.5
§5.7 → §5.6
§5.8 → §5.7
§5.9 → §5.8

**The Access Rule** (cited across the book as §5.4.2.1) keeps its own heading: now **§5.3.2.1 The Access Rule**, content unchanged (p136, p183, Figure 5.2 p212, p137, p054).

### What moved

- §5.2 The Rule: heading cut; its paragraph p010 stays at the end of §5.1, after p008 (as Ch. 1).
- §5.3.1–§5.3.3 (the three Why Bother cases, 1–2 paragraphs each): headings cut, paragraphs p171, p172, p173, p174 follow the intro p012 in §5.2. No run-in labels added (not named steps; Ch. 1 pattern).
- §5.4.1.4 Step 4 (3 paragraphs) and §5.4.1.5 Step 5 (3 paragraphs) merged into §5.3.1.4; step identity kept by run-in labels on p045 and p049.
- §5.4.2.2 (2), §5.4.2.3 (2) and §5.4.2.4 (ASK list only) merged into §5.3.2.2, renamed to cover all three.
- §5.4.4 Interfaces (2 paragraphs + ASK): heading cut; p059, p117 and ASK p118 moved up into the introduction of §5.3 How We Get There, directly after p020 (merged into the parent, since the interfaces apply to all three parts and cannot sit under Part C's last subsection).

### Retired heading IDs

p009 (5.2 The Rule), p013 (5.3.1), p015 (5.3.2), p083 (5.3.3), p048 (5.4.1.5 Step 5), p094 (5.4.2.3), p096 (5.4.2.4), p058 (5.4.4 Interfaces). Never to be reused.

### Wording fixes

- p020: "Section 5.4.4 covers the interfaces with the other disciplines, which apply to all three parts." → "The interfaces with the other disciplines, which apply to all three parts, come first." (the interfaces now follow p020 directly).
- p045: run-in "**Periodic thorough examination.**" → "**Step 4: periodic thorough examination.**" (step label).
- p049: run-in "**What decides.**" → "**Step 5: what decides.**" (step label).

### [ASK] added

None.

### Headings still under four paragraphs

- 5.3 How We Get There: own introduction 3 paragraphs + ASK (p020, p059, p117, p118); a parent whose subsections carry the content.
- 5.3.1 Part A, 5.3.2 Part B, 5.3.3 Part C: one-paragraph introductions; parents whose subsections carry the content.
- 5.5 Traps, 5.6 Back to the Drawing Board, 5.7 Checklist, 5.8 Takeaways, References: exempt.

### For the remap (flag)

- p053 (Part B intro) cites "(§5.4.2.2)" and "(§5.4.2.3, §5.4.2.4)"; after the remap these become §5.3.2.2 three times ("(§5.3.2.2, §5.3.2.2)"). Needs a manual tidy after the remap.
- p020 cites §5.4.1, §5.4.2, §5.4.3, §5.4.3.4: plain remaps. Any "§5.4.4" elsewhere (e.g. p051, p121) becomes §5.3.
- Checks: ID tool added 0 IDs (191 markers before, 183 after = 8 retired headings); stylecheck flags identical before and after.
