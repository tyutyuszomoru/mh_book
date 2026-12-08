<!-- p:p001 -->
# 1 Design for Maintenance as a Philosophy

<!-- p:p002 -->
Maintenance starts on the drawing board, not in the field. The field is where it gets repeated, for decades. A design decision taken in an hour can save or waste thousands of hours of work over the life of the plant. A small saving in capital expenditure (CAPEX) can cost an order of magnitude more in operating expenditure (OPEX) `[CHECK: author (D78)]`, and the party that makes the saving is rarely the party that pays for it. The project closes its books at handover; the operator pays for every intervention that follows.

<!-- p:p038 -->
The literature separates two terms that are easily confused. **Maintainability** "refers to the measures taken during the development, design, and installation of a manufactured product that reduce required maintenance, manhours, tools, logistic cost, skill levels, and facilities, and ensure that the product meets the requirements for its intended use" (Dhillon 1999, Ch. 1). The word *installation* matters for a process plant: where and how an item is installed is part of its maintainability. **Maintenance engineering** is the activity that plans and supports the maintenance itself. Gullo and Dixon stress that the two are closely tied but very different (Gullo & Dixon 2021, §2.3). This book works at the point where they meet. Maintainability is decided by designers; the knowledge of what maintenance actually needs comes from the people who have carried it out.

<!-- p:p012 -->
Maintainability of equipment is not a binary property. It is a cost curve, on which maintenance cost and production cost (design and manufacturing) must find their optimum. At one end of the curve sits equipment that is cheap to design and build but expensive every time it is maintained: no lifting points, no access, piping that has to be dismantled before anything can move. At the other end sits equipment so easy to maintain that it costs more to build than it will ever save. The optimum lies between the two, and it is different for every item.

<!-- p:p134 -->
**Figure 1.2 — Maintainability as a cost curve** (content specification: `figures/ch01-2.md`). Cost to build rises and cost to maintain falls as more ease of maintenance is designed in; their sum has an optimum for each item, and the rules of §1.1 set a floor to the left of it.

<!-- p:p115 -->
A valve removed once in the life of the plant does not justify the same investment as a pump removed every year; Chapter 2 turns that judgement into a score. The same point holds from the cost side. In my estimate, about 75% of a plant's life cycle cost is committed before the design baseline is set.[^1]

<!-- p:p113 -->
[^1]: Published figures range from 60–70% of projected life cycle cost that can sometimes be locked in by the end of preliminary design (Dhillon 1999, Ch. 8) to about 85% committed during requirements definition, before the design baseline is established, for US Department of Defense systems (Gullo & Dixon 2021, §4.1).

<!-- p:p003 -->
Consider an 80 kg pressure safety valve (PSV) with no crane staging area nearby. If its removal requires a 110-tonne mobile crane, every two years, for the life of the plant, that single layout decision wastes tens of thousands of euros over the life of the plant (§1.2). The load is not the problem; a small crane could lift it if it could be positioned close enough. The problem is the working radius. Crane capacity falls as the radius increases, so a light load at a long radius requires a heavy crane. A crane staging area a few metres from the valve, or a davit above it, would have made each of those lifts a routine task.

<!-- p:p013 -->
A second case is a skid on which the equipment that needs maintenance is located in the middle, out of reach even for an articulated crane. Every removal then begins with the dismantling of what surrounds it: neighbouring equipment, piping, and in some cases part of the skid frame. The task grows from removing one item to dismantling several, and each component removed adds a joint to be remade and a risk of damage to equipment that was in working order.

<!-- p:p014 -->
In both cases the equipment itself was not at fault. The valve and the pump performed as designed. What was missing was a decision, taken once on the drawing board, on how they would be removed. This chapter treats that decision as a design requirement, to be taken early and for every item. It sets out design for maintenance as a philosophy, the rules that follow from it, and the one-page sheet that carries those rules into a project.

<!-- p:p004 -->
## 1.1 Principles

<!-- p:p005 -->
**Figure 1.1 — Design-for-maintenance principles sheet** (example: onshore process unit, front-end engineering design (FEED))

<!-- p:p006 -->
| # | Rule | Owner |
|---|------|-------|
| 1 | Every item has a defined maintenance method, routine work such as cleaning included. | Maintenance engineering |
| 2 | Every item that needs maintenance can be reached and removed, whatever the frequency. | Layout |
| 3 | Every removable item has a way out: lifting point, route and laydown zone. | Layout, maintenance engineering |
| 4 | Crane staging is planned next to every item that needs a mobile crane. | Layout, civil |
| 5 | No other item needs to be removed to get an item out, cable trays included. Every removal is two jobs: removal and reinstatement. | Layout, electrical |
| 6 | Skid items come out one by one, never with the skid. Written into the skid specification. | Package engineering, skid vendor |
| 7 | Piping stays: only the smallest necessary piece is removed, a removable spool with reachable flanges where the item cannot be freed otherwise. Supports carry the piping with the item removed. | Piping (supports and stress) |
| 8 | Every point that maintenance must reach is accessible, isolation points included. Blinding puts no piping load on the flanges. | Layout, piping, process |

<!-- p:p007 -->
*Issued to every discipline and skid vendor at the start of FEED, and revised whenever a model review shows that a rule is missing or wrongly worded; like the mechanical handling study (§1.3), the sheet has a life cycle. Part of the Mechanical Handling Philosophy (§7.1). Maintenance engineering runs the mechanical handling study and checks every rule; the Owner column names the discipline that must act.*

<!-- p:p009 -->
The design-for-maintenance (DfM) principles of Figure 1.1 are the rules that the engineering, procurement and construction (EPC) contractor, every discipline and every skid vendor receive at the start of the project and should follow. Each rule is written as a requirement that can be verified, and each has an owner, the discipline whose drawings change if the rule is not met. The sheet does not prescribe how to design: it defines the conditions a design must meet so that the plant can be maintained over its design life. These rules make up the core of the Mechanical Handling Philosophy (§7.1).

<!-- p:p023 -->
> *Design for function, for operation and for maintenance, at the same time. If it needs maintenance, it needs a way out, and the way out is decided before the layout is frozen.*

<!-- p:p024 -->
The principles sheet has 8 rules, and all are applications of this one principle. The first 5 apply to every item and are settled in the layout, while equipment can still be moved at low cost. The last 3 apply to skids, piping and access, and become concrete as the piping design and the vendor drawings develop. Each rule is explained below at the level of principle; the item-specific technical detail is given in Chapter 8, and the chapters that develop each rule further are named at the end of each section.

<!-- p:p050 -->
### 1.1.1 Rule 1: Every Item Has a Defined Maintenance Method

<!-- p:p051 -->
In automotive design every part that will be serviced has its service procedure defined while the vehicle is designed: what is removed, in which sequence, and with which tools. A process plant requires the same discipline. For every item that will need maintenance, the design team must be able to state what the maintenance is and how it will be performed: repair in place, partial dismantling, or removal to the workshop.

<!-- p:p052 -->
The maintenance method covers routine work as well as repair. Cleaning a filter, changing a strainer basket and pulling a tube bundle for cleaning are repeated many times more often than a breakdown repair. A small obstruction in a frequent task therefore costs more over the life of the plant than a large obstruction in a rare one. The item list with its maintenance methods is the starting point of the mechanical handling study and the input to the lifting matrix (Chapter 2).

<!-- p:p104 -->
### 1.1.2 Rule 2: Every Item Can Be Reached and Removed, Whatever the Frequency

<!-- p:p055 -->
Maintenance frequency and detailed maintenance requirements are client territory: they depend on the operator's maintenance strategy, the process conditions and operating experience that may not yet exist. Reachability is not client territory. The design team already knows that a pump, a valve or a PSV will need maintenance at some point in the life of the plant, so each such item is made reachable and removable, whatever the frequency turns out to be. Frequency decides how much is invested in the handling solution (Chapter 2) and how the reach is provided (Chapter 5, §5.3.2.1, The Access Rule); it never decides whether a way out exists. Where the client has not yet given a frequency, it is recorded as an assumption and revised when known.

<!-- p:p105 -->
### 1.1.3 Rule 3: Every Removable Item Has a Way Out

<!-- p:p056 -->
Reachable means more than visible in the model. A way out has three elements: a lifting point above the item or a hook approach to it, a route along which the item can be moved, and a laydown zone where it can be set down, inspected and loaded for transport. If any one of the three is missing, the item cannot be removed as planned. A hook approach needs the item under sky: a clear vertical path to the hook, not merely an outdoor position. A valve in the open air but fitted below a pipeline is not under sky. The route and the laydown zone are developed in the transportation philosophy (Chapter 3); the lifting points and permanent lifting devices in Chapter 5.

<!-- p:p106 -->
### 1.1.4 Rule 4: Crane Staging Is Planned Where a Mobile Crane Is Needed

<!-- p:p107 -->
Where an item is removed with a mobile crane, the crane needs a staging area within an acceptable working radius of the item: hardstanding of sufficient bearing capacity, space for the outriggers, and clearance for the boom. The PSV at the start of this chapter shows the consequence of omitting it. The required crane size is a function of load and radius, and a missing staging area converts a light lift into a heavy one. Crane position, staging and the preliminary lifting capacity calculation are developed in Chapter 4.

<!-- p:p108 -->
### 1.1.5 Rule 5: Nothing Else Has to Be Removed

<!-- p:p109 -->
The objective is to remove as few items as possible to reach the item that needs maintenance.[^2] Every removal automatically triggers a reinstatement: whatever is disconnected must be reconnected, and whatever is dismantled must be reassembled and checked. Each additional item removed therefore adds two jobs, not one, together with additional isolation, additional risk of damage and additional time. In the worst case, the item in the way is in service, and its removal forces a shutdown that the maintenance task itself did not require.

<!-- p:p114 -->
[^2]: In a list of aircraft maintainability factors from the Society of Automotive Engineers, Dhillon states the design goal "to provide access to failed parts that does not require removing other parts" (SAE 1990, cited in Dhillon 1999, Ch. 1).

<!-- p:p112 -->
The rule applies to neighbouring equipment and equally to items that are removable in principle but are not part of the task. Cable trays are the most frequent example. A cable tray can be dismantled, but its removal and reinstatement are separate jobs, carried out by a different discipline. Cable trays are therefore routed with maintenance access in mind: they must not obstruct the lifting point or the hook approach, the removal route, or the positioning of a floor crane or a mobile crane. The electrical discipline therefore co-owns this rule with layout. The removal route of each item is checked against the equipment and the cable trays around it, in the model, while the layout can still change, as part of the model reviews (Chapter 6).

<!-- p:p121 -->
Where an obstruction cannot be avoided, it is designed to come off. A roof over liftable equipment has a hatch or removable panels above the lift line. A gangway in front of an exchanger bundle is bolted, not welded. An enclosure panel has its own lifting points, so that nobody drills it for an eyebolt on site. A pipe on the lift path has a flange break and a removable spool. Designed removal turns an unplanned dismantling job, with cutting, welding and improvised rigging, into a planned step with its own reinstatement. A welded obstruction met on an operating plant is refitted with bolted joints at its first removal, so that the next intervention finds it designed to come off `[CHECK: author (D67)]`.

<!-- p:p117 -->
**The 7 phases of a maintenance activity.** The rule rests on the model of a maintenance activity that I use in practice: 7 phases, from preparation to post-maintenance (Table 1.1). The model is defined here once and used throughout the book: the lifting matrix, the handling work instruction, the shutdown handling procedure and the job card all refer to its phases (Chapters 2, 7 and 9). Its value lies in making the handling work visible. Named as a task, an activity is a single line, for example the overhaul of pump B. Broken down into phases, it shows how much of the work is not the overhaul itself but preparation, access, and the movement of the removable equipment part (§1.3) out and back `[CHECK: author wording, from "Its value lies" (1.1)]`.

<!-- p:p118 -->
**Table 1.1 — The 7 phases of a maintenance activity** (author's practice)

<!-- p:p119 -->
| Phase | Name | Content | Mechanical handling |
|-------|------|---------|---------------------|
| 1 | Preparation | Scaffolding, hoist placement, insulation removal | Yes: access and devices set up |
| 2 | Disassembly | Isolation from the process: electrical and instrument disconnection, pipe disconnection, blinding, manhole opening, cover removal | Access |
| 3 | LTS | Lifting, transportation, storage | Yes |
| 4 | Maintenance | The core activity | — |
| 5 | STL | Storage, transportation, lifting | Yes |
| 6 | Reassembly | Reconnection | Access |
| 7 | Post-maintenance | Painting, insulation, scaffolding removal, housekeeping | — `[ASK: author: phase 7 handling column (1.2)]` |

<!-- p:p120 -->
Mechanical handling sits in phases 1, 3 and 5, and in the access that phases 2 and 6 require. Phase 1 places the scaffolding and the hoist. Phase 3, lifting, transportation and storage (LTS), takes the part out and sets it down. Phase 5, storage, transportation and lifting (STL), brings it back. Phases 2 and 6 need no lift, but every flange, connection and cover broken or remade in them must be safely reachable. STL is the mirror of LTS: the same steps in reverse order. This is Rule 5 seen from the handling side. Every removal is two jobs, and every item in the way adds its own LTS and STL, and its own disassembly and reassembly, to the activity `[CHECK: author (D77)]`.

<!-- p:p135 -->
**Figure 1.3 — The 7 phases of a maintenance activity** (content specification: `figures/ch01-3.md`). The phases of Table 1.1 drawn as a U, with LTS facing STL and disassembly facing reassembly; the handling phases shaded.

<!-- p:p058 -->
### 1.1.6 Rule 6: Skid Items Come Out One by One

<!-- p:p059 -->
Rule 5 matters most for skids and packages, because they are often treated as a single piece of equipment. A skid is designed to be installed once: lifted onto its foundation during construction, with a large crane, an open site and free access on all sides. Yet a skid should be considered a grouping of maintainable and non-maintainable items. Construction conditions do not exist during operation. A complete skid is too heavy and too connected to be removed for maintenance; piping, cabling, instrument tubing and access platforms tie it to the surrounding plant. Each maintainable item on a skid must therefore be removable on its own, without the skid frame and without its neighbours.

<!-- p:p060 -->
This does not happen unless it is specified. A skid vendor designs to the specification, and system specifications seldom carry enough requirements for modularity (Gullo & Dixon 2021, §1.4.6). A maintainability requirement reaches the vendor only when it is flowed down in a form the vendor can verify (Gullo & Dixon 2021, §2.5.7). The requirement therefore belongs in the skid package specification. A sample clause:

<!-- p:p061 -->
> *Each item on the skid that requires maintenance shall be removable individually, without removing the skid, the skid frame or any other item, and without disconnecting piping other than the item's own connections and any removable spool provided for that purpose. The vendor shall show the removal route and lifting point for each such item on the general arrangement drawing.*

<!-- p:p110 -->
Compliance is verified at the vendor drawing review. Item-specific requirements for rotating machinery and other skid-mounted equipment are given in Chapter 8.

<!-- p:p063 -->
### 1.1.7 Rule 7: Piping Stays; Only the Smallest Piece Comes Out

<!-- p:p064 -->
The smallest necessary piece of piping is to be removed to free an item. When a pump or a valve is removed, the connected piping must remain in position, supported, without the item. Pipe supports are normally designed for the operating condition, in which the equipment nozzles may carry part of the piping load. Once the item is removed, that load path no longer exists: the piping deflects, the flanges move out of alignment, and reinstatement requires the piping to be forced back into position.

<!-- p:p065 -->
The rule therefore adds "item removed" as a design condition for the supports of piping connected to removable items. Decided during design, it costs a relocated or additional support. Discovered on site, it costs temporary supports, chain blocks and scaffolding at every intervention. Support design for individual item types is covered in Chapter 8.

<!-- p:p069 -->
Some items cannot be freed by disconnecting their own flanges alone, because the connected piping is too rigid or the item must move clear of adjacent equipment before it can be lifted. In these cases the smallest piece is a removable spool: a short flanged section of pipe that is removed first and gives the item room to move. A spool is only effective if it is designed for that purpose: placed where its removal actually frees the item, with flanges accessible for bolting, and with its own weight and handling considered. Spool arrangements for individual item types are given in Chapter 8.

<!-- p:p072 -->
### 1.1.8 Rule 8: Every Maintenance Point Is Reachable, Isolation Included

<!-- p:p137 -->
Rule 2 makes the item reachable for its removal. Rule 8 extends the same demand to every point that maintenance must reach while the item stays in place: isolation valves and blinding points, drains and vents, instruments, flanges to be broken and covers to be opened. Each is reached from grade, a platform or a permanent access, without temporary scaffolding for each intervention. These are the points that phases 2 and 6 of a maintenance activity work on (Table 1.1). An isolation point that cannot be reached safely is the one most at risk of being shortcut `[CHECK: author (D76)]`.

<!-- p:p073 -->
No item is removed from a live plant until it is isolated, drained, vented and, where the process requires it, purged. Where the isolation scheme calls for positive isolation, it is made at a blinding point, with a spade, a spectacle blind or the removal of a spool. The isolation philosophy must therefore be visible in the physical design, not only in the procedures.

<!-- p:p074 -->
Blinding points carry a second requirement. At every blinding point the piping on both sides is supported, so that the flanges carry no piping weight and can be spread to fit a spade or swing a spectacle blind without further measures. The orientation of the line does not change the rule, but a vertical run needs particular care: unless a support carries it, the weight of the line above rests on the blinding flange. Isolation arrangements for individual item types are given in Chapter 8.

<!-- p:p025 -->
## 1.2 Why Bother

<!-- p:p111 -->
Design for maintenance is not a new idea. It is established practice in product design and in automotive design, where the cost of maintenance is borne by the user and is visible in every service invoice. Two everyday examples show the principle; the plant case from the opening of this chapter then puts a number on it.

<!-- p:p027 -->
On cars built before light-emitting diode (LED) lamps, changing a headlight bulb was a 5-minute roadside task. On some models, however, the design required the removal of the front bumper to reach the lamp. The bulb cost a few euros; the task became a workshop visit charged by the hour. None of the parts was defective, and each performed its function. The cost arose entirely from the arrangement of the parts, and it was fixed on the day the arrangement was drawn. Every owner paid for that decision, at every bulb change, for the life of the vehicle.

<!-- p:p029 -->
Routine maintenance is part of everyday life, and at home it is carried out by the user, who in plant terms is the operator. A well-known manufacturer sold millions of a kitchen mixer whose lid could be cleaned neither in a dishwasher nor with a quick wipe. A pocket in the lid collects food and adds several minutes of work to every cleaning. At home, the user has the option of no longer using an appliance that is inconvenient to clean. A process plant has no such option: the task is repeated, by operators or maintenance operatives, for the life of the plant.

<!-- p:p123 -->
The 80 kg PSV of the opening is removed every 2 years. Over an illustrative plant life of 25 years that is 12 removals, at years 2, 4 and so on to 24. Assume that each removal with the 110-tonne crane costs 7,000 euros, including mobilisation, and that a 30-tonne crane on a staging area beside the valve would cost 2,000 euros. Both values are illustrative; each project uses its own crane rates `[CHECK: author (D70)]`. The layout decision then costs 5,000 euros at every removal, or 60,000 euros over the life of the plant before discounting.

<!-- p:p124 -->
Discounting does not change the conclusion. With 8% a year, the rate per 2-year interval is 1.08² − 1 = 0.1664, and the present value factor of Eq. 2.1 for 12 intervals is (1 − 1.1664⁻¹²) / 0.1664 = 5.06. The present value of the extra crane cost is 5,000 × 5.06 = 25,300 euros. That sum is paid by the operator, from the operating budget, for a decision the project took in an hour. Chapter 2 sets such recurring costs against the one-off cost of a provision, a staging area or a davit, with Eq. 2.2 and Eq. 2.3.

<!-- p:p033 -->
The principle is simple, yet it is broken on project after project, for three reasons. The first is sequence. Process design comes first, then layout, then piping, then the vendor packages. Each discipline works to its own deliverables and deadlines, and maintenance is not a deliverable of any of them. By the time the removal of an item is examined, the steel structure is drawn and the piping is routed around it.

<!-- p:p034 -->
The second reason is ownership. The project is measured on CAPEX and schedule; the operator inherits OPEX. A design team under pressure takes the saving that is visible today over a cost it will never be asked to pay. The same split is described for product engineering, where accountability for maintainability tasks may be divided across several engineering departments, with no single function responsible for starting and completing them (Gullo & Dixon 2021, §1.3).

<!-- p:p035 -->
The third reason is that a design deficient in maintainability fails without immediate consequence. It passes every design review that does not examine maintenance. It becomes apparent only years later, on site, when maintenance operatives find that the task cannot be carried out as intended and improvise a method instead; §5.2 tells what that looks like on a built plant. By then the design is unsafe, inefficient and uneconomic at the same time, and it remains so for the life of the plant.

<!-- p:p036 -->
## 1.3 What Design for Maintenance Means

<!-- p:p040 -->
**Design for maintenance**, as used in this book, is a philosophy: maintainability is a design requirement alongside function and operability, and it is decided at the drawing board. It is not a separate discipline that reviews the design once it is complete. Design and maintenance are treated as one field. The designer is expected to know how each item will be maintained, and the maintenance engineer is expected to take part in the design while it can still change.

<!-- p:p041 -->
For anyone designing for maintainability, "there is no substitute for first‐hand knowledge" of the system, including an understanding of how it is assembled and disassembled (Gullo & Dixon 2021, §1.1). In a process plant, that knowledge sits with the people who have broken the flanges, rigged the pumps and planned the crane lifts. Design for maintenance brings that knowledge to the drawing board.

<!-- p:p043 -->
Because maintainability is a cost curve, design for maintenance does not mean making every item as easy to maintain as possible. It means placing each item at the right point on its curve. A permanent monorail over a part lifted several times a year can repay its cost. The same monorail over a valve removed once in the life of the plant is steel, installation and periodic examination with almost no return. The choice between such solutions, with the cost of each over the life of the plant, is the subject of the lifting matrix (Chapter 2). The rules of §1.1 set the floor below the curve: whatever the frequency, every item has a way out.

<!-- p:p045 -->
Maintainability engineering is a mature field, and its design factors are set out in the literature; Gullo and Dixon list 8 of them (Gullo & Dixon 2021, §1.2). This book does not repeat that work. It takes two of the factors, accessibility and modularity. The literature already applies them to removal at the level of the equipment: units "should be removable along a straight or moderately curved line" (AMCP 706-134, 1972, cited in Dhillon 1999, Ch. 5). This book applies them where the equipment sits in a process plant: the removal route, the crane, the laydown zone and the 7 phases of a maintenance activity, so that equipment parts are removed and reinstated safely, efficiently and economically.

<!-- p:p125 -->
**Mechanical handling**, in this book, is the handling work of a maintenance activity that makes the maintenance itself possible: freeing a part from its place, lifting it, transporting it, setting it down, and the same steps back to reassembly, together with the access each step needs. In the 7 phases of Table 1.1 it is phases 1, 3 and 5 and the access of phases 2 and 6. The part is a **removable equipment part**, also called a removable equipment component or an equipment part: whatever is detached and moved as one load, whether a complete item, a component of it, or a piping piece such as a spool or a blind `[CHECK: author (D68)]`.

<!-- p:p126 -->
The **mechanical handling study** records, for every maintenance activity on the plant, how each removable equipment part is removed, lifted, moved to a laydown zone and sent to the workshop, how it comes back, and which device does each step. Its unit is the maintenance activity, not the item: one activity may involve several items, and one item several activities. The study starts from the item list of Rule 1 early in design and is revised through the model reviews, construction and operation (Chapter 7). It is never a one-off deliverable `[CHECK: author (D69)]`.

<!-- p:p047 -->
On a project, the mechanical handling study is carried out by maintenance engineering. Mechanical handling is involved in every rule of the principles sheet: it raises the question, checks the answer and records the decision. It does not own the drawings. The layout designer relocates the equipment, the piping designer modifies supports and spools, the structural engineer adds steel, and the vendor revises the skid; the Owner column names the discipline that must act. Maintenance engineering sits on both sides of the contract. The client's maintenance engineering issues the client's mechanical handling philosophy; the EPC contractor's maintenance engineering builds the project edition, Revision A, on it and adds the project studies (§7.1.3). The two settle mechanical handling at the model reviews (Chapter 6).

<!-- p:p083 -->
## 1.4 On Site: A Two-Pump Skid

<!-- p:p085 -->
The example is a pump skid on an onshore process unit with two centrifugal pumps, A and B, in duty/standby service. The main data are:

<!-- p:p086 -->
- each pump with its motor on a common baseplate, about 1.8 t per set, of which the motor about 0.6 t;
- suction 6 in, discharge 4 in, both with isolation valves on the skid;
- skid footprint about 6 m × 3 m, with the pumps side by side along its length, the suction header running between them, and pump B at the end nearest the access road;
- a pipe rack on one long side, a cable tray along the other, and 5 m of clear headroom above the skid, with no steel over it;
- a crane staging area and a laydown zone beside the access road, at the short end of the skid next to pump B.

<!-- p:p136 -->
**Figure 1.4 — The two-pump skid and the way out of pump B** (content specification: `figures/ch01-4.md`). Plan of the skid with the pipe rack, the cable tray, the staging area and the laydown zone on the access road, and the hook path from pump B that passes over neither pump A nor the pipe rack.

<!-- p:p089 -->
The task is to remove pump B for workshop repair while pump A remains in service. The removal follows the rules of the principles sheet:

<!-- p:p090 -->
1. **Method (Rule 1).** Pump B is removed as a complete set, pump and motor on their baseplate section, and repaired in the workshop. The baseplate section is bolted to the skid frame, not grouted `[CHECK: author (D17)]`.
2. **Isolation (Rule 8).** The motor of pump B is electrically isolated and disconnected. The suction and discharge valves of pump B are closed, the pump is drained and vented, and blinds are fitted at the flanges between the valves and the pump. Both blinding points are reachable from the skid floor, and the piping on each side carries its own support, so the flanges can be spread without load.
3. **Spool (Rule 7).** A short spool on the suction side is removed to give the set room to move clear of the header. It is lifted out by the same mobile crane before the set, so no lifting point over the skid is needed.
4. **Piping (Rule 7).** With the set and the spool removed, the suction and discharge piping remains on its supports, and the flanges remain aligned for reinstatement.
5. **Lift (Rules 3 and 4).** The set is lifted at its designated lifting points by a mobile crane on the staging area at the short end of the skid, within working radius of pump B. The load is slewed away from the skid, never over pump A, which stays in service, or over the pipe rack. A lift over live plant is a constraint of its own (§2.3.7, §3.3.8); here the layout avoids it.
6. **Way out (Rule 3).** The set is landed in the laydown zone beside the access road and loaded onto a truck for the workshop.
7. **Skid (Rules 5 and 6).** At no point are pump A, the skid frame or the header disturbed. Pump A stays in service while pump B is removed (§2.3.7).

<!-- p:p092 -->
In the vendor's first general arrangement drawing, pump B sat between pump A and the cable tray, with no free end towards the road, and the suction header was routed above it with no spool break. Removing pump B would have required the header to be disconnected, taking pump A out of service as well. Rule 6 identified the deficiency at the vendor drawing review. The vendor moved pump B to the road end, relocated the header, added the suction spool and showed the removal route on the drawing. During design, the correction cost one drawing revision. On site, it would have meant reworking the skid piping with both pumps stopped; left as built, every repair of pump B would have stopped both pumps.

<!-- p:p093 -->
## 1.5 Traps

<!-- p:p094 -->
- **Maintenance access treated as a layout afterthought.** By the time it is requested, the space has been allocated to something else.
- **Pipe supports designed for the operating condition only.** The piping hangs on the pump flanges when the pump is removed, and reinstatement requires the piping to be forced into position.
- **Blinding flanges that cannot be reached safely.** Every isolation then requires scaffolding, and isolations are at risk of being shortcut.
- **Skid specifications silent on individual removal.** The vendor builds what is cheapest to fabricate, and the complete skid becomes the smallest removable unit.
- **Cable trays routed without regard to maintenance.** They are removable in principle, but each removal adds a removal and a reinstatement by another discipline to every intervention.
- **Frequency used as an argument against access.** Frequency decides how much is invested in the handling solution, never whether a way out exists.
- **A principles sheet without owners.** Rules that are agreed but assigned to no discipline do not survive schedule pressure.

<!-- p:p095 -->
## 1.6 Back to the Drawing Board

<!-- p:p096 -->
This chapter introduces the feedback loop used throughout the book. While the project is in FEED, every handling finding that is unsafe, uneconomic or inefficient is returned to the disciplines that can still correct it: layout, piping, instrumentation, valve placement and skid design. An oversized crane points to a missing staging area. A pump that cannot be removed points to a skid that needs rearranging. A blind that cannot be fitted points to a support that needs relocating.

<!-- p:p097 -->
Findings travel through two channels. The Mechanical Handling Philosophy (§7.1) records the principles and the decisions, starting with the principles sheet. The model reviews at 30, 60 and 90% (Chapter 6) are where each finding is raised, assigned to an owner and closed. After the 90% review the loop no longer reaches the design at low cost: from then on, findings become construction changes or documented workarounds, and the as-built review (§6.3.8) checks what was actually built. Chapter 7 follows the study through these stages. Every chapter of this book ends by stating what its subject feeds back into this loop.

<!-- p:p098 -->
## 1.7 Checklist

<!-- p:p099 -->
**Checklist 1 — Design for maintenance** (form; copy and fill in; Y yes, N no, NA not applicable)

<!-- p:p128 -->
| Project | | Unit or area | |
|---|---|---|---|
| Stage | ☐ 30% ☐ 60% ☐ 90% ☐ as-built ☐ operation | Revision | |
| Reviewer | | Date | |

<!-- p:p129 -->
| No. | Part A: per item (check per item; fill in the grid below) | Reference |
|---|---|---|
| C1.1 | Maintenance method defined: repair in place, partial dismantling or removal; routine work included | Rule 1, §1.1.1 |
| C1.2 | Reachable and removable whatever the frequency; assumed frequency recorded where the client has not given one | Rule 2, §1.1.2 |
| C1.3 | Way out complete: lifting point or hook approach under sky, removal route, laydown zone | Rule 3, §1.1.3 |
| C1.4 | Crane staging area within working radius where a mobile crane is needed | Rule 4, §1.1.4 |
| C1.5 | Removable without removing any other item; cable trays clear of the lifting point, hook approach, removal route and crane positions | Rule 5, §1.1.5 |
| C1.6 | Any unavoidable obstruction designed to come off: bolted, with its own lifting points | Rule 5, §1.1.5 |
| C1.7 | Skid item removable on its own; each unit of a spared pair removable with its partner in service | Rule 6, §1.1.6 |
| C1.8 | Piping supported with the item removed | Rule 7, §1.1.7 |
| C1.9 | Spool breaks provided where needed; flanges reachable; spool weight known | Rule 7, §1.1.7 |
| C1.10 | Every maintenance point reachable without temporary access, isolation and blinding points included; piping supported on both sides of each blinding point, no load on the flanges | Rule 8, §1.1.8 |

<!-- p:p130 -->
| Item tag | C1.1 | C1.2 | C1.3 | C1.4 | C1.5 | C1.6 | C1.7 | C1.8 | C1.9 | C1.10 | Remark |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |
| | | | | | | | | | | | |
| | | | | | | | | | | | |

<!-- p:p131 -->
| No. | Part B: whole project | Y | N | NA | Evidence or reference | Remark |
|---|---|---|---|---|---|---|
| C1.11 | Principles sheet issued to every discipline and skid vendor at the start of FEED | | | | | |
| C1.12 | Owner recorded for every rule on the principles sheet | | | | | |
| C1.13 | Individual-removal clause in every skid package specification; compliance checked at the vendor drawing review | | | | | |
| C1.14 | Principles sheet revised after each model review where a rule was missing or wrongly worded | | | | | |

<!-- p:p132 -->
| Open items carried to the finding list | Owner | Due |
|---|---|---|
| | | |
| | | |

<!-- p:p133 -->
| Sign-off | Name and discipline | Signature | Date |
|---|---|---|---|
| Prepared (maintenance engineering) | | | |
| Checked | | | |
| Accepted (client maintenance engineering) | | | |
| Accepted (EPC contractor's maintenance engineering) | | | |

<!-- p:p100 -->
## 1.8 Takeaways

<!-- p:p101 -->
- **One page holds the principles.** A one-page principles sheet of verifiable rules, each with an owning discipline, goes to every discipline and vendor at the start of the project and is revised whenever a review shows a rule missing or wrongly worded.
- **Maintenance is designed in, not added later.** Function, operation and maintenance are decided together, at the drawing board.
- **A small saving in capital expenditure can cost an order of magnitude more in operating expenditure.** The project makes the saving; the operator pays for it for decades.
- **Maintainability is a cost curve, not a binary property.** Each item needs its own balance between the cost to build and the cost to maintain.
- **Every item has a defined way out, whatever the frequency.** If it needs maintenance, its removal method is known before the layout is frozen; the client decides how often, design ensures that it can be done at all.
- **Remove items, not skids.** Skid vendors must be required, in their specification, to make each item removable on its own.
- **Every removal is two jobs.** Whatever is removed must be reinstated, so the aim is to remove as few items as possible, cable trays included.
- **Piping stays; only the smallest piece comes out.** Pipe supports are designed for the item-removed condition, not only for operation.
- **Every maintenance point is reachable, isolation included.** Blinding points are accessible, and blinding puts no piping load on the flanges.
- **Findings go back to the drawing board while it is still cheap.** After the last model review of the design, at 90% completion, a correction becomes a construction change or a workaround instead of a drawing revision.

<!-- p:p102 -->
## References

<!-- p:p103 -->
AMCP 706-134 (1972). *Engineering Design Handbook: Maintainability Guide for Design*. Department of Defense (cited in Dhillon 1999).
Dhillon, B. S. (1999). *Engineering Maintainability: How to Design for Reliability and Easy Maintenance*. Gulf Publishing.
Gullo, L. J. and Dixon, J. (eds.) (2021). *Design for Maintainability*. Wiley.
SAE (1990). *Reliability, Maintainability, and Supportability Guidebook*, G-11. Society of Automotive Engineers.
