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
| B. S. Dhillon, *Engineering Maintainability: How to Design for Reliability and Easy Maintenance*, Gulf, 1999 | Maintenance vs maintainability engineering; accessibility, modularisation, interchangeability with checklists and common design errors; manual lifting data; safety (CoG, hoisting points, capacity marking); design reviews; life cycle costing; RCM. US/defence-oriented, imperial units, 1999: cite as argument, not for design values. | Ch. 1 (definitions, Rule 5, cost), Ch. 2 (manual handling, handling as a scored factor), Ch. 3, Ch. 4 (LCC method), Ch. 5, Ch. 6 (review stages, checklists), Ch. 7, Ch. 8. Full text local in `references/` (Ch. 1–12); points mapped in each chapter's `notes.md`. |
| B. S. Blanchard, D. Verma, E. L. Peterson, *Maintainability: A Key to Effective Serviceability and Maintenance Management*, Wiley, 1995 (year from the Gullo & Dixon / Dhillon reference lists, not seen; ISBN 978-0-471-59132-0) | Building maintainability into design from the earliest concept stage. | Ch. 1, §7.1. |
| SAE, *Reliability, Maintainability, and Supportability Guidebook*, Society of Automotive Engineers, 1990 (G-11) [B: from Dhillon 1999, Ch. 1, ref. 5; not read] | Aircraft maintainability factors, incl. the design goal of access to failed parts without removing other parts. | Ch. 1 footnote on Rule 5 (cited through Dhillon). |
| CII RT-142, RS142-1 *Design for Maintainability: Improving Project Return on Investment* (1999) and implementation guidebook IR142-2 | Tools for owners to apply design for maintainability on capital projects. | Ch. 1, §7.1 — closest to the plant/EPC context. Title and year confirmed from the CII page (2026-12-07); guidebook not read. |
| R. F. Stapelberg, *Handbook of Reliability, Availability, Maintainability and Safety in Engineering Design*, Springer | RAMS in engineering design. | Background reference only. |

## Process plant layout and design

| Reference | What it covers | Use in this book |
|---|---|---|
| S. Moran, *Process Plant Layout*, 2nd ed., Elsevier/Butterworth-Heinemann (ISBN 978-0-12-803355-6) | Layout methodologies used by professional designers; based on interviews with over 200 designers; stages of layout design. Includes access for maintenance and equipment removal. | Ch. 1 (layout feedback loop), Ch. 3, Ch. 6. |
| G. B. Barker, *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*, Gulf Professional Publishing, 2017 (ISBN 978-0-12-814653-8) | Plot plans, equipment layout and piping design with maintenance sections per equipment type; a published handling table by item and activity; typical spacing and access dimensions. | Ch. 2 (typical handling device by item, to compare with the matrix), Ch. 3, 4, 5, 8. Full text local in `references/`; points mapped in each chapter's `notes.md`. |
| J. C. Mecklenburgh (ed.), *Process Plant Layout*, 1985 | The classic layout text Moran's book updates. | Historical reference, Ch. 1. |
| I. Sutton, *Plant Design and Operations*, 2nd ed., Gulf Professional Publishing, 2017 (ISBN 978-0-12-812883-1; 1st ed. 2014) | Design, operation and maintenance of process facilities: layout and spacing, cranes and rigging (lift plan triggers), isolation levels and blinds, valve criticality analysis, human factors by project phase, SIMOPs. | Ch. 1, 2 (valve criticality as a published analogue of the matrix), 3, 4, 6, 7, 8 (isolation). Full text local in `references/`; points mapped in each chapter's `notes.md`. |
| M. Stewart, O. T. Lewis, *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*, 1st ed., Gulf Professional Publishing, 2012 (ISBN 978-0-12-397016-9) | Heat exchanger types, selection, inspection, cleaning, bundle removal (extractors, stuck bundles), repair and alteration, for upstream oil and gas. | Ch. 8 (heat exchangers and air coolers), Ch. 3, 4, 5, 7. Full text local in `references/`; points mapped in each chapter's `notes.md`. |
| P. Watermeyer, *Handbook for Process Plant Project Engineers*, Professional Engineering Publishing | Process plant projects; design criteria checklist appendix including equipment design features. | Ch. 6 checklists. |
| R. W. McLeod, *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*, Gulf Professional Publishing, 2015 (ISBN 978-0-12-802421-8) | Human factors engineering in oil and gas design: design-induced error, cost evidence, implementing HFE in capital projects, goal-oriented vs prescriptive requirements, scattered workplace requirements. The author was an oil company's global discipline lead for human factors. | Ch. 1 (CAPEX/OPEX, why it keeps happening, the MH study as the analysis that makes S-002's goal requirement prescriptive), Ch. 6 (reviews), Ch. 7 (design intent, MOC), Ch. 8 (package and flange cases). Full text local in `references/`; points mapped in each chapter's `notes.md`. |
| CCPS, *Guidelines for Safe Process Operations and Maintenance*, AIChE | Plant layout, human factors, maintenance considerations in design, management of change, maintenance information systems. | Ch. 7 (MOC, as-built, CMMS). |

## Standards and regulations

| Reference | What it covers | Use in this book |
|---|---|---|
| NORSOK R-002:2017+AC:2019, *Lifting equipment*, Ed. 3 (consolidated Jan 2022; separate AC:2023). 2012 and 2017 editions withdrawn. Annex B, Material handling principles (content not yet verified) | Requirements for lifting equipment on offshore and petroleum-related land plants; Annex B gives material handling principles. | Ch. 2, 3, 5 — the main normative anchor. |
| NORSOK R-003, *Safe use of lifting equipment* | Edition 4, 8 March 2018 (+AC). Operational code for the safe use of lifting equipment offshore. Whether it defines a "material handling plan" could not be verified from free text (RES 2026-12-08), so the book does not attribute that term to it. | Ch. 3, §7.1; and Ch. 4 to separate it from a lifting plan. |
| NORSOK S-002:2025, *Working environment* (+AC:2026); 2018+AC:2021 withdrawn Dec 2025. **Always state the edition when citing.** The 2025 restructure moved the permanent-access requirement to 6.2.1, added valve access in 7.7 and moved clearances to clause 8. Annex B is now the informative "Packages and machinery". Older sources, e.g. McLeod 2015, quote the 2004 edition (Rev. 4). | Task-related design requirements for material handling, maintenance and valve handling. | Ch. 1, Ch. 8 (valves). |
| Havtil (Norwegian Ocean Industry Authority), Technical and Operational Regulations §11 | Materials handling and transport routes in onshore facilities; points to NORSOK R-002 Annex B. | Ch. 3. |
| EEMUA Publication 101, *Lifting points – a design guide*, Ed. 2, 2013 (ISBN 978 0 85931 195 3) | Design, fabrication, types and marking of lifting points on process plant; rated loads. | Ch. 2, Ch. 5, Ch. 8. |
| Machinery Directive 2006/42/EC | European legal basis for lifting equipment. | Context, Ch. 2. |
| NORSOK Z-008, *Criticality analysis for maintenance purposes* | Criticality ranking. | Ch. 2 (frequency/criticality input), Ch. 7. |

## Added from research (2026-12-07; details and evidence tags in each chapter's `research.md`)

| Reference | What it covers | Use in this book |
|---|---|---|
| Havtil Facilities Regulations §13, §69; Technical and Operational Regulations §11 (with guidance) | Materials handled mechanically "to the extent possible"; guidance points to NORSOK R-002 Annex B; design considerations list. | Ch. 1, 2, 3, 5, 6. |
| Standards Norway (2024). NORSOK R-005:2024, *Sikker bruk av løfte- og transportutstyr på petroleumsanlegg på land* [Safe use of lifting and transport equipment in onshore petroleum plants], Edition 2.0, 20 December 2024 (replaces R-005:2007; English and Norwegian). https://online.standard.no/en/norsok-r-005-2024 | Operational barriers for lifting onshore; harmonised with R-003. Norwegian onshore plants come under the Technical and Operational Regulations §62, which points to R-005 (RES standards pass, ch04 research.md). | Ch. 3, Ch. 4 (lifting plan boundary; jurisdiction-neutral regulatory frame). |
| HSE HSG221, *Technical guidance on the safe use of lifting equipment offshore*, 2nd ed., 2007 | LOLER/PUWER applied offshore; lifting points, runway beams, beam clamps, SWL marking, examination schemes. | Ch. 2, 5, 7. |
| LOLER 1998 (GB) and HSE guidance on thorough examination | 6/12-month examination intervals or examination scheme. | Ch. 2 (inspection cost), Ch. 5, Ch. 7. |
| ASME BTH-1-2023 (stabilized) with ASME B30.20 | Design of below-the-hook lifting devices. | Ch. 5. |
| ABS, *Manual Materials Handling and Safe Lifting* (discussion paper, c. 2015) | Assisted-lifting thresholds (11/20/40 kg); design-stage materials handling study content. Non-mandatory, marine/offshore. | Ch. 2, 3, 6. |
| IOGP Report 376, *Lifting and hoisting recommended practice* (2006, reviewed 2022) | Operational lifting principles (not design). | Ch. 4. |
| IOGP/EI Report 454, *Human factors engineering in projects*, 2nd ed., 2020 | HFE in O&G capital projects. | Ch. 6. |
| IEC 60300-3-10:2025, *Maintainability and maintenance*; IEC 60706-2:2006 | Normative maintainability guidance. | Ch. 1 (definition). |
| HSE COMAH technical measures: lifting operations | Dropped loads on live plant in the safety report; making safe before lifting. | Ch. 4. |
| T. Lenahan, *Turnaround, Shutdown and Outage Management*, Butterworth-Heinemann, 2006, released December 2005 (ISBN 978-0-7506-6787-6 = 0-7506-6787-7; register LE06, full entry below) | Turnaround planning incl. site logistics. | Ch. 3, Ch. 7. |
| E. Bausbacher, R. Hunt, *Process Plant Layout and Piping Design*, PTR Prentice Hall, 1993 (ISBN 978-0-13-138629-7; out of print) | Equipment spacing incl. maintenance clearances. | Ch. 4, Ch. 8. |
| Turton et al., *Analysis, Synthesis, and Design of Chemical Processes* (layout section) | Layout for bundle removal, pump/compressor access, crane access and cost overruns. Edition `[CHECK]`. | Ch. 1, 4, 6, 8. |
| From the Gullo & Dixon / Dhillon reference lists (not read): Barringer & Weber 1996 LCC tutorial; EU-OSHA 2010 maintenance statistics; Holmgren 2006; ASD-TR-61-381 (1961); MIL-STD-1472H (2020); DOE-HDBK-1140-2001 (archived); Dalkey & Helmer 1963 (Delphi) | See chapter `research.md` files. | Various. |
| A. Antonovsky, C. Pollock, L. Straker, "Identification of the human factors contributing to maintenance failures in a petroleum operation", *Human Factors* 56(2):306–321, 2014 (expands HFES 2010 proceedings pp. 1296–1300) | Maintenance failures in oil and gas: incorrect assumptions in 79% of cases, "design and maintenance" in 71% (abstract). Open access. | Ch. 1 (§1.3/1.4 cost of design), Ch. 8. Cite the 2014 journal version. |
| D. Brand, H. Rensink, "Reduce engineering rework, plant life cycle costs", *Hydrocarbon Processing*, Dec. 2002 | HFE at Pernis/Moerdijk: savings in CAPEX, engineering hours and operating cost (figures via McLeod Ch. 5; article body not read). | Ch. 1. |
| M. Curole, D. McCafferty, A. McKinney, OTC paper, 1999 (number unconfirmed; OSTI 483709 is the closest) | HFE in Gulf of Mexico deepwater projects: gas turbine removal 10 → 3½ h; tensioner cylinders. | Ch. 8. Cite via McLeod Ch. 5 until it is found on OnePetro. `[CHECK]` |

## To find / verify

- Any dedicated book on mechanical handling studies for process plants (none found so far — this is the gap the book fills).
- Company or EPC mechanical handling philosophy guidelines that can be cited publicly.
- Exact current editions of the NORSOK standards before citing clause numbers.
- Nouri, *Life Cycle of a Process Plant* — cited in the Ch. 7 brief; confirm author, title, edition. `[CHECK]`
- H. P. Bloch, C. Soares, *Process Plant Machinery* — cited in the Ch. 8 brief; confirm edition. `[CHECK]`

## Author's library (added 2026-12-07)

Books, standards and papers from the author's own library, read by him ("I've read all of them, so they are integral part of my knowledge as maintenance engineer"). Bibliographic data from the copies' front matter (RES, `citations/references-proposals.md`); `[CHECK]` fields still to be confirmed. Standards are the editions of the local copies, mostly superseded: cite with edition and check the current one. "Use in this book" is filled as the extraction (book review method) maps each source to the chapters.

### Maintenance engineering, machinery and shutdowns (wave 1, extraction running)

| Key | Reference |
|---|---|
| DH02 | Dhillon, B. S. (2002). *Engineering Maintenance: A Modern Approach*. Boca Raton: CRC Press. ISBN 1-58716-142-7. |
| IMR | Smith, R. and Mobley, R. K. (2003). *Industrial Machinery Repair: Best Maintenance Practices Pocket Guide*. Amsterdam: Butterworth-Heinemann. ISBN 0-7506-7621-3. `[CHECK: authors as printed]` |
| PM4 | Bloch, H. P. and Geitner, F. K. (1997). *Practical Machinery Management for Process Plants, Vol. 4: Major Process Equipment Maintenance and Repair*. 2nd ed. Houston: Gulf Publishing. ISBN 0-88415-663-X. |
| PM3C | Bloch, H. P. and Geitner, F. K. (2005). *Practical Machinery Management for Process Plants, Vol. 3: Machinery Component Maintenance and Repair*. 3rd ed. Gulf Professional Publishing (Elsevier). ISBN 0-7506-7726-0. |
| PM3B | Bloch, H. P. and Geitner, F. K. (1990). *Practical Machinery Management for Process Plants, Vol. 3: Machinery Component Maintenance and Repair*. 2nd ed. Houston: Gulf Publishing. ISBN 0-87201-781-8. |
| LE06 | Lenahan, T. (2006). *Turnaround, Shutdown and Outage Management: Effective Planning and Step-by-Step Execution of Planned Maintenance Operations*. Oxford: Butterworth-Heinemann. ISBN 0-7506-6787-7. Cited as 2006 (released December 2005; EIC ruling 2026-12-08). |
| LV04 | Levitt, J. (2004). *Managing Maintenance Shutdowns and Outages*. 1st ed. New York: Industrial Press. ISBN 0-8311-3173-X. |

### Maintenance, reliability and related handbooks (wave 2)

| Reference |
|---|
| Buinus, M. (2015). *Design for Maintenance: An Interview Based Survey*. Master thesis (PPU503), School of Innovation, Design and Engineering, Mälardalen University. (Year: author.) |
| Mulder, W., Blok, J., Hoekstra, S. and Kokkeler, F. G. M. (2012). *Design for Maintenance: Guidelines to Enhance Maintainability, Reliability and Supportability of Industrial Products*. Enschede: University of Twente. ISBN 978-94-6190-993-0. |
| McCarthy, D. (2017). *Early Equipment Management (EEM)*. Productivity Press / Routledge. ISBN 978-1-351-64302-3 (ebook). `[CHECK: subtitle]` |
| Mobley, R. K. (2004). *Maintenance Fundamentals*. 2nd ed. Elsevier Butterworth-Heinemann. ISBN 0-7506-7798-8. |
| Mobley, R. K. (1999). *Root Cause Failure Analysis*. Plant Engineering Maintenance Series. Butterworth-Heinemann. ISBN 0-7506-7158-0. |
| Ben-Daya, M., Duffuaa, S. O., Raouf, A., Knezevic, J. and Ait-Kadi, D. (eds) (2009). *Handbook of Maintenance Management and Engineering*. London: Springer. ISBN 978-1-84882-471-3. |
| Smith, R. and Hawkins, B. (2004). *Lean Maintenance: Reduce Costs, Improve Quality, and Increase Market Share*. Elsevier Butterworth-Heinemann. ISBN 0-7506-7779-1. |
| Smith, A. M. and Hinchcliffe, G. R. (2004). *RCM: Gateway to World Class Maintenance*. Elsevier Butterworth-Heinemann. ISBN 0-7506-7461-X. |
| Dhillon, B. S. (2006). *Maintainability, Maintenance, and Reliability for Engineers*. Boca Raton: CRC Press. ISBN 0-8493-7243-7. |
| Hastings, N. A. J. (2010). *Physical Asset Management*. London: Springer. ISBN 978-1-84882-750-9. |
| Calixto, E. (2016). *Gas and Oil Reliability Engineering: Modeling and Analysis*. 2nd ed. Gulf Professional Publishing. ISBN 978-0-12-805427-7. |
| CCPS (1998). *Guidelines for Improving Plant Reliability Through Data Collection and Analysis*. New York: AIChE. ISBN 0-8169-0751-X. `[CHECK: exact title]` |
| Smith, D. J. (2001). *Reliability, Maintainability and Risk*. 6th ed. Butterworth-Heinemann. ISBN 0-7506-5168-7. |
| Antaki, G. A. (2003). *Piping and Pipeline Engineering: Design, Construction, Maintenance, Integrity, and Repair*. New York: Marcel Dekker. ISBN 0-8247-0964-0. |
| Smith, P. and Zappe, R. W. (2004). *Valve Selection Handbook*. 5th ed. Gulf Professional Publishing (Elsevier). ISBN 0-7506-7717-1. |
| Millar, P. McC. *Asset Integrity Management Handbook*. `[CHECK: publisher, year]` |
| *Gasket Handbook*. `[CHECK: issuer, year; poor scan]` |
| Chanter, B. and Swallow, P. (2007). *Building Maintenance Management*. 2nd ed. Oxford: Blackwell. ISBN 978-1-4051-3506-1. |
| Whitaker, J. C. (ed.) (2002). *Electronic Systems Maintenance Handbook*. 2nd ed. Boca Raton: CRC Press. ISBN 0-8493-8354-4. |
| Gupton, G. W. (2002). *HVAC Controls: Operation and Maintenance*. 3rd ed. Fairmont Press / Marcel Dekker. ISBN 0-88173-394-6. |
| *Power Generation Handbook: Selection, Applications, Operation, and Maintenance* (2004). McGraw-Hill. `[CHECK: author (Kiameh?), ISBN]` |
| *Corrosion Engineering Handbook*. 2nd ed. CRC Press, 2006. `[CHECK: editor (Schweitzer?), ISBN]` |
| de Silva, C. W. (2000). *Vibration: Fundamentals and Practice*. Boca Raton: CRC Press. ISBN 0-8493-1808-4. |
| Federmacchine (2008). *Guida alla nuova Direttiva Macchine 2006/42/CE*. Edizione 2008 (Italian). |

### Standards (wave 2; editions as read)

| Reference (edition of the local copy) |
|---|
| BS EN 13306:2010, *Maintenance. Maintenance terminology*. BSI. ISBN 978 0 580 64184 8. (Superseded by EN 13306:2017 `[CHECK]`.) |
| BS EN 15341:2007, *Maintenance. Maintenance key performance indicators*. BSI. (Superseded by EN 15341:2019 `[CHECK]`.) |
| BS EN 60300-1:2003, *Dependability management, Part 1*. BSI. ISBN 0 580 42740 4. (Superseded `[CHECK]`.) |
| BS EN 60300-2:2004, *Dependability management, Part 2*. BSI. ISBN 0 580 43878 3. (Superseded `[CHECK]`.) |
| BSI PAS 55-2:2008, *Asset management, Part 2: Guidelines for the application of PAS 55-1*. ISBN 978 0 580 50976 6. (Withdrawn; replaced by the ISO 55000 series.) |
| ISO 55000:2014, ISO 55001:2014, ISO 55002:2014, *Asset management*. (2024 editions exist `[CHECK]`; the 55001 and 55002 copies are 5 pages, previews only.) |
| ISO 14224:2006 and ISO 14224:2016, *Petroleum, petrochemical and natural gas industries. Collection and exchange of reliability and maintenance data for equipment*. |
| ISO 17359:2002, *Condition monitoring and diagnostics of machines. General guidelines*. (Superseded.) |
| BS EN IEC 60812:2018, *Failure modes and effects analysis (FMEA and FMECA)*. BSI. ISBN 978 0 580 87537 3. |
| MIL-STD-1629A (1980), *Procedures for Performing a Failure Mode, Effects and Criticality Analysis* (with Notices 1 and 2). |
| ASME PCC-1-2019, *Pressure Boundary Bolted Flange Joint Assembly*. ASME. |
| API Std 660, *Shell-and-Tube Heat Exchangers for General Refinery Services*, 2001 edition. (Superseded.) |
| API Std 661, *Air-Cooled Heat Exchangers for General Refinery Services*, 2002 edition. (Superseded.) |
| API 510 (2001 ed.), API 570 (2001 ed.), API RP 572 (2001), API RP 574 (1998), API RP 576 (2000), API RP 580 (2002), API RP 581 (2008; 10-page extract only), API 653 (2001 ed.), API RP 686 (1996). All superseded. |

### Papers and articles (wave 2)

| Reference |
|---|
| Al-Shayea, A. M. (2012). Maintenance capacity planning: determination of maintenance workforce. *Engineering* 4(1), Scientific Research Publishing. `[CHECK: pages]` |
| Tang, Y. C., Hillier, E. and Venås, A. (2011). *Case Study: Development of Pipeline Integrity Management System (PIMS)*. Presentation, Poland, 2 December 2011. `[CHECK: organiser]` |
| Hashem, A.-A. *Oil & Gas Pipeline Design, Maintenance & Repairs*. Lecture slides, Cairo University. `[CHECK: year]` |
| Drumheller, J. (2018). *Fundamentals of Torque-Tension and Coefficient of Friction Testing*. White Paper 21, PCB Piezotronics. |
| TÜV Süddeutschland, *Asset Management and Cost Saving Maintenance Strategy based on Risk-Informed Decision Making*. Vendor presentation. `[CHECK: year]` (Low value: vendor material.) |
| "Smart shutdowns" (article). `[CHECK: author, source, year]` (Poor OCR.) |
