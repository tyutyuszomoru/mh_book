<!-- p:p001 -->
# 1 Design for maintenance as a philosophy

<!-- p:p002 -->
Maintenance starts on the drawing board, not in the field. The field is where it gets repeated, for decades. A design decision taken in an hour can save or waste thousands of hours of work over the life of the plant. A small saving in CAPEX can cost an order of magnitude more in OPEX, and the people who make the saving are rarely the people who pay for it: the project closes its books at handover, while the operator pays for every intervention that follows.

<!-- p:p012 -->
Maintainability of equipment is not a yes-or-no question. It is a cost curve, on which maintenance cost and production cost (design and manufacturing) must find their sweet spot. At one end of the curve sits equipment that is cheap to design and build but expensive every time it is touched: no lifting points, no access, piping that has to come apart before anything moves. At the other end sits equipment so easy to maintain that it costs more to build than it will ever save. The right point lies between the two, and it is different for every item. A valve that comes out once in the life of the plant does not justify the same investment as a pump that comes out every year; Chapter 2 turns that judgement into a score. The literature makes the same point from the cost side: most of a system's life cycle cost is committed before the design baseline is set (Gullo & Dixon 2021, §4.1).

<!-- p:p003 -->
Take an 80 kg pressure safety valve (PSV) with no crane staging area nearby. If I need a 110-tonne crane to remove it, every two years, for the life of the plant, that decision wastes thousands of euros. The valve is not the problem; a small crane could lift it easily if it could stand close enough. The problem is distance. A crane loses capacity as its reach grows, so a light load far away needs a heavy crane. A crane staging area a few metres from the valve, or a davit above it, would have turned every one of those lifts into a routine job.

<!-- p:p013 -->
Or take a skid where the equipment that needs maintenance is buried in the middle, out of reach even for an articulated crane. Every removal then starts by taking apart what is around it: neighbouring equipment, piping, sometimes part of the skid frame. The job grows from removing one item to dismantling several, and each piece taken off is another joint to remake and another chance to damage something that was working.

<!-- p:p014 -->
Both examples have one thing in common: nothing was wrong with the equipment. The valve and the pump did what they were designed to do. What was missing was a decision, taken once on the drawing board, about how they would come out. This chapter is about taking that decision deliberately, early, and for every item.

<!-- p:p004 -->
## 1.1 Where we end up

<!-- p:p015 -->
### 1.1.1 The principles sheet

<!-- p:p005 -->
**Figure 1.1 — Design-for-maintenance principles sheet** (example: onshore process unit, FEED)

<!-- p:p006 -->
| # | Rule | Owner | Checked at | Step |
|---|------|-------|-----------|------|
| 1 | Every item has a defined maintenance method, routine work such as cleaning included. | Maintenance engineering | 30% model review | 1 |
| 2 | Every item that needs maintenance can be reached and removed, whatever the frequency. | Layout | 30% model review | 2 |
| 3 | Every removable item has a way out: lifting point, route and laydown area. | Layout, maintenance engineering | 30% model review | 2 |
| 4 | Crane staging is planned next to every item that needs a mobile crane. | Layout, civil | 30% model review | 2 |
| 5 | No item needs a neighbouring item removed to get out. | Layout | 60% model review | 2 |
| 6 | Skid items come out one by one, never with the skid. Written into the skid specification. | Package engineering, skid vendor | Vendor drawing review | 3 |
| 7 | Piping stays. Supports carry the piping with the item removed. | Piping (supports and stress) | 60% model review | 4 |
| 8 | Where an item cannot be freed otherwise, a removable spool is provided, with reachable flanges. | Piping | 60% model review | 5 |
| 9 | Isolation points are reachable, and blinding puts no piping load on the flanges. | Piping, process | 60% and 90% model review | 6 |

<!-- p:p007 -->
*Issued to every discipline and skid vendor at the start of FEED. Part of the Mechanical Handling Philosophy (§7.1). Maintenance engineering runs the mechanical handling study and checks every rule at every review; the Owner column names the discipline that must act.*

<!-- p:p008 -->
[CHECK: review stages, and owners of rules 6 and 9, are a proposal; author to confirm.]

<!-- p:p009 -->
Figure 1.1 is what this chapter produces: one page of rules that every discipline and every skid vendor receives on day one. It is short enough to pin on a wall and plain enough to quote in a meeting. Nobody has to search a specification to find out what is expected; the rule is in front of the piping designer when a valve is placed and in front of the vendor when a skid is laid out. The sheet does not tell anyone how to design. It tells them which conditions their design must meet so that the plant can be maintained for the next thirty years [CHECK: typical design life to quote].

<!-- p:p016 -->
### 1.1.2 Reading the sheet

<!-- p:p017 -->
Each column has a job. The **Rule** is written as a requirement, not as advice: "can be removed", not "should preferably be removable". A rule that can be argued with will be argued away when the schedule gets tight. The **Owner** is the discipline that must act on the rule, the one whose drawing changes if the rule is broken. Maintenance engineering runs the mechanical handling study and checks every rule, but it does not move pipes or redesign skids; piping, layout and the vendors do. **Checked at** names the model review where the rule is verified (Ch. 6). A rule with no review attached is a wish, and wishes do not survive a design freeze. The **Step** column points to the step in 1.4 that explains the rule and shows how to apply it.

<!-- p:p018 -->
The rules are in the order a design team meets them. The first five concern every item and are settled in the layout, while it is still cheap to move things. The last four concern skids, piping and isolation, and they become concrete as the piping and the vendor drawings develop. That is why the early rules are checked at the 30% review and the later ones at 60% and 90%: each rule is checked at the point where the design has enough detail to judge it, and not later.

<!-- p:p019 -->
### 1.1.3 What the sheet is not

<!-- p:p010 -->
The sheet is not the Mechanical Handling Philosophy (§7.1). It is its seed. The philosophy adds the detail: the lifting matrix (Ch. 2), the transportation philosophy (Ch. 3), the crane studies (Ch. 4), the lifting devices (Ch. 5) and the decision taken for each item. The sheet keeps the principles in front of everyone while that detail is being built, and it goes into the philosophy as its first page.

<!-- p:p020 -->
Nor is the sheet a checklist. The checklist at the end of this chapter is what you use to verify an item once it is designed. The sheet is what you hand out before the item is designed, so that the checklist finds nothing. The two belong together, but they are used at different times and by different people.

<!-- p:p021 -->
### 1.1.4 Your own sheet

<!-- p:p011 -->
The nine rules in Figure 1.1 are an example for an onshore process unit. Your project will have its own. Some rules will drop out, others will be added: an offshore installation, a plant with large rotating equipment, or a site with limited crane access will each need rules of their own. The rest of this chapter follows the sheet. Section 1.3 shows what happens without it, section 1.4 builds it rule by rule, and section 1.5 applies it to a two-pump skid. Step 7 (1.4.7) explains how to put the sheet together for your own project.
