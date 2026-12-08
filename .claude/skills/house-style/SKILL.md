---
name: house-style
description: Language and formatting check of a chapter against the book's house style, built from Elsevier's author guidance (Food Bioscience editor's "General Language and Formatting" guide and the Elsevier "Next" guide for authors) and adapted by VOICE.md. Use when the author asks for a style check, language check, format check, "Elsevier style", or before a chapter goes to the author for review or into build/.
---

# House style check

Sources:
- the Food Bioscience editor's guide, "General Language and Formatting" (Elsevier, 2019), local copy in `references/style-guides/`;
- the Elsevier "Next" guide for authors, https://www.elsevier.com/subject/next/guide-for-authors (read 2026-12-07).

Both are written for journal articles, so only the rules that fit a technical book are kept below. **`VOICE.md` and settled decisions in `MEMORY.md` win over this skill.** Where the two disagree, the conflict is listed at the end and the author decides.

## Steps

1. **Run the mechanical check.** `python3 -I tools/stylecheck.py chapters/chNN-*/draft.md` reports:
   - numerals at sentence start;
   - number words for 4 and above;
   - contractions;
   - unit sequences and spacing;
   - "such as … etc.", sentences that start with "Also", "respectively" without commas;
   - "ton" instead of "tonne";
   - weak word choices;
   - mixed British/American spelling;
   - footnotes without a marker or a marker without a footnote;
   - leftover `[CHECK]`/`[ASK]` markers.

   Add `--all` to also list the softer word-choice hits. The script only reports; it never edits.
2. **Read the chapter against the rules below** for what a script cannot judge: abbreviations defined once, singular and plural, consistent capitalisation, captions, tables, equations, references.
3. **Sort the findings:**
   - **Mechanical** (spacing, numerals, units, spelling consistency, missing commas): fix them, unless the paragraph is the author's own wording (his opening lines, his rewrites, quotes). For his wording, list the fix and do not apply it.
   - **Word choice and wording**: list them with the proposed replacement. Do not rewrite. Keep the exact technical term where the guide's "plain" word would lose meaning, e.g. *criticality*, *required* in a specification clause.
   - **Conflicts with VOICE.md**: never "fix" them. They are decided below.
4. **If a draft is with the author for review** (status "author review"), do not change it. Write the findings to the chapter's `notes.md` under "House style findings (date)", for the next pickup.
5. **After any edit**, run `python3 -I review/desk.py ids <chNN>`. Never change or reuse IDs.
6. **Report** counts per rule, what was fixed, and what waits for the author.

## Rules

### Language
- **One variety of English throughout**, never a mix. Both guides accept British or American usage if it is consistent. The book currently uses **British spelling** (neighbouring, metre, tonne): see Conflicts. Proper names and quoted terms stay as in the source, e.g. Gullo's "part standardization".
- **No contractions** (don't, it's, can't). "Its" is possessive; "it's" is written "it is". **Cannot** is one word.
- **"Also"** does not start a sentence; put it in its place inside the sentence.
- **"Respectively"** takes a comma before and after, except at the end of a sentence. Use it only to match two lists.
- **No emotional or marketing words.** Use the same word for the same thing throughout, so the reader never wonders whether two words mean different things. Typical replacements:
  - *in order to* → *to*;
  - *utilise/employ* → *use*;
  - *firstly* → *first*;
  - *novel/innovative* → *new*;
  - *crucial* → *important*;
  - *via* → *using/through*;
  - *till* → *until*;
  - *exhibit* → *show*;
  - *possess* → *have*;
  - *revealed/demonstrated* → *showed*;
  - *dramatically* → state the size;
  - *obviously* and *in fact* → drop them.

  This matches the banned literary list in `VOICE.md`.
- **Inclusive language.** No *he/she*; use the plural or *they* (Elsevier). No *master/slave*, *blacklist/whitelist*: use *primary/secondary*, *blocklist/allowlist*.
- **Singular and plural.** Abbreviations take no plural "s" (Food Bioscience).

### Numbers and units
- **One, two and three are written as words.** From 4 up, use numerals (5, 12, 110). Use numerals for 1–3 too when attached to a unit or data: "3 m", "2 t".
- **A sentence never starts with a numeral.** Write the number as a word ("Five tonnes…") or rephrase.
- **Sequence rule.** Give the unit once at the end: "5, 10, 15 and 20 mm".
- **Spacing.** Use a slash with no spaces (kg/m, t/h). Space both sides of "=", or neither, but the same way throughout. Put a space between number and unit (80 kg, 110 t). Keep the established forms "110-tonne crane" and "6 in" as the author uses them.
- **Metric.** Write *tonne*, not *ton*. Imperial values from sources are converted, with the source value kept in a footnote where it matters.

### Punctuation
- **Parentheses.** A space goes outside a parenthesis and none inside: "Dhillon (1999) shows…".
- **Closing quotation marks** go after a comma or full stop, and before other punctuation unless that punctuation belongs to the quote.
- **Square brackets** belong only in equations in the final text. Our `[CHECK]`/`[ASK]` are editorial markers and never reach a draft under review.

### Abbreviations
- **Define once, then use throughout.** Define at first use in each chapter (readers jump in), and use the same form everywhere after that. They may be redefined in figures and tables.
- **Lower-case expansion.** The words behind an all-caps abbreviation need not be capitalised: "mechanical handling (MH)".

### Headings, capitalisation, italics
- **Capitalisation.** Capitalise only proper nouns, and be consistent. Heading case follows the current drafts (title case in numbered headings): see `VOICE.md`.
- **Italics** for foreign terms (*in situ*), book titles and variables. Never italicise for emphasis inside italic headings.

### Footnotes, references, acknowledgements
- **Footnote syntax.** Footnotes use Pandoc syntax: a marker `[^n]`, and the definition `[^n]: …` as its own paragraph right after its paragraph (MEMORY.md, 2026-12-07). Neither Elsevier guide sets a footnote rule. Footnotes carry sources and side figures, never a step of the method.
- **Citations: author–date**, consistent in every chapter.
  - In text: "(Gullo & Dixon 2021, §4.1)", "(Dhillon 1999, Ch. 8)", or "Gullo and Dixon (2021) show…".
  - Reference list: "Author, A. B. (Year). *Title*. Publisher." Add the edition and the DOI where known.
  - Elsevier only requires consistency and complete elements: authors, title, year, volume or chapter, pages, and the DOI if there is one.
  - The Next page's reference examples did not load, so there is no Elsevier example format to copy.
- **Acknowledgements and funding** go in their own section before the references, never as a title footnote.

### Figures, tables, equations (for `figures/` and `build/`)
- **Figures.**
  - Number figures in order by chapter (Figure 1.1). Every figure has a caption: a short title plus a description, never written on the figure itself. Explain every symbol and abbreviation used.
  - Keep lettering uniform: Arial/Helvetica or Times.
  - File formats:
    - vector drawings: EPS or PDF with fonts embedded;
    - photos: TIFF or JPG at 300 dpi or more;
    - line art: 1000 dpi or more;
    - combined line art and halftone: 500 dpi or more.
  - Never GIF or BMP.
- **Tables.**
  - Tables are editable text, never images. Number them in order (Table 1.1), with notes below the body.
  - No vertical rules and no cell shading.
  - Do not repeat in prose what the table shows.
- **Equations.**
  - Equations are editable text, never images.
  - Use the slash for small fractions (X/Y) and italics for variables.
  - Number displayed equations in order if the text refers to them, e.g. (4.1).

### Manuscript file (only when building for submission, `build/`)
These apply to the submission file, not to the Markdown drafts:
- **Typeface and spacing.** One typeface and size, preferably Times New Roman 12 pt, double-spaced, with continuous line numbers on the left (Food Bioscience).
- **Word files.** Elsevier asks for no justification and no automatic hyphenation. Use one table grid per table. Switch Track Changes off, and spell-check in the chosen variety of English.

## Conflicts with VOICE.md (the author decides; until then VOICE.md wins)

1. **First person.** Food Bioscience bans "I, we, our". VOICE.md requires first person for the author's position and "From the field" boxes, and the author chose "In my estimate" for the 75% figure. **Keep first person.**
2. **Spelling.** Food Bioscience asks for American English unless the author is a native British speaker. The Elsevier Next guide accepts either if consistent. The drafts are in British English. **Keep British until the author decides.**
3. **Plain replacements vs technical terms.** "Critical", "required" and "evaluate" have exact meanings in maintenance and specifications. **The exact term wins** (VOICE.md, "Language").

## Open
- **Generative AI policy.** Neither page states an AI-use policy. Elsevier's publishing ethics page (https://www.elsevier.com/about/policies-and-standards/publishing-ethics) is not yet read. Check it before submission, since this book is drafted with Claude.
- **Book rules.** No book-specific Elsevier author guide has been read yet. If the book goes to Elsevier, its book-author instructions replace the journal rules above.
