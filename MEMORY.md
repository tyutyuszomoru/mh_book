# MEMORY.md — Shared book memory

Shared by the orchestrator and all chapter workers. Read at the start of every session. Settled entries change only with the author's approval; workers add suggestions under **Proposed**.

## Book decisions (settled)

- Subject: mechanical handling in process plants, framed by design for maintenance. Originally conceived as a book on quantification of qualitative data; that is now the book's signature angle, not its subject.
- Format: A5, 100–150 pages as a guide, **not a hard ceiling** (author, 2026-12-06). Practical book for engineers.
- Design for maintenance is presented as a **philosophy**: maintenance is designed in, alongside function and operability; design and maintenance are kept together, not as separate fields.
- Every chapter loops back to design for maintenance: during FEED, handling findings feed back to layout, piping, instrumentation, valve placement and skid design.
- The study's life cycle starts in design for maintenance and ends in the hands of maintenance operatives.
- Current stage: chapter briefs agreed in `chapters/*/brief.md` (2026-12-06); each brief still lists open questions to settle in its section plan; chapters are to be written paragraph by paragraph with the author.
- Structure: **start from the end.** Every chapter opens with the output, then why, then how, using the fixed template in `VOICE.md`. The structure carries the explanation so the text stays short (the author tends to over-explain).

## Voice notes

_Filled in as the author marks what sounds like him while drafting Ch. 1. See `VOICE.md`._

## Terminology

| Term | Meaning / usage |
|------|-----------------|
| Design for maintenance | The philosophy: maintainability decided at design stage. |
| Under sky | An item with clear overhead access, reachable by a crane hook. Preferred over "open to the sky" / "eye to the sky". |
| Lifting matrix | Weight × removal frequency → score; plus a third dimension, site constraints, that selects the preferred permanent solution. |
| Transportation philosophy | How each item travels to a laydown zone. A philosophy, not a matrix. |
| Preliminary lifting capacity calculation | What Ch. 4 produces. **Never** "lifting plan" (a legally binding document by the crane owner / lifting responsible). |
| Mechanical Handling Philosophy | Project-specific document written before design; a living document revised through design. |
| Model review (30/60/90%) | Not "3D model review". Staged reviews with their own checklists and entry criteria. |
| As-planned / as-built mechanical handling | Study at 90% / review after construction against what was actually built. |
| Handling work instruction | Per main/critical item, issued with the maintenance activity, linked to the CMMS task list. |

## Key examples to use

- Ford Mondeo: headlight bulb change requiring removal of the front bumper (bad design for maintenance).
- KitchenAid lid: no angles or pockets where food accumulates (good design for routine cleaning).
- Skid with two pumps: each pump removable on its own, not the whole skid.
- Crane for parallel operations: one larger crane covering both lifts instead of two cranes on site.

## Do not use

- Dead legs as a design-for-maintenance example (inspection issue, usually purposeful).

## Chapter status

| # | Chapter | Worker | Status | Target pages |
|---|---------|--------|--------|--------------|
| 1 | Design for maintenance as a philosophy | — | Brief agreed | 12–15 |
| 2 | The lifting matrix | — | Brief agreed | 15–20 |
| 3 | Transportation philosophy | — | Brief agreed | 12–15 |
| 4 | Crane operations and preliminary lifting capacity | — | Brief agreed | 15–20 |
| 5 | The Mechanical Handling Philosophy as a living document | — | Brief agreed | 10–12 |
| 6 | Model reviews at 30/60/90% | — | Brief agreed | 15–20 |
| 7 | Life cycle of the mechanical handling study | — | Brief agreed | 12–15 |
| 8 | Practical approach by item type | — | Brief agreed | 25–35 |

Target page counts are a first proposal; the author confirms them.

## Open questions

- Final title and subtitle.
- Whether to add front matter (preface, how to use the book) and back matter (glossary, checklist templates).
- How deep Ch. 2 and Ch. 4 go into the quantification method (scoring scales, weighting).
- Draft granularity (one `draft.md` per chapter vs one file per template section).

## Proposed (from workers, awaiting orchestrator/author)

_None yet._

## Decision log

- 2026-12-05 — Book refocused from quantification of qualitative data to mechanical handling; eight-chapter plan agreed; set up for Claude Code with one worker per chapter plus an orchestrator.
- 2026-12-06 — Chapter briefs written to `chapters/chNN-*/brief.md` from the author's dictated ideas; each lists open questions for the author. References marked `[CHECK]` (CII publication title/year, current NORSOK editions, some book editions) are tracked in each chapter's `notes.md`; no clause numbers cited until confirmed.
- 2026-12-06 — Author confirmed the briefs from the earlier session as agreed. Spec files moved to repo root; duplicate repo copy in `chapters/book/` merged and removed.
- 2026-12-06 — `references/` set up as writing context: Gullo & Dixon (full book, Ch. 1–17 + App. A) converted to Markdown with `tools/html2md.py`; source text kept out of git (copyright). Raw browser saves in `references/_raw/`.
- 2026-12-06 — Page budget is a guide, not a ceiling. Review method: the book audit tool (`review/desk.py`, styled after the author's ISO 27001 audit tool); notes picked up with `/pickup`.
