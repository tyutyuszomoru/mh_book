<!-- p:p001 -->
# 2 The Lifting Matrix

<!-- p:p002 -->
Two parts of the same weight can deserve opposite handling solutions. A 300 kg basket strainer cover opened every 3 months and a 300 kg valve removed once in the life of the plant weigh the same, and a layout drawing shows them as two similar boxes. Over a plant life of 25 years the cover is lifted 100 times and the valve once. A permanent davit over the cover pays for itself; the same davit over the valve is steel that is examined every year and almost never used. Weight tells the designer how hard a single lift is. Only weight and frequency together tell how much a part deserves to have its lift designed in.

<!-- p:p003 -->
Chapter 1 set the floor: every item that needs maintenance has a way out, whatever its frequency. This chapter decides what that way out is made of. It turns the judgement that an experienced maintenance engineer makes almost by instinct, "this needs a monorail", "a beam clamp will do", "bring a crane at the shutdown", into a method that a project team can apply part by part, record, check and revise. It is the first place in this book where expert judgement is turned into numbers, and the method set out here is reused for crane operations in Chapter 4.

<!-- p:p004 -->
## 2.1 The Lifting Matrix

<!-- p:p005 -->
**Figure 2.1 — Zone grid** (weight band × removal frequency band → handling class)

<!-- p:p006 -->
| Weight band | F1: under 1 year | F2: from 1 up to 2 years | F3: over 2 up to 5 years | F4: at the plant's shutdown cycle |
|---|---|---|---|---|
| **W1** below 25 kg | A1 | A1 | A1 | A1 |
| **W2** 25 kg to 40 kg | **C1**, B | A2, B | A2 | A2 |
| **W3** above 40 kg to 1.5 t | **C**, B | **C**, B, D | B (C where structure exists) | B, D |
| **W4** above 1.5 t to 3.5 t | **C**, D | **C**, D | C, D | D |
| **W5** above 3.5 t to 5 t | **C2, C4**, D | **C2 / C4**, D | D | D |
| **W6** above 5 t | **C4**, D, E | **C4**, D, E | D, E | D, E |

<!-- p:p007 -->
*Illustrative values; each project sets its own grid (§2.3.8). Each cell lists the candidate classes. Bold: a permanent lifting device is a candidate. A: manual handling. B: mobile or portable lifting. C: dedicated lifting device (C1 fixed lifting point, C2 monorail, C3 davit or jib crane, C4 overhead travelling crane). D: mobile crane. E: several cranes. The ranking of methods (§2.3.6) orders the candidates, the site constraints (§2.3.7) remove those the location cannot accommodate, and the method is selected by frequency (§2.3.8): for frequent removals (band F1) where a device is needed (above W1), a fixed device where the site allows one; otherwise the highest-ranked remaining method.*

<!-- p:p008 -->
**Figure 2.2 — Lifting matrix, extract** (onshore pump and exchanger area, design stage; values illustrative)

<!-- p:p009 -->
| Tag | Removable equipment part | Weight to consider | Removal frequency | Zone | Routine / shutdown | Site constraints | Selected method | Conditions | Inspection burden |
|---|---|---|---|---|---|---|---|---|---|
| F-202 | Filter cover | 60 kg (vendor) | 6 months | W3-F1 | Routine | Grade access, no steel above | C3 davit on filter | Davit socket on vessel; swing clear of inlet line | Davit and hoist, periodic examination |
| F-202 | Filter element | 15 kg (vendor) | 6 months | W1-F1 | Routine | Element at 1.1 m above grade | A1 manual | Lifting handle on element | None |
| P-201A | Pump motor | 450 kg (estimate) | 2 years | W3-F2 | Routine | Under pipe rack: transverse beam of lowest tier above pump axis, underside 4.70 m above grade; 12 in line at 3.0 m crosses travel path to rack edge | C1 fixed lifting point + transport trolley | Padeye on that beam, positioned so that each part hangs plumb (one shared or two [CHECK: author (D16)]), rated for the heavier part it serves together with the hoist and the rigging, and not below the hoist's rating (Structural); Eq. 2.4: 2.75 m needed, 4.30 m available; trolley route to rack edge | Padeye, periodic examination |
| P-201A | Pump bearing housing and rotor (back pull-out) | 700 kg (estimate) | 5 years | W3-F3 | Routine | As above | C1 (the motor's padeye, or a second one [CHECK: author (D16)]) + trolley | Padeye rated for the heavier part together with the hoist and the rigging, and not below the hoist's rating | Shared with motor, or its own padeye [CHECK: author (D16)] |
| FV-203 | Control valve 6 in | 180 kg (estimate) | 5 years | W3-F3 | Routine | Platform steel 2.5 m above valve | C1 fixed lifting point and chain hoist | Padeye on platform beam above valve, rated for the load together with the hoist and the rigging, and not below the hoist's rating (Structural); two-point rigging (offset centre of gravity) | Padeye, periodic examination |
| PSV-204 | Safety valve on platform at 12 m | 95 kg (vendor) | 2 years | W3-F2 | Routine | Platform edge, under sky | C3 davit at platform edge | Gate in the handrail; barriered drop zone at grade | Davit and hoist, periodic examination |
| E-205 | Channel cover | 1.2 t (vendor) | Shutdown | W3-F4 | Shutdown | Crane staging on access road | D1 mobile crane | Staging within working radius (Ch. 4) | Crane owner's |
| E-205 | Tube bundle | 9 t (vendor) | Shutdown | W6-F4 | Shutdown | Pull space 8.7 m (Chapter 8, Eq. 8.1), crane staging on road | D1 mobile crane + bundle extractor | Pull space kept clear; staging (Ch. 4) | Crane owner's |

<!-- p:p010 -->
Figure 2.2 is the output of this chapter: a table that records, for every removable equipment part of a unit, how it is lifted and why. It is a decision record, not a calculation. Each line starts with the part and its two measured inputs, weight and removal frequency, which place it in a zone of the grid in Figure 2.1. The zone gives a starting point, not an answer. The site constraints column then records what the location allows. For a frequent removal (band F1, more than once a year) where a device is needed (above W1), the selected method is a fixed device wherever the site permits one; otherwise it is the highest-ranked candidate of the zone that the site permits.

<!-- p:p148 -->
Every selection carries its conditions, the things that must be true on the drawings for the method to work, and the inspection burden that the chosen device brings for the life of the plant.

<!-- p:p011 -->
The matrix is read from left to right. A line on which the selected method differs from the class in the grid is not an error; the site constraints column explains why. The pump motor P-201A is an example: its zone makes a dedicated device a candidate and the ranking puts a monorail first, but a 12 in line under the pipe rack leaves no room for one, so the next-ranked method that the site allows, a fixed lifting point on the lowest tier of the rack with a transport trolley, takes its place. Section 2.4 runs this unit through the method in full.

<!-- p:p140 -->
The thresholds that build the grid are not universal. They are set once per project and written into the Mechanical Handling Philosophy (§7.1), and the matrix itself is revised at every model review (Chapter 6) as weights, frequencies and layout change.

<!-- p:p013 -->
> *Weight and frequency decide how much handling a part deserves. The site decides which solution is possible.*

<!-- p:p014 -->
## 2.2 Why Bother

<!-- p:p016 -->
**Selection by habit.** Without a matrix, the lifting method is chosen item by item, by habit or by precedent. The designer repeats what was installed on the last project, the vendor offers what it usually supplies, and the decision is never written down.

<!-- p:p114 -->
Two opposite errors follow. In the first, a permanent device is installed where a portable one would do: a monorail over a valve that is removed once in 20 years, or a davit on a vessel whose cover is never opened between shutdowns. In the second, nothing is provided where a permanent solution was needed: a filter cover opened every 3 months with no lifting point above it. The first error wastes money for the life of the plant. The second wastes money as well, and it also costs safety, because at every intervention the maintenance operatives improvise the lift.

<!-- p:p017 -->
An improvised lift is a lift that nobody designed. A chain hoist hung from a pipe because there was no beam, a sling around a handrail, a part rolled by hand because the trolley could not reach it: none of these appear on any drawing, and all of them are the predictable result of a removal that was never planned. A lifting matrix does not remove the need for competent rigging on the day. It removes the reason for improvising, because the lifting method, its lifting point and its conditions were decided on the drawing board, where the decision cost a line in a table.

<!-- p:p155 -->
**What a study without a matrix looks like.** Handling studies written without a matrix show the result on their own pages. In one such study, a 270 kg lube oil pump moved on a trolley carries a heavy-crane class, while a 31 t filter whose only handled part is its cover carries a portable class: the class follows neither the part nor a stated rule. The same study defines "handling thresholds" but gives no threshold table beyond 25 kg, and one section asks for a permanent lifting device for every component over 25 kg while its item sheets lift most parts with mobile cranes [CHECK: author (D24)].

<!-- p:p187 -->
Weight fields in the same study hold the weight of the whole item where only one part is lifted, so the class cannot be checked against the load. Another study has no matrix at all: its handling problems appear as dismantling steps in a procedure, never as findings that could change the design [CHECK: author (D24)].

<!-- p:p019 -->
**The cost that does not show at design stage.** A fixed lifting device is bought once and inspected for the life of the plant. Every monorail, davit, padeye and overhead crane is lifting equipment, and lifting equipment is subject to periodic thorough examination by a competent person, with certification, records and access for the inspector. In Great Britain, for example, the Lifting Operations and Lifting Equipment Regulations 1998 (LOLER) require a thorough examination at least every 12 months for lifting equipment, and at least every 6 months for lifting accessories and for equipment that lifts people, unless a competent person draws up an examination scheme that sets other intervals.[^1]

<!-- p:p020 -->
[^1]: Health and Safety Executive (2024), *Thorough examinations and inspections of lifting equipment* (guidance on LOLER 1998, regulation 9; updated 29 October 2024). The intervals apply in Great Britain; other jurisdictions set their own. Inspection and certification of each device type are covered in Chapter 5.

<!-- p:p021 -->
The examination is a recurring operating expenditure (OPEX) item that does not appear in the capital expenditure (CAPEX) estimate. A device installed where it is not needed is therefore paid for many times: once when it is bought, once when its supporting structure is designed and built, and again at every examination for the life of the plant. A device used several times a year earns its examinations. A device examined every 12 months and used once in 20 years is examined 20 times for every lift it performs. For this reason the lifting matrix counts the inspection burden as part of the cost of every method (§2.3.6, Eq. 2.2), and records it against every selection in the last column of Figure 2.2.

<!-- p:p023 -->
**Weight alone is not enough.** A device chosen by weight alone is chosen for one lift, not for the life of the plant. A cover opened every 6 months and a cover opened once in 10 years weigh the same and receive the same device, although one is lifted 20 times for every lift of the other. The published layout practice works this way: it assigns a handling device by item type and activity, with weight only as a cut-off (Barker 2017, §3.7).

<!-- p:p188 -->
Frequency appears in the literature for access, not for lifting. Valves used more than once every 6 months can be treated as critical and given permanent access (Sutton 2017, Ch. 16),[^2] and NORSOK S-002 makes access permanent "[w]here frequent access is necessary or easy access is critical" (2004 edition, as quoted by McLeod 2015, Ch. 21). The lifting matrix applies this logic to lifting.

<!-- p:p025 -->
[^2]: Sutton's text lists these valves as ones that "can also be treated as being" critical, with the category word implied. The 6-month line is Sutton's threshold for valve access, not a rule of this book. NORSOK S-002 was revised in 2025 and its clause on permanent access rewritten; the 2004 wording is quoted here as McLeod gives it.

<!-- p:p026 -->
## 2.3 How We Get There

<!-- p:p027 -->
The method has 8 steps. The first is done for every part: list the removable equipment parts with their weight and frequency. Steps 2 to 6 are done once per project: set the weight bands, set the frequency bands, build the zone grid, define the method classes and rank them. Their results are project data, agreed with the client and written into the Mechanical Handling Philosophy (§7.1). Steps 7 and 8 are again done for every part: record the site constraints, then select the method and state its conditions. The grid and the ranking are therefore built once and used many times, while the site constraints are checked part by part in the model. Each step is described below with what is done, what is needed and what is produced.

<!-- p:p028 -->
### 2.3.1 Step 1: List the Removable Equipment Parts

<!-- p:p156 -->
**What enters the matrix.** For every item, the first question is whether the work is done where the item stands, or the part is taken away to a workshop or a bench with the right tools. A part enters the lifting matrix when it is taken away, or when it must be moved even for work in place: when one person cannot handle it, when the design gives it no handling solution, when the maintenance cannot be done in place, or when doing it in place carries more risk than moving it. Some items stay out, and the study says so in its scope: equipment outside the battery limits, items replaced whole by design, such as disposable filter cartridges, and one-off modification lifts, which have their own risk assessment [CHECK: author (D27)].

<!-- p:p029 -->
**The part, not the equipment.** The matrix is filled per removable equipment part, not per equipment tag. A pump set is not removed as one unit on every intervention: the motor, the bearing housing with the rotor, the mechanical seal and the complete set are separate removals, with different weights and different frequencies. A shell-and-tube exchanger has a channel cover, a shell cover and a tube bundle, each with its own handling need.

<!-- p:p116 -->
The lifting matrix works on the removable equipment part, defined in §1.3: whatever is detached and moved as one load during a maintenance task. Each part is one line of the matrix, with its own weight, its own removal frequency and its own handling method, even where several parts belong to one tag. The list of removable equipment parts comes from the maintenance method of every item (Chapter 1, Rule 1). Typical removable equipment parts per item type are given in Chapter 8.

<!-- p:p154 -->
**The phases the matrix serves.** In the 7 phases of a maintenance activity (§1.1.5, Table 1.1), the lifting matrix selects the method for phase 3, lifting, transportation and storage (LTS), which takes the part out to its laydown zone. The same method serves phase 5, storage, transportation and lifting (STL), which brings the part back along the same route in reverse order. The handling steps derived for a part are therefore listed by phase: the set-up of devices in phase 1, the lifts and moves out in phase 3, and their mirror in phase 5. Phase 4, the maintenance itself, is not part of the matrix.

<!-- p:p030 -->
**The weight to consider.** Early in design, the weight of a part is an estimate: a catalogue value, the weight of a similar part on a previous project, or an indicative table. Later it becomes vendor data. The matrix records which of the two it is, with a reference to the datasheet or drawing it comes from; a weight without a source is an open item, not a value. Every estimate is replaced when the vendor data arrive. Until then, an estimated weight carries the contingency that the project states in its Mechanical Handling Philosophy [CHECK: author, contingency on estimated weights (D25)].

<!-- p:p117 -->
The weight is written down and not left to judgement in the field, because people misjudge weight: compact objects are underestimated and bulky ones overestimated (Dhillon 1999, Ch. 7). The weight to consider is the weight of the heaviest piece actually lifted, named in the matrix, and not the weight of the equipment. A heavy-duty gas turbine is opened in place: its upper casing and its rotor are lifted, not the package [CHECK: author (D64)], so the matrix carries those two lifts and not the package weight. The weight includes whatever is lifted with the part, such as a coupling half, a baseplate section or a valve actuator.

<!-- p:p031 -->
**Dimensions and centre of gravity.** Size and the position of the centre of gravity matter as much as weight. A long, light part may need two lifting points; a part with an offset centre of gravity, such as a valve with its actuator, hangs at an angle from a single hook unless it is rigged for it. Dimensions also decide whether the part passes along its route and through openings to the laydown zone (Chapter 3). The matrix therefore records the overall dimensions next to the weight, and notes an offset centre of gravity where it affects the choice of method.

<!-- p:p032 -->
**What Step 1 produces.** A list of removable equipment parts per unit or module, each with its tag, a description, the weight to consider with its source, the dimensions and the removal frequency (Step 3). It forms the left-hand columns of the lifting matrix.

<!-- p:p033 -->
### 2.3.2 Step 2: Weight Bands, Dimension 1

<!-- p:p034 -->
**My bands.** I band weight as follows. Below 25 kg, a part is a manual handling job for a single person. From 25 kg to 40 kg, it can be handled by two persons over a short range, such as a horizontal move onto a trolley; the American Bureau of Shipping (ABS) places its two-person lift in a similar range, 20–40 kg (ABS n.d.). Above 40 kg, lifting devices are used. Up to 1.5 t there are many options; above 1.5 t the lifting devices start to grow. Above 3.5 t the choice is limited to monorails of that capacity or an overhead travelling crane, and above 5 t only cranes are an option.

<!-- p:p113 -->
The options in the band from 40 kg to 1.5 t include chain hoists on fixed lifting points, beam clamps at prepared positions, portable davits, A-frames and floor cranes (Table 2.4). Above 1.5 t, the growth of the devices shows in their own weight, in the structure that carries them and in the space they need.

<!-- p:p035 -->
**Table 2.1 — Weight bands**

<!-- p:p036 -->
| Band | Weight to consider | What it means for handling |
|---|---|---|
| W1 | below 25 kg | Manual handling, one person |
| W2 | 25 kg to 40 kg | Manual handling, two persons, short range only |
| W3 | above 40 kg to 1.5 t | Lifting device; widest choice of portable and permanent devices |
| W4 | above 1.5 t to 3.5 t | Lifting device; devices and supporting structures grow |
| W5 | above 3.5 t to 5 t | Monorail of that capacity or overhead travelling crane |
| W6 | above 5 t | Crane only (overhead travelling crane or mobile crane) |

<!-- p:p118 -->
*Band W1 is below 25 kg, so a part of exactly 25 kg is in W2. Each band from W2 upwards includes its upper limit: a part of exactly 40 kg is in W2, a part of 41 kg in W3.*

<!-- p:p037 -->
Each boundary marks a change in the kind of solution, not only in its size. At 25 kg the task changes from one person to two, and at 40 kg from people to devices. From 1.5 t upwards the range of suitable device types narrows, until above 5 t only cranes remain. A part that sits just above a boundary can therefore be a design opportunity. Where the part can be split into two lifts, for example by separating a motor from its pump before either is lifted, each lift may fall into a lower band, with a wider choice of method.

<!-- p:p038 -->
**Other published bands.** The bands above are mine. Other authors and bodies draw the lines differently, and the differences are instructive. Table 2.2 sets the main published values side by side. They are listed for comparison, each with what it is; none of them replaces the project's own bands or the manual handling law that applies at the site.

<!-- p:p039 -->
**Table 2.2 — Published handling thresholds compared**

<!-- p:p040 -->
| Source | What it is | Thresholds | Frequency used |
|---|---|---|---|
| American Bureau of Shipping (ABS), *Manual Materials Handling and Safe Lifting* (n.d.) | Non-mandatory discussion paper, marine and offshore, North American population | Assisted lifting device above 11 kg placed above 1525 mm or supported during removal, above 20 kg if bulky, and for any load above 40 kg; 20–40 kg as a two-person lift | No (frequency is an input to the handling study it recommends) |
| Dhillon (1999), Ch. 5 checklist, from a 1972 US Department of Defense design handbook | Maintainability design checklist, military equipment, imperial units | Units heavier than 25 lb (about 11 kg) located within normal reach | No |
| Dhillon (1999), Ch. 4, Table 4.15, from electronics maintainability allocation | Handling factor for allocation of repair time | Simple, one person: factor 1; difficult, two persons: factor 3 | No |
| Barker (2017), §3.6 | Layout designer's practice table, US units with metric; no basis given | Small components up to 300 lb (135 kg) manual or hoist trestle; hoist trestle up to 2000 lb (900 kg) for exchanger covers and open-installation motors | No |
| Sutton (2017), Ch. 16 | Valve criticality analysis, for access | Valves used more than once every 6 months can be treated as critical: permanent access | Yes (for access) |
| NORSOK S-002 (2004 edition, as quoted by McLeod 2015, Ch. 21) | Norwegian working environment standard | Permanent access where access is frequent or critical | Yes (for access) |

<!-- p:p041 -->
The table shows three things. The lower thresholds agree closely. The ABS paper asks for an assisted lifting device above 11 kg when the load is placed above 1525 mm or supported during removal, and the checklist reproduced by Dhillon, from a 1972 US military handbook, puts units over 25 lb, about 11 kg, within normal reach. The one-person band of Table 2.1 reaches higher, to just below 25 kg; the lower published values apply to loads placed high, supported during removal or out of normal reach, and height and posture are treated separately below. The layout literature sets its "manual" cut-off far above any ergonomic limit, without saying how many persons are meant (Barker 2017, §3.7). And only the access literature uses frequency.

<!-- p:p042 -->
**Manual handling limits.** Band W1 is based on ISO 11228-1:2021, the ergonomic standard for manual lifting, lowering and carrying. The standard caps the reference mass at 25 kg and requires the mass to decrease from that value as the frequency of lifting increases (ISO 11228-1:2021, 4.2.3.2). The 25 kg value applies to men aged 20 to 45. For women aged 20 to 45 and for men under 20 or over 45, the standard gives 20 kg; for women under 20 or over 45, it gives 15 kg (ISO 11228-1:2021, Table 3). The W1 limit of this book, below 25 kg, is therefore the upper value of the standard. It is not a value for every person or for every frequency of lifting.

<!-- p:p149 -->
Other sources are mentioned for reference only. The UK Health and Safety Executive (HSE) gives risk filter values for manual handling and states that they are not safe limits (HSE 2020). Sutton points to the Revised Lifting Equation of 1994 of the US National Institute for Occupational Safety and Health (NIOSH) (Sutton 2017, Ch. 15). EN 1005-2 covers the manual handling of machinery and its component parts. ISO 45001 is a management system standard (ISO 45001:2018); the mass limits of this book are taken from ISO 11228-1, as set out above. Whether a manual task in bands W1 and W2 is acceptable at a site is checked against the national regulation and the site's risk assessment.

<!-- p:p043 -->
**Height and posture.** A manual limit is not a single number. It falls as the lift moves away from waist height, as the body twists and as headroom is reduced (Dhillon 1999, Ch. 6, Table 6.2; ABS n.d.). A part that is light enough at waist height can be too heavy at shoulder height, over a rail or in a cramped space. For the lifting matrix, a project may therefore move a part into a higher weight band when it must be lifted above shoulder height, reached over a platform rail or handled in a confined space. Where this is done, the matrix records the reason in the site constraints column.

<!-- p:p044 -->
### 2.3.3 Step 3: Frequency Bands, Dimension 2

<!-- p:p045 -->
**My bands.** Frequency, the second dimension, is banded by how often the part is removed. More than once a year is frequent (band F1), the only band that the book calls frequent. From once a year up to every 2 years is the next band, and over 2 up to every 5 years the third. The last band holds the parts that are removed only at shutdowns (also called turnarounds), and its interval is the shutdown cycle of the plant. Shutdown cycles differ from plant to plant, from 5 years to 15. A part removed less often than every 5 years but outside a shutdown falls between the bands [CHECK: author, band for intervals over 5 years outside shutdown (D18)]. Table 2.3 gives the bands.

<!-- p:p046 -->
**Table 2.3 — Removal frequency bands**

<!-- p:p047 -->
| Band | Removal frequency | Typical removable equipment parts (examples only) |
|---|---|---|
| F1 | Interval under 1 year (more than once a year) | Filter covers and elements, strainer baskets |
| F2 | Interval from 1 up to 2 years | Pump motors and pump sets, safety valves on a short test interval |
| F3 | Interval over 2 up to 5 years | Pump rotors, control valves, safety valves on a long test interval |
| F4 | At the plant's shutdown cycle | Exchanger bundles and covers, column and vessel internals, catalyst |

<!-- p:p121 -->
*Intervals between removals: a part removed exactly once a year or exactly every 2 years is in F2, a part removed every 3 years in F3. Band F4 holds parts removed only at shutdowns, whatever the plant's shutdown cycle.*

<!-- p:p048 -->
The examples show how parts typically fall; the real frequency of a part comes from the client's maintenance strategy and from vendor data, and typical frequencies per item type are given in Chapter 8. The bands are broad on purpose. A removal frequency known at design stage is an estimate, and a scale finer than the estimate would suggest a precision that does not exist. Four bands are enough to separate the parts that justify a permanent device from those that do not, and to separate routine work from shutdown work.

<!-- p:p049 -->
**Where frequency comes from.** Removal frequency is client territory (Chapter 1, Rule 2). It follows from the operator's maintenance strategy: preventive maintenance at fixed intervals, condition-based maintenance, the results of a reliability-centred maintenance (RCM) analysis, vendor recommendations and operating experience from similar plants. Hard-time tasks, removals at fixed intervals of age or usage, give the most reliable frequencies (Dhillon 1999, Ch. 9); for condition-based tasks, the frequency is the expected average, and it is an estimate. Where the client has not yet given a frequency, the study uses a default per item type, records it as an assumption, and replaces it when the client or vendor data are known.

<!-- p:p157 -->
**Which frequency is recorded.** The frequency in the matrix is that of the preventive maintenance task that removes the part, usually its main overhaul. Minor tasks that need no dismantling or handling do not count, and unplanned repairs are not predicted. A part with no maintenance task of its own, such as a manual valve next to a pump, takes the frequency of the task that removes it: the overhaul of its parent item or an unplanned repair. Where several parts are removed in one job, each keeps its own line with its own frequency, and the combined job is checked separately (§2.3.8).

<!-- p:p050 -->
**Routine or shutdown.** The last band is where the lifting matrix meets shutdown work, and shutdowns are a different kind of maintenance. The matrix therefore marks every line as routine or shutdown (Figure 2.2) [ASK: author to confirm (2.1)]. A part removed only at shutdowns is handled under the shutdown handling procedure, which is an input document to the shutdown project (Chapter 7). Shutdowns are run as projects and not from the computerised maintenance management system (CMMS), and they bring their own cranes, rigging crews and resources to site.

<!-- p:p122 -->
This can change the economics of the lift. Where a mobile crane is on site for the whole shutdown, one more lift adds little cost, and a permanent device for a part in band F4 has to be justified against that. A part in band F1 or F2 is handled by the maintenance organisation as routine work, with whatever is permanently on site.

<!-- p:p051 -->
### 2.3.4 Step 4: The Zone Grid

<!-- p:p052 -->
**From two dimensions to a zone.** The weight band and the frequency band of a part together give its **zone**, written as the two codes joined: a pump motor of 450 kg removed every two years is in zone W3-F2. The zone is the score of the lifting matrix. It answers two questions: whether the task needs mechanical handling at all, and whether a permanent lifting device is a candidate. The grid in Figure 2.1 assigns candidate handling classes to every zone. The grid is project data, set once per project (§2.3.8), and Figure 2.1 is an illustration of one.

<!-- p:p053 -->
**Why a zone and not a product.** Many scoring methods, including some risk assessments, multiply two scores into one number. The lifting matrix deliberately keeps the two codes. A product of 6 can come from a heavy part removed rarely or from a light part removed often, and those two parts need opposite solutions: the first a crane at the shutdown, the second a permanent device. A zone code keeps visible which dimension drives the result, so that the reasoning can be followed and a change in one input moves the part along one axis only. McLeod describes the same two-axis notation in the risk matrices common in oil and gas, where "2B" names a consequence category and a likelihood category (McLeod 2015, Ch. 12).

<!-- p:p150 -->
**The zone grid read as a risk matrix.** The parallel goes further than the notation. In my reading, the lifting matrix is a risk-mitigation matrix. Lifting and handling a part is a risk in itself. The weight band carries the consequence side of that risk, because a heavier part does more harm in a failed lift [CHECK: author (D2)]. The frequency band adds the likelihood side, because every removal exposes the maintenance operatives to the handling risk once more. The zone keeps the two apart, as a risk matrix keeps consequence and likelihood apart. The heavier or the more frequent the removal, the more the grid invests in mitigation: a fixed device for removals in band F1, a crane for the heaviest parts.

<!-- p:p152 -->
Read inversely, the grid prescribes mitigation, not a number. Weight band and frequency band stay two categories, consequence and likelihood, as in the "2B" of a risk matrix, and are never multiplied. ISO 31000 admits "a frequency over a given time period" as an expression of likelihood (ISO 31000:2018, 3.7, Note 1). A zone is a level of handling risk, the handling class that the grid prescribes for it is its mitigation, and a part left without that class carries a risk accepted without it. IEC 31010 lists the consequence/likelihood matrix among its techniques (IEC 31010:2019, Annex B, B.10.3); the comparison is an analogy, not a standard method. Risk here is the handling risk of the removal, not the Step 6 criterion that compares methods.

<!-- p:p054 -->
**Reading the grid.** The top row, W1, is manual handling by one person whatever the frequency, subject to the height and posture correction of Step 2. In row W2, a two-person lift is acceptable for occasional tasks, but a part of 30 kg removed every few months is a repeated manual handling exposure, and a fixed lifting point with a chain hoist (C1) is the better choice, or a portable device where the site allows no fixed one.

<!-- p:p124 -->
Row W3 is where the grid does most of its work. Removals in bands F1 and F2 make a dedicated device a candidate, next to portable devices and, in F2, the mobile crane. Only F1 is frequent, so only there is the fixed device preferred where the site allows one (§2.3.8). Removals every few years are served by portable devices, unless suitable structure already exists above the part, in which case a fixed lifting point costs little. Parts removed only at shutdowns are lifted with portable devices or with the shutdown cranes.

<!-- p:p055 -->
In rows W4 and W5, removals in bands F1 and F2 still make a dedicated device a candidate, but the choice narrows: above 3.5 t only monorails of that capacity or an overhead travelling crane remain. In band F3 a dedicated device stays a candidate for W4 parts, next to the mobile crane; above 3.5 t in band F3, and at the shutdown cycle, the mobile crane takes over, because a device of that size and its structure cannot be justified by one lift in several years.

<!-- p:p192 -->
Row W6 belongs to cranes. A compressor house or a machinery hall with heavy removals in bands F1 and F2 justifies an overhead travelling crane (C4); elsewhere, parts above 5 t are lifted by mobile cranes (D), or by several cranes where one is not enough (E). Crane selection and the preliminary lifting capacity calculation are the subject of Chapter 4.

<!-- p:p056 -->
**Criticality as a modifier.** The zone measures how much handling a part deserves on weight and frequency alone. Some parts deserve more. A part whose removal stands on the critical path of a production loss, or whose failure needs a quick response, may justify a more permanent solution than its zone suggests, because the time saved at each removal is worth more. Both Sutton's valve criticality analysis and NORSOK S-002 (2004 edition, as quoted by McLeod) use criticality next to frequency for this reason.

<!-- p:p125 -->
A project may therefore apply criticality as a modifier, for example by treating a critical part as if it sat one frequency band higher, and record the reason in the matrix. The criticality itself is not decided by the handling study; it comes from the plant's criticality assessment, such as one made to NORSOK Z-008:2024, *Risk based maintenance and consequence classification*.

<!-- p:p057 -->
### 2.3.5 Step 5: Method Classes

<!-- p:p058 -->
**The handling classes.** Lifting methods are grouped into 5 handling classes, from the simplest to the most demanding. Class A is manual handling. Class B is mobile or portable lifting: devices brought to the part for the task and taken away afterwards. Class C is a dedicated lifting device, installed permanently for the parts it serves. Class D is lifting with a mobile crane. Class E is lifting with several cranes.

<!-- p:p126 -->
The classes are ordered by the resources a lift requires, not by the weight they can handle: a light part may be served best by a class C device if it is removed often, and a heavy part by class D if it is removed only at shutdowns. The classes say what kind of method is used; the design of each device, its rating and its inspection are the subject of Chapter 5, and mobile cranes the subject of Chapter 4.

<!-- p:p158 -->
**The declared fleet.** Class B methods rely on devices that are brought to the part, so the ranking can assume only devices that will exist. Before any method is scored, the project declares its portable fleet: each floor crane, portable davit, A-frame, forklift, pallet truck or small mobile crane that the site will keep or hire, with its capacity. A method that relies on a device outside the declared fleet is not a candidate until the fleet is extended. The fleet is written into the Mechanical Handling Philosophy next to the bands, and it is checked against the matrix at each review: a line that assumes a device the fleet does not list is a finding [CHECK: author (D27)].

<!-- p:p059 -->
**Table 2.4 — Handling classes and sub-classes** [ASK: author to confirm (2.2)]

<!-- p:p060 -->
| Class | Sub-class | Method | Typical use |
|---|---|---|---|
| A Manual handling | A1 | One person | Small parts, W1 |
| | A2 | Two persons, short range, to a trolley | W2, occasional |
| B Mobile or portable lifting | B1 | Floor crane | Parts at grade with a clear floor around them |
| | B2 | Portable davit, A-frame [ASK: author's physical description of the A-frame (2.3)] or hoist trestle [ASK: author's physical description of the hoist trestle (2.4)] | Parts with no structure above |
| | B3 | Beam clamp and chain hoist at a prepared beam position | Parts under suitable structure with a prepared position |
| | B4 | Bundle extractor | Tube bundles, with a crane |
| C Dedicated lifting device | C1 | Fixed lifting point (padeye, lifting lug) with chain hoist | Single part, vertical lift |
| | C2 | Monorail with trolley and hoist | Lift and horizontal travel along one line |
| | C3 | Davit or jib crane [CHECK: author (D74)] | Lift and slew, e.g. at a platform edge |
| | C4 | Overhead travelling crane | Several heavy parts in one hall or bay |
| D Mobile crane | D1 | Mobile crane from a planned staging area | Parts under sky within the crane's working radius |
| E Several cranes | E1 | Tandem lift with two cranes | Loads beyond one crane |
| | E2 | Crane and device in sequence, e.g. monorail to a transfer point, then crane | Parts that are not under sky |

<!-- p:p061 -->
Each class C sub-class is further marked manual or powered, according to how its hoist and trolley are driven. The line between manual and powered devices depends on the weight, the travel distance and the frequency of use, and it is set for the project in the Mechanical Handling Philosophy. Chapter 5 covers the choice.

<!-- p:p062 -->
**Permanent or portable.** UK offshore guidance prefers permanent devices: HSE guidance HSG221 recommends that lifting points and runway beams are permanently installed, and that portable lifting points such as beam clamps are used only where a permanent one cannot be provided (HSE 2007, para. 249). A permanent device is designed for the load, installed once, inspected on a schedule and always in place. In the lifting matrix, these advantages are weighed against its lifetime cost in Step 6.

<!-- p:p141 -->
**Prepared beam-clamp positions.** A beam clamp is a handling solution only at a **prepared position**: stiffeners are welded into the H-beam at the clamp position so that the force is correctly distributed on the beam, the position is structurally checked by engineering, and it is marked on the beam. A prepared position can stand in for a padeye. Without that preparation, a beam clamp is an auxiliary tool, not a handling solution, and it never appears as the selected method in the lifting matrix. This is consistent with HSG221, which accepts portable lifting points only where a permanent one cannot be provided. A prepared position is therefore a design provision with structural work and an owner, the structural discipline; the clamp itself is covered in Chapter 5.

<!-- p:p063 -->
### 2.3.6 Step 6: Rank the Methods

<!-- p:p064 -->
**Three criteria.** The methods that the zone allows are ranked on three criteria: risk, ease of operation and cost. **Risk** is the risk of the handling task itself: a dropped load, a manual handling injury, work at height during rigging, a lift over live plant, a load swinging into adjacent equipment. **Ease of operation** is what it takes to carry out the lift: set-up time, the size of the crew, the skill needed, and the permits, scaffolding or crane bookings that must be arranged first.

<!-- p:p127 -->
**Cost** is the lifetime cost of the method: the purchase of the device and its supporting structure, its installation, the periodic examination and certification for the life of the plant (§2.2), and the cost of each use multiplied by the number of uses. The three criteria are judged together. A method that is cheap but unsafe is not cheap, and a method that is safe but so cumbersome that it is bypassed is not safe.

<!-- p:p159 -->
**The order of lifting risk.** In practice, methods fall into a recognisable order of risk. Lifting built into the item or the structure carries low risk. A forklift or a pallet truck, and a single vertical lift with a hoist on permanent or on temporary structure, carry low to moderate risk. A hoist pulling at an angle, two hoists sharing one load, or a rig improvised on the structure carries moderate to high risk. A mobile crane lifting in sight of its operator carries moderate risk, and a crane lifting out of the operator's sight carries high risk. The risk anchors of Table 2.5 follow this order: the more the load depends on rigging decided on the day, the worse the score [CHECK: author (D27)].

<!-- p:p160 -->
**Life-cycle cost in numbers.** Costs that fall in different years are compared at their present value. A cost $C_t$ paid in year $t$ has the present value $C_t/(1+r)^t$, as given in the life-cycle costing manual of the US National Institute of Standards and Technology, NIST Handbook 135 (Kneifel & Webb 2025, Eq. 3-5, p. 22). For a cost that recurs every year, the present value of the uniform series gives the factor (Kneifel & Webb 2025, Eq. 3-7, p. 28, in an equivalent form; Dhillon 1999, Ch. 8):

<!-- p:p161 -->
$$a(r, N) = \frac{1 - (1 + r)^{-N}}{r} \qquad \text{(Eq. 2.1)}$$

<!-- p:p162 -->
where $a$ is the present-value factor (years), $r$ the discount rate per year (decimal) and $N$ the period of the comparison (years), normally the remaining life of the plant. The life-cycle cost of a method is the sum of its costs over the period, each at its present value (Kneifel & Webb 2025, Eq. 5-1, p. 69): its one-off cost plus the present value of its recurring cost, as in Dhillon's general life-cycle cost model (Dhillon 1999, Ch. 8).

<!-- p:p193 -->
Barker measures life-cycle cost in the same way, by net present value (Barker 2017, §4.3), and ISO 15686-5:2017 defines net present value as the "sum of the discounted future cash flows" (3.2.2). IEC 60300-3-3:2017 is the life-cycle costing guide of the dependability standards. The discounting formulas of this chapter are taken from NIST Handbook 135 (Kneifel & Webb 2025).

<!-- p:p163 -->
$$LCC = C_0 + (C_E + f \, C_U) \, a(r, N) \qquad \text{(Eq. 2.2)}$$

<!-- p:p164 -->
where $LCC$ is the life-cycle cost of the method at present value; $C_0$ the one-off cost of the device, its supporting structure, design and installation; $C_E$ the annual cost of its examination and certification (per year); $f$ the removal frequency (removals per year, the inverse of the interval of Table 2.3); and $C_U$ the cost of one use: the crew, the set-up and, for a portable device, its transport and its share of the store's examinations (per removal). Costs are in any one currency. The split of the recurring cost into examination and use is this book's model [CHECK: author, formula (D26)].

<!-- p:p165 -->
**The break-even frequency.** Setting the life-cycle cost of a permanent method $P$ equal to that of a portable method $B$ gives the removal frequency above which the permanent device is also the cheaper one:

<!-- p:p166 -->
$$f^{*} = \frac{(C_{0,P} - C_{0,B}) / a(r, N) + (C_{E,P} - C_{E,B})}{C_{U,B} - C_{U,P}} \qquad \text{(Eq. 2.3)}$$

<!-- p:p167 -->
Eq. 2.3 follows from Eq. 2.2 and holds where a use of the portable method costs more than a use of the permanent one. Below $f^{*}$, a permanent device has to be justified by risk and ease of operation, not by cost. This is the frequency term that the cost anchors of Table 2.5 leave implicit; Section 2.4.3 works it for the running unit.

<!-- p:p065 -->
**Anchored scales.** Each criterion is scored on a scale from 1 (best) to 5 (worst), and each score level is defined in words, so that two engineers scoring the same method reach the same number. Table 2.5 gives the anchors for levels 1, 3 and 5; levels 2 and 4 lie between them.

<!-- p:p066 -->
**Table 2.5 — Anchored scales for ranking methods** (illustrative anchors; each project sets its own, §2.3.8)

<!-- p:p067 -->
| Score | Risk | Ease of operation | Lifetime cost |
|---|---|---|---|
| 1 | Load guided by a fixed, designed device; no person under the load; no rigging at height | Device in place and ready; one or two persons; work permit only | No device to buy or examine; low cost per use |
| 3 | Portable device rigged for each lift; some rigging at height or near live equipment | Device fetched and rigged; crew of two or three; set-up of a few hours | Portable device shared between areas and examined in the store |
| 5 | Manual handling near the limit, improvised rigging, or a lift over live plant | Crane or scaffolding to be booked; lift supervisor; set-up of a day or more | Dedicated device with its own structure, examined for the life of the plant, or a crane mobilised for every lift |

<!-- p:p068 -->
**Weights and total.** The three scores are combined with weights that express the priorities of the project, and the method with the lowest weighted total is ranked first. The weights are agreed once per project and written into the Mechanical Handling Philosophy. Table 2.6 shows the ranking for a part in zone W3-F2, such as a pump motor or a safety valve removed every two years, with illustrative weights of 0.5 for risk, 0.3 for ease of operation and 0.2 for cost.

<!-- p:p069 -->
**Table 2.6 — Ranking example, zone W3-F2** (illustrative scores and weights; each project sets its own, §2.3.8)

<!-- p:p070 -->
| Method | Risk | Ease | Cost | Weighted total | Rank |
|---|---|---|---|---|---|
| C2 Monorail, manual | 1 | 1 | 5 | 1.8 | 1 |
| C1 Fixed lifting point on existing steel and chain hoist | 2 | 2 | 4 | 2.4 | 2 |
| C3 Davit or jib crane | 2 | 2 | 4 | 2.4 | 2 |
| B3 Beam clamp and chain hoist at a prepared position | 3 | 2 | 3 | 2.7 | 4 |
| B2 Portable davit or A-frame | 3 | 3 | 2 | 2.8 | 5 |
| D1 Mobile crane | 3 | 5 | 4 | 3.8 | 6 |

<!-- p:p071 -->
The beam clamp (B3) scores 3 on cost, not lower, because its prepared position (§2.3.5) is structural work, done once for each position. The clamp itself is shared and examined in the store, which keeps it below the dedicated devices. The fixed lifting point scores 4 because it hangs from steel that is already there: it adds a padeye and a lifetime of examinations, but no structure of its own. Where steel has to be added to carry it, it scores 5, as the monorail does. The davit scores 4 for the same reason: it needs a base designed for its moment, not a structure.

<!-- p:p142 -->
The ranking is made per zone, because the same method scores differently in different zones. The fixed cost of a monorail, its purchase, structure and yearly examination, is the same whether it serves a part removed every year or once in 10 years, but its cost per lift is not, and its ease of operation counts for more when the task is frequent. The mobile crane scores badly in zone W3-F2, where it must be mobilised for a light lift every two years. In zone W6-F4 it ranks first, because a crane is the only method that can lift the part and it is on site for the shutdown anyway.

<!-- p:p128 -->
The ranking therefore does not produce a universal order of methods; it produces an order for each zone, and the order is what the selection in Step 8 uses.

<!-- p:p072 -->
**Making judgement measurable.** Every number in Tables 2.5 and 2.6 is an expert judgement. The method makes that judgement explicit, consistent and open to challenge. The anchors in Table 2.5 define each score in words. Several experienced people score the methods independently: a maintenance engineer, a rigging or lifting specialist, an operations representative and, where possible, a maintenance operative who will carry out the lifts. The scores are compared, the differences are discussed, and the agreed value is recorded with its reason. This is the principle of structured expert judgement, of which the Delphi method is one form (Dhillon 1999, Ch. 9). The same approach is reused in Chapter 4 to weight the parameters of crane operations.

<!-- p:p074 -->
**What the numbers can and cannot do.** Numbers make judgement visible; they do not make it true. A score from the panel is only as good as the experience behind it, and experience counts only for the kind of task where it was gained. A judgement of how a removal will go deserves trust where the task is regular enough to be predictable, the panel has done it many times, and its members saw the outcome soon enough to learn from it: the conditions set out by Kahneman and Klein (McLeod 2015, Ch. 13). Biases work in a scoring panel as in any other risk assessment (McLeod 2015, Ch. 3), which is why the scores are given independently before they are discussed.

<!-- p:p129 -->
Such scores are valuable for relative judgements between design options, not as an absolute measure (McLeod 2015, Ch. 19). The scores of the lifting matrix rank options against each other; a difference of 0.1 in a weighted total is not a reason to choose. The scores support the engineer's decision, and the decision is recorded with its reason.

<!-- p:p075 -->
### 2.3.7 Step 7: Site Constraints, Dimension 3

<!-- p:p076 -->
**The third dimension.** The zone says how much handling a part deserves, and the ranking says which methods are preferred. The site says which of them are possible. Site constraints are recorded per part, in the model, as yes-or-no conditions against each candidate method: there is headroom for a monorail or there is not; the crane can reach the part from a staging area or it cannot. They are not scored, because a constraint that rules out a method cannot be compensated by a good score elsewhere. A monorail with excellent ranking that does not fit under the pipe rack is not a candidate at that location.

<!-- p:p077 -->
**Headroom and lifting point height.** The most frequent constraint is height. A method works only if the lifting point is high enough above the part to lift it clear of everything it must pass. The height needed is the sum of a stack of elements, measured downwards from the underside of the steel that carries the device:

<!-- p:p078 -->
- $h_d$, the height taken by the device at the top: the monorail beam and trolley, the beam clamp, or the padeye and shackle;
- $h_h$, the closed height of the hoist, from its suspension to its hook in the highest position;
- $h_r$, the rigging: slings, shackles and, where used, a lifting beam;
- $h_p$, the height of the part itself, from its lifting points to its lowest point;
- $h_c$, the lift clearance: the height by which the part must rise to clear its baseplate, its studs or the obstacles along its route.

<!-- p:p168 -->
$$H_{req} = h_d + h_h + h_r + h_p + h_c \le H_{av} \qquad \text{(Eq. 2.4)}$$

<!-- p:p169 -->
where $H_{req}$ is the height needed and $H_{av}$ the height available, from the surface on which the part rests, such as the top of its baseplate, to the underside of the carrying steel; all heights are in metres. The stack-up is this book's method [CHECK: author, formula (D26)]; the element values come from the device data (Chapter 5) and the vendor's drawings. Where the device runs over a walkway or platform, its lowest point must also leave the platform headroom, 2100 mm in Barker's practice table (Barker 2017, §3.7).

<!-- p:p170 -->
**The rigging height.** For a part lifted on two sling legs, the legs take a height that depends on how far apart the lifting points are and on the angle of the legs:

<!-- p:p171 -->
$$h_s = \frac{s}{2} \, \tan \beta \qquad \text{(Eq. 2.5)}$$

<!-- p:p172 -->
where $h_s$ is the vertical height of the sling legs (m), $s$ the horizontal distance between the two lifting points of the part (m) and $\beta$ the angle of each leg to the horizontal (degrees). Eq. 2.5 is the elementary trigonometry of the right-angled triangle that one leg forms; the rigging height $h_r$ of Eq. 2.4 is $h_s$ plus the shackles, the master link and, where used, a lifting beam. A steeper leg puts less force into the sling but needs more height; a flatter leg saves height and loads the sling and the lifting points more. The leg angle limits themselves belong to the rigging rules of Chapter 5.

<!-- p:p079 -->
Figure 2.3 shows the stack for a monorail with a trolley hoist, a chain hoist on a fixed lifting point, and a beam clamp. The values of each element depend on the device and are covered in Chapter 5. In the matrix, the result is a single condition per candidate method: Eq. 2.4 holds at the location, or it does not. Section 2.4.2 works it in numbers.

<!-- p:p080 -->
**Figure 2.3 — Height stack-up for three lifting methods**

<!-- p:p081 -->
**Access and surroundings.** The other constraints concern the space around the part. A floor crane needs a level floor around the part and a clear path to it. A beam clamp needs a beam above the part with a prepared position (§2.3.5). A monorail needs a straight or gently curved line from the part to a point where the load can be handed over, usually a transfer point under sky or a laydown zone (Chapter 3). A davit needs a socket or base that can carry its moment, and a clear arc to slew.

<!-- p:p130 -->
A mobile crane needs a staging area within its working radius, hardstanding for its outriggers and a clear hook approach to a part under sky (Chapter 4). Barker's table of items that need platform or grade access, and may not be reached by a fixed ladder, is a useful companion input here (Barker 2017, §3.7). For blinds, the book departs from Barker's table, which excludes the fixed ladder for blinds of any weight (Chapter 5).

<!-- p:p143 -->
A fixed (marine) ladder is tolerated as a means of access, but it is a poor one. It serves bolting access. It is not acceptable when equipment parts are carried up or down, with one stated exception: isolation, where every blind, spade or part handled is within weight band W1 (below 25 kg). Heavier ones need a platform or another aid. A portable ladder is not a handling or access solution in this book (Chapter 5).

<!-- p:p146 -->
A lift over live plant is recorded as a constraint in its own right, because it changes the risk of every method that requires it. Spared equipment adds a constraint of the same kind. Where two items work as a pair, such as a running and a standby pump, the spare is maintained while its partner runs. Each must therefore be removable on its own, without disturbing the running unit and without lifting over it. A method that can serve one pump only by lifting across the other is ruled out for that pump, however well it ranks [CHECK: author (D27)].

<!-- p:p082 -->
### 2.3.8 Step 8: Select the Method, State Its Conditions and Keep the Matrix Alive

<!-- p:p083 -->
**The preferred method.** Selection depends on frequency. For frequent removals (band F1 in Figure 2.1, more than once a year) where a device is needed (above W1), a fixed device is always preferred where the site allows one: the highest-ranked permanent candidate that the site allows is selected, and a portable method only where the site rules out every permanent one. For other removals, the highest-ranked candidate that the site allows is selected, permanent or portable.

<!-- p:p147 -->
Where permanent devices are among the candidates, the site constraints decide which of them can be built: a monorail where a straight path to a transfer point exists, a davit at a platform edge, a fixed lifting point where the part moves vertically onto a trolley. Where the site rules out the highest-ranked method, the next is taken, and the matrix records why. This is the third dimension at work: weight and frequency set the candidates, the ranking orders them, and the site removes those it cannot accommodate.

<!-- p:p084 -->
**The conditions.** Every selected method carries the conditions that must be true for it to work. A monorail needs its beam at the required elevation, designed for the load, with a clear line to its transfer point. A beam clamp needs a prepared position (§2.3.5). A mobile crane needs its staging area and its hook approach.

<!-- p:p131 -->
The conditions are written in the matrix next to the method, in a form that names the discipline that must act: structural steel at elevation, a padeye of stated rating, a route kept clear, a staging area. These conditions are the matrix's output to the rest of the design. Each one that the design does not yet meet becomes a finding for the next model review (§2.6), and each device selected enters the lifting device schedule, where its rating, its safe working load and its inspection are defined (Chapter 5).

<!-- p:p173 -->
**Parts removed together.** Each line of the matrix assumes that its part is removed on its own, with nothing else dismantled at the same time. Where several parts are removed in one job, as at a shutdown, the combination is checked separately. The job follows the handling of its largest and heaviest part, and one crane, sized for the heaviest lift of the job, serves all its lifts, the lighter ones included, rather than a second crane being brought for them. The combination is written into the handling work instruction or the shutdown handling procedure (Chapter 7), not into the lines of the matrix [CHECK: author (D27)].

<!-- p:p085 -->
**When nothing fits.** Sometimes the site rules out every candidate method of the zone. A part in zone W4-F1 may have no headroom for a monorail, no steel for a fixed lifting point, no floor for a floor crane and no hook approach for a mobile crane. The matrix does not then lower its standard and accept an improvised lift. It reports that the location is not maintainable as designed, and the design changes: the part is moved, the structure is raised, a structural beam with lifting points or a monorail beam is added, or the piping above is rerouted. This is the most valuable result the lifting matrix can produce, because it is found in the model, at the cost of a drawing revision, and not in the field.

<!-- p:p087 -->
**Creating the matrix once per project.** The bands, the grid, the classes and the ranking are set at the start of each project, before the first model review. They are based on the defaults in this chapter, adjusted to the client's requirements and to the regulations at the site, and agreed with the client. The result is written into the Mechanical Handling Philosophy (§7.1), with a note of where each threshold comes from: this book, the client, a standard or a regulation. Thresholds are project data. A study that hard-codes them cannot be reused on the next project, and a study that does not record their source cannot be checked.

<!-- p:p088 -->
**Applying it to every part, and keeping it alive.** The matrix is applied part by part as the layout develops. At the 30% model review it covers the main items and their largest parts; by the 60% review every removable equipment part is in it; at the 90% review every line is complete, with vendor weights, agreed frequencies and closed conditions, and the matrix becomes part of the as-planned study (Chapter 7).

<!-- p:p132 -->
It does not stop there. Construction changes are checked against it in the as-built review (Chapter 6), and the lines for main or critical items become the basis of their handling work instructions (Chapter 7). Like the mechanical handling study as a whole, the lifting matrix has a life cycle: it is a record that follows the plant, not a document issued once in front-end engineering design (FEED).

<!-- p:p089 -->
## 2.4 On Site: A Pump and Exchanger Area

<!-- p:p091 -->
**The unit.** The example is a pump and exchanger area on an onshore process unit, at the 60% model review. Two centrifugal pumps, P-201A and B, stand at grade under a pipe rack, with their motors towards the rack edge. A filter, F-202, stands at grade beside the pumps. A 6 in control valve, FV-203, sits in a pipe run 2.5 m below the steel of an elevated platform. A safety valve, PSV-204, is mounted on that platform at 12 m, at the platform edge. A shell-and-tube exchanger, E-205, lies at grade with its channel towards an access road, which has space for crane staging. The project's bands, grid and ranking are those of Figure 2.1 and Tables 2.1 to 2.6. All weights and dimensions in this example are illustrative.

<!-- p:p195 -->
**The rack over the pumps.** The rack bents stand at 6 m centres, the usual spacing (Barker 2017, §3.7). The lowest tier has its top of steel at 5.0 m above grade, the second tier at 6.5 m. Each pump set stands under a bent, with its axis below the transverse beam of the lowest tier [CHECK: author (D66)]. The beam is 0.30 m deep, so its underside is at 4.70 m, and it runs above both the motor and the bearing housing.

<!-- p:p201 -->
Between the pumps and the rack edge, a 12 in line runs along the rack with its bottom at 3.0 m above grade, hung from the lowest tier on rod hangers clear of the pump positions (illustrative); it crosses only the travel path from each pump to the rack edge. The baseplates stand 0.40 m above grade.

<!-- p:p092 -->
### 2.4.1 The Parts Run Through the Steps

<!-- p:p093 -->
**Filter F-202.** The cover weighs 60 kg according to the vendor, and it is removed every 6 months to change the element: zone W3-F1. The grid makes a dedicated device a candidate. The filter stands at grade with no steel above it, so a fixed lifting point would need its own structure. A davit mounted on the filter body, with a socket supplied by the vendor, lifts the cover and swings it clear of the inlet line onto a stand. It is selected as C3, with two conditions: the davit socket is added to the filter specification, and the swing arc is kept clear of piping.

<!-- p:p133 -->
The element itself weighs 15 kg and sits 1.1 m above grade: zone W1-F1, manual handling by one person (A1), with a lifting handle on the element as its only condition.

<!-- p:p094 -->
**Pump P-201A, motor.** The motor weighs 450 kg, an estimate until vendor data arrive, and the client's strategy gives a removal every two years: zone W3-F2. The ranking in Table 2.6 puts a monorail first. The site check follows in §2.4.2.

<!-- p:p144 -->
The bearing housing with the rotor, removed by back pull-out every 5 years, weighs 700 kg: zone W3-F3. The grid lists portable devices as candidates, and dedicated ones where suitable structure exists above the part. Here it does: the motor's padeye serves the rotor as well where one position lets both parts hang plumb; otherwise a second padeye is added (§2.4.2) [CHECK: author (D16)]. Each padeye is rated for the heavier part it serves, together with the hoist and the rigging, and never below the rating of its hoist.

<!-- p:p095 -->
**Control valve FV-203.** The 6 in valve with its actuator weighs 180 kg, an estimate, and it is removed for overhaul every 5 years: zone W3-F3, with portable devices as candidates and dedicated ones where suitable structure exists. The platform beam 2.5 m above the valve is such a structure, and the height stack-up (§2.3.7) leaves enough lift clearance. A padeye on the platform beam with a chain hoist is selected (C1); the condition, for the structural discipline, is a padeye rated for the load together with the hoist and the rigging, and never below the rating of its hoist.

<!-- p:p145 -->
A beam clamp at a prepared position on the same beam (B3) is the close alternative and can stand in for the padeye. The centre of gravity of the valve and actuator is offset, so the condition list also notes a two-point rigging.

<!-- p:p096 -->
**Safety valve PSV-204.** The valve weighs 95 kg, from the vendor, and is removed every two years for testing in the workshop: zone W3-F2, with a dedicated device among the candidates. The valve sits at the platform edge and is under sky. A davit at the platform edge lifts the valve over the handrail and lowers it to grade, where it is placed on a trolley for transport.

<!-- p:p203 -->
No steel stands above the valve to carry a monorail beam or a padeye, so the davit, ranked level with the fixed lifting point, is the best method the site allows; it is selected (C3). Its conditions are a davit base on the platform designed for its moment, a gate in the handrail, and a barriered drop zone at grade below the lowering line, which is part of the area definition in Chapter 3.

<!-- p:p196 -->
**Why the davit.** Table 2.6 ranks the monorail first in zone W3-F2, and the fixed lifting point level with the davit. The monorail and the fixed lifting point both need carrying steel above the valve, and the platform is under sky, with no steel above it. The site therefore rules both out, and the davit is the highest-ranked method left. Building steel over the platform only to carry a padeye or a monorail would be the design change of §2.3.8, which is made when nothing fits, not when a candidate does.

<!-- p:p097 -->
**Exchanger E-205.** The channel cover weighs 1.2 t and the tube bundle, 6.0 m long, 9 t, both from the vendor. Both are removed only at shutdowns: zones W3-F4 and W6-F4, marked as shutdown work. The shutdown brings mobile cranes to site, and the access road provides a staging area within working radius. The cover is lifted by the mobile crane (D1). The bundle is pulled with a bundle extractor supported by the crane (D1 with B4).

<!-- p:p134 -->
The conditions are the staging area on the road, a hook approach under sky, and a pull space kept free of permanent obstructions. The pull space in front of the channel is 8.7 m long: the 7.7 m extractor, longer than the 6.0 m bundle, plus a working allowance of 1.0 m (Chapter 8, Eq. 8.1; values illustrative). These lines go to the shutdown handling procedure, not to the routine handling work instructions. The crane size is the subject of the preliminary lifting capacity calculation in Chapter 4.

<!-- p:p098 -->
### 2.4.2 Where the Site Overrules the Grid

<!-- p:p099 -->
The pump motor is the case where the site overrules the first choice. Its zone, W3-F2, makes a dedicated device a candidate, and the ranking puts a manual monorail first: a beam running from above the motor to the rack edge, where the motor could be lowered onto a trolley or picked up by a crane. The site check in the model shows why it cannot be built. The 12 in line at 3.0 m above grade crosses the monorail's travel path between the pumps and the rack edge (§2.4).

<!-- p:p135 -->
The suspended motor would have to be carried past that line, so the height stack-up of Eq. 2.4 decides. With illustrative values, the monorail beam and trolley take $h_d$ = 0.40 m, the closed trolley hoist $h_h$ = 0.50 m, the two-leg sling to the motor's two lifting eyes, 0.50 m apart with legs at 60° to the horizontal, $h_s$ = (0.50 / 2) × tan 60° = 0.43 m from Eq. 2.5, which with the shackles and master link gives $h_r$ = 0.80 m, the motor from its lifting eyes to its feet $h_p$ = 0.90 m, and the lift clearance over the hold-down studs $h_c$ = 0.40 m:

<!-- p:p174 -->
$H_{req}$ = 0.40 + 0.50 + 0.80 + 0.90 + 0.40 = 3.00 m above the top of the baseplate.

<!-- p:p175 -->
The baseplate stands 0.40 m above grade, so the underside of the carrying steel must be at 0.40 + 3.00 = 3.40 m above grade or higher. The 12 in line has its bottom at 3.00 m and its top at about 3.32 m. A beam below the line gives at most $H_{av}$ = 3.00 − 0.40 = 2.60 m, which is less than 3.00 m. A beam just above the line puts the monorail beam and trolley in the band from 3.00 to 3.40 m above grade, which the line occupies along the travel path.

<!-- p:p194 -->
To carry the motor over the line instead, its lowest point must clear the top of the line by $h_c$, so the carrying steel must be at 3.32 + 0.40 + (0.40 + 0.50 + 0.80 + 0.90) = 6.32 m, about 6.3 m above grade. The rack does not offer it: its lowest tier is at 5.0 m, and the pipes on that tier fill the space above. The monorail is therefore ruled out at this location. A davit or jib crane (C3), which would also carry the suspended motor across the line, is ruled out for the same reason.

<!-- p:p136 -->
The next methods in Table 2.6 are the fixed lifting point and the davit, ranked level, and only the fixed lifting point remains. It is selected (C1): a padeye on the transverse beam of the lowest tier with a chain hoist, one shared padeye or two [CHECK: author (D16)], each lifting point positioned so that each part hangs plumb.

<!-- p:p202 -->
The motor is lifted clear of its baseplate, transferred to a transport trolley by the method the project defines [CHECK: author (D65)], and rolled out under the 12 in line along a paved route to the rack edge. There it is under sky and is lifted onto a truck by a floor crane or a small mobile crane. A padeye lifts vertically only, so the line does not stand in its way; Eq. 2.4 still decides whether the beam is high enough.

<!-- p:p197 -->
**The stack-up for the padeye.** The padeye and shackle take $h_d$ = 0.15 m in place of the 0.40 m of the monorail beam and trolley. The chain hoist, the rigging, the motor and the lift clearance are as for the monorail. The height available is measured from the top of the baseplate to the underside of the transverse beam:

<!-- p:p198 -->
$H_{req}$ = 0.15 + 0.50 + 0.80 + 0.90 + 0.40 = 2.75 m ≤ $H_{av}$ = 4.70 − 0.40 = 4.30 m.

<!-- p:p199 -->
The padeye passes with 1.55 m to spare: the motor needs the steel at 0.40 + 2.75 = 3.15 m above grade, and the underside of the beam is at 4.70 m. The bearing housing with the rotor is checked in the same way. With its height from its lifting points to its lowest point at $h_p$ = 0.60 m, an illustrative value, it needs 0.15 + 0.50 + 0.80 + 0.60 + 0.40 = 2.45 m and passes as well. The result holds only while the beam stays above the parts. Had the pumps stood between the bents, with no steel above their centres of gravity, the selection would have needed a structural beam with lifting points under the lowest tier, with its own Eq. 2.4 check.

<!-- p:p191 -->
The position of each lifting point matters. A padeye above the coupling is not above the centre of gravity of the motor or of the bearing housing, and a hoist pulling at an angle is a moderate- to high-risk lift (§2.3.6). The motor is lifted vertically only if a lifting point stands above its centre of gravity. The model therefore fixes the padeye where each part hangs plumb under the hook, and adds a second padeye where one position cannot serve both parts.

<!-- p:p200 -->
**Why the padeye and not the beam clamp.** In Table 2.6 the fixed lifting point leads the beam clamp at a prepared position (B3) by 0.3. That margin is not the reason for the choice (§2.3.6). The reason is that HSG221 prefers a permanently installed lifting point and accepts a portable one, such as a beam clamp, only where a permanent one cannot be provided (HSE 2007, para. 249). Here one can: the beam is above the parts. The motor removal is routine work in band F2, done by the site's own crew. A padeye is always in place, rated, marked and on the examination schedule; a clamp is fetched, fitted and checked at every removal. Both need structural work on the beam.

<!-- p:p137 -->
The selection carries three conditions, each for a discipline. Structural: the padeye or padeyes on the transverse beam at those positions, each rated for the heavier part it serves with the hoist and the rigging, never below its hoist's rating (HSE 2007, para. 231): with a 1 t hoist, 1 t (Chapter 5, Eq. 5.1); the beam checked for the load. Layout and civil: each pump set stays with its axis under the beam, and a paved trolley route, free of drains, kerbs and supports, runs from each pump to the rack edge (Chapter 3). Piping: the 12 in line stays where it is, but no further piping is routed below 3.0 m in the strip between the pumps and the rack edge, or between the beam and the parts.

<!-- p:p138 -->
Had the matrix been applied only at the 90% review, the trolley route might already have been blocked by a pipe support, and the motor would have had no way out but an improvised lift at every removal.

<!-- p:p176 -->
### 2.4.3 What the Monorail Would Have Cost

<!-- p:p177 -->
Table 2.6 put the monorail first on risk and ease of operation, against a cost score of 5. Eq. 2.2 shows what that score means for one pump of P-201A, against a portable A-frame and chain hoist from the site's fleet (B2). The monorail would serve the motor, removed every 2 years, and the bearing housing with the rotor, removed every 5 years: $f$ = 1/2 + 1/5 = 0.7 removals per year. Both options are costed over $N$ = 25 years at $r$ = 8% per year and the totals set side by side, as in Dhillon's comparison of two bids at present value (Dhillon 2002, Example 10.3). All costs are illustrative values in euros; each project uses its own.

<!-- p:p178 -->
**Table 2.7 — Life-cycle cost inputs for one pump of P-201A** (illustrative values)

<!-- p:p179 -->
| Input | C2 monorail, manual | B2 portable A-frame and chain hoist |
|---|---|---|
| $C_0$, one-off cost: device, structure, design, installation | 15,000 | 0 (from the site's fleet) |
| $C_E$, examination and certification per year | 400 | 0 (counted in the cost per use) |
| $C_U$, cost per removal: crew, set-up, transport, share of store examinations | 400 | 1,350 |

<!-- p:p180 -->
With Eq. 2.1, $a$(0.08, 25) = (1 − 1.08^−25^) / 0.08 = (1 − 0.1460) / 0.08 = 10.67 years. The recurring cost of the monorail is $C_E + f\,C_U$ = 400 + 0.7 × 400 = 680 per year, and its life-cycle cost from Eq. 2.2 is 15,000 + 680 × 10.67 = 22,260. The portable method has no one-off cost and a recurring cost of 0.7 × 1,350 = 945 per year, so its life-cycle cost is 945 × 10.67 = 10,080. On cost alone, the portable method is about half the price of the monorail over the life of the plant.

<!-- p:p181 -->
Eq. 2.3 gives the removal frequency at which the two cost the same: $f^{*}$ = (15,000 / 10.67 + 400) / (1,350 − 400) = (1,406 + 400) / 950 = 1.9 removals per year. On these values, the monorail pays for itself in money only for removals more often than about twice a year, which lies in band F1. This is consistent with the frequency rule of §2.3.8, which is my rule and does not rest on these illustrative costs: in band F1 a fixed device is preferred, and in the other bands it must win on risk and ease of operation, as the monorail does in Table 2.6.

<!-- p:p190 -->
For a part removed once in 20 years ($f$ = 0.05), the same monorail costs 15,000 + (400 + 0.05 × 400) × 10.67 = 19,480 against 0.05 × 1,350 × 10.67 = 720 for the portable method, about 27 times as much. The padeye finally selected is a permanent device as well, but it hangs from existing steel and scores 4 on cost in Table 2.6, not 5. It is selected on risk, ease of operation and the preference for permanent lifting points (§2.4.2), once the site has ruled the monorail out.

<!-- p:p102 -->
## 2.5 Traps

<!-- p:p103 -->
- **A fixed device chosen without counting its lifetime examination.** The CAPEX estimate shows the steel; the OPEX for examinations over the life of the plant does not, and the two are never brought to one present value.
- **Weight and frequency scored, headroom ignored.** A monorail is selected that does not fit, and the gap is found on site.
- **Scoring the equipment instead of the removable equipment part.** The pump set is rated as one lift when the most frequent removal is the motor alone.
- **Estimated weights never replaced.** A weight carried from an early estimate into the as-planned study has never been checked against vendor data.
- **Frequency left blank.** A blank frequency is treated as "rare" by default; an assumed frequency, flagged as such, is better than none.
- **One multiplied score.** A single number hides whether weight or frequency drives the result, and the matrix can no longer be read.
- **"They will use a beam clamp, so nothing to do."** Without a prepared position (§2.3.5), a beam clamp is an auxiliary tool, not a handling solution.
- **Devices assumed that the site does not have.** A portable method is scored and selected, but the device is not in the declared fleet, and the gap appears on the day of the removal.
- **Thresholds copied without their source.** Client values, standard values and the study's own values are mixed, and nobody can say whose rule a line follows.
- **Shutdown work treated as routine.** A permanent device is installed for a part that is lifted only when shutdown cranes are on site anyway.
- **Scores used as the decision.** A difference of 0.1 in a weighted total decides between two methods, and the engineer's reason is never recorded.
- **The matrix treated as final.** Conditions are written but never sent back to the disciplines, and the design never changes to meet them.

<!-- p:p104 -->
## 2.6 Back to the Drawing Board

<!-- p:p105 -->
The lifting matrix feeds the design through its conditions column. Every selected method states what must be true on the drawings for it to work, and every condition that the design does not yet meet is a finding for the discipline that must act. Structural engineering adds a structural beam with lifting points, a monorail, a padeye or a davit base, and prepares beam-clamp positions (§2.3.5). Layout moves a part to where it can be lifted, raises or relocates a platform, or reserves a crane staging area and a hook approach.

<!-- p:p139 -->
Piping keeps lines out of the hook path, the monorail line and the trolley route, and provides the spools that let a part move clear. The electrical discipline keeps cable trays clear of lifting points and routes (Chapter 1, Rule 5). Vendors add davit sockets, lifting lugs and handles to their equipment.

<!-- p:p106 -->
Where the site rules out every candidate method of a part's zone, the matrix reports that the part is not maintainable as designed. That finding takes priority over all others, because it can be closed only by a change to the layout or the structure, and such changes become more expensive with every stage of the design. The findings are raised, assigned and closed at the model reviews (Chapter 6), and the thresholds behind them are recorded in the Mechanical Handling Philosophy (§7.1). A condition closed at the 30% review costs a line on a drawing; the same condition found during construction costs a modification, and found in operation it costs an improvised lift at every removal.

<!-- p:p107 -->
## 2.7 Checklist

<!-- p:p108 -->
**Checklist 2 — Lifting matrix, per removable equipment part** (form; copy and fill in)

<!-- p:p182 -->
| Project | Unit or area | Stage (30% / 60% / 90% / as-built / operation) | Reviewer | Date | Revision |
|---|---|---|---|---|---|
| | | | | | |

<!-- p:p183 -->
| No. | Check | Y / N / NA | Evidence or reference | Remark |
|---|---|---|---|---|
| C2.1 | Removable equipment part identified, not only the equipment tag; heaviest piece lifted named | | | |
| C2.2 | Weight to consider recorded with its source (datasheet, drawing or estimate) | | | |
| C2.3 | Dimensions recorded; offset centre of gravity noted | | | |
| C2.4 | Removal frequency recorded with the task that removes the part; assumption flagged where no client or vendor data | | | |
| C2.5 | Height and posture checked for manual tasks; weight band raised where needed | | | |
| C2.6 | Zone recorded (weight band and frequency band) | | | |
| C2.7 | Criticality checked; modifier applied and reason recorded | | | |
| C2.8 | Marked as routine or shutdown work | | | |
| C2.9 | Candidate methods ranked for the zone; class B methods within the declared fleet | | | |
| C2.10 | Headroom: Eq. 2.4 met for the selected method, with element values stated | | | |
| C2.11 | Access, route, crane staging, lift over live plant and spared pair checked | | | |
| C2.12 | Every beam-clamp method at a prepared position (§2.3.5) | | | |
| C2.13 | Method selected: for band F1 above W1, a fixed device where the site allows one, otherwise the highest-ranked candidate the site allows; reason recorded where it differs from the first-ranked method | | | |
| C2.14 | Conditions listed, each assigned to a discipline | | | |
| C2.15 | Inspection burden and life-cycle cost (Eq. 2.2) of the selected method recorded | | | |
| C2.16 | Thresholds, weights, fleet and cost inputs traceable to the Mechanical Handling Philosophy (once per unit) | | | |

<!-- p:p184 -->
*Part × check grid: one row per removable equipment part; enter Y, N or NA under each check number. A part with any N is carried to the finding list.*

<!-- p:p185 -->
| Tag | Removable equipment part | C2.1 | C2.2 | C2.3 | C2.4 | C2.5 | C2.6 | C2.7 | C2.8 | C2.9 | C2.10 | C2.11 | C2.12 | C2.13 | C2.14 | C2.15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | |
| | | | | | | | | | | | | | | | | |

<!-- p:p186 -->
| Open items carried to the finding list (No., part, check, action, discipline) | Prepared (name, date) | Checked (name, date) | Accepted: client maintenance engineering (name, date) | Accepted: engineering, procurement and construction (EPC) contractor maintenance engineering (name, date) |
|---|---|---|---|---|
| | | | | |

<!-- p:p109 -->
## 2.8 Takeaways

<!-- p:p110 -->
- **The lifting matrix records, for every removable equipment part, how it is lifted and why.** It is a decision record with conditions, not a calculation.
- **Weight alone is not enough.** Two parts of equal weight deserve opposite solutions when one is removed several times a year and the other once in the life of the plant.
- **Weight and frequency decide how much handling a part deserves.** Together they place the part in a zone, a weight band combined with a frequency band, and the zone says whether a permanent device is a candidate. Read inversely, the zone grid is a risk matrix (§2.3.4).
- **The site decides which solution is possible.** Headroom, lifting point height, access and crane staging rule methods in or out; they are checked, not scored.
- **Every fixed device is paid for many times.** Purchase, structure and a periodic examination for the life of the plant all count in its cost; at present value, it beats a portable method on cost only above a break-even removal frequency.
- **Shutdown work is a different case.** Parts removed only at the plant's shutdown cycle are handled under the shutdown handling procedure, the handling document that is an input to the shutdown project, with the shutdown's cranes where a crane is needed; a permanent device for them has to be justified against a crane already on site.
- **Judgement becomes numbers through anchored scales.** Several experienced people score each method against written definitions, and the agreed value is recorded with its reason.
- **Scores support the decision; they do not replace it.** They rank options against each other, and the engineer records why the selected method was chosen.
- **The thresholds are project data.** They are agreed once per project, written into the Mechanical Handling Philosophy, the project's living document of handling principles and decisions, and traceable to their source.
- **Every selected method carries conditions, and every unmet condition goes back to the drawing board.** Found in the model, it costs a drawing revision; found in the field, it costs an improvised lift at every removal.

<!-- p:p111 -->
## References

<!-- p:p112 -->
ABS (American Bureau of Shipping) (n.d.). *Manual Materials Handling and Safe Lifting*. Discussion paper, ABS Mariner Personal Safety Project, non-mandatory. https://ww2.eagle.org/content/dam/eagle/rules-and-resources/Safety-and-Human-Factors-Design/workplace-design/ergonomic-and-safety-resources/MMHandSafeLifting.pdf, accessed 2026-12-08.
Barker, G. B. (2017). *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*. Gulf Professional Publishing.
Dhillon, B. S. (1999). *Engineering Maintainability: How to Design for Reliability and Easy Maintenance*. Gulf Publishing.
Dhillon, B. S. (2002). *Engineering Maintenance: A Modern Approach*. CRC Press. ISBN 1-58716-142-7.
Health and Safety Executive (2007). *Technical guidance on the safe use of lifting equipment offshore* (HSG221, 2nd ed.). HSE Books. ISBN 978 0 7176 6229 6.
Health and Safety Executive (2020). *Manual handling at work: a brief guide* (INDG143, revision 4, January 2020). hse.gov.uk.
Health and Safety Executive (2024). *Thorough examinations and inspections of lifting equipment* (guidance on the Lifting Operations and Lifting Equipment Regulations 1998). Updated 29 October 2024. https://www.hse.gov.uk/work-equipment-machinery/thorough-examinations-lifting-equipment.htm
Kneifel, J. and Webb, D. (2025). *Life Cycle Costing Manual for the Federal Energy Management Program* (NIST Handbook 135, HB 135e2025). National Institute of Standards and Technology. doi:10.6028/NIST.HB.135e2025.
McLeod, R. W. (2015). *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*. Gulf Professional Publishing.
Sutton, I. (2017). *Plant Design and Operations* (2nd ed.). Gulf Professional Publishing.
Standards cited: ISO 11228-1:2021, *Ergonomics — Manual handling — Part 1: Lifting, lowering and carrying* (2nd ed.); EN 1005-2:2003+A1:2008, *Safety of machinery — Human physical performance — Part 2: Manual handling of machinery and component parts of machinery*; ISO 45001:2018, *Occupational health and safety management systems — Requirements with guidance for use*; ISO 31000:2018, *Risk management — Guidelines* (2nd ed.); IEC 31010:2019, *Risk management — Risk assessment techniques* (Ed. 2.0), Annex B, B.10.3 "Consequence/likelihood matrix", p. 113, Fig. B.17; NORSOK S-002 (2004 edition, as quoted by McLeod; revised 2025); NORSOK Z-008:2024, *Risk based maintenance and consequence classification*; IEC 60300-3-3:2017, *Dependability management — Part 3-3: Application guide — Life cycle costing* (Ed. 3.0); ISO 15686-5:2017, *Buildings and constructed assets — Service life planning — Part 5: Life-cycle costing* (2nd ed.).
