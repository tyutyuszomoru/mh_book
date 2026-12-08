<!-- p:p001 -->
# 3 Transportation Philosophy

<!-- p:p002 -->
A pump rotor lifted clear of its casing on the second level of a process structure, hanging from a chain hoist, is not yet maintainable. It must still travel to a place where it can be set down, inspected, loaded and taken to the workshop. That needs an opening to lower it through, a deck strong enough to land it on and a route wide enough to move it along. If the structure offers none of these, the lift ends with the part in the air and the maintenance operatives improvising the rest. The lifting point was designed in; the route was not.

<!-- p:p003 -->
Chapter 2 decided how each removable equipment part is lifted. This chapter decides how it travels: from its working position, level by level and along the deck or the road, to a laydown zone where a predefined method picks it up. The handling route is a design decision in the same sense as the lifting point. It needs openings, deck capacity, clear widths and clear heights that exist only if they were asked for while the layout could still change. Chapter 1 named the route and the laydown zone as two of the three elements of the way out (Rule 3); this chapter turns them into a method.

<!-- p:p004 -->
## 3.1 The Route Sketch and Route Table

<!-- p:p005 -->
**Figure 3.1 — Route sketch** (content specification: `figures/ch03-1.md`). Elevation and plan of a three-level steel structure, onshore: pump P-301 on the +6.5 m deck under the +13.0 m deck, the handling way to transfer point TP-1 at the deck edge, the monorail extension with its drop zone, the local laydown zone LZ-L1 at grade, and the forklift route under a pipe rack crossing to the main laydown zone LZ-3 and the truck. Values illustrative.

<!-- p:p006 -->
**Figure 3.2 — Route table, extract** (onshore process structure, 60% model review; values illustrative)

<!-- p:p007 -->
| Tag | Removable equipment part | Leg | From | To | Method | Transport class | Route conditions | Handling safety |
|---|---|---|---|---|---|---|---|---|
| P-301 | Rotating assembly, 650 kg, 1.6 × 0.7 × 0.8 m | 1 | Pump baseplate, +6.5 m | Trolley beside pump | C1 fixed lifting point and chain hoist (Ch. 2) | — | Padeye above pump; 1.2 m clear floor beside baseplate | No person under the load |
| P-301 | Rotating assembly | 2 | Trolley beside pump | TP-1, deck edge | Hand trolley, 14 m | 2 | Handling way 1.5 m wide (Eq. 3.1), 2.5 m clear height; level; deck rated for a 2.5 kN wheel load (Eq. 3.2); no kerbs or drain covers | Route marked; does not block an escape route during the move |
| P-301 | Rotating assembly | 3 | TP-1, +6.5 m | Local laydown zone LZ-L1, grade | C2 monorail extension beyond deck edge | — | Beam 2.0 m beyond deck edge; removable handrail section; 6.5 m clear drop | Drop zone barriered during lowering; fall protection at open edge |
| P-301 | Rotating assembly | 4 | LZ-L1, grade | LZ-3 | Forklift, 40 m | 3 | Paved route; 3.2 m clear height under pipe rack crossing | Route separated from walkway |
| P-301 | Rotating assembly | — | LZ-3 | Workshop | Truck with loader crane | 4 | LZ-3 reachable by truck; rated for the load | No lifting path from LZ-3 crosses equipment in service |

<!-- p:p152 -->
*Key: C1, C2: handling sub-classes of the lifting matrix (§2.3.5), used for the lifts. 2, 3, 4: transport classes (Table 3.1), used for horizontal legs and the pickup. A leg carries one code or the other, never both. TP: transfer point (§3.3.6). LZ: laydown zone (§3.3.2); LZ-L: local laydown zone.*

<!-- p:p008 -->
Figure 3.2 is the output of this chapter: a handling route for every removable equipment part, from its working position to the laydown zone, with the method of each leg marked. In this chapter it is called the route, for short. The sketch in Figure 3.1 lets a reviewer see the legs, the transfer points and the openings in one view. The table carries what the sketch cannot: the conditions that each leg places on the design, and the handling safety measures of each area. A route is complete only when every leg has a method, every method has its conditions, and the last leg ends at a laydown zone that the pickup method can actually reach.

<!-- p:p009 -->
The table is read leg by leg. The first leg is the lift selected in the lifting matrix (Chapter 2); the route starts where the matrix ends. Each later leg is either a vertical move, through a transfer point, or a horizontal move, along a handling way (a defined path for parts on transport devices, §3.3.7) or a road. A leg with no method, or with conditions not met in the model, is a finding for the next model review (Chapter 6). The route table extends the lifting matrix line by line. Maintenance engineering fills it as part of the mechanical handling study and revises it at every model review. Section 3.4 runs this route through the method, onshore and offshore.

<!-- p:p011 -->
> *Lifting an item off its foundation is only half the job. Every item needs a planned way to the place where maintenance can actually happen.*

<!-- p:p012 -->
## 3.2 Why Bother

<!-- p:p153 -->
The cases below come from site surveys of built plants and from handling studies in my practice `[CHECK: author (D48)]`. In each, the part could be reached and often lifted, but the way from its seat to a place where a vehicle or a crane could take it had not been designed. At the layout stage, each would have cost a line on a drawing. On the built plant, each costs a crane, a dismantled structure or an improvised lift at every removal, or the item cannot be maintained at all.

<!-- p:p013 -->
### 3.2.1 Access Is Not a Way Out

<!-- p:p014 -->
A part that can be reached is not yet a part that can be removed. In one survey of a built plant, blowers in a water-treatment building had a single way in through the containment wall, and equipment placed later blocked it: maintenance of the blowers was judged impossible `[CHECK: author (D48)]`. Electric fire pumps stood under a shed that was not designed to be dismantled, behind a containment kerb that stopped any wheeled device, and the piping of one pump blocked the access to the other.

<!-- p:p181 -->
On an elevated platform, bagging machines could be reached by stairs only, with no built-in lifting device: people could get to them, but their parts and spares could not. In each case the work site was accessible and the route was missing.

<!-- p:p015 -->
A household case shows the same gap. A wardrobe in a flat on the fourth floor is easy to lift off the floor. Whether it leaves the flat depends on the stairwell: the width of the turns, the height of the landings and the door at the bottom. If the stairwell is too tight, the wardrobe goes out through a window on a hoist, or it is taken apart. The lift was never the problem; the route was. A process structure differs from the flat only in scale and in hazard. The part may weigh hundreds of kilograms, the levels are open decks, and the space below may hold equipment in service.

<!-- p:p016 -->
When the route is missing, the gap is filled in the field. A part may be lowered over a handrail with a rope because there is no opening. A load may be landed on grating that was never rated for it. A heavy part may be carried down a stair with both hands, which leaves no hand free for the rail, an example of unsafe behaviour in Sutton's safety guidance (Sutton 2017, Ch. 13). Each of these is a handling decision taken on the day, under time pressure, by people who did not design the structure. None of them appears on a drawing. Because the structure does not change, the same decision is taken again at the next removal.

<!-- p:p017 -->
### 3.2.2 The Route Is Decided Too Late

<!-- p:p018 -->
Where no one is asked to decide the route, it emerges from the layout. Barker describes the sequence of unit plot plan development. The large-bore lines are marked, the equipment is placed and the model is built from preliminary vendor data. The main lines are then run and stress-analysed. Only then are access roads, egress, drop zones and laydown zones established on the layout drawings (Barker 2017, §3.5). Placed at the end of the sequence, the route has to fit around everything that came before it. In that sequence, moving equipment to make room for a route means rerouting piping that has already been run and stress-analysed. The route is then fitted into the space that is left, whether or not that space suits the part.

<!-- p:p019 -->
A late route also decides the crane. In one handling study from my practice, only one side of a package could take a mobile crane: the paving on three sides was not rated for the crane, and a tall structure stood on the fourth. In a site survey, a diesel fire pump in a building was designed to be lifted out through a removable roof section, far from any crane position, so an unnecessarily large crane was needed. Forklift access, as given to the electric fire pumps nearby, would have removed the crane altogether `[CHECK: author (D48)]`. Pressure on space makes such outcomes common, because space reserved for passageways is often given up to modules and steel (McLeod 2015, Ch. 4).

<!-- p:p021 -->
Ownership is the other half of the problem. Each discipline sees its own part, and none sees the whole path of a part from its seat to the truck. In this book the route belongs to the mechanical handling study, which maintenance engineering carries out. Routes have no process function, occupy floor area that other disciplines want, and may not be used until years after handover. The same features let permanent access for operators be removed from one design and discovered only at the 90% model review; the case is told in Chapter 6 (McLeod 2015, Ch. 21). The transportation philosophy therefore writes each route down as a requirement of the Mechanical Handling Philosophy (§7.1), so that removing it becomes a recorded change.

<!-- p:p023 -->
Sutton places the route at the planning stage of each job. His steps for planning maintenance work include identifying and marking out "the path of travel for each piece of installed equipment and for heavy construction equipment" (Sutton 2017, Ch. 9). The step belongs in every handling work instruction. At that stage, however, the planner can only find the best of the routes that the plant offers. If none exists, planning cannot create one.

<!-- p:p024 -->
This book moves the question to design: the route is defined while the layout can still provide openings, deck capacity and clear space, and the maintenance planner later inherits a route that was designed for the part. Equipment spacing should already consider the transportation of equipment parts (Sutton 2017, Ch. 2). Offshore guidance expects the same at design stage: a materials handling study covering transport within the installation and off it (American Bureau of Shipping (ABS) n.d.), and loading and unloading areas with provision for forklifts and trolleys (Havtil n.d., guidance to the Facilities Regulations, §13). The transportation philosophy of this chapter is a method for meeting that expectation, part by part, from the working position to the laydown zone.

<!-- p:p026 -->
## 3.3 How We Get There

<!-- p:p027 -->
The method has 8 steps. Step 1 states the philosophy once per project, and Step 2 fixes the laydown zones of the unit. Steps 3 to 7 are applied to every removable equipment part: classify its starting position, choose the preferred method of each leg, bring the part out under sky, pass it through transfer points level by level, and move it horizontally to the laydown zone. Step 8, handling safety, is described last but is not done last: its criteria are stated in Step 1 and decide where each area is placed in Steps 2, 6 and 7. Section 3.3.9 describes how the route is recorded and kept alive.

<!-- p:p150 -->
The destination comes before the legs because the laydown zone and its pickup method fix the end of every route that leads to it. Each step states what is done, what is needed and what is produced.

<!-- p:p028 -->
### 3.3.1 Step 1: State the Philosophy

<!-- p:p029 -->
**What transportation means here.** In this book, transportation is the movement of a removable equipment part from its working position to a laydown zone, and back again for reinstatement. It is the transport within phase 3, lifting, transportation and storage (LTS), and phase 5, storage, transportation and lifting (STL), of a maintenance activity (Chapter 1, Table 1.1). It covers vertical moves between levels and horizontal moves along decks, handling ways and roads inside the plant boundary or on the installation. It does not cover shipping to a vendor's shop, which is logistics. The line matches the logistics distinction between handling, within a limited range in one area, and transportation by land, sea or air (Gullo & Dixon 2021, §16.2.6).[^1]

<!-- p:p031 -->
[^1]: The definitions are those of the US Defense Acquisition University, *Integrated Product Support (IPS) Element Guidebook* (2019), as reported by Kovacevic in Gullo and Dixon (2021, §16.2.6); the original was not consulted. They are defence logistics terms, used here only to draw the boundary of the chapter.

<!-- p:p032 -->
**A philosophy, not a matrix.** The lifting matrix of Chapter 2 scores each removable equipment part and ranks methods against each other. The transportation philosophy does not. It states once, for the whole project, how parts travel: where they go, by which preferred methods, through which kinds of transfer points, and under which handling safety criteria. Each route then applies those statements to one part. The difference follows from the question asked. A lifting method is chosen among several that work, so a ranking helps. A route either exists in the model or it does not, and where several exist, the philosophy's stated preferences decide between them without a score.

<!-- p:p033 -->
**What the philosophy states.** The transportation philosophy is a section of the Mechanical Handling Philosophy (§7.1), written before the layout is developed and revised with it. It contains:

<!-- p:p034 -->
- the laydown zones of the plant or installation and the pickup method of each (Step 2);
- the definition of under sky used on the project, and the rule for parts that are not under sky (Steps 3 and 5);
- the declared transport fleet, and the preferred transport methods by weight, stability and position, with the transport classes used to record them (Step 4);
- the principles for transfer points: where they are placed, what they must provide, and who designs them (Step 6);
- the design data for horizontal routes: clear widths, clear heights, floor types, wheel loads, ramps and deck loads, each with its source (Step 7);
- the handling safety criteria that define laydown zones, transfer points and routes (Step 8).

<!-- p:p035 -->
The design data are project values. Where a client standard, a regulation or a published reference gives them, the philosophy names the source, as the lifting matrix does for its thresholds (§2.3.8).

<!-- p:p036 -->
**Transport classes.** Each leg of a route is marked with its method. To keep the route table readable across a whole unit, horizontal legs and the pickup at the laydown zone are also marked with a transport class, from the simplest to the most demanding (Table 3.1). The classes name the kind of transport, not its score. A class is a label that tells the reader of the route table, and later the maintenance planner, what resources a leg requires. Logistics support plans keep a comparable list of items with their transport methods, weights and sizes (Gullo & Dixon 2021, §16.4); the route table adds where the route runs, because in a process plant the space for the route is the scarce resource.

<!-- p:p037 -->
**Table 3.1 — Transport classes** [ASK: author to confirm (D53)]

<!-- p:p038 -->
| Class | Transport | Typical use |
|---|---|---|
| 0 | Maintenance in place | The part is repaired where it stands; no route needed beyond access for tools and spares |
| 1 | Manual transfer | Small parts carried by hand, within the manual handling bands of Chapter 2 |
| 2 | Manual transport device | Hand trolley, pallet truck, skates, pushed or pulled by maintenance operatives |
| 3 | Forklift, towed trolley | Powered transport along a handling way or road |
| 4 | Crane lift in the laydown zone | Pickup at the laydown zone by mobile crane, truck-mounted crane or, offshore, the pedestal crane |
| 5 | Helicopter | Offshore installations where the part leaves by air |

<!-- p:p154 -->
**The declared fleet.** In my studies, the handling fleet is declared in the philosophy before any route is assessed, for example a 2.5 t forklift, a 2.5 t pallet truck, a 2.5 t mobile davit and a 5 t articulated mobile crane `[CHECK: author (D51)]`. Every route is then built from devices that the site will have, and the conditions in the route table follow from them: the forklift sets the clear height and the wheel loads of the roads, and the pallet truck the deck ratings and the floor surface. A route that needs a device outside the fleet is a finding. It is closed either by adding the device to the fleet or by changing the route.

<!-- p:p040 -->
**What Step 1 produces.** The transportation section of the Mechanical Handling Philosophy, agreed with the client before the first model review, and the columns of the route table.

<!-- p:p041 -->
### 3.3.2 Step 2: Fix the Destination

<!-- p:p042 -->
**The laydown zone.** Every route ends at a laydown zone: a defined area where a removed part is set down and from where it is picked up by a predefined method. The pickup method defines the zone. Offshore, the laydown zone lies under the reach of the pedestal crane, which lifts the part to a supply vessel or to another deck. Onshore, the laydown zone is a point that a truck, a forklift or a similar transport device can reach, and from where the part leaves for the workshop. A paved area that no pickup method can reach is not a laydown zone, however large it is. The laydown zone is fixed first, because it fixes the end of every route that leads to it.

<!-- p:p155 -->
**Areas come first.** In my handling studies, three areas are fixed on the plot plan before any item is analysed `[CHECK: author (D49)]`. The crane positioning area is where the mobile crane stands, on paving rated for it. The storage areas are where parts are set down. The transportation area is where a vehicle parks to take a part to the workshop. The order follows from the route: every route ends at one of these areas, so an item studied before they are fixed is studied against a destination that may still move. In this book's terms, the storage areas are laydown zones, the transportation area is the place of their pickup method, and the crane positioning area is a crane staging area (Chapter 4).

<!-- p:p043 -->
**Offshore.** Offshore, laydown zones lie between the supply vessel and the final location of the item, and platform cranes should generally reach the operating and storage areas of the installation (Sutton 2017, Ch. 18). The crane's coverage therefore limits where laydown zones can be placed. A part whose route cannot end inside that coverage needs a further transfer to leave the installation, and that transfer becomes a leg of its route. The pedestal crane has no staging area to choose, so its capacity at the radius of each laydown zone and of the vessel side is part of the pickup condition `[CHECK: author (D53)]`.

<!-- p:p044 -->
**Onshore.** Onshore, the pickup method is a truck, with or without its own loader crane, a forklift, or a mobile crane loading a truck. The laydown zone must therefore connect to a road that the pickup vehicle can use, with the width, clear height and turning space that vehicle needs (Step 7).

<!-- p:p151 -->
Sutton links the location of these areas to the risk of the lift: "Lifting beams, crane and fork-lift truck access, and laydown areas should be located so as to minimize lifting and swing load damage, particularly to equipment requiring regular maintenance or replacement" (Sutton 2017, Ch. 2). Because Sutton places them in the layout, this book reads his lifting beams as fixed beams: in its terms, monorail beams or structural beams with lifting points. A laydown zone is therefore placed where the pickup lift does not pass over equipment in service (Step 8).

<!-- p:p045 -->
**What a laydown zone provides.** A laydown zone is sized and specified for the parts it serves, not drawn as a free rectangle on the plot plan. It provides:

<!-- p:p046 -->
- a footprint for the largest part it serves, with clear space around it for rigging, inspection and people;
- a rated capacity: the allowable deck load offshore, or the ground bearing capacity onshore, for the heaviest part and its supports;
- access for the pickup method, with clear overhead space where the pickup is a crane lift;
- rests or stands for parts that cannot be set down on their own, a provision that the checklist of Gullo and Dixon asks for units with delicate parts (Gullo & Dixon 2021, App. A, item 4.84);
- containment and drainage where parts arrive contaminated with process fluids.

<!-- p:p156 -->
**Stated in numbers.** A laydown zone is a location with numbers attached. Two handling studies from my practice gave their laydown zones a location only: no ground bearing value, no laydown dimensions and no load capacity `[CHECK: author (D48)]`. Such a zone is checked on the day, by the people who need it. A laydown zone that a crane cannot reach is not wrong in itself; a local zone on a platform is an example. Its onward method is then stated: the trolley, pallet truck or hoist that takes the part on to a zone that the pickup method does reach.

<!-- p:p047 -->
**Where the part goes next.** The route ends at the laydown zone, but the part's next destination decides what the zone must offer. A zone that receives tube bundles for the shop needs truck access and a lifting method onto the truck; a zone where bundles are cleaned on site needs containment and drainage. Often only the bundle, and possibly the channel and heads, are sent to the shop (Stewart & Lewis 2012, Ch. 3). The cleaning area itself is treated with the exchangers in Chapter 8.

<!-- p:p048 -->
**Main and local laydown zones.** In my studies, laydown is split by handling mode `[CHECK: author (D49)]`. A local laydown zone on the platform takes the parts that are lifted and carried by hand; it is chosen because it is free of piping and easy to reach. A main laydown zone at grade takes the crane-lifted parts; it lies next to the crane positioning area, free of piping and cables, and no motorised traffic passes through it. Local laydown zones, such as one below each hatch, also serve parts that are set down and reinstated without leaving the unit, and may be marked areas of deck or paving. A main laydown zone is a designed area with its own capacity, access and handling safety measures.

<!-- p:p049 -->
**Shutdowns.** During a shutdown, many parts are removed at the same time and the laydown zones fill up, while temporary buildings and contractors' equipment compete for the same space. Temporary buildings, including trailers placed in a unit during a shutdown, should not block access, egress or emergency routes, or change vehicle movements (Sutton 2017, Ch. 3). The shutdown's own laydown plan belongs with the shutdown handling procedure, an input document to the shutdown project (Chapter 7); the transportation philosophy reserves the space that the procedure will use.

<!-- p:p050 -->
**What Step 2 produces.** A list of laydown zones for the unit, each with its location, footprint, rated capacity, pickup method and the parts it serves, marked on the plot plan or the deck layout.

<!-- p:p051 -->
### 3.3.3 Step 3: Classify the Starting Position

<!-- p:p052 -->
**Under sky.** A part is **under sky** when it has clear overhead access, so that a crane hook can reach it directly at its working position. Nothing lies between the part and the sky: no deck, no platform, no pipe rack, no cable tray and no roof. The term is used throughout this book in preference to "open to the sky", and it describes a position, not a method. A part under sky can be lifted vertically out of its position by a crane without first being moved. A part that is not under sky must first be moved to a point where it is.

<!-- p:p053 -->
**Under sky is not yet a crane lift.** A mobile crane may pick a part directly from its working position where this is feasible. Feasible means that a crane can get in: a staging area within working radius, an access road for the crane, and a clear path for the boom and the hook (Chapter 4). A part under sky in the middle of a unit, with pipe racks on every side, may be reachable by the hook only from a long radius, and the crane is then sized by that radius rather than by the weight of the part.

<!-- p:p054 -->
**Three starting positions.** In my surveys, the starting position of a part is classed in one of three ways `[CHECK: author (D49)]`. Under sky: a crane can reach it from above. On the ground: it stands at grade, where a forklift, a pallet truck or another wheeled device can reach it. Elevated enclosed: it sits on a structure, on a base or in a containment, with structure above it, where neither a crane nor a ground device can reach it. An elevated enclosed part always has a route in two stages. A local lift frees it, and a move then brings it to a point under sky, by a horizontal leg (Step 5) or through the structure level by level (Step 6).

<!-- p:p157 -->
**Where the route starts.** The route starts when the part is free to be moved and is either under sky, on the ground or already on the device that will carry it. This holds even where the same device does the disassembly and the transport `[CHECK: author (D49)]`. The point matters for the route table. Everything before it belongs to disassembly, phase 2 of Chapter 1; everything from it onwards, the lift included, belongs to phase 3. Drawn this way, no step is counted twice and none is left out between the two phases.

<!-- p:p055 -->
**Top access helps.** Maintenance from above, rather than from underneath, is a standing maintainability check (Gullo & Dixon 2021, App. A, item 4.49), and vertical pumps "should allow for vertical removal of pump" (Barker 2017, §7.4). A vertical removal needs the part to be under sky, or a monorail beam or a structural beam with lifting points above it, with a route onward.

<!-- p:p056 -->
**Position is decided at plot plan stage.** Sutton states the principle for pumps, which he places, where possible, along the outer edge of the plot and outboard of columns and vessels: "They should not be located beneath other equipment, such as vessels, air fin coolers, or pipe racks. This requirement also means that the pumps can be safely removed for maintenance" (Sutton 2017, Ch. 2). Barker, by contrast, notes that in structures pumps may sit directly under the equipment they serve (Barker 2017, §7.4). Both are layout choices made before the first model review.

<!-- p:p057 -->
Equipment removed in band F1 of Chapter 2, more than once a year, and placed at the edge of a structure or on its top level starts its route under sky. The same equipment placed in the centre of a structure needs a horizontal leg and a transfer point at every removal for the life of the plant. A pump at the edge of the lowest deck may be one trolley move from under sky. A pump at the centre of the second level needs a horizontal leg, a transfer point and a vertical leg.

<!-- p:p058 -->
**What Step 3 produces.** For every removable equipment part, a mark in the route table: under sky, with the crane access that makes the direct pick feasible; on the ground, with the device that reaches it; or elevated enclosed, with the structure above it that must be passed.

<!-- p:p059 -->
### 3.3.4 Step 4: Choose the Preferred Method

<!-- p:p060 -->
**Three inputs.** The preferred method of each leg depends on three properties of the part and its position: its weight, its stability and where it sits in the structure. Weight decides whether people can move the part or a device must. Stability decides whether it can travel as it is or needs a frame, a cradle or a lashing. Its position decides which legs the route needs at all. The three inputs come from the lifting matrix (Chapter 2), where weight, dimensions and centre of gravity of every removable equipment part are already recorded, and from Step 3. Step 4 adds the method and transport class for every leg that follows the lift.

<!-- p:p061 -->
**Weight.** The weight bands of the lifting matrix apply to transport as they apply to lifting. In band W1, below 25 kg, one person handles the part. In band W2, two persons move a part only over a short range, such as onto a trolley. From band W3 lifting devices are used (§2.3.2). For transport, the consequence is direct: carrying by hand is a method for small parts and short distances only, and every heavier part needs a transport device from the first leg after the lift.

<!-- p:p145 -->
A heavy part is pulled rather than lifted where the design allows, a rule that Dhillon reproduces from a US military maintainability handbook (Dhillon 1999, Ch. 5).[^2] For the route, the rule means that a heavy part is pulled, rolled or skidded along a prepared path wherever the structure allows, rather than lifted a second time.

<!-- p:p062 -->
[^2]: Dhillon's source here is AMCP 706-134, *Engineering Design Handbook: Maintainability Guide for Design* (US Department of Defense, 1972). The original was not consulted; the rule is cited as a design principle, not as a design value.

<!-- p:p063 -->
**Stability.** A part that is stable on its seat is not necessarily stable on a trolley. Tall, narrow parts, such as a vertical pump rotor or a column internal, can tip over when the trolley stops or crosses a threshold. Parts with an offset centre of gravity, such as a valve with its actuator, lean or swing.

<!-- p:p064 -->
The centre of gravity of each removable equipment part comes from the vendor and is marked on parts that are moved or lifted (§5.3.1.2). For the route, an unstable part is laid down, cradled or secured to a transport frame before it travels, and the route table records which.

<!-- p:p065 -->
**Position.** The position in the structure, from Step 3, decides the sequence of legs. A part under sky with crane access needs one leg: the crane lifts it to the laydown zone or directly onto a truck. A part inside the structure needs at least a horizontal leg to a point under sky or to a transfer point, and often a vertical leg after it. A route with fewer legs and fewer changes of method is simpler, because each change is a further lift, a further set-down and a further chance to damage the part or injure a person.

<!-- p:p066 -->
A project states its preferences in its philosophy, for example that horizontal legs on a deck use transport devices rather than lifts, or that a route through a transfer point is preferred to a crane lift over live plant.

<!-- p:p067 -->
**What Step 4 produces.** For every leg of every route, a method and, for horizontal legs and the pickup, a transport class (Table 3.1). Where stability requires a frame, a cradle or a lashing, the route table names it.

<!-- p:p068 -->
### 3.3.5 Step 5: Bring the Part Out Under Sky

<!-- p:p069 -->
**The first horizontal leg.** A part inside the structure is first moved to a point under sky, or to a transfer point that leads there. The move is usually horizontal: the part is lifted just clear of its seat, placed on a trolley or skates, and moved along the deck to the deck edge, to an opening, or to the end of a monorail.

<!-- p:p146 -->
Where a monorail is used, it carries the part along a single line from above the working position to a point beyond the edge of the structure, where the part is lowered or handed over to a crane. Where the monorail hands the part over to a crane, the combination of a dedicated device and a crane in sequence is handling sub-class E2 (§2.3.5). Where the monorail lowers the part to grade or to a deck itself, as at TP-1 (§3.4), the leg is C2.

<!-- p:p070 -->
**A straight path.** The path from the working position to the point under sky is planned as a straight or gently curved line. The maintainability checklist asks: "Are replaceable items removable along a straight or slightly curved line, rather than through an angle?" (Gullo & Dixon 2021, App. A, item 4.20). A route with a right-angle turn on a congested deck needs space for the part to turn on its device, and that space is reserved in the model. On a deck, a guided track or a defined skidding path keeps a heavy part on its line.

<!-- p:p072 -->
**The removal envelope.** The space that a part sweeps on its way from its seat to the point under sky is its removal envelope. It is the part's own outline, with its rigging and its transport device, moved along the route, plus a clearance. The envelope is checked in the model against everything that could block it: steel members, pipe supports, small-bore piping, instrument stands, cable trays and handrails. Every object found inside the envelope is either moved in the design or becomes a further removal at every intervention, which breaks Rule 5 of Chapter 1: nothing else has to be removed, and every removal is two jobs.

<!-- p:p073 -->
**Headroom between levels.** A horizontal leg inside a structure needs the height of the part on its device, and a monorail needs the height stack of §2.3.7 (Eq. 2.4). The available gap is measured in the model, not assumed (§5.3.1.2). The clear height of every leg is recorded in the route table.

<!-- p:p074 -->
**Removable platforms, kerbs and handrails.** Where no horizontal path exists, a removable section of grating, plate, handrail or kerb, or a removable beam, gives a cheap way out. In my change proposals, such small civil changes made items maintainable without touching the equipment: a ramp over the stairs and removable handrails let blowers in a bunded area be pulled out under sky, and a removable kerb section let a forklift reach a firewater pump `[CHECK: author (D48)]`. Each such element is itself a removal, so it is designed to be removed quickly and safely, with its own lifting points and its own place to be set down. Removable platforming for mixers and lube oil consoles is treated with the item types in Chapter 8 (Barker 2017, §5.8, §8.10).

<!-- p:p075 -->
**What Step 5 produces.** For every part not under sky, the leg or legs that bring it to a point under sky or to a transfer point, with the removal envelope checked and the removable elements listed.

<!-- p:p076 -->
### 3.3.6 Step 6: Lower the Part Through Transfer Points

<!-- p:p077 -->
**Definition.** A **transfer point** is a dedicated point in the structure where a part is lowered or raised, level by level, until a mobile crane or another transport device can safely reach it. It is a designed element, not a gap that happens to exist. A transfer point has an opening or a clear edge large enough for the parts it serves, a lifting means above it, a landing area at each level it serves, and a route onward from each landing. On a structure of several levels, the transfer points connect the horizontal legs of each level to the vertical leg that brings parts to grade or to the deck where the crane can reach them.

<!-- p:p158 -->
**The hand-over point.** Parts under a superstructure cannot be lifted out directly. In one of my studies, actuated valves under the upper platform of a two-level structure were taken down by hoists fixed above them. A trolley carried them to a local laydown zone at the platform end, within crane reach, and the mobile crane lifted them from there; valves in open air were a single crane lift `[CHECK: author (D48)]`. That local laydown zone is the hand-over point between handling inside the structure and the crane, and it is designed as a transfer point. The trolley itself first had to be craned onto the platform, so the platform needs a landing area for it and a deck rated for the trolley with its load `[CHECK: author (D50)]`.

<!-- p:p078 -->
**Forms of transfer point.** A transfer point takes one of several forms, chosen in the philosophy for each structure:

<!-- p:p079 -->
- a hatch in the deck, with a monorail beam or a structural beam with lifting points above it, through which parts are lowered to the level below;
- a drop area at a platform edge, where parts are lowered outside the structure to grade. Barker describes items lowered from tower platforms through a "Drop Area" to grade, with a clear space at the back of the tower, accessible by an auxiliary road, where a crane is used (Barker 2017, §11.10);
- a davit or jib crane at a platform edge, which lifts the part over the edge and lowers it (handling sub-class C3, §2.3.5);
- a monorail beam extending beyond the edge of the structure, which carries the part out and lowers it (Step 5);
- an elevator; Barker states that elevators must be included where items such as sacks of catalyst and pallet trucks are to be transported to upper platforms (Barker 2017, §12.6).

<!-- p:p080 -->
The forms can be combined. A catalyst-loading monorail with access to grade is a monorail and its drop path to grade in one transfer point (Barker 2017, §12.10).

<!-- p:p159 -->
**Material access, not only access for people.** A platform reached by stairs is reached by people, not by parts. Every level that holds a removable equipment part above W1, or spares above W1 that must be brought up, has a vertical material route: a transfer point with its lifting means, or a built-in hoist `[CHECK: author (D50)]`. The bagging machines of §3.2.1 had stairs and no such route. The route also serves the inbound journey. Spares, a new part and the overhauled part travel through the same transfer point upwards in phase 5, so the transfer point is sized for the heaviest part in either direction.

<!-- p:p081 -->
**What a transfer point provides.** A transfer point works only if every element is in place. Its opening passes the largest part it serves, on its rigging, with clearance on every side. Its lifting means is rated for the heaviest part and reaches every level that the transfer point serves. Each landing area has a rated deck capacity for the part and its supports, and clear space to land it, unhook it and place it on a transport device. Where a part passes through several levels, the openings are aligned vertically, so that it can be lowered in one move rather than landed and re-rigged at each level.

<!-- p:p082 -->
Each of these elements is a condition in the route table, assigned to the discipline that designs it: structural for the opening, the beam and the deck capacity, layout for the landing space and the onward route.

<!-- p:p083 -->
**Deck capacity and clear space.** A hatch and its monorail may be right while the deck below it is grating designed for foot traffic, or the landing area is occupied by a pump, a pipe support or a cable tray. The part then cannot be set down. The deck capacity at every landing is therefore stated in the route table as a value and compared with the heaviest part with its supports; a part that rolls on from the landing is also checked for its wheel loads (Eq. 3.2). The landing area is reserved in the model, as a crane staging area is (Chapter 4). Floor bearing and door sizes for moving equipment are facility design aspects in the maintainability literature too (Gullo & Dixon 2021, §4.4.2.5).

<!-- p:p084 -->
**Openings in the deck.** An opening in a deck is a fall hazard whenever it is open. Sutton lists open accessways for hoist areas among the places where fall protection is required (Sutton 2017, Ch. 14). A hatch is therefore designed with guardrails or a gate that is closed when the hatch is open, with a cover that can be removed and replaced safely, and with a positive lock that holds it open while a part passes (Dhillon 1999, Ch. 7). Below every transfer point, the area under the lowering line is a drop zone, kept clear and barriered while a part is lowered (Step 8).

<!-- p:p160 -->
**Marked on the structure.** A transfer point exists on site only if it can be found. In one survey, a platform had a single point that a crane could reach, unmarked, behind a railing that had to be removed first. Its maintainability was judged good but debatable because of the missing marking `[CHECK: author (D48)]`. Every transfer point, crane-reachable point and removable railing section is therefore marked on the structure and on the handling layout drawing, with its rated load.

<!-- p:p085 -->
**What Step 6 produces.** A list of transfer points for each structure, each with its identifier, the levels it serves, the clear opening, the lifting means and its rating, the deck capacity and landing space at each level, and the parts it serves. The transfer points are marked on the route sketches and on the handling layout drawing.

<!-- p:p086 -->
### 3.3.7 Step 7: Move the Part Horizontally

<!-- p:p087 -->
**Directly onto a transport device.** Horizontal transport is an alternative to a further lift. Where the part is lifted at its working position, it can often be loaded directly onto a trolley or a similar device and moved along a prepared path, without being lifted again until it reaches the laydown zone. The pump motor in the example of Chapter 2 is moved this way: lifted onto a transport trolley by a fixed lifting point, then rolled out from under the pipe rack (§2.4.2).

<!-- p:p088 -->
**Transport devices.** The device for each horizontal leg follows from the weight, dimensions and stability of the part (Step 4), and from the surface and space of the route. Hand trolleys, pallet trucks and skates serve decks and paving (transport class 2). Forklifts and towed trolleys serve handling ways and roads (class 3). The pickup at the laydown zone by a crane, including a truck's loader crane, is class 4. The choice of device fixes the route conditions: wheel load on the deck, width and turning space, clear height, floor surface and slope.

<!-- p:p161 -->
**Forklift paths.** Where a forklift is the transport device, its path is part of the handling method. In my studies, forklift paths and standing positions are drawn per item, including any entrance under a platform, with the clear height for the mast `[CHECK: author (D49)]`. Forklift capacity and clear height work against each other. In one review, a motor needed at least a 3.5 t forklift while the structure above limited the forklift to 3 m in height, and the pump behind the motor could come out only after it `[CHECK: author (D51)]`. Every skid needs a clear approach from a paved road; piping that blocks the approach blocks every removal from that skid.

<!-- p:p089 -->
**Handling ways.** A horizontal route inside a unit is a **handling way**: a defined path with a stated width, clear height, floor type, rated load, any ramps, and the areas it connects. A handling way is not the same as a walkway. A walkway is sized for people; a handling way is sized for the largest part on its transport device, with people walking beside it. Where the two share a path, the larger requirement governs. Ease of movement depends on keeping equipment out of walkways and escape routes (McLeod 2015, Ch. 4). A handling way that crosses an escape route is therefore arranged so that the escape route is not blocked while a part is moved, and the route table records how.

<!-- p:p162 -->
**Width.** The width of a handling way is set by the largest part it serves on its transport device, not by a single figure for the whole plant `[CHECK: author (D52)]`:

<!-- p:p163 -->
$$W_{hw} \ge w_t + 2\,c_s \qquad \text{(Eq. 3.1)}$$

<!-- p:p164 -->
where $W_{hw}$ is the clear width of the handling way, $w_t$ the width of the part on its transport device, whichever of the two is wider, and $c_s$ the side clearance on each side for the hands of the people guiding the device, all in metres (m). The clearance is a project value. Turns need more than Eq. 3.1: the swept path of the longest part on its device is checked in the model at every corner (Step 5). Section 3.4.1 works the equation for a hand trolley.

<!-- p:p165 -->
**Departure from a fixed 3 m.** Barker asks for access ways for operations and maintenance at least 3 m wide and unrestricted, and gives no source for the value (Barker 2017, §3.6). This book departs from a single figure inside structures. A handling way for hand trolleys is sized by Eq. 3.1 for the parts it serves, so the 1.5 m way of §3.4.1 is acceptable for a 0.9 m trolley `[CHECK: author (D52)]`. Where a project or site standard sets 3 m, or any other minimum, that minimum governs. Roads for forklifts and pickup vehicles are sized by the vehicle, not by Eq. 3.1.

<!-- p:p090 -->
**Roads and clear heights.** Roads for pickup vehicles take their width and headroom from the project's road classes. Barker's road classes show the scale: main plant roads 7.3 m wide with 6.7 m headroom, secondary roads 4.8 m wide with 4.3 m headroom, and minor access roads 3.0 m wide with 3.4 m headroom (Barker 2017, §3.7). Sutton gives the clear height under overhead piping as 4.0 m for truck access and 2.7 m for fork-lift truck access, to be supplemented by site-specific analysis (Sutton 2017, Ch. 2). These values show the order of magnitude and are not rules of this book. The project's values, and their sources, are stated in the philosophy.[^3]

<!-- p:p091 -->
[^3]: Barker's road table gives imperial values with metric equivalents (24 ft, 7300 mm for main roads); the split between the secondary and minor road rows is read from a table whose rows are misaligned in the source. Sutton's clear heights are to be supplemented by site-specific analysis; his ramp values are conditions for using a ramp, and his 600 mm limit is the conversion of 24 in. Current project standards and the site's own regulations govern.

<!-- p:p092 -->
**Space kept clear.** Space and overhead clearance for mobile equipment are needed for service and maintenance during operation and during shutdowns, and the area under pipe racks is kept clear of process equipment for firefighting and general access (Sutton 2017, Ch. 2). A handling way that runs under a pipe rack depends on that space staying clear after handover.

<!-- p:p093 -->
**Surfaces.** A transport device needs a surface it can roll on. Grating, chequer plate, paving and gravel behave differently under a wheel, and kerbs, drain covers, trench covers and thresholds stop a trolley that a level deck would carry. In surveys of built plants, the recurring route blockers were containment kerbs, a single wall opening blocked by equipment placed later, forklift height limits, sheds not designed to be dismantled, and building floors with no access from above or below `[CHECK: author (D48)]`. Each of them is visible in the model at the 60% review. Once built, each costs a design change or a workaround at every removal.

<!-- p:p166 -->
**Wheel loads.** A deck that carries people does not necessarily carry a trolley. Permitted wheel loads on accessways are a selection criterion for transport devices in my studies `[CHECK: author (D49)]`. The allowable load under a single wheel, from the manufacturer's load table for the panel span, is a different value from a grating's rating for a load spread over the panel. Every deck on a handling way is therefore checked for the wheel load of the heaviest part on its device:

<!-- p:p167 -->
$$P_w = \frac{(m_p + m_f + m_t)\,g}{n_w} \le P_{allow} \qquad \text{(Eq. 3.2)}$$

<!-- p:p168 -->
where $P_w$ is the load on one wheel in newtons (N); $m_p$ is the mass of the part, $m_f$ the mass of its cradle or transport frame and $m_t$ the mass of the transport device, all in kilograms (kg); $g$ is the acceleration due to gravity, 9.81 m/s²; $n_w$ is the number of wheels taken as carrying the load; and $P_{allow}$ is the allowable concentrated load of the deck at the wheel position (N), from the grating or plate manufacturer's load table for the actual span, or from structural engineering.

<!-- p:p182 -->
On an uneven deck a 4-wheeled trolley does not share the load equally, so this book takes $n_w$ as 3 for it `[CHECK: author (D52)]`. Forklifts and trucks are checked with the wheel loads from the vehicle's own data.

<!-- p:p169 -->
**Ramps.** Ramps connect levels that differ by a small height. Sutton gives the conditions for wheeled equipment such as hand carts: an angle under 20°, 15° preferred, a change in elevation under 600 mm, and landings at the top and bottom with space to turn with the equipment (Sutton 2017, Ch. 2). The conditions say nothing about the load. A ramp that suits a hand cart can be impassable for a heavy part on a trolley, because the force needed to push it grows with the slope:

<!-- p:p170 -->
$$F_p = m\,g\,(\sin\theta_r + \mu_r \cos\theta_r) \qquad \text{(Eq. 3.3)}$$

<!-- p:p171 -->
where $F_p$ is the force needed to push the device up the slope at steady speed (N), $m$ the total mass moved, $m_p + m_f + m_t$ (kg), $\theta_r$ the angle of the ramp to the horizontal (°), and $\mu_r$ the rolling resistance coefficient of the wheels on the surface, from the device data. On a level deck, $\theta_r$ = 0 and only the rolling resistance remains. Going down, the slope pulls the device with $m\,g\,(\sin\theta_r - \mu_r \cos\theta_r)$, which the people or a brake must hold back. Section 3.4.1 works the equation for the level route and for a ramp.

<!-- p:p172 -->
**A heavy part on a ramp.** A ramp on a handling way is checked with Eq. 3.3 for the heaviest part it serves, in both directions. Where the force is beyond what the people pushing may apply, the ramp gets a winch or a powered device, or a flatter slope, or the levels are joined by a transfer point instead `[CHECK: author (D50)]`. The force that a person may apply is set by the ergonomic assessment of the task. The same check applies to slopes in paving and to the slope of a trailer ramp.

<!-- p:p094 -->
**Stairs and ladders.** Stairs are not a transport route for heavy parts. They serve for moving maintenance equipment and tools as well as people, and they usually play a critical role in escape; where machinery or equipment may be carried on a stair, its design load is increased for it (Sutton 2017, Ch. 2). A fixed (marine) ladder is never part of a route; what a ladder may serve is set in §5.3.3.2. Where work needs reach rather than a route, the access rule of §5.3.2.1 applies.

<!-- p:p095 -->
**What Step 7 produces.** The handling ways of the unit, each with its width, clear height, floor type, wheel load rating, ramps and connected areas, shown on the handling layout drawing, and for every horizontal leg in the route table, its transport device and class.

<!-- p:p096 -->
### 3.3.8 Step 8: Define the Areas by Handling Safety

<!-- p:p097 -->
**A deciding criterion.** Handling safety is applied while laydown zones, transfer points and routes are defined, not checked after they are placed. The difference is one of sequence. A laydown zone placed for convenience and checked for safety afterwards can only be given restrictions: no lifts while a line is in service, barriers on lifting days, a banksman on every move. A laydown zone placed by safety criteria from the start needs fewer of them, because the hazards were designed out of its position. The criteria are stated once in the transportation philosophy and applied to every area. They address the hazards that the literature names for handling work.

<!-- p:p098 -->
**Loads over live plant.** The first hazard is a load passing over equipment and piping in service. Sutton states the principle for construction: "It should be possible to build a unit without lifting heavy items over operating equipment and piping" (Sutton 2017, Ch. 2). Offshore, pressurised production equipment and its piping should be protected from dropped objects, swinging loads and crane booms, and physical barriers may be needed where spacing is insufficient (Sutton 2017, Ch. 18).

<!-- p:p149 -->
For maintenance the same reasoning applies at every removal, not once at construction. A laydown zone, a transfer point or a crane pickup is placed so that its lifting path does not cross equipment that will be in service while the lift takes place.

<!-- p:p099 -->
**Drop zones.** Every vertical leg has a drop zone: the area below the lowering line that a dropped part or a dropped tool would strike. Barricading the drop zone below, toe boards, debris nets and secured tools are among the reported precautions for work at height (Sutton 2017, Ch. 13, citing Schueppert 2013).[^4] For the route, the drop zone below each transfer point and each platform-edge davit is defined in the layout, kept free of equipment that would be struck, and given a means of barriering. A drop zone that falls on a walkway, a road or a process area in service is a finding, because it forces either a closure of that area at every removal or a lift with people beneath it.

<!-- p:p142 -->
[^4]: Schueppert, S. (2013). Dropped tools are a dangerous problem. *Hydrocarbon Processing*. Cited by Sutton (2017, Ch. 13); the original was not consulted.

<!-- p:p100 -->
**Open edges and work at height.** Transfer points create open edges: hatches, removable handrail sections and gates at platform edges. Fall protection at these openings is part of the transfer point's design (Step 6), with mesh or netting on guardrails where carried items could slip between the rails (Sutton 2017, Ch. 2). Rigging a part for a vertical leg is itself work at height. The lifting means of a transfer point is therefore reached from a platform; a transfer point that can only be rigged from a temporary scaffold adds that hazard to every removal, and the access rule of §5.3.2.1 decides whether that is acceptable. The route table records how the lifting means is reached.

<!-- p:p101 -->
**Vehicles, people and parallel work.** Horizontal legs on roads mix transport devices, vehicles and people. Restricting vehicles where pedestrians are present, and protecting overhead pipe racks from crane impact, are traffic issues of the layout (Sutton 2017, Ch. 2). A simultaneous operations plan is needed whenever two or more project or maintenance activities run at the same time; lifting heavy equipment over the piping of a facility that has not been shut down is the example (Sutton 2017, Ch. 9). Where a route crosses an area in use during the move, the route table records the conflict and how it is managed. Handling safety at crane staging areas is covered in Chapter 4.

<!-- p:p102 -->
**The criteria.** The handling safety criteria are set for each project in the transportation philosophy. A project may, for example, state them as tests that each area must pass:

<!-- p:p103 -->
- no lifting path over equipment in service;
- a defined drop zone that can be barriered below every vertical leg;
- fall protection at every opening;
- no route that blocks an escape route without a stated arrangement;
- transport routes separated from pedestrian routes where both are busy.

<!-- p:p104 -->
Written as requirements, the criteria mean that an area that fails one is moved or redesigned, not accepted with a restriction. Where a criterion cannot be met, the reason and the measure taken are recorded in the route table.

<!-- p:p105 -->
**What Step 8 produces.** For every laydown zone, transfer point and handling way, the handling safety criteria it meets, and for every leg in the route table, its handling safety measures.

<!-- p:p106 -->
### 3.3.9 Recording the Route and Keeping It Alive

<!-- p:p107 -->
**The handling sequence.** The route of a removable equipment part is recorded as a handling sequence, each step with its method, its device, and its start and end points: dismantle, lift, transport, laydown, and off site or off board. The lift is the line of the lifting matrix. The transport and laydown steps are the legs and the laydown zone of this chapter. The last step, off site or off board, is the pickup from the laydown zone. Recorded this way, the route reads in the same order as the work, and, for main or critical items, it becomes the basis of the handling work instruction that the maintenance operatives use (Chapter 7).

<!-- p:p108 -->
**The deliverables.** The transportation philosophy produces 4 records, kept with the lifting matrix as part of the mechanical handling study:

<!-- p:p109 -->
- the route table, one line per leg of every removable equipment part (Figure 3.2);
- route sketches for the parts whose route is not clear from the table, as in Figure 3.1;
- a handling layout drawing showing the laydown zones with their capacities, the handling ways with their dimensions and rated loads, and the transfer points and hatches with their openings and safe working loads;
- a list of parts that are too heavy or too large for any route, and must be dismantled further before they can travel.

<!-- p:p110 -->
The last list is the transport equivalent of the lifting matrix's finding that a part is not maintainable as designed (§2.3.8). Each entry is either closed by a design change or accepted with a stated dismantling sequence.

<!-- p:p111 -->
**Through the model reviews.** The route develops with the layout. Laydown zones, main handling ways and transfer points enter the model as reserved spaces at the 30% model review. By the 60% review every removable equipment part has a route. At the 90% review every condition is closed or recorded as a finding, and the routes become part of the as-planned study (Chapters 6 and 7). Construction changes are checked against the routes in the as-built review (§6.3.8), because a pipe support or a cable tray added on site can close a handling way that the model kept open.

<!-- p:p112 -->
**After handover.** For main or critical items, each route becomes the route section of the item's handling work instruction (Chapter 7). Routes used only at shutdowns go to the shutdown handling procedure, an input document to the shutdown project (Chapter 7). Like the lifting matrix and the mechanical handling study as a whole, the transportation philosophy has a life cycle. It is a record that follows the plant, revised when the plant changes, and not a drawing issued once in front-end engineering design (FEED).

<!-- p:p113 -->
## 3.4 On Site: A Pump Inside a Process Structure

<!-- p:p115 -->
The example is a booster pump, P-301, on an onshore process unit at the 60% model review. The pump stands on the +6.5 m deck of a three-level steel structure, near the centre of the deck, with the +13.0 m deck directly above it. Its rotating assembly, the removable equipment part considered here, weighs 650 kg and measures about 1.6 × 0.7 × 0.8 m. The client's maintenance strategy gives a removal every 5 years. In the lifting matrix the part is in zone W3-F3, and the steel of the +13.0 m deck above the pump allows a fixed lifting point (C1). The lift is therefore settled. This section designs the rest of the route. All values in this example are illustrative.

<!-- p:p116 -->
### 3.4.1 The Route, Onshore

<!-- p:p117 -->
**Destination.** The unit's main laydown zone, LZ-3, lies on paving beside a secondary road, 40 m from the structure. It is reachable by a truck with a loader crane, the pickup method for parts going to the workshop. Its rated ground capacity and footprint cover the rotating assembly on a transport frame. No lifting path from LZ-3 crosses equipment in service.

<!-- p:p118 -->
**Starting position.** The pump is elevated enclosed. The +13.0 m deck covers it, and the nearest deck edge is 14 m away. No crane can reach the part at its working position, so the route needs a horizontal leg on the +6.5 m deck and a vertical leg to grade.

<!-- p:p119 -->
**Leg 1, the lift.** The fixed lifting point above the pump lifts the assembly clear of the casing, and it is transferred to a hand trolley placed beside the baseplate by the method the project defines `[CHECK: author (D65)]`. The condition is a clear floor area of 1.2 m beside the baseplate, kept free of piping and instrument stands, for the trolley. The assembly is laid in a cradle on the trolley, because its length and its centre of gravity make it unstable upright. The cradle weighs 40 kg and the trolley 60 kg, so 650 + 40 + 60 = 750 kg moves on 4 wheels.

<!-- p:p185 -->
The lifting point is rated by Eq. 5.1: 650 + 15 + 10 = 675 kg for the assembly, the hoist and the rigging, so a 1 t point serves it (hoist and rigging masses illustrative, as in Chapter 5).

<!-- p:p120 -->
**Leg 2, out under sky.** The trolley is pushed 14 m along a handling way to the north edge of the deck, transport class 2. The trolley with the assembly in its cradle is 0.9 m wide. With a side clearance of 0.3 m, Eq. 3.1 gives a clear width of 0.9 + 2 × 0.3 = 1.5 m, which the handling way provides. The route is level, so Eq. 3.3 with $\theta_r$ = 0 and a rolling resistance coefficient of 0.02 gives a push force of 750 × 9.81 × 0.02 = 147 N, about 0.15 kN, shared by the two persons guiding the trolley.

<!-- p:p173 -->
The model check of the handling way finds two problems. First, a 3 m strip of the route crosses grating. With 3 of the 4 wheels taken as carrying the load, Eq. 3.2 gives $P_w$ = 750 × 9.81 / 3 = 2453 N, about 2.5 kN per wheel. The grating's allowable concentrated load at its span is 1.5 kN, so the check fails: 2.5 kN > 1.5 kN. The strip is changed to chequer plate, designed by structural engineering for a wheel load of at least 2.5 kN.

<!-- p:p183 -->
Second, a cable tray crosses the route at 2.0 m above the deck, below the 2.5 m clear height of the handling way; the tray is raised by the electrical discipline. Both are conditions in the route table, each assigned to its discipline.

<!-- p:p174 -->
**A ramp, for comparison.** Had the handling way climbed a ramp of 15°, the preferred angle in Sutton's conditions, Eq. 3.3 would give F = 750 × 9.81 × (sin 15° + 0.02 × cos 15°) = 7358 × (0.2588 + 0.0193) = 2046 N, about 2.0 kN: about 14 times the force on the level deck, and equal to holding up a mass of about 209 kg. The slope alone, acting on the 650 kg part, accounts for 650 × 9.81 × 0.2588 = 1650 N.

<!-- p:p184 -->
On the way down, 7358 × (0.2588 − 0.0193) = 1762 N would have to be held back. The ramp would therefore need a winch or a powered device, or the two levels would be joined by a transfer point instead `[CHECK: author (D50)]`.

<!-- p:p121 -->
**Leg 3, the transfer point.** At the deck edge, transfer point TP-1 consists of a monorail beam extending 2.0 m beyond the structure, rated for 1 t, with a removable handrail section below it. With the assembly lifted in its cradle, Eq. 5.1 gives 650 + 40 + 15 + 10 = 715 kg, within the 1 t rating.

<!-- p:p186 -->
The trolley is pushed under the beam, the assembly is lifted, run out beyond the edge and lowered 6.5 m to grade. The model check finds a small-bore instrument air line on the face of the structure, inside the lowering line; it is rerouted. The landing at grade, local laydown zone LZ-L1, is a 3 × 3 m paved area with sockets for the temporary barriers that close off the drop zone during lowering. It does not lie on a walkway, and no equipment in service stands within it.

<!-- p:p122 -->
**Leg 4, to the laydown zone.** At LZ-L1 the assembly, in its cradle, is picked up by a forklift and carried 40 m along a paved route to LZ-3, transport class 3. The route passes under a pipe rack crossing with 3.2 m clear height, above the 3.0 m that the project's philosophy states for forklift access. The paved route runs beside a walkway; the two are separated by a kerb line with crossings at marked points.

<!-- p:p123 -->
**Pickup.** At LZ-3 the truck's loader crane lifts the assembly onto the truck bed, transport class 4. The route is complete: every leg has a method, every method has its conditions, and the last leg ends where the pickup method can reach. The overhauled assembly returns by the same legs in reverse order, phase 5 of Chapter 1, so every condition holds in both directions.

<!-- p:p124 -->
### 3.4.2 The Same Route, Offshore

<!-- p:p125 -->
The same structure is now a module on the topsides of an offshore installation. The lift and the first two legs are unchanged. The differences begin at the transfer point, because offshore there is no mobile crane and no crane staging area, and the pickup is made by the pedestal crane.

<!-- p:p126 -->
**Leg 3.** TP-1 lowers the assembly not to grade but to the main deck below the module. The landing area on the main deck must have a rated deck capacity for the assembly and its cradle, and it must not lie above equipment in service. The model check finds that the first landing position is above a produced water line; the landing is moved 3 m along the module face, and the monorail extension with it.

<!-- p:p127 -->
**Leg 4.** From the landing, a pallet truck moves the assembly along a handling way on the main deck to laydown zone LZ-M1, transport class 2. The handling way is plate deck with a stated wheel load rating, checked with Eq. 3.2 as on the onshore deck, and it crosses no escape route without an arrangement recorded in the route table.

<!-- p:p128 -->
**Pickup.** LZ-M1 lies inside the coverage of the pedestal crane, which lifts the assembly to the supply vessel, transport class 4. The laydown zone is placed so that the crane's lifting path from LZ-M1 to the vessel side does not cross pressurised equipment.

<!-- p:p129 -->
**What changed.** Onshore, the end of the route is defined by a road and a truck; offshore, by the pedestal crane's coverage and the vessel side. Onshore, the drop zone at grade is the main handling safety area; offshore, every landing on a deck is also a question of deck capacity and of what lies beneath. The method is the same, and the two route tables differ only in legs 3 and 4, the pickup and their conditions.

<!-- p:p130 -->
## 3.5 Traps

<!-- p:p131 -->
- **Laydown zones placed where nothing can reach them.** A paved area with no road for the truck, or a deck area outside the pedestal crane's coverage, is drawn as a laydown zone and is not one.
- **Laydown zones with a location and no numbers.** No footprint, no rated capacity and no pickup method: the zone is checked on the day.
- **Transfer points without deck capacity or clear space.** The hatch and its monorail are correct, and the part arrives on grating rated for foot traffic, or on a landing occupied by a pump.
- **Wheel loads not checked.** The deck is rated for people, and the trolley with its part puts 2.5 kN on one wheel.
- **A ramp checked for hand carts only.** The angle meets the published conditions, and nobody can push the part up it or hold it on the way down.
- **Stairs counted as a material route.** People reach the platform; the parts and spares do not.
- **Assuming a mobile crane can reach where it cannot get in.** The part is under sky, but the crane has no access road, no staging area within working radius, or no path for its boom between the pipe racks.
- **Areas checked for handling safety after they are placed.** The laydown zone is fixed for convenience, and handling safety is then added as a list of restrictions on its use.
- **The route stops at the lift.** The lifting matrix is complete, and nobody has asked where the part goes after it leaves its seat.
- **A walkway counted as a handling way.** The path is wide enough for a person and too narrow, too low or too weak for the part on its trolley.
- **Removal envelope not checked.** A cable tray, an instrument stand or a pipe support added late sits in the path, and every removal of the part needs another item removed and reinstated first.
- **Laydown zones sized for routine work only.** At the shutdown, every zone fills on the first day, and parts are set down on roads and walkways.
- **Openings without fall protection or hold-open locks.** The hatch is designed for the part and not for the people working around it.
- **Contaminated parts sent to a plain laydown zone.** A tube bundle arrives with process residue at an area with no containment or drainage.

<!-- p:p132 -->
## 3.6 Back to the Drawing Board

<!-- p:p133 -->
The transportation philosophy feeds the design through the conditions of its routes. A missing route or transfer point goes back to layout and structural design while the layout can still change. Structural design adds hatches, monorail extensions beyond the deck edge, davit bases, removable platform and handrail sections, the deck capacity at every landing and the wheel load rating of every handling way. Layout moves equipment removed in band F1 to the edge or the top level of a structure, extends platforms to reach a point under sky, and reserves laydown zones, landing areas, handling ways and forklift paths as spaces in the model.

<!-- p:p134 -->
Piping and the electrical discipline keep lines and cable trays out of removal envelopes, lowering lines and the clear height of handling ways (Chapter 1, Rule 5). Instrument stands and small-bore instrument lines are kept out of the same spaces, as the instrument air line at TP-1 shows (§3.4.1). Civil design provides the paving, the slopes, removable kerb sections, the road access for the pickup vehicles and a clear approach from a paved road to every skid.

<!-- p:p135 -->
The earlier a route is reserved, the cheaper it is. At plot plan stage, a laydown zone and a transfer point cost a rectangle on a drawing. At the 60% model review they cost the relocation of whatever was placed there in the meantime. After construction, a missing transfer point costs a temporary opening, scaffolding or a crane lift over live plant at every removal. The findings are raised and closed at the model reviews (Chapter 6), and the principles behind them are kept in the transportation section of the Mechanical Handling Philosophy (§7.1), so that the next project starts from them.

<!-- p:p136 -->
## 3.7 Checklist

<!-- p:p137 -->
**Checklist 3 — Transportation philosophy** (form; copy and fill in; Y yes, N no, NA not applicable)

<!-- p:p175 -->
| Project | | Unit or area | |
|---|---|---|---|
| Stage | ☐ 30% ☐ 60% ☐ 90% ☐ as-built ☐ operation | Revision | |
| Reviewer | | Date | |

<!-- p:p176 -->
| No. | Part A: per removable equipment part (fill in the grid below) |
|---|---|
| C3.1 | Route defined from working position to laydown zone, leg by leg (Figure 3.2) |
| C3.2 | Starting position classed: under sky, on the ground or elevated enclosed; structure above named |
| C3.3 | Direct crane pick: access road, staging area and boom path confirmed (Chapter 4) |
| C3.4 | Method recorded for every leg; transport class for horizontal legs and the pickup (Table 3.1); devices within the declared fleet |
| C3.5 | Stability checked; cradle, frame or lashing named where needed |
| C3.6 | Removal envelope checked in the model against steel, piping, supports, instrument stands and cable trays |
| C3.7 | Width (Eq. 3.1), wheel load (Eq. 3.2) and, on any ramp, push force (Eq. 3.3) checked for the part on its device |
| C3.8 | Return route checked in reverse (phase 5), with spares and the new part |
| C3.9 | Parts too heavy or too large for any route listed, with their dismantling sequence |
| C3.10 | Route marked as routine or shutdown |

<!-- p:p177 -->
| Part tag | C3.1 | C3.2 | C3.3 | C3.4 | C3.5 | C3.6 | C3.7 | C3.8 | C3.9 | C3.10 | Remark |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |
| | | | | | | | | | | | |
| | | | | | | | | | | | |

<!-- p:p178 -->
| No. | Part B: per area (whole unit) | Y | N | NA | Evidence or reference | Remark |
|---|---|---|---|---|---|---|
| C3.11 | Crane positioning area, laydown zones and transportation area fixed on the plot plan before the items are analysed | | | | | |
| C3.12 | Every laydown zone stated in numbers: footprint, rated capacity, pickup method; onward method stated where no crane reaches it | | | | | |
| C3.13 | Laydown split by handling mode: local zones for parts carried by hand, main zone for crane-lifted parts | | | | | |
| C3.14 | Containment and drainage where parts arrive contaminated | | | | | |
| C3.15 | Transfer points sized: opening, lifting means and rating, deck capacity and clear landing space at every level; openings aligned vertically | | | | | |
| C3.16 | Every level with parts or spares above W1 has a material route, not stairs only | | | | | |
| C3.17 | Trolleys used on upper decks: landing area and deck rating for the trolley with its load | | | | | |
| C3.18 | Openings protected: fall protection, hold-open locks, removable covers | | | | | |
| C3.19 | Transfer points, crane-reachable points and removable railing sections marked on the structure and on the handling layout drawing, with rated load | | | | | |
| C3.20 | Handling ways stated: width, clear height, floor type, wheel load rating, ramps, connected areas; no unbridged kerbs, drain covers or thresholds | | | | | |
| C3.21 | Forklift paths, standing positions and entrances under platforms drawn, with mast headroom; every skid approachable from a paved road | | | | | |
| C3.22 | Every ramp checked for the heaviest part in both directions (Eq. 3.3); winch, powered device, flatter slope or transfer point where needed | | | | | |
| C3.23 | No ladder in any route; no portable ladder planned (§5.3.3.2) | | | | | |
| C3.24 | Handling safety applied in defining each area: lifting paths, drop zones, open edges, vehicles and people, escape routes | | | | | |
| C3.25 | Shutdown laydown zone reserved | | | | | |

<!-- p:p179 -->
| Open items carried to the finding list | Owner | Due |
|---|---|---|
| | | |
| | | |

<!-- p:p180 -->
| Sign-off | Name and discipline | Signature | Date |
|---|---|---|---|
| Prepared (maintenance engineering) | | | |
| Checked | | | |
| Accepted (client maintenance engineering) | | | |
| Accepted (engineering, procurement and construction (EPC) contractor's maintenance engineering) | | | |

<!-- p:p138 -->
## 3.8 Takeaways

<!-- p:p139 -->
- **Every removable equipment part has a route, leg by leg, from its working position to a laydown zone.** A laydown zone is the place where a predefined method picks the part up; the route table, one line per leg, records the method and the conditions of every leg.
- **Lifting a part off its foundation is only half the job.** A part that can be lifted but cannot travel is not maintainable.
- **The transportation philosophy is a philosophy, not a matrix.** It states once per project where parts go, by which preferred methods, and under which safety criteria; unlike the lifting matrix of Chapter 2, it does not score parts or rank methods.
- **The laydown zone is defined by its pickup method.** Offshore it lies under the pedestal crane's reach; onshore a truck, a forklift or a similar device must reach it.
- **Under sky is the position a crane hook can reach directly.** A part that is not under sky is first brought out under sky, or lowered level by level through transfer points, dedicated openings or edges in the structure with a lifting means above them.
- **A transfer point is a designed element.** It needs an opening, a rated lifting means, deck capacity and clear landing space at every level, and fall protection.
- **Horizontal transport often replaces a further lift.** Loaded directly onto a trolley, a part travels along a handling way, a defined path sized for the part on its device.
- **A route is checked in numbers.** The width of the way, the load on each wheel and the force to push the part up any ramp are computed for the heaviest part on its device; a ramp that suits a hand cart can stop a 650 kg part.
- **Handling safety defines the areas.** Laydown zones, transfer points and routes are placed by safety criteria from the start, not restricted afterwards.
- **Every missing route goes back to the drawing board while the layout can still change.** Reserved at plot plan stage, a route costs a rectangle on a drawing; added after construction, it costs an improvised lift at every removal.

<!-- p:p140 -->
## References

<!-- p:p141 -->
ABS (American Bureau of Shipping) (n.d.). *Manual Materials Handling and Safe Lifting*. Discussion paper, ABS Mariner Personal Safety Project, non-mandatory. https://ww2.eagle.org/content/dam/eagle/rules-and-resources/Safety-and-Human-Factors-Design/workplace-design/ergonomic-and-safety-resources/MMHandSafeLifting.pdf, accessed 2026-12-08.
Barker, G. B. (2017). *The Engineer's Guide to Plant Layout and Piping Design for the Oil and Gas Industries*. Gulf Professional Publishing.
Dhillon, B. S. (1999). *Engineering Maintainability: How to Design for Reliability and Easy Maintenance*. Gulf Publishing.
Gullo, L. J. and Dixon, J. (eds.) (2021). *Design for Maintainability*. Wiley.
Havtil (Norwegian Ocean Industry Authority) (n.d., accessed 2026-12-07). Facilities Regulations, §13, with guidance. havtil.no.
McLeod, R. W. (2015). *Designing for Human Reliability: Human Factors Engineering in the Oil, Gas, and Process Industries*. Gulf Professional Publishing.
Stewart, M. and Lewis, O. T. (2012). *Heat Exchanger Equipment Field Manual: Common Operating Problems and Practical Solutions*. Gulf Professional Publishing.
Sutton, I. (2017). *Plant Design and Operations* (2nd ed.). Gulf Professional Publishing.
