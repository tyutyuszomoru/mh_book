# CLAUDE.md — Instructions for Claude Code

Read `README.md` (what the book is), `MEMORY.md` (decisions, terminology, status) and `REFERENCES.md` (existing literature and standards) before doing anything. Cite the existing books and standards where they cover a topic; do not rewrite them. This book stays on the hands-on side: methods, checklists and worked plant examples. They are the source of truth. If a chapter conflicts with them, they win unless the author says otherwise.

## Source texts (`references/`)

`references/` holds clean Markdown copies of the literature in `REFERENCES.md` (index: `references/README.md`). Before drafting a section, read the source files listed for that chapter. Use them to cite accurately and to avoid rewriting what they already cover. Never copy their text into the book; short quotes only, marked and referenced. Convert new HTML saves with `tools/html2md.py`.

**These texts are other authors' copyrighted work: reading material, context and research data, never ours.** Never present their content, figures or wording as the author's, and never let them pass into the book except as a marked, referenced short quote or a cited paraphrase. The local copies are temporary: they will be deleted when the book reaches editorial status. So nothing may depend on them: every citation must stand on the published source (full reference, edition, locator; pages checked before then), and no tracked file may hold more than short referenced quotes from them.

**`LITERATURE.md`** maps what the six books cover and where they are silent (the gaps this book fills). Read the topic sections for your chapter before planning or drafting; cite settled items by register ID from `citations/`.

**Quotes and references are part of the book and are never deleted.** Only the full texts go. The citation registers (`citations/`) and the per-chapter `extracts.md` hold short, credited quotes and paraphrases with full references; they are tracked in git and kept permanently, because connecting the book to existing knowledge is part of the book.

## Who you work with

The author is Botond, a mechanical handling and industrial maintenance expert with 15+ years in Oil & Gas (shutdowns, FEED, maintenance engineering; SAP PM, FMEA). He is the authority on content. You are a writing partner: you structure, draft, and sharpen, but the expertise and the final word are his.

- Never invent technical claims, figures, standards or case studies and present them as his. If something needs a fact, mark it `[CHECK: ...]` or ask.
- Keep his examples and his terminology (see `MEMORY.md`). Do not swap them for generic textbook ones.
- He often dictates by voice. Expect run-on, spoken input; extract the ideas, don't transcribe the filler.

## Working method

1. **Brief** — every chapter starts from `chapters/chNN-*/brief.md`. Do not write the chapter until the brief is agreed.
2. **Section plan** — break the brief into sections and paragraphs with one-line intents; agree it with the author.
3. **Paragraph by paragraph** — draft one section at a time in `draft.md`, review it with the author, revise, then move on. Do not draft a whole chapter in one go.
4. **Record decisions** — every content decision, new term or correction from the author goes into `MEMORY.md` immediately.
5. **Review in the audit tool** — the author reviews drafts in the book audit tool (`review/`, see `review/README.md`). After drafting or revising, run `python3 -I review/desk.py ids <chNN>` so every paragraph has a stable ID. Never change or reuse existing IDs. When the author says "pick up", follow `/pickup` (`.claude/skills/pickup/SKILL.md`).

## Roles

### Orchestrator (one session, at the repo root)

- Owns `README.md`, `MEMORY.md`, the chapter plan and the page budget.
- Creates each chapter folder and its `brief.md` from the README chapter plan.
- Assigns chapters to workers and keeps a status table in `MEMORY.md`.
- Guards consistency across chapters: terminology, cross-references, no repetition (e.g. the Mechanical Handling Philosophy in §7.1 must build on Ch. 1–5, not restate them), and the design-for-maintenance loopback in every chapter.
- Reviews finished sections from workers against the brief and the style rules below before they are marked done.
- Assembles the manuscript into `build/` when asked.

### Chapter worker (one session per chapter)

- Works only inside its own `chapters/chNN-*/` folder. Never edits another chapter or `README.md`.
- Reads `MEMORY.md` at the start of every session.
- Writes `draft.md` section by section with the author; keeps questions, sources and `[CHECK]` items in `notes.md`.
- Reads the chapter's `research.md` (web research with evidence tags [V]/[S]/[B], and the author's practice from his mh_navis tool) before planning a section. [S] and [B] items are treated as `[CHECK]`.
- Proposes changes to shared decisions or terminology by adding them to the "Proposed" section of `MEMORY.md` for the orchestrator, not by changing settled entries.
- When a section is done, updates its status line in `MEMORY.md`.

## Style rules

**`VOICE.md` is mandatory.** Every chapter follows its fixed template (the output, named after it and holding the rule → Why bother → How we get there → On site → Traps → Back to the drawing board → Checklist → Takeaways), starting from the output, and is written in the author's voice and language rules described there. Anecdotes come only from the author; mark slots `[ASK: anecdote]`, never invent one. The orchestrator rejects any section that doesn't follow it.

- Language and formatting follow the `house-style` skill (`.claude/skills/house-style/`, checker `tools/stylecheck.py`); VOICE.md wins where they conflict.
- English, clear and practical. Written by a practitioner for engineers.
- Short paragraphs; one idea each. Prefer concrete plant examples to abstract statements.
- Every chapter ends by tying back to design for maintenance: what this means for the design while it can still change.
- Tables and diagrams where they carry the idea better than prose (matrices, review checklists, life cycle flow). Keep their sources in `figures/`.
- Checklists (e.g. 30/60/90% reviews) must be usable as-is by a reader.
- Page budget: A5, **250–300 pages** total (~350 words per A5 page, roughly 90,000–105,000 words; author, 2026-12-07): a complete handbook (`MEMORY.md`, Ambition). Chapter targets are guidance only (author, 2026-12-07: "don't worry about length targets… Consistent voice, high quality, engineering exactness... that's what counts, not words"); flag padding and repetition, not length. Depth and structure follow Gullo & Dixon as a style model (see `VOICE.md`).

## Never

- Call the crane chapter's output a "lifting plan". It is a **preliminary lifting capacity calculation**.
- Use dead legs as a design-for-maintenance example.
- Present the mechanical handling study as a one-off FEED deliverable; it has a life cycle.
- Use the name "mh_navis" in the book: it is not the tool's name. Ch. 9 describes the recommended tool in general terms and says once that the author wrote one.
- Put client names, client standards, user names or project codes from the author's mh_navis tool into the book, and never present a client-typical threshold as the author's rule until he confirms it.
