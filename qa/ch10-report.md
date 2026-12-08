# CQA report: back matter (chapters/ch10-back-matter/draft.md)

## Round 1, partial (2026-12-08, draft 09:12:57, 14 IDs, 0 duplicates). On hold for the notation pass.

GhostWriter asked for a hold, because the EIC-approved notation pass changes the Symbols table and p004 together with Ch. 1, 2, 3, 4, 5, 7 and 8. The checks below either do not depend on the pass or will be re-run on the delta.

**Symbols (to be re-run after the pass).**
- All 25 numbered equations are located, and every "Defined in" locator matches the section where the equation is set: Eq. 2.1–2.5, 3.1–3.3, 4.1–4.7, 5.1–5.6, 7.1 and 8.1–8.3.
- Coverage is complete: every symbol in every numbered equation has a row.
- The meanings and units follow each chapter's where-clause.
- Ch. 1, 6 and 9 have no numbered equations ✓ (GhostWriter's point 4).
- Point 3 ("not stated" units): honest as written, but better solved at the source. The notation pass could state the units in the chapters (θ in degrees in Eq. 3.3 and Eq. 4.4; the unit of WLL, WLL_leg, WLL_sling and F_min in Eq. 5.4 and 5.5), so the back matter carries no "not stated".

**Abbreviations (66 rows).**
- The first use was located by script for every row, and each matches the listed section.
- "PRT" occurs only as "PRTs" (§9.4.1) ✓.
- No unlisted abbreviation remains. The capitalised tokens left over are tags and document identifiers (AB-, FR-, SA-, HWI-, SHP-, FV-, PE-, HSG221, ERDA-…), names (AVEVA, SAP, IBM, MAUS, FARO) or parts of designations (BTH-1, +AC).
- IOGP and EEMUA: once the pass expands them at first use, delete the "(expanded in …)" notes in the table.

**Glossary.**
- Every home section exists.
- **MUST-FIX M1: 4 entries are empty [ASK]s, but the chapters do define the terms.**
  - Mechanical handling: Ch. 1 p125 (D68).
  - Mechanical handling study: Ch. 1 p126 (D69).
  - Entry isolation and removal isolation: Ch. 8 p402 (D59).
  - An empty row makes the glossary unusable, which is the same as the rule for forms. Give the chapter's definition in one sentence and tag it `[CHECK: author (Dnn)]`, as the home paragraph is.
  - On point 2: yes, the removable equipment part entry should carry `[CHECK: author (D68)]` as well. D68 asks the author to confirm both definitions in p125. Use a CHECK, not an ASK, because the wording exists.
- **MUST-FIX M2, Maintainability.** The 40-word Dhillon definition is already quoted in full in Ch. 1 (DH99-01-001, [V]). On point 1: 40 words is acceptable once, as a marked and referenced definition. A second verbatim copy in the glossary is repetition, and it doubles the quoted volume. Replace it with a short paraphrase and a pointer, for example: "Taken from the literature: the measures taken in development, design and installation that reduce the maintenance a product needs and the resources it takes (Dhillon 1999, Ch. 1, as quoted in Chapter 1)."
- **SUGGESTION S1, Shutdown "also called a turnaround".** MEMORY.md says "turnaround" is a synonym, mentioned once, and Ch. 2 §2.4.3 already mentions it. The glossary is the natural home for a synonym. EIC to decide which mention is the one, or to accept both.

**Index of blank templates (44 lines).**
- Every Figure and Table number has its caption in the chapter, and its section matches the listed one.
- Every § exists.
- The checklist ranges match the forms: C1.1–14, C2.1–16, C3.1–25, C4.1–24, C5.1–42, C6.1–23/24–54/55–72/73–89, C7.1–36, C8.4.1–C8.14.9 and C9.1–28 ✓.

**Cross-chapter notation findings** (GhostWriter's list): agreed. The notation pass addresses them: symbol clashes, h_r/h_rig and W_r/W_rig, and IOGP/EEMUA. They will be verified on the delta.

**Verdict: pending.** RETURN items so far: M1 and M2. Full re-check on the notation delta.
- EIC ruling, 2026-12-08: S1 keep both. The "mentioned once" rule governs the running text only. The glossary keeps the Shutdown entry ("also called a turnaround") and adds a cross-entry "Turnaround: see Shutdown". M1 and M2 are agreed. To verify on the delta: the cross-entry is present and in alphabetical order.

## Round 2: notation delta (2026-12-08, drafts 09:19:57, addendum 09:20:36)

Verified with my own scripts against pre-notation/ and the *-pre-fmin backups.
- **IDs:** every chapter has the same count and the same order. ch01 103, ch02 192, ch03 177, ch04 220, ch05 191, ch06 181, ch07 192, ch08 303, ch09 154, ch10 14. No duplicates.
- **Changed paragraphs:** Ch. 2 has 6 (i → r), Ch. 3 has 3 (F_p, θ_r, "(°)"), Ch. 4 has 26 (LaTeX and the renames), Ch. 5 has 4 (the EEMUA move, the WLL definitions at p193, the F_min unit at p195) and Ch. 8 has 4 (L_tb, m_fl). Ch. 1, 6, 7 and 9 are untouched.
- **Numbers:** no number changed in any chapter. The one token difference is "2,083" → "2{,}083" (LaTeX). I read every Ch. 4 worked line side by side, and the values are identical.
- **Leftovers:** no backtick symbol remains in Ch. 4. W_rig, h_rig and h_part are gone. The remaining $i$ (Eq. 7.1, ch10) is the index, and the remaining $m$ (Eq. 3.3) is the total mass. Both are consistent with the table.
- **ch10 symbols (99 rows):** all locators match. My automated check found every symbol of every numbered equation listed. Each symbol has one meaning book-wide, as p004 now says. "not stated" is gone: F_min is in the same unit as WLL (Ch. 5 p195), and WLL_leg and WLL_sling are in kg (p193). W_r shows its unit per equation (t in Eq. 4.1, kg in Eq. 5.1).
- **Abbreviations:** IOGP is expanded at its first use in Ch. 4 (p226, §4.4.1), and EEMUA at its first use in Ch. 5 (Table 5.2 p024, §5.4.1.1). The "(expanded in …)" notes are dropped.
- **M1 ✓.** The 4 definitions follow Ch. 1 p125/p126 and Ch. 8 p402, each with its CHECK. Removable equipment part carries D68.
- **M2 ✓.** Maintainability is now a paraphrase "(Dhillon 1999, Ch. 1, as quoted in Chapter 1)".
- **S1 ✓.** "Turnaround | See shutdown." is in alphabetical order, with lower case per the EIC ruling.
- **Markers:** 224 book-wide, all numbered. Each resolves to an open row that lists its paragraph, including "Back Matter p011" for D59, D68 and D69.
- **stylecheck (ch10):** only the CHECK markers.

### MUST-FIX (one sentence)
- **M3, p010 last sentence:** "Where the author's own definition is still to be confirmed, the entry is held open with an editorial marker until it is." After M1 no entry is held open: each gives the text definition and carries a marker. Write: "Where the author's own definition is still to be confirmed, the entry carries an editorial marker until it is."

**Verdict: RETURN on M3 only** (one sentence). The notation pass in Ch. 2, 3, 4, 5 and 8 is verified, and those chapters' PASS verdicts stand.
- M3 re-check, 2026-12-08, draft 09:21:58, 14 IDs. The diff against ch10-pre-m3.md shows one line changed (p010), which now reads "…the entry carries an editorial marker until it is." ✓
**Verdict: PASS (CQA), 2026-12-08, draft 09:21:58, 14 IDs.** Awaiting EIC sign-off.
- Audit-fix delta 10:40:59: verified. **PASS stands.**
- Restructure + central remap delta (2026-12-08 13:21:44): verified, see source-tracking.md. **PASS.**
