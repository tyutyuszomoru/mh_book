# Ch. 6 — Model reviews at 30, 60 and 90% — Notes

Open questions, sources and `[CHECK]` items for this chapter. Open questions from the brief are settled in the section plan.

## Open questions

_See "Open questions for the author" in `brief.md`._

## [CHECK] items

- Watermeyer handbook: edition and appendix reference.

## Sources used

_None yet._

## Dhillon 1999: handling-related considerations (added 2026-12-07)

Source: B. S. Dhillon, *Engineering Maintainability*, Gulf, 1999. Local text in `references/dhillon-1999-engineering-maintainability/`. The book is US and defence-oriented, and its numbers are imperial and from 1999. Use it as a citation and an argument, never as design values; current standards govern. Items marked *(Claude's link)* are my reading of how the point applies to process plant, not Dhillon's words.

- **Three design reviews (Ch. 2, Maintainability design reviews).**
  - Preliminary: before the initial design.
  - Intermediate: before the detailed drawings; each requirement is compared with the proposed design.
  - Final or critical: after the production drawings.

  This is a published parallel to 30/60/90. The issues to review include "physical configuration and layout drawings". Design reviews are said to cost 1–2% of engineering cost.
- **Review team (Ch. 2).**
  - Maintenance representatives are members.
  - The team should have no more than twelve members.
  - The chairman should not be in direct line of authority over the people whose work is reviewed.

  A maintainability checklist lets people who are not specialists run the review when the experts are not available. That supports our "usable as-is" checklists.
- **Checklist benchmarks.**
  - The accessibility and identification checklist and the list of common design errors (Ch. 5).
  - The safety checklist (Ch. 7): hoisting and jacking points identified; struts and latches to secure hinged parts; labelling of liquid, gas and steam pipelines.

  Compare them with our 30/60/90 items, as was done with Gullo App. A.
- **Check clearances in the model (Ch. 6, typical human behaviours).** People estimate distance and clearance poorly, so clearances are checked in the model and not judged on site.

## Research context

Web research round 1 (2026-12-07) is in `research.md`, which opens in the audit tool's **Research** tab. Its evidence tags: **[V]** verified against the primary source; **[S]** read once, so treat it as `[CHECK]`; **[B]** cited in Gullo & Dixon or Dhillon but not read. Its "Author's practice: mh_navis" section is the author's own working method, not a citation. Client-typical thresholds in it are not book rules until the author confirms them.

## McLeod 2015: handling- and maintainability-related considerations (added 2026-12-07)

Source: R. W. McLeod, *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*, Gulf Professional Publishing, 2015. Local text in `references/mcleod-2015-designing-for-human-reliability/`. McLeod was an oil company's global discipline lead for human factors, and the book is written for oil, gas and process. He mostly writes about operators, but his cases and his project arguments also apply to maintenance and handling. Standards he quotes (NORSOK S-002, ISO 10438) are quoted from the editions current in 2015; check them against the current editions before citing. Items marked *(Claude's link)* are my reading, not McLeod's words.

- **Late reviews still find standard issues (Ch. 5, The project perspective).**
  - A pre-start-up review of one unit found 130 operability issues; 56 (43%) would not have arisen had the HFE standards been followed.
  - A Gulf of Mexico operator walked through every module before sail-away: about 60% of the safety issues found were failures to apply HFE standards.
  - Many were found by operators and maintainers, not specialists.

  This supports reviewing early, and with maintenance present.
- **The 90% model review boom-lift case (Ch. 21).** All permanent access was removed to save CAPEX and was only discovered at the 90% review. A trap example: decisions taken between reviews, without operations.
- **Handling requirements are scattered (Ch. 21, Workplace and equipment design standards).**
  - McLeod names mechanical engineers as owners of "lay-down areas and mechanical handling", piping as owner of access to valves, flanges and blinds, and civil as owner of walkways.
  - "No one discipline sees the total picture."
  - One operator's "Green Book" pulled the requirements from more than 35 (later more than 70) standards into one document, which became the operability standard used in every design review.

  *(Claude's link)* This argues for one MH checklist per review stage.
- **Clearance checklists to benchmark (Ch. 21).** NORSOK S-002 Annex B (clearances, e.g. hatch openings at least 800 × 800 mm) and NORSOK S-005 Annex G (a design review checklist for them). Also ASTM F1166, ABS guidance notes, MIL-STD-1472 and Def Stan 00-25. RES (2026-12-07): this is the 2004 structure. In S-002:2025 the clearances are in clause 8, Annex B is now the informative "Packages and machinery", and there is a WE design review (A10) and package follow-up (A4). S-005 exists only as Rev. 1 (1999), and the status of its Annex G is unknown.
- **Verification points (Ch. 21, element 10 and "nature of requirements" point 4).** Verify the HFE requirements at model reviews, vendor equipment inspection, and pre-start-up and commissioning reviews.

## Barker 2017: handling-related considerations (added 2026-12-07)

Source: G. B. Barker, *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*, Gulf Professional Publishing, 2017 (identified by RES). Local text in `references/barker-2017-plant-layout-and-piping-design/`. It is the layout designer's view (plot plans, equipment, piping), ASME B31.3-based, with US and metric units. The figures are not captured, so only the text and tables are available. Its numbers are typical practice of one author, not a standard: cite them as "typical" and keep project or client values separate. Items marked *(Claude's link)* are my reading.

- **Layout review (Ch. 3, §3.6).** Barker has a formal layout review after the draft plot plans, with client operations, design and the project engineer, plus a checklist (fire monitors, firewater, drains). It contains no handling items. *(Claude's link)* A benchmark showing what a standard layout review misses.
- **Review items to add from Barker's maintenance sections:**
  - space for channel head and shell cover removal;
  - break flanges on channel head nozzles;
  - air cooler piping kept off tube banks, fans and motor maintenance space;
  - removable platforms where consoles sit below them;
  - a drop area from every tower platform;
  - crane space behind towers.

## Sutton 2017: handling-related considerations (added 2026-12-07)

Source: I. Sutton, *Plant Design and Operations*, 2nd ed., Gulf Professional Publishing, 2017 (ISBN 978-0-12-812883-1; edition confirmed by RES). Local text in `references/sutton-2017-plant-design-and-operations/`. It is a broad process-safety and operations handbook, US-oriented (OSHA, API), with typical values given as guidance ("site-specific analysis should be carried out"). Items marked *(Claude's link)* are my reading.

- **Walk the 3D model as a maintainer (Ch. 2, Layout).** Build the model early so that everyone can walk through the facility as if operating and maintaining it.
- **Human factors by project phase (Ch. 16, Human factors on projects).**
  - Phase II, preliminary engineering: the overall layout is decided, so access to large valves is discussed here; the human factors plan includes vendor equipment.
  - Phase III, detailed engineering: detailed studies make sure equipment is accessible.

  *(Claude's link)* This maps onto 30% (layout decided) and 60/90% (detail).
- **Review items from Ch. 2:**
  - pumps not under vessels, air coolers or pipe racks, so they can be removed safely;
  - exchanger spacing that lets tube bundles come out without moving adjacent piping or valves;
  - 1–1.5 m kept clear around exchangers;
  - no equipment under air coolers;
  - no more than three levels of equipment stacking.

## Stewart & Lewis 2012: handling-related considerations (added 2026-12-07)

Source: M. Stewart & O. T. Lewis, *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*, 1st ed., Gulf Professional Publishing, 2012 (ISBN 978-0-12-397016-9; identity and completeness confirmed by RES). Local text in `references/stewart-lewis-2012-heat-exchanger-field-manual/`. A training-course style field manual for upstream oil and gas, written in bullet notes, US units, ASME VIII and TEMA. Figures (photos) were lost in conversion. Items marked *(Claude's link)* are my reading.

- **Air cooler draft type and bundle removal (Ch. 2, Forced vs Induced Draft).** Forced draft: "easy to remove and replace bundles", lubrication and maintenance more accessible. Induced draft: "more difficult to remove bundles for maintenance" and harder to work on the fan because of bundle heat and location. *(Claude's link)* A model-review check on air coolers: if induced draft, show the bundle removal route and fan access. RES notes this is the book's only air cooler content.
- **Baffle cut for maintenance (Ch. 2, Picking Baffles).** "Single segmental with vertical cuts (for maintenance)". A data-sheet detail, not a model item.
- **Shell ID kept clear (Ch. 3, Rabbit; Reattaching the Body Flange).** After shell repair the internal weld cap is ground flush "to provide maximum clearance for the tube bundle", checked with a template. Context for repair, not layout.

## Open items moved out of the draft (first full draft, 2026-12-07, GhostWriter)

The draft is kept clean for reading. Every item below stands in the text without a marker, or is missing from it, and is still open. Draft length: about 9,250 words (target about 9,100, Editor's proposal).

**Author input needed**
- §6.3: From the field slot: a handling problem found late (at 90% or on site) that a 30% or 60% review would have caught; or a review where handling had no agenda time. [ASK: anecdote]
- §6.4.4 / §6.5: From the field slot: a removal walked in the model that showed what nobody had seen on drawings. [ASK: anecdote]
- Brief open question: what exactly must exist at each stage (equipment modelled, piping routed, supports, structure). The entry criteria in Figure 6.1 and Checklists 6.1–6.3 are Claude's proposal built from the brief, Ch. 2 §2.4.9 and Barker's plot sequence. [ASK] the author's own entry criteria per stage.
- Brief open question: who attends each review. §6.4.4 gives a proposed list as "a project may invite" (maintenance engineering presenting; layout, piping, structural, electrical; package engineer; a maintenance supervisor or operative from an operating plant), next to Dhillon and Gullo. [ASK] the author's attendee list, and who chairs.
- The fourth stage **"final"** in the author's mh_navis checklists (30/60/90/final): not in the draft. [ASK] Is "final" the as-built check of Ch. 7, or a stage between 90% and IFC that Ch. 6 should cover?
- Why "model review" and not "3D model review": the draft gives Claude's reading ("what is reviewed is the design at a declared stage, and the model is the medium"). [ASK] the author's reason.
- §6.2 The Rule: reworded from the brief to the impersonal register ("At 30% the handling study shapes the design …" for "At 30% we shape the design …"). To confirm.
- Handling safety criteria in the 30% checklist line ("Handling safety applied in placing laydown zones, transfer points, routes and crane staging"): criteria still open in the Ch. 3 and Ch. 4 briefs. [ASK]
- HFE reviews (MEMORY open question 11): not decided. The draft cites McLeod on HFE only as evidence (130 issues, boom-lift case, informed compromises, agenda bias); it says nothing about how an HFE review and the handling review relate. IOGP 454 not cited. [ASK] whether Ch. 6 should cover HFE reviews.
- General layout (open question 6): the checklists ask layout questions only as handling checks (pull spaces, strips, platform edges). [ASK] whether Ch. 6 should carry general layout review items.
- Beam clamps: the On Site FV-203 case and Checklist 6.2 apply the author's prepared beam-clamp position rule (MEMORY 2026-12-07); "nerves" read as welded stiffeners, still [CHECK] per MEMORY.

**Claude's proposals, now in the text without a marker; confirm or replace**
- Opening: "too late or too often" expanded (too late: steel drawn, piping routed, vendor drawings certified; too often: findings overtaken by the next revision).
- Figure 6.1: the whole table (entry criteria summary, questions, outputs per stage).
- §6.1: the checklist structure (entry criteria / handling checks / output), findings list with owner and due stage; questions "move from the whole unit to the single part".
- §6.3.1: two outcomes without fixed points (postponed study; study at every change).
- §6.3.2: the job of each review mapped to what the design can still absorb (layout at 30%, structure and main piping at 60%, details at 90%); "a finding raised at the wrong review is either premature or too late"; the pump/exchanger/platform examples.
- §6.4: the 6-step method (fix reviews in the study plan; entry criteria; prepare; walk the removals; record findings; close and revise).
- §6.4.1: no findings issued between reviews unless a decision is about to close off a handling solution; checklists agreed with the client at project start; handling with its own agenda time.
- §6.4.2: reduced-scope review when entry criteria are not met; "a 60% stamp on a 40% model"; one-page entry check (met / partly met / not met).
- §6.4.3: review list limited to three groups (changed solutions, unmet conditions, items changed by a discipline); preparation is where most handling work is done.
- §6.4.4: the walk-through sequence (isolation and access, disconnection, lift, route, transfer point, set-down); result categories (confirmed / confirmed with conditions / finding); proposed attendee list.
- §6.4.5: finding fields; Table 6.1 (all three entries illustrative); priority order (not maintainable as designed → rule breach → unmet condition → detail); "a finding without an owner is an observation and will not be acted on" (echoes Ch. 1 trap on rules without owners); accepted deviations.
- §6.4.6: open findings become entry criteria of the next review; a reason not recorded may be reversed in construction.
- §6.4.7: generic design orders (5 examples, including "drop zone below every platform edge from which a removable part is lowered"); vendor requisitions at 30%; "an item that already needs a very large crane at 30% is a layout question".
- §6.4.8: state of the design at 60% (vendor outlines, main piping with first stress check, main cable tray routes); vendor GA drawings arriving between 30% and 60%; vendor weight changes after 60%.
- §6.4.9: details modelled last; examples of 90% findings (drain support in pull space, junction box under lifting beam, lighting pole in staging area, ladder across route); "the 90% review is an approval, not a search"; exception: "not maintainable as designed" raised at any stage; contents of the as-planned study.
- §6.4.10: checklists organised per stage and per item type, answers recorded per item and stage (from the author's mh_navis practice, summarised in research.md; no client content used). To confirm that this may be stated as his method.
- §6.5: the whole worked example through three reviews, reusing the Ch. 2 §2.5 unit. Every value is illustrative: E-205 bundle 9 t (as Ch. 2), channel first facing the rack; pump motors first facing rack centre; PSV-204 first mid-platform at 12 m; F-202 cover every 6 months (as Ch. 2); motor estimate 450 kg → vendor 520 kg; rotor estimate 700 kg → vendor 680 kg; padeye specified for 700 kg; 12 in line at 3.0 m (as Ch. 2); 8 in line support in pull space; platform beam 2.5 m above FV-203 (as Ch. 2); lighting fixture, small-bore drain support, junction box at 90%; E-205 move of 1.5 m proposed and rejected; trolley route carried to the as-built review. Finding numbers 60-07 to 60-09.
- §6.6: traps beyond the brief's four (handling squeezed into a general review; findings without owners; decisions between reviews; estimated weights carried into the as-planned study; details checked never; checklist treated as the review; as-planned study without findings lists).
- §6.7: discipline-by-discipline feedback list; reach of the loop after each review.
- §6.8: every line of Checklists 6.1–6.3.
- §6.9: all takeaways (drawn from the text above).

**Sources to verify**
- Page numbers for every citation and quote [CHECK page] (registers have no pages).
- Dhillon Ch. 2 design review material is partly secondary (Hill 1970; Carter 1978; Patton 1980; AMCP 706-196): the 12-member limit is cited as a 1970 source value; the chairman duty (agenda well ahead) is via AMCP 706-196. Originals not read.
- Dhillon Ch. 6 clearance quote: secondary (Nertney & Bullock 1976, ERDA-76-45-2), footnote 2.
- Gullo & Dixon §2.5.9 final-review quote: secondary (Stanton 1967 on MIL-STD-470), footnote 3; the text says "a 1967 paper on the US military maintainability programme standard" [CHECK wording against the reference].
- McLeod Ch. 5 130-issue example: his own 2012 conference presentation, single example (footnote 1).
- McLeod Ch. 12 examples (6 arguments; 60% reviews after a hand-injury presentation) are hypothetical, and are described as such in the text.
- Barker §3.6 layout review participants: operator-specification wording reproduced by Barker without a source (register caveat); cited as Barker's description.
- Barker §3.5 plot plan check list "contains no item on removal or handling": from RES's register note (BA17-03-016); confirm against the printed list.
- Not cited, because not read: Watermeyer (design criteria checklist; edition unknown), Moran (stages of layout design), IOGP 454 (2nd ed. 2020) [S], NORSOK S-002:2025 design review annex [S], NORSOK S-005 Annex G. The brief lists Watermeyer and Moran as references; they are left out of the References until read.
- Sutton Ch. 6 detector placement is paraphrased (register SU17-06-021 is a quote); Sutton Ch. 18 rotor removal (offshore section) not used.

**Register IDs behind the citations in the draft**
- Gullo & Dixon 2021: §12.3.5 GD21-12-027 (declared state, quote); §3.3.2 GD21-03-081 (late changes unlikely, quote); §12.1 GD21-12-001 (cost of late change, Franck); App. A item 9.6 GD21-A-096 (checklists before reviews, quote); §3.3.3 GD21-03-083 (PDR review items); §4.2.2.2 GD21-04-042 (tabletop walk-throughs); §2.5.9 GD21-02-030 (maintainability elements attend every review), GD21-02-031 (final review, quote, secondary); §12.5 GD21-12-053 (worst time to discover, quote); §5.8 GD21-05-046 (checklists caution, quote), GD21-05-065 (job aid, quote), GD21-05-044 (tailor; checklist sources).
- Dhillon 1999: Ch. 2 DH99-02-024 (chairman, agenda well ahead), DH99-02-022 (team composition), DH99-02-023 (12 members, Hill 1970), DH99-02-020 (intermediate review, quote), DH99-02-011 (documented review results), DH99-02-025 (checklist for non-experts, quote); Ch. 6 DH99-06-031 (clearance misjudgement, quote, secondary).
- McLeod 2015: Ch. 21 MC15-21-056 (scattered requirements; "lay-down areas and mechanical handling"), MC15-21-057 ("no one discipline sees the total picture"), MC15-21-035 (boom-lift case at the 90% review), MC15-21-036 (informed compromises, quote); Ch. 5 MC15-05-022 (130 issues, 43%); Ch. 1 MC15-01-028 (front-line personnel, quote); Ch. 12 MC15-12-001 (change resistance, hypothetical), MC15-12-004 (60% review agenda bias, hypothetical).
- Barker 2017: §3.5 BA17-03-016 (plot plan check list), BA17-03-014 (plot development sequence); §3.6 BA17-03-020 (layout review participants); §6.3 BA17-06-013 (late vendor changes); §3.3 BA17-03-008 (vendor data, certified drawings in detail engineering); §4.10 BA17-04-029 (MTO at end of 90% model review).
- Sutton 2017: Ch. 2 SU17-02-006 (layout fixed early, quote), SU17-02-007 (model walk-through), SU17-02-095 (ladders, quote); Ch. 4 SU17-04-012 (auxiliary piping, quote); Ch. 6 SU17-06-021 (detectors, paraphrased); Ch. 16 SU17-16-028 (HF by project phase).
- Stewart & Lewis 2012: Ch. 2 SL12-02-066 (vendor knows only what the customer conveys, quote).

## Stage 2 finish (2026-12-07, GhostWriter): changes and open items

Draft length after Stage 2: about 10,000 words by `wc` (about 9,700 words of text without table and checklist markup), against a target of about 9,100. The increase is cited depth (see below), partly offset by cuts to repetition in the opening, §6.1, §6.4.1 and §6.7. The Editor may cut further. Style checker: no findings; average sentence about 20 words. `desk.py ids` not run (it writes outside this folder); paragraph IDs still to be assigned by the orchestrator.

**Corrections for consistency with Ch. 2**
- FV-203: Ch. 2 §2.5.2 selects a padeye on the platform beam with a chain hoist (C1), with a beam clamp at a prepared position (B3) as the alternative. The Stage 1 draft had the 60% review assign a prepared beam-clamp position. Now: 30% notes that the platform steel can carry a fixed lifting point; 60% confirms the padeye and states that a beam clamp is acceptable only at a prepared position (author's rule, MEMORY 2026-12-07, settled; "nerves" = welded-in stiffeners, confirmed by the author, so the earlier [CHECK] on that word is closed); 90% the lighting fixture sits beside the padeye in the path of the hoist chain.
- P-201 padeye: the Stage 1 draft rated it for 700 kg with a 680 kg vendor rotor, which leaves nothing for the hoist and rigging. Now: specified at 60% with a safe working load of 1 t, covering the 700 kg rotor estimate with the hoist and rigging (illustrative, Claude's proposal). §6.4.9 "Final values" and Checklist 6.3 now say the rating covers the heaviest part "together with the hoist and the rigging" (Claude's proposal; confirm, or move the hook-load detail to Ch. 5).

**Added in Stage 2 (sources; all attributed in the text)**
- §6.3.1: new paragraph on the price of fixed review points: Franck and Meixner, pause points offset by early correction (GD21-03-009, §3.2); Dhillon, design reviews 1–2% of engineering cost (DH99-02-018, secondary via Hill 1970, product engineering, typical value; footnote 1).
- §6.4 intro: staged reviews in the literature: Dhillon's preliminary, intermediate and final reviews (DH99-02-019, secondary via Hill 1970 and Carter 1978; footnote 3 says comparable, not identical); Franck and Meixner's PDR and CDR (GD21-03-026, §3.3.3, US defence terminology, stated as such); Barker's 30/60/90% piping estimates and the 90% MTO at the end of the 90% model review (BA17-04-029, moved here from §6.4.9).
- §6.4.1: Franck, formal reviews with time for preparation, conduct and clearing action items (GD21-12-028, §12.3.5). New "Between the reviews" paragraph: Franck and Meixner, maintainability leads review and sign off all proposed design changes (GD21-03-068, §3.11, quote).
- §6.4.2: McLeod, fast-tracking and omitting design reviews as a weak signal (MC15-08-006, Ch. 8).
- §6.4.4: new "Access is not removal" paragraph (the brief's trap "operability only"), with Gullo and Dixon App. A item 2.9 (GD21-A-013, quote). Attendees: Barker, no one discipline has the final say on layout (BA17-03-003, §3.1, quote); Dhillon, chairman not in direct line of authority (DH99-02-024, secondary via AMCP 706-196, footnote 5); McLeod, pre-shipment module walk-throughs where operators, maintainers and engineers spotted many issues (MC15-05-023, Ch. 5; early 1990s, one operator; company not named in the text).
- §6.4.7: McLeod, "The only real opportunity for HFE input can be in how vendor units are located in a site layout" (MC15-21-024, Ch. 21, quote).
- §6.4.8: Sutton, spacing and access checked against crane size and turning radii (SU17-02-020, Ch. 2, quote).
- §6.6: new trap "Leaving it for the next review", McLeod (MC15-16-008, Ch. 16).
- Dhillon team sentence shortened (DH99-02-022, DH99-02-023 unchanged in substance).

**Claude's proposals added in Stage 2, now in the text without a marker; confirm or replace**
- §6.3.1: "Fixed points have a price: the specialist works to the review dates, and some questions wait for the next review."
- §6.4 intro: "What this chapter adds to each stage is its handling content and its entry criteria."
- §6.4.1: "The study plan books all three [preparation, review, clearing actions] for the handling study." "A project may route to maintenance engineering every change that removes or moves a provision agreed at a review: a platform, a padeye, a pull space, a crane staging area or a route."
- §6.4.2: "Nor is the review dropped to hold the schedule."
- §6.4.4: "Access is not removal" paragraph: the valve and pump examples (generic, no values); "each obstruction adds a removal and a reinstatement to every intervention" applies Ch. 1 Rule 5.
- §6.4.7: "Where the vendor design is standard and cannot be changed, the placing of the package is what remains. The 30% review places each package so that its removable parts have a way out." (Claude's link from McLeod's HFE point to handling.)
- §6.5.4: padeye safe working load 1 t (illustrative).
- §6.7: the reach of the loop shortened to a cross-reference to §6.3.2.

**Author input still needed (in addition to the list above)**
- Who chairs the model review, or its handling part? The text gives only Dhillon's description of a review board chairman. [ASK]
- Change control between reviews: does maintenance engineering sign off design changes that touch handling provisions, as Gullo & Dixon §3.11 suggest for maintainability leads? The text gives it as an option ("a project may"). [ASK]
- The opening no longer repeats "the model review cycle is the last point of important feedback"; it is stated once, in §6.3.2, and in the Takeaways.

**Sources to verify (Stage 2 additions)**
- Page numbers for every new citation [CHECK page].
- Dhillon Ch. 2 review cost (Hill 1970), three review stages (Hill 1970; Carter 1978) and chairman (AMCP 706-196, described in the text as a 1976 US defence engineering design handbook [CHECK the exact issuing body]): originals not read.
- McLeod Ch. 5 module walk-through: one operator, early 1990s, as reported by McLeod.
- Considered and not used: Sutton SU17-11-036 (95% of inspection findings from a few hundred observations; secondary, inspection context); McLeod MC15-21-058 (a company's "Green Book"; company and person named in source, not for the book text); Gullo & Dixon GD21-03-078 (maintenance tasks locked in at design freeze), kept for Ch. 1 or §6.4.9 if the Editor wants it.
- Footnotes renumbered in Stage 2: 1 Hill (review cost), 2 McLeod 130 issues (was 1), 3 Dhillon review stages, 4 Nertney & Bullock clearance (was 2), 5 AMCP 706-196 chairman, 6 Stanton 1967 (was 3). References in the Stage 1 list above to "footnote 1/2/3" refer to the old numbers.

## Stage 4 finalise (2026-12-07, GhostWriter): checker findings applied

Draft length after Stage 4: about 10,250 words by `wc` (paragraph-ID comments excluded). Style checker: no findings. `desk.py ids ch06` run.

**Changes made (summary)**
- Attribution of Gullo & Dixon chapter authors corrected: §12.3.5 and §12.1 Franck; §3.3.2, §3.3.3, §3.11 Franck and Meixner; §4.2.2.2 Franck; "Gullo and Dixon" kept only for §5.8 and App. A. Evaluation "state it plainly" removed.
- §3.11 quote: subject now "the product integrated logistics support (ILS) lead and the ILS function leads, maintainability among them" (register GD21-03-068).
- §4.2.2.2: tabletop walk-through now "each failure, how it is corrected, and the tools, equipment and skills it needs" (GD21-04-042).
- Barker §3.6 layout review: now carries the register caveat (operator-specification wording reproduced without a source) and the full trigger (draft plot plans and hazardous area classification drawings).
- Barker §3.5 plot plan check list: "no item on the removal or handling of equipment" checked against the local copy of the full list (references/barker-2017…/ch03, "check list for the checking of all items that must be included on a Plot Plan"): no such item. Kept. Page still [CHECK page]. Note: the list is a drawing-content check list, not a design review check list.
- McLeod Ch. 5 module case: now "one operating company, in the early 1990s, held safety walk-throughs" (MC15-05-023).
- Dhillon chairman (AMCP 706-196): footnote moved to first use (§6.4.3, now footnote 4); second use refers back. Footnotes renumbered: 1 Hill (review cost), 2 McLeod 130 issues, 3 Dhillon review stages, 4 AMCP 706-196 chairman, 5 Nertney & Bullock clearance (now also names Dhillon 1996), 6 Stanton 1967.
- Dhillon 12-member limit now names Hill (1970) in the text; Gullo §2.5.9 now "engineering and logistics elements".
- Removed unsourced claims: "Late reviews still find many problems, but at a higher price"; "at the most expensive point in the project" (now "only shortly before start-up"); "two outcomes are common" (now "the study takes one of two courses"); "The published checklists for layout illustrate the gap" (now "Barker's plot plan check list shows the gap"); "Design reviews held in stages are established practice" (now "Staged design reviews also appear in the maintainability and plant design literature").
- Findings priority (§6.4.5): only "not maintainable as designed" first is stated as method (Ch. 2 §2.4.8); the rest is now an option ("a project may rank the remaining findings in its Mechanical Handling Philosophy, for example …").
- Rule 6: now "the skid specification clause of Rule 6 (§1.2.6)" for skid packages only; lugs, davit sockets and handles asked of any package where the lifting matrix calls for them. Same in §6.4.8, §6.7 and Checklists 6.1 and 6.2.
- "Device list" replaced throughout by "lifting device schedule" (Ch. 2 §2.4.8 term).
- §6.5.3: the 60% entry check now lists all three estimates (motor 450 kg, bearing housing with rotor 700 kg, FV-203 180 kg), consistent with Ch. 2 Figure 2.2 rows. The FV-203 beam-clamp paragraph now cross-refers to §2.4.5 and §2.4.8 instead of restating the rule.
- Checklists: record fields added (Project, Unit, Review date, Model revision, Reviewed by); 30% lines reworded so they can be checked; 60% list gains cable-tray and pull-space lines.
- §6.7: instrumentation added as a feedback target.
- Cross-reference form: "Section N.N" inside sentences changed to "§N.N".
- Long sentences and paragraphs split (§6.3.2, §6.3.3, §6.4 intro, §6.4.2, §6.4.3, §6.4.4, §6.4.5, §6.4.7, §6.4.8, §6.4.9, §6.5.3, §6.7).

**Claude's proposals added or confirmed in Stage 4, now in the text without a marker; confirm or replace**
- §6.3.3: "A design review that does not examine handling can pass designs in which items cannot be removed."
- §6.3.3: "The case shows two things: decisions taken between reviews can undo the provisions of an earlier review, and a review that checks those provisions finds the change before construction." (Claude's reading of McLeod's boom-lift case.)
- §6.3.3: "A model review that checks handling at 30, 60 and 90% can find issues of this kind while they cost a change in the model." (Claude's link from McLeod's operability case to handling.)
- §6.4.5: example ranking below "not maintainable as designed" (rule breaches, then unmet conditions, then details), given as a project option.
- §6.4.7 and Checklist 6.1: "an item whose first-pass crane already exceeds the limit that the project sets in its Mechanical Handling Philosophy is a layout question". The limit itself is not given. [ASK] whether the author has a rule here.
- §6.4.8: "A handling checklist helps keep the review on the full set of questions, whatever was discussed the day before." (Claude's conclusion from McLeod's hypothetical example.)
- §6.4.9: the rating covers the part "together with the hoist and the rigging (Chapter 5)" (cross-reference added; content still Claude's proposal, see Stage 2).
- §6.5.3: 60% estimates motor 450 kg, rotor 700 kg, FV-203 180 kg (illustrative, as Ch. 2).
- §6.6: the "Decisions between reviews" trap now states a consequence (the loss found only at 90%, when the fix costs more).
- §6.7: instrumentation receives instruments, tubing, junction boxes and detectors in a pull space, hook path or removal route.
- §6.8: record fields and the new 60% lines (cable trays clear; pull spaces clear).
- §6.9: Takeaway definitions of entry criteria, as-planned study ("the study as approved for construction") and Mechanical Handling Philosophy ("the project's living document of handling principles and decisions").

**Checker findings not applied, with reason**
- Voice checker, line 221 (rotor 700 kg is "a weight, not an estimate" in Ch. 2): rejected. Ch. 2 Figure 2.2 lists the bearing housing with rotor as "700 kg (estimate)" and FV-203 as "180 kg (estimate)". The source checker's version was applied instead.
- Paragraphs still slightly over 130 words (§6.3.2 first paragraph, §6.4.1 "Between the reviews", §6.4.7 "The state of the design", §6.4.8 "The major issues", 133–136 words): left; each is one idea.
- Short paragraphs (§6.3.3 McLeod "scattered requirements", 34 words; §6.4.7 Sutton paragraph): left, as separate ideas.

## CQA round 1 fixes (2026-12-07, qa/ch06-report.md)

- B1: p027 is restated against McLeod ch21:216–220. Restored: the "access routes, including…" wording, the reason (movement around the site), "it was discovered", the quoted hedge "can quickly … relatively small limits", and "operations had not been consulted". Split into two paragraphs.
- B2: Trap now quotes "in reality can be weak", and fast-tracking is given as an example.
- B3: §4.10 now reads "by the end … can be extracted" (MTO defined). §3.3 now reads "not usually required until detail engineering".
- B4: the operator-specification inference is dropped. Barker's maintenance-access requirement (§3.6) and the use of the plot plan for maintenance reviews (§3.5) are acknowledged. The gap is now confined to the check list.
- B5: fn 3 now cites Hill and Carter for the preliminary review only. In fn 4, AMCP 706-196 is cited only for the configuration-manager statement; the "see footnote 4" pointer is removed from p057.
- B6: Gullo §2.5.9 is now placed in context as MIL-STD-470 task 9, with a verbatim quote.
- S1–S3 applied. S4 (Barker's print year) is left for a book-wide decision.
- M1: p073 now gives only the point needed from Barker's plot sequence, "as cited in Chapter 3". P&IDs no longer occur.
- M2: p110 now uses the Ch. 2 §2.5.3 reasoning: the line crosses the travel path, the stack-up is 3.4 m, and a beam can go neither below nor above the line.
- M3: Ch. 2 §2.5.2 (draft line 422) names "a gate in the handrail" as a davit condition. Only the Figure 2.2 cell omits it. Table 6.1 now cites §2.5.2. **Ch. 2 pickup proposal:** add the gate to the Figure 2.2 PSV-204 conditions cell.
- M4: the SWL basis is held for EIC and the author.
- M5: p021, p039, p073, p083 and p084 are split, as are the new long paragraphs p025, p027, p056 and p110.
- M6: HFE is defined before the quote.

## Pending pickup items (EIC, 2026-12-07)

- p084: Ch. 4 owns the Sutton quote on spacing against crane turning radii. Reduce it in Ch. 6 to "as cited in Chapter 4".
- Ladder rule (author): Checklists 6.2 (60%) and 6.3 (90%) get a new line: "No equipment part carried on a ladder; ladders for bolting access only". Isolation from a ladder is also acceptable (author). Whether fitting a blind counts is still open.
- ~~p053: Ch. 4 owns Dhillon's "people often estimate distance … poorly". Reduce it in Ch. 6 to "as cited in Chapter 4".~~ *(superseded: EIC's third list gives the case to Ch. 6, so Ch. 6 keeps p053 in full)*
- Ladder rule, addition (author, 2026-12-07): "the manual handling limit is 20-25Kg. for isolation as well. if blinds are heavier, ladder is not acceptable". Isolation from a ladder is allowed only where every blind, spade or part handled is within W1 (up to 25 kg); heavier blinds need a platform or another aid. Add this to the ladder line.

## Pickup revision (2026-12-07; EIC unfroze Ch. 6)

- ~~p084/p137 turning radii~~ done: now "as cited in Chapter 4".
- p091 Sutton ladders: Ch. 5 owns this (second owner list). Now "told in Chapter 5".
- ~~Ladder rule + W1~~ done: Checklists 6.2 and 6.3 each have a new line: "No equipment part carried on a ladder; ladders for bolting access and isolation only, and isolation from a ladder only where every blind, spade or part is within W1, up to 25 kg (Chapter 5)".
- Close-copy scan, fixed by paraphrase with hedges kept:
  - p018 Dhillon 1–2%;
  - p027 McLeod case (keeps "it was discovered" and "operations had not been consulted");
  - p028 McLeod pre-start-up;
  - p032 Franck and Meixner ("may apply" kept);
  - p033 Barker §4.10 ("can" kept);
  - p089 Barker §3.3 ("usually" kept).
  The scanner now finds no hits outside the References.

## Terminology unit (2026-12-07)

Author's terminology rulings of 2026-12-07 (MEMORY.md decision log) applied to `draft.md`. Ruling numbers as in the EIC brief: (1) W1 "below 25 kg"; (2) selection by frequency; (3) 3.5–5 t band; (4) lifting beam = below-the-hook spreader only; (5) access for frequent work; (6) CARD [ASK] items.

- p090 (§6.4.9, the job), ruling 4: "a junction box under a lifting beam" → "a junction box under a monorail beam" (a fixed beam in the model, not a spreader).
- p142 (new paragraph after p091), ruling 5: "A reach need found at the 90% review is how a fallback enters the design. Work at one place more often than once a year gets its reach from the design, a fixed platform or another permanent access. Where that need is found only at 90%, too late for the design to provide the reach, a mobile scaffold tower or a boom-type mobile elevating work platform (MEWP) is recorded as the fallback, less safe than a fixed platform. The access hierarchy is set out in Chapter 5." No ranking of scaffolding above a MEWP is implied.
- p126 and p127 (checklists, ladder exception), ruling 1: "within W1, up to 25 kg (Chapter 5)" → "within W1, below 25 kg (Chapter 5)".
- Ruling 2: no contradiction found (p368 "the monorail that the lifting matrix ranked first" describes the worked example; checklist "Space and structure reserved where a permanent device is a candidate" is consistent). Rulings 3, 6: no occurrences.
- Checks: `desk.py ids ch06` (1 ID added, p142); stylecheck: no mechanical findings; copycheck: hits only in References.

## Rulings unit 2 (2026-12-07)

- **p057** (Who attends): "The maintenance engineering team of the engineering, procurement and construction (EPC) contractor presents the study. The client's maintenance engineering team attends as the issuer of the Mechanical Handling Philosophy (§7.1)." (was "Maintenance engineering presents the study").
- **p143** (new, §6.4.4, after p058): "Two maintenance engineering teams, one goal": one discipline, more than one team; client issues the philosophy, EPC respects it, adds project-specific studies and exceptions and carries out the study; the two settle mechanical handling at the reviews, not as opponents; common goal = the sweet point between the cost of the design and the efficiency of maintenance; mechanical handling is the crossroad, as are other maintainability studies that arise. Author's framing kept (common goal, sweet point, crossroad), paraphrased rather than self-quoted. No example invented.
- **p144** (new): `[ASK: anecdote — a case where the client's and the EPC's maintenance engineering found that balance at a review, for a From the field box]`.
- **p066**: added "Where the deviation departs from the philosophy, it is an exception agreed between the client's and the EPC's maintenance engineering teams and recorded in the philosophy (§7.1)."
- **Checklists 60% and 90%** (l.493, l.519): "No equipment part carried on a fixed ladder; one stated exception: …". Model-content lists of ladders (p305-area, l.472, 510, 518, 543) and Sutton's vertical-ladder rule (p091) unchanged: not ladder-rule statements.
- Checks: 2 IDs added (p143, p144); stylecheck "No mechanical findings"; copycheck References hits only.

### Rulings unit 2, addendum (F1 / access fallbacks; EIC on p143)
- **p142**: the 90% fallback is "a mobile scaffold tower or a boom-type MEWP (cherry picker), chosen for the task; the two have different limits and are not interchangeable. The tower can stand on grating and serves work with hand tools only. The MEWP works from grade, and every part handled from its cage is below 25 kg and within the platform load." Trimmed to 126 words.
- **p143**: client's philosophy issued before the project; the EPC writes the project edition on it; framing now given as the author's position per VOICE.md ("In my view, the two teams settle mechanical handling … as partners, not opponents. Both represent one common goal: the sweet point between cost and the efficiency of maintenance. Mechanical handling is the crossroad … The same holds for other maintainability studies that arise during design."). No chat text quoted.
- **p057**: client's team attends "as the issuer of the client's philosophy, on which the project's Mechanical Handling Philosophy is built (§7.1)".

- p143 (CQA return, 2026-12-07): removed the unruled "because every handling solution costs the project once…" clause and "during design"; last sentence now "…and so are other maintainability studies that arise", as in the author's ruling (MEMORY 2026-12-07).
- p143 (CQA): "issues the Mechanical Handling Philosophy" → "issues the client's philosophy" (EIC reading b).
- 2026-12-07 EIC: :84 Barker locator split: §3.6 (maintenance access quote), §3.5 (plot plan used for maintenance reviews, BA17-03-051) (CQA pickup).

## As-built review unit (2026-12-07)

Author's instruction (MEMORY.md decision log, 2026-12-07, "As-built mechanical handling review in the review chapter"): Ch. 6 owns the as-built mechanical handling review; three reasons (1 construction changes, 2 issues the reviews missed, 3 points left open at review, now visible on the built plant and settled there); complementary to the design-stage study and the 30/60/90% reviews, never a replacement. Method text moved here from Ch. 7 §7.5.5 (no duplication); Ch. 7 keeps the life-cycle step and refers to §6.4.10.

**Moved from Ch. 7 (old Ch. 7 IDs retired there, never reused; new Ch. 6 IDs from `desk.py ids ch06`):**

| Old (ch07) | New (ch06) | Content | Change on move |
|---|---|---|---|
| p088 | p149 | "Two checks" → **Reason 1: changes during construction** | Rewritten around reason 1; keeps the two checks ("really built, and built correctly"; "fatal or disruptive"); refers to §7.4.2 and §7.5.4 |
| p090 | p152 | How it is done (walk-down) | "MOC log from Step 4" → "MOC log (§7.5.4) and the list of points carried from the 90% review" |
| p092 | p156 | Table 7.4 caption | Renumbered **Table 6.2** |
| p093 | p157 | Table body (5 categories) | Unchanged |
| p094 | p158 | Resolution | Unchanged (competent-person ref §7.4.3 stays) |
| p095 | p159 | Precedents: Dhillon (MIL-STD-470, AMCP 706-133), Ch. 10 | Unchanged; Ch. 6 now owns these precedents |
| p185 | p160 | Gullo §2.5.11, Franck §12.3.6 quote | Unchanged |
| p096 | p161 | Trial lift | Unchanged |

**New Ch. 6 paragraphs:** p145 heading §6.4.10 The As-Built Mechanical Handling Review; p146 What it is; p147 Complementary, not a replacement; p148 Three reasons; p150 Reason 2; p151 Reason 3; p153 Scope and attendance (from old p088's "every part / permanent device or mobile crane first", plus attendance per §6.4.4); p154 `[ASK: anecdote]` refinery slot (name never written); p155 Recording the findings (reason column; reason 2 → feedback register §7.1.6); p162 What is produced; p163–p167 On Site §6.5.5 After Construction: The As-Built Review (reason 3: trolley route settled, 1.2 m as Fig. 7.2; reason 1: AB-04, told in full in §7.6.3; reason 2: new illustrative AB-07, F-202 davit arc vs pressure gauge, missed because F-202 was confirmed without walk-through; feedback register entry); p168 Back to the Drawing Board "After construction" (reason 2 → feedback register); p169 Checklist 6.4 As-built mechanical handling review.

**Changed existing IDs:** p003 (intro sentence: as-built review complements, does not replace); p005 (Figure 6.1 caption); p006 (Figure 6.1: new As-built row; 90% row ref → §6.4.10); p008 ("4 checklists"); p031 (§6.4.10 as-built, §6.4.11 checklists); p083 (EIC: "the method the lifting matrix prescribes for each removable equipment part"); p094 (§6.4.10 ref); p096 (heading renumbered §6.4.11 Using the Checklists); p100 (§6.5 title "On Site: One Unit Through the Reviews"); p102 ("three model reviews and the as-built review"); p117 ((Chapter 7) → (§6.4.10)); p119 (3 new traps: as-built review used as the study; open points not carried; only the review list walked on site); p123 ((§6.4.10) added); p127 (Checklist 6.3 ref → §6.4.10); p129 (Takeaways: first bullet 4 checklists; as-planned bullet extended with the as-built review, complementary; still 10 bullets).

**Open / for EIC and author:**
- Chapter title "Model Reviews at 30, 60 and 90%" and The Rule (p012) do not name the as-built review; README chapter plan is the orchestrator's. Propose title unchanged, or "Model Reviews at 30, 60 and 90% and the As-Built Review".
- p150 (reason 2) and p151 (reason 3) are method reasoning on the author's three reasons; no external source. "A clearance can also be misjudged in the model" is generic; author to confirm.
- AB-07 (F-202 gauge) is an illustrative On Site finding, not an author case; not added to Ch. 7 Table 7.6 (that table is the P-201A route extract).
- p154 [ASK: anecdote] refinery as-built review, per reason.
- Checks: `desk.py ids ch06` 25 IDs added (p145–p169), 169 IDs; stylecheck: no mechanical findings (two [ASK] markers); copycheck: References hits only.

## As-built delta (CQA return + EIC rulings, 2026-12-07)
EIC ruled over CQA's options on M1/M2/S1: Ch. 6 owns the reasons and the output of the as-built review; Ch. 7 keeps only the life-cycle step.
- EIC 1, title: p001 is now "6 Model Reviews at 30, 60 and 90%, and the As-Built Review". p012 (The Rule) gets one sentence: "After construction, the as-built review checks the built plant against the study." p003, Figure 6.1 (p006), p008, Checklist 6.4 (p169) and Takeaways (p129) already include the as-built review, so they are unchanged.
- M2 (EIC override): p162 "What is produced" STAYS as Ch. 6's statement of the output. p146 no longer sends the output to Ch. 7. It now ends "Its output is set out below. Its place in the life cycle, and how the as-built study is then carried into handling work instructions and the CMMS, are set out in Chapter 7 (§7.5.5, §7.5.7 and §7.5.8)." Headings checked: §7.5.5 As-Built, §7.5.7 Work Instructions, §7.5.8 CMMS. Also trimmed "in the plant as it now stands" (127 words).
- EIC 2: p150 rewritten. The concrete mechanisms (an item confirmed without a walk-through, a misjudged clearance) are now introduced by "For example". "Finds what … did not" becomes "can find". "An obstruction overlooked among the details added late" is removed. p151 now opens on the author's reason 3 ("unclear at review and can already be seen, and settled, on the built plant"), and its cases are introduced by "For example". The attendee-disagreement case and "not by argument" are removed (not in the author's reasons). Neither paragraph says "often" or "in most projects", and neither gives a statistic.
- EIC 3: AB-07 is marked illustrative in the §6.5 way. p164 adds "like all findings in this example, they are illustrative" (matching p102), and p167 reads "AB-07 (illustrative)".
- S2: p166 drops the AB-04 figures (1.3 m, 0.9 m, 0.5 m). It now reads "too low for the motor on its trolley", with "Its clearances and its construction history are given in Chapter 7 (§7.6.3)."
- IDs: 169, no duplicates; none added or retired.

## New-direction unit (2026-12-08, GhostWriter)

Backup before the unit: scratchpad `ch06-pre-newdir.md` (169 IDs). After: 179 IDs, no duplicates. Literature digest prose cut to end-of-sentence citations (author-year in the text, as in Ch. 5; the register IDs behind them are listed under "Register IDs behind the citations in the draft" above and still apply to the kept citations). EIC rules of 2026-12-08 applied: no non-author `[CHECK]`; textbook relations unflagged (none added); survey of a built plant pointed to Ch. 5 §5.3.3 (D47), not retold; Barker compressor rods at §3.6; E-205 bundle 6.0 m, pull space 8.7 m (Eq. 8.1); cherry picker "only from road level" (author ruling); Eq. 5.1 with the hoist-rating floor (PE-201A: max(725, 1,000) = 1,000 kg).

### Critique and task → ID

| Item | IDs | Change |
|---|---|---|
| Critique #5: cable trays twice in Checklist 6.2 | p183 (C6.35), p119, p084 | The two 6.2 lines merged into C6.35; the Trap points to §6.4.8, where the main trays are checked (p084); the rule itself stays with Chapter 1, Rule 5. Ladder line kept once per stage form (C6.47, C6.62). |
| Critique #6a: AB-06 / laydown zone used for storage class | p157, p149, p164, p197 (C6.83), figures/ch06-3.md | Table 6.2 class "Built incorrectly, or not kept free" (EIC approved); p149 and p164 class the storage case so; matches Ch. 7 Table 7.6 (AB-06 "Built incorrectly"). Ch. 7 not edited; Ch. 7 may extend its label at its next unit. |
| Critique #6b: Reason and Owner columns | p155, p199 (C6.85) | Already required in Ch. 6; no change. |
| Critique #8a: access rule repeated | p142, p190 (C6.67) | Restatement replaced by pointer to §5.4.2.1 and §5.4.3.1. |
| Ladders | p091, p183 (C6.47), p190 (C6.62) | Pointer to §5.4.3.2; Sutton's ladder sentence removed. |
| Seven phases | p052 | Pointer to Chapter 1, Table 1.1. |
| Matrix / W1 | p080, C6.47, C6.62 | Pointers to Chapter 2; "below 25 kg, W1". |
| MOC and other abbreviations | p006 (MOC), p057 (EPC), p092 (SWL), p102 (PSV), p146 (CMMS written out) | MOC expanded at first use in Figure 6.1. HFE, ILS, MTO, MEWP, AMCP no longer used. |
| As-built review single home | p145–p162 | Kept; three reasons, "complementary, never a replacement" kept. Precedent digest p159/p160 folded into p161. |
| p143 and sweet point / crossroad | p143 | Kept; Revision A as the EPC project edition and the pen Revision A–D added per the philosophy-owner ruling. |
| Padeye P-201A neutral (D16) | p110, p141, p111, p063, p202 | "Fixed lifting point (class C1) at each pump, positioned so that each part hangs plumb (D16)"; position and height pointed to Chapter 2 (Eq. 2.4). |
| Eq. 5.1 with hoist floor | p092, p202, p190 (C6.63) | Larger of part + hoist + rigging and the hoist rating; PE-201A 725 kg vs 1,000 kg → 1 t. |
| Cherry picker from road level | p142 | "works only from road level". No other cherry picker, MEWP or man-basket wording with "grade" in Ch. 6. |
| Feasibility (Eq. 3.1) | p141, p165 | Trolley route 1.5 m (Eq. 3.1), was 1.2 m; matches the Ch. 7 handling work instruction example ("1.5 m wide (Eq. 3.1)"). |
| E-205 dimensions | p105, p111 | Bundle 6.0 m; pull space 8.7 m (Chapter 8, Eq. 8.1). |
| Empty [ASK: anecdote] slots | p144, p154 retired | Already on chapters/author-asks.md list A as A14 and A15. |
| Checklists as forms | p125–p127, p169 + p174–p201 | Four forms: header, Y/N/NA rows (C6.1–C6.89), part × check grid, open items, sign-off (client and EPC maintenance engineering). |
| Figures | p005, p170, p173 | Specs figures/ch06-1.md, ch06-2.md, ch06-3.md. |
| Equations | — | None added: no relation in this chapter carries the idea better than the forms; the chapter applies Eq. 2.4, 3.1, 5.1 and 8.1 of their owning chapters. |

### IDs against the backup

- Kept (146): all others, including p137 (restored as a short pointer after a trial cut).
- Retired (23): p017, p018, p019 (Franck milestone quote, pause-point cost, Dhillon 1–2% and footnote), p026 (merged into p025), p028, p029 (McLeod 130 issues and footnote), p032, p033, p034 (staged-review digest, Barker MTO, footnote), p043 (PDR review items), p049 (footnote), p058 (merged into p057), p095 (footnote), p133 (merged into p021), p134 (merged into p039), p136 (Dhillon intermediate review), p138 (merged into p025), p139 (merged into p027), p140 (review team digest), p144 and p154 (empty anecdote slots), p159, p160 (precedents, folded into p161).
- New (33): p170 (Figure 6.2), p171 (how a finding is written), p172 (checks from practice), p173 (Figure 6.3), p202 (90% rating, split from p114), p174–p201 (form blocks).

### Open author markers (gate list)

- p141: "(D16)" — one padeye or two; wording neutral.
- p025: pointer to Chapter 5 §5.3.3 (the survey, D47); no marker in Ch. 6.
- p171 `[CHECK: author, finding format]` — new, needs a D number: the finding sentence pattern, one row per design case for identical units, one number from review to proposal (practice documents U1-027/028/029/097).
- p172 `[CHECK: author, 60% checks from practice]` — new, needs a D number: roof span or hatch on the lift line and frame stability with spans removed; lifting points on enclosure panels; spared pair removable with the other running; rated crane pad with clear slew, one-side-only case (U1-056, U3-059/063/065/066, U4-051, U2-007/075, U3-008).
- Earlier Ch. 6 asks 6.1–6.8 (author-asks, Ch. 6 table) stand; they carry no marker in the text.

### PE-201A geometry, for the Ch. 2 rework

Paragraphs that touch the P-201A lifting point: p063 (Table 6.1, 60-07: tray "under the rack beam, between the lifting point and the motor"; action "upper tier of the rack"), p110 (12 in line at 3.0 m crossing the monorail travel path), p111 (same tray), p141 (C1 at each pump, D16, Eq. 2.4 pointer), p202 (SWL 1 t), p165 (route width), figures/ch06-3.md (symbol only). If Chapter 2 raises the point to a structural beam with lifting points, 60-07's "upper tier" action and p110 need re-reading.

## Restructure 2026-12-08 (template change)

Template change (VOICE.md, Chapter template, author 2026-12-08): the opening section is named after the output and absorbs "The Rule"; every heading has at least 4 paragraphs, short subsections merged, never padded. Pattern: Ch. 1.

New outline:
- 6.1 The Reviews at a Glance (Figure 6.1, p008–p010, then the rule statement p012)
- 6.2 Why Bother (no subsections)
- 6.3 How We Get There (intro p031, Figure 6.2, then p097–p099 on using the checklists)
  - 6.3.1 Step 1: Fix the Reviews in the Study Plan
  - 6.3.2 Steps 2 and 3: Check the Entry Criteria and Prepare the Study
  - 6.3.3 Step 4: Walk the Removals in the Model
  - 6.3.4 Steps 5 and 6: Record the Findings and Close the Review
  - 6.3.5 The 30% Review: Shaping the Design
  - 6.3.6 The 60% Review: Fixing the Major Issues
  - 6.3.7 The 90% Review: Details, Final Approval and the As-Planned Study
  - 6.3.8 The As-Built Mechanical Handling Review
- 6.4 On Site: One Unit Through the Reviews (intro: the unit, p102, Figure 6.3)
  - 6.4.1 At 30%: Design Orders
  - 6.4.2 At 60%: Major Issues
  - 6.4.3 At 90%: Details and Approval
  - 6.4.4 After Construction: The As-Built Review
- 6.5 Traps; 6.6 Back to the Drawing Board; 6.7 Checklist; 6.8 Takeaways; References

Old → new section map:
§6.1 → §6.1
§6.2 → §6.1
§6.3 → §6.2
§6.3.1 → §6.2
§6.3.2 → §6.2
§6.3.3 → §6.2
§6.4 → §6.3
§6.4.1 → §6.3.1
§6.4.2 → §6.3.2
§6.4.3 → §6.3.2
§6.4.4 → §6.3.3
§6.4.5 → §6.3.4
§6.4.6 → §6.3.4
§6.4.7 → §6.3.5
§6.4.8 → §6.3.6
§6.4.9 → §6.3.7
§6.4.10 → §6.3.8
§6.4.11 → §6.3
§6.5 → §6.4
§6.5.1 → §6.4
§6.5.2 → §6.4.1
§6.5.3 → §6.4.2
§6.5.4 → §6.4.3
§6.5.5 → §6.4.4
§6.6 → §6.5
§6.7 → §6.6
§6.8 → §6.7
§6.9 → §6.8

Retired heading IDs (never reuse): p011 (The Rule), p014, p020, p024 (Why Bother subsections), p046 (Step 3), p068 (Step 6), p096 (Using the Checklists), p101 (The Unit). No content paragraph retired; no ID added (173 markers, was 181).

Moves: p097–p099 (Using the Checklists) moved from the end of old §6.4 into the new §6.3 intro, after the Figure 6.2 caption (merged into the parent; the as-built section was the only neighbour and is unrelated).

Wording fixes (run-in labels replace "**What is done.**" where a step heading was cut or merged):
- p041: "**What is done.**" → "**Step 2: check the entry criteria.**"
- p047: "**What is done.**" → "**Step 3: prepare the handling study for the review.**"
- p061: "**What is done.**" → "**Step 5: record each finding with an owner.**"
- p069: "**What is done.**" → "**Step 6: close the review and revise the study.**"
- Headings renamed: p004 "Where We End Up" → "The Reviews at a Glance"; p040 → "Steps 2 and 3: Check the Entry Criteria and Prepare the Study"; p060 → "Steps 5 and 6: Record the Findings and Close the Review".

[ASK] added: none.

Headings still under 4 paragraphs:
- §6.1 The Reviews at a Glance: 3 prose paragraphs (p008–p010) plus Figure 6.1, its note p007 and the rule statement p012. No neighbour to merge without pulling in the chapter intro (p002–p003); same shape as Ch. 1 §1.1. Left for the orchestrator/author.
- §6.4 intro (p102 + Figure 6.3): parent intro, subsections carry the content.
- Exempt: §6.5 Traps, §6.6 Back to the Drawing Board, §6.7 Checklist, §6.8 Takeaways, References.

For the central § remap (not changed here, per instruction):
- p031 reads "Sections 6.4.7 to 6.4.9 ... Section 6.4.10 ... and §6.4.11 the use of the checklist forms". The ranges use "Sections"/"Section" without §, so a §-only remap may miss them (→ 6.3.5 to 6.3.7, 6.3.8). "§6.4.11" maps to §6.3, the section p031 itself sits in; that clause needs rewording by hand (e.g. "and the checklist forms are used as set out below").
- p039 "The case in §6.3.3" (old numbering) maps to §6.2; correct, but note that the old §6.3.x numbers collide with new §6.3.x numbers, so the remap must run old→new in one pass.

Checks: stylecheck flags identical to before (only line numbers shifted); paragraph-text diff against the pre-restructure backup shows only heading lines and the four run-in labels changed.
