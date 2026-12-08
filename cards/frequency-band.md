<!-- p:c001 -->
# Frequency band

<!-- card: frequency-band -->
<!-- p:c002 -->
**Group:** Method and study · **Home:** Ch. 2 · **In drafts:** Ch. 2, Ch. 4, Ch. 5, Ch. 7, Ch. 9, Ch. 10 · **mh:** B2, C2 · **Aliases:** `frequency bands?`

<!-- p:c020 -->
## Reader card

<!-- p:c019 -->
**Frequency band** — One of four ranges of removal frequency, F1 to F4, that form the second dimension of the lifting matrix, banded by how often a removable equipment component is removed.

<!-- p:c021 -->
- F1: more than once a year (very frequent). F2: every 1 to 2 years. F3: up to every 5 years. F4: the plant's shutdown cycle. F1 work gets a fixed solution where possible, and its access is designed in.

<!-- p:c022 -->
- The shutdown band is not a fixed number of years. Shutdown cycles differ from plant to plant, so F4 takes the plant's own cycle; F1 to F3 are independent of shutdowns.

<!-- p:c023 -->
- Shutdowns are a different kind of maintenance, run as projects and not from the CMMS. Each line of the matrix is marked routine or shutdown, and shutdown removals follow the shutdown handling procedure.

<!-- p:c024 -->
- The bands are broad on purpose: a removal frequency known at design stage is an estimate.

<!-- p:c025 -->
**Basis (for review; removed before publication):** Def.: Ch. 2 §2.4.3 p045 (draft), on the author's bands (MEMORY.md decision log 2026-12-07, Ch. 2 decisions 2). 1: MEMORY.md Ch. 2 decisions 2 (author); F3 limits as drafted in Ch. 2 Table 2.3 p047, kept by the author ("leave it as is", MEMORY.md decision log 2026-12-07, Ch. 2 N3). 2: MEMORY.md Ch. 2 decisions 2, shutdown band, and Ch. 2 N3 (author). 3: MEMORY.md decision log 2026-12-07, Routine maintenance vs shutdowns (author); Ch. 2 §2.4.3 p050 (draft); routine/shutdown marking is EIC's reading of the author's words (MEMORY.md line 185). 4: Ch. 2 §2.4.3 p048 (draft). Updated to the author's rulings: MEMORY.md decision log 2026-12-07, “Cherry picker vs mobile scaffold tower” and ““Frequent” for the fixed-solution preference”. `[DRAFT for author approval, Claude 2026-12-07]`

<!-- auto:see -->
<!-- p:G-see -->
**In the book:** Ch. 2 §2.1 The Lifting Matrix · Ch. 2 §2.3.4 Step 4: The Zone Grid · Ch. 4 §4.3.7 Step 7: Weight the Positions · Ch. 5 §5.3.1 Part A: Lifting Devices · Ch. 9 §9.1 Requirements for a Mechanical Handling Tool
<!-- /auto:see -->

<!-- p:c003 -->
## Definition

<!-- p:c004 -->
`[ASK: the author's working definition of “Frequency band”]` Candidate published definitions, if any, are listed below.

<!-- auto:definitions -->
<!-- p:G-definitions -->
_No published definition from RES yet._
<!-- /auto:definitions -->

<!-- p:c005 -->
## What the author has said

<!-- p:c006 -->
Verbatim lines from the record of the author's decisions (MEMORY.md, the briefs, the “Author decisions” in the chapters' notes) and from his review notes, each with its source. Copied as written, never reworded; unsettled lines are labelled; process notes about the workers are left out. The drafts are under “In the chapters”.

<!-- auto:author -->
<!-- p:A-1713524d -->
- “Frequency bands (author's):” — `MEMORY.md:186`

<!-- p:A-fcfe1cad -->
- “2026-12-07 — **Ch. 2 N3, frequency bands (author, to GhostWriter):** "we don't know the turnaround cycle, so leave it as is (call it shutdown cycle). the other frequencies might be independent from turnarounds for any reasons." Bands stay as drafted: F4 = the plant's shutdown cycle;” — `MEMORY.md:201`

<!-- p:A-13c20996 -->
- “It is a risk mitigation matrix, as our risk score is higher when handling scores are high... kind of." Reading (RES/EIC, author to confirm): lifting and handling is a risk in itself; maintenance frequency adds the likelihood/exposure dimension; the higher the handling zone (weight band and frequency band, kept as two codes, not multiplied: Ch. 2 :232), the more mitigation the matrix prescribes; read inversely, it is a risk matrix.” — `MEMORY.md:234`

<!-- p:A-eb9071ed -->
- “She's right about my software, let's write that as a generic requirement for such a tool": Navisworks stays in the body as the model review application of the last two decades (the author's view); the author's own tool is no longer described as a product: its functions become generic requirements for any such tool; add a minimum spreadsheet register for readers without a tool; rename functions F1–F12 (clash with frequency bands) to T1–T12.” — `MEMORY.md:243`

<!-- p:A-4502d8f7 -->
- “Scoring scales: how many weight classes and frequency bands?” — `Ch. 2 brief.md:59`

<!-- p:A-82ece641 -->
- “**Frequency bands (dimension 2), author's banding.** More than once a year ("very frequent"); every 1–2 years; every 5 years; shutdown cycles. [ASK in plan: how 2–5 years is banded; whether the turnaround band is where the matrix meets the shutdown handling procedure.]” — `Ch. 2 notes.md, Author decisions:41`
<!-- /auto:author -->

<!-- p:c007 -->
## In the chapters

<!-- p:c008 -->
Where the drafts use the keyword, by section, with the paragraph IDs of the audit tool.

<!-- auto:chapters -->
<!-- p:G-chapters-status -->
Drafts are written by Claude (ghostwriter) with the author and are not his words until he has reviewed them. Status in the audit tool: Ch. 2 author review · Ch. 4 author review · Ch. 5 author review · Ch. 7 author review · Ch. 9 author review · Ch. 10 author review.
<!-- p:W-615cfe91 -->
- **Ch. 2 §2.1 The Lifting Matrix** (1 paragraph: p005) — “**Figure 2.1 — Zone grid** (weight band × removal frequency band → handling class)”

<!-- p:W-06f96344 -->
- **Ch. 2 §2.3 How We Get There** (1 paragraph: p027) — “Steps 2 to 6 are done once per project: set the weight bands, set the frequency bands, build the zone grid, define the method classes and rank them.”

<!-- p:W-1bd372c5 -->
- **Ch. 2 §2.3.3 Step 3: Frequency Bands, Dimension 2** (1 paragraph: p046) — “**Table 2.3 — Removal frequency bands**”

<!-- p:W-1b4f725a -->
- **Ch. 2 §2.3.4 Step 4: The Zone Grid** (4 paragraphs: p052, p150, p152, p125) — “**From two dimensions to a zone.** The weight band and the frequency band of a part together give its **zone**, written as the two codes joined: a pump motor of 450 kg removed every two years is in zone W3-F2.”

<!-- p:W-9395f6e5 -->
- **Ch. 2 §2.7 Checklist** (1 paragraph: p183) — “| No. | Check | Y / N / NA | Evidence or reference | Remark | |---|---|---|---|---| | C2.1 | Removable equipment part identified, not only the equipment tag; heaviest piece lifted named | | | | | C2.2 | Weight to consider recorded with its source (datasheet, drawing or estimate) | | | | | C2.3 | Dimensions recorded; …”

<!-- p:W-a1b6836b -->
- **Ch. 2 §2.8 Takeaways** (1 paragraph: p110) — “- **The lifting matrix records, for every removable equipment part, how it is lifted and why.** It is a decision record with conditions, not a calculation. - **Weight alone is not enough.** Two parts of equal weight deserve opposite solutions when one is removed several times a year and the other once in the life of …”

<!-- p:W-d5158a53 -->
- **Ch. 4 §4.3.7 Step 7: Weight the Positions** (1 paragraph: p092) — “A project may weight each lift by its frequency band and by the criticality of the part, both taken from the lifting matrix (§2.3.3, §2.3.4).”

<!-- p:W-ab7256e3 -->
- **Ch. 5 §5.3.1 Part A: Lifting Devices** (1 paragraph: p049) — “For activities in frequency band F1, more often than once a year, a fixed device is preferred wherever a device is needed (above W1) and it is possible; otherwise the top-ranked method, permanent or portable, is selected (§2.3.8).”

<!-- p:W-f94fa8ed -->
- **Ch. 7 §7.1 The Mechanical Handling Philosophy** (1 paragraph: p006) — “The client's team issues the client philosophy, the input; the engineering, procurement and construction (EPC) contractor's team writes the project edition (Revisions A to D), adding the project-specific studies and any exceptions; the disciplines and vendors that receive it; who accepts each finding | | 4 | …”

<!-- p:W-ba2e9cf8 -->
- **Ch. 7 §7.1.1 What the Document Is and When It Is Written** (1 paragraph: p188) — “These are the weight and frequency bands, the zone grid and the ranking weights of the lifting matrix (Chapter 2), the laydown zones and transfer points (Chapter 3), the crane staging basis (Chapter 4) and the basis for lifting devices, scaffolding and other aids (Chapter 5).”

<!-- p:W-5a9e36b1 -->
- **Ch. 9 §9.1 Requirements for a Mechanical Handling Tool** (2 paragraphs: p007, p008) — “Ch. 2 §2.3.1 | | T2 | Hold weight bands, frequency bands, zone grid, method classes and ranking scales as project data, and recompute zones when they change | Each project sets its own matrix; values in the code impose one project on the next | Ch. 2 | | T3 | Link each part and device to its objects in the 3D model, …”

<!-- p:W-a4950946 -->
- **Ch. 9 §9.3.7 Steps 9 and 10: Specify, Select or Build the Tool, or Keep a Minimum Register (T12)** (2 paragraphs: p174, p176) — “| Col. | Column | What it holds | Rule | Filled by (chapter) | |---|---|---|---|---| | 1 | Item tag | Equipment tag as in the model and the CMMS | Same identifier in all three systems (§9.3.7) | Ch. 2 §2.3.1 | | 2 | Part | Removable equipment part and maintenance activity | One row per part and activity; never one …”

<!-- p:G-chapters-more -->
_…and 3 more sections; search the audit tool for the keyword._
<!-- /auto:chapters -->

<!-- p:c009 -->
## Author's practice (his study tool, via research.md)

<!-- auto:practice -->
<!-- p:G-practice -->
_None found._
<!-- /auto:practice -->

<!-- p:c010 -->
## Literature (settled citation registers)

<!-- p:c011 -->
Selected by keyword match from `citations/*.jsonl`; phrased as the source's view, never the author's rule.

<!-- auto:literature -->
<!-- p:G-literature -->
_No settled register item matches this keyword yet._
<!-- /auto:literature -->

<!-- p:c012 -->
## Research notes

<!-- p:c013 -->
Web research filed in the chapters' `research.md`. [S] and [B] items count as `[CHECK]`.

<!-- auto:research -->
<!-- p:G-research -->
_No research.md item matches this keyword yet._
<!-- /auto:research -->

<!-- p:c014 -->
## Standards and other references

<!-- auto:standards -->
<!-- p:G-standards -->
_None yet. Requested from RES._
<!-- /auto:standards -->

<!-- p:c015 -->
## Open items

<!-- p:c016 -->
- `[ASK]` What should the book say about “Frequency band” that the sources above do not?

<!-- p:c017 -->
## Related cards

<!-- auto:related -->
<!-- p:G-related -->
[Weight band](weight-band.md) · [Zone (lifting matrix)](zone.md) · [Removal frequency](removal-frequency.md) · [Lifting matrix](lifting-matrix.md) · [Risk matrix](risk-matrix.md) · [Removable equipment component](removable-equipment-component.md) · [Handling class](handling-class.md) · [Weight to consider](item-weight.md) · [Model review (30/60/90%)](model-review.md) · [Shutdown handling procedure](shutdown-handling-procedure.md)
<!-- /auto:related -->

<!-- p:c018 -->
## Sources

<!-- auto:sources -->
<!-- p:G-sources -->
_See the entries above._
<!-- /auto:sources -->
