# Mechanical Handling — Design for Maintenance in Plant Engineering

*Working title. Author: Botond.*

A practical book for engineers on mechanical handling in process plants (Oil & Gas, petrochemical, onshore and offshore), built on the philosophy of **design for maintenance**, with the **quantification of qualitative data** (turning expert judgement into scores and parameters) as its signature angle.

## Goal

- Format: **A5**, target **100–150 printed pages** (roughly 35,000–50,000 words).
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
| 3 | Transportation philosophy | How each item travels to a laydown zone (offshore: pedestal crane reach; onshore: truck/forklift). "Under sky" items, bringing items out under sky, transfer points level by level, horizontal transport. |
| 4 | Crane operations and preliminary lifting capacity | **Not a lifting plan.** Crane position, staging, reach, size. Expert judgement parameterised and weighted. Parallel activities. Feedback to layout when a crane is oversized. |
| 5 | Lifting devices | Permanent and portable lifting devices (lifting points, beam clamps, hoists, monorails, davits, A-frames, overhead cranes): what each needs from the design, rating, inspection for the life of the plant. Ch. 2 chooses the method; this chapter designs it in. |
| 6 | Model reviews at 30, 60 and 90% | Different emphasis and detailed checklists per stage, with entry criteria. 30%: generic design ideas. 60%: major issues. 90%: details and final approval → as-planned study. |
| 7 | Life cycle of the mechanical handling study | 7.1 The Mechanical Handling Philosophy as a living document (written before design, project-specific, revised until the model reviews). Then as-planned → as-built review (construction MOCs) → per-item handling work instructions → linked to CMMS task lists (e.g. SAP PM). |
| 8 | Practical approach by item type | Vessels, rotating machinery, heat exchangers, valves and instruments, safety valves, piping, air coolers, filters and strainers, column/vessel internals and catalyst, electrical equipment, fired heater parts. |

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
  ch05-mh-philosophy-document/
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
