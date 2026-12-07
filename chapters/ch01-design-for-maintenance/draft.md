<!-- p:p001 -->
# 1 Design for Maintenance as a Philosophy

<!-- p:p002 -->
Maintenance starts on the drawing board, not in the field. The field is where it gets repeated, for decades. A design decision taken in an hour can save or waste thousands of hours of work over the life of the plant. A small saving in CAPEX can cost an order of magnitude more in OPEX, and the party that makes the saving is rarely the party that pays for it. The project closes its books at handover; the operator pays for every intervention that follows.

<!-- p:p038 -->
The literature separates two terms that are easily confused. **Maintainability** is a property of the design: the ability of an item to be kept in, or restored to, a specified condition when maintenance is performed by people with given skills, using given procedures and resources (DoD Directive 5000.40, as quoted in Gullo & Dixon 2021, §2.3). **Maintenance engineering** is the activity that plans and supports the maintenance itself. Gullo and Dixon stress that the two are closely tied but very different (§2.3). This book works at the point where they meet. Maintainability is decided by designers; the knowledge of what maintenance actually needs comes from the people who have carried it out.

<!-- p:p012 -->
Maintainability of equipment is not a binary property. It is a cost curve, on which maintenance cost and production cost (design and manufacturing) must find their optimum. At one end of the curve sits equipment that is cheap to design and build but expensive every time it is maintained: no lifting points, no access, piping that has to be dismantled before anything can move. At the other end sits equipment so easy to maintain that it costs more to build than it will ever save. The optimum lies between the two, and it is different for every item. A valve removed once in the life of the plant does not justify the same investment as a pump removed every year; Chapter 2 turns that judgement into a score. The literature makes the same point from the cost side: most of a system's life cycle cost is committed before the design baseline is set (Gullo & Dixon 2021, §4.1).

<!-- p:p003 -->
Consider an 80 kg pressure safety valve (PSV) with no crane staging area nearby. If its removal requires a 110-tonne mobile crane, every two years, for the life of the plant, that single layout decision wastes thousands of euros. The load is not the problem; a small crane could lift it if it could be positioned close enough. The problem is the working radius. Crane capacity falls as the radius increases, so a light load at a long radius requires a heavy crane. A crane staging area a few metres from the valve, or a davit above it, would have made each of those lifts a routine task.

<!-- p:p013 -->
A second case is a skid on which the equipment that needs maintenance is located in the middle, out of reach even for an articulated crane. Every removal then begins with the dismantling of what surrounds it: neighbouring equipment, piping, and in some cases part of the skid frame. The task grows from removing one item to dismantling several, and each component removed adds a joint to be remade and a risk of damage to equipment that was in working order.

<!-- p:p014 -->
In both cases the equipment itself was not at fault. The valve and the pump performed as designed. What was missing was a decision, taken once on the drawing board, on how they would be removed. This chapter treats that decision as a design requirement, to be taken early and for every item. It sets out design for maintenance as a philosophy, the rules that follow from it, and the one-page sheet that carries those rules into a project.

<!-- p:p004 -->
## 1.1 Where We End Up

<!-- p:p005 -->
**Figure 1.1 — Design-for-maintenance principles sheet** (example: onshore process unit, FEED)

<!-- p:p006 -->
| # | Rule | Owner |
|---|------|-------|
| 1 | Every item has a defined maintenance method, routine work such as cleaning included. | Maintenance engineering |
| 2 | Every item that needs maintenance can be reached and removed, whatever the frequency. | Layout |
| 3 | Every removable item has a way out: lifting point, route and laydown area. | Layout, maintenance engineering |
| 4 | Crane staging is planned next to every item that needs a mobile crane. | Layout, civil |
| 5 | No other item needs to be removed to get an item out, cable trays included. Every removal is two jobs: removal and reinstatement. | Layout, electrical |
| 6 | Skid items come out one by one, never with the skid. Written into the skid specification. | Package engineering, skid vendor |
| 7 | Piping stays. Supports carry the piping with the item removed. | Piping (supports and stress) |
| 8 | Where an item cannot be freed otherwise, a removable spool is provided, with reachable flanges. | Piping |
| 9 | Isolation points are reachable, and blinding puts no piping load on the flanges. | Piping, process |

<!-- p:p007 -->
*Issued to every discipline and skid vendor at the start of FEED. Part of the Mechanical Handling Philosophy (§7.1). Maintenance engineering runs the mechanical handling study and checks every rule; the Owner column names the discipline that must act.*

<!-- p:p008 -->
[CHECK: owners of rules 6 and 9 are a proposal; author to confirm.]

<!-- p:p009 -->
Figure 1.1 is the output of this chapter: one page of rules that every discipline and every skid vendor receives at the start of the project. Each rule is written as a requirement that can be verified, and each has an owner, the discipline whose drawings change if the rule is not met. The sheet does not prescribe how to design. It defines the conditions a design must meet so that the plant can be maintained over its design life [CHECK: typical design life to quote]. The sheet is revised whenever a model review shows that a rule is missing or wrongly worded; like the mechanical handling study itself, it has a life cycle. Section 1.2 explains each rule.

<!-- p:p022 -->
## 1.2 The Rules

<!-- p:p023 -->
> *Design for function, for operation and for maintenance, at the same time. If it needs maintenance, it needs a way out, and the way out is decided before the layout is frozen.*

<!-- p:p024 -->
The nine rules of the principles sheet are applications of this one principle. The first five apply to every item and are settled in the layout, while equipment can still be moved at low cost. The last four apply to skids, piping and isolation, and become concrete as the piping design and the vendor drawings develop. Each rule is explained below at the level of principle; the item-specific technical detail is given in Chapter 8, and the chapters that develop each rule further are named at the end of each section.

<!-- p:p050 -->
### 1.2.1 Rule 1: Every Item Has a Defined Maintenance Method

<!-- p:p051 -->
In automotive design every part that will be serviced has its service procedure defined while the vehicle is designed: what is removed, in which sequence, and with which tools [CHECK: author's wording for the automotive comparison]. A process plant requires the same discipline. For every item that will need maintenance, the design team must be able to state what the maintenance is and how it will be performed: repair in place, partial dismantling, or removal to the workshop.

<!-- p:p052 -->
The maintenance method covers routine work as well as repair. Cleaning a filter, changing a strainer basket and pulling a tube bundle for cleaning are repeated many times more often than a breakdown repair. A small obstruction in a frequent task therefore costs more over the life of the plant than a large obstruction in a rare one. The item list with its maintenance methods is the starting point of the mechanical handling study and the input to the lifting matrix (Chapter 2).

<!-- p:p104 -->
### 1.2.2 Rule 2: Every Item Can Be Reached and Removed, Whatever the Frequency

<!-- p:p055 -->
Maintenance frequency and detailed maintenance requirements are client territory. They depend on the operator's maintenance strategy, the process conditions and operating experience that may not yet exist. Reachability is not client territory. The design team already knows that a pump, a valve or a PSV will need maintenance at some point in the life of the plant. Each such item must therefore be reachable and removable, whatever the frequency turns out to be. Frequency determines how much is invested in the handling solution (Chapter 2); it never determines whether a way out exists. Where the client has not yet given a frequency, it is recorded as an assumption and revised when known.

<!-- p:p105 -->
### 1.2.3 Rule 3: Every Removable Item Has a Way Out

<!-- p:p056 -->
Reachable means more than visible in the model. A way out has three elements: a lifting point above the item or a hook approach to it, a route along which the item can be moved, and a laydown area where it can be set down, inspected and loaded for transport. If any one of the three is missing, the item cannot be removed as planned. The route and the laydown area are developed in the transportation philosophy (Chapter 3); the lifting points and permanent lifting devices in Chapter 5.

<!-- p:p106 -->
### 1.2.4 Rule 4: Crane Staging Is Planned Where a Mobile Crane Is Needed

<!-- p:p107 -->
Where an item is removed with a mobile crane, the crane needs a staging area within an acceptable working radius of the item: hardstanding of sufficient bearing capacity, space for the outriggers, and clearance for the boom. The PSV at the start of this chapter shows the consequence of omitting it. The required crane size is a function of load and radius, and a missing staging area converts a light lift into a heavy one. Crane position, staging and the preliminary lifting capacity calculation are developed in Chapter 4.

<!-- p:p108 -->
### 1.2.5 Rule 5: Nothing Else Has to Be Removed

<!-- p:p109 -->
The objective is to remove as few items as possible to reach the item that needs maintenance. Every removal automatically triggers a reinstatement: whatever is disconnected must be reconnected, and whatever is dismantled must be reassembled and checked. Each additional item removed therefore adds two jobs, not one, together with additional isolation, additional risk of damage and additional time. In the worst case, the item in the way is in service, and its removal forces a shutdown that the maintenance task itself did not require.

<!-- p:p112 -->
The rule applies to neighbouring equipment and equally to items that are removable in principle but are not part of the task. Cable trays are the most frequent example. A cable tray can be dismantled, but its removal and reinstatement are separate jobs, carried out by a different discipline. Cable trays are therefore routed with maintenance access in mind: they must not obstruct the lifting point or the hook approach, the removal route, or the positioning of a floor crane or a mobile crane. The owner of this rule is therefore not only layout but also the electrical discipline. The removal route of each item is checked against the equipment and the cable trays around it, in the model, while the layout can still change, as part of the model reviews (Chapter 6).

<!-- p:p058 -->
### 1.2.6 Rule 6: Skid Items Come Out One by One

<!-- p:p059 -->
A skid is designed to be installed once: lifted onto its foundation during construction, with a large crane, an open site and free access on all sides. None of these conditions exist during operation. A complete skid is too heavy and too connected to be removed for maintenance; piping, cabling, instrument tubing and access platforms tie it to the surrounding plant. Each item on a skid that needs maintenance must therefore be removable on its own, without the skid frame and without its neighbours.

<!-- p:p060 -->
This does not happen unless it is specified. A skid vendor designs to the specification, and specifications rarely require it. Gullo and Dixon observe that system specifications generally contain insufficient requirements for modularity, and that maintainability requirements must be flowed down to vendors in a form the vendor can verify (Gullo & Dixon 2021, §1.4.6 and §2.5.7). The requirement therefore belongs in the skid package specification. A sample clause:

<!-- p:p061 -->
> *Each item on the skid that requires maintenance shall be removable individually, without removing the skid, the skid frame or any other item, and without disconnecting piping other than the item's own connections and any removable spool provided for that purpose. The vendor shall show the removal route and lifting point for each such item on the general arrangement drawing.* [CHECK: author to confirm clause wording]

<!-- p:p110 -->
Compliance is verified at the vendor drawing review. Item-specific requirements for rotating machinery and other skid-mounted equipment are given in Chapter 8.

<!-- p:p063 -->
### 1.2.7 Rule 7: Piping Stays

<!-- p:p064 -->
Piping is not removed to free an item. When a pump or a valve is removed, the connected piping must remain in position, supported, without the item. Pipe supports are normally designed for the operating condition, in which the equipment nozzles may carry part of the piping load. Once the item is removed, that load path no longer exists: the piping deflects, the flanges move out of alignment, and reinstallation requires the piping to be forced back into position.

<!-- p:p065 -->
The rule therefore adds "item removed" as a design condition for the supports of piping connected to removable items. Decided during design, it costs a relocated or additional support. Discovered on site, it costs temporary supports, chain blocks and scaffolding at every intervention. Support design for individual item types is covered in Chapter 8.

<!-- p:p067 -->
[ASK: anecdote] **From the field.** *A job where the piping dropped or hung on the flanges once the item was out: what happened, what it cost, and what the design should have done. 3–6 sentences.*

<!-- p:p068 -->
### 1.2.8 Rule 8: Removable Spools Where Needed

<!-- p:p069 -->
Some items cannot be freed by disconnecting their own flanges alone, because the connected piping is too rigid or the item must move clear of adjacent equipment before it can be lifted. In these cases a removable spool is provided: a short flanged section of pipe that is removed first and gives the item room to move. A spool is only effective if it is designed for that purpose: placed where its removal actually frees the item, with flanges accessible for bolting, and with its own weight and handling considered. Spool arrangements for individual item types are given in Chapter 8.

<!-- p:p072 -->
### 1.2.9 Rule 9: Isolation Is Designed In

<!-- p:p073 -->
No item is removed from a live plant until it is isolated, and on most process systems this means positive isolation by blinding [CHECK: isolation standard or company practice to cite]. The isolation philosophy must therefore be visible in the physical design, not only in the procedures.

<!-- p:p074 -->
Blinding points must be accessible from grade, a platform or a permanent access, without temporary scaffolding for each isolation. In vertical runs no piping weight may rest on the blinding flanges, because the flanges must be spread to insert the blind. In horizontal runs isolation is provided by spades or spectacle blinds [ASK: preferred term], or by removable spools, with sufficient support on both sides for the blind to be fitted without further measures. Isolation arrangements for individual item types are given in Chapter 8.

<!-- p:p076 -->
[ASK: anecdote] **From the field.** *A blinding point that could not be reached safely, or a flange carrying piping weight during blinding. 3–6 sentences.*

<!-- p:p025 -->
## 1.3 Why Bother

<!-- p:p111 -->
Design for maintenance is not a new idea. It is established practice in product design and in automotive design, where the cost of maintenance is borne by the user and is visible in every service invoice. Two everyday examples show the principle more clearly than any plant example.

<!-- p:p026 -->
### 1.3.1 The Headlight Bulb

<!-- p:p027 -->
On cars built before LED lamps, changing a headlight bulb was a five-minute roadside task. On some models, however, the design required the removal of the front bumper to reach the lamp. The bulb cost a few euros; the task became a workshop visit charged by the hour. None of the parts was defective, and each performed its function. The cost arose entirely from the arrangement of the parts, and it was fixed on the day the arrangement was drawn. Every owner paid for that decision, at every bulb change, for the life of the vehicle.

<!-- p:p028 -->
### 1.3.2 The Mixer Lid

<!-- p:p029 -->
Routine maintenance is part of everyday life, and at home it is carried out by the user, who in plant terms is the operator. A well-known manufacturer sold millions of a kitchen mixer whose lid could be cleaned neither in a dishwasher nor with a quick wipe. A pocket in the lid collects food and adds several minutes of work to every cleaning. At home, the user has the option of no longer using an appliance that is inconvenient to clean. A process plant has no such option: the task is repeated, by operators or maintenance crews, for the life of the plant.

<!-- p:p030 -->
### 1.3.3 The Plant Version

<!-- p:p031 -->
[ASK: anecdote] *The author's own case, told in first person: a pump that could not come out of its skid without unbolting half the piping around it. What happened, how long it took, what it cost (crane, scaffolding, lost production), and what the design should have done.*

<!-- p:p032 -->
## 1.4 Why It Keeps Happening

<!-- p:p033 -->
The principle is simple, yet it is broken on project after project, for three reasons. The first is sequence. Process design comes first, then layout, then piping, then the vendor packages. Each discipline works to its own deliverables and deadlines, and maintenance is not a deliverable of any of them. By the time the removal of an item is examined, the steel structure is drawn and the piping is routed around it.

<!-- p:p034 -->
The second reason is ownership. The project is measured on CAPEX and schedule; the operator inherits OPEX. A design team under pressure takes the saving that is visible today over a cost it will never be asked to pay. Gullo and Dixon describe the same pattern in product engineering: maintainability tasks are distributed across departments, accountability is not clearly established, and no single function is responsible for starting and completing them (Gullo & Dixon 2021, §1.3).

<!-- p:p035 -->
The third reason is that a design deficient in maintainability fails without immediate consequence. It passes every design review that does not examine maintenance. It becomes apparent only years later, on site, when a maintenance crew finds that the task cannot be carried out as intended. By then the design is unsafe, inefficient and uneconomic at the same time, and it remains so for the life of the plant.

<!-- p:p036 -->
## 1.5 What Design for Maintenance Means

<!-- p:p039 -->
### 1.5.1 A Philosophy, Not an Afterthought

<!-- p:p040 -->
**Design for maintenance**, as used in this book, is a philosophy: maintainability is a design requirement alongside function and operability, and it is decided at the drawing board. It is not a separate discipline that reviews the design once it is complete. Design and maintenance are treated as one field. The designer is expected to know how each item will be maintained, and the maintenance engineer is expected to take part in the design while it can still change.

<!-- p:p041 -->
Gullo and Dixon make the same point from the product side: there is no substitute for first-hand knowledge of how a system is assembled and disassembled (Gullo & Dixon 2021, §1.1). In a process plant, that knowledge sits with the people who have broken the flanges, rigged the pumps and planned the crane lifts. Design for maintenance brings that knowledge to the drawing board.

<!-- p:p042 -->
### 1.5.2 The Floor Below the Cost Curve

<!-- p:p043 -->
Because maintainability is a cost curve, design for maintenance does not mean making every item as easy to maintain as possible. It means placing each item at the right point on its curve. A permanent monorail over a pump removed every year may repay its cost many times over. The same monorail over a valve removed once in the life of the plant represents steel, installation and periodic inspection with almost no return. The choice between such solutions is the subject of the lifting matrix (Chapter 2). The rules in Section 1.2 set the floor below the curve: whatever the frequency, every item has a way out.

<!-- p:p044 -->
### 1.5.3 Where This Book Sits

<!-- p:p045 -->
Maintainability engineering is a mature field. Gullo and Dixon list eight factors for design consideration: part standardization, structure modularization, kit packaging, part interchangeability, human accessibility, fault detection, fault isolation and part identification (Gullo & Dixon 2021, §1.2). Blanchard and colleagues treat maintainability as part of the design from the earliest concept stage [CHECK: Blanchard et al., edition and section]. This book does not repeat that work. It takes two of the eight factors, accessibility and modularity, and applies them to a problem the general literature barely covers: the removal and reinstallation of heavy items in a process plant, safely, efficiently and economically.

<!-- p:p046 -->
### 1.5.4 Who Does What

<!-- p:p047 -->
On a project, the mechanical handling study is carried out by maintenance engineering. Mechanical handling is involved in every rule of the principles sheet: it raises the question, checks the answer and records the decision. It does not own the drawings. The layout designer relocates the equipment, the piping designer modifies supports and spools, the structural engineer adds steel, and the vendor revises the skid. The principles sheet makes this division explicit: maintenance engineering checks every rule, and the Owner column names the discipline that must act.

<!-- p:p083 -->
## 1.6 On Site: A Two-Pump Skid

<!-- p:p084 -->
### 1.6.1 The Skid

<!-- p:p085 -->
The example is a pump skid on an onshore process unit with two centrifugal pumps, A and B, in duty/standby service. All figures in this example are proposed for illustration [CHECK: author to confirm or replace every value]:

<!-- p:p086 -->
- each pump with its motor on a common baseplate, about 1.8 t per set, of which the motor about 0.6 t;
- suction 6 in, discharge 4 in, both with isolation valves on the skid;
- skid footprint about 6 m × 3 m, with the pumps side by side and the suction header running between them;
- a pipe rack on one long side, a cable tray along the other, and 5 m of clear headroom above the skid.

<!-- p:p087 -->
*[Figure 1.2 — Skid layout sketch, to be drawn.]*

<!-- p:p088 -->
### 1.6.2 Removing Pump B

<!-- p:p089 -->
The task is to remove pump B for workshop repair while pump A remains in service. The removal follows the rules of the principles sheet:

<!-- p:p090 -->
1. **Method (Rule 1).** Pump B is removed as a complete set, pump and motor on the baseplate section, and repaired in the workshop.
2. **Isolation (Rule 9).** The suction and discharge valves of pump B are closed and blinds are fitted at the flanges between the valves and the pump. Both blinding points are accessible from the skid floor, and the piping above the vertical discharge is carried by its own support, so the flanges can be spread without load.
3. **Spool (Rule 8).** A short spool on the suction side is removed to give the pump room to move clear of the header. Its weight [CHECK: value] allows handling with a chain block from the lifting beam.
4. **Piping (Rule 7).** With the pump and the spool removed, the suction and discharge piping remains on its supports, and the flanges remain aligned for reinstallation.
5. **Lift (Rules 3 and 4).** The set is lifted from its designated lifting points by a mobile crane positioned on the staging area beside the skid, within working radius of pump B [CHECK: crane size and radius].
6. **Way out (Rule 3).** The set is landed in the laydown area beside the access road and loaded onto a truck for the workshop.
7. **Skid (Rules 5 and 6).** At no point are pump A, the skid frame or the header disturbed. Pump A remains in service.

<!-- p:p091 -->
### 1.6.3 What the Vendor's First Design Got Wrong

<!-- p:p092 -->
In the vendor's first general arrangement drawing, pump B was located between pump A and the cable tray, with the suction header routed above it and no spool break. Removing pump B would have required the header to be disconnected, taking pump A out of service as well. Rule 6 identified the deficiency at the vendor drawing review. The vendor relocated the header, added the suction spool and showed the removal route on the drawing. During design, the correction cost one drawing revision. Discovered on site, it would not have been corrected at all, and every repair of pump B would have required both pumps to be shut down.

<!-- p:p093 -->
## 1.7 Traps

<!-- p:p094 -->
- **Maintenance access treated as a layout afterthought.** By the time it is requested, the space has been allocated to something else.
- **Pipe supports designed for the operating condition only.** The piping hangs on the pump flanges when the pump is removed, and reinstallation requires the piping to be forced into position.
- **Blinding flanges that cannot be reached safely.** Every isolation then requires scaffolding, and isolations are at risk of being shortcut.
- **Skid specifications silent on individual removal.** The vendor builds what is cheapest to fabricate, and the complete skid becomes the smallest removable unit.
- **Cable trays routed without regard to maintenance.** They are removable in principle, but each removal adds a removal and a reinstatement by another discipline to every intervention.
- **Frequency used as an argument against access.** Frequency decides how much is invested in the handling solution, never whether a way out exists.
- **A principles sheet without owners.** Rules that are agreed but assigned to no discipline do not survive schedule pressure.

<!-- p:p095 -->
## 1.8 Back to the Drawing Board

<!-- p:p096 -->
This chapter introduces the feedback loop used throughout the book. While the project is in FEED, every handling finding that is unsafe, uneconomic or inefficient is returned to the disciplines that can still correct it: layout, piping, instrumentation, valve placement and skid design. An oversized crane points to a missing staging area. A pump that cannot be removed points to a skid that needs rearranging. A blind that cannot be fitted points to a support that needs relocating.

<!-- p:p097 -->
Findings travel through two channels. The Mechanical Handling Philosophy (§7.1) records the principles and the decisions, starting with the principles sheet. The model reviews at 30, 60 and 90% (Chapter 6) are where each finding is raised, assigned to an owner and closed. After the 90% review the loop no longer reaches the design at low cost; from then on, findings become construction changes or documented workarounds (Chapter 7). Every chapter of this book ends by stating what its subject feeds back into this loop.

<!-- p:p098 -->
## 1.9 Checklist

<!-- p:p099 -->
> **Checklist 1 — Design for maintenance, per item**
>
> ☐ Maintenance method defined (repair in place, partial dismantling or removal)
> ☐ Reachable: lifting point or hook approach, removal route, laydown area
> ☐ Crane staging area within working radius where a mobile crane is needed
> ☐ Removable without removing any other item; cable trays clear of the lifting point, removal route and crane positions
> ☐ Skid item removable on its own; requirement in the skid specification
> ☐ Piping supported with the item removed
> ☐ Spool breaks provided where needed, flanges accessible, spool weight known
> ☐ Isolation points accessible without temporary access
> ☐ Blinding possible without piping load on the flanges
> ☐ Rule owners recorded on the principles sheet

<!-- p:p100 -->
## 1.10 Takeaways

<!-- p:p101 -->
- **Maintenance is designed in, not added later.** Function, operation and maintenance are decided together, at the drawing board.
- **A small CAPEX saving can cost an order of magnitude more in OPEX.** The project makes the saving; the operator pays for it for decades.
- **Maintainability is a cost curve, not a binary property.** Each item needs its own balance between the cost to build and the cost to maintain.
- **Every item has a defined way out.** If it needs maintenance, its removal method is known before the layout is frozen.
- **Unknown frequency is no reason to omit access.** The client decides how often; design ensures that it can be done at all.
- **Remove items, not skids.** Skid vendors must be required, in their specification, to make each item removable on its own.
- **Every removal is two jobs.** Whatever is removed must be reinstated, so the aim is to remove as few items as possible, cable trays included.
- **Piping stays.** Pipe supports are designed for the item-removed condition, not only for operation.
- **Isolation is part of the layout.** Blinding points are accessible, and blinding puts no piping load on the flanges.
- **One page holds the principles.** The principles sheet goes to every discipline and vendor at the start of the project and grows into the Mechanical Handling Philosophy.
- **Findings go back to the drawing board while it is still cheap.** After the 90% model review, every correction costs many times more.

<!-- p:p102 -->
## References

<!-- p:p103 -->
Gullo, L. J. and Dixon, J. (eds.) (2021). *Design for Maintainability*. Wiley.
Blanchard, B. S., Verma, D. and Peterson, E. L. *Maintainability: A Key to Effective Serviceability and Maintenance Management*. Wiley. [CHECK: edition, year]
