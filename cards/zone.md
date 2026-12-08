<!-- p:c001 -->
# Zone (lifting matrix)

<!-- card: zone -->
<!-- p:c002 -->
**Group:** Method and study · **Home:** Ch. 2 · **In drafts:** Ch. 2, Ch. 3, Ch. 6, Ch. 7, Ch. 8, Ch. 9, Ch. 10 · **mh:** C2 · **Aliases:** `zone grid`, `\bW\d-F\d\b`, `handling zones?`, `\bzones?\b(?! ?(1|2|0)\b)(?=.{0,40}(grid|weight|frequen|matrix))`  
**Term:** In the text, a zone is named by its code (e.g. zone W3-F2); only "zone grid" is linked, because "zone" alone also appears in laydown zone and exclusion zone.

<!-- p:c020 -->
## Reader card

<!-- p:c019 -->
**Zone** — The weight band and the frequency band of a removable equipment component, written as the two codes joined, for example W3-F2. The zone is the score of the lifting matrix.

<!-- p:c021 -->
- The zone says whether the maintenance task needs mechanical handling and whether a permanent solution is justified.

<!-- p:c022 -->
- The zone grid assigns candidate handling classes to every zone. The ranking of methods orders the candidates, and the site constraints remove those the location cannot accommodate.

<!-- p:c023 -->
- The two codes are kept, not multiplied into one number: a heavy part removed rarely and a light part removed often need opposite solutions, and the code shows which dimension drives the result.

<!-- p:c024 -->
- The grid is project data, set once per project and written into the Mechanical Handling Philosophy.

<!-- p:c025 -->
**Basis (for review; removed before publication):** Def.: Ch. 2 §2.4.4 p052 (draft); "score" as in MEMORY.md Terminology, Lifting matrix (author). 1: Ch. 2 brief, How we get there 1 (author). 2: Ch. 2 §2.1 p007 and §2.4.4 p052 (draft). 3: Ch. 2 §2.4.4 p053 (draft). 4: Ch. 2 §2.4.4 p052 and §2.4.9 p087 (draft); MEMORY.md Ch. 2 decisions 4, quantification depth (author). `[DRAFT for author approval, Claude 2026-12-07]`

<!-- auto:see -->
<!-- p:G-see -->
**In the book:** Ch. 2 §2.1 The Lifting Matrix · Ch. 2 §2.4.1 The Parts Run Through the Steps · Ch. 3 §3.4 On Site: A Pump Inside a Process Structure · Ch. 7 §7.5.1 The Unit, Its Philosophy and the As-Planned Solution for P-201A · Ch. 9 §9.3.2 Steps 3 and 4: The Register of Removable Equipment Parts and Its Matrices (T1, T2, T8)
<!-- /auto:see -->

<!-- p:c003 -->
## Definition

<!-- p:c004 -->
`[ASK: the author's working definition of “Zone (lifting matrix)”]` Candidate published definitions, if any, are listed below.

<!-- auto:definitions -->
<!-- p:G-definitions -->
_No published definition from RES yet._
<!-- /auto:definitions -->

<!-- p:c005 -->
## What the author has said

<!-- p:c006 -->
Verbatim lines from the record of the author's decisions (MEMORY.md, the briefs, the “Author decisions” in the chapters' notes) and from his review notes, each with its source. Copied as written, never reworded; unsettled lines are labelled; process notes about the workers are left out. The drafts are under “In the chapters”.

<!-- auto:author -->
<!-- p:A-3b94e78e -->
- “| Transportation philosophy | How each item travels to a laydown zone. A philosophy, not a matrix. |” — `MEMORY.md:46`

<!-- p:A-46f66942 -->
- “Quantification depth: Ch. 2 gives the full method once (scales, zone grid, method ranking with weights, expert calibration);” — `MEMORY.md:194`

<!-- p:A-13c20996 -->
- “It is a risk mitigation matrix, as our risk score is higher when handling scores are high... kind of." Reading (RES/EIC, author to confirm): lifting and handling is a risk in itself; maintenance frequency adds the likelihood/exposure dimension; the higher the handling zone (weight band and frequency band, kept as two codes, not multiplied: Ch. 2 :232), the more mitigation the matrix prescribes; read inversely, it is a risk matrix.” — `MEMORY.md:234`

<!-- p:A-4d06dd90 -->
- “Author: "Basicly our matrix is a risk mitigation matrix, so it's inverse is a risk matrix… it's a nice addition to the handling matrix." Lifting and handling is a risk in itself; maintenance frequency adds the likelihood (exposure) dimension; a higher handling zone (weight and frequency kept as two codes, never multiplied into a risk number; see "Why a zone and not a product") calls for more mitigation (a better method).” — `Ch. 2 brief.md:65`

<!-- p:A-7019f6b9 -->
- “**Quantification depth:** Ch. 2 sets out the full method once (scales, zone grid, ranking of methods on risk / ease of operation / lifetime cost with weights, calibration with experts);” — `Ch. 2 notes.md, Author decisions:43`
<!-- /auto:author -->

<!-- p:c007 -->
## In the chapters

<!-- p:c008 -->
Where the drafts use the keyword, by section, with the paragraph IDs of the audit tool.

<!-- auto:chapters -->
<!-- p:G-chapters-status -->
Drafts are written by Claude (ghostwriter) with the author and are not his words until he has reviewed them. Status in the audit tool: Ch. 2 author review · Ch. 3 author review · Ch. 6 author review · Ch. 7 author review · Ch. 8 author review · Ch. 9 author review · Ch. 10 author review.
<!-- p:W-615cfe91 -->
- **Ch. 2 §2.1 The Lifting Matrix** (3 paragraphs: p005, p009, p010) — “**Figure 2.1 — Zone grid** (weight band × removal frequency band → handling class)”

<!-- p:W-06f96344 -->
- **Ch. 2 §2.3 How We Get There** (1 paragraph: p027) — “Steps 2 to 6 are done once per project: set the weight bands, set the frequency bands, build the zone grid, define the method classes and rank them.”

<!-- p:W-13932601 -->
- **Ch. 2 §2.3.1 Step 1: List the Removable Equipment Parts** (1 paragraph: p031) — “**Dimensions and centre of gravity.** Size and the position of the centre of gravity matter as much as weight. A long, light part may need two lifting points; a part with an offset centre of gravity, such as a valve with its actuator, hangs at an angle from a single hook unless it is rigged for it. Dimensions also …”

<!-- p:W-1b4f725a -->
- **Ch. 2 §2.3.4 Step 4: The Zone Grid** (2 paragraphs: p052, p150) — “**From two dimensions to a zone.** The weight band and the frequency band of a part together give its **zone**, written as the two codes joined: a pump motor of 450 kg removed every two years is in zone W3-F2.”

<!-- p:W-fe9785a7 -->
- **Ch. 2 §2.3.6 Step 6: Rank the Methods** (3 paragraphs: p068, p069, p142) — “Table 2.6 shows the ranking for a part in zone W3-F2, such as a pump motor or a safety valve removed every two years, with illustrative weights of 0.5 for risk, 0.3 for ease of operation and 0.2 for cost.”

<!-- p:W-9a492ab8 -->
- **Ch. 2 §2.3.8 Step 8: Select the Method, State Its Conditions and Keep the Matrix Alive** (1 paragraph: p085) — “A part in zone W4-F1 may have no headroom for a monorail, no steel for a fixed lifting point, no floor for a floor crane and no hook approach for a mobile crane.”

<!-- p:W-ca24da4e -->
- **Ch. 2 §2.4.1 The Parts Run Through the Steps** (8 paragraphs: p093, p133, p094, p144, p095, p096 …) — “**Filter F-202.** The cover weighs 60 kg according to the vendor, and it is removed every 6 months to change the element: zone W3-F1.”

<!-- p:W-00a30ea8 -->
- **Ch. 2 §2.4.2 Where the Site Overrules the Grid** (1 paragraph: p099) — “Its zone, W3-F2, makes a dedicated device a candidate, and the ranking puts a manual monorail first: a beam running from above the motor to the rack edge, where the motor could be lowered onto a trolley or picked up by a crane.”

<!-- p:W-0f736452 -->
- **Ch. 2 §2.6 Back to the Drawing Board** (1 paragraph: p106) — “Where the site rules out every candidate method of a part's zone, the matrix reports that the part is not maintainable as designed.”

<!-- p:W-cd40d554 -->
- **Ch. 7 §7.5.1 The Unit, Its Philosophy and the As-Planned Solution for P-201A** (2 paragraphs: p142, p144) — “It contained the principles sheet, the bands, zone grid, handling classes and ranking weights of the lifting matrix, and an assumed shutdown cycle, marked for confirmation by the client.”

<!-- p:W-cc100c7b -->
- **Ch. 9 §9.3.2 Steps 3 and 4: The Register of Removable Equipment Parts and Its Matrices (T1, T2, T8)** (3 paragraphs: p031, p035, p036) — “CMMS technical object | | Loose gear | Project | Studies | | Zone (handling, crane staging, laydown) | Project | Studies; devices; views and images | | Route, transfer point, hatch | Project | Handling sequences | | Matrix | Project | Zone or class from weight and frequency |”

<!-- p:W-a4950946 -->
- **Ch. 9 §9.3.7 Steps 9 and 10: Specify, Select or Build the Tool, or Keep a Minimum Register (T12)** (2 paragraphs: p174, p176) — “| Col. | Column | What it holds | Rule | Filled by (chapter) | |---|---|---|---|---| | 1 | Item tag | Equipment tag as in the model and the CMMS | Same identifier in all three systems (§9.3.7) | Ch. 2 §2.3.1 | | 2 | Part | Removable equipment part and maintenance activity | One row per part and activity; never one …”

<!-- p:G-chapters-more -->
_…and 13 more sections; search the audit tool for the keyword._
<!-- /auto:chapters -->

<!-- p:c009 -->
## Author's practice (his study tool, via research.md)

<!-- auto:practice -->
<!-- p:X-4638a70a -->
- **Lifting matrix as he sets it up:** a **zone** is chosen from item weight × maintenance frequency (e.g. zone "H3" stored per study); the zone gives the device class: manual, portable, or permanent (monorail, davit, pad-eye), manual or powered. Thresholds are **project data, not code**, because they change per client. *(link: matches the brief's dimensions 1–2; the zone is the "score".)*
  _Source: Ch. 2 research.md, “Author's practice: mh_navis (side reference, added 2026-12-07)”, line 63. How the author works in practice (his own study tool; the folder name is not the tool's name); not his rule until he confirms. Client-typical values stay out of the book._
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
<!-- p:R-bed5a7b1 -->
- 3 Transportation philosophy · Transport class; handling ways, transfer points, hatches; laydown and handling zones
  _Source: Ch. 9 research.md, “A. The recommended tool, in general functional terms › A.6 Inputs, outputs and mapping onto Ch. 1–8”, line 231._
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
- `[ASK]` What should the book say about “Zone (lifting matrix)” that the sources above do not?

<!-- p:c017 -->
## Related cards

<!-- auto:related -->
<!-- p:G-related -->
[Lifting matrix](lifting-matrix.md) · [Weight band](weight-band.md) · [Frequency band](frequency-band.md) · [Laydown zone](laydown-zone.md) · [Risk matrix](risk-matrix.md) · [Removable equipment component](removable-equipment-component.md) · [Handling class](handling-class.md) · [Removal frequency](removal-frequency.md) · [Weight to consider](item-weight.md) · [Transportation philosophy](transportation-philosophy.md)
<!-- /auto:related -->

<!-- p:c018 -->
## Sources

<!-- auto:sources -->
<!-- p:G-sources -->
_See the entries above._
<!-- /auto:sources -->
