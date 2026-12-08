# QA report: cross-brief consistency and page budget

**Worker:** CQA · **Date:** 2026-12-07 · **For:** EIC (triage)
**Scope:** README.md, MEMORY.md, VOICE.md, CLAUDE.md (template and page budget lines only), the 8 `chapters/*/brief.md`, REFERENCES.md (chapter mapping only).
**Checked against:** today's author decisions: Ambition (MEMORY:18), Ch. 5 rename and scaffolding (MEMORY:148), routine vs shutdown (MEMORY:147, :50), handling safety (MEMORY:148), book review method (MEMORY:17). I also used EIC's chapter-scope map (B1–B18, H1–H8, Q1–Q12, C1–C6).
**Not repeated:** scope map C1–C6 and open questions Q1–Q12, except where I found something new. Line numbers are as read on 2026-12-07.

Each finding has an ID, the location as file:line, and the rule it breaks or the files it disagrees with.
- **Part A**: breaks a settled rule.
- **Part B**: files contradict each other or an entry is stale. There is no settled rule, but the files disagree.
- **Part C**: terminology drift.
- **Part D**: my suggestions only.
- **Part E**: page budget facts, with no targets proposed.

**Counts:** A 3 · B 22 · C 7 · D 8 · E 9 facts + 10 overlaps.

---

## Part A: breaks a settled rule

| ID | Where | Finding | Rule broken |
|----|-------|---------|-------------|
| A1 | VOICE.md:17 | The template row "Why bother" still gives "Mondeo bulb" as its example story. The scope map's C2 fix changed VOICE.md:77 (now :52), but line 17 was missed. | MEMORY:33 (N-0012, no brand or model names); VOICE.md:52 |
| A2 | ch01 brief:55 | "NORSOK S-002 (maintenance requirements)" is cited with no edition. | MEMORY:139 (S-002 citations must state the edition) |
| A3 | ch08 brief:43 | "NORSOK S-002 (valve handling)" is cited with no edition. | MEMORY:139 |

## Part B: contradictions and stale entries

### B.1 README.md

| ID | Where | Finding | Disagrees with |
|----|-------|---------|----------------|
| B1 | README:9 | "target **100–150 printed pages**" is stated as a firm target. | MEMORY:8 (a guide, not a hard ceiling); MEMORY:18 (Ambition: complete handbook); the brief targets add up to 129–170 (E1) |
| B2 | README:10–12 | The Goal and Purpose lines do not mention the Ambition (complete, used worldwide, connected to existing knowledge). | MEMORY:18 |
| B3 | README:24, :25 | The Ch. 3 and Ch. 4 rows do not mention handling safety as the criterion that defines areas and crane staging. | MEMORY:148; ch03 brief:28; ch04 brief:26 |
| B4 | README:28 | The Ch. 7 row has no routine vs shutdown branch and no shutdown handling procedure. | MEMORY:147, MEMORY:50; ch07 brief:13, :43–48 |
| B5 | README:33–54 | The repository layout is missing VOICE.md, REFERENCES.md, `citations/`, `cards/`, `qa/`, LITERATURE.md (planned), and the per-chapter `research.md` and `extracts.md`. `tools/` (line 51) lists only html2md.py; stylecheck.py and cards.py exist. | MEMORY:78; CLAUDE.md "Source texts" |

### B.2 MEMORY.md

| ID | Where | Finding | Disagrees with |
|----|-------|---------|----------------|
| B6 | MEMORY:15 | "Current stage: chapter briefs agreed" is stale. Ch. 1 is in drafting (round 3) and the Ch. 5 brief is only proposed. | MEMORY:67, :71 |
| B7 | MEMORY:87 (Q1) | Q1 asks "Ground bearing and crane pads: in Ch. 4?" as fully open. The decision log already places ground loads in Ch. 4 (Liebherr catalogues) and leaves only the *scope* of ground conditions open. | MEMORY:119 |
| B8 | MEMORY:16 vs :116 | MEMORY:16 says every chapter uses "the fixed nine-part template". Ch. 1 replaces "How we get there" with "1.2 The Rules" and adds sections 1.4 and 1.5. | MEMORY:116 (also records the open question whether other chapters follow) |

### B.3 VOICE.md and CLAUDE.md

| ID | Where | Finding | Disagrees with |
|----|-------|---------|----------------|
| B9 | VOICE.md:25; CLAUDE.md:51 | "Sections are fixed in order and name across all chapters." The only exception noted is Ch. 8 (VOICE:27); Ch. 1's settled structure is not noted. | MEMORY:116 |
| B10 | VOICE.md:3; CLAUDE.md:59 | "aimed at the upper end of its page budget" / "100–150 pages total … aiming at the upper end". This reads as the 150-page ceiling. | MEMORY:8, :18; E1 |

### B.4 Briefs

| ID | Where | Finding | Disagrees with |
|----|-------|---------|----------------|
| B11 | ch01 brief:37, :42–43, :51 | The C1 note (line 23) marks only "How we get there" as superseded. On site (a pump-skid walk-through with spool break, pipe supports, blinding points), two Traps (supports, blinding flanges) and the Checklist (spool breaks, blinding without load) still carry item-specific detail that was moved to Ch. 8. | MEMORY:116 |
| B12 | ch01 brief:55 | The References list does not include Dhillon, although Ch. 1 now uses Dhillon's definition of maintainability and cites him in Rule 5. McLeod is also missing. | MEMORY:123, :138; REFERENCES:20, :35 |
| B13 | ch03 brief:36–46 | Point 8 (handling safety defines the areas) does not appear in Traps, Back to the drawing board or the Checklist. | ch03 brief:28; MEMORY:148 |
| B14 | ch03 brief | Exchanger bundle removal and the extractors are filed to Ch. 3 by MEMORY, but they are not in the brief. Barker's device table (Q7) is not in the brief either. | MEMORY:150, :140 |
| B15 | ch04 brief:37, :49 | The Trap still says ground conditions are "[author to confirm scope]". The settled Liebherr decision (ground loads from the catalogues, Liebherr may be named) is not in the brief or its References. | MEMORY:119 |
| B16 | ch04 brief:45 | Point 6 (handling safety defines crane staging) is not in the Checklist. The lift-plan triggers that mark the Ch. 4 boundary (Sutton Ch. 8) are not in the brief. | ch04 brief:26; MEMORY:143 |
| B17 | ch04 brief (whole) | The Ch. 4 brief never says that it covers *mobile* cranes. MEMORY and the Ch. 5 brief define the split that way. | MEMORY:115 ("Ch. 4 covers mobile cranes"); ch05 brief:9 |
| B18 | ch05 brief:13, :17, :45, :49 | The output (lifting device schedule), the Rule, Back to the drawing board and the Checklist cover devices only. The scaffolding sub-chapter (point 6) has no output, no checklist line and no feedback item. The chapter title says "access aids" (plural), but only scaffolding is named. | MEMORY:148; ch05 brief:9, :30 |
| B19 | ch05 brief:53 | "[CHECK: which, editions]" for lifting regulations and standards. REFERENCES.md already maps HSE HSG221 (2nd ed., 2007), LOLER 1998 and ASME BTH-1-2023 with B30.20 to Ch. 5. | REFERENCES:56–58 |
| B20 | ch07 brief:9 vs :11–13 | "with **two** sample documents at its ends", followed by **three** (philosophy ToC, handling work instruction, shutdown handling procedure). | MEMORY:147 (third document added) |
| B21 | ch07 brief:53–54 | On site has no example for the shutdown branch, although the output now includes a shutdown handling procedure. | ch07 brief:13, :43–48 |
| B22 | ch07 brief:72 vs :82 | The Checklist states "owner named (maintenance engineering)" as settled. Open question :82 still asks the author to confirm that maintenance engineering owns the philosophy. Also, :84 says a forward reference from Ch. 6 to §7.1 "is needed", but ch06 brief:43 already has it. | MEMORY:11 |

Also noted (minor, not counted): the ch07 brief:78 References do not include Lenahan, *Turnaround, Shutdown and Outage Management* (2005). REFERENCES:64 maps it to Ch. 7 and it is the obvious anchor for the shutdown branch. "Nouri [CHECK]" (ch07:78) and "Bloch & Soares [CHECK]" (ch08:43) are not in REFERENCES.md. The ch05 brief:3 status line has not been updated for the author's 2026-12-07 input.

**[CHECK] NORSOK R-003:** ch03 brief:50, ch04 brief:49, ch07 brief:78 and MEMORY:98 (Q12) describe R-003 as the "material handling plan" standard. REFERENCES:43 gives its title as *Safe use of lifting equipment*. Which standard actually defines the material handling plan needs checking before Q12 is answered. I have not verified this myself.

**Briefs' References vs REFERENCES.md:** every brief's References list is behind REFERENCES.md. These sources are mapped to a chapter in REFERENCES but missing from that chapter's brief:

| Chapter | Sources missing from the brief |
|---------|-------------------------------|
| Ch. 1 | Dhillon, McLeod, Sutton, IEC 60300-3-10 |
| Ch. 2 | Barker, Sutton, HSG221, LOLER, ABS |
| Ch. 3 | Barker, Sutton, Stewart & Lewis, R-005, ABS, Lenahan |
| Ch. 4 | Barker, Stewart & Lewis, R-005, IOGP 376, HSE COMAH, Bausbacher & Hunt |
| Ch. 6 | Sutton, ABS, IOGP 454 |
| Ch. 7 | Lenahan, HSG221, LOLER, Sutton, Stewart & Lewis |
| Ch. 8 | Barker, Sutton, Stewart & Lewis, Bausbacher & Hunt |

See D5 for a suggestion.

## Part C: terminology drift (VOICE.md:55, :64: one term, used the same way every time, defined once)

| ID | Variants and where | Note |
|----|--------------------|------|
| C1 | **laydown zone** (ch03:9, :22, :36, :46; README:24; MEMORY:44, :148) · **laydown area** (VOICE.md:64, given as a fixed trade term; ch03:42) · **laydown point** (ch05:40) | Three terms for one concept, none of them in Terminology. |
| C2 | **transfer point** | VOICE.md:55 lists it as one of the author's own terms ("define each once"), but it has no entry in MEMORY Terminology (MEMORY:39–50). |
| C3 | **removal route** (ch06:38, :39; ch07:61; MEMORY:12) · **removal path** (ch07:54) · **route** (ch03) · **way out** (ch01:13; ch08:13; VOICE:16) | Ch. 1 Rule 3 defines "way out" as lifting point + route + laydown (scope map D1:p056). "Removal path" is the outlier. |
| C4 | **mechanical handling study** (Terminology usage, README, ch06, ch07) · **handling study** (ch05:30; ch07:43; MEMORY:147) | The short form appears in the newest entries. |
| C5 | **shutdown** · **turnaround** · "shutdown/turnaround" (MEMORY:50) · "shutdowns and turnarounds" (ch07:44) · "Turnarounds" (MEMORY:94) | It is not stated whether they are synonyms or different events. The Terminology entry defines only the procedure. |
| C6 | **access aid** (README:26; ch05:1, :9), **handling safety** (ch03:28; ch04:26; MEMORY:148) | Both are new 2026-12-07 terms, and neither is defined in Terminology. |
| C7 | **maintenance operative(s)** (MEMORY:14; ch07:12, :49) · **operatives** (ch07:24, :62) · **maintenance people** (README:10, :16; ch07:49) | ch07:49 uses two of them in one sentence. |

## Part D: my suggestions (not settled rules; for EIC and the author to decide)

- **D1.** Add Terminology entries for laydown zone/area, transfer point, access aid, handling safety, turnaround vs shutdown and CMMS (C1, C2, C5, C6), so the new terms are defined once before any drafting.
- **D2.** The Ch. 6 checklists draw on Ch. 2–5. Today's decisions (scaffolding space and footing, handling-safety areas, crane staging safety, shutdown handling) are not in the Ch. 6 brief. Without them, the review chapter will miss these decisions.
- **D3.** Ch. 8 per-type "cover" list (ch08:31–35) could gain four items:
  - the Ch. 1 Rules 6–9 item detail (spools, supports, isolation), which MEMORY:116 moved there;
  - a link to the Ch. 5 devices;
  - a link to the Ch. 7 handling work instruction;
  - whether the item is typically routine or shutdown work (for example catalyst and column internals; `[CHECK: author]`).
  
  It could also note the double-pipe exchanger decision (MEMORY:152).
- **D4.** Ch. 1 brief:60 says "do not drift into industrial maintenance management", while Ch. 7 now has a shutdown branch. A one-line boundary in the Ch. 7 brief would stop drift into turnaround management: the book gives the handling *input* to the shutdown project, not turnaround planning, and cites Lenahan for that.
- **D5.** The brief References lists duplicate REFERENCES.md and are already behind it. One option is that each brief points to REFERENCES.md, `research.md` and `extracts.md` as the source of truth and lists only the key anchors.
- **D6.** MEMORY:148 uses "crucial", which VOICE.md:65 bans. It is not book text, but briefs and drafts copy wording from MEMORY.
- **D7.** The ch07 brief's References could add Lenahan (see the minor note under Part B). The ch04 brief could name the Liebherr catalogues as the ground-load source (B15).
- **D8.** CLAUDE.md:51 and VOICE.md:25 could note both exceptions to the template (Ch. 1 "The Rules", Ch. 8 short template) in one place.

## Part E: page budget (facts only; no targets proposed)

### E.1 Facts

- **E1. Sum of brief targets: 129–170 A5 pages** (Ch. 1 12–15, Ch. 2 15–20, Ch. 3 12–15, Ch. 4 15–20, Ch. 5 15–20, Ch. 6 15–20, Ch. 7 20–25, Ch. 8 25–35). At 350 words per page (CLAUDE.md:59) that is about 45,000–59,500 words. The sum excludes front and back matter, which is still open (MEMORY:83). The upper end is 20 pages over the 150 in README:9 and CLAUDE.md:59.
- **E2. Ch. 1 is the only measured chapter.** `draft.md` has 5,023 words (raw `wc`, including headings, footnotes and markup), about 14.4 pages before figures and tables (principles sheet, cost curve). That is the top of its 12–15 target, even though the item detail was pushed out to Ch. 8.
- **E3. Ch. 8 is tight on its own terms.**
  - 11 agreed types at 1–3 pages each (ch08:9) is 11–33 pages, plus Takeaways. The 25–35 target leaves about 2.2–3.1 pages per type.
  - The open types (Q5: compressors, tanks, cooling towers; reactors, towers, pipe racks from RES's key) would make 14–17 types, which is 14–51 pages at the same rate.
  - The target was set on 2026-12-06, before Rules 6–9 item detail moved in on 2026-12-07 (MEMORY:116).
- **E4. Ch. 5 grew after its target was set.**
  - Its 15–20 pages (still `[ASK]`, ch05:4) were set before scaffolding was added.
  - It lists 8 device families (ch05:25) plus five cross-cutting topics (ch05:26–29, :31).
  - VOICE.md:76 requires one sub-section per listed item, so 8 device families alone come to 8+ pages at one page each.
  - Rigging gear (Q2) and bundle extractors (Q10) would add more if placed here.
- **E5. Ch. 7 target is unchanged since 2026-12-06.** The shutdown branch, the third sample document and the shutdown Trap and Checklist lines were added on 2026-12-07 (MEMORY:147).
- **E6. Ch. 3 (12–15) is the joint smallest chapter, with Ch. 1, but has gained content since its target was set:**
  - handling safety (2026-12-07);
  - bundle removal and extractors (MEMORY:150);
  - Barker's table (MEMORY:140, Q7);
  - possible further content if the open questions land here: pedestal cranes (Q4), the R-003 explanation (Q12), general layout and access ways (Q6).
- **E7. Ch. 4 (15–20) has also gained content:** ground loads from the Liebherr catalogues (MEMORY:119), handling safety for crane staging (2026-12-07) and the lift-plan trigger boundary (MEMORY:143).
- **E8. Ch. 6 "*is* checklists"** (ch06:47): three "very detailed" checklists with entry criteria (ch06:27), next to the full template. VOICE.md:22 sizes a Checklist at ½ page. Ch. 6 is not recorded as an exception to that size.
- **E9. Topics with no home yet:** rigging gear (Q2), isolation as work practice (Q3), pedestal cranes (Q4), general layout (Q6), task analysis and in-service inspection (Q8), confined space (Q9), HFE reviews (Q11). Under MEMORY:18 ("complete"), each one either adds pages to some chapter or needs a stated reason to leave it out.

### E.2 Overlaps between briefs

| ID | Chapters | Overlap | Guard in place? |
|----|----------|---------|-----------------|
| O1 | Ch. 1 / §7.1 | The principles sheet (ch01:9) is the first page of the philosophy (ch07:30). | Yes: ch07:33, CLAUDE.md. Watch for restating. |
| O2 | Ch. 1 / Ch. 8 | The Ch. 1 brief On site (pump skid with spools, supports, blinding, ch01:37) duplicates Ch. 8 rotating machinery and the Rules 6–9 detail. | Split settled (MEMORY:116), but the brief is not updated (B11). |
| O3 | Ch. 2 / Ch. 4 | Depth of quantification (ch02:61, ch04:54). | Open (MEMORY:84). |
| O4 | Ch. 2 / Ch. 5 | Device descriptions. | Yes: ch02:29, ch05:9. |
| O5 | Ch. 3 / Ch. 4 | Handling safety criteria: both `[ASK]` lists include lifting over live plant (ch03:28, ch04:26). Also pedestal cranes (Q4) and R-003 (Q12). | No. |
| O6 | Ch. 3 / Ch. 5 / Ch. 8 | Exchanger bundle removal and extractors. | Partly (B12 in the scope map); Q10 open. |
| O7 | Ch. 5 / Ch. 3 / Ch. 7 | Scaffolding vs "work at height" in the Ch. 3 safety criteria (ch03:28), and "scaffolding … in shutdowns" (ch05:30) vs the Ch. 7 shutdown branch. | No. |
| O8 | Ch. 6 / Ch. 2–5, 7 | Each chapter has its own Checklist. The Ch. 6 review checklists will restate them unless they cross-reference (VOICE.md:91, say it once). | No. |
| O9 | Ch. 7 / Ch. 8 | Handling work instruction for one critical item (ch07:12) vs the per-type practical sheet (ch08:9). | No. |
| O10 | Ch. 1 / Ch. 6 / Ch. 7 | Cable trays. | Yes, intended (scope map B14). |
