# CQA report: Ch. 9 Software for Mechanical Handling Work

## 2026-12-07: EIC draft, full pass (draft.md 20:38:45)

**Scope:** p001–p133. The claims were checked against research.md parts A–D by evidence tag. The cross-references were checked against the Ch. 2, 5, 6 and 7 drafts. The P-201A example was checked against Ch. 2, 6 and 7. A citation agent checked every software and standard claim and the reference list.

**Clean:**
- Template order is per VOICE.md.
- There are 133 IDs, all unique. No running-text paragraph is over 130 words.
- No "mh_navis", client names, project codes, user names or crane margin value. p073 calls the margin "project data, set by the project's philosophy or its client".
- The disclosure appears once (p004, author's voice, `[CHECK]` on its wording). Elsewhere the tool is "the recommended tool".
- Tone: no superlatives and no ranking. Products are "in no order" (p003, p097). The detail on Navisworks is justified in p003.
- Terms: no "removable part", "laydown area", "turnaround" or "access aid". The 5 uses of "lifting plan" are boundary uses (p073, Trap, Takeaway). "Preliminary lifting capacity calculation" is used throughout. No use of "expert".
- Quotes: the draft has no direct quotes, and no unquoted vendor run of 9 or more words.
- The tool-function claims (p027–p124) match research parts A and D, with one exception (M12).
- Every in-text citation has an entry, and every entry is cited. The suffixes 2026a/b, 2027a–d, AVEVA n.d.a/b and SAP n.d.a–c point to the right documents.
- P-201A example:
  - The motor (450 kg estimate, 2 years, W3-F2) matches ch02:37.
  - The monorail ruled out by the 12 in line matches §2.5.3.
  - PE-201A at 1 t, LZ-2, bay 3, AB-04 and HWI-P-201A-M01 match Ch. 7 (Figure 7.2, §7.6).
  - Finding 60-07 (tray under the rack beam, moved to the upper tier) matches Ch. 6 Table 6.1.
  - The SWL basis (heavier part plus hoist plus rigging) follows Ch. 5.
  - Note: Ch. 5 still says LP-201. That is Ch. 5's own M5, and the fix is in progress.
- Cross-references that check out:
  - Ch. 6: §6.4.4, §6.4.5 with Table 6.1, §6.4.7–§6.4.9.
  - Ch. 7: §7.1, §7.4.2, §7.4.3, §7.5.3, §7.5.5–§7.5.10, Figure 7.2 step 2 ("Check the SWL marking and examination tag of PE-201A"), §7.6.
  - Ch. 2: §2.4.1, §2.4.2, §2.4.7, §2.4.9, Figures 2.1 and 2.2, §2.5.

### BLOCKER
- **B1 — p021: inference stated as fact.** "A maintenance envelope modelled as a soft obstruction is then reported when something is placed in it" has no research item. Research says only that the clash utility "distinguishes between hard and soft clashing items".
  - Also: the clash-check claim rests on the E3D **1.1** clash page. That page is not in the references, and n.d.a (the 2.1 OBSTRUCTION attribute page) does not cover the clash check.
- **B2 — p091: scope widened beyond the source.** "Manufacturer-independent tools such as 3D Lift Plan and craniMAX CRANEbee hold the load charts of many makes".
  - Research gives "manufacturer-independent" for craniMAX only.
  - The A1A claim comes from 3dliftplan.com, which is not in the references. The cited a1asoftware.com says only "OEM lift charts".
- **B3 — p095: wrong source and widened claim.** "Digital twin platforms link equipment tags to the 3D model and to operating data (Bentley Systems n.d.)".
  - The Bentley page says it consolidates 1D/2D/3D data under an ISO 15926 schema.
  - Tag-to-model linking comes from a different source (B.6).
  - "Operating data" is in no research item.
- **B4 — Table 9.2 (p096): category rows widened from single products.**
  - The rows "holds clearance volumes as soft obstructions", "object movement linked to clash tests", "revision control; completeness checks" and "clash of model against scan" are verified for E3D, Navisworks, AVEVA AIM and Cyclone 3DR only.
  - They are not verified for AVEVA Review, Forte Review, InConcert, ProjectWise or FARO SCENE (research open check B.10 #10).
  - Fix: attribute each row's capability to the verified example ("e.g. in E3D"), or verify the others.
- **B5 — dropped hedges on "no field" and "none defines".**
  - Table 9.2 CMMS row: "No field for method, device, lift weight or route". Research B.3 [B] says "no standard field … was found in the pages checked", and IFS was never checked.
  - p100: "No category of Table 9.2 and no exchange standard defines a handling attribute set". p025 hedges this correctly ("none of the exchange standards checked"). Restore that hedge in p100 and in the table row.
- **B6 — p123: Maximo "attached documents".** IBM lists task, labour, materials, services and tools. Document attachment is unverified (open check B.10 #8). Remove it, or mark it `[CHECK]`.

### MUST-FIX
- **M1 — [B] items stated as plain fact, with no hedge and no `[CHECK]`.** This is the pattern that runs through the chapter:
  - p120 "What none of these systems holds…"
  - p091 "These tools plan one lift with one crane… hold neither…"
  - p092 "Handling content enters the CMMS as operation text or as an attached document"
  - p093 "checks that a deliverable… exists. It does not check…"
  - p094 "A scan… has no objects, tags or weights…; it is the record against which…"
  - p095 "Neither carries a handling data model…" (the "checked" hedge is dropped)
  - p133 "These functions check a path… do not find one; a curved route is therefore built…"
  - p122 "applies no logic"; "does not hold the study…"
  - p121 "The weight in the model is the dry or operating weight of the whole unit"
  - p064 "maintainable item level is close to the removable equipment part"
  - Fix: either the author confirms each as his practice-based judgement (then it can stand in the book's voice), or hedge it ("in the documentation checked", "in the author's experience") or add `[CHECK]`. Per EIC's own brief, [B] stated as fact is MUST-FIX.
- **M2 — p093: two AVEVA statements merged.** "flags missing deliverables against information standards such as CFIHOS and ISO 14224" joins two separate statements (data-quality checks; Information Standards Manager). Split them.
- **M3 — p132: dockable panes and ribbon tabs.** These rest on [S][OLD] (a 2017 API mirror) and [V][OLD] (a 2016 blog). The cited APS pages do not say it. Cite the sources that do, or add `[CHECK]`.
- **M4 — p132: point-cloud formats.** These are on a separate help page (GUID-13CE4AC7), not on 2027a. Add the page, or drop "laser scans" from the 2027a list.
- **M5 — p126: the Freedom conclusion.** "A reviewer with Freedom only therefore sees the handling study through the tool's web application" rests on "Freedom has no plug-ins", which is [S][OLD] (open check C.6 #2); add `[CHECK]`. "Measure and section" in Freedom is not on the 2027b pages.
- **M6 — p122: the 2027 NWD format.** "Navisworks 2027 introduced a new NWD format version" is [S] (a forum post) and [B]. The current `[CHECK]` covers only the Freedom question. Cover the format claim too, and cite a source.
- **M7 — p098 and p123: SAP use.**
  - p098 "a lift becomes an operation of its own, with the rigging crew as work centre…": the mechanism is [V], but this use is [B]. Write "can become".
  - p123 "carry their own inspection history": SAP says only "individually maintained". Drop the inference.
- **M8 — p058: shutdown planning suites.**
  - There is no in-text citation and no reference entry for the Prometheus and IAMTech pages.
  - The absence finding is [V] for the Prometheus page only, so "the vendor pages checked" widens it.
- **M9 — p020: the Octave rename.** The rename is [V], but the Octave pages are not in the references. "Older project documents use the former names" is an inference: cut it, or put it in the author's voice.
- **M10 — p033: wrong locator.** "A study still carrying an estimate at the 90% review … is a finding for the review (Chapter 6, §6.4.2)". §6.4.2 is the general entry check. The final-values check ("Weights are vendor weights, not estimates") is in §6.4.9 (ch06:314). Use §6.4.9.
- **M11 — p057: repeated citation.** The Gullo/Kovacevic-after-Gulati packaging point is told in Ch. 7 §7.5.8 (ch07:446). Under the repeated-citation rule (MEMORY), Ch. 9 should say "as cited in Chapter 7" and keep only its own point.
  - Note: Ch. 9 adds "often the most critical step", which is faithful to the source ("Often, this step is the most critical"), but Ch. 7 doesn't carry it. Either Ch. 7 takes it at pickup, or Ch. 9 keeps just that phrase with the back-reference.
- **M12 — p042: "or hides it".** Research D flags this: the spec has "hide", but the plugin code shows only see-through ("verify before the text says the engineer can hide the rest"). Cut it, or have the author confirm. The same point applies to F3 in Table 9.1 if it implies hiding.
- **M13 — references.**
  - These sources are used in the text but missing from the list: the E3D 1.1 clash page, 3dliftplan.com, Prometheus and IAMTech, the Navisworks point-cloud page, the 2027 NWD source, the Octave rename, and the API plugin sources.
  - These entries do not support the claims they are cited for: Bentley n.d. (p095), IBM n.d. (p123), Autodesk n.d. (p132).
  - NORSOK Z-018 in p100 needs its year (2019) in citation form.

### SUGGESTION
- S1: p056's last sentence ("Templates keep … consistent; the study data make each one usable") echoes ch07:409 almost word for word. Vary it, or cut it.
- S2: the reference list is not in order: A1A sits between Autodesk 2027d and 2026a, and the Autodesk entries are not by year. Sort it alphabetically, then by year.
- S3: p342 "typical frequencies" is the book's own word, so it passes. "estimated frequencies" would match "estimated weights" in the same sentence.

### Open items (known, not failed)
- `[CHECK]`: p004 disclosure wording; p073 ground bearing method; p075 rigging, scaffolding and other aids content (waits for the Ch. 5 restructure); p122 Freedom and 2027 NWD; p058 B.7 vendor pages; p125 ISO 15926 inference; p100 Z-018 contents; p119 page titles.
- `[ASK]`: p013 anecdote.
- `[FIGURE]`: Figure 9.1.

### Verdicts per section
| Section | Verdict |
|---|---|
| Opening, 9.1, 9.2 | PASS |
| 9.3 Why bother | PASS |
| 9.4.1 Step 1 | RETURN (B1–B5, M1, M2, M9) |
| 9.4.2 Step 2 | RETURN (M1 p121) |
| 9.4.3 Step 3 | RETURN (M10) |
| 9.4.4 Step 4 | PASS |
| 9.4.5 Step 5 | RETURN (M1, M3–M6, M12) |
| 9.4.6 Step 6 | PASS |
| 9.4.7 Step 7 | PASS |
| 9.4.8 Step 8 | RETURN (B6, M7, M8, M11) |
| 9.4.9 Step 9 | RETURN (B5 p100, M1 p064) |
| 9.5 On site | PASS |
| 9.6–9.9 | PASS |
| References | RETURN (M13) |

**Verdict: Ch. 9 RETURN (CQA).** Counts: 6 BLOCKER, 13 MUST-FIX, 3 SUGGESTION. The structure, voice, tone, privacy and the method's consistency with Ch. 2–7 are sound. The problems are almost all one evidence pattern: [B] and single-product findings are written as general facts. This is fixable with hedges and attributions.

## 2026-12-07: round 2 (draft.md 20:48:45)

A re-check agent compared the draft with the round-1 findings, the EIC log, research.md and the new Levitt and Lenahan texts. CQA checked M10–M12 directly.

**Closed:** B1, B2, B3, B6, M2, M3, M4, M5, M6, M7, M9, M10, M12, M13.
- The reference list is now complete in both directions: 31 entries plus the secondary-source line, sorted.
- The SAP n.d.a–d suffixes are correct.
- Levitt pp. 142–143 (Ch. 18) and Lenahan p. 180 (Fig. 13.5) have the right locators, with no copying.
- Clean: no mh_navis, client names, project codes, margin value, "removable part", "laydown area", marketing tone, or "turnaround" outside Lenahan's title.

**Partly closed:**
- **B4:** three Table 9.2 rows still credit a capability to the wrong product.
  - Lift planning: "rigging" is craniMAX's, not Liebherr's.
  - CMMS: "job plans" is Maximo's term, and "work orders" has no SAP item in research.
  - Simulation/VR: "full-scale access checks" comes from Kent and "consolidated plant information" from PlantSight, not from the first example, Cadmatic.
  - Fix: credit each capability to its verified product, or reorder the examples.
- **B5 and M1:** these [B] gap statements are still bare:
  - p098 "The CMMS has no field made for handling" undoes the p092 hedge (regression);
  - p093 "holds handling data only if the handover specification asks";
  - p014 "None of the software categories … holds them together";
  - p025 "None of them holds a register…".
  - The p020 blanket hedge covers §9.4.1 only.
- **M8:** Levitt and Lenahan hedges.
  - Levitt says general project management software "may have to be configured to work for shutdowns", and MS Project "allows the addition of fields". The draft's "Scheduling software for shutdowns can carry CMMS work order numbers" drops the condition. Use "Project management software, configured for shutdowns, can carry…".
  - Lenahan p. 180 is one example programme (Fig. 13.5), but the draft reads it as general practice. Use "In Lenahan's example of a daily programme (Fig. 13.5)…".
- **M11:** p057 keeps "often the most critical step" but cites only "Chapter 7 (§7.5.8)", and Ch. 7 does not carry that phrase. Add (Gullo & Dixon 2021, §9.8.5.1), or have Ch. 7 take the phrase.

### New, MUST-FIX
- **N1:** p125 PCA RDL has no item in research.md (no PCA, RDS402389 or "maintenance weight" entry anywhere in the repo), and "it has no lifting method, lifting point or removal route" is a bare absence claim. It also replaced the round-1 [CHECK]. Fix: RES adds a tagged item, and the absence is hedged ("none was found in the searches made") or marked [CHECK].
- **N2:** p093 copies AVEVA unquoted: "report on the quality, consistency and completeness of data" (a 10-word run), plus "flag missing or non-conforming deliverables before handover". Quote it or paraphrase it.
- **N3:** p122 "since the 2027 release the publisher chooses the NWD format version" is not supported. Research gives 2026 for the export option, and 2027e shows only the field. Use "in Navisworks 2027 the publisher can choose the format version when exporting (Autodesk 2027e)".
- **N4:** p100 Z-018 has lost its [CHECK]. The sentence implies that Z-018 is where vendors are asked for weights and lifting points, but its content is not read [B]. Restore the [CHECK], or make the project's requirement the subject, with Z-018 as an example of that kind of document.
- **N5:** the Table 9.2 note is duplicated: p134 (L113) repeats p097 (L116). Delete p134, the new ID.
- **N6:** CRANIMAX: the in-text form is "CRANIMAX n.d." but the entry is "CRANIMAX GmbH (n.d.)". Align them. Lenahan's year: REFERENCES.md LE06 has an open [CHECK] (2005 or 2006) that the draft does not carry. Add it.

### SUGGESTION
- S4: p120 "the closest standard function to a check of a removal path". Add "found in the documentation checked".
- S5: p121 "The weights that the handover standards define are dry and operating weights" is narrower than the source. CFIHOS also defines shell dry and total weight. Use "The weights CFIHOS defines include…".
- S3 ("typical frequencies") is left to GhostWriter's voice pass.

**Verdict: Ch. 9 round 2 RETURN (CQA).** Counts: 4 partly closed and 6 new MUST-FIX; no BLOCKER. All of them are small wording, hedge or locator fixes.

## 2026-12-07: round 3 (draft.md 20:58:36)

All round-2 items are closed:
- **B4:** every Table 9.2 row now names the product that verifies each capability ("verified for the product named in brackets"): Crane Planner and CRANEbee; SAP PM and Maximo; the reported VR design review and PlantSight.
- **M1:** p014 (documentation checked plus [CHECK: author, practice]), p025, p093 ("None of them is described as checking…"), p098 ("In the documentation checked") and p120 ("none of the systems checked") are all hedged.
- **M8:** p058 Levitt "may have to be configured" is kept, and Lenahan is "In one example programme … (Fig. 13.5)".
- **M11:** p057 has its own locator (§9.8.5.1) plus the back-reference to Chapter 7.
- **N1:** p125 PCA "found among the items searched", with a [CHECK] for RES to add the items to research.md.
- **N2:** p093 AVEVA is now quoted.
- **N3:** p122 "in the current release" (2027e). Acceptable.
- **N4:** p100 Z-018 [CHECK] restored.
- **N5:** p134 deleted (the duplicate). This is the one permitted ID removal: a duplicate created in the previous round.
- **N6:** the CRANIMAX entry key matches; Lenahan carries the [CHECK] on the year.
- 142 IDs, all unique. No running-text paragraph over 130 words.

Left open (SUGGESTION only):
- S4: p120 "closest standard function".
- S5: p121 "the handover standards define" (CFIHOS only).
- S3: "typical frequencies", for GhostWriter's voice pass.

**Verdict: Ch. 9 PASS (CQA).** The [CHECK] items are known open items. It goes to EIC for its own sign-off and then to GhostWriter for the voice pass.

## 2026-12-07 — Voice pass, draft mtime 21:06:21 (143 IDs, no duplicates)
Checked: p020, p040, p057, p075, p076, p080, p081, p094, p120, p121, p124, p167 (moved), p168 (new).
- No fact, hedge, citation or locator changed. The p004 disclosure appears once, and the [CHECK]/[ASK] markers are kept. No mh_navis, "up to 25", "access aid", "see N.N" or loose "frequent".
- p121: the McLeod paraphrase is faithful to mcleod ch15:150 ("often the only place where the products of different engineering disciplines … meet"), with no 8-word run. OK.
- p076: "every two years" → W3-F2 agrees with Ch. 2 F2 (1 up to 2 years) and with the P-201A motor in Ch. 2 Table 2.4 (450 kg, 2 years, W3-F2). OK.
- p080: S3 is applied ("estimated frequencies"). Closed.
- p168 (new): the access rule agrees with Ch. 5: F1 is "more often than once a year", and the cherry picker and the tower are separate fallbacks that are not interchangeable. OK; 59 words, a short paragraph allowed under EIC's voice-pass limits.
- SUGGESTION p075: "[CHECK: function content with RES and Ch. 5 once restructured]" can now be worked. Ch. 5 is restructured, but it is in RETURN, so close the check after the Ch. 5 PASS.
**Verdict: PASS.**

## 2026-12-07 — Seven-phase model unit + EIC as-built cross-references, mtime 21:27:42 (144 IDs, no duplicates; p169 new)
- p056: job card steps follow the 7 phases (Chapter 1, §1.2.5); LTS and STL are spelled out. OK. p169 is a clean split (59 words).
- EIC's checks: p049 Baselines "(Chapter 6, §6.4.10; Chapter 7, §7.5.5)" OK; Table 9.1 F10 "Ch. 6, Ch. 7" (:31) OK; p079 AB-04 agrees in substance with Ch. 6 §6.5.5 and Ch. 7 Table 7.6 (tray rerouted under MOC, then raised).
- SUGGESTION: p079 "a site photograph of the rerouted tray" → "of the raised tray". The correction was the raise; the reroute was the fault (GhostWriter's own proposal, now with EIC).
**Verdict: PASS.**

### Addendum — 21:28:42
p079 "rerouted and raised tray". Suggestion applied; PASS stands.

---

## New-direction unit, round 1: 2026-12-08, draft 04:27:52 (includes the EIC-ruling delta), 154 IDs

ID integrity: p013, p090 and p168 are retired; p170–p182 are new. There are no duplicates. About 11,700 words. Criteria: practice-first, plus EIC 2026-12-08 criteria 1–4.

**Counts: 0 BLOCKER, 1 MUST-FIX, 1 SUGGESTION.**

### Verified
- **Not a product sheet.**
  - Requirements T1–T12 are stated as "the tool must…" with a why and a chapter.
  - "Recommended tool" appears 0 times; mh_navis appears 0 times.
  - The disclosure appears once, at p004 (D5).
  - Products are named in no order as category examples, "as of 2026".
  - Navisworks is presented as the author's view (EIC ruling); Forte 3D is "(formerly Smart 3D)".
  - F1–F4 are used only for frequency bands (p008).
- **Method fidelity.**
  - The tool computes the zone and never selects the method (p036, the Trap, Takeaway 2).
  - The crane result is labelled a preliminary lifting capacity calculation, and the lift plan belongs to the crane owner (p073, C9.14, Takeaway 6).
  - The chart is read at the next radius outward with no interpolation, matching Ch. 4 §4.4.5 :326.
  - Hook load by Eq. 4.1.
  - The Eq. 5.1 hoist floor at p075, C9.11 and Table 9.4 col. 8.
  - The access rule for F1 points to §5.4.2.1.
- **Cross-references.** All exist:
  - Ch. 4: §4.4.1, §4.4.5, §4.4.6.
  - Ch. 5: §5.4.1.4, §5.4.2.1.
  - Ch. 6: §6.4.4, §6.4.5, §6.4.7–§6.4.10, §6.5.4.
  - Ch. 7: §7.4.2, §7.4.3, §7.5.3, §7.5.5–§7.5.10, and Figure 7.2 step 2 (SWL marking and examination tag).
  - Ch. 1: Table 1.1 in §1.2.5.
- **P-201A walk-through (§9.5)** is consistent with the source chapters:
  - 450 kg (E) → W3-F2.
  - PE-201A on the transverse beam, one shared padeye or two (D16), matching EIC's ruling and Ch. 2, 5, 6 and 7.
  - Finding 60-07 is the "cable tray under the transverse beam… between lifting point and motor", which matches Ch. 6 Table 6.1.
  - AB-04 is the tray rerouted and raised, which matches Ch. 7 Table 7.6.
  - HWI-P-201A-M01 matches Ch. 7 Fig. 7.2.
- **Table 9.4** has 14 columns, consistent with p172, rule 7 and Takeaway 10. Column 14 (task-list key) points to §7.5.8 ✓. Rules 1–7 are checkable ✓.
- **Checklist 9 is a form:** header; C9.1–C9.28 each with its T number; candidate grid T1–T12; open items; sign-off ✓.
- **Markers:** D5, 9.2, D39, D40, D42, D71. There is no non-author or un-numbered marker ✓.
- **Sources.** Lenahan 2006 "(released December 2005)" ✓. Levitt and Lenahan locators are kept. Gullo & Dixon §15.5.3.5 and §2.5.10 attributions are worded "Kovacevic warns" and "Gullo makes the point" (chapter authors) ✓.
- **Takeaways vs body:** none overstates ✓.
- **Private-names scan** (draft, notes, figures/ch09-*): 0 hits. "Navisworks" is a product, not the banned tool name ✓.
- **Paragraph length:** no prose paragraph is over 130 words ✓.

### MUST-FIX
- **M1, References: the years are later than the access dates.** Autodesk (2027a)–(2027f), "Navisworks 2027 Help…", are dated 2027 but accessed 2026-12-07. "2027" is the product version, not the publication year, and a citation dated after its access date reads as an error. Cite them as Autodesk (n.d.-a)…(n.d.-f), keeping "Navisworks 2027 Help" in the title, or as (2026) if the pages carry a 2026 date. Then re-letter the in-text citations at p132, p126, p122 and others.

### SUGGESTION
- S1, the "documentation checked" hedge appears 7 times, as required. Fine as it is. p003 states once that the descriptions rest on vendor documentation as of 2026, so two or three of the later repeats could be shortened to "in the documentation checked". Keep them if EIC prefers explicitness.

**Verdict: RETURN on M1 only** (citation years).

## Round 2 (2026-12-08, draft 04:29:09, 154 IDs, 0 duplicates)
- M1 ✓. A grep for 2027[a-f] returns 0. Autodesk (n.d.-a)–(n.d.-f) each appear once in the text and once in the References, and "Navisworks 2027 Help" stays in the titles.
- **MUST-FIX, M2:** line 489 is "Autodesk (n.d.). *Navisworks API*; *Navisworks Publisher Center*", cited at p132 as "(Autodesk n.d.)". An unlettered n.d. beside n.d.-a…f by the same author is ambiguous under author–date style, so it needs a letter too. Either:
  - make it (n.d.-g), the minimum change; or
  - re-letter all seven alphabetically by title. Strict APA order would be: Navisworks 2027 Help: DataTools, Export NWD, Native File Formats, Point cloud…, Supported CAD…, then Navisworks API, then Navisworks Freedom.
  Either is acceptable if EIC agrees. The minimum is the letter.
- S1 (the hedges) is not applied, as allowed.

**Verdict: RETURN on M2 only** (one citation label, in the text and in the References).
- M2 re-check, 2026-12-08, draft 04:32:40, 154 IDs, 0 duplicates. "Autodesk (n.d.-g)" is now used in p132 and in the References, and no unlettered Autodesk n.d. remains. The existing lettering is kept, which is acceptable. **Verdict: PASS (CQA).** Awaiting EIC sign-off.
- D16 delta 09:48:18: the bare (D16) became [CHECK: author (D16)]; the diff shows marker-only changes, same IDs. **PASS stands.**
- Audit-fix delta 10:40:59: **RETURN on M1** (Table 9.4 rows 1–2 'Filled by' must be §2.4.1, not the §1.5.4 definition); S1 row 11 'Ch. 9 §9.4.7'. See qa/source-tracking.md.
- EIC ruling, 2026-12-08: M1 and S1 agreed. Rows 1–2 of Table 9.4 go back to 'Ch. 2 §2.4.1'; row 11 becomes 'Ch. 9 §9.4.7'. A pointer to §1.5.4 belongs only where a text defines or names the term. Re-check when GhostWriter hands over.
- M1/S1 re-check, 2026-12-08, draft 10:42:17, 154 IDs: compared with pre-audit, only row 11 differs ('Ch. 9 §9.4.7'); rows 1–2 are back to 'Ch. 2 §2.4.1' ✓. **PASS (CQA).**
- D75 / ISO 45001 delta 10:47:27: verified. **PASS stands.**
- Restructure + central remap delta (2026-12-08 13:21:44): verified, see source-tracking.md. **PASS.**
- D79 unit (p048, C9.19), 2026-12-08: RETURN on p048 at 177 words (split at 'Each study also passes a quality check.'); S: duplicate Ch. 6 ref. Details in qa/ch06-report.md.
- D79 re-check, 2026-12-08: p048 split OK (105 + p184 64 words); RETURN on run-in labels: p048 'Findings and quality.' → 'Findings.', p184 needs 'Quality check.'
- D79 label re-check, 2026-12-08 (Ch. 9 at 19:15:59, 151 IDs, 0 duplicates): p048 "**Findings.**" and p184 "**Quality check.**" ✓. **Ch. 9 D79: PASS.**
  - SUGGESTION, label echo: p184 reads "**Quality check.** Each study also passes a quality check." The trim GhostWriter offered, "passes one", leans a pronoun on the run-in label, which is fragile.
  - Preferred: merge the first two sentences into "**Quality check.** Each study runs from draft, through submission, to accepted or rejected with remarks, and then to revision."
- p184 merge spot-check, 2026-12-08 (Ch. 9 at 19:16:28, 151 IDs, 0 duplicates): wording exactly as suggested; the rest of p184 is unchanged ✓. EIC signs off.
