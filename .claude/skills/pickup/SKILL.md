---
name: pickup
description: Pick up the author's notes from the book audit tool (review/review.json) — apply clear ones, answer in each note's thread, ask the author about open ones, record decisions. Use when the author says "pick up", "check my notes", "process the review" or similar.
---

# Pick up review notes

The author reviews chapters in the book audit tool (`python3 review/desk.py serve`, http://127.0.0.1:8765). Notes, suggested rewrites and approvals are stored in `review/review.json`. Never edit that file by hand; use the CLI below.

## Steps

1. **List open notes**: `python3 -I review/desk.py open` (optionally `--ch ch01`). Each note shows the chapter file, paragraph key, type, quoted text, the author's note, any rewrite ("SUGGESTED REWRITE") and the thread. `[paragraph changed since note]` means the text was revised after the note was written; re-read it before acting.
2. **Read context first**: `MEMORY.md`, `VOICE.md`, the chapter `brief.md`, and the paragraph in the draft (find it by its `<!-- p:pNNN -->` ID).
3. **Sort each note** into one of three groups:
   - **Clear**: apply it in the draft. For a rewrite, use the author's version, changing only typos and terminology from `MEMORY.md`. Then reply with what you did: `python3 -I review/desk.py reply N-0001 "Applied: …" --status answered`.
   - **Unclear, or a choice only the author can make**: don't guess. Collect these and ask them together in one AskUserQuestion call (at most 4 questions per call). Each question names the note ID and quotes the paragraph. After the author answers, apply the change and reply in the note's thread.
   - **Affects the whole book** (terminology, structure, a rule): apply it locally, then add it to `MEMORY.md` (settled if the author decided it, otherwise under "Proposed"), and say so in the reply.
4. **Learn the voice**: compare each author rewrite with the original. Record recurring patterns (words he cuts, sentence length, firmer phrasing) under "Voice notes" in `MEMORY.md`.
5. **Facts**: a `fact` note, or any new technical claim, gets `[CHECK: …]` in the text and an entry in the chapter's `notes.md` unless the author supplied the fact.
6. **New paragraphs** you add need IDs: run `python3 -I review/desk.py ids <chNN>` after editing a draft. Existing IDs must never be changed or reused.
7. **Never resolve notes yourself**. Use `answered`; the author resolves them in the tool. Use `--status open` only if you need more from the author and have asked in the thread.
8. **Report**: a short summary of applied, answered and asked notes, plus word count against the chapter target. Offer to commit the round (`Review round: chNN …`); don't commit without the author's go-ahead.
