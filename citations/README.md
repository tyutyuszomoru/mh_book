# Extraction brief: citation register for the mechanical handling book

You extract, from one book (or part of one), every item that the author might use in his book, with exact provenance so it can be footnoted and endnoted. Be thorough; when in doubt, include it, but do not pad with irrelevant material.

## Read first (context, ~10 min)
- `/home/zrb/Projects/mh_book/README.md`: what the book is, chapter plan (Ch. 1–8).
- `/home/zrb/Projects/mh_book/MEMORY.md`: the "Terminology" table and "Book decisions".
- `/home/zrb/Projects/mh_book/chapters/ch0*/brief.md`: what each chapter needs. Skim all 8.
- Our chapter keys: 1 design for maintenance (philosophy, rules, cost curve, why bother, definitions) · 2 lifting matrix (weight, frequency, manual handling limits, risk ranking, site constraints, scoring/quantifying judgement) · 3 transportation philosophy (routes, laydown, transfer points, under sky, trolleys, roads, clear heights) · 4 crane operations and preliminary lifting capacity (mobile cranes, crane access, lift plans, layout feedback, costs) · 5 lifting devices (davits, monorails, hoists, beams, padeyes, trestles, rating, inspection) · 6 model reviews 30/60/90 (design reviews, checklists, HFE reviews, entry criteria) · 7 life cycle (philosophy document "7.1", MOC, as-built, work instructions, CMMS, turnarounds, task analysis) · 8 item types (vessels, rotating machinery, heat exchangers incl. all types and configurations, air coolers, valves, PSVs, piping, filters/strainers, column internals and catalyst, electrical, fired heaters, tanks, compressors, pumps, reactors, towers, pipe racks, instruments; their removal, weights, dimensions, maintenance activities and frequencies, access).

## What to extract (include lateral material)
- Definitions, principles, rules, methods, checklists, tables, figures (caption + what it shows), numbers (dimensions, weights, clearances, frequencies, percentages, costs), case examples and incidents, standards and codes referenced, recommendations ("should", "shall").
- Equipment descriptions and types (e.g. every heat exchanger configuration, pump and compressor types, vessel internals, furnace parts), because Ch. 8 must know what each type is and what comes out of it.
- Maintenance activities, inspection, repair, removal, isolation, access, human factors, design review, cost/benefit, life cycle, documentation.
- Skip: software, electronics testability, AI/big data, pure math derivations, content with no plausible link to plant maintenance or handling.

## Output: JSON Lines file (one JSON object per line), written with the Write tool to the path given in your task
Fields (all strings unless noted):
- `id`: `<bookkey>-<chapter>-<nnn>` e.g. `sutton2017-09-014` (3-digit running number within the chapter).
- `book`: the book key given in your task.
- `ch`: the book's chapter number (string, e.g. "9", "A" for appendix, "0" for introduction).
- `ch_title`: the book's chapter title.
- `section`: the exact heading path, e.g. "Maintenance > Turnarounds > Planning" (use the headings in the file).
- `locator`: finer locator if any: "Table 3.2", "Figure 6.4", "bullet list", "para 3 after heading", "checklist item 12". The files have **no page numbers**; never invent one.
- `kind`: one of `quote`, `paraphrase`, `data`, `definition`, `table`, `figure`, `example`, `checklist`, `standard`, `reference`.
- `text`: for `quote`, the **verbatim** words (max 50 words) copied exactly, inside no extra quote marks; for everything else, your own concise paraphrase (max 80 words), keeping every number exactly as in the book with its units.
- `level`: `primary` (the book author's own statement, data, method or example), `secondary` (the book reports another work: say so), `tertiary` (definition, overview, general background, or a reference-list entry useful to find further sources).
- `orig_source`: for `secondary`, the original work as the book cites it (author, year, title, from the book's reference list if present); otherwise "".
- `our_ch`: JSON array of our chapter keys it serves, e.g. `["2","8"]`; use `"7.1"` for the philosophy document.
- `topic`: 2–5 words, e.g. "bundle removal", "valve criticality", "manual lifting limit".
- `note`: optional, ≤ 30 words: why it matters for our book, or a caveat (old edition, imperial, US-specific, contradiction with another passage — give the other locator).

## Rules
- Quotes must be exact; check them against the file. Prefer short quotes for the most citable sentences (definitions, rules, striking statements) and paraphrase the rest.
- Keep numbers and units exactly; do not convert.
- Contradictions inside the book: record both items and cross-reference them in `note`.
- One item = one idea. Tables: one item per table summarising it, plus separate items for rows that matter.
- Valid JSON on every line (escape quotes and backslashes). No trailing commas. No markdown in the file.
- Do not edit any other file. When done, reply with: file path, number of items, items per our chapter, and anything you could not read.

## Addendum (orchestrator conditions, 2026-12-07)
- Quotes: one or two sentences at most (and ≤ 50 words). Paraphrase everything else.
- Add field `rule`: for items serving our Ch. 1 rules, the rule number(s) as a string, else "". Rules: 1 every item has a defined maintenance method · 2 every item can be reached and removed · 3 every removable item has a way out · 4 crane staging planned · 5 nothing else has to be removed · 6 skid items come out one by one · 7 piping stays (supported) · 8 removable spools · 9 isolation designed in.
- Add field `caveat`: imperial/US units, old edition or old standard edition (e.g. a standard quoted in an older edition), "typical value, not a rule", single example, etc.; else "".
- If a source says "lift plan" / "lifting plan", quote it as is, but never map it to our Ch. 4 output (that is a "preliminary lifting capacity calculation"); map such items to Ch. 4 as the boundary / trigger for a lifting plan by others.
- No items about dead legs.
- Never phrase a source's threshold as a rule of our book; it is the source's value.
- Double-pipe exchangers: both removable and non-removable designs exist (author). Tag removable-inner-pipe items as "pull space and handling needed" and non-removable ones as "head/return bonnet access and in-place cleaning space"; do not call it a contradiction.
- IDs: keep your scheme; they will be converted to GD21/DH99/MC15/BA17/SU17/SL12 keys afterwards.
- **Attribution (author's firm rule):** these books are other authors' work, never our author's content. Write every paraphrase attributively: "Sutton recommends …", "Barker's table assigns …", "Stewart and Lewis describe …", never as a bare claim ("pumps shall …").

## Mechanical handling taxonomy (add field `mh`: JSON array of 1–3 codes per item)
The author's book covers mechanical handling in its entirety. Every item gets the codes it bears on, so the literature can be mapped against the whole field. Use the most specific codes.
- **A Philosophy and evidence**: A1 definitions (maintainability, maintenance, accessibility) · A2 design-for-maintenance principles · A3 cost, LCC, benefit evidence · A4 incidents, why bother · A5 human factors of maintenance work
- **B Maintenance demand**: B1 maintenance activities and types · B2 frequency, intervals, RCM/CBM · B3 criticality
- **C Handling method selection**: C1 manual handling limits · C2 method selection, thresholds, matrices · C3 risk ranking of methods · C4 site constraints (headroom, lifting point height, space)
- **D Access and layout**: D1 plot plan, siting, spacing · D2 maintenance clearances and removal space · D3 platforms, ladders, stairs, walkways · D4 valve and instrument access
- **E Transport**: E1 routes, roads, accessways, clear heights · E2 laydown areas · E3 transfer points, hatches, drop zones · E4 transport devices (trolleys, forklifts, trucks) · E5 offshore offloading, supply boat
- **F Cranes**: F1 mobile crane access and positions · F2 crane sizing, capacity, load charts · F3 lifting operations and lift plans (by others) · F4 ground bearing, crane pads · F5 offshore/pedestal cranes
- **G Lifting devices**: G1 lifting points, padeyes, lugs, hitch points · G2 davits · G3 monorails, runway beams, trolleys, hoists, trestles · G4 overhead travelling cranes, gantries · G5 rating, marking, testing, inspection, certification · G6 loose gear, rigging, slings
- **H Design process**: H1 design and model reviews · H2 checklists · H3 HFE/maintainability programme in projects · H4 vendors, packages, skids · H5 requirements, philosophy documents, design criteria
- **I Life cycle and operations**: I1 MOC and modifications · I2 as-built, verification, handover · I3 work instructions, procedures, task analysis · I4 maintenance planning, CMMS, work orders · I5 turnarounds, shutdowns · I6 isolation, energy control, blinding · I7 inspection
- **J Item types**: J01 vessels, drums · J02 pumps · J03 compressors · J04 turbines, motors, fans, other rotating · J05 shell-and-tube exchangers · J06 other exchangers (plate, plate-fin, double-pipe, kettle…) · J07 air coolers · J08 valves (general, control) · J09 safety/relief valves · J10 piping, spools, blinds, supports · J11 filters, strainers · J12 columns, towers, internals, reactors, catalyst · J13 electrical equipment, transformers · J14 fired heaters, furnaces, burners · J15 storage tanks · J16 pipe racks, structures, buildings · J17 instruments · J18 utilities, cooling towers, other
- **K Safety of handling work**: K1 dropped objects, lifting incidents · K2 working at height, scaffolding · K3 confined space
