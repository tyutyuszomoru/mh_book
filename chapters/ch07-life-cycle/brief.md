# Ch. 7 — Life cycle of the mechanical handling study

**Status:** Brief agreed (author, 2026-12-06); old Ch. 5 merged in as §7.1 (author decision, 2026-12-06), merged brief awaiting author check
**Target length:** 32–36 A5 pages (raised for the 250–300-page handbook, EIC proposal 2026-12-07, author to confirm; was 20–25)
**Template:** `VOICE.md` (full chapter template)

## Where we end up (the output)

A **life-cycle flow** of the mechanical handling study, from the Mechanical Handling Philosophy written before design to the handling work instruction in the CMMS, with three sample documents at its ends:

- the **table of contents of a project Mechanical Handling Philosophy**, one line per section saying what goes in it, with its revision history (start of the life cycle, §7.1);
- a **handling work instruction** for one critical item, as the maintenance operative receives it with the work order (end of the life cycle, routine maintenance);
- a **shutdown handling procedure**, as an input document to the shutdown project (end of the life cycle, shutdowns and turnarounds; author, 2026-12-07).

## The rule (draft)

*If the mechanical handling study dies with FEED, it was useless. It must end in the hands of the people doing the maintenance.*

## Why bother

Without a project-specific philosophy, each discipline makes its own handling assumptions, and the design-for-maintenance principles stay generic.


Great handling solutions designed in the model are lost if construction changes break them, or if operatives never see the documents.

## How we get there — content the author has set

### 7.1 The Mechanical Handling Philosophy as a living document (first sub-chapter; formerly Ch. 5)

1. **Written before design**, to give the project its own design-for-maintenance principles. The principles sheet from Ch. 1 is its first page.
2. **A living document** that lives on with the project; it is not issued once and forgotten.
3. **Revised during design**, keeping the feedback loop open until the model reviews, the last point for important feedback (Ch. 6).
4. **Do not repeat Ch. 1–5.** They are its building blocks; this sub-chapter explains what the document is, how it is structured, and how it evolves.
5. Findings feed piping, instrumentation, valve placement and skid design.

### 7.2 onwards: the study through the project

1. **FEED and design:** the study is built and revised through the model reviews.
2. **As-planned mechanical handling:** the study as finalised at 90%.
3. **As-built mechanical handling review:** in construction, decisions and modifications go through management of change, which usually does not include a mechanical handling review (time, different kind of step). After construction, review with the FEED study in hand: are the proposed solutions really built, and built correctly? Have construction changes become fatal or disruptive for handling?
4. **Handling work instructions:** for main or critical items, a single-item handling instruction that goes hand in hand with the maintenance activity: "if you do this activity, this is how you handle it."
5. **Into the CMMS:** each instruction linked to its maintenance task list, e.g. in SAP PM, so it arrives with the work order.
6. **Two branches: routine maintenance and shutdowns** (author, 2026-12-07). The handling study separates routine maintenance from shutdowns and turnarounds, because:
   - shutdowns and turnarounds are the single largest events in maintenance;
   - they are a different type of maintenance;
   - they are **not run from the CMMS**: they are projects. The **shutdown handling procedures** are input documents for those projects.

   Routine maintenance runs through the CMMS (points 4–5); shutdown handling goes to the shutdown project as input. This is an important point in the study's life cycle.
7. **Life cycle:** starts in design for maintenance, ends in the hands of maintenance people: the operative with the work order, and the shutdown project team.

## On site (worked example to develop)

- A short philosophy for a sample project at revision A (pre-design) and revision C (after 60% review), showing what changed and why.
- One pump: as-planned solution, an as-built finding (e.g. a cable tray installed in the removal path), and the resulting handling work instruction.
- One shutdown item: the shutdown handling procedure issued as an input document to the shutdown project. `[ASK: which item and which shutdown scope]`

## Traps

- Copying a previous project's philosophy without making it project-specific.
- Issuing the philosophy once and never revising it.
- No owner, so feedback never reaches the other disciplines.
- No as-built review, so construction MOCs silently break removal routes.
- Handling information kept in engineering documents operatives never open.
- Instructions not linked to the task list, so they never reach the job.
- Shutdown handling treated like routine maintenance, or left in the CMMS, so it never reaches the shutdown project as an input document.

## Back to the drawing board

The philosophy is the vehicle for the feedback loop during design. After design, the loop runs to construction and operations: as-built findings become corrections or, if too late, documented workarounds.

## Checklist (to draft)

Philosophy: exists before design starts · project-specific principles stated · owner named (maintenance engineering) · revision points tied to model reviews · feedback register in place.

Life cycle: As-planned study issued · as-built review done · deviations recorded and resolved · instructions written for critical items · instructions linked to CMMS task lists · routine and shutdown handling separated · shutdown handling procedures issued as input documents to the shutdown project.

## References

NORSOK R-002 Annex B · NORSOK R-003 (material handling plan) · Gullo & Dixon (maintainability program planning) · Blanchard et al. · CCPS, *Guidelines for Safe Process Operations and Maintenance* (MOC, maintenance information systems) · NORSOK Z-008 (criticality) · Nouri, *Life Cycle of a Process Plant* `[CHECK]`.

## Open questions for the author

- ~~Owner of the philosophy~~ settled (author, 2026-12-07): maintenance engineering as discipline; the client's team issues it, the EPC's team respects it and adds project-specific studies and exceptions; settled between them at the reviews (MEMORY decision log).
- Should a full philosophy template go in the appendix?
- Where does §7.1 sit against Ch. 6? The philosophy is written before the model reviews but explained after them; a forward reference from Ch. 6 to §7.1 is needed.
- Which items get an instruction: settled in part (EIC, 2026-12-07, from §4 above and MEMORY Terminology): main or critical items. Whether weight or handling class alone also triggers one is open for the author (author-asks D37).
- Standard format for the instruction?
