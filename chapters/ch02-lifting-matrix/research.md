# Ch. 2 — Research context

Research context gathered 2026-12-07 (deep-research workflow + targeted checks + the reference lists of Gullo & Dixon 2021 and Dhillon 1999). **Context for the author, not his claims.** Nothing here goes into `draft.md` without his agreement; standards are paraphrased, never copied.

**Evidence tags**
- **[V]** verified: confirmed by 3 independent checks against the primary source.
- **[S]** sourced: read on the cited page, not cross-checked. Treat as `[CHECK]` before citing.
- **[B]** cited in Gullo & Dixon or Dhillon's reference lists; not read by us. Edition status checked online only where noted.
- *(link)* = Claude's suggestion of where it fits, not a fact.

The content of the two local books is already mapped section by section in this chapter's `notes.md` ("Dhillon 1999" section) and in `references/README.md`; it is not repeated here.

## The normative anchor: NORSOK R-002 Annex B

- **[V]** Havtil guidance to Facilities Regs §13 (offshore) and TOR §11 (onshore): "For handling of materials by means of lifting equipment, the standard NORSOK R-002 Appendix B should be used." "Should" is Havtil's recognised-standard wording: one accepted way to comply, not a mandate.
- **[V]** Current edition: **NORSOK R-002:2017+AC:2019, *Lifting equipment*, Edition 3**, consolidated, published 26 January 2022; a separate corrigendum **AC:2023** is sold on its own. The 2012 and 2017 editions are withdrawn. The scope says the standard is "also valid for material handling". — online.standard.no/en/norsok-r-002-2017ac-2019-2
- **Unverified: the content of Annex B** (handling categories, weight or frequency criteria for permanent devices, matrix format). Nobody has read it in this research. Any book text on Annex B stays `[CHECK]` until the author reads the 2022 consolidated text. The `REFERENCES.md` entry "R-002 (2012)" should be updated to Edition 3.

## Regulator's list of what handling design must consider

- **[V]** Havtil guidance (§13 offshore / §11 onshore) lists: the need for, type and number of lifting and transport equipment (incl. cranes and lifts); loading and unloading areas with provision for forklifts and trolleys; access to areas and work sites for operations and maintenance; safe handling of loads. *(link: a regulator-backed skeleton for the matrix columns and the Ch. 6 checklists.)*

## Weight thresholds: when an assisted lifting device is needed

- **[V, medium]** ABS discussion paper *Manual Materials Handling and Safe Lifting* (ABS Mariner Personal Safety project, c. 2015) recommends assisted lifting devices (padeyes, chain falls, come-alongs, rail cranes, monorails) when:
  - a load **> 11 kg** is lowered from or placed above **1525 mm**, or must be supported during removal, replacement or installation;
  - a load **> 20 kg** is uneven or bulky;
  - any load **> 40 kg**.
  
  It gives 20 kg as the one-person limit and 20–40 kg as a two-person lift. A single non-mandatory paper, marine/offshore scope, North American population; **not** an ABS Rule. Cite by title from eagle.org.
- **[S]** Same paper: design limit for lifting floor to ≤1525 mm is **16.8 kg** for a mixed workforce (20 kg all-male), reduced by multipliers, e.g. **0.70** for torso twist ≥ 45°, **0.65** for limited headroom, **0.80** for workers over 50. *(link: "site constraints" dimension: headroom reduces the manual limit; matches Dhillon Table 6.2 in `notes.md`: capacity falls with height.)*
- **[V, medium]** For loads of about **40 kg or more** (given as an example, not a hard trigger), ABS advises a **materials handling study at design stage**. It identifies the items likely to need removal, their dimensions, weights, locations and **handling frequency**, and the lifting method: single or multi-stage lift, permanent or movable devices, best locations for permanent devices, storage for movable ones, devices that must come from outside. *(link: an outside, citable description of almost exactly the lifting matrix inputs: weight × frequency × site.)*
- **[S]** Human-engineering limits: **MIL-STD-1472H** (15 Sep 2020) is the current revision of *Human Engineering* (G&D cite 1472G). **DOE-HDBK-1140-2001**, *Human Factors/Ergonomics Handbook for the Design for Ease of Maintenance*, is cited by G&D as a checklist source but is **archived** by the US DOE (record updated 2017): usable as a historical reference only.
- Onshore Europe: manual handling limits come from national law and ISO 11228-1 / EN 1005-2 (already `[CHECK]` in `notes.md`); nothing verified in this round.

## Cost of fixed devices: the lifetime inspection burden

- **[V]** LOLER 1998 (Great Britain): unless an examination scheme sets otherwise, thorough examination every **6 months** for equipment lifting people and for all lifting accessories, every **12 months** for other lifting equipment; or an examination scheme drawn up by a competent person. Also before first use, after installation and after exceptional circumstances. GB only. — hse.gov.uk/work-equipment-machinery/thorough-examinations-lifting-equipment.htm *(link: the inspection cost the matrix charges against every fixed device.)*
- **[V]** HSE HSG221 (offshore, 2nd ed. 2007) para 249: lifting points and runway beams should be **permanently installed**; portable lifting points such as **beam clamps only where a permanent one cannot be provided**. *(link: a UK guidance line in the risk ranking of methods: permanent above portable.)*

## Quantifying judgement (signature angle)

- **[B]** Dalkey, N. & Helmer, O. (1963), "An experimental application of the Delphi method to the use of experts", *Management Science* 9: 458–467 (Dhillon Ch. 9). Classic citable basis for structured expert judgement.
- **[B]** Chipchak, J.S. (1971), "A practical method of maintainability allocation", *IEEE Trans. Aerospace and Electronic Systems* 7(4): 585–589 (Dhillon Ch. 4): weighted factor scoring including accessibility.
- **[B]** MIL-STD-882E (2012), *System Safety* (G&D Ch. 10): the probability × severity risk matrix as precedent for ranking methods by risk.

## Removal frequency: where it comes from (client territory, cite only)

- **[B]** Moubray, J., *RCM II*, 2nd ed., Industrial Press, 1997; SAE JA1011 (2009) *Evaluation Criteria for RCM Processes*; NASA (2008) *RCM Guide for Facilities and Collateral Equipment* (G&D Ch. 9, 15).
- NORSOK Z-008 (criticality for maintenance): current edition **not verified** this round.


## Author's practice: mh_navis (side reference, added 2026-12-07)

Source: the author's own tool for mechanical handling studies, `/home/zrb/Projects/mh_navis/` (Navisworks plugin + web database). Main files: `docs/domain/mechanical-handling.md` (domain note, generalised from a typical client FPSO Mechanical Handling Philosophy), `project_spec.md`, `docs/help/page-help-texts.md`, migrations in `app/sql/`. This shows **how he works in practice**; it is not a citation. Client names, client standards, users and project codes in that repo stay out of the book. Figures marked *client-typical* change per client and are not the author's rules until he says so.

- **Handling classes (lift method)**, fixed list used on every project:
  - A: Manual handling
  - B: Mobile / portable lifting
  - C: Dedicated lifting device
  - D: Lifting with a mobile crane
  - E: Lifting with several cranes
- **Lifting matrix as he sets it up:** a **zone** is chosen from item weight × maintenance frequency (e.g. zone "H3" stored per study); the zone gives the device class: manual, portable, or permanent (monorail, davit, pad-eye), manual or powered. Thresholds are **project data, not code**, because they change per client. *(link: matches the brief's dimensions 1–2; the zone is the "score".)*
- **Frequency scale** used: weekly, 2, 5, 10 weeks, monthly, 3, 4, 6 months, yearly, 2, 5, 10 years (each with a week equivalent), plus removal frequency in months per study.
- **Typical removal frequency** defaults before vendor data: filters every 6 months, pumps every 2 years, bundles every 5–10 years (*client-typical*). *(link: answers the brief's point that frequency is client territory: a default is used until vendor/client data arrive.)*
- **Thresholds seen in a client philosophy** (*client-typical*): manual lift ≤ 25 kg one person, ≤ 50 kg two; handling provisions for valves, spools and blinds > 50 kg; permanent monorail above pumps for loads > 500 kg; manual devices up to about 10 t, powered above; device SWL ≥ 125% of the heaviest item served; load test at 125% SWL; sling angle ≤ 60° (normally 30°); no cross-hauling between trolley hoists. Compare with ABS (11/20/40 kg) above.
- **Weight to consider in study** (`weight_tbc`) and **dimensions to consider** are separate fields from the equipment data; weights for valves, actuators and spools come from built-in tables that are **indicative, not manufacturer data**; "for a critical lift use the manufacturer's data sheet". *(link: Traps — the weight used in the matrix is an estimate until vendor data; say so in the matrix.)*


## Frequency × criticality in NORSOK S-002 (added 2026-12-07)

- **[V] as quoted by McLeod 2015, Ch. 21** (S-002 Rev. 4, 2004): "The need for permanent access shall be evaluated with respect to frequency and criticality. Where frequent access is necessary or easy access is critical, the access shall be permanent." *(link: the same logic as the lifting matrix, applied to access: frequency and criticality decide permanent vs temporary. A strong normative parallel for the matrix.)*
- **[S]** Older S-002 text (snippet only): temporary access allowed where access is needed less than once a year. S-002:2025 rewrote this clause (6.2.1, "new and clearer requirement regarding permanent access"); current wording not read. See Ch. 6 research.

## Comparison: published handling thresholds vs the lifting matrix (added 2026-12-07)

Barker 2017 is local (`references/barker-2017-plant-layout-and-piping-design/`), so **[V]** for what Barker says. EIC's item-by-item mapping is in `notes.md`; this section only compares sources.

| Source | Basis | Thresholds / assignments | Frequency used? |
|---|---|---|---|
| Barker 2017, Ch. 3, §3.7 tables ("Maintenance requirements": item / activity / handling device) | Item type + activity → device; weight only as a cut-off | Hoist trestle up to 2000 lb (900 kg) for horizontal exchanger covers and open-installation motors; housed pumps/compressors by trolley beam or travelling crane; blinds, figure-8s and valves > 300 lb (135 kg) by hoist trestle; small components ≤ 135 kg "manual or hoist trestle"; relief valves 4–6 in. and larger by davits, hitch points or crane; bundles by mobile crane and extractor; catalyst by mobile crane | **No** |
| ABS discussion paper (c. 2015), see above | Weight + height + bulk | > 11 kg above 1525 mm or supported during removal; > 20 kg bulky; > 40 kg always → assisted lifting device | No (frequency only as a study input) |
| Client FPSO philosophy via mh_navis (*client-typical*), see below | Weight × frequency → zone | Manual ≤ 25 kg one person, ≤ 50 kg two; valves, spools, blinds > 50 kg need provisions; monorail over pumps > 500 kg; manual devices to ~10 t | **Yes** |
| NORSOK S-002 (2004, via McLeod Ch. 21) | Frequency × criticality → permanent access | Permanent access where access is frequent or critical | **Yes** (for access, not lifting) |
| Sutton 2017, Ch. 16, "Operation of Valves" → "Critical / Noncritical / Nonoperational Valves", "Valve Criticality Analysis" | Frequency + consequence + likelihood + need for quick action → access type | Critical (e.g. used more than once every 6 months, essential to normal operation, or fails often): **permanent access**, no ladders, scaffolding or temporary equipment. Noncritical (used less than about once every 6 months, low consequence): permanent access via small platform at top of a fixed ladder. Nonoperational (e.g. hot tap valve): mobile platforms, lift cages or scaffolding acceptable, not portable ladders. Analysis done by a team once P&IDs exist | **Yes** (for access) |

*(link, Claude's reading:)* the published layout guide (Barker) assigns a device by **item type and weight only**, with US-practice cut-offs that are far above the ergonomic manual limits (135 kg "manual or hoist trestle" vs the author's one-person limit, below 25 kg, with ISO 11228-1 as its basis). Frequency appears in the client philosophy and, for access, in NORSOK S-002 and Sutton 2017 (valve criticality analysis: frequency × consequence → permanent / ladder-platform / temporary), not in Barker's handling table. Sutton's three-class valve logic is the closest published analogue of the lifting matrix, and the 6-month line is a citable frequency threshold. That supports the book's argument that weight alone is not enough and that frequency is the second dimension. Also note Barker's platform-vs-fixed-ladder table (same §3.7): relief valves, control valves, blinds and figure-8s and valves 3 in. and larger need **platform or grade access**, not a fixed ladder; a useful input for the site-constraint dimension.


## Manual handling limits: which sources give a figure (settled 2026-12-07)

This note was settled from two independent checks, A and B. Both agree on every finding below. **Update (EIC, 2026-12-07): the author has since ruled W1 = "below 25 kg" everywhere; the "20–25 kg" wording is retired. ISO 11228-1 is cited as the basis of "below 25 kg".** The author asked for OHSAS 18001 and ISO 45001 to be cited for the weight allowance (then worded 20–25 kg), because he recalled that both state manual handling limits. **Neither gives a kg figure.** The 20–25 kg range stays the author's rule. The standards below support it as their own values, under their own conditions.

### OHSAS 18001 and ISO 45001: no figure, only the duty to assess
- **ISO 45001:2018:**
  - It is a management-system standard. It requires hazard identification and risk assessment in 6.1.2 (guidance in Annex A.6.1.2) and the hierarchy of controls in 8.1.2.
  - Neither check found a manual handling mass in it, or in ISO 45002 or ISO 45003. The full text is paywalled, so "no figure" and the clause numbers are [B] and still need checking against a licensed copy.
  - Published 2018-03 (https://www.iso.org/standard/63787.html). A revision is in progress [S].
- **OHSAS 18001:2007:**
  - Risk assessment was clause 4.3.1 [B].
  - It is replaced by ISO 45001. Migration ended on 31 March 2021, per UKAS [V] (https://www.ukas.com/resources/technical-bulletins/technical-bulletin-important-information-for-certification-bodies-regarding-migration-to-iso-45001-2/).
  - Do not cite it as a current source.
- **Use in the book:** cite ISO 45001 6.1.2 only for the duty to identify the hazard and assess the risk, never for a figure.

### Sources that give numbers
| Source | Edition / status | Figure and conditions | Tag | URL |
|---|---|---|---|---|
| ISO 11228-1, Ergonomics — Manual handling — Part 1: Lifting, lowering and carrying | 2021, Ed. 2 (replaces 2003) | 4.2.2.1: risk assessment for any object of 3 kg or more. 4.2.2.2: reference mass "based on population characteristics", given in Annex B. 4.2.3.2: "the reference mass cannot exceed a maximum of 25 kg (i.e. mass shall decrease from 25 kg as the frequency increases)". Table 3 (critical conditions): men 20–45 years 25 kg; women 20–45 years 20 kg; men under 20 or over 45 20 kg; women under 20 or over 45 15 kg. | [V], official preview | https://cdn.standards.iteh.ai/samples/76820/f0ddadd06e294d45838da9dce4820fa5/ISO-11228-1-2021.pdf ; https://www.iso.org/standard/76820.html |
| HSE INDG143, Manual handling at work | rev4, 01/20 | Risk filter: 25 kg men and 16 kg women, hands close to the body between knuckle and elbow height. Lower elsewhere. The figures "are not 'safe limits'". The law sets no weight limit. | [V] | https://www.hse.gov.uk/pubns/indg143.pdf ; https://www.hse.gov.uk/msd/manual-handling-risk-filters.htm |
| HSE L23, Manual Handling Operations Regulations 1992, Guidance | 4th edn 2016 | No figure in the regulations | [V] | https://www.hse.gov.uk/pubns/books/l23.htm |
| NIOSH Revised Lifting Equation | Waters et al. 1993, Ergonomics 36(7):749–776; NIOSH 94-110 | Load constant 23 kg (51 lb) for an ideal lift, reduced by six multipliers. Recommended Lifting Index ≤ 1.0. | [V] | https://www.cdc.gov/niosh/ergonomics/about/RNLE.html ; https://www.cdc.gov/niosh/docs/94-110/ |
| EU Directive 90/269/EEC | in force | No kg figure; only "too heavy or too large" | [V] | https://osha.europa.eu/en/legislation/directives/6 |
| EN 1005-2:2003+A1:2008, Safety of machinery — Manual handling of machinery and component parts | current, under review | Has a reference-mass table for machinery design. The values were not verified. | [V] status / [CHECK] values | https://knowledge.bsigroup.com/products/safety-of-machinery-human-physical-performance-manual-handling-of-machinery-and-component-parts-of-machinery |
| NORSOK S-002 | 2025+AC:2026 current | No kg figure found in the manual handling clauses. Said to refer to EN 1005-2. An archived excerpt of unknown edition has a 25 kg threshold for mechanical lifting (see Ch. 5 research, Part C). | [S] | — |

### Recommendation for the book
- **Author decision (2026-12-07):** "i prefer iso 11228 as source" / "others are to be mentioned only". ISO 11228-1:2021 is THE source for the manual handling limit. HSE INDG143, NIOSH, EN 1005-2, ISO 45001 and NORSOK are mentioned only; none carries the figure.
- Main citation for "below 25 kg": **ISO 11228-1:2021, 4.2.3.2 and Table 3.** 4.2.3.2 caps the reference mass at 25 kg. Table 3 gives the population detail: 25 kg for men aged 20–45 under reference conditions, and 20 kg for women and for younger or older men.
- Support: HSE INDG143 (25 kg filter, explicitly "not 'safe limits'") and NIOSH (23 kg load constant).
- For equipment parts on packages and skids (the design side): EN 1005-2, once its table has been checked.
- Wording: the figure is the standard's value under its conditions, not a legal limit. The author's "below 25 kg" rule (W1) is his own; ISO 11228-1 supports it.
- On a ladder, the reference conditions do not hold: both hands are not free and the posture is not stable. The real limit there is lower, which supports the author's ladder rule.

### Open checks
1. ISO 45001 6.1.2, A.6.1.2 and 8.1.2 against a licensed copy.
2. The EN 1005-2 reference-mass table.
3. ISO 11228-1 clause numbers against the published text (the preview was read).

## The matrix as a risk-mitigation matrix: risk standards (web check, 2026-12-07)

**Author idea (MEMORY, 2026-12-07):** handling is a risk in itself, and maintenance frequency adds the likelihood dimension. The lifting matrix is a risk-mitigation matrix; read inversely, it is a risk matrix.

**Sources checked:** iso.org and the OBP preview refused the fetch, so the catalogue entries were read through committee.iso.org and the IEC preview. The ISO 31000:2009 register (author's library, key ISO31000) is in A+B → C → D and will add the 2009 locators.

| Source | Edition / status | What it gives | Tag | URL |
|---|---|---|---|---|
| ISO 31000, Risk management — Guidelines | Ed. 2, 2018-02-14; confirmed 2023; revision ISO/DIS 31000 in drafting. 2009 edition ("Principles and guidelines") withdrawn | Risk = "effect of uncertainty on objectives". Note 3: risk "usually expressed in terms of risk sources, potential events, their consequences and their likelihood" [S: quoted by a third party; verify]. 2009 wording (local copy): "often expressed in terms of a combination of the consequences of an event ... and the associated likelihood" (locator to follow from the register) | [V] edition / [S] note text | https://committee.iso.org/standard/65694.html |
| IEC 31010, Risk management — Risk assessment techniques | Ed. 2.0, 2019-06; replaces ISO/IEC 31010:2009 | Annex B, **B.10.3 "Consequence/likelihood matrix (risk matrix or heat map)"**, p. 113; example Fig. B.17. **The citation for the matrix technique.** | [V] (IEC preview, contents) | https://webstore.iec.ch/en/publication/59809 |
| ISO Guide 73:2009, Risk management — Vocabulary | Withdrawn 2023-11-02, replaced by ISO 31073:2022 | Term numbers for "risk matrix" and "level of risk" not verified [CHECK]. Probably not needed. | [V] status | https://committee.iso.org/standard/44651.html |
| HSE, LOLER: planning lifting operations | current page | Planning "should be proportionate to the foreseeable risks", scaled from simple to complex lifts | [V] | https://www.hse.gov.uk/work-equipment-machinery/loler.htm |
| HSE MAC tool (manual handling assessment charts) | current | Scores manual handling risk with numbers and traffic-light colours | [V] | https://www.hse.gov.uk/msd/mac/ |
| IOGP Report 376, Lifting and hoisting safety recommended practice | v2.00, last reviewed 2022 | Edition confirmed; risk-assessment content [S] | [V]/[S] | https://www.iogp.org |

**Finding:** no source found uses a weight × frequency matrix to select a handling method [B: searched, none found]. Present the matrix as the author's own, read through the IEC 31010 B.10.3 consequence/likelihood matrix, as an analogy and not a standard method. Cite ISO 31000:2018 for the definition of risk, and IEC 31010:2019 for the matrix technique.

**Open checks:**
1. The ISO 31000:2018 Note 3 wording against the published text. (Update 2026-12-07: two independent secondary sources agree word for word [S]. ERA Railway Terminology Collection: "Risk is usually expressed in terms of risk sources (3.4), potential events (3.5), their consequences (3.6) and their likelihood (3.7)." https://www.era.europa.eu/era-railway-terminology-collection/risk/term_2/sms_safety_culture_human_and_organisational_factor ; The Open University OpenLearn gives the same wording without the cross-references: https://www.open.edu/openlearn/mod/oucontent/view.php?id=79186&section=2 . Notes 1 and 2 also exist. Keep [CHECK] until checked against a purchased copy.)
2. The IEC webstore URL and page number against the purchased copy.
3. The ISO 31073 term numbers, if they are used.

## Author's practice: firm study documents (settled 2026-12-07)

Source: the author's practice documents (APD), project deliverables written by him and his colleagues at his firm. They are "not perfect" (author, 2026-12-07). They went through A+B → C → D extraction; the scratch copies are not tracked. Client, firm, site and project names and codes are removed. **Every number is a project value; the author must confirm it before it becomes his rule.** The manual handling threshold is W1 below 25 kg (author: "it's an old tree, threshold was still higher. 25Kg is the correct").
Locator keys: DT decision tree annex; REV review annex; LAY layout annex; CP change proposal; OBS observations report; MR maintainability report; MHS-PDF handling study r2; MHS-R0 handling study r0; MHS-AD handling study r2 (author's draft). Item IDs are the settled unit IDs.

The decision-tree walk-throughs (scoring by item type) and the questions for the author are in Ch. 6 research, in the same section.

### U1: decision tree, review and layout annexes, observations report, change proposal: Methods and logic

- [U1-006] (ch: 2,8) (loc: DT p. 2-3, R1-R2) Rotating equipment entry: weight gate (over 50 kg? no → manual handling), then position class OTG / USKY / LxC; USKY goes straight to CRANE. Project value; author to confirm before use as his rule. — use: Ch. 2 lifting matrix logic: weight first, then position class; Ch. 8 rotating equipment entry. — review: A+B (A-005, B-005, B-006 merged)
- [U1-007] (ch: 2,3,5,8) (loc: DT p. 2, R3-R5) OTG first steps: designed for lifting? → built-in monorail or davit; if not designed for lifting → mobile davit / forklift / pallet truck access. Not accessible for mobile aids → marker 1 → is removal of the obstruction designed? This routing is logical (no access because something is in the way), not reversed. — use: Ch. 5 order of preference among aids; Ch. 3 ground-transport access check. — review: A+B, corrected by D (B-087 "reversed" rejected)

### U1: decision tree, review and layout annexes, observations report, change proposal: Terms

- [U1-074] (ch: 2,3,4) (loc: DT p. 2, 4) USKY = under sky: open above, crane reachable. Branch label only; not defined in the DT (defined in the maintainability report, outside this unit). — use: glossary candidate if the author confirms. — review: A+B
- [U1-075] (ch: 2,3,4) (loc: DT p. 2) OTG = on the ground (grade), reachable by forklift, pallet truck or other wheeled device; "solution to OTG" = getting the item down to grade. Not defined in the DT (defined in the maintainability report). — use: glossary candidate. — review: A+B
- [U1-076] (ch: 2,3,4) (loc: DT p. 2, 4) LxC = elevated enclosed position (an elevated level with structure above). Not defined in the DT; the maintainability report gives "Elevated Enclosed [LxC]" but not what the letters stand for ("level x, covered" is a guess). — use: ask the author for the expansion. — review: A+B

### U2: maintainability report (site survey of a built plant): Gaps or weaknesses noticed

- [U2-110] (ch: 2,5,6) (loc: MR p. 9 vs p. 16, 21, 43, 44, 47) The declared fleet (forklift, transpallet, mobile davit, articulated crane) omits devices the findings rely on: forklift-mounted jib, trolley, man basket, cherry picker, larger cranes. — use: Ch. 2 / Ch. 5: the declared fleet must list every aid the scoring assumes. — review: added by D

### U2: maintainability report (site survey of a built plant): Methods and logic

- [U2-007] (ch: 1,2,6,8) (loc: MR p. 4, §1.4) Redundant equipment is assessed more strictly, because its maintenance is assumed to happen while its pair runs. Each unit of a pair must be removable separately without disturbing the function of the other. — use: Ch. 1 rule ("the spare stays running"); Ch. 2 lifting matrix column "each unit of a pair removable independently Y/N" (B's proposal); Ch. 6 checklist item; Ch. 8 pump and compressor pairs. — review: A+B
- [U2-013] (ch: 1,2,4,5) (loc: MR p. 5, §1.4.2) Lifting-risk list for items On The Ground [OTG], in the report's order: (1) built-in lifting: low; (2) forklift / transpallet: low to moderate; (3) safe single hoisting on the permanent structure: low to moderate; (4) safe single hoisting on a temporary structure: low to moderate; (5) unsafe or double hoisting, or hoisting at an angle, on the structure: moderate to high; (6) the same on a temporary structure: moderate to high; (7) crane in sight of the operator: moderate; (8) crane in sight with a beam under the structure: moderate; (9) crane out of sight: high. The risk labels do not rise steadily with the order (see U2-111). — use: method-preference table for Ch. 2 (choice of method in the lifting matrix), Ch. 4 (crane in / out of sight) and Ch. 5 (devices); the book should give one explicit ranking. — review: A+B (corrected by D: A called it "lowest to highest"; the source gives a numbered list whose risk labels are not monotonic)
- [U2-014] (ch: 1,2,4,5) (loc: MR p. 6, §1.4.2) Lifting-risk list for items Under Sky [USKY]: (1) built-in lifting: low; (2) hoisting to the ground: low to moderate; (3) crane in sight: moderate; (4) crane in sight with a beam under the structure: moderate; (5) crane out of sight: high. — use: second column of the same table; supports the rule "lift in sight of the crane operator" (Ch. 4). — review: A+B
- [U2-024] (ch: 2,3,5) (loc: MR p. 9, §1.6) Assumption 2: the handling fleet is declared before scoring: 2.5 t forklift, 2.5 t transpallet (pallet truck), 2.5 t mobile davit, 5 t articulated mobile crane. Capacities are project values; author to confirm before use as his rule. — use: method step "state the assumed device fleet before you score" (Ch. 2, Ch. 3); Ch. 5 list of standard aids. See U2-110 (fleet incomplete). — review: A+B

### U2: maintainability report (site survey of a built plant): Terms

- [U2-085] (ch: 1,2,3,4) (loc: MR p. 4–5) OTG = On The Ground: item reachable by forklift or another wheeled device. Defined. — use: glossary; lifting-matrix position class. — review: A+B
- [U2-086] (ch: 1,2,3,4) (loc: MR p. 4, 6, 44) USKY = Under Sky: item reachable by crane from above; the text also says "open sky position". Defined. — use: glossary; position class. — review: A+B
- [U2-087] (ch: 1,2,3,5) (loc: MR p. 6, 27, 32) LxC = Elevated Enclosed: an elevated item (on a structure, a base or in a containment) not reachable by crane or ground device; needs a local lift, then transfer to a USKY point. The letters are not expanded beyond "Elevated Enclosed". — use: glossary; ask the author what "LxC" stands for. — review: A+B

### U3: mechanical handling study r2: Deliverable structure

- [U3-043] (ch: 7, 2) (loc: MHS-PDF p. 87 and parameter lists) Traceability: each weight and dimension carries a bracketed reference to a vendor datasheet or drawing. The 60, 230 and 700 t classes cite a specific crane load-chart document; the 150 t and 450 t classes cite none. — use: Ch. 7 / Ch. 2 rule: every weight and every crane class cites its source; a missing source is [CHECK] status in the matrix. — review: corrected by D (gap in chart references added)

### U3: mechanical handling study r2: Gaps or weaknesses noticed

- [U3-090] (ch: 1, 2, 6) (loc: MHS-PDF whole) No lifting matrix, item classification, decision tree or maintainability score. Apart from the monorails, the handling problems (roof over machines, panels without lugs, scaffold-dependent flanges, a single crane side, long radius) are handled as procedure steps, not raised as findings or change proposals. — use: Ch. 1 / Ch. 6 contrast: the same work done at FEED would produce design changes instead of dismantling steps; link the handling study to the maintainability review and change proposals. — review: A+B

### U3: mechanical handling study r2: Methods and logic

- [U3-005] (ch: 4, 2) (loc: MHS-PDF p. 21) The required lift is the heaviest single piece lifted, not the package weight. The complete turbine is listed at 89.4 t and the rotor at 11.75 t, while the crane is sized for a 46 t maximum lift. The source does not say which piece the 46 t is (upper casing presumably; see U3-079). Project values. — use: Ch. 2 matrix field "heaviest maintenance lift (named piece)" in place of "equipment weight"; Ch. 4 rule. — review: B only, confirmed
- [U3-031] (ch: 2, 4) (loc: MHS-PDF pp. 71–72) No crane for the lube oil console. Given its position (under or inside the package) and the item weights, a forklift with jib is used and no crane is expected. The moved items weigh up to ~1.01 t against a jib rating of 1.1 t at 2 m (project values). — use: Ch. 2 lifting matrix logic: the lifting means follows from position and weight. — review: corrected by D (A said "all below ~1 t")
- [U3-032] (ch: 2, 8) (loc: MHS-PDF pp. 71–72) Console move-or-repair-in-situ split, with a dry-weight table per component (project values): motors ~725 kg each, pumps ~1005 kg each, emergency motor ~1010 kg, emergency pump ~375 kg, main filters ~640 kg each, small filters 41–130 kg, coolers ~3.65–3.7 t, accumulator ~350 kg; console total 38.2 t. Only motors, pumps and filter elements are moved. Coolers, accumulator and filter housings are static and are inspected and repaired in place. — use: Ch. 2 matrix column "moved / maintained in situ" with the reason; Ch. 8 package/skid default. — review: A+B

### U4: mechanical handling study r0: Deliverable structure

- [U4-029] (ch: 7, 2, 9) (loc: MHS-R0 Table of Contents) Outline of the r0 study: 1 Scope of the document (1.1 General, 1.2 Disclaimer); 2 The plant (scope item list, combination rule); 3 Tools and procedures (3.1 Lifting procedure; 3.2 Safety procedures with 3.2.1 Work safety during mechanical handling and 3.2.2 Work safety during lifting operations); 4 Crane positioning, storage and transportation areas (4.1–4.3); 5 Material handling procedures, one subsection per item; 6 References; 7 List of figures; 8 List of lifting tools. — use: Ch. 7 / Ch. 9 outline of a shutdown-oriented handling study for one package; compare with the FEED-stage study and later revisions to show the life cycle. — review: A+B
- [U4-035] (ch: 2, 7) (loc: MHS-R0 §2 The plant) Explicit scope boundary: only the listed items are covered; anything not listed is out of scope. — use: Ch. 2 / Ch. 7: every study states its equipment list and exclusions. — review: A only, confirmed

### U4: mechanical handling study r0: Findings and lessons

- [U4-060] (ch: 4, 2) (loc: MHS-R0 §5.2.1–§5.2.2) The turbine's maximum lifted weight (46 t) is well below the complete turbine weight (89.4 t; rotor 11.75 t): the study lifts sub-assemblies (upper casing, rotor), not the whole machine. Project values; author to confirm before use as his rule. — use: Ch. 4 / Ch. 2 lesson: the lifting matrix entry is the heaviest removed part, not the equipment weight (see U4-071 for the weakness that the 46 t part is not named). — review: B only, confirmed

### U4: mechanical handling study r0: Methods and logic

- [U4-004] (ch: 4, 7, 2) (loc: MHS-R0 §2 The plant, TOC p. 6) Combination rule: each item's handling procedure is written in isolation (nothing else dismantled at the same time). If several items are maintained together, follow the instructions for the largest and heaviest item, and use the largest crane needed by any item in the combination for the whole job, even for the lighter lifts. — use: Ch. 7 rule for building shutdown handling procedures from per-item procedures; Ch. 4 crane sizing for a work package (one crane, sized for the worst lift); Ch. 2 note that the matrix is per item and combinations need a separate check. — review: A+B
- [U4-020] (ch: 7, 1, 2) (loc: MHS-R0 §5.1.3, §5.2.4, §5.3.3, §5.4.5, §5.5.4, §5.7.4, §5.8.3, §5.9.3) Recurring disconnection pattern: drain; remove insulation; loosen flanges; tie the spool to hook or sling; unbolt; lift or carry to storage; blind the open pipe immediately reusing the old gasket and cover or plug the equipment nozzle (to keep dirt out). Reassembly: remove blinds and covers, inspect flange face (install only if the finish is intact), new gaskets, torque in pattern. — use: Ch. 7 standard sub-task block for every piping disconnection; Ch. 1 support for "every removal is two jobs"; Ch. 2 note that blinds and covers are handled items too. — review: A+B
- [U4-021] (ch: 8, 2, 7) (loc: MHS-R0 §5.9 Lube Oil Console, §5.9.2) Package triage by sub-item table (ID, item, dry weight): of the console sub-items only the rotating sets (main/standby pumps and motors, emergency pump and motor) and filter elements are moved; coolers (~3.7 t each), accumulator and filter housings stay as static equipment inspected and repaired in situ; conclusion: no crane needed, forklift with jib only. Project values; author to confirm before use as his rule. — use: Ch. 2 first filter of the lifting matrix (removed vs in-situ); Ch. 8 method for packages and skids. — review: A+B

### U5: mechanical handling study r2, author's draft: Deliverable structure

- [U5-033] (ch: 1,2,7) (loc: MHS-AD TOC) Study outline: 1 Premises (introduction and project description, purpose, battery limits, abbreviations, definitions); 2 References (project documents; international standards); 3 Methodology (equipment selection with main exclusions; criteria and handling thresholds; handling processes per equipment / threshold); 4 General handling equipment considerations (4.1 Lifting devices); 5 Maintenance handling study, by plant area, one subsection per item or item group. — use: table-of-contents template for the mechanical handling study (Ch. 1 overview, Ch. 2 / Ch. 7 deliverable). — review: A+B
- [U5-037] (ch: 2,7,9) (loc: MHS-AD §5 intro TOC p. 27; every §5.x.y) Per-item sheet fields: tag; equipment and sub-items; equipment description; weight to be handled (per sub-item); dimensions to be handled; category (sub-item) with maintenance frequency each; handling class; transfer class; then three text blocks: Maintenance access, Maintenance steps, Handling figures (marked-up 3D captures with captions). Some sheets add a valves list by tag. — use: item-sheet template (Ch. 2, Ch. 7) and record structure for Ch. 9. — review: A+B
- [U5-038] (ch: 2,8) (loc: MHS-AD §5 sheets, e.g. §5.1.1, §5.3.1, §5.3.8, §5.3.20) Sub-items get their own rows with their own frequencies (pump and motor; column and shutdown valves; vessel and emergency shutdown valve; filter and motorised valves; fan and fan motor). — use: Ch. 8 breakdown of an item type into handled sub-items; Ch. 2 row structure. — review: B only, confirmed
- [U5-039] (ch: 2) (loc: MHS-AD §5 sheets) The weight field is labelled "weight (to be handled)" and is meant for the handled part (e.g. pump and motor separately, "valves and flanges", "elbow pipe and flanges"). But several entries give whole-item weights (shell-and-tube exchangers 24.9–118.6 t, a coalescing filter 31.4 t whose only handled part is the cover). — use: Ch. 2 rule: record the lift, not the item; the inconsistency shows why the rule must be explicit. — review: corrected by D (B stated the rule as applied throughout; source is mixed)
- [U5-041] (ch: 2,7) (loc: MHS-AD §5 intro, Table 5-1, TOC p. 24; §5.1, TOC p. 27) The study is broken down by plant area per the overall key plan (process unit, compressor shelter, slug catcher and pipe rack, two utility areas, control room and substation areas, condensate area, flare areas, existing pipe rack), each with a key-plan figure. Scope limits inside an area are stated (e.g. only the new pumps in an existing area). — use: Ch. 2 / Ch. 7 study organisation by plot area, which maps to shutdown zones. — review: A+B (merged; unit codes left out)
- [U5-042] (ch: 2,6) (loc: MHS-AD §5.3.17 Conclusions, TOC p. 131) Item verdict format: a statement that the contractor's proposed solution meets the requirements, plus a one-sentence route summary (components lifted by the monorails, laid down on the marked laydown areas, carried on by manual or motorised devices to an open-sky location). Only this sheet has a verdict. The source names the requirement holder as "Contractor Authority" (likely a slip for the company / client). — use: Ch. 6 review verdict per item (pass statement against a named requirement). — review: corrected by D (A read "company's requirements"; source says "Contractor Authority")

### U5: mechanical handling study r2, author's draft: Gaps or weaknesses noticed

- [U5-092] (ch: 2,7) (loc: MHS-AD, whole document) No life-cycle elements: no revision log in the text, no open-points / hold list, no link from findings to change proposals, no feedback from operation; frequency limited to the main overhaul. The study describes what the design allows rather than listing design problems; only one sheet has a verdict. — use: counter-example for Ch. 7 (living study needs an action register and revision logic). — review: A+B (A-040 and A-100 merged with B-079)
- [U5-093] (ch: 2,7,9) (loc: MHS-AD §5.2.1, §5.2.2, §5.3.1, §5.3.5, §5.3.6, §5.3.7, §5.3.9, §5.3.12, §5.3.18, §5.3.20, §5.3.21) Copy-paste errors: a feed gas compressor sheet describes a residue gas compressor (§5.2.1); a drums-and-filter sheet describes a lube oil pump (§5.2.2); a column sheet's valve tags differ between tag field and text (§5.3.1); sheet tags do not match the heading on two vessels (§5.3.5, §5.3.6); a pit vessel sheet sends its pump to the wrong paragraph (§5.3.7, should be §5.3.4); a KO drum is called "feed gas expander" (§5.3.9); a reflux drum text names another drum (§5.3.12); sibling pump tags differ between heading and sheet (§5.3.18); a filter tag typo (§5.3.20); the dryer sheet carries the dry gas filter description (§5.3.21). — use: argument for generating item sheets from one database (Ch. 9) and for a QA check (Ch. 7). — review: A+B (each error pinned by D)
- [U5-094] (ch: 2,9) (loc: MHS-AD §5 sheets) Placeholder data: many weights are "> 150 kg (valves and flanges)" or "-", many dimensions "-", one dimension is a model code ("150-665/2", §5.3.17); frequencies (2, 3, 5, 10 years; 40 000 running hours) given without a source and mixing units. Values project values. — use: Ch. 2 data-quality rule (real weight and size, with a source column, or flag it); Ch. 9. — review: A+B (frequency list corrected: 2 years also used)
- [U5-095] (ch: 1,2) (loc: MHS-AD §1.4, §3.1, §3.1.1) The 25 kg manual-handling limit is attributed to OHSAS 18001 as "51 pounds ~25 kg". OHSAS 18001 is a management-system standard with no weight limit and has been replaced by ISO 45001; 51 lb is about 23 kg and matches the NIOSH lifting-equation load constant. — use: [CHECK] before the book cites any manual-handling limit; possible sources to check: the NIOSH equation, ISO 11228-1, national regulations. — review: A+B
- [U5-096] (ch: 2) (loc: MHS-AD §3.1 vs §3.1.1) Contradiction: UPS batteries are an example of an item that triggers handling specifics ("designed to be changed"), and also listed under exclusions as "replaced by design". — use: Ch. 2 needs one clear treatment of change-out consumables. — review: A only, confirmed
- [U5-097] (ch: 2) (loc: MHS-AD §5 sheets) Handling classes follow no stated rule: a 270 kg lube oil pump on a trolley is D/2 (§5.2.4); drums whose only handled items are > 150 kg valves are D (§5.3.5 ff.); a 31.4 t coalescing filter and an 8.8 t dry gas filter are B/3 (class reflects the davit-opened cover); towers with top davits are C/3; transfer class 2 (forklift) is given to pumps lifted by mobile crane onto a truck (§5.3.4, §5.3.7) while a similar shed pump is D/3 (§5.1.1). — use: the book needs an explicit rule (threshold table or decision tree) and should rate the handled part, not the item. — review: A+B (examples checked by D)
- [U5-098] (ch: 1,2,5) (loc: MHS-AD §4 vs §3.1.1 and §5) Contradiction: §4 asks for permanent lifting appliances for every component over 25 kg including valves, while §3.1.1 sets a separate 2 1/2 in valve cut-off and §5 solves most removals with mobile cranes. — use: the book states the fixed / mobile / portable rule once. — review: A+B
- [U5-099] (ch: 1,2) (loc: MHS-AD §1.5, §3.2, §3.3) "Threshold" is defined and §3.2 / §3.3 are titled "handling thresholds", but no threshold table is given beyond 25 kg and 2 1/2 in. — use: the book's lifting matrix should provide the threshold table the study promises. — review: A only, confirmed
- [U5-106] (ch: 2,6) (loc: MHS-AD §5 Table 5-1, Figure 5-1) Plant area table skips row 11 and repeats the compressor shelter row; the mark-up legend is an image only. — use: minor; the book's legend should be text. — review: B only, confirmed

### U5: mechanical handling study r2, author's draft: Item-type practice

- [U5-057] (ch: 2,8) (loc: MHS-AD §5.3.11, TOC p. 106) A 1 in valve on a vessel top platform is carried by hand; the manhole has a built-in davit "for opening without external lifting device". — use: example of a manual-handling exclusion inside an item sheet (Ch. 2); Ch. 8 small valves. — review: A+B
- [U5-067] (ch: 8,2,5) (loc: MHS-AD §5.3.27, TOC p. 184) Large inlet coalescing filter: a built-in davit on top opens the filter and places the cover on the platform; manhole on a built-in davit. Classed B despite a stated weight of 31.4 t, because only the cover is handled. — use: Ch. 8 filter entry; Ch. 2 point: class follows the handled part, not the vessel. — review: A+B

### U5: mechanical handling study r2, author's draft: Methods and logic

- [U5-001] (ch: 2,6) (loc: MHS-AD §3 Methodology, TOC p. 19) "Handling Strategy Selection" (HSS) runs in four steps: (1) select equipment against the criteria of §3.1; (2) analyse the 3D model for the right maintenance, access and handling approach; (3) define maintenance access and approach (main maintenance steps); (4) print and mark up 3D model captures to show the most critical maintenance steps. — use: method box for Ch. 2 (how the matrix is built) and the backbone of Ch. 6 "How we get there" (the model is the working medium, mark-ups are the output). — review: A+B
- [U5-002] (ch: 1,2) (loc: MHS-AD §3.1, TOC p. 19) Basic fork: maintenance handling means disassembly in situ, either for maintenance in situ or for transport to a workshop with the right tools. — use: Ch. 1 / Ch. 2 opening distinction ("fix it where it stands, or take it away"); every matrix row answers this first. — review: added by D
- [U5-003] (ch: 1,2) (loc: MHS-AD §3.1, TOC p. 19) Four triggers for "handling specifics": (a) the item cannot be moved by hand within HSE limits (written as "51 pounds ~25 kg", attributed to OHSAS 18001; project value; author to confirm before use as his rule; source is doubtful, see U5-095); (b) no handling solution by design: no specific lifting device, no general-purpose fixed installed overhead crane, or the item is designed to be changed out (e.g. UPS batteries); (c) standard maintenance is not possible in situ (special tool or workbench needed); (d) in-situ maintenance carries more risk than moving the item, because handling is a risk to people and item but some jobs are only safe in a controlled environment. — use: four-question screening checklist at the entry of the lifting matrix (Ch. 2); trigger (d) is a strong Ch. 1 "Why bother" point (move it only when the job is safer elsewhere). — review: corrected by D (trigger (b) wording per source: "specific lifting device or generic purpose, fix, installed overhead crane")
- [U5-004] (ch: 2,6,8) (loc: MHS-AD §3.1.1 Main Exclusions, TOC p. 20) Exclusion filter before the matrix: (1) outside the battery limits (existing equipment); (2) not in the 3D model or shown only as a black-box footprint (skids); (3) composite electrical items maintained on hand-portable parts (UPS, electrical and instrument cabinets, monitoring panels); (4) items replaced by design (non-regenerative filters, oil filters, UPS batteries); (5) all items under 25 kg whatever their type; (6) all valves under 2 1/2 in, judged hand-portable by weight. 25 kg and 2 1/2 in are project values; author to confirm before use as his rule. — use: Ch. 2 exclusion table ("what does not go in the matrix, and why"); the valve size cut-off is a candidate Ch. 8 rule [CHECK with author]; the black-box skid exclusion is a Ch. 6 / Ch. 8 trap (see U5-101). — review: A+B
- [U5-005] (ch: 2,7) (loc: MHS-AD §3.1, TOC p. 19) Scope boundary: the study covers maintenance only; revamping, repurposing and plant modification are excluded because each is a one-off to be studied in its own risk assessment. — use: Ch. 2 / Ch. 7 scope statement; separates recurring maintenance handling (the living study) from one-off modification lifts (management-of-change route). — review: A+B
- [U5-007] (ch: 2,8) (loc: MHS-AD §3.2, TOC p. 20) Criteria, in order: item type (primary), weight, dimensions (both collected from project documents and classified), position (relative to piping and maintainable items in the 3D model), accessibility. — use: column logic of the lifting matrix (Ch. 2) and the classification axis for item types (Ch. 8). — review: A+B
- [U5-008] (ch: 2,7) (loc: MHS-AD §3.3, TOC p. 21) Handling processes "contain all the activities that surround the specific technical maintenance" and allow a safe handover of the equipment to the specialists. They differ between items because of (a) feasibility as weight and size grow, (b) the risk mitigation that follows from weight and size, (c) proper maintenance practice per the cited standards. The prescriptions are meant as the base for future maintenance plans and shutdown work scopes. — use: Ch. 1 framing (handling serves the specialist's job: it delivers the item and takes it back); Ch. 7 life-cycle link from study to maintenance plans and shutdown scopes. — review: corrected by D (A and B merged; handover phrase added)
- [U5-009] (ch: 2,5) (loc: MHS-AD §5 intro, TOC p. 24–27) Handling class scale: A = manual handling; B = mobile / portable lifting (mobile chain hoist, davit, etc.); C = fixed lifting (monorail, bridge crane); D = heavy crane lifting. — use: table template for the lifting matrix (Ch. 2); the device ladder for Ch. 5; compare with the decision-tree end states in the DT unit. — review: A+B
- [U5-010] (ch: 2,3) (loc: MHS-AD §5 intro, TOC p. 24–27) Transfer class scale: 1 = manual transfer; 2 = transpallet / forklift movement; 3 = crane lifting movement; 4 = transpallet / forklift and crane lifting movement. Lifting and moving are rated separately. — use: Ch. 3 transport axis; with U5-009 a two-axis notation (e.g. "C/2" = fixed lift, then forklift); supports "every removal is two jobs: lift and move". — review: A+B
- [U5-011] (ch: 2,3,8) (loc: MHS-AD §5.1.1 to §5.6.3, TOC p. 28–220) Class pairs as assigned in the item sheets: D/3 for most vessels, drums, columns with crane-lifted valves, air coolers, fired heaters, ground-level shell-and-tube exchangers, flare tips, receivers and one vertical pump set; D/2 for compressor drums, a small lube oil pump, crane-lifted pit pumps, one vessel with platform trolley transfer, and an expander-compressor; D/4 for dryers (valves at height) and for elevated exchangers and kettle reboilers; C/2 for horizontal pumps under monorails; C/3 for a compressor in a building with overhead crane and for two towers with top davits; C/4 for actuated valves under a platform (hoist + trolley + crane); B/3 for two filters opened by installed davits. Class A and transfer class 1 are used by no item. — use: worked example of the combined classification (Ch. 2, Ch. 3); the book can build a 4x4 matrix with typical item types per cell, after fixing the inconsistencies in U5-097. — review: corrected by D (actuated valves are C/4, not D/4; exchangers split D/3 ground vs D/4 elevated; full list checked against every sheet)
- [U5-012] (ch: 2,7) (loc: MHS-AD §5 intro, TOC p. 27) The maintenance frequency recorded is that of the main overhaul preventive maintenance task; it does not cover unplanned events or minor PM that needs no dismantling, movement or handling. — use: definition rule for the frequency column (Ch. 2) and the task-list link (Ch. 7). — review: A+B
- [U5-013] (ch: 2,7) (loc: MHS-AD §5.3.8, TOC p. 91) Footnote rule for manual valves: their frequency is entered as 10 years with the note that manual valves are assumed to be removed only for unplanned maintenance or the main equipment's overhaul (10 years is a project value). — use: Ch. 2 frequency rule for passive items (they follow the parent's overhaul, not their own PM); Ch. 7 scope link. — review: added by D
- [U5-014] (ch: 2) (loc: MHS-AD §5 intro, TOC p. 27; §3.1) Manual movement and handling are not studied: no procedures for items under 25 kg (project value). Class A and transfer 1 exist on the scale but no item uses them. — use: Ch. 2 states where the matrix stops and the manual-handling assessment takes over. — review: corrected by D (checked: no sheet uses A or 1)
- [U5-015] (ch: 2,8) (loc: MHS-AD §5.3.18 TOC p. 145; §5.3.19 TOC p. 150) Representative-item method: where items have similar duty and layout position, the sheet refers to a fully worked sheet, "deemed applicable", instead of repeating it (reflux and export pumps refer to the feed pump sheet; one fired heater's figures cover the other). Figures are still given per item. (The second flare tip, §5.4.2, repeats the first word for word rather than referring to it.) — use: Ch. 2 / Ch. 8 tip: work one representative per family in depth, reference it from siblings, but still check each sibling's layout in the model. — review: corrected by D (§5.4.2 is a verbatim repeat, not a referral)
- [U5-031] (ch: 2,7) (loc: MHS-AD §4, TOC p. 22) Local handling facilities must cover: handling in normal operation (consumables, lubricants, chemicals); routine maintenance in operation; periodic visits and inspections; planned preventive maintenance; periodic visits of machinery (compressors, gas turbines, diesel generators); servicing, maintenance and major overhaul. — use: checklist of handling occasions (Ch. 2 rows beyond the overhaul; Ch. 7 operation-phase handling, not only shutdowns). — review: A+B
- [U5-032] (ch: 2,5) (loc: MHS-AD §4, TOC p. 22) The handling principle and local facility depend on load size and weight, type and frequency of the handling operation, equipment layout, and the transfer of loads. — use: one-line principle for Ch. 2 / Ch. 5. — review: A+B

### U5: mechanical handling study r2, author's draft: Terms

- [U5-086] (ch: 1,2) (loc: MHS-AD §1.4, TOC p. 6) Abbreviations defined: HSS = Handling Strategy Selection (the method of §3); WS = workshop; also HSE, OHSAS, OSHA, P&ID. — use: glossary check against MEMORY.md. — review: A+B
- [U5-087] (ch: 2,3) (loc: MHS-AD §5 intro) "Handling class" (A–D) and "transfer class" (1–4) as in U5-009 and U5-010. — use: candidate terms for the lifting matrix and the transport philosophy. — review: A+B

## Equation source: present-value life-cycle cost (web check and registers, 2026-12-07)

The book uses this for the cost of handling over the plant's life (EIC, equation list). The values are the sources' own. RES re-ran the worked arithmetic: NIST's $1,000 / 1.03^5 = $862.61 and UPV(5 yr, 3 %) = 4.5797 both check. So does Dhillon's Example 10.3: 2,500 × (1 − 1.08^−12)/0.08 = 18,840.2.

**Citable formula source (free, current).** NIST Handbook 135 (Kneifel & Webb, HB 135e2025, Aug 2025; doi 10.6028/NIST.HB.135e2025):

| Source | Edition/status | Formula as stated | Locator | Tag | URL |
|---|---|---|---|---|---|
| Kneifel J., Webb D. NIST Handbook 135, Life Cycle Costing Manual for the Federal Energy Management Program. NIST HB 135e2025 | Aug 2025; supersedes 2022 Ed. Update 1; free; doi 10.6028/NIST.HB.135e2025 | PV = F_t / (1+d)^t | Eq. 3-5, §3.1.1, p. 22 | [V] | https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf |
| Same | Same | One-time amount: PV = FV · 1/(1+d)^t; worked example $1000 at year 5, 3 % gives $862.61 | Eq. 3-6, §3.2.1, p. 26 | [V] | as above |
| Same | Same | Uniform annual amount: PV = A0 · [(1+d)^t − 1] / [d·(1+d)^t] = A0 · UPV(t,d); $100/yr for 5 yr at 3 % gives $457.97 | Eq. 3-7, §3.2.2.1, p. 28 | [V] | as above |
| Same | Same | LCC = Σ (t=0..N) C_t / (1+d)^t; building form LCC = I + Repl − Res + E + W + OMR + X | Eq. 5-1, 5-2, §5.1.1–5.1.2, p. 69 | [V] | as above |
| IEC 60300-3-3:2017, Dependability management, Part 3-3: Application guide, Life cycle costing | Ed. 3.0, 2017-01-27; stability date 2029; replaces 2004 ed. | The free preview shows contents only: Annex B (informative) B.5 "Opportunity costs, discounting, inflation and taxation" p. 29; Annex C (informative) C.2 "Discounted cash flow (DCF)" p. 30; C.6 "Time value of money" p. 31. The formula is not visible | Preview contents | [V] | https://webstore.iec.ch/en/publication/31206 ; https://www.vde-verlag.de/iec-normen/preview-pdf/info_iec60300-3-3{ed3.0}b.pdf |
| ISO 15686-5:2017, Buildings and constructed assets, Service life planning, Part 5: Life-cycle costing | 2nd ed., 2017-07; replaces 2008; confirmed 2024 per ISO record (snippet) | Definitions only in the sample: 3.2.2 NPV, "sum of the discounted future cash flows"; 3.3.1 discount rate. Sections 4.8 "Discounting costs to present values" (p. 17) and 7.4 "Present value" (p. 27) are not in the sample | Sample pp. 1–4 | [V] text; [S] confirmation | https://cdn.standards.iteh.ai/samples/61148/788994fb469a43f3af1f1e6d046cfa71/ISO-15686-5-2017.pdf ; https://www.iso.org/standard/61148.html |

**In the registers (settled, cite by ID):**
- DH99-08-008: Dhillon 1999, Ch. 8 "Discounting Formulas": single payment, uniform series, present value; Examples 8-1 to 8-4.
- DH99-08-010: LCC steps (Dhillon after Coe 1981), secondary.
- DH99-08-015: LCC Model I, recurring cost at PV plus non-recurring cost (after Reiche 1980), secondary.
- DH02-10-015: Dhillon 2002, Example 10.3, pp. 158–159. Two bids compared by PV of corrective maintenance over 12 years at 8 %: $18,840.20 vs $21,101.01. This is the closest published model for a worked handling-cost example.
- BA17-04-009: Barker, after Fabrycky & Blanchard (1991). LCC is usually measured by NPV, and equipment is chosen on the least negative NPV.

**Not readable:** the discounting clauses of IEC 60300-3-3:2017 (Annex C.2) and ISO 15686-5:2017 (§4.8, §7.4). Cite them by name only, and take the formula from NIST HB 135 or Dhillon.

## Web check: NORSOK Z-008 current edition (2026-12-08)

- **NORSOK Z-008:2024** *Risk based maintenance and consequence classification*, published 20 December 2024, replaces NORSOK Z-008:2017; the current product [V]. "Utgave 1.0" is the shop's version field, so the NORSOK edition number is still [CHECK]. https://online.standard.no/nb/norsok-z-008-2024

## Calibration for worked examples (2026-12-08): resolving the non-author [CHECK]s in the Ch. 2 draft

From web checks on 2026-12-07/08 (single workers). Values are the sources' own.

| Draft line | [CHECK] | Finding | Action |
|---|---|---|---|
| 191 | ISO 45001 clause 6.1.2 against a licensed copy | Heading "Hazard identification and assessment of risks and opportunities" [S, ToC copies]; ISO OBP preview refused (403). It is a management-system standard with no numeric mass limit [B]. | Keep the sentence without the clause number ("ISO 45001 requires hazard identification and risk assessment but sets no mass"), or keep 6.1.2 with [S] |
| 244 | ISO 31000:2018 3.1 clause number | "Effect of uncertainty on objectives" is 3.1 in ISO 31000:2018 (via ERA's reproduction of ISO 31000:2018(en)) [V, ERA] | Drop the CHECK |
| 244 | ISO 31000:2018 3.1 Note 3 wording | Note 3: "Risk is usually expressed in terms of risk sources (3.4), potential events (3.5), their consequences (3.6) and their likelihood (3.7)." [V, ERA reproduction] https://www.era.europa.eu/era-railway-terminology-collection/risk/term_2/sms_safety_culture_human_and_organisational_factor | Quote the 2018 note and drop the 2009 Note 4 if wanted |
| 247 | note wording (3.7 likelihood, frequency) | Likelihood Note 1 still ends "(such as a probability or a frequency over a given time period)" [V, ERA reproduction]; Note 3's cross-reference confirms the number 3.7 | Drop the CHECK; cite ISO 31000:2018, 3.7, Note 1 |
| 268 | Z-008 edition | **NORSOK Z-008:2024** *Risk based maintenance and consequence classification*, published 20 Dec 2024, replaces Z-008:2017 [V] | "NORSOK Z-008:2024" |
| 333 | discounting clauses of both standards not read | Not readable: previews show headings only (IEC 60300-3-3 Annex B.5, C.2, C.6; ISO 15686-5 §4.8, §7.4). The ISO 15686-5 3.2.2 NPV definition is [V] (sample). | Say less: keep the 3.2.2 definition; drop "treats discounting in Annex B, B.5", or say "covers discounting (contents)"; take the formula from NIST HB 135 |
| 672 | HSE thorough-examination page year | "Updated: 2024-10-29" [V]; title "Thorough examinations and inspections of lifting equipment"; URL https://www.hse.gov.uk/work-equipment-machinery/thorough-examinations-lifting-equipment.htm (plural) | HSE (2024); fix the title and URL |
| 676 | edition (NORSOK Z-008 in the standards list) | **NORSOK Z-008:2024** [V] (see line 268) | "NORSOK Z-008:2024, *Risk based maintenance and consequence classification*" |
