# review/ — Book audit tool

A local web page for reviewing the manuscript paragraph by paragraph. Styled after the author's ISO 27001 audit tool.

```
python3 review/desk.py serve        # then open http://127.0.0.1:8765
```

Standard library only; listens on 127.0.0.1 only. Use Chrome or Edge for dictation.

## What the author does

- Open a chapter → **Draft**, **Plan**, **Brief**, **Notes**, **Research** or **Extracts** tab (Extracts: the citation items for that chapter, rendered from `citations/`).
- Hover a paragraph: **+ Note** (comment, question, cut, expand, fact check), **Rewrite** (your own version, stored next to the original; the manuscript is not changed), **✓ Approve**.
- 🎤 dictates into any note or reply (language picker at the bottom of the menu).
- **Notes log**: all notes, filter by type and status, export to Markdown, print.
- **Footnotes**: a marker `[^1]` in the text shows as a superscript; click it to jump to the note. The note itself (`[^1]: …`, its own paragraph straight after the one it belongs to) is set small under that paragraph, with ↩ back to the marker. Footnotes can be noted and approved like any paragraph.
- **References** (endnotes): each line of a paragraph under a `## References` heading (also Bibliography, Endnotes, Notes, Further reading) is shown as its own entry with a hanging indent.
- **Cards** (sidebar, below the chapters): one knowledge card per keyword (`cards/`, see `cards/README.md`). Note, rewrite and approve them like chapter text; each card has its own status (draft → author review → revising → approved).
- `/` searches drafts, briefs, notes and cards.
- Set the chapter status in its header: brief → drafting → author review → revising → approved.
- Then ask Claude to **pick up** (`/pickup`).

## How it works

- Paragraphs are identified by hidden IDs in the drafts: `<!-- p:p001 -->`. Claude adds them with `python3 review/desk.py ids <chNN>`. Notes on paragraphs without an ID (e.g. briefs) are keyed by a text hash and move to the new ID automatically when IDs are added.
- If a paragraph changes after a note, the note shows "paragraph changed since this note".
- All review data is in `review/review.json`, tracked in git, so every review round is in the history.

## CLI (for Claude)

```
python3 review/desk.py open [--ch ch01]                               # open notes with context
python3 review/desk.py reply N-0001 "text" [--status answered|open|resolved]
python3 review/desk.py ids [ch01|all|cards]                           # add missing paragraph IDs (cards: c001…; IDs never reused)
```
