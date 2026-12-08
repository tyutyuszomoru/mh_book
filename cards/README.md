# cards/ — Keyword knowledge cards

One card per **elemental keyword** (scaffolding, floor crane, loose gear, davit, laydown area …). Each card is a single knowledge element: what the author has said about it, what the literature says (by citation register ID), the web research, the standards, and what is still open. Cards are living documents: they are refreshed as registers and research grow, and the author reviews them in the audit tool (sidebar → **Cards**).

## Files

| File | What it is | Edited by |
|---|---|---|
| `keywords.json` | The keyword list: slug, title, aliases (regexes), mh codes, chapters, home chapter (`pending: Qn` = MEMORY.md open question n), optional `exclude` / `include` lists of paragraph IDs | Claude, on the author's word |
| `<slug>.md` | One card | generated parts by `tools/cards.py`; hand-written parts by Claude with the author |
| `index.md` | Index of cards by group | generated |
| `_res/res-cards.jsonl` | Definitions and standards found by RES (settled by the book review method) | RES only; never edited here, not shown in the audit tool |

## Keys, terms and the reader card

- **Slugs are frozen.** A card's slug (file name) is its permanent key. A renamed card keeps its old slug in `former` (keywords.json); never reuse a slug.
- **`terms`** (keywords.json) are the exact surface forms that tie a mention in the text to the card (singular; plurals derived). Each form belongs to one card only; where forms nest ("equipment part" in "removable equipment part"), the longest match wins. `aka` (regexes) is wider and only used to find sources.
- **Reader card** (top of each card) is the text meant for readers: the author's definition, three to five key points and "In the book" (generated: the sections that cover the term, home chapter first). It stays marked `[DRAFT …]` until the author approves it. Only author-approved content goes here: no tool names, no client data, no unsettled lines, literature only as a short credited quote or cited paraphrase. Everything below it is the working dossier.
- **Check**: `python3 -I tools/cards_check.py` writes `cards/_check.md`: terminology in the drafts (laydown zone, shutdown, removable equipment component, model review, under sky, lifting plan, the tool name), terms without a card, missing definitions and reader texts per card, and card terms with no anchor in the text. Findings on the drafts go to EIC; cards never edit chapters.

## Card sections

0. **Reader card**: see above.
1. **Header**: group, home chapter (`pending` = MEMORY.md open question), the chapters whose drafts use the keyword, mh codes, aliases, and the fixed term where MEMORY.md settles one (e.g. laydown zone, never laydown area). Regenerated from `keywords.json` on every refresh.
2. **Definition**: the author's working definition, `[ASK]` until he gives one; below it, published definitions found by RES, or "no published definition found" with what was searched.
3. **What the author has said**: verbatim lines from the record of his decisions (MEMORY.md, the briefs, the "Author decisions" blocks in the chapters' `notes.md`) and from his review notes, each with its source. Lines from MEMORY.md "Proposed" and "Open questions" are labelled as unsettled; the Ch. 5 brief is flagged as Claude's proposed scope; process notes about the Claude workers are left out. Drafts are **not** here.
4. **In the chapters**: where the drafts use the keyword, by section, with paragraph IDs and one sentence. Drafts are Claude's (ghostwriter) until the author has reviewed them; the chapter status from the audit tool is shown.
5. **Author's practice (his study tool, via research.md)**: how he works in his study tool. Not his rule until he confirms; client-typical values never go into the book.
6. **Literature**: settled items from `citations/*.jsonl` by ID, phrased as the source's view. Page numbers are still `[CHECK page]`.
7. **Research notes**: bullets from the chapters' `research.md` with their evidence tags ([S] and [B] count as `[CHECK]`).
8. **Standards and other references**: rows from `REFERENCES.md` plus RES items (settled; decisions in `_res/settled.md`).
9. **Open items**: hand-written questions and gaps.
10. **Related cards**, **Sources** (full references of the books cited on the card).

## Refreshing

```
python3 -I tools/cards.py            # all cards (or: tools/cards.py davit monorail)
python3 -I review/desk.py ids cards  # IDs for new hand-written paragraphs (c001, c002 …)
```

- Only the blocks between `<!-- auto:NAME -->` and `<!-- /auto:NAME -->`, the title and the header line are rewritten. Everything else (the Definition text, Open items, any section the author adds) is never touched.
- Generated items have stable IDs taken from their source: `L-<register ID>` (literature), `W-` + hash of chapter and section heading (in the chapters), `D-`/`S-` + hash of a RES entry's identity fields (card, source, locator, quote), `A-`, `R-`, `X-` + hash (author, research, practice), `G-<block>` (placeholders, links). Notes and approvals stay attached across refreshes. If a source line changes, its item gets a new ID and the old note shows as "paragraph no longer found".
- To drop a generated item for good, add its ID to the card's `exclude` list in `keywords.json`; to pin one, add it to `include`.
- Paragraph IDs are never reused: `desk.py ids` keeps a high-water mark per file in `review/review.json` (`idmax`).

## Rules (from CLAUDE.md, MEMORY.md and EIC)

- Never paraphrase the author into something he has not said; never fill a gap with Claude's own expertise; mark gaps `[ASK]`.
- Literature is cited by register ID and phrased attributively. No source threshold is presented as the author's rule.
- MEMORY.md terminology: "preliminary lifting capacity calculation", never "lifting plan", for the Ch. 4 output. No dead legs. No client names, client standards, users or project codes from the author's study tool.
- Keywords that touch an unsettled chapter boundary (MEMORY.md, Open questions) carry `Home: pending`.
- Cards hold short credited quotes only; like `citations/`, they are tracked and kept permanently.
