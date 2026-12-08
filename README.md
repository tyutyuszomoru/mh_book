# Mechanical Handling — Design for Maintenance in Plant Engineering

*Working title. Author: Botond.*

A practical book for engineers on mechanical handling in process plants (Oil & Gas, petrochemical, onshore and offshore), built on the philosophy of **design for maintenance**, with the **quantification of qualitative data** (turning expert judgement into scores and parameters) as its signature angle.

## Goal

- Format: **A5**, originally **100–150 printed pages**, not a ceiling: the goal is a complete handbook of **250–300 A5 pages** (author, 2026-12-07).
- Audience: engineers in FEED and detailed design, and the maintenance people who inherit the plant.
- Purpose: a practical reference that also establishes the author as an expert in mechanical handling.
- Tone: practical, experience-based, written by a practitioner for practitioners. Not academic.

## The core argument

Maintainability is a design requirement alongside function and operability. It must be decided while the plant is still on the drawing board. Every chapter loops back to this: while the project is in FEED, any mechanical handling finding that is unsafe, uneconomic or inefficient must feed back to layout, piping, instrumentation, valve placement and skid design. The mechanical handling study only pays off if it ends up in the hands of the maintenance people doing the work.

## Chapter plan

| # | Chapter | Core content |
|---|---------|--------------|
| 1 | Design for maintenance as a philosophy | Maintainability designed in, not fixed later. Automotive and product-design analogies (headlight bulb behind the bumper, mixer lid that cannot be cleaned; no brand names). Plant principles: reach and remove items, individual skid items not whole skids, supported piping, removable spools, isolation/blinding designed in. |
| 2 | The lifting matrix | Weight × removal frequency → score. Lifting methods ranked by risk, ease of operation, cost (incl. inspection of fixed devices). Third dimension: site constraints (access, headroom, lifting point height for trolley, hoist, beam clamp) decides the preferred permanent solution. |
| 3 | Transportation philosophy | How each item travels to a laydown zone (offshore: pedestal crane reach; onshore: truck/forklift). "Under sky" items, bringing items out under sky, transfer points level by level, horizontal transport. Handling safety defines the areas. |
| 4 | Crane operations and preliminary lifting capacity | **Not a lifting plan.** Crane position, staging, reach, size. Expert judgement parameterised and weighted. Parallel activities. Ground loads from crane catalogues. Handling safety defines crane staging. Feedback to layout when a crane is oversized. |
| 5 | Lifting devices, scaffolding and other aids | Three main parts (author, 2026-12-07). (1) Permanent and portable lifting devices (lifting points, beam clamps at prepared positions, hoists, monorails, davits, A-frames, overhead cranes): what each needs from the design, rating, load testing, inspection for the life of the plant. (2) Scaffolding. (3) Other aids: MEWPs and boom lifts; ladders and rope access; lifting aids (lifting beams, H-beams, spreaders, multi-leg chains, special and custom-made lifting cages, movement tools); and, as its own section, tube bundle extractors. Ch. 2 chooses the method; this chapter designs it in. Trolleys and skates stay in Ch. 3. |
| 6 | Model reviews at 30, 60 and 90%, and the as-built review | Different emphasis and detailed checklists per stage, with entry criteria. 30%: generic design ideas. 60%: major issues. 90%: details and final approval → as-planned study. Client and EPC maintenance engineering at the reviews share one goal (the sweet point of cost and maintenance efficiency; handling is the crossroad). After construction, the as-built mechanical handling review (§6.3.8) checks the built plant for construction changes, issues the reviews missed and points left open at review; it complements the design-stage study, it does not replace it. |
| 7 | Life cycle of the mechanical handling study | 7.1 The Mechanical Handling Philosophy as a living document (written before design, project-specific, revised until the model reviews). Then as-planned → as-built study (construction MOCs; the as-built review itself is in Ch. 6) → per-item handling work instructions → linked to CMMS task lists (e.g. SAP PM). Routine maintenance vs shutdowns: shutdowns are projects, and shutdown handling procedures are their input documents. |
| 8 | Practical approach by item type | Vessels, rotating machinery, heat exchangers, valves and instruments, safety valves, piping, air coolers, filters and strainers, column/vessel internals and catalyst, electrical equipment, fired heater parts. |
| 9 | Software for mechanical handling work | Contemporary software and its use: 3D design and model review (Navisworks as the model review application of the last two decades), lift planning, CMMS/EAM, document and data management, laser scanning, digital twins; where they stop. The tool for the mechanical handling study as **generic requirements** (T1–T12) any tool must meet, with a minimum spreadsheet register for teams without one; the author says once that he wrote such a tool. Not marketing, not a product description. |
| Back matter | Glossary, abbreviations, symbols | Glossary (seeded from the reader cards), abbreviations, symbols of all numbered equations, blank deliverable templates (lifting matrix record, route sheet, preliminary lifting capacity calculation, review forms, handling work instruction). |

## Repository layout

```
README.md            this file: what the book is
CLAUDE.md            instructions for Claude Code (orchestrator and workers)
MEMORY.md            shared memory: decisions, terminology, status, open questions
chapters/
  ch01-design-for-maintenance/
    brief.md         the chapter brief (what it must cover)
    draft.md         the chapter text
    notes.md         worker's notes, sources, open questions
  ch02-lifting-matrix/
  ch03-transportation-philosophy/
  ch04-crane-operations/
  ch05-lifting-devices/
  ch06-model-reviews/
  ch07-life-cycle/
  ch08-item-types/
figures/             diagrams and tables (source files)
references/          source texts as Markdown, local context only (not in git); index in references/README.md
tools/               helper scripts (html2md.py: saved HTML → Markdown)
review/              book audit tool: `python3 review/desk.py serve` → http://127.0.0.1:8765; notes in review/review.json
build/               assembled manuscript output
```

## How the book is written

Ideas first, then chapter briefs, then paragraph-by-paragraph writing with the author. One worker per chapter, coordinated by an orchestrator. See `CLAUDE.md`.
