# Ch. 1 — Design for maintenance as a philosophy — Notes

Open questions, sources and `[CHECK]` items for this chapter. Open questions from the brief are settled in the section plan.

## Open questions

_See "Open questions for the author" in `brief.md`._

## [CHECK] items

- ~~CII Design for Maintainability publication: exact title and year.~~ Resolved (research round 1): CII RT-142, RS142-1 *Design for Maintainability: Improving Project Return on Investment* (1999), with guidebook IR142-2 [S]. See `research.md`.

## Sources used

Dhillon 1999 (Ch. 1, Ch. 8), Gullo & Dixon 2021 (§1.2, §2.3, §4.1), Blanchard et al. [B, not read]. Register items: `extracts.md`.

- [CHECK] Ch. 1 §1.1.1: typical design life of an onshore process plant to quote ("thirty years" is a placeholder).
- [CHECK] Ch. 1 §1.1: review stages per rule in Figure 1.1, owners of rules 6 and 9.
- [CHECK] Ch. 1 full rewrite (2026-12-06): ~~Mondeo generation/years~~ (obsolete: car unnamed, N-0012); automotive service-procedure wording; API 610 nozzle loads (edition); isolation standard/company practice for positive isolation; Blanchard et al. edition; skid clause wording; all values in the 1.6 two-pump skid example (proposed, not the author's).

## Open items moved out of the draft (2026-12-07, before review 2)

The draft is kept clean for reading. These items are no longer marked in the text but are still open.

**Author input needed**
- §1.3.3 The Plant Version: your own story, in first person: a pump that could not come out of its skid without unbolting half the piping. What happened, how long it took, what it cost, what the design should have done. (Section heading removed until the story exists.)
- §1.2.7 Rule 7, From the field box: a job where the piping dropped or hung on the flanges once the item was out.
- §1.2.9 Rule 9, From the field box: a blinding point that could not be reached safely, or a flange carrying piping weight during blinding.
- §1.2.9: preferred term: spade, spectacle blind, or both (text currently says "spades or spectacle blinds").
- §1.6.3: should the vendor's first design also show the cable tray blocking pump B's way out (Rule 5)?

**Claude's proposals, now in the text without a marker; confirm or replace**
- Figure 1.1: owners of Rule 6 (package engineering, skid vendor) and Rule 9 (piping, process).
- §1.1: "design life" is used without a number; give a typical figure if you want one quoted.
- §1.2.1: wording of the automotive comparison (service procedure defined during vehicle design).
- §1.2.6: wording of the sample skid specification clause.
- §1.2.9: positive isolation by blinding "on most process systems": standard or company practice to cite.
- §1.6 two-pump skid: **every value is Claude's illustration, not the author's**: 1.8 t per set, motor 0.6 t, 6 in / 4 in nozzles, 6 m × 3 m skid, 5 m headroom; spool weight (stated only as "allows handling with a chain block"); crane size and radius (not stated).
- §1.6.1: Figure 1.2, skid layout sketch, to be drawn (placeholder removed from text).

**Sources to verify**
- Blanchard, Verma & Peterson, *Maintainability*: edition, year and section cited in §1.5.3. Research round 1 gives Wiley, **1995**, taken from the reference lists of Gullo & Dixon and Dhillon [B], so the book itself has not been read. The year is probable; the section cited in §1.5.3 is still unverified.

## Dhillon 1999: handling-related considerations (added 2026-12-07)

Source: B. S. Dhillon, *Engineering Maintainability*, Gulf, 1999. Local text in `references/dhillon-1999-engineering-maintainability/`. The book is US and defence-oriented, and its numbers are imperial and from 1999. Use it as a citation and an argument, never as design values; current standards govern. Items marked *(Claude's link)* are my reading of how the point applies to process plant, not Dhillon's words.

- **Definition (Ch. 1, "What is maintainability?").** Maintainability is the measures taken during development, design **and installation** that reduce maintenance, man-hours, tools, logistic cost, skill levels and facilities. "Installation" is the useful word for us: layout is part of maintainability. **Decided (author, 2026-12-07):** Dhillon's definition replaces DoD 5000.40 in p038. The sentence after it about *installation* is Claude's.
- **Maintenance vs maintainability (Ch. 1).** "Maintenance is the act of repairing or servicing equipment. Maintainability is a design parameter intended to minimize repair time." The same section gives maintenance engineers the job of making sure the design reflects the user's maintenance needs. That supports the settled decision that maintenance engineering does the MH study (§1.5.4). It also confirms the "Dhillon 1999" pointer in REFERENCES.md.
- **"No other parts removed" (Ch. 1, aircraft factors).** One design goal is "to provide access to failed parts that does not require removing other parts". This is Rule 5 in Dhillon's words. **Done (author, 2026-12-07):** cited in footnote [^2] in p109.
- **Accessibility alone is not enough (Ch. 5, Accessibility).** Dhillon says easy access to an item does not by itself make maintenance easy or cheap. This supports Rule 2's "reached **and removed**". A 1976 US Army handbook, quoted there, calls gaining access probably the second most time-consuming maintenance activity after fault isolation. Usable as a short quote.
- **Typical design errors (Ch. 5, last section).** Two errors are our skid case: removable items that cannot come out without dismantling the whole unit or removing other parts, and low-reliability parts placed under other parts. The checklist in the same chapter adds large parts and structural members that block access to other parts. These support §1.4 (Why it keeps happening) and §1.7 (Traps).
- **Cost (Ch. 8, Introduction).** Three statements:
  - operation and support costs can reach 75% of life cycle cost;
  - support costs can reach 10 to 100 times the procurement cost;
  - 60–70% of life cycle cost can be locked in by the end of preliminary design.

  **Decided (author, 2026-12-07):** the text gives 75% as the author's own estimate, and footnote [^1] in p012 cites both Dhillon (60–70%) and Gullo §4.1 (about 85%). Do not confuse this with Dhillon's other 75%, which is the operation and support share of life cycle cost.
- **Downtime components (Ch. 1, Fig. 1-1).** Downtime is split into logistic, administrative and active repair time. Active repair time is "largely determined by the equipment's built-in maintainability characteristics". *(Claude's link)* Waiting for a mobile crane or for scaffolding is downtime caused by the layout, not by the repair. The author should decide which of Dhillon's categories it belongs to before we use this.

## House style findings (2026-12-07, first run of `tools/stylecheck.py`)

The draft is with the author for review, so nothing has been changed. Under the house-style rule, numbers from 4 up are written as numerals:
- line 57: "nine rules", "The first five", "The last four" → "9 rules", "The first 5", "The last 4";
- line 147: "a five-minute roadside task" → "a 5-minute roadside task";
- line 189: "eight factors" (twice) → "8 factors".

Spelling: British throughout, except "part standardization", which quotes Gullo's term and is kept. There are no contractions, footnote problems or leftover markers.

## Research context

Web research round 1 (2026-12-07) is in `research.md`, which opens in the audit tool's **Research** tab. Its evidence tags: **[V]** verified against the primary source; **[S]** read once, so treat it as `[CHECK]`; **[B]** cited in Gullo & Dixon or Dhillon but not read. Its "Author's practice: mh_navis" section is the author's own working method, not a citation. Client-typical thresholds in it are not book rules until the author confirms them.

Cross-links found while merging:
- **Regulatory backing for Rule 2 and Rule 3 [V].** Havtil Facilities Regulations §13 (offshore) and TOR §11 (onshore) require materials to be handled by mechanical systems "to the extent possible". A regulator saying the same thing as the opening.
- **Normative definition [S].** IEC 60300-3-10:2025 replaces the 2001 edition and also defines maintainability. The draft now uses Dhillon's definition (author, 2026-12-07); IEC is the current standard to cite if a normative definition is ever wanted.
- **Incident share [S].** Havtil reports that about 35% of the incidents it followed up in 2022 involved cranes, lifting and dropped objects. This is a possible figure for §1.3 or §1.4, but read the Havtil page before citing it.

## McLeod 2015: handling- and maintainability-related considerations (added 2026-12-07)

Source: R. W. McLeod, *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*, Gulf Professional Publishing, 2015. Local text in `references/mcleod-2015-designing-for-human-reliability/`. McLeod was an oil company's global discipline lead for human factors, and the book is written for oil, gas and process. He mostly writes about operators, but his cases and his project arguments also apply to maintenance and handling. Standards he quotes (NORSOK S-002, ISO 10438) are quoted from the editions current in 2015; check them against the current editions before citing. Items marked *(Claude's link)* are my reading, not McLeod's words.

- **"Designing for but not with" (Ch. 5, The project perspective).** Projects avoid CAPEX on features they hope to fund later from OPEX: they leave space for access platforms but do not build them. At one major facility, soon after first full production, the head of maintenance commissioned an HFE survey to put back the platforms and access ways removed during the project to save CAPEX. This is a published case of the CAPEX/OPEX trade in the opening.
- **Why projects cannot take the life-cycle view (Ch. 21, Characteristics of capital projects).** Oil and gas projects can rarely trade the capital cost of a design feature against 30–40 years of operational benefit. Funding the full life cycle from CAPEX would make many projects unviable. This is the mechanism behind §1.4 (Why it keeps happening).
- **The vendor problem (Ch. 21).** Much project content is vendor-supplied, more or less "off the shelf", with little chance to influence its design. Often the only real input left is where the vendor unit sits in the layout. This supports Rule 6 (the skid clause must be in the specification) and Rule 3 (the way out is decided by layout).
- **Goal-oriented vs prescriptive requirements (Ch. 21, The nature of human factors' requirements).**
  - McLeod quotes the NORSOK S-002 requirement that all work areas give "safe and easy access for operation, inspection, readings and maintenance". He points out that a supplier cannot know what "safe and easy" means in engineering terms.
  - S-002 separates prescriptive requirements (dimensions given in advance) from goal-oriented ones, which need a study to turn them into prescriptive ones.
  - *(Claude's link)* That is exactly what the MH study does for maintenance access: it turns "safe and easy access for maintenance" into a removal method, a lifting point, a crane position and a route for each item. A strong framing for §1.5.
- **Maintenance knowledge must sit next to design (Ch. 21, "What needs to go right?", element 3).** Close integration between the people delivering HFE input and the people with operations and maintenance experience. This supports the settled decision that maintenance engineering does the MH study.
- **Cost evidence (Ch. 5), all secondary reports cited by McLeod:**
  - Brand & Rensink (2002, an operator's Dutch refinery and chemicals complex): HFE saved 0.25–5% of project CAPEX and 1–10% of engineering hours, and reduced operating costs by an estimated 3–5%.
  - Antonovsky et al. (2010): 38 oil and gas maintenance staff interviewed. "Design and maintenance" was a factor in 71% of the maintenance failures. McLeod's example is a pump at the bottom of a 30 m drop, hard to inspect, repair and test.

  Cite McLeod and the original. These are candidates for §1.3 or §1.4. RES (2026-12-07) found the originals:
  - Antonovsky et al., *Human Factors* 56(2), 2014, whose abstract confirms the 79% and 71% figures; cite this version;
  - Brand & Rensink, *Hydrocarbon Processing*, Dec 2002, which exists but whose body was not read.

  See `research.md`.

## Barker 2017: handling-related considerations (added 2026-12-07)

Source: G. B. Barker, *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*, Gulf Professional Publishing, 2017 (identified by RES). Local text in `references/barker-2017-plant-layout-and-piping-design/`. It is the layout designer's view (plot plans, equipment, piping), ASME B31.3-based, with US and metric units. The figures are not captured, so only the text and tables are available. Its numbers are typical practice of one author, not a standard: cite them as "typical" and keep project or client values separate. Items marked *(Claude's link)* are my reading.

- **Grade-mounted vs elevated compressor (Ch. 8, §8.10).** Grade-mounted: suction and discharge piping enter from the top and must be removed before maintenance of a horizontally split casing. Elevated, with a condensing turbine: the piping and exhaust stay in place. Elevated costs more CAPEX but gives shorter downtime over the plant's life. A clean, citable CAPEX vs OPEX example from the layout side, which also illustrates Rule 7 (piping stays).
- **Who wants what (Ch. 4, Life cycle costs).** Barker lists the conflicting goals in an LCC comparison: project engineers want minimum capital, accounting maximum NPV, production maximum uptime, maintenance engineers minimum repair hours. Fits §1.4 (ownership).
- **His definition of maintenance engineering is narrower (Ch. 4).** Barker calls maintenance engineering "the tactical task" of quickly restoring failures, and reliability engineering the strategic task. *(Claude's link)* This is narrower than the book's use, where maintenance engineering also owns the MH study at design stage. Worth one sentence in §1.5.4 to say so, if the author wants it. Do not adopt Barker's definition.
- **Layout review with operations (Ch. 3, §3.6).** After the draft plot plans, a layout review is held with client operations, the design team and the project engineer. Maintenance is not named. *(Claude's link)* A gap the book fills.

## Sutton 2017: handling-related considerations (added 2026-12-07)

Source: I. Sutton, *Plant Design and Operations*, 2nd ed., Gulf Professional Publishing, 2017 (ISBN 978-0-12-812883-1; edition confirmed by RES). Local text in `references/sutton-2017-plant-design-and-operations/`. It is a broad process-safety and operations handbook, US-oriented (OSHA, API), with typical values given as guidance ("site-specific analysis should be carried out"). Items marked *(Claude's link)* are my reading.

- **Layout is decided early and is expensive to change (Ch. 2, Layout).** Major items are hard and expensive to relocate once installed, so all disciplines plus construction, operations, **maintenance** and HSE must coordinate early. A 3D model should be built as early as possible, so that everyone can "walk through" the facility as if operating and maintaining it. This supports the drawing-board message and the model reviews (Ch. 6).
- **Minimum dismantling (Ch. 2, Piping).** "Removal or replacement of equipment should be possible with a minimum dismantling of piping." This is Rule 5 and Rule 7 in one sentence from a layout handbook, citable alongside Dhillon.
- **Build without lifting over live plant (Ch. 2, Layout).** It should be possible to build a unit without lifting heavy items over operating equipment and piping. *(Claude's link)* The same logic applies to every later maintenance lift, not only construction.

## Stewart & Lewis 2012: handling-related considerations (added 2026-12-07)

Source: M. Stewart & O. T. Lewis, *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*, 1st ed., Gulf Professional Publishing, 2012 (ISBN 978-0-12-397016-9; identity and completeness confirmed by RES). Local text in `references/stewart-lewis-2012-heat-exchanger-field-manual/`. A training-course style field manual for upstream oil and gas, written in bullet notes, US units, ASME VIII and TEMA. Figures (photos) were lost in conversion. Items marked *(Claude's link)* are my reading.

- **Selection criteria (Ch. 2, Configuration Considerations; Heat Exchanger Selection).** "Problems of cleaning" is listed as a configuration criterion next to fluids, corrosion and pressure drop. The selection guidelines say not to make capital cost the sole criterion, and: "the vendor knows his product but he knows only as much about the application of his product as the customer conveys to him". *(Claude's link)* Supports Rule 1 (maintenance method first) and the case for putting handling requirements into the vendor specification.
- **Type choice fixes what can be maintained (Ch. 2, Fixed Tube Sheet / U Tube / Floating Head).** Fixed tube sheet: cannot clean or inspect the shell, cannot replace the bundle. U-tube: bundle replaceable, tubes cannot be cleaned mechanically. Floating head: both sides cleanable, at least 25% more cost than fixed. *(Claude's link)* A clean example that the handling need (bundle pull or not) is decided by the type, before layout.
- **Handling damage (Ch. 3, Damage to Tube Sheet Gasket Area; Bent Partition Brace).** Mechanical damage to gasket seats "usually occurs when channel covers are being removed or reinstalled in the field" and is "a result of handling"; bent partition braces are "often caused by rough handling". *(Claude's link)* Supports "every removal is two jobs" (Rule 5): each removal and refit is also a chance to damage the item.
- **Design out a removal (Ch. 3, Channel Cover Alteration).** Back-flush nozzles were added to 5 in (125 mm) thick channel covers so that fouled tubes can be cleaned "without removal of the channel cover". *(Claude's link)* A design-for-maintenance example where the best handling solution is not to lift at all; it needed engineering calculations as an alteration, which is cheaper to do in design.

## Editor review of CQA's Ch. 1 report (2026-12-07), for the next pickup

The draft is out for author review, so nothing was changed in it. CQA's full report: `qa/ch01-report.md`. I re-checked each finding against the sources. My verdicts:

**Confirmed, to fix at pickup:**
- ~~**X1 (p113, footnote 1):** the hedge was dropped. Dhillon (1999, Ch. 8) says "60% to 70% of the projected life cycle cost can sometimes be locked in by the completion of the preliminary design phase". Fix: "Dhillon reports that 60–70% of projected life cycle cost can sometimes be locked in by the end of preliminary design".~~ Done 2026-12-07.
- ~~**M2 (footnote 2, Rule 5):** the quote comes from Dhillon's list of aircraft maintainability factors, which he cites to SAE, *Reliability, Maintainability, and Supportability Guidebook* (1990, G-11). Fix: "Dhillon, citing SAE (1990), states the design goal …". Add SAE 1990 to REFERENCES as [B].~~ Done 2026-12-07 (footnote p114 and the chapter's References list p103). REFERENCES.md is outside the chapter: EIC to add SAE 1990 as [B].
- ~~**X3 (p045):** "Blanchard and colleagues treat maintainability as part of the design from the earliest concept stage" summarises a book we have not read ([B]). Cut it, or mark it [CHECK] until a copy is read.~~ Done 2026-12-07: sentence cut. Blanchard et al. is now uncited in the text but kept in the References list (p103); EIC to decide whether to drop the entry or restore a citation once the book is read.
- ~~**X4 (p045):** "a problem the general literature barely covers" is unsupported, and partly contradicted by Barker's device table, Sutton and NORSOK R-002 Annex B. Proposed wording: "a problem the maintainability literature treats only in passing", to be confirmed or adjusted when LITERATURE.md (RES's gap analysis) is done.~~ Done 2026-12-07 with the proposed wording; consistent with LITERATURE.md A2 (principles generic, none stated as a handling rule for a process plant). Still to be confirmed by the author.
- ~~**M3/M4:** Takeaways has 11 bullets (VOICE allows 6–10), and the output (the principles sheet) is bullet 10 instead of bullet 1. Fix: merge two bullets and move the output first.~~ Done 2026-12-07.
- ~~**M5/M6:** define CAPEX, OPEX, FEED and LED at first use. Takeaways must not use terms they do not define ("Mechanical Handling Philosophy", "the 90% model review").~~ Done 2026-12-07.
- ~~**M7:** use **reinstatement** throughout (MEMORY: "Every removal is two jobs (removal and reinstatement)"). Replace "reinstallation" in p045, p064 and p090 and in the Traps.~~ Done 2026-12-07.
- ~~**M8:** "maintenance crews" → "maintenance operatives" (MEMORY Terminology) in p029 and p035.~~ Done 2026-12-07.
- ~~**M9:** one cross-reference form throughout, as in VOICE.md ("see 2.4, the lifting matrix").~~ Done 2026-12-07 for internal section references (p007, p009, p043, p097); chapter references keep "(Chapter N)".
- ~~**M10:** p012 is 155 words, against VOICE's 80–130. Split it.~~ Done 2026-12-07 (p012 + new p115).

**Overruled:**
- **X2 (p029, "sold millions", "well-known manufacturer"):** this is the author's own anecdote. His review note says "a famous brand that made millions of a mixer"; no brand is named. Keep it.
- **M1 (p038):** the draft pairs *maintainability* with *maintenance engineering*, which matches Gullo & Dixon's own §2.3 heading, "The Difference Between Maintainability and Maintenance Engineering". No change.

**For the author:**
- **M11, voice:** the draft has no "you", one "we" (inside a quote) and about 111 passive constructions. VOICE.md (:51, :83) says to keep "I", "we" (the design team) and "you" (the reader) and to avoid the detached third person. MEMORY (2026-12-07) asks for a non-conversational register in the tone of Gullo & Dixon. Which do you want? Every later chapter will copy the answer, so VOICE.md must be updated to match.


**Author decisions after the Editor review (2026-12-07):**
- M11 settled: the **Gullo & Dixon register** (impersonal technical prose, "I" only for the author's position and anecdotes, passive acceptable). Ch. 1's register stands; no rework for voice.
- **Laydown zone** is the fixed term. ~~At pickup, replace "laydown area" at draft lines 36,78,224,261.~~ Done 2026-12-07.
- **Shutdown** is the term ("turnaround" as a synonym once). ~~Check the draft at pickup.~~ Done 2026-12-07: no "turnaround" in the draft.
- Ch. 1 target raised to 16–20 pages (250–300-page book). The draft (about 14.4 pages) is now below target. Do not pad it; depth comes from the review.

## Pending pickup items (EIC, 2026-12-07)

- ~~Gullo & Dixon §1.3 (p162): accountability split across departments. Ch. 1 owns the case. Restore the source's hedge "may" (found in the Ch. 7 fidelity pass).~~ Done 2026-12-07 in Ch. 1 p034.

## Pickup revision (2026-12-07)

One revision under the Editor's unfreeze. No author decision of review round 2 (N-0004–N-0015) or later (75% own estimate, Dhillon definition, Gullo & Dixon register, mixer as author's anecdote) was changed.

- **X1, p113:** footnote 1 now "60–70% of projected life cycle cost that can sometimes be locked in by the end of preliminary design (Dhillon 1999, Ch. 8)".
- **M2, p114 + p103:** footnote 2 now "Dhillon, citing SAE (1990) in a list of aircraft maintainability factors, states the design goal …". SAE (1990) *Reliability, Maintainability, and Supportability Guidebook*, G-11, added to the chapter's References list (p103). REFERENCES.md not touched (outside the chapter).
- **X3, p045:** Blanchard sentence cut.
- **X4 + M7, p045:** "a problem the general literature barely covers: the removal and reinstallation of heavy items" → "a problem the maintainability literature treats only in passing: the removal and reinstatement of heavy items".
- **M3/M4/M5, p101:** Takeaways reduced from 11 to 10 bullets. The principles sheet is now bullet 1, described in the bullet itself (no "Mechanical Handling Philosophy"). "Every item has a defined way out" and "Unknown frequency is no reason to omit access" merged. CAPEX/OPEX spelled out as capital and operating expenditure. "After the 90% model review" → "After the last model review of the design, at 90% completion".
- **M6:** CAPEX and OPEX defined in p002; FEED in the Figure 1.1 caption p005 ("front-end engineering design, FEED"); LED in p027 ("light-emitting diode (LED) lamps").
- **M7:** "reinstallation" → "reinstatement" in p064, p090 (step 4), p094 (Traps, pipe supports) and p045.
- **M8:** "maintenance crews" → "maintenance operatives" (p029); "a maintenance crew finds" → "maintenance operatives find" (p035).
- **M9:** "(§7.1)" → "(see 7.1)" in p007 and p097; "Section 1.2 explains each rule." → "Each rule is explained in 1.2, The Rules." (p009); "The rules in Section 1.2" → "The rules (see 1.2)" (p043).
- **M10:** p012 split after "different for every item."; the valve/pump sentence and the 75% estimate with [^1] form new paragraph **p115** (footnote p113 still follows it).
- **Laydown zone:** "laydown area" → "laydown zone" in p006 (Rule 3), p056 (twice), p090 (step 6), p099 (Checklist).
- **Turnaround / removable part / expert:** none in the draft; no change.
- **Gullo & Dixon §1.3 hedge, p034:** now "accountability for maintainability tasks may be split across several engineering departments, so that it is not clearly established, and no single engineering function is responsible for starting and completing them".
- **Close-copy scan, p041:** the 9-word hit "there is no substitute for first-hand knowledge" is now a marked short quote: "for anyone designing for maintainability, "there is no substitute for first‐hand knowledge" of the system, and among its most important parts is an understanding of how the system is assembled and disassembled (Gullo & Dixon 2021, §1.1)" (source says "The most important parts of this knowledge are", so "among" keeps it).
- **Paragraph length, p112:** 133 → 126 words: "The owner of this rule is therefore not only layout but also the electrical discipline." → "The electrical discipline therefore co-owns this rule with layout." (MEMORY: electrical co-owns, author-confirmed.)

**Not applied, still open (author or EIC):** M11 settled (no rework). Overruled X2, M1 untouched. CQA suggestions S1–S8 not applied (not confirmed). Blanchard entry in p103 now uncited (see X3). SAE 1990 to REFERENCES.md: EIC. X4 wording to be confirmed by the author. All "Open items moved out of the draft" above remain open.

**Checks:** `desk.py ids ch01` added one ID (p115); no ID changed or moved. Copy scan: only the References-list hits remain (p103). Stylecheck: same hits as before the revision (numerals "nine/five/four" in p024, "five-minute" in p027, "eight" twice in p045; mixed spelling from Gullo & Dixon's own factor names "standardization", "modularization"), all already logged under house style.

## EIC rulings applied (2026-12-07)

- M9 is withdrawn. Cross-references are back to the book's form: "(§7.1)" in p007 and p097, "Each rule is explained in §1.2." in p009, "The rules of §1.2" in p043.
- fn 2: SAE (1990) is now cited as "cited in Dhillon 1999, Ch. 1" and marked as not read. It is in REFERENCES.md as [B].
- Blanchard et al. is dropped from the chapter reference list. It stays in REFERENCES.md.
- Numerals from 4: 9, 5 and 4 rules (p024), 5-minute (p027), 8 factors (p045).

## Terminology unit (2026-12-07)

Author's terminology rulings of 2026-12-07 (MEMORY.md decision log) applied to `draft.md`. Ruling numbers as in the EIC brief: (1) W1 "below 25 kg"; (2) selection by frequency; (3) 3.5–5 t band; (4) lifting beam = below-the-hook spreader only; (5) access for frequent work; (6) CARD [ASK] items.

- p090 (§1.6.2, step 3), ruling 4: "handling with a chain block from the lifting beam" → "handling with a chain block from a structural beam with lifting points above the skid". The beam is part of the structure, so it is not a lifting beam.
- p116 (new paragraph after p055, Rule 2), ruling 5: "Frequency also decides how the reach is provided. Work needed at the same place more often than once a year, such as filter element removal, is reached from a fixed platform or another permanent access in the design, not from scaffolding erected for each task; a mobile scaffold tower or a boom-type mobile elevating work platform (MEWP) is a less safe fallback, used only where the design cannot provide the reach or the need is found too late (Chapter 5)." Ch. 5 owns the access hierarchy. The text does not rank scaffolding above a MEWP.
- Rulings 1, 2, 3, 6: no occurrences in Ch. 1 (no weight band, selection rule, 3.5–5 t band or CARD item in the draft).
- Checks: `desk.py ids ch01` (1 ID added, p116); stylecheck: no mechanical findings, spelling mix unchanged from before the unit (4 British / 1 American); copycheck: hits only in References.

## Rulings unit 2 (2026-12-07)

Checked against the five rulings (fixed ladders; philosophy owner; ISO 11228-1:2021 as W1 source; Ch. 3 LZ-L1 and handling route; HSE para. 251) and the client/EPC review ruling. No change needed: Ch. 1 has no ladder statement, cites no manual handling source, and names maintenance engineering only as the discipline that runs the study (p048 caption, p201), which agrees with the owner ruling. Optional, not done: a one-line echo of the client/EPC common goal (MEMORY allows "may echo"); left for EIC.

### Rulings unit 2, addendum (F1 / access fallbacks)
- **p116**: the mobile scaffold tower and the boom-type MEWP are now two fallbacks, "different means with different limits and … not interchangeable (Chapter 5)", both less safe than a fixed platform, for work more often than once a year (F1). No air cooler belt-check example was present in Ch. 1/2/3/6/7.

## Seven-phase model unit (2026-12-07)

Author decision (MEMORY, 2026-12-07): the 7 phases of a maintenance activity are the book's model, defined once here with Rule 5.
- **p117 (new)**, §1.2.5 after p112: the model as the author's practice ("that I use in practice"), defined once; names its later use in Ch. 2, 7, 9. 115 words.
- **p118 (new)**: caption "Table 1.1 — The 7 phases of a maintenance activity (author's practice)".
- **p119 (new)**: Table 1.1, phase contents exactly as in MEMORY; added column "Mechanical handling" (Yes for 1, 3, 5; Access for 2, 6; — for 4, 7), per the decision that handling sits in phases 1, 3 and 5 plus the access of 2 and 6.
- **p120 (new)**: where handling sits; LTS and STL spelled out; STL as the mirror of LTS = Rule 5 from the handling side. 121 words.
- Numerals: "7 phases" (house style, 4 and above as numerals).
- Open for the author: phase 7 includes scaffolding removal, marked "—" in the handling column (decision names only 1, 3, 5 + access of 2, 6). Confirm, or mark phase 7 as handling too.
- Open: "the overhaul of pump B" is used as the single-line example in p117 (ties to §1.6); confirm.
- CQA return (seven-phase): p117 bold lead-in "The 7 phases of a maintenance activity."; [CHECK: author wording] on the "Its value lies…" sentences (our reasoning in his I-frame); p119 phase 7 handling column [ASK].

## New-direction unit (2026-12-08)

Direction after the book critique (MEMORY 2026-12-07) plus EIC rules of 2026-12-08 (gate, equations, attribution, D47 survey told once in Ch. 5, feasibility, cherry picker at road level, Eq. 5.1 SWL basis). Backup before the unit: `/tmp/claude-1000/s/651561425372/scratchpad/ch01-pre-newdir.md`. p117 and Table 1.1 (p118–p120) unchanged, markers included.

### Critique → ID

| Critique / verification item | IDs | Change |
|---|---|---|
| Pump B lifted with its baseplate (critique MAJOR; verification #1, REJECTED as contradiction, technical point to author) | p090 step 1 | Clause "baseplate section is bolted to the skid frame, not grouted" with `[CHECK: author (D17)]` |
| Crane next to pump A in service; beam for the chain block not in the skid data; crane position not said (MAJOR) | p086, p090 steps 3, 5, 7; p136 (Fig. 1.4) | Pump B at the road end; staging area and laydown zone at the short end; spool lifted by the same crane (no beam over the skid: 5 m clear headroom, no steel); load never over pump A or the pipe rack, pointers §2.4.7, §3.4.8; spare stays in service |
| PSV "thousands of euros" not quantified (MAJOR) | p003, p122–p124 | New §1.3.3: 12 removals; illustrative 7,000 vs 2,000 euros per removal; 60,000 undiscounted; PV 25,300 with Eq. 2.1 (Ch. 2) at 16.64% per 2-year interval, factor 5.06 |
| "Every correction costs many times more" after 90% unsourced | p101 last bullet | Now: a correction becomes a construction change or a workaround instead of a drawing revision |
| "Mechanical handling" and the study never defined; "removable equipment part" unused (MAJOR) | p127 (heading 1.5.4), p125, p126 | Definitions from the author's practice; both marked `[CHECK: author, …]` |
| Rule 9 vertical/horizontal split; "most process systems" unsourced; drain/vent/purge missing (MINOR) | p073, p074 | Isolated, drained, vented, purged; positive isolation where the scheme calls for it; supports on both sides in any orientation |
| Why bother has no plant story (MINOR) | p111, p122–p124 | Plant case = the author's PSV, in numbers (not an anecdote) |
| Checklist not a form (MINOR) | p099, p128–p133 | Header, Part A per item C1.1–C1.10 with reference column and item × check grid, Part B C1.11–C1.14 with Y/N/NA, evidence, remark, open items, sign-off |
| "Would not have been corrected at all" overclaims (MINOR) | p092 | Rewritten; vendor's fix now also moves pump B to the road end |
| Access rule restated (verification #8a) | p055, p116 retired | One-line pointer to Chapter 5, §5.4.2.1 The Access Rule |
| Literature digest (direction) | p034, p041, p045, p060 | Cut to end-of-sentence citations, each for what the source says (G&D §1.3 product engineering; §1.1; §1.2; §1.4.6, §2.5.7) |
| Monorail "over a pump removed every year may repay its cost" vs Ch. 2 p567 (portable cheaper at 0.7/yr) | p043 | "a part lifted several times a year can repay its cost"; points to the lifting matrix for the costing |
| As-built review owned by Ch. 6 | p097 | Pointer §6.4.10 |
| Philosophy owner ruling | p047 | Client's maintenance engineering issues the client's philosophy; EPC's builds Revision A on it (§7.1.5); settled at the reviews |
| Abbreviations | p005 (FEED), p114 (SAE), p047 (EPC) | Expanded at first use. MEWP no longer used (p116 retired) |
| "Under sky" (author's term, unused in Ch. 1) | p056 | Defined in passing: a clear vertical path, not just outdoors |
| Designed obstruction removal (author's practice) | p121 | New paragraph in Rule 5; `[CHECK: author, designed obstruction removal]` |
| Figures | p134, p135, p136 | Captions for Fig. 1.2–1.4; specs `figures/ch01-1.md` … `ch01-4.md` |

Not addressed: critique "Dhillon 1999 Ch. 5 and Ch. 6 uncited" (no handling content in Ch. 1 that they would support; cite in Ch. 5/6 if at all); "treated only in passing" stays as author item 1.11.

### IDs
- Kept: all 87 pre-unit IDs except p116. Changed text: p003, p005, p034, p035, p041, p043, p045, p047, p055, p056, p060, p073, p074, p086, p090, p092, p097, p099, p101, p111, p114.
- Retired: p116 (access rule restatement; pointer now in p055).
- New: p121 (Rule 5, designed to come off), p122 (§1.3.3 heading), p123, p124 (PSV case in numbers), p125, p126 (definitions), p127 (§1.5.4 heading; p046 stays on "Who Does What", now §1.5.5), p128–p133 (checklist form), p134–p136 (figure captions). Total 103 IDs, no duplicates.

### Equations
None numbered in Ch. 1. The PSV case uses Eq. 2.1 (present value, textbook, owned by Ch. 2) inline. No formula CHECK.

### Anecdote slots
No empty `[ASK: anecdote]` slot was left in the draft (removed in review round 2). A1–A3 stay on `chapters/author-asks.md` list A.

### Not used
Observation-report items (U1-037, U1-068–073, U1-101) not used. The maintainability survey is only pointed to (§5.3.3, p035; D47). No PE-201A geometry, SWL basis or cherry picker wording in Ch. 1.

### Open markers in the text (all author items)
- p117 `[CHECK: author wording, from "Its value lies"]` = author-asks 1.1 (needs a D number).
- p119 `[ASK: author: phase 7 handling column]` = author-asks 1.2 (needs a D number).
- p090 `[CHECK: author (D17)]`.
- p121 `[CHECK: author, designed obstruction removal]` (new, needs a D number).
- p125 `[CHECK: author, definition of mechanical handling]` (new, needs a D number).
- p126 `[CHECK: author, unit of the study]` (new, needs a D number).
- Unmarked illustrative values (not author claims): p123 crane costs 7,000 / 2,000 euros, plant life 25 years; p086 skid values (author-asks 1.10).

### Checks
`desk.py ids ch01`: 16 IDs added in total, none changed. Stylecheck: only marker hits and 3 false positives on backticked figure paths (same as Ch. 5); 4 British, 0 American. Copycheck: only the References entry (p103). Banned terms: none ("from grade" in p074 is about blinding points; "one-off" only in "never a one-off deliverable" and "one-off cost").

## Review round 3 (author notes N-0016–N-0031, 2026-12-08)

Restructure following the author's notes and his book-wide rules (EIC recorded them in VOICE.md, CLAUDE.md and MEMORY.md):
- §1.1 is now "Principles" and absorbs "The Rules". The rule subsections §1.1.1–1.1.8 are an exception to the 4-paragraph minimum; the author will add practical notes and layout screenshots to them.
- Old Rules 7 and 8 are merged into Rule 7: "Piping Stays; Only the Smallest Piece Comes Out". Old Rule 9 becomes Rule 8, generic accessibility with isolation points included; its new paragraph is p137, marked D76.
- Single-paragraph subsections are merged: Why Bother and Why It Keeps Happening become §1.2; What Design for Maintenance Means becomes §1.3 with no subsections; On Site becomes §1.4 with no subsections.
- Retired heading IDs, never to be reused: p022, p026, p028, p032, p039, p042, p044, p046, p068, p084, p088, p091, p122, p127. All of their content paragraphs are kept.
- Footnote 2: the author's short form "(SAE 1990, cited in Dhillon 1999, Ch. 1)" is used. **Flag kept here, not in the text: the SAE guidebook has not been read for this book.** SAE 1990 stays [B] in REFERENCES.md.
- The life-cycle sentence dropped from p009 (author's rewrite) has moved to the sheet's note, p007.

Old → new section map:
- §1.1 → §1.1
- §1.2 → §1.1; §1.2.1–1.2.6 → §1.1.1–1.1.6
- §1.2.7 and §1.2.8 → §1.1.7; §1.2.9 → §1.1.8
- §1.3, §1.3.1–1.3.3 and §1.4 → §1.2
- §1.5 and §1.5.1–1.5.5 → §1.3 (home of "removable equipment part")
- §1.6 and §1.6.1–1.6.3 → §1.4
- §1.7 → §1.5; §1.8 → §1.6; §1.9 → §1.7; §1.10 → §1.8

Rule numbers: Rules 1–6 are unchanged; old Rule 8 → Rule 7; old Rule 9 → Rule 8.

## BookCritique round 3 (EIC rulings, 2026-12-08)

- p090: step 2 now opens with the electrical isolation and disconnection of the motor of pump B (Table 1.1, phase 2). Step 7 now reads "Pump A stays in service while pump B is removed".
- M6: forward pointers "(§1.3)" added at the first use of "mechanical handling study" (p007) and "removable equipment part" (p117). The definitions stay in §1.3.
- p045: "treats only in passing" was not true against our register. Dhillon, citing AMCP 706-134, applies accessibility to removal at the level of the equipment: DH99-05-024 (pull out heavy units), DH99-05-034 (removal along a straight line), DH99-05-036 (supports during removal). The paragraph now cites DH99-05-034 as a secondary citation, "(AMCP 706-134 1972, cited in Dhillon 1999, Ch. 5)". **AMCP 706-134 has not been read for this book.** It is in the chapter's References as cited in Dhillon. REFERENCES.md (EIC) should list it as [B].
- New author asks, with the text unchanged: D77 (p120: phases 2 and 6 and whether handling blinds, spools and covers is mechanical handling) and D78 (p002: "an order of magnitude"). Row 1.2 gains CQA's observation that phase 7 mirrors phase 1.
