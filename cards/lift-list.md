<!-- p:c001 -->
# Lift list

<!-- card: lift-list -->
<!-- p:c002 -->
**Group:** Cranes · **Home:** Ch. 4 · **In drafts:** Ch. 4, Ch. 10 · **mh:** F2 · **Aliases:** `lift lists?`

<!-- p:c020 -->
## Reader card

<!-- p:c019 -->
**Lift list** — The list of crane lifts from which the preliminary lifting capacity calculation starts: one line per lift, drawn from the lifting matrix lines whose selected method uses a mobile crane.

<!-- p:c021 -->
- It carries the weight of every lift, and the weight source: an estimate early in design, replaced by vendor data when they arrive.

<!-- p:c022 -->
- Each line records the tag, the removable equipment part, the [hook load](hook-load.md) and its make-up, the lift and set-down points, the hook height needed, routine or shutdown work, and the frequency.

<!-- p:c023 -->
- Every removal is two jobs, removal and reinstatement. The list records the reinstatement lift where it differs from the removal in load or path.

<!-- p:c024 -->
- Each line keeps the tag and part of its lifting matrix line, so that a change in one is traced to the other.

<!-- p:c025 -->
**Basis (for review; removed before publication):** Def.: Ch. 4 §4.4.2 p045 and p051 (draft; chapter's own definition). 1: Ch. 4 brief, Checklist "Lift list with weights" (author) + Ch. 4 §4.4.2 p047 (draft: weight source, estimate replaced by vendor data). 2: Ch. 4 §4.4.2 p051 (draft). 3: MEMORY.md Book decisions, "Every removal is two jobs" (author, confirmed 2026-12-07) + Ch. 4 §4.4.2 p050 (draft). 4: Ch. 4 §4.4.2 p045 (draft). `[DRAFT for author approval, Claude 2026-12-07]`

<!-- auto:see -->
<!-- p:G-see -->
**In the book:** Ch. 4 §4.3 How We Get There · Ch. 4 §4.3.2 Step 2: Build the Lift List · Ch. 10 §Index of Blank Templates
<!-- /auto:see -->

<!-- p:c003 -->
## Definition

<!-- p:c004 -->
`[ASK: the author's working definition of “Lift list”]` Candidate published definitions, if any, are listed below.

<!-- auto:definitions -->
<!-- p:G-definitions -->
_No published definition from RES yet._
<!-- /auto:definitions -->

<!-- p:c005 -->
## What the author has said

<!-- p:c006 -->
Verbatim lines from the record of the author's decisions (MEMORY.md, the briefs, the “Author decisions” in the chapters' notes) and from his review notes, each with its source. Copied as written, never reworded; unsettled lines are labelled; process notes about the workers are left out. The drafts are under “In the chapters”.

<!-- auto:author -->
<!-- p:A-3c73d852 -->
- “Lift list with weights · candidate crane positions · radius and capacity per lift · parallel operations considered · crane selected · items requiring layout change flagged · ground loads checked (travel and outriggers) · staging defined with handling safety `[ASK: criteria]` · document labelled "not a lifting plan".” — `Ch. 4 brief.md:46`
<!-- /auto:author -->

<!-- p:c007 -->
## In the chapters

<!-- p:c008 -->
Where the drafts use the keyword, by section, with the paragraph IDs of the audit tool.

<!-- auto:chapters -->
<!-- p:G-chapters-status -->
Drafts are written by Claude (ghostwriter) with the author and are not his words until he has reviewed them. Status in the audit tool: Ch. 4 author review · Ch. 10 author review.
<!-- p:W-c3e4b871 -->
- **Ch. 4 §4.3 How We Get There** (1 paragraph: p031) — “They cover the lift list, the candidate crane positions and the handling safety check that decides which positions and lift paths are acceptable.”

<!-- p:W-4c331d08 -->
- **Ch. 4 §4.3.2 Step 2: Build the Lift List** (4 paragraphs: p045, p049, p050, p051) — “**Where the lifts come from.** The lift list is drawn from the lifting matrix of Chapter 2.”

<!-- p:W-64c5957a -->
- **Ch. 4 §4.4.1 The Unit and Its Lift List** (1 paragraph: p125) — “**Table 4.6 — Lift list** (illustrative; first pass with the hook block of the 100 t class)”

<!-- p:W-11f34844 -->
- **Ch. 4 §4.7 Checklist** (1 paragraph: p218) — “| No. | Check (whole calculation) | Y | N | NA | Evidence or reference | Remark | |---|---|---|---|---|---|---| | C4.1 | First page states "not a lifting plan", that every lift is planned under the site regime, and the project's triggers for a complex or critical lift | | | | | | | C4.2 | Lift list drawn from the …”

<!-- p:W-ac4689d7 -->
- **Ch. 10 §Index of Blank Templates** (1 paragraph: p014) — “| Template | What it is for | Location | |---|---|---| | Design-for-maintenance principles sheet | First page of the project's Mechanical Handling Philosophy: the generic principles of design for maintenance | Figure 1.1, §1.1 | | Checklist 1, C1.1–C1.14 | Design for maintenance, per part and for the whole project | …”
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
<!-- p:R-0f1405d6 -->
- Cranage and rigging needs are pulled from each job card into a crane schedule and lift list; crane positions and SIMOPS are deconflicted on the plot plan, outside the tool; crane resources are loaded into P6. [B]
  _Source: Ch. 9 research.md, “B. The software landscape › B.7 Task lists and job cards”, line 831._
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
- `[ASK]` What should the book say about “Lift list” that the sources above do not?

<!-- p:c017 -->
## Related cards

<!-- auto:related -->
<!-- p:G-related -->
[Load chart and crane radius](load-chart.md) · [Parallel work](parallel-operations.md) · [Mobile crane](mobile-crane.md) · [Crane staging](crane-staging.md) · [Ground loads](ground-bearing-pressure.md) · [Hook load](hook-load.md) · [Preliminary lifting capacity calculation](preliminary-lifting-capacity-calculation.md) · [Lifting plan (boundary of Ch. 4)](lifting-plan.md) · [Crane utilisation](crane-utilisation.md)
<!-- /auto:related -->

<!-- p:c018 -->
## Sources

<!-- auto:sources -->
<!-- p:G-sources -->
_See the entries above._
<!-- /auto:sources -->
