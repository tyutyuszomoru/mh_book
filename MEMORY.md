# MEMORY.md — Shared book memory

Shared by the orchestrator and all chapter workers. Read at the start of every session. Settled entries change only with the author's approval; workers add suggestions under **Proposed**.

## Book decisions (settled)

- Subject: mechanical handling in process plants, framed by design for maintenance. Originally conceived as a book on quantification of qualitative data; that is now the book's signature angle, not its subject.
- Format: A5, 100–150 pages as a guide, **not a hard ceiling** (author, 2026-12-06). Practical book for engineers.
- Design for maintenance is presented as a **philosophy**: maintenance is designed in, alongside function and operability; design and maintenance are kept together, not as separate fields.
- Every chapter loops back to design for maintenance: during FEED, handling findings feed back to layout, piping, instrumentation, valve placement and skid design.
- The mechanical handling study is done by **maintenance engineering**; mechanical handling is involved in every design-for-maintenance step (author, 2026-12-06).
- **Every removal is two jobs** (removal and reinstatement), so the aim is to remove as few items as possible to reach the one that needs maintenance. Cable trays are removable in principle but are designed with maintenance access in mind: they must not obstruct the lifting point, the removal route, or floor crane and mobile crane positions. The electrical discipline co-owns this; cable tray removal and reinstatement are done by a different discipline (author, confirmed 2026-12-07).
- Maintainability is not binary: it is a cost curve on which maintenance cost and production cost (design, manufacturing) find a sweet spot (author, 2026-12-06).
- The study's life cycle starts in design for maintenance and ends in the hands of maintenance operatives.
- Current stage: chapter briefs agreed in `chapters/*/brief.md` (2026-12-06); each brief still lists open questions to settle in its section plan; chapters are to be written paragraph by paragraph with the author.
- Structure: **start from the end.** Every chapter opens with the output, then why, then how, and ends with Takeaways, using the fixed nine-part template in `VOICE.md`. The structure makes the book a usable reference; the text explains fully (aim at the upper end of the page budget).

## Voice notes

- The author's position: a maintenance practitioner with thousands of interventions on site who moved into maintenance engineering. That path is the book's authority (author, 2026-12-06).
- Anecdotes from his own work make it relatable: "I" for his stories, boxed **From the field** asides, only from the author, never invented.
- Easy English; always the technical term; no literary word choice, yet clearly an educated writer.
- Top-down at every level: chapter, section and paragraph each start with the result.
- Every chapter ends with **Takeaways**: the main talking points, readable alone like a slide deck.

- He adds nuance to firm lines rather than softening them: after "a small saving in CAPEX can cost an order of magnitude more in OPEX" he added the cost curve (N-0001). Keep firm statements, then qualify with the trade-off.
- He stacks a second, harder plant example after the first (the buried skid item after the PSV, N-0002).

- Not conversational: no questions and answers, no rhetorical questions; slightly more technical register, in the tone of Gullo & Dixon (2026-12-07).
- He liked the Gullo-style definition paragraph with a quoted source (N-0004): cited definitions and quotes are welcome.
- No brand or model names in examples (Mondeo, KitchenAid dropped, N-0012).

_More notes are added as the author marks what sounds like him while drafting Ch. 1._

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
| 1 | Design for maintenance as a philosophy | — | Section plan proposed (`plan.md`), in author review | 12–15 |
| 2 | The lifting matrix | — | Brief agreed | 15–20 |
| 3 | Transportation philosophy | — | Brief agreed | 12–15 |
| 4 | Crane operations and preliminary lifting capacity | — | Brief agreed | 15–20 |
| 5 | Lifting devices | — | Brief proposed, awaiting author content | 15–20 |
| 6 | Model reviews at 30/60/90% | — | Brief agreed | 15–20 |
| 7 | Life cycle of the mechanical handling study (7.1: MH Philosophy) | — | Brief agreed; former Ch. 5 merged in, author to check | 20–25 |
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
- 2026-12-06 — Voice settled with the author: practitioner-turned-maintenance-engineer position, own anecdotes ("From the field"), plain English with exact technical terms and no literary words, top-down at every level. Template gains a ninth section, **Takeaways**, so the takeaway pages read like a slide deck of the book.
- 2026-12-06 — Ch. 1 opens with the author's lines "Maintenance starts on the drawing board, not in the field" (with the 80 kg PSV / 110-tonne crane example), placed before "Where we end up". Open: whether every chapter gets a short opening like this before section 1.
- 2026-12-06 — (N-0003) Mechanical handling is involved in every design-for-maintenance step; the **mechanical handling study is done by maintenance engineering**. (N-0001) Maintainability is not binary but a cost curve: maintenance cost vs production cost (design, manufacturing) find a sweet spot.
- 2026-12-06 — Author: be more verbose; aim for 150 pages. Gullo & Dixon adopted as the style model for depth and structure (≈100-word paragraphs, numbered headings, full explanation of each rule), keeping our template, first-person voice and plain English. The 20% cut rule is dropped.
- 2026-12-06 — Restructure (author): the Mechanical Handling Philosophy chapter (old Ch. 5) is the first sub-chapter of the life cycle chapter (now §7.1). New Ch. 5, **Lifting devices**, takes its place: Ch. 2 chooses the lifting method, Ch. 5 designs the device in, Ch. 4 covers mobile cranes. Folder `ch05-mh-philosophy-document` renamed `ch05-lifting-devices`; its brief content moved into `ch07-life-cycle/brief.md`.
- 2026-12-07 — Ch. 1 review round 2 (N-0004–N-0015): the maintainability definition is the book's second paragraph and the cost curve its third. Principles sheet reduced to Rule and Owner. **Ch. 1 replaces "How we get there" with "1.2 The Rules"**: each rule of the sheet explained one by one at principle level, each pointing to the chapter that develops it; item-specific technical detail (spools, supports, isolation) belongs in Ch. 8. Section order: 1.1 Where we end up · 1.2 The Rules · 1.3 Why bother · 1.4 Why it keeps happening · 1.5 What design for maintenance means · 1.6 On site · 1.7 Traps · 1.8 Back to the drawing board · 1.9 Checklist · 1.10 Takeaways. The mixer lid is now a **negative** example (lid with a pocket that cannot be cleaned), brand unnamed; the headlight bulb is told without naming the car. Open: whether other chapters also use "The Rules" in place of "How we get there".
