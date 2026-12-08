# LITERATURE.md — Where the existing bricks are, and where they are missing

This file maps the book against the existing literature across the whole field of mechanical handling. For each topic it records what the literature already covers (with citation register IDs), what it does not cover, and which chapter of this book is proposed to fill the gap. It is the research basis for the author's contribution: the book completes the existing knowledge rather than repeating it.

- **Owner:** research session; generated from the citation registers in `citations/` (see `citations/README.md`).
- **Status:** 2026-12-07. First full version after the book review method: every book extracted twice independently, compared, then settled against the text.
- **No quotes in this file.** Short, credited quotes live in the registers (`citations/<KEY>.md`) and in each chapter's `extracts.md`. This file gives paraphrased findings and register IDs only.

## 1. How to read this file

### 1.1 Layers

Every verdict says which layer it covers:

| Layer | What it is | Status |
|---|---|---|
| **Books** | The six books held locally: Gullo & Dixon 2021 (GD21), Dhillon 1999 (DH99), McLeod 2015 (MC15), Barker 2017 (BA17), Sutton 2017 (SU17), Stewart & Lewis 2012 (SL12). Full references in `citations/README.md` and `REFERENCES.md`. | Complete: 3,519 settled items. |
| **Standards and web** | NORSOK, LOLER, EN, ASME, API, DNV, HSE and other guidance, from the web research rounds (`chapters/chNN-*/research.md`, tagged [V]/[S]/[B]) and the keyword card research (`cards/_res/res-cards.jsonl`). | Partial. Standards are mostly paywalled; often only scope and title have been verified. |

### 1.2 Verdict wording

- **"Not found in the six books (checked by search)"** means two things. First, no settled register item covers the topic. Second, a targeted keyword search of the full texts (§4) found nothing, or found only passing mentions. It does **not** mean the topic is absent from all literature. Standards and other books may cover it; where we know they do, the "Standards and web" column says so.
- **Thin** means a few items exist, usually lateral or general, with no method behind them.
- **Home** is the chapter proposed to carry the topic. **It is a proposal for the author**, not a decision.
  - Where a chapter boundary is still open in `MEMORY.md` → Open questions → Chapter boundaries, the home reads **"home: pending author (OQ n)"**.
  - Boundaries the author has already settled are applied: OQ 8 shutdowns → Ch. 7; OQ 9 handling safety → Ch. 3 (areas) and Ch. 4 (crane staging), scaffolding → Ch. 5, confined space still pending.

### 1.3 Chapter titles used

| Ch. | Title |
|---|---|
| 1 | Design for maintenance as a philosophy |
| 2 | The lifting matrix |
| 3 | Transportation philosophy |
| 4 | Crane operations and preliminary lifting capacity |
| 5 | Lifting devices, scaffolding and other aids |
| 6 | Model reviews at 30, 60 and 90% |
| 7 | Life cycle of the mechanical handling study (§7.1 the Mechanical Handling Philosophy) |
| 8 | Practical approach by item type |

## 2. The taxonomy: mechanical handling in its entirety

Every register item carries 1–3 codes (`mh`) from this taxonomy, so the literature can be laid against the whole field. **The names below are working names; the author may rename any of them.** They use the book's terminology (`MEMORY.md`) where one exists: for example "lifting matrix", "preliminary lifting capacity calculation", "laydown zone" (never "laydown area"), "transfer point", "under sky", "shutdown handling procedures".

| Group | Codes |
|---|---|
| **A Philosophy and evidence** | A1 definitions (maintainability, maintenance, accessibility) · A2 design-for-maintenance principles · A3 cost, life cycle cost, benefit evidence · A4 incidents, "why bother" · A5 human factors of maintenance work |
| **B Maintenance demand** | B1 maintenance activities and types · B2 removal frequency, intervals, RCM/CBM · B3 criticality |
| **C Handling method selection (lifting matrix)** | C1 manual handling limits · C2 method selection, thresholds, matrices · C3 risk ranking of handling methods · C4 site constraints (headroom, lifting point height, space) |
| **D Access and layout** | D1 plot plan, siting, spacing · D2 maintenance clearances and removal space · D3 platforms, ladders, stairs, walkways · D4 valve and instrument access |
| **E Transport (transportation philosophy)** | E1 routes, roads, clear heights · E2 laydown zones · E3 transfer points, hatches, drop zones · E4 transport devices (trolleys, forklifts, trucks) · E5 offshore offloading, supply boat |
| **F Cranes** | F1 mobile crane access and positions (crane staging) · F2 crane sizing, capacity, load charts (preliminary lifting capacity calculation) · F3 lifting operations and lifting plans (by others) · F4 ground bearing pressure, crane pads · F5 offshore and pedestal cranes |
| **G Lifting devices, scaffolding and other aids** | G1 lifting points, padeyes, lugs, hitch points · G2 davits · G3 monorails, runway beams, trolleys, hoists, trestles · G4 overhead travelling cranes, gantries · G5 rating, marking, testing, inspection, certification · G6 loose gear, rigging, slings |
| **H Design process** | H1 design and model reviews · H2 checklists · H3 HFE / maintainability programme in projects · H4 vendors, packages, skids · H5 requirements, philosophy documents, design criteria |
| **I Life cycle and operations** | I1 MOC and modifications · I2 as-built, verification, handover · I3 work instructions, procedures, task analysis · I4 maintenance planning, CMMS, work orders · I5 shutdowns ("turnaround" is a synonym; shutdown handling procedures) · I6 isolation, energy control, blinding · I7 inspection |
| **J Item types** | J01 vessels, drums · J02 pumps · J03 compressors · J04 turbines, motors, fans · J05 shell-and-tube exchangers · J06 other exchangers · J07 air coolers · J08 valves · J09 safety and relief valves · J10 piping, spools, blinds, supports · J11 filters, strainers · J12 columns, internals, reactors, catalyst · J13 electrical equipment · J14 fired heaters · J15 storage tanks · J16 pipe racks, structures, buildings · J17 instruments · J18 utilities, other |
| **K Safety of handling work** | K1 dropped objects, lifting incidents · K2 working at height, scaffolding · K3 confined space |

## 3. Coverage matrix (books layer)

The table counts settled register items per code and book. An item can carry up to three codes. **Bold** marks 20 or more items; · marks none. "Primary" counts items that are the book author's own statement, data, method or example.

| Code | GD21 | DH99 | MC15 | BA17 | SU17 | SL12 | Total | Primary |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A1 | **98** | **35** | **50** | 5 | **23** | 9 | 220 | 83 |
| A2 | **176** | **58** | **95** | 17 | **43** | 16 | 405 | 315 |
| A3 | **104** | **41** | **68** | 11 | 7 | 12 | 243 | 168 |
| A4 | **28** | 9 | **115** | · | **37** | 9 | 198 | 117 |
| A5 | **93** | **44** | **310** | 1 | **67** | 8 | 523 | 330 |
| B1 | **74** | 11 | **22** | 15 | **41** | **69** | 232 | 184 |
| B2 | **120** | **44** | 6 | 6 | **34** | 17 | 227 | 143 |
| B3 | **38** | **33** | 6 | 4 | **21** | 1 | 103 | 56 |
| C1 | **28** | 14 | 17 | 1 | 14 | · | 74 | 48 |
| C2 | **52** | 18 | 19 | 5 | 10 | 1 | 105 | 65 |
| C3 | 17 | 4 | 15 | 1 | 10 | · | 47 | 24 |
| C4 | 9 | 3 | 1 | 13 | 12 | 1 | 39 | 36 |
| D1 | 6 | 2 | 12 | **50** | **93** | 2 | 165 | 126 |
| D2 | **55** | **23** | **27** | **23** | **52** | **38** | 218 | 176 |
| D3 | 3 | · | **35** | **20** | **49** | · | 107 | 90 |
| D4 | 12 | 1 | **37** | 8 | **41** | · | 99 | 88 |
| E1 | 15 | 1 | 4 | 11 | **44** | 7 | 82 | 72 |
| E2 | 7 | 1 | 2 | 2 | 19 | 6 | 37 | 33 |
| E3 | 1 | 2 | 1 | 6 | 4 | · | 14 | 9 |
| E4 | 19 | 2 | 2 | 1 | **24** | 2 | 50 | 32 |
| E5 | · | · | 1 | · | **20** | · | 21 | 13 |
| F1 | · | · | · | 4 | **20** | 4 | 28 | 27 |
| F2 | 1 | · | · | · | 1 | 1 | 3 | 3 |
| F3 | · | 4 | · | 1 | **22** | · | 27 | 20 |
| F4 | 1 | · | · | 6 | 5 | · | 12 | 10 |
| F5 | · | · | 1 | · | **21** | · | 22 | 10 |
| G1 | 12 | 4 | · | 3 | 7 | 5 | 31 | 24 |
| G2 | · | · | 2 | 6 | 4 | 2 | 14 | 13 |
| G3 | 7 | 3 | · | 11 | 3 | · | 24 | 18 |
| G4 | 1 | · | 1 | 4 | 5 | · | 11 | 9 |
| G5 | 7 | 8 | 1 | 1 | 13 | 1 | 31 | 16 |
| G6 | 12 | · | · | · | 9 | 3 | 24 | 20 |
| H1 | **88** | **25** | **67** | 13 | 11 | 1 | 205 | 161 |
| H2 | **51** | 16 | **20** | 11 | 8 | 6 | 112 | 84 |
| H3 | **83** | **20** | **110** | 3 | 12 | · | 228 | 134 |
| H4 | 14 | 8 | **27** | 7 | 7 | 9 | 72 | 52 |
| H5 | **143** | 13 | **71** | 16 | **42** | **23** | 308 | 178 |
| I1 | **31** | 1 | **21** | 1 | **20** | **47** | 121 | 79 |
| I2 | **37** | 17 | **22** | 2 | **20** | 19 | 117 | 83 |
| I3 | **78** | 7 | **47** | 1 | **65** | 13 | 211 | 155 |
| I4 | **66** | 16 | 9 | · | **22** | 13 | 126 | 92 |
| I5 | 12 | · | 10 | 3 | **25** | 14 | 64 | 55 |
| I6 | 19 | 3 | **29** | 6 | **124** | 2 | 183 | 154 |
| I7 | 6 | 7 | 9 | 6 | **88** | **83** | 199 | 135 |
| J01 | · | · | 14 | **20** | **48** | 14 | 96 | 67 |
| J02 | 14 | 4 | 8 | 18 | **51** | · | 95 | 72 |
| J03 | · | 1 | · | **24** | **30** | · | 55 | 40 |
| J04 | 8 | 5 | 2 | 6 | 17 | 4 | 42 | 30 |
| J05 | · | 2 | · | **23** | **21** | **193** | 239 | 187 |
| J06 | · | · | · | 11 | 2 | **31** | 44 | 23 |
| J07 | · | · | · | 8 | 6 | **27** | 41 | 28 |
| J08 | 3 | 1 | **24** | 12 | **59** | · | 99 | 67 |
| J09 | 2 | 1 | 6 | 11 | **49** | 2 | 71 | 46 |
| J10 | 12 | 2 | 11 | **67** | **143** | 6 | 241 | 162 |
| J11 | · | · | 6 | 3 | 3 | · | 12 | 12 |
| J12 | · | · | 3 | 19 | **21** | 1 | 44 | 25 |
| J13 | 10 | 7 | 1 | 2 | 16 | · | 36 | 21 |
| J14 | · | · | · | 8 | 17 | 14 | 39 | 24 |
| J15 | 1 | · | 10 | 9 | **60** | · | 80 | 42 |
| J16 | · | · | · | 16 | **31** | 1 | 48 | 37 |
| J17 | 4 | · | **33** | 7 | **48** | · | 92 | 59 |
| J18 | 1 | · | 1 | 8 | **46** | 3 | 59 | 37 |
| K1 | **22** | 8 | 5 | · | **45** | 7 | 87 | 68 |
| K2 | 1 | · | 18 | 1 | **27** | · | 47 | 37 |
| K3 | · | 3 | 4 | · | **47** | 2 | 56 | 38 |

**What the matrix shows.**
- The books cover the **why** well: philosophy, cost, human factors, maintainability programmes, requirements and design reviews (A, H). Gullo & Dixon, McLeod and Dhillon carry most of this.
- They cover **layout and item types** through two process-plant books: Sutton for siting, clearances, isolation and valves; Barker for plot plan, piping and equipment layout.
- **Shell-and-tube exchangers** have a dedicated field manual, Stewart & Lewis.
- They are **thin on the handling method itself**: cranes (F), lifting devices (G), transfer points (E3) and site constraints (C4). Here a handful of items, almost all from Barker and Sutton, carry the whole topic.

## 4. Absence check (books layer)

Method: a keyword search of the full local texts of the six books (regular expressions, case-insensitive), run on 2026-12-07 to confirm or reject each thin or empty cell. The table shows the number of hits per book. A hit is not coverage: most are passing mentions, which were then read in context.

| Topic searched | Search terms (abridged) | GD21 | DH99 | MC15 | BA17 | SU17 | SL12 | Reading |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Mechanical handling as a discipline, handling study or method | "mechanical handling", "handling study / philosophy / method", "lifting matrix", "handling matrix" | 0 | 0 | 1 | 0 | 0 | 0 | One hit, McLeod Ch. 21: in a paragraph on HFE requirements he notes that laydown areas and mechanical handling sit with mechanical engineers, one of several disciplines that each hold part of the workplace design, so that no one discipline sees the whole. The register carries the passage (MC15, Ch. 21 items). **The topic itself is not found in the six books.** |
| Removal frequency as a design input | "removal frequency", "frequency of removal", "maintenance frequency" | 0 | 1 | 0 | 0 | 0 | 0 | One passing mention. Frequency appears only as maintenance intervals (RCM, CBM) and as access frequency (Sutton's valve criticality, S-002 via McLeod). |
| Headroom, hook height, lifting point height | "headroom", "hook height", "lifting height" | 0 | 0 | 0 | 9 | 1 | 0 | Barker only (headroom for monorails, road headroom). |
| Crane load chart, rated capacity, outriggers | "load chart", "crane capacity", "rated capacity", "outrigger" | 0 | 0 | 0 | 1 | 1 | 0 | Sutton's 80% capacity lifting-plan trigger; Barker's construction use. |
| Ground bearing pressure, crane pads | "ground bearing / pressure", "bearing capacity", "outrigger pad / mat", "crane mat" | 0 | 0 | 0 | 0 | 1 | 0 | One hit (Sutton, vessel spacing table heading: not about cranes). **Not found.** The F4 register items are about buried services and excavation, not crane ground loads. |
| Pedestal or offshore crane | "pedestal crane", "offshore crane", "platform crane" | 0 | 0 | 0 | 0 | 3 | 0 | Sutton only. |
| Mobile crane positions | "mobile crane", "crawler crane", "crane access / position / location / pad" | 0 | 0 | 0 | 10 | 1 | 0 | Barker (crane space behind towers, auxiliary roads); Sutton states the principle (turning radii, 24 m between racks). |
| Safe working load, WLL, load test, certification | "SWL", "WLL", "safe working load", "working load limit", "load test", "proof load" | 0 | 0 | 0 | 0 | 0 | 2 | Two hits, both Stewart & Lewis (not lifting equipment). **Not found** for lifting equipment. |
| Padeyes, lifting lugs, hitch points | "pad eye", "lifting lug", "hitch point", "lifting point", "eyebolt" | 0 | 0 | 0 | 4 | 1 | 1 | Thin. |
| Davits | "davit" | 0 | 0 | 1 | 9 | 1 | 0 | Barker mainly. |
| Monorails, hoists, trestles, gantries | "monorail", "runway / trolley beam", "hoist", "chain block", "trestle", "A-frame", "gantry" | 2 | 2 | 0 | 18 | 10 | 0 | Barker mainly. |
| Overhead travelling cranes | "overhead (travelling) crane", "bridge crane", "EOT" | 1 | 0 | 1 | 0 | 1 | 0 | Passing mentions. |
| Slings, shackles, rigging | "sling", "shackle", "rigging" | 1 | 0 | 0 | 1 | 13 | 0 | Sutton (sling inspection, tag lines). |
| Transfer points, hatches, drop zones, laydown | "hatch", "drop zone / area", "transfer point", "laydown" | 0 | 1 | 3 | 6 | 32 | 0 | Laydown zones are mentioned often in Sutton (offshore); transfer points between levels are not found. |
| Transport devices | "trolley", "forklift", "pallet", "dolly", "skates", "air cushion" | 0 | 0 | 0 | 5 | 5 | 0 | Thin. |
| Removable spools, break flanges | "removable spool", "spool piece", "break (out) flange", "spectacle blind" | 0 | 0 | 0 | 4 | 7 | 0 | Barker and Sutton; principle only. |
| Dropped objects | "dropped object", "falling object", "dropped load" | 0 | 0 | 4 | 0 | 12 | 0 | Sutton and McLeod. |
| Scaffolding | "scaffold" | 0 | 0 | 9 | 0 | 10 | 0 | As the thing to avoid (permanent access preferred); not as a designed-in means of access. |
| Crane or scaffolding cost | "crane hire / rental / cost", "scaffold(ing) cost" | 0 | 0 | 0 | 0 | 0 | 0 | **Not found** as data. McLeod gives one example of the cost of temporary scaffolding (register MC15-05-051). |
| Shutdowns (turnarounds) | "turnaround", "shutdown" | 10 | 1 | 15 | 9 | 89 | 9 | Present in general terms (blinds, RBI, bundle pulls, opportunistic maintenance). |

## 5. Topic by topic: what the books say, what they do not, where it goes

Columns:
- **Items (P)**: settled items, with the primary-level count in brackets.
- **Books cover**: a paraphrase, with example register IDs. The full list is in `citations/<KEY>.md`; filter by `mh`.
- **Not found / thin (books)**: verdicts for the books layer only.
- **Standards and web**: what we know from the other layer (`research.md`, card research).
- **Home**: a proposal for the author.

### A Philosophy and evidence

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| A1 Definitions | 220 (83) | Maintainability, maintenance, accessibility, modularisation, interchangeability, RCM, CBM, availability (DH99-03-001, DH99-05-012, GD21-09-006). | No definition of **mechanical handling**, **handling study** or **removal** as a maintenance event. | The IEC 60050-192 / EN 13306 maintenance vocabulary is not yet checked [CHECK]. | Ch. 1 |
| A2 Design-for-maintenance principles | 405 (315) | General principles, plenty of them: access without removing other parts, modularisation, captive fasteners, error-proofing (DH99-02-006, GD21-09-002, BA17-02-015). App. A of Gullo & Dixon is a checklist of them. | Principles are generic (product and military). **None is stated as a handling rule for a process plant**, i.e. Rules 1–9 as a set. Each rule has scattered analogues; see the Rule column in the registers. | Havtil Facilities Regs §13 (handling of materials). | Ch. 1 |
| A3 Cost, LCC, benefit evidence | 243 (168) | Committed-cost curve (DH99-08-003, GD21-12-002; the figures vary between books and chapters, see register notes); ownership against acquisition cost (DH99-08-024); project HFE benefit figures (McLeod Ch. 5); compressor at grade against elevated (BA17 Ch. 8). | **No cost data for handling itself**: crane hire, scaffolding, rigging hours, downtime caused by poor removal provisions. One temporary-scaffolding example (MC15-05-051). | Not researched. | Ch. 1 (why bother) |
| A4 Incidents, why bother | 198 (117) | Maintenance accident statistics, design-induced errors, incidents (McLeod: Buncefield, Formosa, pig launcher; Sutton: HF tank nozzle dropped load, Piper Alpha PSV) (MC15-03-011, SU17-11-003). | No collected evidence of **handling** incidents caused by design (as opposed to operational lifting incidents). | EU-OSHA 2010 and HSE pages cited by Gullo & Dixon [B]. | Ch. 1 |
| A5 Human factors of maintenance work | 523 (330) | Very rich: McLeod (whole book), Gullo & Dixon Ch. 10, Dhillon Ch. 6 (DH99-06-001, GD21-10-057, MC15-15-008). | Thin on **handling-specific** human factors: carrying, rigging, line of fire under load. | MIL-STD-1472H, ASTM F1166 (via McLeod and Sutton). | home: pending author (OQ 11) |

### B Maintenance demand

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| B1 Maintenance activities and types | 232 (184) | Activities per equipment (Stewart & Lewis on exchangers: cleaning, plugging, retubing, bundle pulls; Barker §3.7 activity column; Gullo & Dixon's maintenance concept) (SL12-03-034, BA17-05-010, GD21-04-091). | No list that turns maintenance activities into **removal events per item type**. | — | Ch. 2 (demand side), Ch. 8 (per item) |
| B2 Removal frequency, intervals | 227 (143) | RCM and CBM theory, intervals, inspection intervals (DH99-09-031, GD21-09-032, SU17-09-011). | **Removal frequency as a handling design input: not found** (§4). Gullo & Dixon note that OEM intervals serve warranty, not the operating context (register GD21 Ch. 9). | NORSOK Z-008 (criticality and maintenance): edition not verified [CHECK]. | Ch. 2 |
| B3 Criticality | 103 (56) | FMECA, risk priority number, criticality matrices; Sutton's valve criticality (SU17-16-020, GD21-A-132). | Criticality of the **handling task** (consequence of a failed or slow removal) not found. | NORSOK Z-008 [CHECK]; S-002 frequency × criticality for permanent access (2004 via McLeod). | Ch. 2 |

### C Handling method selection (lifting matrix)

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| C1 Manual handling limits | 74 (48) | Dhillon Table 6.2 (lift capacity by height, 1956 data); Barker's 135 kg "manual or trestle" line; NIOSH via Sutton; Gullo & Dixon manual lifting factors (DH99-06-008, BA17-03-042, GD21-10-053). | No current European or O&G limits in the books; Barker's figure is far above ergonomic limits (a source value, flagged). **The author has set his own weight bands** (`MEMORY.md`, Ch. 2 decisions); the published bands here are to be **cited alongside** them. | ABS c. 2015 (11/20/40 kg) [V, medium]; ISO 11228-1, EN 1005-2 [CHECK]; HSE L23 and MAC tool [B]. | Ch. 2 |
| C2 Method selection, thresholds, matrices | 105 (65) | **Barker §3.7: device per item and activity, weight cut-offs only (135 kg, 900 kg), no frequency** (BA17-03-038, BA17-03-039). Frequency analogues: Sutton's valve criticality (use more or less than about once every 6 months → access type) (SU17-16-020); NORSOK S-002 (2004 via McLeod) frequency × criticality for permanent access. Scoring analogues: RPN and weighting tables (DH99-04-028, GD21-14-028). | **No lifting matrix (weight × removal frequency → method, then site constraints) found in the six books** (§4). The author has set his weight bands, frequency bands and method classes A–E (`MEMORY.md`); the published bands and analogues here are to be **cited alongside**, not treated as gaps. | **Partly covered in standards.** The ABS design-stage materials handling study lists items, weights, locations, handling frequency and lifting method [V, medium]. NORSOK R-002 Annex B covers material handling, but its content is not verified [CHECK]. Havtil §13/§11 lists what handling design must consider [V]. None found gives a scoring method. | Ch. 2; Barker table: home: pending author (OQ 7) |
| C3 Risk ranking of methods | 47 (24) | Generic risk matrices (MIL-STD-882 via Gullo & Dixon, Sutton) (GD21-10-026, SU17-01-014); McLeod on bias in risk ranking (MC15-12-022). | **Ranking handling methods by risk, ease and cost (including inspection of fixed devices) not found.** | — | Ch. 2 |
| C4 Site constraints | 39 (36) | Barker: equipment elevations, headroom for monorails, stacked exchangers; Sutton: clearances for mobile equipment, lifting equipment for blinds; Gullo & Dixon App. A lifting and space restrictions (GD21-A-077, SU17-02-040, BA17-06-011). | Site constraints **deciding between permanent and portable solutions** not found. | ABS headroom multiplier for manual limits [S]. | Ch. 2 |

### D Access and layout

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| D1 Plot plan, siting, spacing | 165 (126) | Well covered: Barker Ch. 3, Sutton Ch. 2 (spacing, sequence, checklists) (SU17-02-013, BA17-03-026). | Handling not used as a **siting driver** beyond crane access mentions. Sutton's spacing Tables 2.2–2.3 are empty in the local copy [CHECK print]. | CCPS siting, Mecklenburgh, Bausbacher & Hunt [B]. | home: pending author (OQ 6) |
| D2 Maintenance clearances, removal space | 218 (176) | RTJ dismantling space, rotor and bundle removal space, removal without piping dismantling, access by maintenance frequency (BA17-02-011, SU17-18-010, GD21-10-044). | Clearances are given per case; **no removal envelope method** (removal path from foundation to laydown zone). | API 660/661/610 removal clearances [B]. | home: pending author (OQ 6); Rules 2–3 in Ch. 1, item detail in Ch. 8 |
| D3 Platforms, ladders, stairs | 107 (90) | Dimensions (Barker, Sutton), access by use frequency (SU17-02-039, BA17-03-035). | — | NORSOK S-002, C-002 [S]. | home: pending author (OQ 6) |
| D4 Valve and instrument access | 99 (88) | Valve location, criticality, permanent access for critical valves (SU17-16-036, MC15-04-028). | Valve **handling** (weight, removal) thin; access well covered. | S-002:2025 §7.7 valve access [S]. | home: pending author (OQ 6); valves in Ch. 8 |

### E Transport (transportation philosophy)

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| E1 Routes, roads, clear heights | 82 (72) | Clear heights under piping (Sutton), road widths and turning radii (Barker), path of travel marked in job plans (SU17-09-022, BA17-03-018). | **Sutton states that his transportation chapter covers moving fluids, not moving equipment** (register, Sutton Ch. 7 scope item). Item transport routes inside the plant: thin. | Havtil §13: loading areas with provision for forklifts and trolleys [V]; ABS: the study covers transport within and off the installation [V, medium]. | Ch. 3 |
| E2 Laydown zones | 37 (33) | Laydown in plot development, offshore laydown and crane placement, bundle cleaning area (BA17-03-002, SU17-18-019, SL12-03-030). | Sizing of laydown zones and their deck or ground capacity: not found. | HSG221: lift procedures cover the strength and space of the set-down area (laydown zone) [S]. | Ch. 3 |
| E3 Transfer points, hatches, drop zones | 14 (9) | Barker's tower drop area; hatch clearance (S-002 2004 via McLeod); catalyst loading monorail; straight removal path (BA17-11-011, GD21-A-031). | **Transfer points level by level, "under sky" items: not found.** | S-002 hatch sizes (older edition) [S]. | Ch. 3 |
| E4 Transport devices | 50 (32) | Ramps for carts, elevators for materials, PHS&T in Gullo & Dixon (logistics, not plant) (SU17-02-103, GD21-05-037). | Trolleys, skates, forklifts for **item transport in a process plant**: thin. | — | Ch. 3 |
| E5 Offshore offloading, supply boat | 21 (13) | Sutton offshore layout (laydown between boat and final location, crane coverage), McLeod's supply manifold reach (MC15-06-013). | — | NORSOK R-003 material handling plan (OQ 12) [CHECK]. | Ch. 3 (pedestal cranes: home: pending author, OQ 4) |

### F Cranes

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| F1 Mobile crane access, positions | 28 (27) | Sutton: check spacing against crane turning radii; lateral racks 24 m apart for crane booms; avoid lifts over live plant. Barker: crane space behind towers. Stewart & Lewis: crane-supported bundle extractor (SU17-02-020, SU17-02-077, SL12-03-112). | **Crane staging as a design method** (position, reach, parallel activities, expert judgement weighting) **not found.** | — | Ch. 4 |
| F2 Crane sizing, load charts | 3 (3) | Only Sutton's 80% capacity lifting-plan trigger, Gullo & Dixon's crane capacity per task (logistics), and the extractor crane (SU17-08-024, GD21-07-033, SL12-03-113). | **Preliminary lifting capacity calculation: not found** (§4: "load chart", "rated capacity" absent). **Feedback to layout when a crane is oversized: not found.** | Turton et al. excerpt: poor placement forces a tall, expensive crane [S]; manufacturer load charts (author practice: Liebherr). | Ch. 4 |
| F3 Lifting operations, lifting plans (by others) | 27 (20) | Sutton's lifting-plan triggers (5 m from power lines, over live plant, more than one crane, over 80% capacity), pre-lift precautions, tag lines (SU17-08-035). | — (operational; outside the book's output by design) | IOGP 376, NORSOK R-003 / R-005, BS 7121 [S]. | Ch. 4 (boundary only) |
| F4 Ground bearing, crane pads | 12 (10) | Nothing on crane ground loads; items coded F4 are buried services and excavation (BA17-03-044, SU17-07-021). | **Ground bearing pressure: not found** (§4). | CIRIA C703 [B]; Liebherr catalogues (axle loads, outrigger loads), the author's practice. | home: pending author (OQ 1) |
| F5 Offshore and pedestal cranes | 22 (10) | Sutton offshore: crane coverage, dropped crane loads, turbine plumes, personnel transfer; API RP 2D cited (SU17-07-015, SU17-18-004). | Design of **pedestal crane reach as a handling input** thin. | API Spec 2C, API RP 2D, DNV-ST-0378 [S]. | home: pending author (OQ 4) |

### G Lifting devices, scaffolding and other aids

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| G1 Lifting points, padeyes | 31 (24) | Centre of gravity and hoisting points marked (Dhillon, Gullo & Dixon); hoist fittings and hard points; bundle pull holes; lifting devices in structures (DH99-07-013, GD21-05-039, BA17-12-012). | **Padeye design and selection** not found. | ASME BTH-1-2023 [V, medium]; EN 13155; NORSOK R-002 [S]. | Ch. 5 |
| G2 Davits | 14 (13) | Barker: davit or trolley beam sized for the heaviest item; McLeod: davit clashing with a light fitting (BA17-11-010, MC15-06-014). | Davit selection and design inputs thin. | — | Ch. 5 |
| G3 Monorails, hoists, trestles | 24 (18) | Barker: monorails and davits in structures, headroom for monorails, catalyst loading monorail (BA17-12-012, BA17-12-019). | Thin; no method for choosing between fixed and portable devices. | ASME B30.11 / B30.16, EN 14492 [S]. | Ch. 5 |
| G4 Overhead cranes, gantries | 11 (9) | Barker: travelling crane for housed rotating equipment; Sutton: crane inspection (BA17-03-041, SU17-11-011). | Thin. | ASME B30.2, EN 15011 [S]. | Ch. 5 |
| G5 Rating, marking, testing, inspection | 31 (16) | Capacity marking on hoists (Dhillon), crane inspection (Sutton), support-equipment procurement (Gullo & Dixon) (SU17-11-011, GD21-16-028). | **SWL, load test, thorough examination for the plant's life: not found** (§4). | LOLER 1998 (6/12-month thorough examination) [V]; HSE L113 [V]. | Ch. 5 (inspection for life: also Ch. 7) |
| G6 Loose gear, rigging, slings | 24 (20) | Sutton's sling inspection and tag lines, the Stewart & Lewis choker hazard, Gullo & Dixon tool commonality (SL12-03-121, SU17-08-029). | Rigging selection not found. | Card research: OSHA 1910.184, ILO C152, LOLER [V]. | home: pending author (OQ 2) |
| K2 / scaffolding | 47 (37) | — | — | — | Ch. 5 (scaffolding sub-chapter, author decision OQ 9) |

### H Design process

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| H1 Design and model reviews | 205 (161) | Review stages (Dhillon: preliminary, intermediate, final), formal reviews as declared states (Gullo & Dixon), multidiscipline layout agreement; **Barker names the 30/60/90% model review stages** (DH99-02-020, GD21-12-027, BA17-03-003). | **Handling content per review stage, with entry criteria: not found.** McLeod's 90%-review case (permanent access removed for capital cost) shows the failure the book prevents. | IOGP 454 (2nd ed. 2020) [S]; NORSOK S-002 [V]. | Ch. 6 |
| H2 Checklists | 112 (84) | Plot plan, piping safety, pump layout and structure checklists (Barker); Gullo & Dixon App. A; Dhillon's review checklists (BA17-03-030, GD21-05-046). | **A mechanical handling review checklist: not found.** Gullo & Dixon warn about the limits of checklists. | — | Ch. 6 |
| H3 HFE / maintainability programme | 228 (134) | Rich: McLeod Ch. 21, Gullo & Dixon Ch. 3 (MC15-21-005, GD21-03-019). | Who owns handling in the project: not found (McLeod notes that nobody does, Ch. 21). | IOGP 454 [S]. | home: pending author (OQ 11) |
| H4 Vendors, packages, skids | 72 (52) | Vendor unit location (McLeod), vendor requirements (Stewart & Lewis), vendor documentation and FAT (Sutton) (MC15-21-024, SL12-02-066). | **Skid items removable one by one (Rule 6): no direct statement found**; analogues only. | API package standards [B]. | Ch. 1 (Rule 6), Ch. 6 |
| H5 Requirements, philosophy documents | 308 (178) | Requirements quality, maintenance concept, design criteria (Gullo & Dixon); principles against specifications (McLeod); removable items in the design basis (Barker) (BA17-03-010, MC15-06-048). | **A Mechanical Handling Philosophy as a living project document: not found.** | NORSOK R-003 material handling plan (OQ 12) [CHECK]. | Ch. 7 (§7.1) |

### I Life cycle and operations

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| I1 MOC and modifications | 121 (79) | Configuration management, change control (Gullo & Dixon); replacement in kind against MOC (Sutton) (GD21-01-023, SU17-09-002). | **MOC review of handling provisions** (as-built against as-planned study): not found. | LOLER: examination after exceptional circumstances [V]. | Ch. 7 |
| I2 As-built, verification, handover | 117 (83) | Maintainability demonstration (Gullo & Dixon Ch. 12), P&ID as coordinating document (Sutton) (GD21-12-031, SU17-01-019). | **As-built handling study: not found.** | — | Ch. 7 |
| I3 Work instructions, task analysis | 211 (155) | Task analysis (Gullo & Dixon, McLeod), job plans with marked path of travel (Sutton) (GD21-07-025, MC15-07-007, SU17-09-022). | **Per-item handling work instruction derived from the study: not found.** | — | home: pending author (OQ 8, task analysis) |
| I4 Maintenance planning, CMMS | 126 (92) | CMMS feedback, task packaging, spares (SU17-09-005, GD21-06-059). | **Handling steps linked to CMMS task lists: not found.** | — | Ch. 7 |
| I5 Shutdowns | 64 (55) | Gasket protection and bundle cleaning duration at shutdowns (Stewart & Lewis), turnaround reuse (Sutton), opportunistic maintenance and SMED (Gullo & Dixon) (SL12-03-040, SU17-19-007). | **Shutdown handling procedures as input to shutdown projects: not found.** | — | Ch. 7 (author decision, OQ 8) |
| I6 Isolation | 183 (154) | Rich: Sutton's isolation levels and blinds, Barker's isolation valve selection, McLeod's isolation checks (BA17-02-022, SU17-09-034). | Isolation as **designed-in handling access** (blind handling, spectacle blind weight) thin. | — | Rule 9 design in Ch. 1 and Ch. 8; work practice: home: pending author (OQ 3) |
| I7 Inspection | 199 (135) | In-service inspection (Sutton Ch. 11), exchanger inspection (Stewart & Lewis Ch. 3), NDT (SL12-03-002, SU17-09-030). | Inspection of **fixed lifting devices for the plant's life**: thin. | LOLER intervals [V]. | home: pending author (OQ 8, inspection); fixed devices in Ch. 5 |

### J Item types

| Code | Items (P) | Books cover | Not found / thin (books) | Home |
|---|---|---|---|---|
| J01 Vessels, drums | 96 (67) | Vessel types, internals, platforms, nozzles, manway specifications (Barker Ch. 5, Sutton, McLeod) (BA17-05-005, MC15-04-008). | Internals removal handling thin; Murti 2016 (cited by Sutton) is a lead [B]. | Ch. 8 |
| J02 Pumps | 95 (72) | Pump location, not under other equipment, vertical pump removal, API 610 vs ANSI (BA17-07-007, SU17-02-063). | Weights and removal frequency as handling data: not found. | Ch. 8 |
| J03 Compressors | 55 (40) | Barker Ch. 8: at grade or elevated, casing lift, compressor houses (BA17-08-014, BA17-08-012). | — | home: pending author (OQ 5) |
| J04 Turbines, motors, fans | 42 (30) | Turbine inlets, gas turbine removal time cut by design (McLeod via Curole et al.). | Motor handling thin. | Ch. 8 |
| J05 Shell-and-tube exchangers | 239 (187) | **Very rich**: Stewart & Lewis (TEMA types, bundle removal, extractors, stuck bundle escalation), Barker Ch. 6, Sutton (SL12-02-009, SL12-03-112, BA17-06-014). | — | Ch. 8 (extractors: home: pending author, OQ 10) |
| J06 Other exchangers | 44 (23) | Double-pipe (both designs, as the author specified), plate, spiral, plate-fin (SL12-02-003, SL12-03-130). | Plate exchanger handling (plate packs, frame clearance) thin. | Ch. 8 |
| J07 Air coolers | 41 (28) | Forced against induced draft bundle removal, nothing under air coolers (SL12-02-053, SU17-02-069). | Fan and motor handling at height thin. | Ch. 8 |
| J08 Valves | 99 (67) | Location, criticality, control valve removal, butterfly valve at a nozzle (SU17-05-002, BA17-02-033). | Valve weights and handling provisions thin. | Ch. 8 |
| J09 Safety and relief valves | 71 (46) | Removal from a deck or platform (Barker), routine removal for testing (Sutton), Piper Alpha (BA17-12-007, SU17-19-031). | — | Ch. 8 |
| J10 Piping, spools, blinds, supports | 241 (162) | Break flanges, blind access and handling, supported piping at machines (BA17-06-016, SU17-10-028, SU17-04-010). | **Piping staying supported when an item is removed (Rule 7): no direct statement found**; Barker supports it only indirectly (register notes). | Ch. 8 (Rules 7–8 principle in Ch. 1) |
| J11 Filters, strainers | 12 (12) | Duplex filter incidents (McLeod), temporary and suction strainers (Barker) (MC15-06-032, BA17-07-009). | Filter element and basket handling: thin. | Ch. 8 |
| J12 Columns, internals, catalyst | 44 (25) | Tower maintenance items, platform widths, catalyst change frequency (Barker Ch. 10–11) (BA17-11-009). | **Catalyst handling and tray removal logistics: thin.** | home: pending author (OQ 5) |
| J13 Electrical equipment | 36 (21) | Electrical isolation, shock thresholds, rollout racks (Gullo & Dixon App. A) (DH99-07-008, GD21-A-050). | Transformer and switchgear handling: not found. | Ch. 8 |
| J14 Fired heaters | 39 (24) | Heater siting, spacing by shutdown, ID fan platforms (SU17-02-071, BA17-09-005). | Burner and tube removal handling thin. | Ch. 8 |
| J15 Storage tanks | 80 (42) | Internals through the manway, tank mixer removal, floating roof access (SU17-03-023, SU17-08-011). | — | home: pending author (OQ 5) |
| J16 Pipe racks, structures | 48 (37) | Rack spacing, bent spacing, lifting devices in structures, bundle removal load (BA17-03-046, BA17-12-012). | — | home: pending author (OQ 5) |
| J17 Instruments | 92 (59) | Detector access, flow element orientation, removal for calibration (SU17-06-020, BA17-14-003). | — | Ch. 8 |
| J18 Utilities, other | 59 (37) | Fire water, steam traps, cooling towers (definition only) (SU17-12-011, BA17-16-001). | Cooling tower handling: not found. | Ch. 8 (cooling towers: home: pending author, OQ 5) |

### K Safety of handling work

| Code | Items (P) | Books cover | Not found / thin (books) | Standards and web | Home |
|---|---|---|---|---|---|
| K1 Dropped objects, lifting incidents | 87 (68) | Dropped load protection offshore, pig handling lifts, line of fire, captive fasteners (SU17-18-022, SU17-19-008, MC15-12-020). | Handling safety as a **criterion for defining areas and crane staging**: not found. | Card research: no published definition of "dropped object" found in regulations or standards [V, to be settled]. | Ch. 3 (areas) and Ch. 4 (crane staging), author decision OQ 9 |
| K2 Working at height, scaffolding | 47 (37) | Fall protection designed in, platforms against scaffolding, temporary scaffolding cost, access removed at the 90% review (SU17-14-008, MC15-05-051). | **Scaffolding as a designed-in means of access (tie points, base areas, erection space): not found.** | EN 12811-1, OSHA 1926.450 (card research) [V]. | Ch. 5 (scaffolding sub-chapter, OQ 9) |
| K3 Confined space | 56 (38) | Avoid entry, entry through manways, rescue hoist, ventilation (SU17-10-042, DH99-06-022). | Handling **into and out of** confined spaces (internals through manways) thin. | Confined Spaces Regulations 1997, OSHA 1910.146 (card research) [V]. | home: pending author (OQ 9, confined space) |

## 6. Where the books are the reference (cite, do not rewrite)

Where a book covers a topic in depth, the handbook treats it at method level and cites the book for the detail:

| Topic | Cite | Register |
|---|---|---|
| Maintainability theory, programme, requirements, demonstration | Gullo & Dixon 2021; Dhillon 1999 | GD21, DH99 |
| Human factors engineering in O&G projects | McLeod 2015 | MC15 |
| Plot plan, equipment and piping layout | Barker 2017 | BA17 |
| Siting, clearances, isolation, valves, safety in design and operations | Sutton 2017 | SU17 |
| Shell-and-tube exchanger types, inspection, bundle removal, repair | Stewart & Lewis 2012 | SL12 |

## 7. The brick this book adds (summary of gaps)

Not found in the six books (checked by search), and to be filled from the author's practice:
1. Mechanical handling as one discipline with one owner: the **mechanical handling study**, done by maintenance engineering, with a life cycle (Ch. 1, Ch. 7).
2. The **lifting matrix**: weight × removal frequency → method, ranked by risk, ease and cost, with site constraints as the third dimension (Ch. 2). Standards describe the inputs of a handling study (ABS; NORSOK R-002 Annex B not yet read) but no scoring method was found.
3. The **transportation philosophy**: route from foundation to laydown zone, transfer points level by level, "under sky" items (Ch. 3).
4. **Crane staging** and the **preliminary lifting capacity calculation**, ground bearing pressure from manufacturer data, and feedback to layout when a crane is oversized (Ch. 4).
5. **Lifting devices designed in**, rated and inspected for the plant's life, and **scaffolding** as a designed means of access (Ch. 5).
6. **Handling content of the 30/60/90% model reviews**, with entry criteria and checklists (Ch. 6).
7. **As-planned → as-built → work instructions → CMMS**, and **shutdown handling procedures** (Ch. 7).
8. **Handling data per item type**: what comes out, its weight, how often, by what means (Ch. 8).

## 8. Keeping this file current

- **Regenerate the counts** (§3, §5) after any change to `citations/` with the scripts in the research session (`matrix.py`, `absence.py`; to be moved into `citations/` if wanted).
- **Add a new book** using the book review method (`MEMORY.md` → Book decisions): A and B extract it, C compares, D settles. Only settled items enter `citations/`.
- **When the author settles an open chapter boundary**, replace "home: pending author (OQ n)".
- **After the chapter-scope check** (orchestrator), the Home column follows the corrected assignments.

## 9. Feed map: the author's library to chapters (EIC, provisional, 2026-12-07)

Author, 2026-12-07: "please make sure that as new information, new books are arriving, the consistency is maintained". This map tells CQA which chapters each new source must be checked against when it is cited or settled. Provisional: it is based on titles and scope, not yet on extraction. RES corrects it as each book is extracted (A/B/C/D), and the corrected map replaces this one. **Primary** = likely to be cited; **check** = read for contradictions, terms and owner conflicts.

| Source (folder in `references/`) | Primary | Check |
|---|---|---|
| dhillon-2002-engineering-maintenance; dhillon-2006-maintainability-maintenance-reliability | 1, 6 | 2, 7 |
| mulder-2012-design-for-maintenance; buinus-2015-dfm-thesis; mccarthy-eem | 1, 6 | 7 |
| industrial-machinery-repair-pocket-guide; bloch-geitner-pmm-vol3-2e/-3e; bloch-geitner-pmm-vol4 | 8 (pumps, compressors, machinery parts), 5 (rigging, lifting aids) | 2 (weights, parts), 4 |
| lenahan-2006-turnaround-shutdown-outage-management; levitt-2004-maintenance-shutdowns-outages; smart-shutdowns-article | 7 (shutdowns, work packs) | 3, 4, 9 (shutdown job cards) |
| mobley-2004-maintenance-fundamentals-2e; smith-hawkins-2004-lean-maintenance; ben-daya-2009-handbook-maintenance-management; maintenance-capacity-planning | 7 (CMMS, task lists, planning) | 1, 9 |
| smith-hinchcliffe-2004-rcm; aiche-1998-improving-plant-reliability; calixto-2016-gas-oil-reliability-engineering; smith-2001-reliability-maintainability-risk-6e; mobley-1999-root-cause-failure-analysis; iec-60812; mil-std-1629a | 2 (frequency bands, criticality), 7 | 1 |
| hastings-physical-asset-management; iso-55000/55001/55002-2014; bsi-pas55-2-2008; bs-en-60300-1/-2; asset-management-risk-informed; asset-integrity-handbook; venas-pims-paper | 7 (life cycle, asset management) | 1 |
| bs-en-13306; bs-en-15341-2007 | terminology, all chapters | 7 |
| iso-14224-2006; iso-14224-other | 9 (data exchange), 2 (item and part levels) | 8 |
| iso-17359-2002 | 7 | — |
| iso-31000-2009 (**settled**, register ISO31000, 86 items; RES 2026-12-07) | 2 (55 items: risk definitions, consequence × likelihood, level of risk; the matrix as a risk-mitigation matrix, read through IEC 31010:2019 B.10.3) | 7 (38: risk process, communication, monitoring), 6 (13), 1 (12), 9 (5). 2009 edition superseded: cite ISO 31000:2018 |
| dhillon-2002-engineering-maintenance (**settled**, register DH02, 255 items; RES 2026-12-07) | 7 (183 items) | 1 (108), 9 (47), 6 (22), 8 (21), 2 (11), 5 (6), 3 (4). Levels: 24 primary, 212 secondary, 19 tertiary |
| industrial-machinery-repair-pocket-guide (**settled**, register IMR, 413 items; RES 2026-12-07) | 8 (249 items) | 7 (219), 1 (51), 9 (42), 5 (7), 2 (6), 3 (6), 6 (3), 4 (1). Levels: 356 primary, 21 secondary, 36 tertiary |
| bloch-geitner-pmm-vol4 (**settled**, register PM4, 711 items; RES 2026-12-07) | 8 (485 items) | 7 (467), 1 (97), 9 (66), 5 (42), 3 (15), 6 (15), 2 (7), 4 (2). Levels: 245 primary, 438 secondary, 28 tertiary |
| bloch-geitner-pmm-vol3-3e (**settled**, register PM3C, 512 items; RES 2026-12-07) | 7 (364 items) | 8 (282), 9 (50), 1 (41), 5 (9), 3 (8), 6 (7), 2 (5), 4 (1). Levels: 142 primary, 341 secondary, 29 tertiary |
| bloch-geitner-pmm-vol3-2e (**settled**, register PM3B, 489 items; RES 2026-12-07) | 7 (365 items) | 8 (267), 9 (55), 1 (34), 6 (11), 5 (11), 3 (9), 2 (5). Levels: 148 primary, 320 secondary, 21 tertiary |
| lenahan-2006-turnaround-shutdown-outage-management (**settled**, register LE06, 498 items; RES 2026-12-07) | 7 (485 items) | 9 (104), 3 (54), 1 (48), 8 (45), 5 (37), 4 (22), 6 (4), 2 (4). Levels: 471 primary, 21 secondary, 6 tertiary |
| levitt-2004-maintenance-shutdowns-outages (**settled**, register LV04, 421 items; RES 2026-12-07) | 7 (402 items) | 9 (103), 4 (45), 3 (44), 5 (33), 1 (28), 8 (16), 2 (3), 6 (2). Levels: 344 primary, 52 secondary, 25 tertiary |
| buinus-2015-dfm-thesis (**settled**, register BU15, 118 items; RES 2026-12-08) | 1 (89 items) | 7 (48), 6 (22), 9 (8), 2 (5), 8 (1), 5 (1). Levels: 40 primary, 63 secondary, 15 tertiary |
| mulder-2012-design-for-maintenance (**settled**, register MU12, 100 items; RES 2026-12-08) | 1 (88 items) | 7 (32), 2 (7), 6 (6), 8 (6), 9 (6), 5 (4), 3 (1). Levels: 87 primary, 1 secondary, 12 tertiary |
| api-660-2001 (**settled**, register A660, 115 items; RES 2026-12-08) | 8 (108 items) | 7 (36), 1 (26), 5 (18), 6 (14), 9 (7), 3 (5), 4 (4), 2 (1). Levels: 109 primary, 0 secondary, 6 tertiary |
| api-661-2002 (**settled**, register A661, 198 items; RES 2026-12-08) | 8 (178 items) | 7 (46), 1 (39), 5 (27), 9 (12), 6 (11), 4 (9), 3 (8), 2 (5). Levels: 182 primary, 0 secondary, 16 tertiary |
| api-686-1996 (**settled**, register A686, 320 items; RES 2026-12-08) | 7 (177 items) | 8 (172), 1 (75), 9 (29), 5 (22), 4 (16), 6 (13), 3 (9), 2 (7). Levels: 292 primary, 2 secondary, 26 tertiary |
| asme-b16-48-2005 (**settled**, register B1648, 58 items; RES 2026-12-08) | 8 (58 items) | 2 (17), 1 (7), 7 (7), 5 (1). Levels: 43 primary, 1 secondary, 14 tertiary |
| bs-en-13306 (**settled**, register EN13306, 129 items; RES 2026-12-08) | 7 (76 items) | 1 (46), 2 (39), 9 (23), 8 (22), 3 (3), 6 (2), 5 (1). Levels: 3 primary, 1 secondary, 125 tertiary |
| api-510-2001 (**settled**, register A510, 121 items; RES 2026-12-08) | 7 (116 items) | 8 (47), 9 (11), 1 (6), 2 (3), 5 (2). Levels: 98 primary, 3 secondary, 20 tertiary |
| api-570-2001 (**settled**, register A570, 138 items; RES 2026-12-08) | 7 (98 items) | 8 (73), 1 (16), 9 (13), 2 (2), 6 (1). Levels: 133 primary, 0 secondary, 5 tertiary |
| api-572-2001 (**settled**, register A572, 183 items; RES 2026-12-08) | 7 (125 items) | 8 (101), 9 (15), 1 (12), 5 (10). Levels: 165 primary, 6 secondary, 12 tertiary |
| api-574-1998 (**settled**, register A574, 144 items; RES 2026-12-08) | 7 (99 items) | 8 (71), 1 (21), 9 (11), 5 (3), 6 (3), 2 (2). Levels: 103 primary, 3 secondary, 38 tertiary |
| Wave 2, parked (author, 2026-12-08: token cost; practice-first) | — | All other wave-2 sources: extraction files kept under references/*/_review, not settled, not rendered. Use targeted lookups if a chapter needs one value. |
| api-660-2001; api-661-2002 | 8 (exchangers, air coolers: bundle removal, header access) | 5 (bundle extractors), 3 |
| api-510/570/572/574/576/580/581; api-653-2001 | 7 (inspection-driven frequencies), 8 (vessels, piping, PSVs, tanks) | 2 (frequency bands) |
| api-686-1996 | 8 (pumps, machinery installation) | 4, 5 |
| asme-pcc-1-2019; asme-b16-48-2005; wpl-torque-tension; gasket-handbook | 8 (bolted joints, blinds, spectacle blinds) | 5 (ladder rule: blind weights) |
| smith-zappe-valve-selection-handbook-5e | 8 (valves) | 2 |
| antaki-2003-piping-pipeline-engineering; oil-gas-pipeline-design-maintenance-article | 8 (piping) | 3 |
| corrosion-engineering-handbook; desilva-2000-vibration-fundamentals-practice; power-generation-handbook | 8 (background only) | — |
| federmacchine-guida-direttiva-macchine | 5 (Machinery Directive: lifting accessories) | 1 |
| building-maintenance-management-2007; gupton-2002-hvac-controls-om; whitaker-2002-electronic-systems-maintenance | background; likely not cited | 1 |
| stewart-lewis-2012-heat-exchanger-field-manual (core) | 8, 5 | 3 |

Signed-off and frozen chapters (author review) are never edited for a new source: findings become pickup items in the chapter's `notes.md`, through EIC.
