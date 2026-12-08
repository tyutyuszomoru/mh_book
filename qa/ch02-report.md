# QA report: Ch. 2 The lifting matrix

**Worker:** CQA · **For:** EIC (triage), then GhostWriter

---

## 2026-12-07: GhostWriter unit, `plan.md` (section plan), p001–p077

> **Status: withdrawn by GhostWriter before triage.** The author overrode the plan step ("no plans, full chapter drafts"). The plan-structure findings (M12, M13) lapse.
>
> The **source and terminology findings carry over** and will be checked against the coming `draft.md`:
> - X1, M1–M11;
> - S1–S3 and S8.

**Scope:** `chapters/ch02-lifting-matrix/plan.md`, whole file, about 4,000 words.
**Checked against:**
- the brief, and the author decisions (notes.md:36–43; MEMORY decision log :160–179);
- every register ID in `citations/*.jsonl`, followed to the source text in `references/`;
- research.md items and their tags;
- VOICE.md, the Never list, MEMORY Terminology and open questions, the chapter-scope map (B1–B18);
- `tools/stylecheck.py`.

**Locators:** paragraph IDs plus `plan.md` line numbers.
**Classes:**
- **BLOCKER**: a rule break, an unsourced claim or a wrong fact.
- **MUST-FIX**: style, terminology or consistency.
- **SUGGESTION**: my view only.

Under EIC's ruling, passive or detached prose counts as a SUGGESTION until the author decides M11 (Ch. 1).

**Counts:** BLOCKER 1 · MUST-FIX 13 · SUGGESTION 8.

**Clean:**
- **Never list:** there is no "lifting plan", no dead legs, and the study is not presented as a one-off (p061). The mh_navis 10 t line is flagged as client-typical with [ASK] (p045), and the client row is kept out of Table 2.2 (p029).
- **Template order:** 0 → 2.1 … 2.9, starting from the output.
- **Takeaways spec** (p073) matches VOICE:33–36.
- **Brief:** every brief item, trap and checklist point is covered.
- **Stylecheck:** only the two false positives GhostWriter reported (:17, :229).
- **Length:** about 7,000 words, about 20 pages, the top of the 15–20 target.
- **Author's bands and classes:** p026, p032 and p042 match notes.md:40–42 and MEMORY:160–179, except for M9.

### Source checks (passed)

| Plan | Source | Result |
|------|--------|--------|
| p016 LOLER 6/12 months | research.md:38 [V] | ✓ |
| p016 Sutton, cranes and high wear | SU17-11-011 | ✓ |
| p018 Barker table, no frequency | BA17-03-038 | ✓ |
| p018, p036 Sutton valve criticality; critical valves need permanent access | SU17-16-018, -020; Sutton ch16:248 | ✓ (see S3 for the hedge) |
| p023 people misjudge compact vs bulky weight | DH99-07-019 | ✓ (see M2) |
| p028 ABS 11 kg above 1525 mm, 20 kg bulky, 40 kg | research.md:25–30, :82 [V, medium] | ✓ |
| p028 Dhillon 25 lb within normal reach; handling factor 1/3 | DH99-05-035; DH99-04-019 | ✓ (see M2) |
| p030 Table 6.2 about 65 kg → about 18 kg at 1.5 m | DH99-06-009 (143 lb at 1 ft; 40 lb at 5 ft) | ✓ in numbers (see M3) |
| p030 ABS twist and headroom | research.md:31 [S], marked [CHECK] | ✓ |
| p030 NIOSH via Sutton | SU17-15-012 | ✓ |
| p034 hard-time maintenance | DH99-09-031 | ✓ |
| p036 S-002 (2004) permanent access where frequent or critical | McLeod ch21:400; research.md:72 [V] | ✓ in content (see M6 for the ID) |
| p036 Gullo, most frequent → most rapid access | GD21-10-044 | ✓ |
| p038 scales vary by organisation | DH99-04-028 | ✓ |
| p044 HSG221, permanent above portable | research.md:39 [V] (para 249) | ✓ |
| p049 Delphi via Dhillon; p050 Kahneman/Klein; Cox 2008 | DH99-09-029; MC15-13-001; MC15-12-006 | ✓ (Delphi and Cox marked [CHECK]) |

### BLOCKER

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| X1 | p028 (:83) | "…a hoist trestle up to 900 kg, which **in his usage means without a fixed device, not one person lifting**." Barker does not define "hoist trestle" or say what "manual or hoist trestle" means. The table gives only item, activity and device (Barker ch03:647–669), and no register item interprets it. This is Claude's interpretation, written as a statement about the source. | CLAUDE.md "Never invent technical claims"; scope map H5 (attribution) |

### MUST-FIX

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| M1 | p028 (:83) | **Wrong register ID, and Barker's values are over-generalised.** The 900 kg hoist trestle is in **BA17-03-040** (horizontal exchanger covers) and **BA17-03-041** (open-installation pump/compressor motors), not in BA17-03-042. "Treats items up to 135 kg as 'manual or hoist trestle'" applies only to Barker's "small components, 300 lb (135 kg) and less" (filters are "manual or hoist trestle" with no weight). Barker does not set a general 135 kg / 900 kg band. | Faithful citation (CLAUDE.md "Source texts") |
| M2 | p023, p028, p049 | **Secondary sources are given as Dhillon's own.** Several Dhillon items are secondary in the register:<br>• DH99-05-035 (25 lb) is from AMCP 706-134, 1972, a military source;<br>• DH99-04-019 (handling factor) is from Arsenault & Roberts 1980 / Chipchak 1971, electronics context;<br>• DH99-07-019 comes from Gloss & Wardle 1984 et al.;<br>• DH99-06-009 (p030) is from Altman 1956.<br>Each should be attributed as "X, cited in Dhillon 1999". | Attribution (Ch. 1 M2 precedent, confirmed by EIC; MEMORY:145) |
| M3 | p030 (:89) | The Table 6.2 figures go in without the register's caveat. They are the **maximum** capacity of **19 young males (1956)**, imperial units, and **not a safe limit**. "About 65 kg near the floor" is the value at 1 ft (0.3 m). As written, the paragraph reads as a manual handling limit falling with height. | DH99-06-009 caveat; MEMORY:121 (Dhillon's 1999 values are not design values) |
| M4 | p030, p048, p050 | **Claude's proposals and claims are not labelled.** GhostWriter's self-check (2) lists four labelled proposals; these three are not labelled:<br>• p030 (:89): "a 20 kg part at shoulder height … **moves up a band**". This is a rule with a threshold. The following [ASK] asks *whether* a correction is applied but does not mark this example as Claude's.<br>• p048 (:148): the **1–5 anchored scale, weights and weighted total** as the structure of Table 2.5. The author set the three criteria, and "with weights" is in MEMORY:179, but the 1–5 scale and the weighted total are Claude's.<br>• p050 (:154): "Experienced riggers and maintenance crews **meet those conditions** for handling". This applies Kahneman and Klein to handling without a source. It is Claude's link. | CLAUDE.md "Never invent technical claims"; VOICE:93 |
| M5 | p050 (:154) | "Scores support relative comparison of options, not absolute truth (MC15-19-013)". McLeod says this about **human reliability analysis** in competent hands, not about scores in general. Say "McLeod makes the point for human reliability analysis" or drop the citation. | Faithful paraphrase |
| M6 | p036 (:107) | The claim "permanent access where access is frequent or critical" rests on S-002's **second** sentence. Register MC15-21-079 holds only the first ("shall be evaluated with respect to frequency and criticality"). The content is right (McLeod ch21:400, research.md:72 [V]), but the cited ID does not carry it. Cite the full McLeod quote; RES could extend the register item. | Citation must support the claim |
| M7 | p054 (:166) | "BA17-03, platform table" is not a register ID. The item is **BA17-03-043**. | Register IDs (plan p003) |
| M8 | p075 (:229) | The References list leaves out sources the brief lists or the plan uses: **EEMUA 101** (brief:55), **NORSOK Z-008** (brief:55; used in p040) and **EN 1005-2** (p028). | Brief:55; plan p003 |
| M9 | p032 (:95), p035 (:104), p071 (:217) | The author's fourth frequency band is recorded as "**shutdown cycles**" in the MEMORY decision log (:176) but as "turnaround cycles" in notes.md:41 and the plan. Shutdown vs turnaround is open question 14, so the plan should not settle it by choosing a word. Use the author's word as MEMORY records it, or flag it. | MEMORY decision log; MEMORY Open question 14 |
| M10 | p022 (:65) and throughout | **New unit term "removable part".** It replaces "item", which is the book's term in Ch. 1, the brief and MEMORY Terminology ("Lifting matrix: Weight × removal frequency"; ch02 brief:9 "each item"). The argument for it is sound (motor vs casing), but the term needs a definition once and a "Proposed" entry in MEMORY. Otherwise "item" and "part" will drift between chapters. | VOICE:55, :64; CLAUDE.md (workers propose terminology via "Proposed") |
| M11 | p015 (:44), p050 (:154) | "the crew", "maintenance crews" vs "maintenance operatives" (MEMORY:14). This is the same drift as Ch. 1 M8, which EIC confirmed. | VOICE:64 |
| M12 | p026, p028, p030, p034, p038, p039, p047, p049, p050, p053, p054 | **Planned paragraphs over 130 words.** The plan says "each line is one paragraph" (p002), but these lines are budgeted at 150–220 words: p049 220; p026, p028, p047 200; p039, p050, p053 180; p030, p034, p038, p054 150. Split them or trim the budgets. | VOICE:74 (80–130 words) |
| M13 | :56 vs :62–181; :41 vs :44–53 | **Word budgets do not add up.** The 2.4 sub-section headings total 4,450 words; the 2.4 heading says 3,900; the line budgets total 3,850. The 2.3 lines total 500 against a heading of 450. The line budgets for the whole chapter total about 6,300 words, plus 5 tables and 3 figures, which fits the ~7,000 claimed, but the headings should agree with the lines. | Plan consistency |

### SUGGESTION

- **S1.** p038 "zone, not product" is labelled as Claude's proposal, but research.md:63 shows the author already uses a **zone** from weight × frequency (for example "H3") in mh_navis. Pointing to that would help the author decide. If the zone is accepted, MEMORY Terminology "Lifting matrix … → score" (MEMORY:43) needs a Proposed change from "score" to "zone".
- **S2.** p017's "300 kg pump removed every year vs 300 kg valve removed once" repeats Ch. 1 p012 ("a valve removed once … a pump removed every year"), which VOICE:91 says to state only once. The 300 kg is an illustrative value and should be marked as such.
- **S3.** p036: Sutton's text reads "can also be **treated as being**" (ch16:250, an editing gap where "critical" is implied; SU17-16-020 caveat). Keeping "can be treated as critical" would carry the hedge.
- **S4.** Overlaps:
  - E2 "monorail to a **transfer point**, then crane" (p043) moves into Ch. 3's ground (routes and transfer points, scope map B7).
  - "Lift over live plant" appears as a risk criterion (p047), as a site constraint (p054) and in the Ch. 3 and Ch. 4 handling-safety [ASK] lists (briefs report O5).
  
  One owner for each, with cross-references, is worth agreeing.
- **S5.** p044: add the HSG221 locator (para 249, research.md:39).
- **S6.** p054 "laydown area": open question 13 (zone vs area) is still open; follow its outcome.
- **S7.** For drafting: define RCM, SWL, CMMS, CAPEX, OPEX, LOLER and ABS at first use (house-style SKILL:29, :75; Ch. 1 M6).
- **S8.** p023: using DH99-07-019 (a list of injury behaviours) to justify recording the weight in the matrix is Claude's link and should be labelled as such.

### Note for EIC

The author's Ch. 2 decisions were given in GhostWriter's session. They are recorded by GhostWriter in notes.md:36–43 and merged by EIC into the MEMORY decision log, and none of them appear in review/review.json. I treated the MEMORY entry as the source. M9 is the only difference I found between the two records.

---

## 2026-12-07: GhostWriter unit, `draft.md` (first full draft), p001–p112

**Scope:** `chapters/ch02-lifting-matrix/draft.md`, all sections.
**Checked against:**
- the brief, and the MEMORY author decisions for Ch. 2 (MEMORY:160–179, plus the frequency-band input of 2026-12-07);
- MEMORY Terminology (laydown zone :46; shutdown, Q14) and "Proposed" (removable part, :108);
- VOICE.md and the Never list;
- every citation, followed through its register ID (notes.md "Register IDs") to the source text in `references/`;
- research.md tags, and `tools/stylecheck.py`.

**Convention applied:** under MEMORY:117, Claude's proposals may stand unmarked in the text if they are listed in notes.md "Open items". GhostWriter's list is thorough, and listed proposals are **not** counted as findings, except in two cases:
- the text puts them in the author's first person ("I", "my"), which presents them as his;
- the listed item is itself wrong.

Passive or detached prose is a SUGGESTION, per EIC's ruling.

**Plan findings carried over:** all ten are applied.
- Barker values and IDs corrected.
- Dhillon secondaries attributed.
- Table 6.2 caveat added.
- Human reliability analysis wording fixed.
- Both S-002 sentences cited (MC15-21-079, -061).
- BA17-03-043 used.
- Proposals listed.
- "Shutdown" used throughout.
- "Removable part" is in MEMORY "Proposed" (:108).
- Z-008 and EN 1005-2 are in References. EEMUA 101 and R-002 Annex B are explained in the notes as unread.

**Never list:** clean. There is no "lifting plan" (p055 and p097 use "preliminary lifting capacity calculation"), no dead legs, and the study is not presented as a one-off (p088). The mh_navis 10 t value is removed (p061), and there is no client material.
**Terminology:** "laydown zone" is used (p031, p081), as settled at MEMORY:46. "Shutdown" is the term, with "turnaround" given once as a synonym (p045) ✓.

**Counts:** BLOCKER 6 · MUST-FIX 17 · SUGGESTION 8.

### Per-section verdicts

| Section | Verdict | Findings |
|---------|---------|----------|
| Opening (p002–p003) | PASS | S1 |
| 2.1 Where we end up (p004–p011) | RETURN | M1 |
| 2.2 The rule (p012–p013) | PASS | The rewording is listed for the author. |
| 2.3 Why bother (p014–p025) | RETURN | B1, B2, M2, M16 |
| 2.4.1 Step 1 (p028–p032) | PASS | M16 (length only) |
| 2.4.2 Step 2 (p033–p043) | RETURN | B3, M3, M4, M16 |
| 2.4.3 Step 3 (p044–p050) | RETURN | M1, M5 |
| 2.4.4 Step 4 (p051–p056) | RETURN | B4, M6 |
| 2.4.5 Step 5 (p057–p062) | PASS | M15 (HSE) |
| 2.4.6 Step 6 (p063–p074) | RETURN | M7, M8, S2, S3 |
| 2.4.7 Step 7 (p075–p081) | RETURN | M9, S6 |
| 2.4.8 Step 8 (p082–p085) | RETURN | M10 |
| 2.4.9 Keeping it alive (p086–p088) | RETURN | M11, S4 |
| 2.5 On site (p089–p101) | RETURN | B5, M12 |
| 2.6 Traps (p102–p103) | PASS with fix | M13 |
| 2.7 Back to the drawing board (p104–p106) | PASS | none |
| 2.8 Checklist (p107–p108) | PASS | none (the criticality line depends on the author confirming the modifier) |
| 2.9 Takeaways (p109–p110) | RETURN | M14 |
| References (p111–p112) | RETURN | B6, M15 |
| Whole chapter | n/a | M16 (paragraph lengths), M17 (chapter length), S5, S7, S8 |

### Source checks (passed)

| Draft | Source | Result |
|-------|--------|--------|
| p019 LOLER 12/6 months | research.md:38 [V] | ✓ (the regulation 9 [CHECK] is listed) |
| p019 Sutton, crane wear | SU17-11-011 | ✓ |
| p023 Barker device list (vessel davits, 900 kg trestle for covers, trolley beams for housed pumps, mobile crane for bundles and catalyst) | Barker ch03:647–669 | ✓ |
| p024 Sutton critical valves; footnote [^2] hedge | SU17-16-018/-019/-020; Sutton ch16:248–250 | ✓ |
| p024 S-002 (2004) both sentences | MC15-21-079, -061; McLeod ch21:400 | ✓ |
| p024 Gullo §10.3.3 quote | GD21-10-044 | ✓ verbatim |
| p030 compact vs bulky weight, "reproduced by Dhillon" | DH99-07-019 | ✓ |
| Table 2.2 (p040): ABS, Dhillon ×2, Barker, Sutton, S-002 | research.md:25–30 [V, medium]; DH99-05-035, -04-019; BA17-03-040/-041/-042; SU17-16-020 | ✓ |
| p043 Table 6.2, with caveat | DH99-06-009 | ✓ (143 lb at 1 ft is about 65 kg; 40 lb at 5 ft is about 18 kg) |
| p049 hard-time quote | DH99-09-031 | ✓ verbatim |
| p052 "scales and categories … may, of course, vary" | DH99-04-028 | ✓ verbatim |
| p062 HSG221 para 249 | research.md:39 [V] | ✓ content (see B6 for the title) |
| p073 handling factor 1/3, electronics | DH99-04-019 | ✓ |
| p074 cognitive biases (Ch. 3); Kahneman and Klein (Ch. 13); human reliability analysis relative judgements (Ch. 19) | MC15-03-029; MC15-13-001; MC15-19-013 | ✓ |
| p081 platform or grade access, no fixed ladder | BA17-03-043 | ✓ |
| Table 2.6 weighted totals | 0.5/0.3/0.2 × scores | ✓ arithmetic correct (1.8 / 2.2 / 2.5 / 2.8 / 3.8) |

### BLOCKER

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| B1 | p021 (:78) | "A device that is used once in 20 years may be examined **forty** times for every lift." The draft's own p019 gives **12 months** for lifting equipment. Monorails, davits and padeyes are lifting equipment; 6 months applies to accessories and people-lifting equipment. So it is **20** examinations, not 40. The notes item ("2 examinations/year × 20 years") repeats the error. "Forty" also breaks the numeral rule (stylecheck :78). | Wrong fact |
| B2 | p023 (:84) | "…and **Barker presents its values as typical practice**." Barker says nothing of the kind about this table (ch03:647–669; no "typical" anywhere near it). "Typical, not a rule" is RES's register caveat (BA17-03-038), not Barker's words. | Unsourced claim about a source (scope map H5) |
| B3 | p034 (:117), p041 (:152) | **Claude's content written in the author's first person.** Under "My bands", the device list for 40 kg–1.5 t ("chain hoists on fixed points, beam clamps, portable davits, A-frames, floor cranes and light monorails") and "The weight bands I use are set by what can lift the part, not by round numbers" are not the author's words (MEMORY:163–170). In p041, "**My own** 25 kg one-person band is higher **because** it applies to a part handled at a comfortable height" invents the author's reasoning. Both are listed as proposals in notes.md, but the first person presents them as his. | CLAUDE.md "Never invent technical claims … and present them as his" |
| B4 | p052 (:190) | "…and Figure 2.1 is **the grid I start from**." Every cell of Figure 2.1 is Claude's (notes.md: "every cell assignment … Claude's"; the plan asked the author to fill them). The sentence makes Claude's grid the author's own. | Same rule as B3 |
| B5 | p099 (:359) | **The technical reasoning is wrong.** "A beam above the 12 in line would be **too high for the hoist to bring the motor down**." A higher beam gives *more* height under it, not less. The real obstruction is that the line crosses the travel path, at 3.0 m, between the motor and the rack edge, so a load hanging from a beam above it cannot pass. The 3.4 m "under the beam" stack-up is not compared with anything that makes the conclusion follow. The site-overrules case is the brief's closing example, so it must be technically sound; this needs a correct statement or the author's case. | Wrong fact |
| B6 | p112 (:434) | **The HSG221 title is wrong.** The draft gives "*A guide to the integrity, workplace environment and occupational health offshore*". REFERENCES.md:57 gives HSG221 as "*Technical guidance on the safe use of lifting equipment offshore*", 2nd ed., 2007, and that is the document whose para 249 the text cites. The notes have "title wording CHECK", but this is a different title, not a wording question. | Wrong fact; REFERENCES.md |

### MUST-FIX

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| M1 | p006, p036, p047 | **Band boundaries overlap.** "F2 every 1–2 years" and "F3 every 2–5 years" both contain 2 years. "W2 25–40 kg" and "W3 40 kg–1.5 t" both contain 40 kg; likewise 1.5, 3.5 and 5 t. A part of exactly 2 years or 40 kg has two zones. State "up to / above" once (the author said "under 25 kg", "above 40 kg", MEMORY:163–170). | Consistency; checklist must be usable as-is (CLAUDE.md) |
| M2 | p023 (:84) | "Barker's table …, **the most complete published example**" is an unsourced ranking of the literature. It is not in the open-items list. | VOICE:93 |
| M3 | p041 (:152) | "The agreement suggests a common origin in US military human-engineering criteria, **which has not been verified**." This is a `[CHECK]` written into the clean draft. Remove it until it is verified (it is listed: MIL-STD-1472 [CHECK]). | MEMORY:117 (clean drafts; [CHECK] goes to notes) |
| M4 | p042 (:155) | Sutton "calls it dated **but still the reference**". Sutton writes "A dated document … provides guidance as to the stress put on the human body" (ch15:397). "Still the reference" is added. | Faithful paraphrase |
| M5 | p045 (:164) vs p047 (:174) | The text gives the author's third band as "**every 5 years**"; Table 2.3 gives "**Every 2–5 years**". Both are in the same section. The table is Claude's listed proposal, but the text and the table must agree. Show the author's band and mark the proposal in notes only. | Consistency; MEMORY:174 |
| M6 | p053 (:193) | Two problems:<br>• "McLeod describes the same two-axis notation … where '2B' names a consequence category and a likelihood category **rather than a product**". McLeod defines '2B' (MC15-12-005) but does not contrast it with a product; that contrast is Claude's.<br>• The same paragraph opens with "as a risk matrix multiplies likelihood by consequence" and then cites risk matrices as the two-axis example, so it contradicts itself.<br>Also, MC15-12-005 is tertiary (McLeod citing Cox 2008). | Faithful paraphrase; internal consistency |
| M7 | p067 vs p070 | **Table 2.6 does not follow Table 2.5's anchors.** C1 (fixed lifting point and chain hoist) scores **cost 3**. Anchor 3 is "portable device shared between areas and examined in the store", and anchor 5 is "dedicated device … examined for the life of the plant". A padeye is a dedicated, permanently examined device, so by the anchors it is 4–5, not 3. Raised to 5, C1 totals 2.6 and falls below B3 (2.5), which changes the ranking that §2.5.3 relies on. | Internal consistency of the worked method |
| M8 | p072 (:274) | "Dhillon mentions Delphi as a technique for generating subjective data **where field data are lacking**." DH99-09-006: Dhillon (citing Dhillon & Singh 1981) lists *subjectively based operator-error data banks*, "generated by techniques such as DELPHI", for fault-tree failure data. "Where field data are lacking" is added, and the context (operator-error data) and the secondary source are dropped. | Faithful paraphrase; attribution |
| M9 | p080 (:302) | "Figure 2.3 … *(to be drawn: …)*" is a placeholder in the clean draft. Ch. 1 removed its Figure 1.2 placeholder for this reason. Keep the caption and move the drawing note to notes.md (it is already listed there). | MEMORY:117 |
| M10 | p083 (:311) | "**This is the brief's third dimension at work**": the chapter brief, an internal working file, is named in book text. Say "the third dimension" (it is defined in p076). | Book text must not refer to project files |
| M11 | p088 (:326) | "…each line becomes the basis of **the handling work instruction for that part** (Chapter 7)." Handling work instructions are written for **main or critical items** only (MEMORY Terminology "Handling work instruction: Per main/critical item"; ch07 brief:41, and :85 "which items get an instruction" is open). Every matrix line does not get one. | MEMORY Terminology; Ch. 7 brief |
| M12 | p097 (:353) | "a pull space … **equal to the bundle length plus the length of the extractor**" states a sizing rule. It is not listed as Claude's (the notes list only the values), and it has no source. Stewart & Lewis (SL12) may cover extractor pull space; cite it, or list the rule for the author. | VOICE:93 |
| M13 | p103 (:373) | Trap: "The pump is rated as one **1.8 t** lift when the frequent removal is the 450 kg motor." 1.8 t appears nowhere in the Ch. 2 example (motor 450 kg + rotor 700 kg; set weight not given). It comes from the Ch. 1 skid example, where the motor is 0.6 t. Use this chapter's numbers. | Consistency |
| M14 | p110 (:421, :424) | Two takeaways use terms they do not define: "shutdown handling procedure" (:421) and "Mechanical Handling Philosophy" (:424). This is the same issue as Ch. 1 M5, which EIC confirmed. | VOICE:34 |
| M15 | p112 (:431–438); p040, p062 | The References list is not in alphabetical order (American Bureau of Shipping is last). The abbreviations **HSE** (p062 "HSE guidance HSG221") and **ABS** (p041) are never spelled out in the text. | house-style SKILL:29, :75; reference list order |
| M16 | 23 paragraphs | **Paragraphs over 130 words:**<br>• p081 187; p043 165; p064 160; p024 157;<br>• p050, p058 152; p084 151; p041 149;<br>• p074 145; p099 145; p034 144; p029 143; p097 143; p105 143;<br>• p016 139; p053 139; p093 136;<br>• p056, p071, p072 133; p054, p088 132; p030 131.<br>This is 23 of 48 prose paragraphs. | VOICE:74 (80–130) |
| M17 | Whole chapter | **Length:** 10,036 words (raw, about 7,400 of them prose), about **28.7 A5 pages**, against the brief's **15–20** (ch02 brief:4) and GhostWriter's own plan of about 7,000 words. That is about 9 pages (≈45%) over the top of the target. The budget is a guide (CLAUDE.md:59), so this is for EIC and the author to accept or trim. Fixing M16 alone will not shorten it. | Brief:4; CLAUDE.md:59 |

### SUGGESTION

- **S1.** The opening's "300 kg motor every year vs valve once in the life of the plant" repeats Ch. 1 p012, and VOICE:91 says to state things once. It is listed as a proposal. A cross-reference to Ch. 1, or a different pair, would avoid the repetition.
- **S2.** p071 argues that the ranking is made per zone because **cost per lift** differs, but Table 2.5 scores **lifetime cost** with no per-lift element. Either add per-use cost to the cost anchor, or explain how frequency enters the cost score.
- **S3.** p068 "Risk carries the largest weight, **because handling safety is the first purpose of the study**" states a purpose of the MH study that is not in MEMORY. The weights are listed as a proposal; this rationale should be listed with them.
- **S4.** p088 assigns matrix coverage to the 30, 60 and 90% reviews. The Ch. 6 brief:55 leaves "what must exist at each stage" open for the author, so this pre-empts it. It is listed, but Ch. 6 should own it, and the text here should point to Ch. 6.
- **S5.** Voice: 0 "you" and 2 "we" in the whole chapter. The prose is detached and passive, as in Ch. 1 (M11, with the author).
- **S6.** p081 describes what each device needs (beam rating, davit base moment, monorail line). The brief:29 says "Do not describe devices here beyond what the ranking needs". It is borderline, and a pointer to Ch. 5 would keep the scope.
- **S7.** EEMUA 101 and NORSOK R-002 Annex B (brief:55) are not cited, and are explained in the notes as unread. Agreed as long as they are read before editorial status.
- **S8.** For EIC (Ch. 1, not this unit): Ch. 1 still uses "laydown area" 5 times (Figure 1.1 Rule 3, p056, p090, Checklist). Since MEMORY:46 settled "laydown zone, never laydown area", Ch. 1 is now the outlier. This could go to the Ch. 1 pickup.

---

## 2026-12-07: GhostWriter unit, `draft.md` revision 1 (p001–p113), re-check

**Scope:** the revised draft (10,290 words), checked against my findings above and EIC's key items (as listed in her message).
**Result:** EIC's round-1 items are applied. **11 of my 31 findings are still open.** The revision applied EIC's list but not all of this report.

**Counts (open):** BLOCKER 2 · MUST-FIX 12 (2 of them new, from the revision) · SUGGESTION unchanged.

### Fixed (verified in the text)

| Finding | How it was fixed |
|---------|------------------|
| B1 | p021 now has "examined every 12 months and used once in 20 years is examined 20 times". |
| B3 | p034 keeps only the author's bands in the first person. p041 is now impersonal. The new p113 is impersonal and listed as a proposal. |
| B4 | p052 now says "Figure 2.1 is an illustration of one". |
| B6 | The HSG221 title is corrected (but see N2). |
| M2 | "Most complete published example" removed. |
| M3 | The unverified "common origin" sentence removed. |
| M4 | Sutton now "calls it a dated document". |
| M8 | Delphi wording is now accurate ("names Delphi as a technique for generating subjective data"). The secondary source (Dhillon & Singh 1981) is still not named; that is now a SUGGESTION. |
| M12 | The pull-space sizing rule removed. |
| M15 (part) | References now alphabetical. |
| EIC items | Grid, Table 2.5 and Table 2.6 captioned "illustrative"; criticality modifier worded "a project may"; "permanent or portable" neutral. |

### Still open

| ID | Where | Status |
|----|-------|--------|
| **B2** BLOCKER | p023 (:84); Table 2.2 (:150) | "Barker presents its values as typical practice" is unchanged, and Table 2.2 repeats it ("Layout designer's typical practice"). Barker does not say this (ch03:647–669); "typical, not a rule" is RES's register caveat. Fix: "The values are one author's practice and are cited here as such", or drop the claim. |
| **B5** BLOCKER | p099 (:362) | Unchanged. "A beam above the 12 in line would be too high for the hoist to bring the motor down" does not follow: a higher beam gives more height. The obstruction is the line across the travel path. This is the brief's closing example and must be technically sound. |
| M1 + **N1** (new) | p006 (:17), p047 (:177), p036 (:126–133) | The weight bands still overlap at 25 kg, 40 kg, 1.5, 3.5 and 5 t ("25–40" / "40 kg–1.5 t"). The revision also **opened a gap in frequency**: F2 is "every 1–2 years" and F3 is "every 5 years", so a part removed every 3 or 4 years has no band, and Figure 2.1 can no longer place it. Use "up to / above" boundaries, and cover 2–5 years until the author decides. |
| M5 → **N1b** (new) | p047 (:177) | Table 2.3 now reads "Every 5 years **(provisional: 2–5 years)**". This is an open-item marker in the clean draft (MEMORY:117); it belongs in notes.md. |
| M6 | p053 (:196) | Unchanged. "rather than a product" is still added to McLeod, and the paragraph still opens with "as a risk matrix multiplies likelihood by consequence", which contradicts its own McLeod example. |
| M7 | Table 2.6 (:268) vs Table 2.5 | Unchanged. C1 (padeye, a dedicated device examined for life) scores cost 3, which is the "portable, examined in the store" anchor. By the anchors it is 5, which gives 2.6, below B3 at 2.5, and the §2.5.3 ranking changes. "Illustrative" does not fix a table that contradicts its own anchors. |
| M9 | p080 (:305) | Unchanged. "*(to be drawn: …)*" is still a placeholder in the clean draft. |
| M10 | p083 (:314) | Unchanged. "This is **the brief's** third dimension at work" names an internal working file in book text. |
| M11 | p088 (:329) | Unchanged. "each line becomes the basis of the handling work instruction for that part" contradicts MEMORY Terminology (instructions are for main or critical items only) and ch07 brief:41. |
| M13 | p103 (:376) | Unchanged. The "1.8 t" pump lift is not a figure from this chapter's example. |
| M14 | p110 (:424, :427) | Unchanged. "shutdown handling procedure" and "Mechanical Handling Philosophy" are used in the takeaways without definition (VOICE:34). |
| M15 (rest) | p040 (:147), p041 (:155), p062 (:237) | "ABS" and "HSE" are still never spelled out in the text. |
| ~~N2~~ | p112 (:438) | **Overruled (EIC):** the HSG221 ISBN is in ch05 research.md:15 [V]. My search missed it because I looked only in the Ch. 2 folder. |
| M16 | 21 paragraphs | Still over 130 words: p081 174; p064 160; p043 159; p024 157; p058 152; p084 151; p050 147; p074, p099 145; p029, p105 143; p016, p053, p056 139; p097 138; p093 136; p071 133; p054, p088 132; p030, p041 131. |
| M17 | Whole chapter | **Withdrawn (EIC):** the brief target is now 28–32 pages (brief:4, MEMORY status table). At 10,290 words, about 29 pages, the chapter is within it. |

### Per-section verdicts, revision 1

| Section | Verdict | Open |
|---------|---------|------|
| Opening | PASS | none |
| 2.1 | RETURN | M1, N1 |
| 2.2 | PASS | none |
| 2.3 | RETURN | **B2** |
| 2.4.1 | PASS | none |
| 2.4.2 | PASS | (B2 in Table 2.2, counted under 2.3) |
| 2.4.3 | RETURN | N1, N1b |
| 2.4.4 | RETURN | M6 |
| 2.4.5 | PASS with fix | M15 (HSE) |
| 2.4.6 | RETURN | M7 |
| 2.4.7 | RETURN | M9 |
| 2.4.8 | RETURN | M10 |
| 2.4.9 | RETURN | M11 |
| 2.5 | RETURN | **B5** |
| 2.6 | RETURN | M13 |
| 2.7 | PASS | none |
| 2.8 | PASS | none |
| 2.9 | RETURN | M14 |
| References | PASS with fix | N2 |
| Whole chapter | n/a | M16 |

**CQA does not pass Ch. 2 at revision 1.** Most fixes are one line each; B5 needs a correct statement of the site-overrules case.

---

## 2026-12-07: GhostWriter unit, `draft.md` revision 2 (modified 19:49:01), re-check

**Scope:** the full draft (10,508 words, about 30 pages; target 28–32 ✓), checked against every open item: B2, B5, M1/N1, N1b, M6, M7, M9, M10, M11, M13, M14, M15 and M16.
**Mechanical checks:** stylecheck shows only the two known false positives (:279, :509). No duplicate paragraph IDs. **0 paragraphs over 130 words** (M16 ✓).

### Closed (verified in the text)

| Finding | Now |
|---------|-----|
| B2 | p023 "The table is a useful starting point"; Table 2.2 "practice table … no basis given". The "typical practice" claim is gone. |
| B5 | p099 and the following paragraph: the line "crosses the monorail's travel path"; "a beam above the line would carry the hoist chain and the motor into the line". The reasoning is now sound. |
| M1 / N1 | Bands are contiguous: "above 25 kg to 40 kg" etc.; F1 under 1 year, F2 from 1 up to 2 years, F3 over 2 up to 5 years, with the boundary rule in p121. The author's own words stay in p045. |
| N1b | "(provisional …)" removed from Table 2.3. |
| M7 | Table 2.6: C1 cost 5, total 2.6, rank 3 (arithmetic ✓). Figure 2.2, p011 and §2.5 now consistently select B3 for the motor and rotor. |
| M9 | Figure 2.3 has its caption only. |
| M10 | "This is the third dimension at work". |
| M11 | "the lines for main or critical items become the basis of their handling work instructions". |
| M13 | "The pump set is rated as one lift when the frequent removal is the motor alone". |
| M14 | Both takeaway terms are now defined in the bullet. |
| M15 | "American Bureau of Shipping (ABS)" in Table 2.2; "Health and Safety Executive (HSE)" in p062. |
| M16 | All prose paragraphs are 130 words or fewer. |

### Residual

| ID | Where | Class | Finding |
|----|-------|-------|---------|
| M6r | p053 (:226) | MUST-FIX (one phrase) | "rather than a product" is gone ✓, but the paragraph still says "**as a risk matrix multiplies likelihood by consequence**", and p123 then cites McLeod's risk matrices as the *two-axis* example. McLeod (MC15-12-005) describes matrices as two category axes, not a product. Fix: "as some risk scoring methods do", or drop "as a risk matrix multiplies …". |
| N3 | p047 / p121 (:202–:206) | Question for the author (via EIC); not a GhostWriter fix | **Coverage above 5 years.** F3 stops at 5 years, and F4 holds only parts removed at shutdowns. A part removed every 6–10 years outside a shutdown (possible where the plant's cycle is 10–15 years, p045) has no band. This follows from the author's banding plus EIC's lower-bound reading, so the author should say where such a part goes, for example in F3 as "over 2 years, not at shutdown". |

### SUGGESTION (new)

- **S9.** In p100 (:432), "The weighted total in Table 2.6 is only slightly higher than the monorail's": 2.5 vs 1.8 is a difference of 0.7, which is not "slightly" on this scale. Use "is the next in the ranking".
- **S10.** In p094, the rotor is in W3-F3, and the grid cell reads "B (C where structure exists)". The text says the structure exists and then selects B3 (portable), not C. That is a legitimate choice, but one clause would explain it, for example "the existing beam takes a beam clamp, so no fixed point is needed".

### Per-section verdicts, revision 2

| Section | Verdict |
|---------|---------|
| Opening | PASS |
| 2.1 | PASS |
| 2.2 | PASS |
| 2.3 | PASS |
| 2.4.1 | PASS |
| 2.4.2 | PASS |
| 2.4.3 | PASS (N3 is an author question) |
| 2.4.4 | **RETURN**: M6r, one phrase |
| 2.4.5 | PASS |
| 2.4.6 | PASS |
| 2.4.7 | PASS |
| 2.4.8 | PASS |
| 2.4.9 | PASS |
| 2.5 | PASS (S9, S10 optional) |
| 2.6 | PASS |
| 2.7 | PASS |
| 2.8 | PASS |
| 2.9 | PASS |
| References | PASS |

**CQA verdict:** Ch. 2 passes once M6r is fixed. N3 goes to the author with the chapter.

---

## 2026-12-07: GhostWriter unit, `draft.md` revision 3 (modified 19:50:08), re-check

**Scope:** the changes since revision 2 (10,568 words): the selection rule (the zone gives the candidate classes, the ranking orders them, the site removes some, and the highest-ranked remaining method is selected), Figure 2.1 cells, p010, p011, p083, §2.5.3, the Checklist and Takeaways.
**Mechanical checks:** stylecheck shows one known false positive (:509). No duplicate IDs. 0 paragraphs over 130 words.

**Selection rule:** consistent throughout.
- The Figure 2.1 caption, p010, p011, p083 (:368), p085 (:377), p106 (:467), the Checklist (:483, :485) and Takeaway 3 (:496) all use "candidate" and "highest-ranked remaining".
- The W3-F2 cell "**C**, B, D" now matches the methods ranked in Table 2.6 (C2, B3, C1, B2, D1) ✓.
- §2.5.3 selects B3 as "the next best after the monorail" ✓. S9 is closed.

**Still open**
- **M6r** (p053, :226), MUST-FIX: "as a risk matrix multiplies likelihood by consequence" is unchanged and still contradicts p123 (McLeod's risk matrices as two category axes, MC15-12-005). It is one phrase. This revision was written about a minute after revision 2, probably before my revision 2 message reached GhostWriter.

**SUGGESTION (minor wording left over from before the candidate rule)**
- **S11.** §2.5.2 still uses the old grid language. "The grid calls for a dedicated device" (F-202, :404), "zone W3-F2, dedicated device" (PSV-204) and "zone W3-F3, portable device" (FV-203) read as if the cell prescribes one class. "The grid makes a dedicated device a candidate" would match the rule.
- **S10** (rotor, W3-F3 "C where structure exists", but B3 selected) is still optional.

**Per-section verdicts, revision 3:** all sections PASS except **2.4.4 (RETURN: M6r)**.
**CQA verdict:** Ch. 2 passes once M6r is fixed. N3 goes to the author.

---

## 2026-12-07: GhostWriter unit, `draft.md` revision 3 + touches (modified 19:50:45), final check

- **M6r** closed: :226 now reads "as some risk scoring methods do". The contradiction with p123 is gone.
- **S10** closed: the rotor clause "with the same beam clamp, so no permanent device is added for a removal every 5 years" is in place.
- **N3** is in notes.md:172 as an [ASK] for the author ✓.
- **Mechanical checks:** stylecheck shows one known false positive (:509). No duplicate IDs. 0 paragraphs over 130 words.
- **Remaining SUGGESTIONs (optional, not blocking):**
  - **S11:** §2.5.2 old "grid calls for / dedicated device / portable device" wording at :404, :413, :416, and Trap :447.
  - **S12:** the fixed sentence at :226 is now circular: "Many scoring methods multiply two scores into one number, as some risk scoring methods do." Better: "Many scoring methods, including some risk assessments, multiply two scores into one number."

**CQA verdict: PASS. All sections pass.** Ch. 2 is cleared from the CQA side for sign-off with EIC.

**Addendum (modified 19:50:53):** S11 is applied in §2.5.2 (:404, :413, :416) ✓. The Trap at :447 ("The grid calls for a monorail") is unchanged; it is acceptable as the trap's own wording. S12 (the circular sentence at :226) is still optional. The PASS stands.

---

## 2026-12-07: PASS reopened on beam clamps (author input)

The author's input (sent to EIC verbatim): beam clamps and padeyes are interchangeable only where the beam clamp position is prepared, with stiffeners welded into the H-beam, structurally checked by engineering and marked. Without that preparation a beam clamp is an auxiliary tool, not a handling solution.

The CQA PASS is **reopened** on these points, pending EIC's decision:
- Table 2.4 B3 "beam clamp … on existing steel";
- the B3 scores in Tables 2.5 and 2.6 (low cost, no structure);
- the selected B3 for P-201A (motor and rotor) and for FV-203 in Figure 2.2 and §2.5, whose conditions give "checked and marked" but no stiffeners;
- the §2.5.3 rationale ("no permanent device to examine").

---

## 2026-12-07: GhostWriter unit, revisions 4 and 4b, prepared beam-clamp positions (draft.md modified 19:54:23; notes.md 19:54:30)

**Scope:** every beam-clamp passage, the Table 2.6 re-scoring, the worked example (§2.5.2, §2.5.3), Figure 2.2, §2.7, Traps, Checklist and notes.md. EIC's four revision 4 points (FV-203, p094, notes:161, §2.7) are merged here.
**Rule checked against:** MEMORY:48, "Prepared beam-clamp position" (author, 2026-12-07); the selection rule (EIC option a, notes round 3); VOICE:74.

**Counts:** BLOCKER 0 · MUST-FIX 2 (one is EIC's) · SUGGESTION 0.

### Verified

- **No invented stiffener details.** Every passage gives only the author's three elements (stiffeners welded in, a structural check, marking): :282, :322, :365, :377, :458, :468, :492. There are no sizes, plate thicknesses or weld types.
- **No line implies that B3 needs no structural work.** The only "nothing to do" is the Trap at :458, which quotes the author in order to reject the idea.
- **HSG221 para 249** (:279, :282): traced to ch02 research.md:39 [V] and ch05 research.md:19.
- **Table 2.6 arithmetic** (weights 0.5/0.3/0.2):
  - C2: 0.5 + 0.3 + 1.0 = 1.8.
  - C1: 1.0 + 0.6 + 1.0 = 2.6.
  - B3: 1.5 + 0.6 + 0.6 = 2.7.
  - B2: 1.5 + 0.9 + 0.4 = 2.8.
  - D1: 1.5 + 1.5 + 0.8 = 3.8.
  - All are correct, and ranks 1–5 follow ascending totals. The :322 reasoning (cost 3, "below the dedicated devices", which score 5) agrees with the table.
- **§2.5.3 follows from Table 2.6:**
  - the site removes C2, because the 12 in line crosses the travel path;
  - C1 is the next rank (2.6), so it is selected (:440);
  - B3 is named as rank 3, "just behind", a stand-in that is also structural work. ✓
- **FV-203** (p095 :419, Figure 2.2 :39): selects C1, as EIC's point 1 requires. B3 is the alternative. W3-F3 wording matches the grid. ✓
- **P-201A** (Figure 2.2 :37–38, p094): C1 padeye rated for the heavier of motor and rotor. The rotor shares it. p094 no longer says "the grid calls for". ✓
- **§2.7** (:468): Structural "prepares beam clamp positions: stiffeners, structural check, marking". Clean (EIC point 4). ✓
- **notes.md:**
  - the stale entries at :161 and :178 are struck through, not deleted (EIC point 3);
  - the B3 rescoring [ASK] is at :177, and the "when beam clamp over padeye" [ASK] is at :180;
  - the "nerves" item is gone;
  - N3 is still open at :172. ✓
- **Line 404:** reads "Figure 2.1". The slip EIC reported is no longer there in this version.
- **Mechanical checks:**
  - 140 paragraph IDs, no duplicates;
  - no body paragraph over 130 words (p095 is 128);
  - stylecheck shows only the known false positives (:279 "249)." and :517 "2015).");
  - the "MIXED" spelling flag is the quoted "organization", already logged at notes:155.

### MUST-FIX

| ID | Where | Finding | Rule |
|----|-------|---------|------|
| R4-1 | p113 (:135) | "The options in the band from 40 kg to 1.5 t include chain hoists on fixed lifting points, **beam clamps**, portable davits…" lists a bare beam clamp as a handling option. By the author's rule, an unprepared clamp is an auxiliary tool, and Table 2.4 B3 now reads "at a prepared beam position". Fix: "beam clamps at prepared positions". | MEMORY:48; consistency with :265, :282 |
| R4-2 (EIC) | Figure 2.2 :39 | The FV-203 row's conditions column omits the two-point rigging that p095 (:419) puts in the condition list. | Consistency, figure vs text |

### Verdicts

- **PASS:** §2.4 (Tables 2.4–2.6, :282, :322), §2.4.7 and §2.4.8, §2.5.2, §2.5.3, §2.6 Traps, §2.7, Checklist, notes.md.
- **RETURN:** the paragraph at :135 (R4-1) and the Figure 2.2 FV-203 row (R4-2). Each is a one-phrase fix.
- **Chapter:** PASS once R4-1 and R4-2 are in. No re-review is needed beyond a grep of those two lines.

### Re-check of R4-1 and R4-2 (draft.md modified 19:55:41)

- **R4-1:** closed. :135 now reads "beam clamps at prepared positions".
- **R4-2:** closed. Row 39 conditions now end "; two-point rigging (offset centre of gravity)".
- **Mechanical checks:** 140 IDs, all unique and unchanged. Stylecheck shows only the known false positives.

**Verdict: Ch. 2 PASS (CQA).** The chapter is signed off when EIC also passes it.
**Open with the author:** N3 (notes:172) and the two B3 [ASK]s (notes:177, :180).

### Author decisions (relayed by EIC, 2026-12-07)

- **B3 cost 3 kept** (notes:177 closed). The ranking and the worked example stand.
- **N3 closed.** The author's words: "we don't know the turnaround cycle, so leave it as is (call it shutdown cycle). the other frequencies might be independent from turnarounds for any reasons." The bands stay as drafted.
- **Still open:** notes:180, when to choose a prepared beam-clamp position over a padeye.

## 2026-12-07: pickup revision (draft.md 20:45:18; EIC unfroze for one revision)

Checked against notes "## Pickup revision (2026-12-07)":
- Items 1–6 and 9 are verified:
  - Trap wording p103;
  - "removable part" count = 0;
  - the p116 definition;
  - Figure 2.2 PSV-204 "Gate in the handrail";
  - SWL "together with the hoist and the rigging" in Figure 2.2, p144, p095 and p137;
  - the Sutton reference;
  - the copy fixes p019 and p115 (the bracketed "[w]here" is in the marked quote).
- Item 8 "expert": the remaining uses are concepts, not titles (p003, p072, p074). Accepted.
- Item 10 splits: 143 IDs, all unique. No running-text paragraph is over 130 words; p112 is the reference list.

### MUST-FIX
- **R1 — p143 contradicts itself, and the book is inconsistent with Ch. 5.**
  - "A ladder serves bolting access and isolation only, and never the carrying of equipment parts up or down" is followed by isolation with blinds up to W1. Under the book's own definition (p116), a blind is a removable equipment part, so "never" is contradicted in the next sentence.
  - Use Ch. 5's agreed wording (p124): "A ladder serves bolting access. It is not acceptable when equipment parts are carried up or down, with one stated exception: isolation, where every blind, spade or part handled is within weight band W1 (up to 25 kg); heavier ones need a platform or another aid (Chapter 5)."
- **R2 — p143 has two ideas in one paragraph.** Its last sentence ("A lift over live plant is recorded as a constraint in its own right…") is a different idea, left there by the split. Move it back to p130 or into its own paragraph.

### SUGGESTION
- S1: p130 calls Barker's access table "a useful companion input". Ch. 5 p129 now says that the book departs from it for light blinds. Add "; for blinds the book departs from it (Chapter 5)" so that Ch. 2 does not send the reader to a table that contradicts p143.

**Verdict: Ch. 2 revision RETURN (CQA)** for R1 and R2. Both are small. I will re-check by reading the two paragraphs.

**Re-check (draft.md 20:48:12):**
- R1: p143 now uses the book-wide wording, "with one stated exception: isolation…". Closed.
- R2: the live-plant sentence is its own paragraph, p146 (one sentence; acceptable). Closed.
- S1: p130 now states the book's departure from Barker for blinds. Applied.
- IDs: 144, all unique.

**Ch. 2 pickup revision PASS (CQA).**

## 2026-12-07 — Terminology unit / rulings unit 2, draft mtime 21:05:56 (147 IDs, no duplicates)
- W1 is "below 25 kg" throughout; p034 bands agree with Table 2.1 (:146–149). 3.5–5 t reads "monorails of that capacity or an overhead travelling crane" (p034), as ruled.
- "Frequent" = F1 only: p045, p007 and p124 say so explicitly and agree with Table 2.3 (:205).
- p042: ISO 11228-1:2021 4.2.3.2 and Table 3 population values agree with cards/manual-handling.md:307 [V, official preview] and notes.md:268. "Not a value for every person or every frequency" keeps the hedge. OK.
- p149 (new): HSE filter values are "not safe limits"; ISO 45001 sets no mass, with [CHECK]; no kg figure is given for OHSAS or ISO 45001. OK under the interim BLOCKER rule.
- p143 / :377: fixed (marine) ladder rule worded as ruled; "A portable ladder is not a handling or access solution in this book (Chapter 5)". OK.
- p085, p105: "structural beam with lifting points" and "monorail beam" are correct.
- p050: [ASK: author to confirm] on routine/shutdown marking is fine.
- "expert judgement" (:8, :337) is an adjective, not a job title, so it is not affected by the "expert" flag.
**Verdict: PASS.**
Watch item (no action now): the author's new idea, relayed by RES, is that the lifting matrix is a risk-mitigation matrix, "its inverse is a risk matrix", with ISO 31000 under review. If EIC adopts it, Ch. 2's framing of the matrix as a selection tool (opening, §2.4) will need a consistent addition, and Ch. 4, 6 and 7 must not then call it only a selection tool.

## 2026-12-07 — Risk-mitigation passage, draft mtime 21:18:59 (150 IDs, no duplicates; p150–p152 new, p112 references)
- Constraint met: p150–p152 build on p053 "Why a zone and not a product" and p123 (McLeod "2B") without restating them. "The zone keeps the two apart" agrees with p053, and no product of weight × frequency is suggested. Placement is right (§2.4.4, after p053 and p123).
- The framing is the author's: "In my reading" (first person allowed for his position), backed by MEMORY and his "Yes, as read". p151 states "an analogy and not a standard method" and that no source uses weight × frequency. This matches RES's finding.
- The editions are right: ISO 31000:2018 and IEC 31010:2019 Ed. 2.0, B.10.3, p. 113, Fig. B.17 [V]. The 2009 edition and Guide 73 are not cited.
- p152 separates this "risk" from the Step 6 criterion. Good: this prevents a terminology clash with §2.4.6.
- The Ch. 4, 6 and 7 watch is clean (CQA grep agrees with GhostWriter's).

MUST-FIX:
- **R1 p150, length:** 132 words, over 130. Trim one clause, e.g. the examples after "a risk in itself:", or split after "…as a risk matrix keeps consequence and likelihood apart."
- **R2 p150, terminology:** "every removal exposes the crew" should be "the maintenance operatives" (MEMORY:14; Ch. 1 M8 fixed the same drift).
- **R3 p151, unverified content:** "describes the consequence/likelihood matrix as a technique for ranking risks". RES verified only the title, location and figure of B.10.3 ("Consequence/likelihood matrix (risk matrix or heat map)"), not what it says the technique is for. Either write "IEC 31010 describes the consequence/likelihood matrix, also called a risk matrix or heat map, among its risk assessment techniques (…)", or extend the [CHECK].

SUGGESTION:
- S1 p151: add the definition clause once it is verified ("ISO 31000:2018, 3.1" is the usual locator; keep it as [CHECK] until RES confirms it, rather than leaving it out).
- S2 p150: "a crane for the heaviest parts" is true of the grid (§2.4.4 bands above 5 t). It reads well; no change.

**Verdict: RETURN** (3 one-phrase MUST-FIX; grep re-check only).

### Addendum — 21:19:50 (150 IDs)
- R1 closed: p150 is 120 words. R2 closed: "exposes the maintenance operatives". R3 closed: "describes the consequence/likelihood matrix among its risk assessment techniques".
- S1 applied: "(ISO 31000:2018, 3.1) [CHECK: clause number]"; p151 is 116 words.
- EIC addition to the p110 Takeaway: "Read inversely, the zone grid is a risk matrix (§2.4.4)." The section reference is correct (§2.4.4 The Zone Grid, :226).
**Verdict: PASS.**

### Unit — ISO 31000 (EIC item 1), mtime 21:23:34 (151 IDs, no duplicates; p153 is new)
- p151: the 2009 Note 4 quote is verbatim with register ISO31000-02-002 (cl. 2.1 Note 4). "Its first edition" is correct (2009 = Ed. 1). The 2018 3.1 [CHECK] stays. The withdrawn edition is named in References with "(withdrawn; replaced by ISO 31000:2018)". This meets the edition rule.
- p153: the 2.25 Note 2 "risk mitigation" item quotes the term only and paraphrases the rest ("sometimes called"), which keeps the source's "sometimes". OK. The IEC sentence, the analogy statement and the no-source sentence are unchanged.
- p151 is 90 words and p153 is 93; both within range.
- SUGGESTION S2: "a frequency over a given time period" sits in quote marks, but register 02-013 is kind *definition* (a paraphrase that carries the phrase in parentheses). RES should confirm that the phrase is verbatim in 2.19 Note 1. If it is, keep the quote; if not, drop the quote marks.
- SUGGESTION S3: the register already gives page locators (02-002 p. 1; 02-013 p. 5; 02-019 p. 6), so the [CHECK page] can close by adding them.
**Verdict: PASS.**

### Addendum — 21:24:39
S2 resolved: "a frequency over a given time period" is verbatim in the 2009 text (2.19 Note 1, per GhostWriter, references full.md:774), so the quote marks stay. S3 applied: p. 1, p. 5 and p. 6 added; no [CHECK page] left. **PASS.**

## 2026-12-07 — Seven-phase model unit, mtime 21:26:20 (152 IDs, no duplicates; p154 new in §2.4.1)
p154: the matrix selects the method for phase 3 (LTS), and the same method serves phase 5 (STL) in reverse. The steps are listed by phase, and phase 4 is outside the matrix. This agrees with MEMORY:240 and Ch. 1 Table 1.1, and the back-reference (§1.2.5, Table 1.1) is correct. 106 words. **PASS.**

## 2026-12-07 — New-direction (practice-first) unit — draft.md 23:15:53, 183 IDs

Baseline: 21:26:20, 152 IDs. Read in full. Checked against all prior rules, the critique-verification items for Ch. 2 (2, 8c; F1 rule; band coverage per EIC: wording only, substance on author-asks), VOICE.md "Equations and worked numbers" and "Checklists as forms", and the practice-first criteria.

**Verified correct**
- All arithmetic: Table 2.6 totals (1.8 / 2.6 / 2.7 / 2.8 / 3.8); a(0.08, 25) = 10.675; LCC 22,256 / 10,083; f* = 1.90; f = 0.05 case 19,481 / 720 (27.05×); Eq. 2.5 0.25 × tan 60° = 0.433; H_req 3.00 m; 12 in OD 0.324 m → top at 3.32 m. Eq. 2.3 follows from Eq. 2.2 (derivation checked).
- Equation sources: NIST HB 135e2025 Eq. 3-5 p. 22, Eq. 3-7 p. 28, Eq. 5-1 p. 69 are [V] in research.md :273–276; DH99-08-008, DH99-08-015, BA17-04-009, BA17-03-035 exist; DH02-10-015 = Dhillon 2002 Example 10.3 [V].
- F1 rule "where a device is needed (above W1)" consistent at p007, p010, p083, C2.13; p124 "Only F1 is frequent".
- Padeye wording consistent at p009, p136, p137, p144 and figures/ch02-2.md (critique 2 closed as wording).
- Beam clamp defined once at p141; others refer to §2.4.5 (critique 8c closed).
- Ladder ruling p143 matches the author's ruling. No portable-ladder solution. No dead legs, no "lifting plan", no APD project values stated as the author's rule, no OHSAS kg.
- Checklist 2 is a form: header, C2.1–C2.16 with Y/N/NA, Evidence, Remark; part × check grid; footer with open items and sign-off. No duplicate lines.
- No empty anecdote slots. Private-names scan (both lists) on draft, notes and figures/ch02-*: clean.

**BLOCKER**
- B1 p041 (:185) — wrong statement about a source, introduced by the rework. "ABS and the checklist reproduced by Dhillon both draw a line at about 11 kg, for loads placed high or supported during removal." Dhillon's checklist (DH99, citations/DH99.md:1149) says units over 25 lb "should be located within the normal reach of repair persons". That is a placement rule, not a line for loads placed high or supported. The 21:26:20 text kept the two apart correctly. Restore the distinction: ABS asks for an assisted device above 11 kg placed above 1525 mm or supported during removal; Dhillon's checklist puts units over 25 lb (about 11 kg) within normal reach.

**MUST-FIX**
- M1 p045 (:200) and p121 (:214) — band coverage (EIC: wording only). "The year-based bands therefore stop below the plant's shutdown cycle, and the last band takes whatever that cycle is" implies the four bands cover every part. A routine part removed every 7 years in a plant with a 5-year shutdown cycle, or a 2–5-year part in a plant with a 3-year cycle, falls between them. Remove the coverage claim and add `[CHECK: author, band for intervals over 5 years outside shutdown]`. Also "every 5 years the third" is loose against Table 2.3 F3 "over 2 up to 5 years": write "every 2 to 5 years".
- M2 p136 (:530) — padeye substance (EIC: neutral marker). The text has no marker for open D16. Add `[CHECK: author, padeye position and number (D16)]`. Note for the author's answer: a padeye "above the coupling" is not above the motor's centre of gravity, yet the motor "is lifted vertically". This is the off-vertical hoist that p159 ranks "moderate to high risk". The marker should say so.
- M3 p142 (:379) — contradicts Eq. 2.2. "The lifetime cost of a monorail is the same whether it serves a part removed every year or once in 10 years". Under Eq. 2.2 the LCC includes f·C_U, so it varies with f (§2.5.4 shows 22,260 at f = 0.7 against 19,480 at f = 0.05). Write "its fixed cost, the purchase, the structure and the examinations, is the same…".
- M4 p175 (:527) — incomplete reasoning on the "beam above the line" case. "A beam above the line puts the monorail beam and trolley in the band from 3.00 to 3.40 m" is true only for carrying steel at exactly 3.40 m. If the steel is higher, the beam and trolley clear the line, but the hoist, the rigging and the motor hanging below cross it along the travel path. The monorail is ruled out because the suspended load cannot pass the line unless its lowest point clears the top of the line (3.32 m plus clearance). That needs steel at roughly 3.32 + h_c + H_req ≈ 6.7 m, which is not available under the rack [CHECK: rack steel elevation, illustrative]. State the case that way. figures/ch02-3.md panel (a) follows the same reasoning and must be aligned.
- M5 p181 (:561) — illustrative numbers presented as the reason for the author's rule. "That is the reason behind the frequency rule of §2.4.8" grounds the author's F1 rule on illustrative costs. Other inputs would move f* anywhere. Also, on these values a part at 1.0–1.9 removals per year (still F1) is not cheaper with the monorail, so even here the numbers do not support the whole band. Write: "On these illustrative values the break-even falls inside band F1; this is consistent with the frequency rule of §2.4.8, which rests on risk and ease of operation as well as cost."
- M6 p002 (:5) — the basis is not stated. "the cover is lifted 100 times" assumes a 25-year life (every 3 months × 25 years). Say "over a 25-year life" (it matches N = 25 in §2.5.4).
- M7 p162 (:330) — standards claim beyond what has been read. "IEC 60300-3-3 and ISO 15686-5 rest on the same discounting": research.md :277–287 says their discounting clauses were not readable, and only the IEC contents title (Annex B.5) and ISO 15686-5:2017 3.2.2 (NPV definition) were seen. Give the editions in the text and limit the claim to what was read: "ISO 15686-5:2017 defines net present value as the sum of discounted future cash flows (3.2.2); IEC 60300-3-3:2017 treats discounting in Annex B.5". Or mark it `[CHECK]`.
- M8 p125 (:268) and References (:670) — NORSOK Z-008 is cited without an edition. Add the edition that was read, or `[CHECK: edition]`.
- M9 p074 (:388) — digest prose. The paragraph is mainly a summary of McLeod ("McLeod reminds… he reports…"). Under the new criterion this is a MUST-FIX. Write the point in the author's voice (numbers make judgement visible, they do not make it true; when expert intuition can be trusted) with the citations at the end of the sentence. Keep the Kahneman–Klein conditions, because Ch. 4 refers to them.
- M10 References (:667–668) — order: Kneifel & Webb must come before McLeod.

**SUGGESTION**
- S1 p123 (:241) — one-sentence digest ("McLeod describes…"). Fold it into p053 as a clause with the citation at the end.
- S2 p189 (:545) — digest sentence on Dhillon's Example 10.3. Fold it into p177 as an end-of-sentence citation.
- S3 p002 against p009/p093 — the opener's 300 kg filter cover every 3 months and F-202's 60 kg cover every 6 months are two different filter covers in one chapter. A reader may take them for the same part. Use another item in the opener, or say "a filter cover on another unit".
- S4 p155/p187 — the "study without a matrix" paragraphs criticise studies from the author's own practice documents (the author: "done by me or my colleagues"). The text is anonymised and the numbers are not project-identifying. Put one line on author-asks so that he confirms he wants his firm's studies used as counter-examples.
- S5 p055 (:262) against the grid — "Infrequent removals move to the mobile crane", but W4-F3 still lists "C, D". Either drop C from W4-F3 or say "mostly to the mobile crane".
- S6 p172 — give the unit of β (degrees). p135: the sling goes to "two lifting eyes", while h_p is measured "from its lifting eye": use "eyes".
- S7 References (:666) — the HSE thorough-examination guidance has no year. Add the year and URL date.

**Per-section verdicts**
- Opener and §2.1: RETURN (M6)
- §2.2: PASS
- §2.3: PASS
- §2.4: RETURN (B1, M1, M3, M7, M8, M9)
- §2.5: RETURN (M2, M4, M5)
- §2.6, §2.7, §2.8: PASS
- §2.9: PASS
- References: RETURN (M8, M10)

**Counts:** 1 BLOCKER, 10 MUST-FIX, 7 SUGGESTION. **Unit: RETURN.**

### Round 2 — draft.md 23:20:21, 185 IDs (new p191–p194; retired p123, p189 in this round)

All 10 MUST-FIX and the SUGGESTIONS re-read in the new text.
- B1 p041: closed. ABS (above 1525 mm or supported) and Dhillon ("within normal reach") are kept apart again.
- M1 p045: closed. "every 2 to 5 years"; the coverage claim is removed; neutral [CHECK] added as EIC asked.
- M2 p191: closed. [CHECK: author, padeye position and number (D16)], with the centre-of-gravity and angled-hoist point.
- M3 p142: closed (fixed cost).
- M4 p175/p194: closed. **CQA correction accepted:** GhostWriter's 6.32 m is right and my 6.7 m was wrong. The line top (3.32 m) and the steel are both measured from grade, so 3.32 + 0.40 + 2.60 = 6.32 m; I had added the 0.40 m baseplate height a second time. figures/ch02-3.md inset matches.
- M5 p181: substance closed (see R2-1 for the wording).
- M6 p002: closed. Strainer basket cover, 25-year basis; it matches Table 2.3 F1 "strainer baskets" (S3 closed too).
- M7 p162/p193: closed. ISO 15686-5:2017 3.2.2 quoted (6 words, marked); IEC 60300-3-3:2017 B.5 by title, with [CHECK].
- M8: closed (Z-008 [CHECK: edition] in text and References). M9 p074: closed; author's voice, end citations, Kahneman–Klein kept for Ch. 4 §4.4.7. M10: closed.
- S1, S2, S5, S6, S7: done. p053 has 125 words, p177 121 words. p055/p192 now match Figure 2.1 (W4-F3 C, D; W5-F3 D). S4 is author-asks D24.

**New in round 2**
- R2-1 MUST-FIX p181 (:567) — voice break. "the frequency rule of §2.4.8, which is the author's ruling" refers to the author in the third person inside a chapter written in his first person ("My bands", "I band"). Write "my rule" or drop the clause: "…consistent with the frequency rule of §2.4.8, which rests on risk and ease of operation and not on these illustrative costs". Also "more often than about twice a year, which is band F1": 1.9 per year *lies in* F1, but F1 starts at more than once a year. Write "which lies in band F1".
- R2-2 MUST-FIX p136 against p191 — adjacent contradiction. p136 still says "a padeye on the rack beam above the coupling… The motor is lifted vertically". The next paragraph says a vertical lift needs a point above the motor's centre of gravity, which the coupling position is not. Drop "vertically" from p136, or say "a padeye on the rack beam (position to be confirmed, below)". The p009 and p137 wording can stay as EIC ruled.

**Verdicts round 2**
- Opener and §2.1: PASS
- §2.2, §2.3, §2.4: PASS
- §2.5: RETURN (R2-1, R2-2)
- §2.6–§2.9: PASS
- References: PASS

**Counts:** 0 BLOCKER, 2 MUST-FIX. **Unit: RETURN (two wording fixes in §2.5 only).**

### Round 3 — draft.md 23:22:05, 185 IDs
- R2-1 p181: closed. "which is my rule and does not rest on these illustrative costs"; "lies in band F1".
- R2-2 p136: closed. "The motor is lifted, lowered onto…". The only remaining "lifted vertically" is p191's condition sentence, which is correct.

**§2.5: PASS. Unit: CQA PASS (all sections), new-direction unit, 23:22:05, 185 IDs.** Open for the author: D16 padeye, the band [CHECK], D24, and the existing [CHECK]/[ASK] markers.

### Round 4 — EIC line-by-line delta — draft.md 23:24:03, 185 IDs (no ID changes)

- EIC-M2 p021 ("several times a year", consistent with f* = 1.9/yr): closed. EIC-M3 p117 (heavy-duty gas turbine opened in place, [CHECK: author]): closed. EIC-M4 p132 (as-built review → Chapter 6): closed. EIC-S1 p138: done.
- EIC-M1 (padeye neutral until D16): p136, p009 and p191 are now neutral, but three places still assume one shared padeye:
  - **R4-1 MUST-FIX p144 (:503)** — "the padeye selected for the motor (§2.5.3) serves the rotor as well, so no further provision is needed for a removal every 5 years. The condition is that the padeye is rated for the heavier of the two loads". This is the one-padeye answer that D16 leaves open. Write: "the motor's padeye serves the rotor as well where one position lets both parts hang plumb; otherwise a second padeye is added (§2.5.3, D16). Each padeye is rated for the heavier part it serves together with the hoist and the rigging."
  - **R4-2 MUST-FIX p137 (:533)** — "each rated for the heavier of motor and rotor". With two padeyes, each is rated for its own part. Use the p009 wording: "each rated for the heavier part it serves, together with the hoist and the rigging".
  - **R4-3 MUST-FIX p009, rotor row, Inspection burden "Shared with motor"** — this holds only for one shared padeye. Write "Shared with motor, or its own padeye (D16)".
- **R4-4 MUST-FIX p136** — 132 words after the edit (rule: 130). Trim it, for example by moving "with a chain hoist" into the first clause and cutting "and needs no beam through the rack", or by splitting off the B3 sentence.

**Verdicts round 4:** §2.1 RETURN (R4-3); §2.3 PASS; §2.4 PASS; §2.5 RETURN (R4-1, R4-2, R4-4). Everything else stays PASS. **Unit: RETURN (4 small MUST-FIX, all D16 consistency and length).**

**Cross-chapter note (for later units):** ch03 draft :395 puts "(Chapter 7)" right after the as-built review sentence, so it reads as the as-built review being in Ch. 7. The as-built review is Ch. 6 §6.4.10. To be fixed in the Ch. 3 unit. Ch. 4 p117 names the as-built review without a pointer: optional "(Chapter 6)".

### Round 5 — draft.md 23:24:40, 185 IDs
- R4-1 p144: closed. Neutral on D16; each padeye is rated for the heavier part it serves.
- R4-2 p137: closed. R4-3 p009 rotor row: closed. R4-4 p136: closed (125 words).
- Grep: no "heavier of motor", "same padeye" or "no further provision" is left. The only "above the coupling" is in p191's explanation.

**All sections PASS. Unit: CQA PASS, new-direction unit including EIC's line-by-line fixes, 23:24:40, 185 IDs.**

### Round 6 — Takeaway delta — draft.md 23:45:18, 185 IDs
- p110 Takeaway 6 reworded: "…with the shutdown's cranes where a crane is needed; a permanent device for them has to be justified against a crane already on site". It no longer overstates p122 or Figure 2.1 (Takeaway rule, EIC 2026-12-07). **CQA PASS, 23:45:18, 185 IDs.**

---

## Reopen round 1 (after BookCritique round 2): 2026-12-08, draft 04:22:39, 189 IDs

ID integrity: p151 and p153 are retired; p195–p200 are new. There are no duplicates, and 32 paragraphs changed (diffed against the backup). Criteria: EIC 2026-12-08, criteria 1–4.

**Counts: 0 BLOCKER, 1 MUST-FIX, 3 SUGGESTION.**

### Verified
- **B1, padeye headroom (Eq. 2.4).**
  - Motor: 0.15 + 0.50 + 0.80 + 0.90 + 0.40 = 2.75 m ≤ 4.70 − 0.40 = 4.30 m. The steel is needed at 3.15 m, and 1.55 m is spare ✓.
  - Rotor: 2.45 m ✓.
  - Monorail over the line: 3.32 (line top = 3.0 m bottom + 0.324 m OD) + 0.40 + 2.60 = 6.32 m > 5.0 m TOS, so it is ruled out ✓. The davit is ruled out for the same reason ✓.
  - Plausibility (GhostWriter's question): a lowest tier at 5.0 m TOS, a 0.30 m beam and 6 m bents read as plausible. The bent spacing is [V] in Barker §3.7, and a first tier around 5 m sits with the road-headroom values in Ch. 3 p090. The trolley run under the line (about 1.2 m on the trolley, against 3.0 m) is feasible ✓.
  - The layout condition "axis under the beam" is carried to p137 (Layout and civil) ✓.
- **Table 2.6 totals** (0.5/0.3/0.2): C2 1.8, C1 2.4, C3 2.4, B3 2.7, B2 2.8, D1 3.8 ✓. The ranks are right, and p071 and p190 agree with the scores ✓.
- **p190 arithmetic:** 15,000 + 420 × 10.67 = 19,480; 0.05 × 1,350 × 10.67 = 720; about 27× ✓.
- **M1, p200.** The reason is HSG221 para. 249 (permanent preferred; a clamp only where a permanent point cannot be provided), [V] in ch02 research :39. The 0.3-point margin is explicitly not the reason ✓. This is consistent with §2.4.6.
- **M3, p196:** PSV-204 gets the davit because there is no steel above the valve ✓. Consistent with Ch. 8 (PSV W3-F2, C3/C1).
- **Cross-chapter.**
  - Pull space 8.7 m, with a 6.0 m bundle (p009, p097, p134), matches Ch. 5, 7 and 8 ✓.
  - The hoist floor at p009, p095, p137 and p144 matches Ch. 5 Eq. 5.1 ✓.
  - "Rack beam at P-201A" and the floor crane at the rack edge match Ch. 7 p146 and Ch. 5 Table 5.1 ✓.
  - D16 is neutral at p009, p136, p144 and p191 ✓.
- **Sources.**
  - ISO 31000:2018 3.7 Note 1 ✓.
  - The ISO 45001 clause number is dropped ✓.
  - ISO 15686-5 is cited for the definition only, with the formula from NIST HB 135 ✓.
  - Z-008:2024 ✓; HSE 2024 with URL ✓; ABS n.d. with the ww2.eagle.org URL ✓.
  - Eq. 2.5 is treated as elementary trigonometry, with no CHECK (criterion 3) ✓.
- **S1, risk-matrix passage (p150, p152):** two categories, never multiplied; IEC 31010 is called an analogy ✓.

### MUST-FIX
- **M1, criterion 4:** p117 carries a "[CHECK: author]" (heavy-duty gas turbine) with no D number or 2.x ask. EIC to assign one; GhostWriter to tag it.

### SUGGESTION
- S1, p195: the 12 in line runs along the rack at 3.0 m bottom, 2 m below the lowest tier. Say how it is carried (on its own stanchions, or hung from the tier), so a reader does not wonder why it sits below the rack. One phrase is enough.
- S2, p045: the prose bands "every 1 to 2 years… every 2 to 5 years" share the 2-year boundary. Table 2.3 is exclusive ("from 1 up to 2", "over 2 up to 5"). Align the prose to the table.
- S3, figures: figures/ch02-3.svg still needs panel (b) redrawn to the new geometry (lowest tier at 5.0 m, beam underside at 4.70 m, padeye at the beam). Track it for the figure pass, so the figure does not contradict p195.

**Verdict: RETURN on M1 only** (a tag). S1–S3 are at GhostWriter's discretion; S3 is to be tracked.

## Reopen round 2 and alignment delta: 2026-12-08, draft 04:26:59, 191 IDs (p201 and p202 are new from splits; no duplicates)
- M1: p117 D64 ✓.
- S1: the 12 in line is hung from the lowest tier on rod hangers (illustrative) ✓.
- S2: p045 bands now match Table 2.3 ✓.
- S3: the SVG redraw is logged for the figure pass (tracked).
- PE-201A wording: "transverse beam of the lowest tier". D66 (pump set under a bent) ✓.
- D65 (hoist-to-trolley transfer, "by the method the project defines") at p202 ✓. The same clause and tag appear in Ch. 3, 5 and 7 ✓.
- No non-author or unnumbered marker. Author items: D16, D18, D25, D26, D64, D65, D66, 2.1–2.4.

**Verdict: PASS (CQA), 2026-12-08, draft 04:26:59, 191 IDs.**
- EIC-M1 delta, 2026-12-08, draft 04:29:28, 192 IDs, 0 duplicates. p096 PSV-204 now gives the site reason: no steel stands above the valve, so the davit is selected (C3). This agrees with Ch. 6 p106 (valve at the platform edge, under sky, davit). No unnumbered marker. **PASS stands.**
- Marker delta 09:12:52: insertions only (see qa/source-tracking.md). **PASS stands.**
- Notation pass 09:19:57 / 09:20:36: verified, with IDs, numbers and leftovers checked (see qa/ch10-report.md round 2). **PASS stands.**
- D16 delta 09:48:18: the bare (D16) became [CHECK: author (D16)]; the diff shows marker-only changes, same IDs. **PASS stands.**
- Audit-fix delta 10:40:59: verified. **PASS stands.**
- D75 / ISO 45001 delta 10:47:27: verified. **PASS stands.**
- Restructure + central remap delta (2026-12-08 13:21:44): verified, see source-tracking.md. **PASS.**
