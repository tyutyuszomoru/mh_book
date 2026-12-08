# Back Matter — Notes

Sources, doubts and open items for the back matter. Drafted 2026-12-08 (GhostWriter worker).

## Sources used

- Symbols: the "where …" lines after each numbered equation in `chapters/ch02`–`ch08-*/draft.md` (Eq. 2.1–2.5, 3.1–3.3, 4.1–4.7, 5.1–5.6, 7.1, 8.1–8.3). Ch. 1, 6 and 9 have no numbered equations of their own. The bullet list before Eq. 2.4 (§2.4.7) defines $h_d$, $h_h$, $h_r$, $h_p$, $h_c$; the prose before Eq. 2.3 defines $f^{*}$, P and B; the prose before Eq. 5.4 defines $WLL_{leg}$.
- Abbreviations: `cards/glossary-seed.md` part 2, checked by a scan of all upper-case tokens in the drafts (comments, inline code, maths and editorial markers removed) and a grep of every "(ABBR)" expansion.
- Glossary: bold terms at first definition in the drafts; `MEMORY.md` Terminology; D numbers from `chapters/author-asks.md` list D and the `[CHECK: author (Dnn)]` markers on the defining paragraphs. The cards carry only generic "[ASK: the author's working definition of …]" items with no D number.
- Templates: every Table, Figure and Checklist caption in the drafts, and the words "form" and "template".

## Symbol clashes (for EIC; not fixed in the drafts)

- `m`: total mass moved, kg (Eq. 3.3, §3.4.7) vs project margin, fraction (Eq. 4.5, §4.4.5).
- `F`: push force, N (Eq. 3.3) vs maximum outrigger load, kN (Eq. 4.7, §4.4.6).
- `θ`: ramp angle (Eq. 3.3) vs boom angle (Eq. 4.4, §4.4.5).
- `m_f`: mass of cradle or transport frame (Eq. 3.2, §3.4.7) vs mass of one flange (Eq. 8.2, §8.9.3).
- `L_b`: boom length (Eq. 4.3, §4.4.5) vs tube bundle length (Eq. 8.1, §8.6.3).
- `i`: discount rate (Eq. 2.1, §2.4.6) vs part index (Eq. 5.2, Eq. 7.1).
- Same quantity, different symbols: rigging height $h_r$ (Eq. 2.4) vs `h_rig` (Eq. 4.2); part height $h_p$ vs `h_part`; rigging weight $W_r$ (Eq. 5.1, kg) vs `W_rig` (Eq. 4.1, t).
- Notation: Ch. 4 writes its equations in code backticks; all other chapters in LaTeX. Kept as written.

## Units not stated in the drafts

- $F_{min}$, $WLL$, $WLL_{leg}$, $WLL_{sling}$ (Eq. 5.4, 5.5): no unit given. Marked "not stated".
- $\theta$ (Eq. 3.3) and `θ` (Eq. 4.4): no unit given. Marked "not stated".
- `A_req` and `q_allow` (Eq. 4.7): unit not in the where-line; m² and kN/m² follow from the equation and are marked so.
- $WLL_{sling}$ has no where-line definition; the meaning is from §5.4.3.3 prose.

## Abbreviation decisions and doubts

- Inconsistent first use: IOGP first used unexpanded in Ch. 4 (§4.4.1), expanded only in Ch. 9 (§9.4.9); EEMUA first used unexpanded in Table 5.2 (§5.4.1.1), expanded in §5.4.1.3.
- Expansions otherwise consistent across chapters (EPC, CMMS, FEED, HSE, LTS, STL, MOC, SWL, PSV, SIMOPs, LOLER).
- Designations (API, ASME, BS, CFR, EC, EN, IEC, ISO, NORSOK, TEMA) are not expanded in running text; where a reference list names the body, the name is given. Decide whether the back matter should give expansions the text does not (e.g. Code of Federal Regulations).
- Dropped from the seed: AC (amendment suffix of a standard number), AMCP (report identifier in a footnote), ID (column header), LCC (used only as an equation symbol; listed with symbols), MAUS (company name), POSC (part of the name "POSC Caesar Association").
- Left out as identifiers or names: HSG221, HSG253, L113, INDG, ERDA, BTH, BSI, ISBN, SI, and product names (AVEVA, E3D, SAP, IBM, FARO, CRANIMAX).
- Added beyond the seed: none new; the seed's SIMOP is written SIMOPs as in the drafts.
- First-use section "Ch. 1, opening" and "Ch. 6, opening" = the unnumbered text before §N.1.

## Glossary decisions and doubts

- `[ASK: author definition (D68)]`: mechanical handling (§1.5.4).
- `[ASK: author definition (D69)]`: mechanical handling study (§1.5.4); the defining paragraph carries `[CHECK: author (D69)]`.
- `[ASK: author definition (D59)]`: entry isolation and removal isolation (§8.3.4); the defining paragraph carries `[CHECK: author (D59)]`.
- Removable equipment part: given from the text, which matches the settled MEMORY.md entry (author, 2026-12-07), although the same paragraph carries `[CHECK: author (D68)]` on its wording. Switch to an ASK if EIC reads D68 as covering it.
- Maintainability: given as Dhillon's quoted definition with reference, not as the book's own.
- Shutdown: the drafts never state "planned plant or unit outage"; that wording is from MEMORY.md, joined to §7.5.6 text.
- Monorail beam and structural beam with lifting points: no defining sentence in the drafts beyond §5.4.3.3 and MEMORY.md; entries kept minimal.
- "Expert" (D1) is not used as a book term and is not listed.

## Templates

- Check ranges counted from the forms: C1.1–C1.14, C2.1–C2.16, C3.1–C3.25, C4.1–C4.24, C5.1–C5.42, C6.1–C6.89 (four forms), C7.1–C7.36, C8.4.1–C8.14.9, C9.1–C9.28.
- Example tables (Tables 2.6, 2.7, 4.8, 7.6) are listed for their column layout. Pure reference tables (2.1–2.4, 4.3, 4.7, 5.2, 7.4, 7.5, 8.2, 8.3, 9.2, 9.3) are not templates and are left out. Ch. 7 job card templates (§7.5.7) are described, not provided, so they are not listed.
