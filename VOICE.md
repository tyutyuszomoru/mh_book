# VOICE.md — Botond's voice and the chapter structure

Every worker reads this before writing a single paragraph. The structure makes the book usable as a reference; the text inside it explains fully. The author wants depth: the book is aimed at the upper end of its page budget (author, 2026-12-06).

## The principle: start from the end

Every chapter, and every major section, opens with **the output**: what the reader will have in hand at the end. Only then do we say why it matters and how to get there. A reader who stops after the first page should still know what to produce.

Top-down applies at every level: the chapter opens with the result, each section opens with its conclusion, and each paragraph opens with its point. Background and reasoning come after, never before.

## Chapter template

| # | Section | What goes in it | Length |
|---|---------|-----------------|--------|
| 1 | **Where we end up** | The deliverable, shown, not described: the filled lifting matrix, the transport route sketch, the 60% checklist, the handling work instruction. A table, figure or sample page. | 1 page |
| 2 | **The rule** | The chapter in one or two sentences the reader can quote in a meeting. E.g. *"If it needs maintenance, it needs a way out. Decide the way out before you decide the layout."* | 2 lines |
| 3 | **Why bother** | The failure that happens without it. One real-world story (Mondeo bulb, the pump that can't come out of the skid, the crane that doesn't fit). | ½–1 page |
| 4 | **How we get there** | The method as numbered steps. Each step: what you do, what you need, what you produce. | Bulk of the chapter |
| 5 | **On site** | A worked plant example run through the steps, with real-looking numbers. | 1–3 pages |
| 6 | **Traps** | The mistakes practitioners actually make. Short, blunt bullets. | ½ page |
| 7 | **Back to the drawing board** | What this chapter feeds back to layout, piping, instrumentation and skid design while the design can still change. Every chapter has this. | ½ page |
| 8 | **Checklist** | A boxed checklist the reader can photocopy and use. | ½ page |
| 9 | **Takeaways** | The chapter's main talking points, 6–10 bullets. Read on their own, the takeaway pages of the book work like a slide deck of the subject (see below). | ½ page |

Sections are fixed in order and name across all chapters so the book is usable as a reference: a reader who wants only checklists, or only "On site" examples, can flip straight to them.

Chapter 8 (item types) uses a shorter version of the template per item type: **Where we end up → The rule → How we get there → Traps → Checklist**, with one set of **Takeaways** for the whole chapter.

## Takeaways (section 9)

The last half page of every chapter. A reader who reads only the takeaway pages should get the book's argument, the way a slide deck gives a talk.

- 6–10 bullets. Each is one complete statement, in bold, that the reader could put on a slide, followed by at most one plain sentence of support.
- Each bullet stands alone: no "as shown above", no cross-references, no terms that are not defined in the bullet itself.
- They are talking points, not tasks. The checklist says what to check; the takeaways say what to remember and what to argue in a meeting.
- The first bullet restates the output; the last bullet is the loopback to design.
- Nothing new: every takeaway is already in the chapter.

## The author's position

The book is written by someone who did the work with his own hands first: thousands of maintenance interventions on site, then a move into maintenance engineering. That path is the book's authority. The reader should feel the person who has unbolted the flange is now the one drawing it.

- **From the field.** Short anecdotes from his own interventions, told in first person singular ("I", "we had to…"). They make a point relatable; they never replace the method.
- **Where they go.** "Why bother" carries the main story. Elsewhere, at most one or two short anecdotes per chapter, set as a boxed aside headed **From the field**, so a reader can find them or skip them. 3–6 sentences each: what happened, what it cost, what the design should have done.
- **Only his.** Anecdotes come from the author. Claude never invents one; the plan marks a slot `[ASK: anecdote]` and the author fills it. Anonymise sites, clients and people.

## The voice

Drawn from how Botond explains the subject. Keep it; do not sand it into textbook prose.

- **Practitioner talking to a colleague.** "I" for his own experience, "we" for the design team ("we design", "we check"), "you" for the reader. Experience, not theory.
- **Everyday analogies first, plant second.** The headlight bulb, the mixer lid (no brand or model names). A familiar object makes the principle obvious, then the plant example makes it real.
- **Firm lines, stated plainly.** "This is not a lifting plan." "Piping does not get removed." Say the rule, then justify it. No hedging.
- **Distinctions matter.** Name what something is *not* when it is commonly confused (lifting plan vs preliminary lifting capacity calculation; model review vs "3D" review; philosophy vs matrix).
- **His own terms.** Under sky, transfer point, as-planned / as-built mechanical handling, handling work instruction. Use them consistently and define each once.
- **Cost and safety in the same breath.** Every choice is judged as safe, efficient and economic together.
- **Judgement made measurable.** Where an expert would "just know", show how that judgement becomes a score or parameter (the book's signature angle).

## Language

Easy to read, technically exact, written by an educated engineer.

- **Plain English.** Short sentences (aim for under 20 words), active voice, common words for everything that is not a technical term. A reader whose first language is not English should follow it without a dictionary.
- **Technical words, always.** Use the correct trade term and use it the same way every time: *isolate*, *blind*, *spool*, *nozzle load*, *laydown area*, *lifting beam*, *trunnion*. Never swap a precise term for a vague everyday one ("take off" for *remove*, "thing" for *item*), and never vary it for style.
- **No literary words.** Avoid words that decorate instead of inform: *paramount*, *myriad*, *plethora*, *delve*, *tapestry*, *crucial*, *pivotal*, *robust* (unless as a defined property), *seamless*, *journey*, *landscape*, *navigate* (unless a route), *leverage* (unless a lever). No metaphors where a plant example will do; no rhetorical questions in the body text.
- **Educated, not casual.** Complete sentences, correct grammar, no slang, no exclamation marks.
- **Not conversational** (author, 2026-12-07). No questions and answers, no rhetorical questions, no imperatives such as "Take a…"; use "Consider…" or state the case. Slightly more technical register: precise trade terms (working radius, positive isolation, general arrangement drawing) over everyday phrasing. Anecdotes in the From the field boxes keep the author's first person.

## Depth and style model: Gullo & Dixon

The author takes Gullo & Dixon, *Design for Maintainability* (2021, `references/`), as the style model for depth and structure, not only as a source. Measured on their Ch. 1–5: median paragraph about 100 words, 23 words per sentence, a numbered heading every one to two pages. Take from them:

- **Full explanation.** Every rule is explained: what it means, why it exists, what happens without it, and an example. A rule stated without its reasoning is not finished.
- **Paragraphs of 80–130 words**, one idea each, developed in 4–7 sentences. Short paragraphs are allowed for emphasis, not as the default.
- **Numbered headings.** Sections numbered by chapter (1.1, 1.2 …), steps and sub-topics one level down (1.4.1, 1.4.2 …), so the reader can cite and cross-reference them.
- **Each item gets its own sub-section** when a list introduces several factors or steps, as Gullo & Dixon do with their eight factors.
- **Everyday examples next to the technical ones**, as they use the light bulb and the bicycle tyre. We already do this (Mondeo, KitchenAid); keep doing it.
- **Benefits and consequences spelled out**: time, cost, safety, downtime.
- **Sources cited in the text** where the literature covers a point.

Do not take from them:

- The detached third person ("The designer should…"). We keep "I", "we" and "you".
- Long sentences. Keep the average around 20 words; the language rules above still apply.
- Their text. Cite, never copy (`CLAUDE.md`).

## Discipline rules (still apply)

- No padding: every added sentence carries content (a reason, a consequence, an example, a number, a distinction). Length comes from depth, not from repetition.
- No paragraph merely repeats what a table or figure shows; the text explains what the figure cannot (why, how to use it, what it is not).
- Say each thing once in full; elsewhere cross-reference ("see 2.4, the lifting matrix").
- Cut throat-clearing openings ("It is important to note that…", "In today's world…").
- New claims added for depth follow the facts rule: the author's, a cited source, or `[CHECK]`.

## Finding the voice (process)

The profile above is a first draft. Refine it with the author:

1. The author dictates or writes one section freely, as long as he likes.
2. The worker edits it into the template and tightens it, without changing his terms, analogies or firm statements.
3. The author marks what sounds like him and what doesn't. The worker records the findings under "Voice notes" in `MEMORY.md`.
4. Repeat for the first two or three sections of Chapter 1; after that the voice notes guide every chapter.
