# Ch. 9 — Software for mechanical handling work

**Status:** Brief proposed (EIC, 2026-12-07), awaiting RES research (`research.md`) and the author's agreement
**Target length:** guidance only (author, 2026-12-07: length is not a target); `[ASK: rough size]`
**Template:** `VOICE.md` standard template: Where we end up → The rule → Why bother → How we get there → On site → Traps → Back to the drawing board → Checklist → Takeaways

## Author's instruction (2026-12-07)

"we should add a chapter 9 about contemporary software and their usage. Shouldn't read as a marketing tool, but speaking in general words it should describe mh_navis as the ideal tool."

## Where we end up (the output)

`[ASK]` Proposed: the reader can specify, select or set up software support for a mechanical handling study: what the tool must hold, which chapter method each function carries out, how it connects to the 3D model and the CMMS, and where today's general tools stop.

## The rule (draft)

`[ASK]` Proposed: *The software carries the method; it does not replace it.*

## How we get there — candidate topics (to be filled from RES research)

1. **The landscape:** categories the MH engineer meets (3D design and model review, lift planning and crane selection, CMMS/EAM, document and engineering data management, laser scanning and point clouds, simulation/VR/digital twins): what each does for handling and where it stops.
2. **The gap:** what projects still do by hand or in spreadsheets (item registers, lifting matrices, route checks, review checklists, life-cycle records).
3. **The recommended tool**, described in general, functional terms (internally modelled on mh_navis, never named): components, data model, working method across the project stages and the life cycle, mapped onto Ch. 1–8.
4. **The task list concept** (author, via RES, 2026-12-07: must stand out): handling steps carried into CMMS task lists, other tools, and shutdown job cards. Job cards are described as a function of the recommended tool.
5. **Connections:** model, CMMS task lists, shutdown projects (Ch. 7), data standards `[CHECK: RES]`.
6. **Choosing and introducing a tool:** requirement checklist.

## Constraints

- Not marketing: categories first, products only as examples, no rankings or endorsements; mh_navis described by what it does, never by sales language.
- Author (2026-12-07, to RES): "consider all what's in the software as done"; "if you find reference in the spec to future development, handle it as done". The recommended tool is described with all its specified functions, plus (author, 2026-12-07) a CMMS interface, shutdown work packs, ground bearing loads, scaffolding and rigging calculations. The crane weight margin in the spec is client practice and stays out.
- CLAUDE.md "Never": no client names, client standards, user names, project codes or client-typical thresholds from mh_navis.
- Disclosure (author, 2026-12-07): one line stating that the author of the book wrote a tool of this kind.
- Naming (author, 2026-12-07): "mh navis is not the name of the tool. Describe the tool as what it is recommended to use, and mention that the author of the book wrote one." The name "mh_navis" never appears in the book; it is used only internally (research.md, notes).

## Back to the drawing board

What a tool must capture early, while the design can still change: the handling data per removable part as a live register from FEED on.

## Sources

- `research.md` (RES, in progress): mh_navis spec, components, working method; software landscape with [V]/[S]/[B] tags.
- Literature: `[CHECK: RES]` which of the six books touch software or digital tools.
