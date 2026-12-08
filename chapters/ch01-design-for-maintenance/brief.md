# Ch. 1 — Design for maintenance as a philosophy

**Status:** Brief agreed (author, 2026-12-06)
**Target length:** 16–20 A5 pages (raised for the 250–300-page handbook, EIC proposal 2026-12-07, author to confirm; was 12–15)
**Template:** `VOICE.md` (full chapter template)

## Where we end up (the output)

A one-page **design-for-maintenance principles sheet** for a project: the short list of rules every discipline (piping, layout, instrumentation, skid vendors) must respect from day one. Shown as a filled example page.

## The rule (draft)

*Design for function, design for operation, and design for maintenance, at the same time. If it needs maintenance, it needs a way out, and that way out is decided before the layout is frozen.*

## Why bother

- Headlight bulb (car not named): changing it required removing the front bumper. A trivial task made expensive by design.
- Mixer lid (brand not named, author 2026-12-07): a pocket that cannot be cleaned by dishwasher or a quick wipe. At home you can stop using it; in a plant you cannot.
- Plant equivalent: the pump that cannot come out of its skid without unbolting half the piping around it.

## How we get there — content the author has set

> Superseded in the draft by §1.2 The Rules (nine rules; MEMORY.md, 2026-12-07, review round 2). Item-specific detail moved to Ch. 8. Kept here as the author's original input.

1. **Philosophy, not afterthought.** Maintainability is a design requirement alongside function and operability. Design and maintenance belong together, not in separate fields.
2. **Each part has a maintenance method.** As in automotive, every item gets its maintenance method thought through during design. This includes routine maintenance such as cleaning, not only repair.
3. **We know it must be reached, even if we don't know how often.** Frequency and detailed requirements are client territory. Reachability is not: design already knows the item will need maintenance.
4. **Remove items, not skids.** A whole skid is too heavy and too connected. If a skid carries two pumps, each pump must be removable on its own.
5. **Piping stays.** Piping is not removed. Connecting piping must remain supported when the pump or valve is out.
6. **Removable spools.** Provide easily removable spools or pipe pieces where needed to free the main item.
7. **Isolation is designed in.** The isolation philosophy shows in the design: blinding points reachable in a reasonable way; in vertical runs no piping weight on the blinding flanges; in horizontal runs spades or removable spools and enough support to blind without further trouble.

Focus examples on **rotating machinery** and **removal of skid items**.

## On site (worked example to develop)

A skid with two pumps: walk through removal of one pump: spool break, pipe supports, isolation and blinding points, lift-off. `[Author to supply real-looking dimensions/weights]`

## Traps

- Treating maintenance access as a layout afterthought.
- Designing pipe supports for operation only, so piping hangs on the pump flanges when the pump is out.
- Blinding flanges placed where nobody can reach them safely.

## Back to the drawing board

Introduces the loop the whole book uses: in FEED, handling findings feed back to layout, piping, instrumentation, valve placement and skid design.

## Checklist (to draft)

Per item: removal method defined · removable without dismantling neighbours · piping supported with item removed · spool breaks provided · isolation points reachable · blinding possible without load on flanges.

## References

Gullo & Dixon, *Design for Maintainability* · Blanchard et al., *Maintainability* · CII RS142-1 *Design for Maintainability* (1999) · Moran, *Process Plant Layout* · NORSOK S-002:2025 (working environment; state the edition when citing, see `REFERENCES.md`).

## Do not

- Use dead legs as an example (inspection issue, usually purposeful).
- Drift into industrial maintenance management; this is about design.

## Open questions for the author

- Any real plant story (anonymised) for "Why bother"?
- Should the principles sheet be a standard template in the book's appendix?
