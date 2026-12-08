# Ch. 2 — The lifting matrix

**Status:** Brief agreed (author, 2026-12-06)
**Target length:** 28–32 A5 pages (raised for the 250–300-page handbook, EIC proposal 2026-12-07, author to confirm; was 15–20)
**Template:** `VOICE.md` (full chapter template)

## Where we end up (the output)

A **filled lifting matrix** for a sample unit: each item with weight, removal frequency, score, site constraints, and the selected (preferred) lifting method with its conditions. Shown as a table.

## The rule (draft)

*Weight and frequency tell you how much handling an item deserves. The site tells you which solution you can actually have.*

## Why bother

Without a matrix, lifting methods are chosen item by item by habit: a monorail where a portable davit would do, or nothing where a permanent solution was needed. Fixed lifting devices also carry a periodic inspection cost for the life of the plant.

## How we get there — content the author has set

1. **Dimension 1 and 2: weight × removal frequency → score.** The score says whether the maintenance task needs mechanical handling and whether a permanent solution is justified.
2. **Classify lifting methods** by riskiness, ease of operation ("operationalness") and cost. Cost includes the periodic inspection every fixed lifting device needs.
3. **Dimension 3: site constraints.** Accessibility of the site, headroom, and the height of the lifting point where a monorail trolley, a chain hoist on a hook or a beam clamp would be installed.
4. **Select.** Among permanent solutions, the third dimension decides which is preferred and what conditions must be met for it to be in place.
5. **How to create the matrix, and how to apply it**, are both covered.

## Link to Ch. 5

This chapter chooses the lifting method; Ch. 5 (Lifting devices, scaffolding and other aids) covers what the chosen device needs from the design. Do not describe devices here beyond what the ranking needs.

## Link to quantification (signature angle)

First place in the book where expert judgement becomes numbers: scoring scales, thresholds, weights. Depth to be agreed (see open questions).

## On site (worked example to develop)

5–8 items from one unit run through the matrix, ending with one item where the site constraint overrules the "obvious" permanent solution.

## Traps

- Choosing a fixed device without counting its lifetime inspection burden.
- Scoring weight and frequency but ignoring headroom and lifting-point height.
- Treating the matrix result as final without feeding problems back to layout.

## Back to the drawing board

If the site dimension rules out every acceptable method, the layout or structure changes (add a lifting beam, raise a platform, move the item).

## Checklist (to draft)

Weight known · frequency estimated or assumed (and flagged) · score calculated · site constraints recorded · method selected · conditions for that method listed · inspection burden noted.

## References

NORSOK R-002 Annex B · EEMUA 101 (lifting points) · NORSOK Z-008 (criticality input) · Dhillon, *Engineering Maintainability* (quantification).

## Open questions for the author

- Scoring scales: how many weight classes and frequency bands?
- Which lifting method classes exactly (manual, portable davit/A-frame, chain hoist on fixed point, monorail, overhead crane, mobile crane)?
- How much quantification theory goes here vs. in Ch. 4?

## Addition (author, 2026-12-07): the matrix as a risk-mitigation matrix

Author: "Basicly our matrix is a risk mitigation matrix, so it's inverse is a risk matrix… it's a nice addition to the handling matrix." Lifting and handling is a risk in itself; maintenance frequency adds the likelihood (exposure) dimension; a higher handling zone (weight and frequency kept as two codes, never multiplied into a risk number; see "Why a zone and not a product") calls for more mitigation (a better method). Weight with its handling risk is the consequence, frequency the likelihood. Add a short passage, placed after the method is set out, that connects the lifting matrix to recognised risk management (ISO 31000 consequence × likelihood; IEC 31010 for the consequence/likelihood matrix technique; ISO Guide 73 terms), from RES's settled items, editions checked. It adds a reading of the matrix; it does not change the method, the bands or the scores. MEMORY decision log, 2026-12-07.
