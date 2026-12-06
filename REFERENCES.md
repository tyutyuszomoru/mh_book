# REFERENCES.md — Existing literature and how this book relates to it

Use these as references and as a boundary: cite them where they cover a topic, do not rewrite them, and keep this book on the hands-on side (methods, checklists, worked plant examples). Mark anything not yet verified against the actual text with `[CHECK]`.

## Positioning

The existing literature splits into three groups, and none of them gives the end-to-end practical method this book offers:

1. **Maintainability engineering** (systems/defence/product view) — strong on principles and quantitative maintainability requirements, weak on process-plant lifting, transport and cranes.
2. **Process plant layout and design** — covers maintenance access as one layout factor among many, not as a full mechanical handling method.
3. **Standards** (NORSOK, EEMUA) — set requirements and principles, but not the practical workflow: lifting matrix, transport philosophy, preliminary crane capacity, 30/60/90 reviews, as-built review, handling work instructions.

This book's gap: the full life cycle of mechanical handling, from design-for-maintenance philosophy to the instruction in the maintenance operative's hands.

## Maintainability engineering

| Reference | What it covers | Use in this book |
|---|---|---|
| L. J. Gullo, J. Dixon (eds.), *Design for Maintainability*, Wiley, 2021 (ISBN 978-1-119-57851-2) | Maintainability as a systems engineering discipline; program planning, design reviews, quantitative maintainability requirements; references MIL-HDBK-470A. | Ch. 1 (philosophy), §7.1 (philosophy document), Ch. 6 (design reviews). Full text local in `references/` (Ch. 1–17, App. A). |
| B. S. Dhillon, *Engineering Maintainability: How to Design for Reliability and Easy Maintenance*, Gulf, 1999 | Estimation and calculation methods; maintenance engineering vs maintainability engineering. | Ch. 1 definitions; Ch. 2/4 quantification. |
| B. S. Blanchard, D. Verma, E. L. Peterson, *Maintainability: A Key to Effective Serviceability and Maintenance Management*, Wiley (ISBN 978-0-471-59132-0) | Building maintainability into design from the earliest concept stage. | Ch. 1, §7.1. |
| CII (Construction Industry Institute), Design for Maintainability research team publication | Tools for owners to apply design for maintainability on capital projects. | Ch. 1, §7.1 — closest to the plant/EPC context. `[CHECK]` exact title and year. |
| R. F. Stapelberg, *Handbook of Reliability, Availability, Maintainability and Safety in Engineering Design*, Springer | RAMS in engineering design. | Background reference only. |

## Process plant layout and design

| Reference | What it covers | Use in this book |
|---|---|---|
| S. Moran, *Process Plant Layout*, 2nd ed., Elsevier/Butterworth-Heinemann (ISBN 978-0-12-803355-6) | Layout methodologies used by professional designers; based on interviews with over 200 designers; stages of layout design. Includes access for maintenance and equipment removal. | Ch. 1 (layout feedback loop), Ch. 3, Ch. 6. |
| J. C. Mecklenburgh (ed.), *Process Plant Layout*, 1985 | The classic layout text Moran's book updates. | Historical reference, Ch. 1. |
| I. Sutton, *Plant Design and Operations*, Gulf Professional Publishing, 2014 | Design, operation and maintenance of process facilities; includes lifting and human factors. | Ch. 1, Ch. 4. |
| P. Watermeyer, *Handbook for Process Plant Project Engineers*, Professional Engineering Publishing | Process plant projects; design criteria checklist appendix including equipment design features. | Ch. 6 checklists. |
| CCPS, *Guidelines for Safe Process Operations and Maintenance*, AIChE | Plant layout, human factors, maintenance considerations in design, management of change, maintenance information systems. | Ch. 7 (MOC, as-built, CMMS). |

## Standards and regulations

| Reference | What it covers | Use in this book |
|---|---|---|
| NORSOK R-002, *Lifting equipment* (2012) — Annex B, Material handling principles | Requirements for lifting equipment on offshore and petroleum-related land plants; Annex B gives material handling principles. | Ch. 2, 3, 5 — the main normative anchor. |
| NORSOK R-003, *Safe use of lifting equipment* | Defines a material handling plan: moving loads on the installation safely and efficiently, incl. type and number of lifting and transport equipment. | Ch. 3, §7.1; and Ch. 4 to separate it from a lifting plan. |
| NORSOK S-002, *Working environment* | Task-related design requirements for material handling, maintenance and valve handling. | Ch. 1, Ch. 8 (valves). |
| Havtil (Norwegian Ocean Industry Authority), Technical and Operational Regulations §11 | Materials handling and transport routes in onshore facilities; points to NORSOK R-002 Annex B. | Ch. 3. |
| EEMUA Publication 101, *Lifting points* (2nd ed.) | Design, fabrication, types and marking of lifting points on process plant; rated loads. | Ch. 2, Ch. 5, Ch. 8. |
| Machinery Directive 2006/42/EC | European legal basis for lifting equipment. | Context, Ch. 2. |
| NORSOK Z-008, *Criticality analysis for maintenance purposes* | Criticality ranking. | Ch. 2 (frequency/criticality input), Ch. 7. |

## To find / verify

- Any dedicated book on mechanical handling studies for process plants (none found so far — this is the gap the book fills).
- Company or EPC mechanical handling philosophy guidelines that can be cited publicly.
- Exact current editions of the NORSOK standards before citing clause numbers.
- Nouri, *Life Cycle of a Process Plant* — cited in the Ch. 7 brief; confirm author, title, edition. `[CHECK]`
- H. P. Bloch, C. Soares, *Process Plant Machinery* — cited in the Ch. 8 brief; confirm edition. `[CHECK]`
