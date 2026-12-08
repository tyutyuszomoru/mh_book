# Ch. 9 — Software for mechanical handling work — Notes

Open questions, sources and `[CHECK]` items for this chapter.

## Open questions

_See `[ASK]` items in `brief.md`._

## Drafting status (EIC, 2026-12-07)

Drafted by EIC at the author's request ("you draft chapter 9 and send it to Ghostwriter once it's done"), from `research.md` parts A and D (RES) and the literature section. Pending RES parts C (Navisworks) and B (software categories, data standards): §9.4.1, §9.4.2 Table 9.2, the `[CHECK: RES, part C]` items in §9.4.5 and p003, §9.4.9 data exchange, references.

## [ASK] items for the author

- Disclosure wording (p004).
- Anecdote slot, Why bother (p013).
- Ground bearing loads, rigging calculation, scaffolding and other aids as tool functions (p073, p075): author confirmed they belong to the recommended tool (2026-12-07); their content is described only at function level until Ch. 4 and Ch. 5 settle the methods.

## Rules applied

- The name of the author's tool never appears; "the recommended tool" (author, 2026-12-07).
- Everything in the tool's spec is described as a function (author, 2026-12-07, to RES).
- Client-typical thresholds and the crane weight margin stay out (client practice, author 2026-12-07); p073 states margins as project data.
- RES's EIC-only list of functions not yet in code is not used in the text.

## CQA round 1 (qa/ch09-report.md): RETURN, fixes applied by EIC 2026-12-07
- B1–B6, M1–M13, S1–S2 applied. [B] gap statements are now hedged to "the documentation checked" or attributed to the vendor; Table 9.2 credits each capability to its verified first example; IFS dropped; Maximo "attached documents" dropped; SAP use is "can"; Freedom/plugin and the 2027 NWD claims are re-sourced (the Export NWD version field [V]), with [CHECK] where RES C.6 is open; ISO 15926 is replaced by the PCA RDL finding (RES); "no complete set"; Z-018 cited without claiming its content; shutdown suites replaced by Levitt (2004, pp. 142–143) and Lenahan (2006, p. 180); §6.4.9; Gulati "as cited in Chapter 7"; "or hides it" cut; reference list rebuilt and sorted, with RES's page titles; SAP split into n.d.a–d.
- S3 open: "typical" vs "estimated" frequencies (p342), left for GhostWriter's voice pass.
- Author confirmations still wanted (practice, M1): none left stated as plain fact; all are hedged.

## CQA round 2: RETURN (no BLOCKER), fixes applied by EIC 2026-12-07
- B4: Table 9.2 credits each capability to the product in brackets (Crane Planner/CRANEbee; SAP PM/Maximo, "work orders" dropped; PlantSight and the reported VR review).
- M1: p014 (+ [CHECK: author, practice]), p025, p093, p098 hedged to "the documentation checked".
- M8: Levitt's "may have to be configured"; Lenahan p. 180 as one example programme (Fig. 13.5).
- M11: §9.8.5.1 locator kept with the back-reference.
- N1: PCA absence hedged to "items searched" + [CHECK: RES, add PCA items to research.md]. N2: AVEVA quoted. N3: "current release". N4: Z-018 [CHECK] restored. N5: duplicate note p134 deleted. N6: CRANIMAX key/entry aligned; Lenahan year [CHECK].

## Voice pass (2026-12-07)
GhostWriter, within the EIC limits (voice and flow only; no fact, hedge, citation or locator changed; all [CHECK]/[ASK] kept; disclosure p004 untouched).
- p020: "so that Smart 3D has become…" → colon list; "so that" wrongly implied purpose.
- p120: cleft sentence "What none of the systems checked records is…" → plain "None of the systems checked records…".
- p094: "Being a set of measured points" → "As a set of measured points".
- p121: McLeod paraphrase reworded (copycheck hit, 12 words matching the source); meaning and locator unchanged.
- p040: "a decision of the engineer" → "the engineer's decision".
- p057: "call often the most critical step" → "describe as often the most critical step" (grammar; hedge "often" kept).
- p167: moved, unchanged, from after p057 to after p056 (job card templates), where its key logic belongs.
- p124: 50-word first sentence split in two.
- p076: "every 2 years" → "every two years" (numerals from 4; matches Ch. 2 and Ch. 7).
- p080: "typical frequencies" → "estimated frequencies" (CQA S3; closes the open S3 item above).
- p081: 37-word sentence split; "so that the tool can link to them instead of the engineer drawing them again" → two plain sentences.
- p075 / p168 (new, split from p075): access rule for frequent work added as a back-reference to Chapter 5 (EIC limit 5: band F1 reach from the design; scaffolding not erected at one place more than once a year; cherry picker and mobile scaffold tower separate fallbacks). Split because p075 would have reached 150 words.
- Checked, no change needed: no "below/up to 25 kg", no "lifting beam" (spreader bars only, below the hook), "turnaround" only in Lenahan's title, no philosophy-owner roles in §9.4.9 (p062 roles are tool user roles), no "mh_navis".
- Not fixed within limits: short paragraphs p021/p165/p133/p166/p167/p124/p049/p050/p053/p059 sit below 80 words; they are halves of split paragraphs or single-point paragraphs, and lengthening them would need new content or merging IDs.

- p075: [CHECK: function content with RES and Ch. 5 once restructured] closed after Ch. 5 PASS (CQA, 21:13:35).

## Seven-phase model unit (2026-12-07)

- **p056 (changed)**, §9.4.8 "Job card templates": added one sentence: job card steps follow the 7 phases (Chapter 1, §1.2.5), placing the handling steps of preparation, LTS and STL (spelled out) in the order of the work. Next sentence "Inserting it" → "Inserting a job card into a study places its steps" (antecedent clarity). No fact, hedge, citation or product change. Paragraph now ~150 words (above 130; not split, to keep the unit small).

### EIC cross-reference fixes (as-built review moved to Ch. 6)
- **p049** "Baselines": "(Chapter 7, §7.5.5)" → "(Chapter 6, §6.4.10; Chapter 7, §7.5.5)".
- **p007** Table 9.1, row F10, last column: "Ch. 7" → "Ch. 6, Ch. 7".
- AB-04 check, §9.5 (p079) against Ch. 6 §6.5.5 (l. 474): consistent in substance (cable tray rerouted across the trolley route; reason 1, construction change). Differences, not edited: Ch. 6 does not name bay 3 (Ch. 7 §7.6.2/§7.6.3 does); §9.5 omits "under MOC", the classification (fatal) and the correction (tray raised before handover), and says "a site photograph of the rerouted tray", which after the correction shows the raised tray. Reported to EIC.
- p056 split for length (≈150 words) at "Inserting a job card…" (GhostWriter).
- p079 (CQA suggestion): "rerouted tray" → "rerouted and raised tray".

## New-direction unit (2026-12-08): generic requirements, T1–T12, minimum register

Author's direction (MEMORY 2026-12-07, point 4): "we don't know what the future holds, but navisworks had been with us for the last 20 years. She's right about my software, let's write that as a generic requirement for such a tool." Backup before edit: scratchpad ch09-pre-newdir.md (144 IDs).

### Critique → ID table
| Critique point (critique/book-critique-2026-12-07.md, Ch. 9; qa/critique-verification.md) | Fix | IDs |
|---|---|---|
| BLOCKER: product sheet: plugin + web-app architecture | Architecture removed; requirement "readable outside the model review application"; interface named only as one option | p009, p132, p126, p166 |
| BLOCKER: "single command captures a view" | View stated as stored content and restore behaviour | p041 |
| BLOCKER: user roles | Generic: who may change, accept, read, per project | p062, p048 |
| BLOCKER: CSV export | "open, documented format" | p063, p100 |
| BLOCKER: "recommended tool" ×10 | 0; "a mechanical handling tool" / "the tool" | whole chapter |
| MAJOR: Smart 3D / Forte contradiction (L72 vs L179), EIC settled for Forte | Forte 3D everywhere, "(formerly Smart 3D)" where the old name is needed | p020, p096, p132 |
| MAJOR: dating: plugin editions, NWD versions | Editions kept only as the reader-access argument; NWD version → requirement, non-author CHECK removed | p126, p122 |
| MAJOR: SAP R/3 4.6C sources, product notes to a dated appendix | Not moved: author direction keeps products where needed; "as of 2026" stated in p003, p020, p097. Appendix decision left to EIC | p003, p098, p123 |
| MAJOR: no fallback for the reader without a tool | Step 10, Table 9.4, 7 rules | p171–p176 |
| MAJOR: F1–F12 clash with frequency bands | T1–T12; p008 states why | p007, p008, all T refs |
| MAJOR: "documentation checked" ×8 (research-memo voice) | 7 left (CQA-required hedges, p020 blanket + table header); not cut further | p020, p120, p092, p095, p025, p098, p096 |
| 8a: access rule restated outside Ch. 5 | p168 retired; p075 back-reference "band F1 (Chapter 5, §5.4.2.1)" | p075, p168 |
| 3c: hook block in hook load | Crane check builds hook load by Eq. 4.1 | p072 |
| EIC 2026-12-08: Eq. 5.1 with hoist-rating floor | SWL check "never below the rating of the hoist" | p075, C9.11, Table 9.4 col. 8 |

### Markers against the backup
- Kept (rewritten in place where needed): all IDs of the backup except the three retired.
- Retired: p013 (empty `[ASK: anecdote]`, logged as author-asks A26), p168 (access-rule restatement, critique 8a), p090 (Gulati secondary-source line; no longer cited, since p057 now points to Ch. 7 instead of restating Gullo §9.8.5.1).
- New: p170 (Figure 9.2 caption), p171 (§9.4.10 heading), p172 (Step 10 text), p173 (Table 9.4 caption), p174 (Table 9.4), p175 (rules intro), p176 (rules list), p177 (Checklist 9 header), p178 (check rows C9.1–C9.28), p179 (grid intro), p180 (candidate × T grid), p181 (open items), p182 (sign-off).

### F → T mapping (one to one)
F1 study register → T1; F2 matrices → T2; F3 model link and views → T3; F4 zones, routes, openings → T4; F5 device and loose gear registers → T5; F6 crane basis → T6; F7 handling sequence and other aids → T7; F8 weight aids → T8 (now "source of every value"); F9 reviews and quality → T9; F10 revisions and baselines → T10; F11 task lists, job cards, work packs → T11; F12 reports and export → T12. F1–F4 now appear only as frequency bands.

### Other changes
- Tables: 9.1 requirements; 9.2 categories (unchanged number); 9.3 study → task list (unchanged); 9.4 minimum register (new). Figures 9.1 (records, generic) and 9.2 (where the tool sits, new); specs in figures/ch09-1.md, ch09-2.md.
- CMMS interface (p057, p167, p059) aligned with Ch. 7 §7.5.8 (final): key activity/frequency/object type (D39), handling operations per phase (D40), devices as maintenance objects (D42); referenced, not restated. No Ch. 7 equation referenced (H sum is inline in Ch. 7).
- p073: no "lifting plan"; result labelled preliminary lifting capacity calculation; the plan for the lift is prepared by the crane owner or the person responsible (§4.4.1). Ground loads by Ch. 4 §4.4.6 (non-author CHECK removed).
- Non-author CHECKs removed by rewriting to what is verified: p073 (ground loads method), p126 (Freedom plugins), p122 (older Freedom and 2027 NWD), p064 (ISO 14224 level claim → mapping requirement), p100 (Z-018 contents → cited by title only), p155 (Lenahan 2006, released December 2005).
- Abbreviations expanded at first use: SWL, CMMS, IFC, DWG, SAP PM, PRT, CFIHOS, VR, EAM, CAD, RVM, VUE (described as the review format), DGN, ODBC, NWD, MOC, LTS, STL, IOGP, PCA, LZ, FEED.
- PE-201A kept neutral and minimal (Ch. 2 geometry being reworked): mentioned only in p077 (device created from model objects and linked to the studies it serves); p078 refers to "the device" and Eq. 5.1 without values; position, rating and the motor/rotor sharing (D16) not stated. P-201A also in p009, p066, p076, p079 (no device geometry).
- Checklist 9 is a form: header, C9.1–C9.28 with T column, candidate × T grid, open items, sign-off.

### Open author items
- `[CHECK: author (D5)]` p004 disclosure wording (new wording: "This chapter does not describe it; it states the requirements…").
- `[CHECK: author, study assembled by hand without a tool (author-asks 9.2)]` p014 (no D number).
- `[CHECK: author (D39)]` p167; `[CHECK: author (D40)]`, `[CHECK: author (D42)]` p057 (mirrors Ch. 7).
- `[CHECK: author, spreadsheet register columns and rules]` p173 (Table 9.4 and the 7 rules are proposals in the author's voice; no D number).
- Author's view stated without CHECK: Navisworks as the model review application of the last two decades (p003, p039), from his direction of 2026-12-07.

## Restructure 2026-12-08 (template change)

New outline:
- # 9 Software for Mechanical Handling Work
- ## 9.1 Requirements for a Mechanical Handling Tool (output Table 9.1 + the rule, former 9.2)
- ## 9.2 Why Bother
- ## 9.3 How We Get There
  - ### 9.3.1 Steps 1 and 2: The Project's Software and the Gap
  - ### 9.3.2 Steps 3 and 4: The Register of Removable Equipment Parts and Its Matrices (T1, T2, T8)
  - ### 9.3.3 Step 5: Work in the Model (T3, T4)
  - ### 9.3.4 Step 6: Crane Basis, Rigging and Other Aids (T5, T6, T7)
  - ### 9.3.5 Step 7: Reviews, Quality and Baselines (T9, T10)
  - ### 9.3.6 Step 8: From the Study to the Task List (T11)
  - ### 9.3.7 Steps 9 and 10: Specify, Select or Build the Tool, or Keep a Minimum Register (T12)
- ## 9.4 On Site: Pump P-201A from Model Object to Task List
- ## 9.5 Traps
- ## 9.6 Back to the Drawing Board
- ## 9.7 Checklist
- ## 9.8 Takeaways
- ## References

OLD → NEW map:
§9.1 → §9.1
§9.2 → §9.1
§9.3 → §9.2
§9.4 → §9.3
§9.4.1 → §9.3.1
§9.4.2 → §9.3.1
§9.4.3 → §9.3.2
§9.4.4 → §9.3.2
§9.4.5 → §9.3.3
§9.4.6 → §9.3.4
§9.4.7 → §9.3.5
§9.4.8 → §9.3.6
§9.4.9 → §9.3.7
§9.4.10 → §9.3.7
§9.5 → §9.4
§9.6 → §9.5
§9.7 → §9.6
§9.8 → §9.7
§9.9 → §9.8

Retired heading IDs (marker and heading removed together, never reuse): p010 (9.2 The Rule), p023 (9.4.2 Step 2), p034 (9.4.4 Step 4), p171 (9.4.10 Step 10).

Run-in labels added (cut step headings): p024 "**Step 2: Find the gap.**" (before the existing run-in "**What the literature covers.**"); p035 "**Step 4: The matrices as project data.**" (before "**No numbers in the code.**"); p172 "**Step 10: Without a tool, a minimum register.**". Capitalisation follows the run-in step labels of Ch. 8 ("**Step 1: What comes out.**"). p024 and p035 now open with two bold run-ins in a row; editor may prefer to fold them.

Wording fixes: none. Heading renames only (p005 opening section, p019, p026, p060 merged step headings).

[ASK] added: none.

Headings still under 4 paragraphs:
- §9.1 Requirements for a Mechanical Handling Tool: 2 prose paragraphs (p008, p009) + table, caption and the rule statement (p011, not counted). Opening output section; no neighbour it can merge with without breaking the template.
- §9.2 Why Bother: 3 paragraphs (p014–p016). Fixed template section; nothing to merge with. Not padded.
- §9.3 How We Get There: 1 intro paragraph (p018); its subsections carry the content (allowed).
- Exempt: Traps, Back to the Drawing Board, Checklist, Takeaways, References.

Not changed, for the central remap: p009 refers to sections by the word "Section", not "§": "Section 9.4" (→ 9.3), "Section 9.5" (→ 9.4), "Section 9.4.10" (→ 9.3.7). Left as is so the § remap does not double-apply; needs a manual update or inclusion in the remap.
