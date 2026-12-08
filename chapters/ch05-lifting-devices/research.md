# Ch. 5 — Research context

Research context gathered 2026-12-07 (deep-research workflow + targeted checks + the reference lists of Gullo & Dixon 2021 and Dhillon 1999). **Context for the author, not his claims.** Nothing here goes into `draft.md` without his agreement; standards are paraphrased, never copied.

**Evidence tags**
- **[V]** verified: confirmed by 3 independent checks against the primary source.
- **[S]** sourced: read on the cited page, not cross-checked. Treat as `[CHECK]` before citing.
- **[B]** cited in Gullo & Dixon or Dhillon's reference lists; not read by us. Edition status checked online only where noted.
- *(link)* = Claude's suggestion of where it fits, not a fact.

The content of the two local books is already mapped section by section in this chapter's `notes.md` ("Dhillon 1999" section) and in `references/README.md`; it is not repeated here.

## Lifting points and runway beams: HSE HSG221

- **[V]** HSE **HSG221**, *Technical guidance on the safe use of lifting equipment offshore*, 2nd ed. 2007 (first 2002), ISBN 978 0 7176 6229 6. Shows how to apply LOLER and PUWER offshore (UKCS). Not compulsory; HSE inspectors refer to it as good practice. No third edition found. — hse.gov.uk/pubns/priced/hsg221.pdf
- **[V]** Paragraph-referenced points:
  - para 243: lifting points and runway beams designed to a recognised national, European or international standard;
  - para 244: clearly marked with their **SWL**, and the lifting equipment specified for each identified;
  - para 249: **permanently installed** and positively secured; portable lifting points (beam clamps) only where a permanent one cannot be provided;
  - para 250: runway beams need **mechanical end stops**;
  - para 251: no lifting point or ad-hoc arrangement unless approved by a competent person;
  - para 258: lugs or padeyes **welded or bolted onto existing structures** need competent-person approval after assessing the effect on the original structural design;
  - para 231: suspension points for chain hoists must not be rated lower than the hoist.
- **[S]** HSG221: the load for checking structure supporting a rope or chain hoist (runway beam, trolley, padeye) is **hook load + slings and attachments + hoist/trolley weight + hand-chain pull** where relevant. *(link: what Ch. 5 tells structural discipline about the load case.)*

## Lifting points on process plant: EEMUA 101

- **[V]** **EEMUA Publication 101**, *Lifting points – a design guide*, **Edition 2, 2013**, ISBN 978 0 85931 195 3 (first ed. 1984). Design, fabrication, preferred types and marking of lifting points on process plant per Machinery Directive 2006/42/EC; defines the rated load for design of each lifting point and recommends the SWL of gear used with it. Publisher summary only; clauses not read.
- **[S]** EEMUA 101 explicitly covers lifting during **maintenance and dismantling**, not only installation.
- Note: 2006/42/EC is replaced by **Machinery Regulation (EU) 2023/1230**, applicable from 20 January 2027; an EEMUA revision may follow. `[CHECK]` before publication.

## Below-the-hook devices: ASME

- **[V, medium]** **ASME BTH-1-2023**, *Design of Below-the-Hook Lifting Devices*, current, on **stabilized maintenance** (remains in effect). Design criteria (structural, mechanical, electrical) for devices covered by **ASME B30.20**; design only. ASME says it "should be used in conjunction with" B30.20 (marking, installation, inspection, testing, maintenance, operation). — asme.org product page
- **[S]** The 2023 revision added vacuum devices, lifting attachments and load blocks and updated fatigue parameters. It excludes industry-specific requirements: no O&G provisions.

## Norway: R-002 for design and selection

- **[V]** Havtil Facilities Regs §69 guidance: NORSOK R-002 **should be used for design and selection** of lifting appliances and lifting gear on permanently placed and mobile facilities; Annex D for the drill floor. Lifting equipment also falls under the Machinery Regulations in parallel. On floating facilities, facility motion must be considered.

## Inspection and certification for the life of the plant

- **[V]** LOLER (GB): thorough examination every **6 months** (people-lifting equipment, all accessories) / **12 months** (other lifting equipment), or a competent person's examination scheme; also before first use, after installation, after exceptional circumstances.
- **[S]** HSE: the competent person should be independent and impartial, not the person who routinely maintains the equipment; between examinations, PUWER inspections by trained staff may be needed.
- **[S]** HSG221: the examination scheme must include **foundations, anchor points and attachment points**, not only the device. *(link: the structure is part of what gets inspected, so access for the inspector to the beam and its attachments is a design provision.)*
- **[S]** Old HSE guidance PM55 (1985): overhead travelling cranes need an overhoist prevention device tested daily. Old source, use only as an illustration.

## Not verified this round (still to check)

ASME B30.2 / B30.11 (monorails) / B30.16 (hoists) / B30.17 / B30.26 editions; EN 13001, EN 14492-1/-2, EN 15011, EN 13157; API Spec 2C / API RP 2D; DNV-ST-0378; ISO 4301 / FEM classification; LEEA guidance.


## Author's practice: mh_navis (side reference, added 2026-12-07)

Source: the author's own tool for mechanical handling studies, `/home/zrb/Projects/mh_navis/` (Navisworks plugin + web database). Main files: `docs/domain/mechanical-handling.md` (domain note, generalised from a typical client FPSO Mechanical Handling Philosophy), `project_spec.md`, `docs/help/page-help-texts.md`, migrations in `app/sql/`. This shows **how he works in practice**; it is not a citation. Client names, client standards, users and project codes in that repo stay out of the book. Figures marked *client-typical* change per client and are not the author's rules until he says so.

- **Lifting device register** separate from the studies, with position, images and model links. Permanent devices (monorails, davits, lifting beams, jib cranes, pad-eyes) and mobile ones (cranes, trucks, forklifts) in one register; each study lists the devices it uses **with the lifting capacity for that study**.
- Device attributes he keeps: tag/id, type, SWL, permanent/portable, manual/powered, location, certification.
- **Loose gear** (slings, shackles, spreader bars) is a separate list because it is not in the 3D model; the study print lists it after the lifting devices.
- *Client-typical* rules: device SWL ≥ 125% of the heaviest item it serves; load test at 125% SWL; sling angle ≤ 60° (normally 30°); no cross-hauling between trolley hoists.
- Deliverable: **register of permanent devices** with location and SWL. *(link: the proposed Ch. 5 output "lifting device schedule" matches what he already produces.)*

## Tube bundle extractors and bundle transport (settled 2026-12-07)

Settled note (worker D, 2026-12-07): two independent extractions merged and checked against primary pages. Products are examples only; no ranking, no endorsement. Maker figures are what "the manufacturer states".

Tags: **[V]** checked on the primary page or PDF, or in the local standard text (clause given). **[S]** secondary, or not re-readable. **[B]** inference. Treat [S] and [B] as `[CHECK]`.

Standards read locally:
- **API Std 660, 2001 edition** (6th ed., superseded).
- **API Std 661, 2002 edition** (superseded).

Check the page numbers in the published copies before editorial status. tema.org offers "The 2026 Edition" [V] (https://tema.org/). The current API 660 edition is not confirmed.

---

### 1. Types and how each works

| Type | How it works | Stated bundle weight / pull / reach | Examples | Tag | URL |
|---|---|---|---|---|---|
| Crane-suspended (aerial) | A frame with its own diesel-hydraulic pack hangs from a mobile crane. It is clamped or vised to the exchanger flange and tied back with slings or ropes. A winch or carriage draws the bundle onto the frame, and cylinders rebalance it under the hook. The crane then sets frame and bundle down. MAUS step 6: "Release from shell and depositing on ground using a crane" (p. 8). | Bundle 4–125 t; force 100–1,380 kN; extractor 2,300–21,000 kg (table below) | MAUS Mef Express HT | [V] | https://www.mausitalia.it/catalogs/mef-express-ht-eng-web.pdf |
| | | Bundle 25–125 t; winch 30–80 t; 5,000–13,500 kg; operating height 2,474–4,969 mm | Peinemann ABE | [V] | https://www.peinemann.nl/files/aerial-bundle-extractor.pdf |
| | | "a 20' unit"; 504-S "up to 32' in length"; no ratings | Hydro-Extractors 504 | [V] | https://hydro-extractors.com/bundle-extractor-sales/aerial-tube-bundle-extractors/model-504-series-bundle-extractors/ |
| | | BE25–BE125: "25 T to 125 T", "35 tf to 125 tf"; which models are aerial is not stated | Qingwei | [V] | https://qingweiequipment.com/ |
| | | Idrokid 25–100 t. The 100 t page contradicts itself (65 t vs 100,000 kg; three machine weights). **Figures unusable.** | Idrojet | [V] | https://idrojet.com/product/aerial-bundle-extractor-100t-extra-big-idrokid/ |
| Light crane-lifted pull-and-push frame | A small frame is lifted into place by crane and winches the bundle onto itself. | Bundle 5–20 t, length 6,000–7,000 mm, frame 1,600–2,500 kg, winch 10,000 kg (text: "up to 15 tons") | Idrojet Pull and Push ≈ Calder Hook-Lift (note A) | [V] | https://idrojet.com/product/pull-and-push/ |
| Self-propelled | A wheeled carrier lifts a pull bed to the shell and sets outriggers. It locks to the shell, pulls the bundle, and drives it away. No crane is needed. | Mef Mobil 1650/68: 20 t; OD 1,650 mm (1,800 limit); length 6,500 mm; elevation 600–4,000 mm (5,850 limit); pull/push 30 t; width 2,500 mm; 12 t (pp. MB-2/3) | MAUS | [V] | https://www.mausitalia.it/catalogs/mef-mobil-eng-web.pdf |
| | | SPBE: 25 t, 50,000 kg pull, mast 3.4 m. Crawler: 25 t, 8.0 m, 6.0 m (low 4.0 m), "50 tons" pull. SPRM20: 20 t, 8.00 m, 0.49–5.25 m | Peinemann | [V] | https://peinemannequipment.com/products/self-propelled-bundle-extractor/ ; https://peinemannequipment.com/products/crawler/ ; https://peinemannequipment.com/products/peinemann_sprm20/ |
| | | Light: 610–6,000 mm, 25 t at min height / 22 t at max height, winch 50 t. Heavy: 610–7,000 mm, 40 / 25 t, winch 62 t | Idrojet = Calder (note A) | [V] | https://idrojet.com/product/self-propelled-heavy-type-bundle-extractor/ ; https://www.calderltd.com/wp-content/uploads/2020/11/BundlePro-Tube-Cleaning-and-Handling.pdf |
| Truck-mounted | Pull bed and mast or tower on a road truck. It stabilises on outriggers, pulls, and drives away. | Mef TT 23: 23 t; OD 2,000 mm; 8,000 mm; 600–7,000 mm "measuring at the tube sheet lower edge"; pull/push 50 t; 6 outriggers; "Weight" 15.5 t, "Dead weight" 4.5 t | MAUS | [V] | https://www.mausitalia.it/catalogs/mef-tt-23-eng-web.pdf |
| | | 20 t; winch up to 50,000 kg; 0.5–6.8 m; 4 outriggers | Peinemann | [V] | https://peinemannequipment.com/products/truck-mounted-extractor/ |
| | | 610–7,000 mm; 25 t at min height / 15 t at max height; winch 40,000 kg | Calder | [V] | Calder PDF above |
| Jacks on the tubesheet | "a pair of hydraulic jacks placed diametrically opposite on the periphery of the tubesheet" where resistance is great | none | Basco guide | [V] | https://www.apiheattransfer.com/wp-content/uploads/2026/07/Basco-Installation-Guide-ShellandTube_R9.pdf |
| Shell-clamped frame with breakout cylinder | A frame locked to the shell. A main cylinder frees the bundle; smaller cylinders follow. | none | US 4227854 | [S] | https://patents.google.com/patent/US4227854A/en |
| Stationary / fixed | Mef Fixed NAVY is "a simplified stationary model of the Mef mobil" for rigs and FPSOs. Mef ShopIN is a "Fixed station tube bundle heat exchangers inserter / extractor". | none read | MAUS | [V] | https://www.mausitalia.it/products/heat-exchangers-maintenance/tube-bundle-extraction-and-handling/mef-fixed-navy ; https://www.mausitalia.it/products/heat-exchangers-production/tube-bundle-insertion/mef-shopin |
| Pushing | No dedicated pusher product was found. Most units push too: MAUS "power-assisted hydraulic pusher" (p. 15); Mef Mobil and TT 23 "pulling/pushing force". Peinemann: bundles "can be put back in the shell, using the same machine". | as above | MAUS; Peinemann | [V] | as above |
| Furnace tube extractors | These handle single furnace tubes, not exchanger bundles. | tubes to 14.9 / 24.5 m | Peinemann 12M/21M; Ohmstede | [V] | https://peinemannequipment.com/wp-content/uploads/2023/05/Brochure-Peinemann-Product-Range-2023.pdf |

**MAUS Mef Express HT** (catalogue pp. 18–19, read from the page image) [V]:

| Model | Tubesheet Ø (mm) | Bundle length (mm) | Bundle (t) | Extractor L (mm) | Ring approach A (mm) | Extractor (kg) | Force (kN), option |
|---|---|---|---|---|---|---|---|
| 904/70 | 900 | 7,000 | 4 | 8,000 | 4,105 | 2,300 | 100 |
| 1310/65 | 1,300 | 6,500 | 10 | 7,710 | 3,050 | 4,600 | 200 |
| 1722/65 | 1,700 | 6,500 | 22 | 8,125 | 3,310 | 6,000 | 400 |
| 1722/75 | 1,700 | 7,500 | 22 | 9,125 | 3,480 | 6,300 | 400 |
| 2030/75 | 2,000 | 7,500 | 30 | 9,125 | 3,480 | 7,000 | 400 |
| 2045/75 | 2,000 | 7,500 | 45 | 9,125 | 3,510 | 8,600 | 520 (900) |
| 2545/75 | 2,500 | 7,500 | 45 | 9,125 | 3,510 | 9,700 | 520 (900) |
| 2545/100 | 2,500 | 10,000 | 45 | 12,060 | 4,250 | 10,900 | 520 (900) |
| 3070/100 | 3,000 | 10,000 | 70 | 12,060 | 4,250 | 16,000 | 900 (1,380) |
| 35125/113 | 3,500 | 11,300 | 125 | 13,420 | 5,695 | 21,000 | 1,380 |

- Extractor height is 1,480–4,780 mm and the balancing stroke 1,450–2,850 mm.
- Models are "tested with a static load factor equal to 150% of the nominal capacity" (p. 19).
- The force option adds 400 mm and 500 kg (p. 20) [V].
- **Inconsistency:** p. 14 says an extra gearbox adds "over 400 kN". The table shows +380 kN and +480 kN. Use the table.
- The two catalogue URLs in circulation serve byte-identical files [V].
- The older "Mefmobil L1" sheet is a superseded model line. Do not cite it.

**Peinemann ranges are all bundle weight**, and they differ by document [V]:
- ABE table: 25–125 t. The ABE text says "20T up to 125T".
- Brochure: 15–125 t.
- Rental fleet: "from 15 tons to 80 tons" (https://www.peinemann.nl/en/?p=2756).
- Sales page: "models up to 150 tons" (https://www.peinemann.nl/en/?p=4967).

Cite the ABE table. Peinemann's pound conversions are wrong in places ("50,000 kg (11,023 lb)"), so use metric.

**Note A: Idrojet and Calder.** Four Calder BundlePro datasets match Idrojet pages figure for figure [V]:
- Calder Self-Propelled Mobile and Idrojet Light;
- Calder Large Mobile and Idrojet Heavy;
- Calder Bundle Arm Lift and Idrojet Mechanical Bundle Lift;
- Calder Hook-Lift and Idrojet Pull and Push 10 t.

Calder "offer[s]" them (PDF of 2015); Idrojet says it "designed" them. **Treat this as one product line under two names, not two makers.** The origin is unconfirmed.

**Capacity falls with height** (Calder/Idrojet: 40 t at minimum height, 25 t at maximum) [V]. [B] So the study should record bundle elevation as well as weight.

---

### 2. What the extractor needs from the design

- [ ] **Removal clearance and weights on the drawing.**
  - API 660 (2001) 3.1.1 lists for the outline drawing "h. Tube-bundle removal clearance" and "i." exchanger and bundle weights; item t adds the centre of gravity [V].
  - Basco: "sufficient clearance at the stationary head end for removal of the bundle from the shell", plus "adequate space beyond the rear head" for cover removal [V].
- [ ] **Pull space = extractor length, not bundle length.**
  - MAUS: 7,710–13,420 mm extractors for 6,500–11,300 mm bundles [V].
  - Peinemann 45T 7000x2000EL: 7,000 mm bundle, 8,000 mm machine (9,000 mm extended) [V].
  - [B] Add rigging and crane clearance on top.
- [ ] **Hook load (aerial units).** [B] Hook load = bundle + extractor + lifting frame + rigging. The extractor stays on the hook for the whole cycle [V] (MAUS step 6; Peinemann sequence a–k).
  - MAUS 35125/113: 125 + 21 = 146 t.
  - Peinemann 45T EL: 45 + 8.5 = 53.5 t. With the 53T Combi Lifter the combination is 13,000–13,500 kg [V] (https://www.peinemann.nl/files/53t-combilifter.pdf), so 58.5 t.
  - A vendor guide says the crane supports the "sum of weights of extractor and bundle" "at given radius" [V, vendor] (https://www.baiyunequipment.com/news/heat-exchanger-tube-bundle-removal-guide.html).
  - [B] Check the radius at the exchanger and at set-down in the preliminary lifting capacity calculation.
- [ ] **Space around the aerial frame.**
  - Record ring approach (3,050–5,695 mm) and extractor height for the bundle class [V].
  - Obstacles: MAUS alternative lifting points bypass "nozzles, pipes or valves" (p. 11); extensions "with an increased centre distance" clear obstacles in front of the exchanger (p. 15); a 1,000 mm extension reaches "very recessed bundles under roofs" (p. 14) [V].
  - Peinemann ES extensions "enter much deeper into (super) structures" [V].
- [ ] **Attachment.**
  - MAUS: "Adjustable hydraulic vices for anchoring the machine to the exchanger flange" and rope tensioning. An anchoring beam is needed "when access to the back of the exchanger flange is impossible" [V].
  - Peinemann: "2 hydraulic clamps at the front" and slings "secured around the shell" [V].
  - [B] Record the flange used and whether its back face is reachable.
- [ ] **Pulling provisions.** API 660 (2001) 4.11.3 [V]:
  - "Pulling lugs or tapped holes for the insertion of eyebolts shall be provided on the outer face of the stationary tubesheet".
  - They are designed for "at least 150% of the bundle weight".
  - Each hole is plugged with tubesheet-material plugs at least 2 in (50 mm) exposed.

  Basco adds eyebolts, or cables through tubes over "a wooden block at the tube ends" [V].
- [ ] **Continuous sliding surface (skid bars are one way to form it).** API 660 (2001) [V]:
  - 4.6.6.1: removable bundles over 12,000 lb (5,450 kg) need "a continuous sliding surface". Skid bars are one way to form it; when used, they are welded to the transverse baffles and support plates. (Corrected 2026-12-07 after GhostWriter read the clause: skid bars are not themselves required.)
  - 4.6.6.2: where used, skid bars protrude 1/32 in (0.8 mm) beyond the baffle OD.
  - 4.6.6.3: the edges of skid bars and seal strips are radiused or bevelled to protect the shell.
- [ ] **Sealing strips.** API 660 (2001) 4.6.5.4–4.6.5.6 [V]:
  - bypass seals must not obstruct cleaning lanes "or be readily removable";
  - strips are no thicker than the baffle or 1/4 in;
  - they are welded on one side of each baffle.
- [ ] **Baffle OD and tubesheet OD per bundle.** MAUS trolleys rest "on the diaphragms". The BundleTutor grips the baffle diameter, "significantly lower than that of the relative tube sheet" [V].
- [ ] **Support loads from pulling.**
  - API 660 (2001) 4.3.1: the fixed support resists "a longitudinal force equal to 150% of the bundle weight applied at the heat exchanger bundle centerline" [V].
  - API 660 (2001) 3.2.5 c: calculations "for supports or lifting and pulling devices" when the purchaser requests them [V].
  - TEMA Inquiry 313: "bundle pulling force of the top unit(s) for removable bundles should be considered in design of supports for the bottom exchanger of stacked units" (ref. G-7.11; "Calculation methods are the responsibility of the designer") [V] (https://tema.org/wp-content/uploads/2020/05/TEMA_Standards_Inquiries_2020.pdf, Eighth Edition Inquiries, rev. 7 Feb 2020).
  - Peinemann claims its ABE pulls "without putting any stress on the foundation" [V, vendor claim].
  - [B] A flange-anchored pull reacts into the shell. Breakaway above 1.5 × bundle weight still loads the fixed saddle. Extractor ratings (up to 1,380 kN) can far exceed that, so set the pull limit from the exchanger and its supports.
- [ ] **Stacked units.**
  - API 660 (2001) 4.3.3: lower shells carry the superimposed load without distortion "that could cause binding of the tube bundles" [V].
  - API 660 (2001) 4.11.2: two lugs at the top of all covers [V].
  - TEMA Inquiry 313 applies (above), and so does IChemE 10605 (section 4).
- [ ] **Lugs on removable equipment parts.** API 660 (2001) 4.11.1: weld-on lug or ring, hole ≥ 1½ in (38 mm), "wherever possible" at the top of the component above its centre of gravity, "otherwise, two lugs or rings suitably located shall be provided"; designed for "at least twice the weight of the component" [V; full clause read in the settled register A660-04-035/-036, 2026-12-08].
- [ ] **Collar bolts / tapped bolt holes** (channel off without breaking the shell joint; not for pulling).
  - API 660 (2001) 4.6.2.1, split by a page break in the local text: "When collar bolts or drilled and tapped holes are used, at least four shall be provided and their location shall be identified" [V; check page].
  - TEMA 10th ed. (2019) RCB-11.8 ("every fourth bolt hole … drilled and tapped") and a later API 660 §7.5.2.4 ("minimum of 25% of the bolts") are known only through Elsheikh's article [V article] (https://heat-exchanger-world.com/?p=63904).
  - TEMA Inquiry 304: tapped holes or collar bolts let "one joint … be opened without losing the seal on the other side" [V].
- [ ] **Remove channel, covers and piping first.** Basco: for an outside-packed floating head, "the packing ring … as well as the floating bonnet" come off first [V]. [B] Plan laydown zones for the channel, covers and spools too.
- [ ] **Ground and route for wheeled units.**
  - Mef Mobil: width 2,500 mm, 4 outriggers. TT 23: 6 outriggers [V].
  - BundleTutor Mobil: 10 % slope, turning radius 3,800 mm [V].
  - Calder straddle carrier: 5 % slope, "8 Kg/cmq" soil pressure [V].
  - Minimum exchanger heights: 600 mm (Mef Mobil), 0.49 m (SPRM20), 610 mm (Calder) [V].
  - Vendor checklist: "Is the ground flat, solid and capable of supporting the equipment and bundle weight?" [V, vendor] (https://qingweiequipment.com/2026/06/09/tube-bundle-extractor-safety-checklist-refinery-turnarounds/).
  - A patent says steel wheels dig into asphalt and gravel [S] (US 6685423).
- [ ] **Air coolers.** API 661 (2002) [V]:
  - 7.3.1.5: bundles are removable without removing platforms, and for forced draught "without disturbing the structure or adjacent bays".
  - 7.3.6.1: at least two lugs on each bundle side frame.
  - 7.3.6.5: lugs designed for twice the lift.

  Air-cooler bundles are lifted, not pulled. No extractor product for them was found.

---

### 3. Transport tools and laydown of bundles

- **Bundle lifters** (crane-hung, gripping baffles):
  - MAUS BundleTutor BTL 30: 30 t, baffle Ø 600–1,800 mm, 5.2 t. BTL 30S: 6.5 t, extends to 6,580 mm (BundleTutor p. 18). Its clamps are "covered with antistatic material" (pp. 8–9) and it uses polyester slings (p. 13) [V]. MAUS: "This allows you to quickly release the extractor for a new operation" (Mef Express HT p. 21) [V].
  - Peinemann Bundle Lifter: 30 t, Ø 1.8 m. Combi Lifter: 30/53/70 t; it is both the ABE lifting frame and a separate lifter. It "holds several baffle plates", and "The operator does not need to climb on the trailer" [V].
  - Calder/Idrojet arm lift: 50 t, Ø 3,000 mm [V].
- **Carriers:**
  - BundleTutor Mobil: 40 t, baffle Ø 400–2,000 mm, 7,500 mm, 4 km/h loaded. It moves bundles "from the extraction point to the washing area or maintenance workshop" [V].
  - Peinemann Straddle Carrier: 25 t, Ø 1.8 m, on a "Transport & Drip Tray" [V] (https://peinemannequipment.com/products/straddle-carrier/).
  - Calder straddle carrier: 25 t, 40 km/h [V].
  - Gerlinger straddle carriers: "tight turn radius, lower ground contact pressure" [V, sponsored] (https://www.bicmagazine.com/resources/sponsored-content/enhanced-handling-solutions-to-streamline-refinery-maintenance/).
  - Mef Mobil, Peinemann SPBE and the truck units also carry bundles to the cleaning area [V].
- **Roller pallets and trailers:**
  - Gerlinger Tube Bundle Roller: "8 - 21 foot in length and up to 6' in diameter", strap winches, drip pans, hydraulic rotation [V] (https://gerlingercarrier.com/products/tube-bundle-rollers/).
  - Ohmstede "Cradled Haul Trailer" [V].
  - Patents for a cradle trailer (US 9764676), a trailer seal pan (US 10427581) and a wash cradle with tray (US 9612063) [S].
- **Spinners:** NLB SSC9500, trailer-mounted: "Hydraulically-operated rollers turn the bundle", "up to 25 feet long (7.6 m)" [V] (https://www.nlbcorp.com/products/accessories/tube-bundle-cleaning/shellside-cleaners/). NLB 100,000 lb rollers, Peinemann 30 t rollers and the StoneAge Bundle Blaster are known from snippets only [S].
- **Laydown rule.** "The bundle should be supported on the tube baffles, supports, or tubesheets to prevent damage to the tubes. The gasket and packing contact surfaces should be protected" [V] (Basco). [B] A bundle laydown zone needs supports at baffle pitch, a drip tray or containment, covers for the gasket face, and access for the lifter or carrier.

---

### 4. Safety and failure modes

- **Stuck bundle, stored energy: a US refinery, 30 Sept 2005** [V, re-host]. Cesarini, "Inadvertent Exchanger Tube Bundle Extraction … a Safety Critical Mistake", API/NPRA Ops Symposium 2005 (https://www.slideshare.net/slideshow/2005-api-npra-ops-sym-e1308-bundle-launch/46131058).
  - About 50,000 lb with the extractor. The shell was heated by steam and coils, a blind was tightened, and pressure built.
  - "Bundle contacted extractor gear box and landed 58 feet away"; the gearbox travelled 108 ft.
  - Causes include "Pressure build in shell due to inadequate venting".
  - Countermeasure: a "procedure to safely extract difficult bundles".
- **Breakout.**
  - Vendor guidance: breakout "usually requires greater hydraulic capacity than the extraction process itself" [V, vendor] (Baiyun). Its "up to 20%" fouling-weight claim is unsourced; do not use it.
  - Peinemann has "Pulling anchors for initial break of the bundle with slings" [V].
  - Hydro-Extractors' remote lets the operator "stand at a safe distance during the initial break-out" [V].
- **Force limits.**
  - API 660 (2001) 4.11.3 and 4.3.1 both use 150 % of bundle weight [V].
  - Basco: "Do not exceed stated load capacities of any piece of equipment or tools used" [V].
  - MAUS dynamometer-tests each carriage (p. 11) [V].
  - Vendor checklist: "Keep capacity margin instead of matching the limit exactly" [V, vendor].
  - [B] Take the pull limit from the exchanger design, not the machine rating.
- **Aerial stability.** MAUS EOC blocks "dangerous movements when the permitted inclination has been exceeded" (p. 13) [V]. Peinemann: once balanced, "the slings at the front will become slack" before disconnection [V].
- **Crane loading on sudden release.** No source found. There are two separate inferences:
  - **[B1] Normal anchored pull.** The pull reacts into the shell and the crane carries weight. A sudden release moves the bundle onto the frame abruptly, which shifts the hook load and balance faster than the balancing cylinders respond.
  - **[B2] Anchorage failure, or pulling with the crane.** The crane takes the pull, then a shock load on release.

  Analogues:
  - BSEE incident investigation EI 360-E (an offshore operator), 12 Feb 2021. While clearing access for a heater tube removal, a stuck handrail leg "broke free under tension from the crane" and struck a worker. The operator's policy says the crane "shall not be used in a manner that might result in shock loading" [V] (BSEE District Investigation Report EI 360-E, 12 Feb 2021, on bsee.gov; full URL in the research scratch file, because it carries the operator name).
  - IChemE 9344 (1972): a crane lurched lifting a channel cover, and "Warning lights failed to operate on 50% overload" [V] (https://www.icheme.org/media/7159/equipment-mechancalhandling-details.pdf).
- **Rigging contact.** IChemE 10605 (1998): a sling installing a bundle into the lower of a stacked pair fractured a live vent line (about 32 bbl crude). The basic cause was "a failure to provide a method statement and formal risk assessment" [V]. **No sling or choker failure record for bundle work was found.**
- **Exclusion zones.** Vendor guidance only: "Mark the danger zone around the tube sheet and pulling mechanism" (Qingwei), and a zone against "sudden shifts in load" (Baiyun) [V, vendor].
  - Remote control: MAUS keeps the operator "at a safe distance from the extraction area" [V]; Peinemann cable or wireless remote [V].
  - **No published exclusion distance.**
- **Tube damage.** MAUS claims baffle support avoids "crushing the tubes" [V, vendor claim]. An unsupported bundle "may sag, tilt or apply uneven stress" (Qingwei) [V, vendor].
- **Isolation.** Basco: "depressurized, vented, drained, and neutralized and/or purged" first [V].

---

### 5. Planning literature and verified gaps

- **Standards give provisions, not planning** [V]:
  - API 660 (2001) 3.1.1 h–i, 4.3.1, 4.6.6 and 4.11.3;
  - TEMA Inquiry 313;
  - API 661 (2002) 7.3.1.5.
- **Basco** gives the removal-clearance rule and handling basics [V].
- **Maker catalogues** give the study data: extractor length, ring approach, height, weight, elevation, slope and turning radius [V].
- **Cases:** US refinery 2005; IChemE 10605 and 9344; BSEE 2021 (analogue) [V].
- **Contractors run mixed fleets.** Nooter/CIC: "Fleet of Aerial & Truck-Mounted Extractors", "66-Ton Capacity" (no machine named) [V] (https://cicgroup.com/nooter/turnarounds/exchanger-bundle-pulling/). Ohmstede lists aerial, truck, low-clearance crawler, heavy self-propelled units and a haul trailer [V].
- **Verified gaps:**
  - no guide on planning extraction in a design-stage handling study;
  - no exclusion distance;
  - no quantified crane load on release;
  - no bundle sling-failure record;
  - no extractor for vertical exchangers or air coolers;
  - TEMA pulling clauses not read;
  - little ground-bearing data.

---

### 6. Manufacturers seen

| Manufacturer | Country | Extractor types | Transport tools | URL |
|---|---|---|---|---|
| MAUS Italia | Italy | Aerial, self-propelled (incl. tracked NAVY), truck, stationary (Fixed NAVY, ShopIN) | BundleTutor Lifter and Mobil; CS trolleys | https://www.mausitalia.it/products/heat-exchangers-maintenance/tube-bundle-extraction-and-handling |
| Peinemann Equipment | Netherlands / USA | Aerial ABE, SPBE, Crawler, SPRM20, truck, furnace tube | Bundle and Combi Lifters, Straddle Carrier, Drip Tray | https://peinemannequipment.com |
| Idrojet / Calder (one line, note A) | Italy / UK | Aerial, pull-and-push, self-propelled, truck | Arm lift, straddle carrier | https://idrojet.com ; https://www.calderltd.com |
| Hydro-Extractors | USA | Aerial 504 | not stated | https://hydro-extractors.com |
| Qingwei | China | BE25–BE125 | not checked | https://qingweiequipment.com |
| Ohmstede (contractor) | USA | Aerial, truck, crawler, heavy, furnace tube | Cradled haul trailer | https://ohmstede.com/field/services/nested-maintenance/bundle-extraction-and-installation |
| Nooter/CIC (contractor) | USA | Aerial, truck, crawler | not stated | https://cicgroup.com/nooter/turnarounds/exchanger-bundle-pulling/ |
| Gerlinger | USA | none | Straddle carriers, roller pallet | https://gerlingercarrier.com/products/tube-bundle-rollers/ |
| NLB | USA | none | Trailer cleaner with rollers | https://www.nlbcorp.com |
| StoneAge [S] | USA | none | Bundle Blaster [S] | https://www.stoneagetools.com/Product/BB-36H-PKG |

---

### 7. Open checks

1. **API 660, current edition:** the clauses replacing 2001 3.1.1, 4.3.1, 4.6.6, 4.11.3 and 4.6.2.1; the §7.5.2.4 wording. Check the 2001 pages and the 4.6.2.1 page break (the 4.11.1 lead-in is now read: A660-04-035).
2. **TEMA 2026 edition:** bundle removal and pulling clauses, RCB-11.8, G-7.11; check whether Inquiry 313 still stands.
3. **IOGP S-710** (supplement to API 660): download is gated.
4. **Idrojet/Calder:** the original maker; datasheets for the Idrojet aerial and truck units, whose web figures are inconsistent.
5. **MAUS:** Mef ShopIN figures (image-only catalogue); the "over 400 kN" text vs the table.
6. **Crane load on sudden release** (CSB, HSE, EI, IChemE LPB, maker manuals); B1/B2 stay [B].
7. **Exclusion distance; sling or choker failure** in bundle work.
8. **Patents** (US 6729833, 6685423, 4227854, 4869638, 9764676, 9612063, 10427581): Google Patents was unreachable. Also identify the "run away" interlock and overturning patents.
9. **Refinery 2005 paper:** the original proceedings reference.
10. **Eng-tips threads** 507181 and 482300 (403): they stay [S].
11. **Barnhart** turnaround case: 404.
12. **Layout literature** on pull space (PIP, CCPS, Mecklenburgh) against REFERENCES.md.
13. **Ground bearing** for Peinemann and MAUS units.

## Part C sources: other aids and lifting accessories (settled 2026-12-07)

Settled by worker D, 2026-12-07, against the primary pages. Tags: [V] means the publisher's or regulator's own page says this. [S] means secondary: a retailer, a third-party copy, an archived excerpt, or one body's account of another body's standard. A publisher sample on a third-party host, such as the iTeh-watermarked ISO preview, is [S]. [B] means inference. Numbers are the standards' values, never the author's rule.

### 1. MEWPs

| Standard or guidance | Title | Edition/status | Publisher | What it says for plant design / maintenance handling | Tag | URL |
|---|---|---|---|---|---|---|
| ISO 18893:2024 (= BS ISO 18893:2024) | MEWPs. Safety principles, inspection, maintenance and operation | Ed. 3, 2024-10 (BS 31 Oct 2024); current; 2014 edition withdrawn | ISO / BSI | User-side standard: selection, inspection, operation. Applies to new MEWPs and to MEWPs in service. | [V] | https://committee.iso.org/standard/85161.html ; https://knowledge.bsigroup.com/products/mobile-elevating-work-platforms-safety-principles-inspection-maintenance-and-operation-2 |
| ANSI/SAIA A92.20 | Design, Calculations, Safety Requirements and Test Methods for MEWPs | 2021, "Most recent"; revises 2020 | SAIA / ANSI | Machine design; no plant-layout content. | [S] | https://webstore.ansi.org/standards/sia/ANSISAIAA92202021-2458430 |
| ANSI/SAIA A92.22 / A92.24 | Safe Use of MEWPs / Training | A92.22-2021 and A92.24-2018 listed; suite first published Dec 2018 | SAIA / ANSI | A92.22's safe-use plan covers "access, preparation and maintenance of the work site prior to using the MEWP" and a rescue plan for an elevated platform. A92.24 has no design content. | [S] (IPAF, describing the 2018 edition) | https://www.ipaf.org/sites/default/files/2019-02/IPAF%20ANSI%20Standards%20User%20Guidance%20%28TE-730-0219-2-en-US%29.pdf |
| IPAF Toolbox Talk A6 | MEWP Ground Conditions | TE-1009-EN--V27.0-2024-10-08 | IPAF | The operator needs "the grounds load bearing capacity (consult the site facility owner if unsure)". Lists manhole covers, drains, floors, cellars and sloping ground as hazards. "Plan your route, always walk the route first". Spreader pads sized to the MEWP weight and ground type. | [V] | https://www.ipaf.org/sites/default/files/2025-01/EN%20-%20IPAF%20Toolbox%20Talk%20A6%20-%20MEWP%20Ground%20Conditions_2.pdf |
| IPAF TE-2003-0225-1 | Assessment of ground conditions and supporting structures for MEWPs | 2025 | IPAF | §6.10, suspended floors: "always request the loading limits from the person in control of the site". The floor "needs to be designed to accommodate load spread". | [V] | https://ipaf.org/sites/default/files/2025-03/Guidance%20document%20Ground%20Conditions%20-%20TE-2003-0225-1-en.pdf |
| NORSOK R-005:2024 | Safe use of lifting and transport equipment in onshore petroleum plants | Dec 2024, current | Standard Norge | MEWP coverage not confirmed. | [V] title | https://online.standard.no/en/norsok-r-005-2024 |

**What the design must provide**
- A stated ground or deck capacity at each MEWP set-up area: IPAF sends the operator to "the site facility owner" [V, A6]. The design creates that figure [B].
- On elevated decks and suspended floors: published loading limits and a structure designed for the MEWP's load spread [V, IPAF §6.10]. No offshore-specific source [B].
- Level set-up areas, clear of covers and voids, with room for outriggers on "suitably sized spreader pads" [V, A6].
- A drivable, walkable route from the road [V, A6; S, A92.22], and room for rescue from an elevated platform [S, A92.22; design item B].

**Not found:** any MEWP road width, gradient, headroom, outreach or clear-space values; NORSOK MEWP clauses.

### 2. Ladders

| Standard or guidance | Title | Edition/status | Publisher | What it says for plant design / maintenance handling | Tag | URL |
|---|---|---|---|---|---|---|
| ISO 14122-4:2016 | Safety of machinery. Permanent means of access. Part 4: Fixed ladders | Ed. 2; confirmed 2021; "to be revised" (ISO/CD in work); 2004 edition and Amd 1:2010 withdrawn | ISO | Used with ISO 14122-1 (choice of access means). | [V] | https://committee.iso.org/standard/61283.html |
| ISO 14122-4:2016, clauses | (preview) | as above | iTeh preview | 4.1.3: 650 mm in front of the rungs (600 mm where pipes or trays cross). 4.2.1: fall protection from 3 000 mm. 4.2.2: the cage "is the preferred choice"; cage plus arrester "shall not be applied". 4.2.3 h): the fall-protection choice considers "handling of tools, and spare parts". 4.3.2: caged staggered flights of 6 000 mm maximum. | [S] | https://cdn.standards.iteh.ai/samples/61283/f3f5b84931a74f4f890b2047d720adcb/ISO-14122-4-2016.pdf |
| BS 4211:2005+A1:2008 | Permanently fixed ladders | Current (26 Apr 2005) | BSI | Ladders on structures outside the machinery scope. | [V] | https://knowledge.bsigroup.com/products/specification-for-permanently-fixed-ladders |
| EN 131 | Ladders (portable) | Parts 1, 2, 3, 4 and 6 amended 2025 (e.g. EN 131-2:2010+A3:2025); previous versions withdrawn 03.11.2025 | CEN | Product standard. | [S] | https://ladderassociation.org.uk/standards/ ; https://evs.ee/en/evs-en-131-2-2010-a2-2017-consolidated |
| 29 CFR 1910.28(b)(9) | Fixed ladders over 24 ft | In force | OSHA | (i)(A): ladders installed before 19 Nov 2018 may have a cage. (i)(B): after that date, a personal fall arrest or ladder safety system. (i)(D): all fixed ladders by 18 Nov 2036. (ii)(B): rest platforms every 150 ft at most. | [V] | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.28 |
| 29 CFR 1910.23 | Ladders | In force | OSHA | (b)(4): 16 in clear width "(measured before installation of ladder safety systems)". (d)(2): 7 in behind. (d)(13): uncaged ladders need 30 in on the climbing side (24 in with deflector plates). | [V] | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.23 |
| HSE ladder guide | Safe use of ladders and stepladders | Current | HSE | "low-risk, short-duration tasks"; "should not automatically be your first choice". More than 30 minutes at a time: "it is recommended you use alternative equipment". "Only carry light materials and tools." | [V] | https://www.hse.gov.uk/work-at-height/ladders/when-how-to-use-ladders-safely.htm ; https://www.hse.gov.uk/work-at-height/ladders/types-of-ladder.htm |
| HSE hierarchy | Assessing all work at height | Current | HSE | Avoid, prevent, mitigate. The next level only "when one level is not reasonably practicable". | [V] | https://www.hse.gov.uk/construction/safetytopics/assess.htm |
| NORSOK S-002 | Working environment | S-002:2025+AC:2026 (Sep 2026) current; 2025 and 2018+AC:2021 withdrawn | Standard Norge | 2025 text not read. | [V] status | https://online.standard.no/en/norsok-s-002-2025 |
| NORSOK S-002 excerpt (pre-2025) | §6.1.3, §6.2.1 | Edition unknown; archived Jan 2021 | SINTEF copy | Stairs or ramp for daily access. Hierarchy: ground, ramps, stairs, stepladders, vertical ladders. "Vertical ladders shall not interfere with the movement or removal of any item." Cage where the flight is over 3 000 mm. | [S] | https://web.archive.org/web/20210118232303/https://www.sintef.no/globalassets/project/hfc/documents/norsok-s-002-toc-main-doc-and-hf-relevant-sections.pdf |

**What the design must provide**
- Stairs or a platform wherever equipment parts are carried up. This is the author's rule (see below). HSE limits ladders to light materials and tools [V].
- Ladders kept clear of equipment-part removal routes, with hatches swinging away from them [S, NORSOK excerpt].
- Clear space in front of the rungs [S, ISO 14122-4 4.1.3; V, 1910.23(d)(13)].
- US projects: a ladder safety system designed into the clear width [V, 1910.28(b)(9)(i)(B), 1910.23(b)(4)]. ISO prefers cages [S]. The project states which regime governs [B].

**Not found:** ISO 14122-1 text; NORSOK S-002:2025 clauses; any HSE weight limit for ladders.

### 3. Rope access

| Standard or guidance | Title | Edition/status | Publisher | What it says for plant design / maintenance handling | Tag | URL |
|---|---|---|---|---|---|---|
| WAHR 2005 Sch. 5 | Personal fall protection systems | In force | legislation.gov.uk | Pt 1 para 3: anchors of sufficient strength "for the purpose of supporting any foreseeable loading". Pt 3 para 1(a): "at least two separately anchored lines". Para 3(a): a single rope only where a second "would entail higher risk". | [V] | https://www.legislation.gov.uk/uksi/2005/735/schedule/5 |
| HSE hierarchy | Assessing all work at height | Current | HSE | Rope access sits under "Mitigate falls", below MEWPs and scaffolds. | [V] | https://www.hse.gov.uk/construction/safetytopics/assess.htm |
| ISO 22846-1:2003 / -2:2012 | Rope access systems. Principles / Code of practice | Both confirmed 2024; current | ISO | System of work. | [V] | https://committee.iso.org/standard/35155.html ; https://committee.iso.org/standard/51354.html |
| BS 7985:2013 | Rope access methods for industrial purposes | Current (30 Sep 2013); supersedes 2009 | BSI | Applies to "other structures (on or offshore)". | [V] | https://knowledge.bsigroup.com/products/code-of-practice-for-the-use-of-rope-access-methods-for-industrial-purposes-recommendations-and-guidance-supplementary-to-bs-iso-22846 |
| BS 8681:2024 | Anchor systems. Provider competence | Current (30 Nov 2024) | BSI | Points to BS 7883 and IRATA ICOP Annex F for anchor design, installation and inspection. | [V] | https://knowledge.bsigroup.com/products/personal-fall-protection-equipment-anchor-systems-specification-for-provider-competence/standard |
| IRATA ICOP | Code of practice for industrial rope access | Full edition not confirmed; Annex R v001, 03/10/2024 | IRATA | Fewer "man-at-risk hours" than other access methods. Annex R: a designated Safe Zone; "Increased loading on anchors for a two-person Rescue". | [V] | https://irata.org/page/what-is-rope-access ; https://irata.org/uploads/documents/TC-102ENG_ICOP_Annex_R__001_03.10.2024_1.pdf |
| SPRAT | Safe Practices for Rope Access Work | Version not confirmed | SPRAT | US practice. | [S] | https://sprat.org/spfaqs/ |
| EN 795:2012 | Anchor devices | 2012 | CEN | Types A, C and D are part of the structure, not PPE. | [S] | https://eur-lex.europa.eu/eli/dec_impl/2015/2181 |

**What the design must provide**
- Two independent anchors per planned location [V, WAHR Pt 3], rated for "any foreseeable loading" [V, Pt 1], including two-person rescue [V, Annex R]. Ratings recorded on the drawings [B]. Design to BS 7883 / ICOP Annex F [V, via BS 8681].
- Permanent anchors treated as structure [S, EN 795].
- A Safe Zone and rescue route [V, Annex R].
- Rope access only where MEWPs, platforms or scaffolds are not reasonably practicable [V, HSE]. It is for inspection and light work, not for lifting equipment parts [B].

**Not found:** an O&G-specific statement of rope access use; anchor strength values.

### 4. Lifting beams and spreaders

| Standard or guidance | Title | Edition/status | Publisher | What it says for plant design / maintenance handling | Tag | URL |
|---|---|---|---|---|---|---|
| ASME BTH-1-2023 | Design of Below-the-Hook Lifting Devices | Issued 11 Oct 2023; next edition "scheduled for publication in 2026" | ASME | Table of contents: 2-2 Design Category, 2-3 Service Class, 3-4 Fatigue Design, Table B-3-1 Service Class Life, Category A and B load spectra. Category C (2020) not verified [S]. | [V] ToC | https://www.asme.org/getmedia/92e0982b-1a65-4a8d-9009-7342b004e00f/BTH-1_2023_ToC.pdf |
| LEEA COPSULE Ed. 10, §21 | Lifting beams, spreaders and frames | Ed. 10 | LEEA | 21.5.2: watch stability "when the lifting points are below the centre of gravity". 21.5.3: the beam and its accessories add to the hook load. 21.6: give the designer the centre of gravity and "available headroom". 21.8.2: store on stands; keep dismantled parts together. | [V] | https://copsule.leeaint.com/copsule/en-GB/latest/id-c4bf0e1a-0b03-4fe4-9c67-6e50972d7bba.html ; …/id-5a82aa9c-6c1a-4ac4-a06c-c7b2c80786ca.html ; …/id-d0a11c5b-390a-4d42-8ac6-2c64714c3d7d.html ; …/id-7eba777d-b068-4522-be79-d73c506730d0.html |
| LEEA guidance | Verification of spreader beams, lifting beams and lifting frames | Number and edition not confirmed | LEEA, via a supplier | Selection, design, verification. | [S] | https://dlhonline.co.uk/media/wysiwyg/dlhonline/PDF/GUIDE_TO_LIFTING_BEAMS_AND_SPREADERS.pdf |
| DNV certification page | Lifting appliances and deck equipment | Current | DNV | Lists "lifting beams, spreaders" as loose gear, under DNVGL-ST-0378 (edition not confirmed). | [V] | https://www.dnv.com/services/certification-materials-components/marine-components-and-systems/lifting-appliances-and-deck-equipment/ |
| DNV-ST-N001 | Marine operations and marine warranty | 2023-12 | DNV | Marine warranty; not plant maintenance. | [V] | https://www.dnv.com/energy/standards-guidelines/dnv-st-n001-marine-operations-and-marine-warranty/ |
| NORSOK R-002:2017+AC:2019 | Lifting equipment | Jan 2022 | Standard Norge | Loose-gear clauses not read. | [V] edition | https://standard.no/en/sectors/petroleum/norsok-standards/r-lifting-equipment/ |

**What the design must provide**
- Beam and rigging mass in the preliminary lifting capacity calculation [V, COPSULE 21.5.3].
- Headroom and a stable geometry, with lifting points above the centre of gravity of the equipment part or checked [V, 21.5.2, 21.6].
- A stated BTH-1 Design Category and Service Class [V exist; values not verified].
- Storage on stands near the point of use, with examination access [V, 21.8.2; location B]. Offshore: loose-gear certification [V, DNV].

**Not found:** BTH-1 definitions; a dedicated DNV spreader standard.

### 5. Multi-leg chain slings

| Standard or guidance | Title | Edition/status | Publisher | What it says for plant design / maintenance handling | Tag | URL |
|---|---|---|---|---|---|---|
| BS EN 818-4:1996+A1:2008 | Chain slings. Grade 8 | "Current, Under Review" | BSI / CEN | Rating of 1- to 4-leg and endless slings. Clause not read. | [V] | https://knowledge.bsigroup.com/products/short-link-chain-for-lifting-purposes-safety-chain-slings-grade-8 |
| EN 818-6:2000+A1:2008; EN 1677-4:2000+A1:2008 | Use and maintenance information; master links | Current (NSAI listings) | CEN | — | [S] | https://shop.standards.ie/en-ie/standards/en-818-6-2000-a1-2008-334352_saig_cen_cen_768016 ; https://shop.standards.ie/en-ie/standards/en-1677-4-2000-a1-2008-334783_saig_cen_cen_768878 |
| ISO 7593:1986 | Chain slings, Grade T(8) | Confirmed 2026 | ISO | Excludes welded slings and slings with unequal reach. | [V] | https://committee.iso.org/standard/14382.html |
| ASME B30.9-2025 | Slings | 2025 | ASME | Includes alloy steel chain. Multi-leg rule not read. | [V] | https://www.asme.org/codes-standards/find-codes-standards/b30-9-slings |
| COPSULE Ed. 10, 1.A5.4.3 | Methods of rating slings | Ed. 10 | LEEA | 1.A5.4.3.2: 2-leg 1.4× / 1.0×; 3- and 4-leg 2.1× (0–45°) / 1.5× (45–60°). 4-leg rated as 3-leg, "on the assumption that the load might be taken by only three of the four legs". "Some national standards have now been amended such that they work on the assumption that the load may be carried by two of the legs." 1.A5.4.3.1: legs "symmetrically disposed in plan". | [V] | https://copsule.leeaint.com/copsule/en-GB/latest/id-3cb996a1-acca-4c6d-95a8-136d5c1ea596.html |
| COPSULE Ed. 10, 14.5.2 | Chain slings: method of use | Ed. 10 | LEEA | SWL marked for 0–45°. Unequal angles: "the leg with the smaller angle to the vertical will have a larger share of the load". 14.5.2.16 Table 1: 4-leg ¾ / ½ / ¼; 3-leg ⅔ / ⅓. | [V] | https://copsule.leeaint.com/copsule/en-GB/latest/id-a8972192-b165-4627-bea3-5bddf04957c4.html |
| NACM convention | Quad sling rating | — | via Columbus McKinnon | "only count 3 of the 4 legs" | [S] | https://cmco.com/en-us/resources/blog/understanding-chain-slings-why-do-only-3-of-4-chain-legs-take-the-load |
| 29 CFR 1910.184(e) | Alloy steel chain slings | In force | OSHA | (e)(1) marking; (e)(3)(i) inspection at least every 12 months. | [V] | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.184 |

**What the design must provide**
- Lifting points symmetric about a stated centre of gravity [V, COPSULE 1.A5.4.3.1, 14.5.2].
- Headroom for legs within 45° of vertical [V, 14.5.2]. Height follows from the spread of the lifting points [B].
- Four-point equipment parts checked without relying on all four legs. The design basis states three legs (LEEA, NACM) or two (some national standards) [V, 1.A5.4.3.2; S, NACM; choice B].

**Not found:** the EN 818-4 and B30.9 legs-carrying-load statements.

### 6. Lifting cages and baskets

| Standard or guidance | Title | Edition/status | Publisher | What it says for plant design / maintenance handling | Tag | URL |
|---|---|---|---|---|---|---|
| BS EN 12079-1:2006 | Offshore containers. Design, manufacture and marking | Withdrawn 18 Jul 2018 | BSI | Not current. | [V] | https://knowledge.bsigroup.com/products/offshore-containers-and-associated-lifting-sets-offshore-containers-design-manufacture-and-marking |
| BS EN ISO 10855-1:2024 (ISO 10855-1:2024, 20 Nov 2024) | Offshore containers and associated lifting sets. Part 1 | Current (30 Nov 2024); 2018 edition withdrawn 28 Nov 2024 | BSI / ISO | Containers of "a maximum gross mass not exceeding 25 000 kg"; "only transport-related requirements". | [V] | https://knowledge.bsigroup.com/products/offshore-containers-and-associated-lifting-sets-design-manufacture-and-marking-of-offshore-containers-2 |
| DNV-ST-E271 | Offshore containers | 2023-03, amended 2024-12 | DNV | Certification of containers "and lifting sets", including periodic inspection. | [V] | https://www.dnv.com/energy/standards-guidelines/dnv-st-e271-offshore-containers/ |
| DNV-ST-E273 | Portable offshore units | 2016-04, amended 2022-05 | DNV | POU design and certification. No examples on the page. | [V] | https://www.dnv.com/energy/standards-guidelines/dnv-st-e273-2-7-3-portable-offshore-units/ |
| IMCA D 060 / LR 006 | Guidelines for lifting operations | Rev. 2.1 (Aug 2022 / Jun 2023) | IMCA | Marine lifting. Appendix C covers lifting personnel. | [V] | https://imca-int.com/product/guidelines-for-lifting-operations |
| NORSOK R-003:2017+AC:2018 | Safe use of lifting equipment | Mar 2018 | Standard Norge | Basket clauses not read. | [V] edition | https://online.standard.no/en/norsok-r-003-2017ac-2018 |
| BS EN 14502-1:2010 | Suspended baskets for persons | Current (31 Aug 2010) | BSI / CEN | "applies to baskets suspended on cranes". | [V] | https://knowledge.bsigroup.com/products/cranes-equipment-for-the-lifting-of-persons-suspended-baskets |
| 29 CFR 1926.1431 | Hoisting personnel | In force | OSHA | (a): "prohibited except where the employer demonstrates" that conventional access is worse or not possible. (c)(1): crane level within 1 %, firm footing. (d)(1): load ≤ 50 % of rated capacity. (e)(4): platform takes 5 × the intended load. (j): 125 % proof test held for five minutes. | [V] | https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.1431 |
| LOLER reg. 5, 9(3) | Lifting persons; examination | In force | legislation.gov.uk | 5(1)(d): a trapped person "can be freed". 9(3)(a)(i): "at least every 6 months" for person-lifting equipment and accessories. | [V] | https://www.legislation.gov.uk/uksi/1998/2307/regulation/5 ; https://www.legislation.gov.uk/uksi/1998/2307/regulation/9 |
| HSE L113 | LOLER ACOP | 2nd ed. 2014, amended 2018 | HSE | — | [V] | https://www.hse.gov.uk/pubns/books/l113.htm |
| HSE page | Lifting people at work | Current | HSE | Equipment not designed for lifting people: "only … in exceptional circumstances (eg for rescue purposes)". | [V] | https://www.hse.gov.uk/work-equipment-machinery/lift-persons.htm |

**What the design must provide**
- Permanent access or MEWP set-up areas at every planned work location, so crane-suspended baskets are not the planned access [V, 1926.1431(a); HSE].
- Where a basket is still foreseen: a level, firm crane position [V, (c)(1)], capacity at 50 % [V, (d)(1)], and a rescue position [V, LOLER 5(1)(d)].
- Laydown zones within crane reach, rated for the planned baskets or containers. The 25 000 kg figure is a scope limit, not a design load [V scope; B].
- Storage and examination access on the 6-month cycle [V, LOLER 9; B].

**Not found:** cargo baskets named as a container type [B]; IMCA basket design guidance; the CEN withdrawal date of EN 12079-1.

### Author rules and supporting sources

These are Botond's rules. The sources support them in their own words; no source number becomes his rule.

1. **A ladder is not acceptable when parts are carried up; it is only for bolting access.** HSE: "Only carry light materials and tools"; "Avoid holding items when climbing"; tasks over 30 minutes call for "alternative equipment" [V]. NORSOK excerpt: stairs for daily access; vertical ladders are last in the hierarchy [S]. ISO 14122-4 4.2.3 h) does **not** support this rule: it covers only the choice of fall protection device [S].
2. **Isolation can be done from a ladder.** No source addresses it. HSE frames ladder work as light work, short duration, with a handhold kept [V]. [CHECK: author wording.]
3. **The manual handling limit is below 25 kg (W1; the author retired "20–25 kg", 2026-12-07), for isolation as well. Heavier blinds rule out a ladder.** HSE INDG143 (rev4, 01/20): the regulations "do not set specific weight limits". The highest filter value is 25 kg (men, close to the body). It assumes a load "easily grasped with both hands" and "a stable body position", neither of which holds on a ladder [V] https://www.hse.gov.uk/pubns/indg143.pdf. NORSOK excerpt: "Lifting of equipment of more than 25 kg shall be done by means of mechanical lifting" [S]. The 20–25 kg range is the author's figure.

### Open checks

1. A92.22-2021: is the work-site access and rescue wording still in it?
2. NORSOK S-002:2025+AC:2026: do the ladder-removal clause, the 3 000 mm cage, the hierarchy and the 25 kg clause survive? The excerpt's edition is unknown and may be a draft.
3. ISO 14122-4 clauses against a purchased copy; the ISO 14122-1 access choice; BSI status of the 2004 adoption.
4. BTH-1: Category C, the definitions, and whether the 2026 edition is out.
5. EN 818-4 and B30.9 multi-leg clauses; which national standards assume two legs.
6. IRATA ICOP edition, Annex T, Annex F; SPRAT version.
7. EN 795 / CEN/TS 16415 status; EU Decision 2015/2181 text.
8. BS ISO 22846-1 adoption status.
9. DNV-ST-0378 edition; R-002 loose gear; R-003 baskets; R-005 MEWPs.
10. EN 1677 parts; EN 818-6 on CEN; LEEA beam guidance number.
11. Author to confirm rules 1–3.
12. All locators checked against the published editions before editorial status.

## Blind (line blank) weights and the ladder limit (settled 2026-12-07)

Settled by D, 2026-12-07, from workers W1 and W2 and comparator C (D-01 to D-13). Scope: ASME B16.48 spectacle (figure-8) blinds, paddle blanks (spades) and paddle spacers (ring spacers). Raised-face tables, carbon steel, Classes 150–1500.

The author's rule is already settled: the manual handling limit is below 25 kg (W1; the earlier "20–25 kg" wording is retired, 2026-12-07), and it covers blinds. The 25 kg crossover therefore governs; the 20 kg columns are kept for reference. A blind above the limit is not a ladder job. The weights below are indicative only. For any real blind, the vendor drawing or the line blank data sheet governs. A source's number is that source's value, not the author's rule.

### Basis

- **B16.48-2005 gives no weights**, only dimensions (Tables 1–5 metric, A-1 to A-5 inch) [V]. It does not tabulate paddle blanks and spacers separately. They are "similar to" the solid and open ends of the figure-8 blank, with "a plain radial handle" (paras 1.2.2, 1.2.3), so the figure-8 values of O, B and t apply. Handles are not dimensioned [V].
- **Formulas** [B: computed from B16.48-2005 Tables 1–5], with ρ = 7,850 kg/m³, nominal t, flat plate, no raised face, no handle and no bolt-hole cut-outs:
  - disc: ρ·π/4·O²·t
  - ring: ρ·π/4·(O² − B²)·t
  - spectacle: disc + ring + web, with web = ρ·(A − O)·W·t (web thickness taken as t; para. 3.1 leaves it open)
- **Script:** W2's `w.py`, copied to `D/w.py` with one fix and re-run with `python3 -I`. Two local transcription errors are corrected from the inch tables: Class 150 NPS 2-1/2 O = 121 mm (Table A-1, 4.75 in; local Table 1 reads 107), and NPS 16 A = 540 mm (Table A-1, 21.25 in; local Table 1 reads 460, which is less than O).
- **Thickness tolerance:** −0/+3.0 mm up to NPS 18 and −0/+4.8 mm for NPS 20 and larger (para. 4.2.2) [V]. "t max" below means nominal t plus that tolerance.
- **"At the limit"** means the nominal weight is within about 0.5 kg of the limit, or the plus tolerance on thickness pushes it over.

### Settlement log

| ID | Decision | Reason |
|---|---|---|
| D-01 | Tables give **bare** spades and spacers. The handle goes in a separate allowance note [B][CHECK]. | Neither handle size has a source. B16.48 gives "a plain radial handle" with no dimensions (paras 1.2.2, 1.2.3). |
| D-02 | Spade crossovers follow W2's bare values: 12/8/8/6/6 at 20 kg and 14/10/8/6/6 at 25 kg (Cl 150/300/600/900/1500). | Follows from D-01. The re-run script confirms the values. |
| D-03 | Spacer crossovers follow W2's bare values: 20/12/10/8/6 at 20 kg and 20/14/10/8/8 at 25 kg. | Follows from D-01. Re-run confirms. |
| D-04 | Cl 1500 NPS 5 spectacle **counts as inside 20 kg**, marked "at the limit". | 19.97 kg at nominal t and 22.1 kg at t max. The "NPS 4–5" wording is dropped. Cl 900 NPS 5 (14.5 kg) is clearly inside. |
| D-05 | O = 121 mm adopted for Cl 150 NPS 2-1/2. No crossover changes (spectacle 1.0 kg). | Table A-1 gives 4.75 in. The value 107 is out of sequence. The printed table still needs checking (open check 2). |
| D-06 | hardhatengineer is cited as **the same geometric calculation, not independent**. W2's density explanation is dropped. | Re-fetch on 2026-12-07: the page gives no basis (density, handle or face). It is 1–2 % above the computed values for discs and rings, but equal or below for spectacles (Cl 1500 NPS 5: 19.55 vs 20.0). |
| D-07 | pipeflange: both pages re-fetched; the figures are [S]. They exceed the computed values by +4 % to +209 % overall, and by **+20 % to +72 % in the 10–40 kg range**. Up to NPS 5 (Cl 150) and NPS 12 (Cl 600), they exceed two solid discs. NPS 18 Cl 150 is listed at t = 22.4 mm (Table 1 gives 25.4). The page also keeps O = 107 at NPS 2-1/2. | Both workers' evidence holds. W1's range starts too high and W2's ends too low. |
| D-08 | pipeflange crossovers, given only to show the spread: Cl 150 NPS 10 at both limits, the same as computed; Cl 600 NPS 5 at both limits, one size smaller. No Cl 300 page. | W1 is right. "About one size smaller" overstates the Cl 150 case. |
| D-09 | The USA Industries brochure gives **one** isolation thickness, 5/16 in for all sizes: "Standard Isolation thickness is 5/16” (+/-1/16)". It gives no weights [V]. | Re-fetched and text extracted. W1 is right. It is not a pressure-rated benchmark. |
| D-10 | HSG253 text checked in the free web PDF (2nd ed. 2006, 81 pp.): para. 41 p. 10, para. 122 p. 27, Fig. 8 p. 53 (identification holes) [V]. **Fig. 8 says nothing about rotation clearance.** That quote comes from projectmaterials only (re-fetched) [V]. HSG253 has no kg threshold for blinds. The page text shows no lugs or davits. The B16.48-2020 scope claim (NPS 26+) is **not** on hardhatengineer, so it stays an open check. | Searched the extracted PDF text for kg, lifting beams, manual handling, two holes and rotation. |
| D-11 | One sentence, based on the full spectacle, with **20 kg and 25 kg stated separately**. The spade clause matches the bare table exactly, and the ladder consequence is kept. The figures are pending author confirmation. | W2's "NPS 8 in Class 300 one size larger" and "NPS 4–5" contradict the tables. The ladder clause carries the author's rule. |
| D-12 | RF effect computed below. The posture caveat is kept, with a locator through HSG253 ref. 11 to L23 (3rd ed. 2004). L23 itself was not read [CHECK]. Nickel alloys kept [CHECK]. The 4.8 mm tolerance for NPS ≥ 20 is applied. The spectacle reaches its crossover **0–2 sizes earlier than the spade, usually one**. | From the crossover table: Cl 300 at 20 kg gives 0, Cl 150 at 25 kg gives 2, Cl 900 at 25 kg gives 0. Every other case gives 1. |
| D-13 | One "t (mm) / kg" format, NPS 2–24, all classes. Bold marks 10–40 kg. | Same values as both workers, except NPS 2-1/2 (D-05). |

### Weight tables

Each cell gives t (mm) / kg, computed [B: B16.48-2005 Table 1 (Cl 150), 2 (300), 3 (600), 4 (900), 5 (1500)]. Bold marks the 10–40 kg band. Below NPS 2, every type weighs under 2 kg in every class. Classes 900 and 1500 have no NPS 3-1/2. hardhatengineer (https://hardhatengineer.com/spectacle-blind-dimensions/, fetched 2026-12-07) [V] gives values within about 2 % of these, but it is not an independent check (D-06).

**Spectacle (figure-8) blind, complete**

| NPS | Cl 150 (T1) | Cl 300 (T2) | Cl 600 (T3) | Cl 900 (T4) | Cl 1500 (T5) |
|---|---|---|---|---|---|
| 2 | 6.4 / 0.7 | 9.7 / 1.2 | 9.7 / 1.3 | 12.7 / 3.0 | 12.7 / 3.0 |
| 3 | 6.4 / 1.1 | 9.7 / 2.2 | 12.7 / 3.0 | 15.7 / 4.8 | 19.1 / 6.6 |
| 4 | 9.7 / 2.8 | 12.7 / 4.1 | 15.7 / 6.2 | 19.1 / 8.7 | 22.4 / **10.8** |
| 5 | 9.7 / 3.4 | 15.7 / 7.1 | 19.1 / **11.5** | 22.4 / **14.5** | 28.4 / **20.0** |
| 6 | 12.7 / 5.5 | 15.7 / 9.4 | 22.4 / **16.0** | 25.4 / **22.1** | 35.1 / **29.6** |
| 8 | 12.7 / 8.4 | 22.4 / **19.4** | 28.4 / **28.2** | 35.1 / 46.1 | 41.1 / 52.8 |
| 10 | 15.7 / **15.1** | 25.4 / **29.2** | 35.1 / 54.0 | 41.1 / 78.1 | 50.8 / 98.7 |
| 12 | 19.1 / **26.8** | 28.4 / 43.8 | 41.1 / 80.5 | 47.8 / 116.8 | 60.5 / 168.7 |
| 14 | 19.1 / **32.8** | 31.8 / 67.5 | 44.5 / 99.8 | 53.8 / 140.3 | 66.5 / 229.6 |
| 16 | 22.4 / 49.9 | 38.1 / 97.4 | 50.8 / 150.6 | 60.5 / 187.8 | 76.2 / 319.6 |
| 18 | 25.4 / 61.4 | 41.1 / 127.2 | 53.8 / 182.8 | 66.5 / 251.8 | 85.9 / 431.7 |
| 20 | 28.4 / 83.0 | 44.5 / 163.2 | 63.5 / 267.3 | 73.2 / 329.9 | 95.3 / 539.2 |
| 24 | 31.8 / 128.2 | 50.8 / 258.9 | 73.2 / 402.8 | 88.9 / 575.8 | 111.3 / 896.5 |

**Paddle blank (spade), bare disc**

| NPS | Cl 150 (T1) | Cl 300 (T2) | Cl 600 (T3) | Cl 900 (T4) | Cl 1500 (T5) |
|---|---|---|---|---|---|
| 2 | 6.4 / 0.4 | 9.7 / 0.7 | 9.7 / 0.7 | 12.7 / 1.5 | 12.7 / 1.5 |
| 3 | 6.4 / 0.7 | 9.7 / 1.3 | 12.7 / 1.7 | 15.7 / 2.6 | 19.1 / 3.5 |
| 4 | 9.7 / 1.8 | 12.7 / 2.5 | 15.7 / 3.5 | 19.1 / 4.9 | 22.4 / 5.9 |
| 5 | 9.7 / 2.3 | 15.7 / 4.4 | 19.1 / 6.7 | 22.4 / 8.2 | 28.4 / **11.0** |
| 6 | 12.7 / 3.8 | 15.7 / 6.0 | 22.4 / 9.6 | 25.4 / **12.8** | 35.1 / **16.8** |
| 8 | 12.7 / 6.0 | 22.4 / **12.8** | 28.4 / **17.7** | 35.1 / **27.4** | 41.1 / **30.9** |
| 10 | 15.7 / **11.0** | 25.4 / **20.2** | 35.1 / **34.1** | 41.1 / 47.3 | 50.8 / 58.5 |
| 12 | 19.1 / **19.4** | 28.4 / **30.7** | 41.1 / 52.2 | 47.8 / 72.2 | 60.5 / 100.1 |
| 14 | 19.1 / **23.6** | 31.8 / 45.7 | 44.5 / 65.6 | 53.8 / 89.0 | 66.5 / 135.6 |
| 16 | 22.4 / **36.1** | 38.1 / 67.5 | 50.8 / 98.9 | 60.5 / 122.0 | 76.2 / 191.2 |
| 18 | 25.4 / 46.7 | 41.1 / 89.4 | 53.8 / 123.4 | 66.5 / 165.3 | 85.9 / 261.0 |
| 20 | 28.4 / 63.7 | 44.5 / 116.3 | 63.5 / 180.5 | 73.2 / 218.6 | 95.3 / 332.3 |
| 24 | 31.8 / 100.0 | 50.8 / 186.7 | 73.2 / 279.5 | 88.9 / 382.2 | 111.3 / 554.6 |

**Paddle spacer (ring spacer), bare ring**

| NPS | Cl 150 (T1) | Cl 300 (T2) | Cl 600 (T3) | Cl 900 (T4) | Cl 1500 (T5) |
|---|---|---|---|---|---|
| 2 | 6.4 / 0.3 | 9.7 / 0.5 | 9.7 / 0.5 | 12.7 / 1.3 | 12.7 / 1.3 |
| 3 | 6.4 / 0.4 | 9.7 / 0.8 | 12.7 / 1.1 | 15.7 / 2.0 | 19.1 / 2.8 |
| 4 | 9.7 / 1.0 | 12.7 / 1.5 | 15.7 / 2.4 | 19.1 / 3.5 | 22.4 / 4.4 |
| 5 | 9.7 / 1.1 | 15.7 / 2.5 | 19.1 / 4.5 | 22.4 / 5.7 | 28.4 / 8.2 |
| 6 | 12.7 / 1.5 | 15.7 / 3.2 | 22.4 / 6.0 | 25.4 / 8.7 | 35.1 / **11.7** |
| 8 | 12.7 / 2.2 | 22.4 / 6.2 | 28.4 / 9.8 | 35.1 / **17.7** | 41.1 / **20.4** |
| 10 | 15.7 / 3.8 | 25.4 / 8.5 | 35.1 / **18.9** | 41.1 / **29.5** | 50.8 / **38.1** |
| 12 | 19.1 / 7.0 | 28.4 / **12.4** | 41.1 / **27.1** | 47.8 / 43.0 | 60.5 / 65.8 |
| 14 | 19.1 / 8.7 | 31.8 / **20.9** | 44.5 / **32.8** | 53.8 / 49.3 | 66.5 / 90.1 |
| 16 | 22.4 / **13.3** | 38.1 / **28.8** | 50.8 / 49.6 | 60.5 / 63.3 | 76.2 / 123.0 |
| 18 | 25.4 / **14.0** | 41.1 / **36.5** | 53.8 / 56.9 | 66.5 / 83.0 | 85.9 / 163.5 |
| 20 | 28.4 / **18.5** | 44.5 / 45.5 | 63.5 / 83.8 | 73.2 / 107.1 | 95.3 / 198.0 |
| 24 | 31.8 / **27.0** | 50.8 / 70.1 | 73.2 / 118.7 | 88.9 / 186.8 | 111.3 / 327.7 |

**Spectacle vs half.** The solid half is 58–71 % of the full spectacle; at NPS 8, 0.71 (Cl 150) to 0.58 (Cl 1500) [B]. A spectacle that is fitted or removed is handled whole. So the ladder decision uses the full spectacle weight.

### Crossovers: largest NPS at or below the limit

Bare, nominal t [B]. The value in brackets is the weight at nominal t, then at t max. † = at the limit.

| Type | Class | ≤ 20 kg | ≤ 25 kg |
|---|---|---|---|
| Spectacle | 150 | NPS 10 (15.1; 17.9) | NPS 10 (NPS 12 = 26.8) |
| Spectacle | 300 | NPS 8 (19.4; 22.0) † | NPS 8 (NPS 10 = 29.2) |
| Spectacle | 600 | NPS 6 (16.0; 18.2) | NPS 6 (NPS 8 = 28.2) |
| Spectacle | 900 | NPS 5 (14.5; 16.4) | NPS 6 (22.1; 24.7) |
| Spectacle | 1500 | NPS 5 (20.0; 22.1) † | NPS 5 (NPS 6 = 29.6) |
| Spade | 150 | NPS 12 (19.4; 22.5) † | NPS 14 (23.6; 27.3) † |
| Spade | 300 | NPS 8 (12.8; 14.6) | NPS 10 (20.2; 22.6) |
| Spade | 600 | NPS 8 (17.7; 19.6) | NPS 8 (NPS 10 = 34.1) |
| Spade | 900 | NPS 6 (12.8; 14.3) | NPS 6 (NPS 8 = 27.4) |
| Spade | 1500 | NPS 6 (16.8; 18.3) | NPS 6 (NPS 8 = 30.9) |
| Spacer | 150 | NPS 20 (18.5; 21.6) † | NPS 20 (NPS 24 = 27.0) |
| Spacer | 300 | NPS 12 (12.4; 13.7) | NPS 14 (20.9; 22.9) |
| Spacer | 600 | NPS 10 (18.9; 20.5) † | NPS 10 (NPS 12 = 27.1) |
| Spacer | 900 | NPS 8 (17.7; 19.2) | NPS 8 (NPS 10 = 29.5) |
| Spacer | 1500 | NPS 6 (11.7; 12.7) | NPS 8 (20.4; 21.9) |

Going from 20 kg to 25 kg moves the spectacle crossover only in Class 900. Above NPS 6, weight roughly doubles with each size step, so the class matters more than the choice of limit.

**Handle allowance (separate note) [B][CHECK].** No source dimensions a paddle handle. The two workers' assumptions bracket it: flat bar 50 × 150 mm × t (low) and W × 150 mm or 50 × 250 mm × t (high). At the crossover sizes this adds about **1–4 kg to a spade** (Cl 150 NPS 12: 1.1–2.3; Cl 600 NPS 8: 1.7–3.2; Cl 1500 NPS 6: 2.1–3.7) and **about 2–5 kg to a spacer** (Cl 150 NPS 20: 1.7–4.0; Cl 1500 NPS 8: 2.4–4.9). With a handle, the 20 kg spade crossovers in Cl 150, 600 and 1500 and the 20 kg spacer crossovers in Cl 150, 600 and 900 reach or pass the limit. The real handle comes from the vendor drawing.

**Raised face effect [B][CHECK].** B16.48 para. 3.3.1 makes a raised face a purchaser option, with its height "in addition to the thicknesses, t". Facing dimensions are taken from B16.5, and B16.48 does not tabulate them. So the face diameter R and height below are B16.5 values not checked against the standard [CHECK]: height 2 mm for Cl 150/300 and 7 mm for Cl 600 and above, face on both sides. B and t are from B16.48.

| Class / item at crossover | Bare | With RF | Effect |
|---|---|---|---|
| Cl 300 spectacle NPS 8 (R 269.9) | 19.4 | 21.8 | +12 %, over 20 |
| Cl 300 spade NPS 10 (R 323.8) | 20.2 | 22.8 | +13 %, still ≤ 25 |
| Cl 300 spacer NPS 14 (R 412.8) | 20.9 | 22.0 | +5 % |
| Cl 600 spectacle NPS 6 (R 215.9) | 16.0 | 21.8 | +36 %, over 20 |
| Cl 600 spade NPS 8 (R 269.9) | 17.7 | 24.0 | +36 %, over 20, near 25 |
| Cl 600 spacer NPS 10 (R 323.8) | 18.9 | 21.9 | +16 %, over 20 |
| Cl 1500 spectacle NPS 5 (R 185.7) | 20.0 | 24.5 | +23 %, at the 25 kg limit |
| Cl 1500 spade NPS 6 (R 215.9) | 16.8 | 20.8 | +24 %, over 20 |
| Cl 1500 spacer NPS 8 (R 269.9) | 20.4 | 23.1 | +13 % |

So W2's "20–35 %" holds for Cl 600 and above at these sizes, and W1's "small" holds only for Cl 150/300 rings. An RF blank can shift a 20 kg crossover down one size in Cl 300 and above.

### Indicative sentence (pending author confirmation)

> As an indicative figure only, a carbon steel ASME B16.48 spectacle blind stays within 20 kg up to about NPS 10 in Class 150, NPS 8 in Class 300, NPS 6 in Class 600 and NPS 5 in Classes 900 and 1500. Class 300 NPS 8 and Class 1500 NPS 5 are at the limit. At 25 kg, the only change is NPS 6 in Class 900. A single spade stays within 20 kg up to about NPS 12 in Class 150 (at the limit), NPS 8 in Classes 300 and 600 and NPS 6 in Classes 900 and 1500. At 25 kg the spade reaches NPS 14 in Class 150 (at the limit) and NPS 10 in Class 300, and the other classes do not change. These figures are for bare, flat plates at nominal thickness. A handle, a raised face or the thickness tolerance can push a blind over the limit. Above these sizes, a blind is not a ladder job: plan a handling aid. The vendor drawing or line blank data sheet gives the weight to check.

### Caveats

- **Material:** stainless steel is 1–2 % heavier and duplex about the same. Nickel alloys are up to about 13 % heavier (ρ ≈ 8,900 kg/m³), and alloy blanks may be thicker [CHECK].
- **RTJ:** ring-joint blanks have their own tables (B16.48-2005 Tables 7–18). For these, the inside diameter equals the pipe OD (para. 4.3(f)). They were not computed; expect them to be heavier than RF [CHECK].
- **Thickness:** projects may specify a calculated thickness (ASME B31.3 blank formula plus corrosion allowance) instead of the B16.48 t. Weight scales linearly with t: +3 mm adds 10–25 % in the 10–40 kg band. Isolation-only plates (5/16 in, USA Industries [V]) are not pressure-rated and are no benchmark for positive isolation.
- **Spectacle turned in place:** swinging the spectacle on one loosened bolt takes part of the load, but only if the bolting allows it. Fitting or removing it, or swinging it on a vertical line, means handling the full weight. Spectacles also need rotation clearance: "approximately disc diameter + handle length" (https://blog.projectmaterials.com/flanges/spectacle-blind-spade-ring-spacer) [V].
- **Identification:** B16.48-2005 paras 7.2–7.3 call for a solid spade handle and a spacer handle with one hole. HSG253 Fig. 8 gives as an example: "slip-rings have two holes on their tail while spades have one" [V]. The book must not mix the two conventions.
- **Posture:** the 25 kg reference mass (ISO 11228-1) assumes a good posture. A blind held at arm's length between flanges, or worked from a ladder, is far from that. HSG253 ref. 11 (p. 77) points to L23 (3rd ed., 2004) for the manual handling assessment. Its guideline values were not read [CHECK].

### HSG253 handling guidance

HSE, *The safe isolation of plant and equipment*, HSG253, 2nd ed., 2006. Free web PDF, 81 pp., https://www.hse.gov.uk/pubns/priced/hsg253.pdf [V]:

- Para. 41, p. 10 (design): "Where spades need to be inserted … lifting beams suitable for attachment of portable lifting appliances, or access for cranes, should be provided."
- Para. 122, p. 27: the isolation risk assessment includes "personal injury considerations, eg manual handling". Para. 54, p. 15 lists manual handling training and assessment among the training needs.
- Fig. 8, p. 53: marking of size, material and class; slip-ring and spade identification holes; separate storage.
- HSG253 gives no weight threshold for blinds. B16.48 has no lifting-lug requirement. Lugs, eye bolts or tapped holes are a purchaser or vendor option [S, no source].

### Open checks

1. Get one genuine manufacturer weight table (B16.48, RF, CS). The only tabulated web source repeats the calculation.
2. Check the printed B16.48 Table 1 for Cl 150 NPS 2-1/2 O (121 mm) and NPS 16 A (540 mm). Check the dimensions, the handle definition and the scope (NPS > 24?) against B16.48-2020.
3. Check the B16.5 raised-face diameter R and height (2 mm and 7 mm) used in the RF table.
4. Get the handle width, length and thickness from a vendor drawing to replace the 1–5 kg range.
5. Check the HSG253 page numbers against the printed edition. They are from the free web PDF.
6. Check L23 for guideline weights and posture reductions before citing it.
7. EI isolation guidance and Sutton were not reached. Check them for blind handling aids (davits, trolleys, lugs).
8. Author: confirm the indicative sentence, and that the full spectacle governs the ladder decision.
9. RTJ weights (Tables 7–18), if the book needs them.

## Mobile working platforms (MEWPs) and their limitations (settled 2026-12-07)

Settled research for Ch. 5 (D, 2026-12-07, from M1, M2 and comparator C). Main subject: the **boom MEWP (cherry picker)**, which the author says plants normally use. Towers, scissor lifts and podiums get a short comparison only.

Tags: [V] primary page fetched (manufacturers as "manufacturer states"); [S] secondary or snippet; [B] workers' or settler's inference. Treat [S] and [B] as `[CHECK]`. Every number is the source's value, never the author's rule.

> **Author ruling, 2026-12-07 (via EIC, MEMORY), supersedes the position and mapping below where they conflict:**
> - **Cherry picker (boom MEWP):** works from grade. It may carry parts, each below 25 kg (W1) and handled manually from the cage. It cannot reach air coolers.
> - **Mobile scaffold tower:** can stand on grating, has internal ladders, and carries hand tools only.
> - "Do not mix the two."
> - The air cooler belt-check example for MEWPs is **withdrawn**.
> - "Frequent" = **F1 only**.
> - Frequent access is resolved by design (fixed platform). Tower and cherry picker are less-safe fallbacks (see the author answers at the end of this section).
> - Read every "no weight carried", "air cooler" and "very frequent" statement below in this light.

**Author's position (his own, kept as stated):** O&G usually dislikes mobile working platforms and prefers fixed scaffolding, unless the work is very frequent and no weight is carried (e.g. air cooler belt checks).

### Settlement log

| ID | Decision | Reason |
|---|---|---|
| D-01 | Keep both predecessors: BS EN 280:2013+A1:2015 (withdrawn 17 Feb 2022) and BS EN 280:2001+A2:2009 (withdrawn 31 Aug 2013). Drop M1's link from 12.5 m/s to the 2001 edition | The IPAF wind PDF names no edition (C). 12.5 m/s is now tied to the 2022 edition (D-05) |
| D-02 | BS EN 1004-2:2021 (current; supersedes EN 1298:1996). BS 1139-6:2022 (current, 31 Jul 2022); the 2014 edition was withdrawn 27 Jan 2022 | D fetched the BSI catalogue. The "2021" BS 1139-6 entry is a draft for comment, not a standard |
| D-03 | IPAF safe-use list kept (list only); BS 8620:2016 per PASMA. ISO 16368, A92.20/.24, EN 131-7 stay `[CHECK]` | Neither worker reached iso.org or ANSI |
| D-04 | Boom loads from M2 (manufacturer states 227 / 250 kg). M1's IPAF reduction kept, labelled as a **scissor** example | M2 has boom data. M1's example is a scissor |
| D-05 | 12.5 m/s settled [V]: IPAF TE-1092, and DIN EN 280-1:2022-10 Annex B heading | D fetched the DIN contents list. The clause body was not read: light `[CHECK]` |
| D-06 | PASMA tower limit 7.6 m/s [V] | C fetched pasma.co.uk. Trade-magazine source dropped |
| D-07 | IPAF 80% only with "in specific configurations"; 5.3 t per wheel is [B] arithmetic | C confirmed the qualifier |
| D-08 | Pyroban [V, manufacturer states]: Category 3G typical for Zone 2, silent on Zone 1. Zone 1 conversion [S]. Permit route to the author | C fetched the page |
| D-09 | Shrouds only with the FOD 3-2014 caveat. 2010 guidance: Strategic Forum for Construction Plant Safety Group (SFPSG), CPA 1002 [V]. 2022 revision attributed to CIPSG [S] | D read the 2010 cover. ipaf.org pages for 2022 returned 403. Same document line |
| D-10 | LOLER reg 9(3)(a)(i), 6 months [V]. 12-month figure dropped for MEWPs | 12 months is for other lifting equipment |
| D-11 | Offshore: no source; both [B]. "Fixed access default offshore" goes to the author | Not a finding |
| D-12 | Hierarchy carried as synthesised: permanent access above all three; scaffold, tower and MEWP equal below it | WAHR reg 6 [V] and INDG401 Fig. 1 [V] (C) |
| D-13 | IPAF categories 1a/1b/3a/3b, PAL+, MEWPs for Managers [V] | M2 read TE-1095 App. 1 |

### Types and governing standards

| Type | Standard / guidance | Edition / status | Scope (as the source states it) | Tag | URL |
|---|---|---|---|---|---|
| **Boom MEWP** (and all MEWPs), design | BS EN 280-1:2022 | Current, "Under Review". Supersedes BS EN 280:2013+A1:2015 | Design, stability, construction, examinations and tests. **Excludes "Use in potentially explosive atmospheres"** | [V] | https://knowledge.bsigroup.com/products/mobile-elevating-work-platforms-design-calculations-stability-criteria-construction-safety-examinations-and-tests-2 |
| Predecessors | BS EN 280:2013+A1:2015; BS EN 280:2001+A2:2009 | Withdrawn 17 Feb 2022; 31 Aug 2013 | Same exclusion (2015) | [V] | https://knowledge.bsigroup.com/products/mobile-elevating-work-platforms-design-calculations-stability-criteria-construction-safety-examinations-and-tests-1 ; https://knowledge.bsigroup.com/products/mobile-elevating-work-platforms-design-calculations-stability-criteria-construction-safety-examinations-and-tests |
| MEWP with a load-lifting appliance | EN 280-2 | Read with EN 280-1 | Load-lifting appliances on the boom or platform | [S] | https://shop-checkout.bsigroup.com/products/mobile-elevating-work-platforms-additional-safety-requirements-for-load-lifting-appliances-on-the-extending-lifting-structure-and-work-platform_hard-copy |
| Safe use | ISO 18893; ANSI A92.22; BS 8460; AS 2550.10 | Editions not given | Listed by IPAF as safe-use references | [V, list only] | https://ipaf.org/sites/default/files/2022-03/Safe%20Use%20of%20MEWPs%20in%20Public%20Areas%20(TE-1095-0222-1-en-GB).pdf |
| US regulation | OSHA 29 CFR 1926.453 | In force | Load limits, outriggers, no travel when elevated | [V] | https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.453 |
| Wind | IPAF TE-1092-0620-1 | 2020 | Indoor and outdoor ratings | [V] | https://www.ipaf.org/sites/default/files/2021-12/IPAF%20Wind%20Rating%20Guidance%20%28TE-1092-0620-1-en-US%29.pdf |
| Entrapment | HSE FOD 6-2010, FOD 3-2014; HSE RR1180 (2022); SFPSG CPA 1002 (2010); CIPSG revision (2022) | Current; 2022 revision [S] | Trapping against structures; secondary guarding | [V] / [S] | https://www.hse.gov.uk/safetybulletins/mewp-operator-entrapment-crushing.htm ; https://www.hse.gov.uk/research/rrhtm/rr1180.htm ; https://www.ipaf.org/sites/default/files/2018-01/Avoiding%20Trapping%20Crushing%20Injuries%20Part%202%20-%20Best%20Practice%20Guidance%20for%20MEWPs%20%2807-2010%20EN-GB%29.pdf ; https://www.ipaf.org/en/node/8965 |
| UK examination and inspection | LOLER 1998 reg 9; WAHR 2005 regs 6 and 12 | In force | 6-monthly exam; hierarchy; inspection | [V] | https://www.legislation.gov.uk/uksi/1998/2307/regulation/9 ; https://www.legislation.gov.uk/uksi/2005/735/regulation/6 ; https://www.legislation.gov.uk/uksi/2005/735/regulation/12 |
| *Comparison:* mobile access tower | BS EN 1004-1:2020; BS EN 1004-2:2021 (manuals, supersedes EN 1298:1996) | Current | Towers 0–8 m outdoors, 0–12 m indoors | [V] | https://pasma.co.uk/scaffold-towers/design-standards-for-towers-and-podiums/ ; https://knowledge.bsigroup.com/products/mobile-access-and-working-towers-made-of-prefabricated-elements-rules-and-guidelines-for-the-preparation-of-an-instruction-manual |
| *Comparison:* tower outside EN 1004-1 | BS 1139-6:2022 | Current, published 31 Jul 2022 | Taller, linked, cantilever, multi-deck towers; wind loads > 0.1 kN/m² | [V] | https://knowledge.bsigroup.com/products/metal-scaffolding-prefabricated-tower-scaffolds-outside-the-scope-of-bs-en-1004-1-but-utilizing-components-from-such-systems-specification |
| *Comparison:* podium / LLWP | BS 8620:2016 (formerly PAS 250); EN 131-7 | BS 8620 per PASMA; EN 131-7 not verified | Podiums | [V] / `[CHECK]` | https://pasma.co.uk/scaffold-towers/design-standards-for-towers-and-podiums/ |

### Limitations of the boom MEWP

#### 1. Basket load and persons: no equipment parts

- One manufacturer states the Niftylift HR21 4x4 has a safe working load of 250 kg and "lifts two people and their tools" [V] https://www.niftylift.com/uk/products/self-propelled-diesel/hr21-4x4. The HR12 4x4 is listed at 227 kg [V] https://www.niftylift.com/uk/products/self-propelled-diesel/hr12-4x4-mk2
- OSHA: "Do not use the aerial lift as a crane" and "Do not carry objects larger than the platform" [V] https://www.osha.gov/sites/default/files/publications/aerial-lifts-factsheet.pdf. 1926.453(b)(2)(vi): manufacturer load limits "shall not be exceeded" [V] (URL in table).
- IPAF: some MEWPs have a reduced outdoor rating, e.g. "two person indoors or one person outdoors". Its worked example is a scissor lift, 500 lb indoors and 250 lb outdoors [V] (TE-1092 URL in table).
- Loads lifted from the platform need an appliance to EN 280-2 [S] (URL in table).
- [B] Two people use most of a 227–250 kg rating; a valve actuator or motor cannot go in the basket.

What the design must provide:
- A separate handling route for every equipment part above hand-tool weight: davit, beam, monorail or crane access to a laydown zone.
- Where a task is done from a MEWP, check that the spares and tools for that task fit within the basket's rated load. Record it in the lifting matrix.

#### 2. Height and outreach

- Manufacturer states: HR21 has 18.8 m platform height and 13 m outreach; HR12 has 12.1 m working height and 6.4 m outreach [V] (Niftylift URLs above).
- OSHA: "Do not exceed vertical or horizontal reach limits" [V] (fact sheet).
- [B] Many booms have restricted and unrestricted envelopes, so a unit may reach a point only with a reduced load. `[CHECK]` on a real range chart.

What the design must provide:
- For each MEWP-served point: a set-up position, height and outreach checked against the envelope of a named machine class, shown on the plot plan or model.
- Clearance for the whole boom path and the turntable and counterweight swing, not only the basket at the end point.

#### 3. Ground and deck bearing

- IPAF: "Test have shown in specific configurations as much as 80% of the total weight of the MEWP may be transferred through one wheel or outrigger" [V] (TE-1095 §6.8, URL in table). Each machine should have a point-load decal at each contact [V]. The IPAF pad calculator needs the maximum load per outrigger and the allowable ground pressure [V] https://pads.ipaf.org
- HSE: "firm and level ground"; overturning from "trenches, manholes and uncompacted backfill"; outriggers "extended and chocked"; temporary covers strong enough for the pressure [V] https://www.hse.gov.uk/construction/safetytopics/mewp.htm
- Manufacturer states: HR21 minimum mass 6,640 kg [V]. Applying the IPAF figure gives about 5.3 t on one wheel in the worst configuration [B, arithmetic].

What the design must provide:
- Paved standing areas and routes rated for the manufacturer's maximum wheel or outrigger load.
- No drains, gratings, trench lids or manhole covers under set-up positions, unless rated for the wheel load.
- Set-up slope within the manufacturer's operating limit `[CHECK]` (HR21's 45% is a travel figure).
- On elevated decks and offshore, a deck and grating check for the point load.

#### 4. Wind

- IPAF: "Typically, an outdoor-rated MEWP has a maximum wind rating of 28mph (12.5m/s)"; indoor-only units 0 m/s [V] (TE-1092).
- DIN EN 280-1:2022-10 contents: "Annex B (informative) Use of MEWPs in wind speeds greater than 12,5 m/s" [V] https://www.din.de/de/mitwirken/normenausschuesse/nam/veroeffentlichungen/wdc-beuth:din21:358069670/toc-3387326/download
- Genie (manufacturer states): the MEWP "must not be raised when wind speeds may exceed 28 mph (12.5 m/s)" [V] https://www.genielift.com/en/aerialpros/wind-speed-ratings-mewp
- IPAF: wind "may be 50% greater at a height of 20 metres" [S] https://www.ipaf.org/en/node/5848. Netting increases wind area, and the manufacturer may reduce the rating [V] (TE-1095).
- HSE: "Set a maximum safe wind speed for operation" [V] (HSE MEWP page).

What the design must provide:
- Weather downtime at exposed points (column tops, flare structures, weather decks); fixed access where needed in all weathers [B].
- No sheeting or panels carried on the basket unless the manufacturer approves them.

#### 5. Hazardous areas

- EN 280-1:2022 excludes "Use in potentially explosive atmospheres" [V] (BSI). A standard MEWP is not designed for zoned areas.
- HSE: Category 2 equipment is for Zone 1 and Category 3 for Zone 2 [V] https://www.hse.gov.uk/electricity/atex/definitions.htm. The EPS Regulations 2016 cover electrical and mechanical equipment [V] https://www.hse.gov.uk/fireandexplosion/atex.htm
- Pyroban (manufacturer states): boom lifts and scissors need protection before use in explosive areas. This is "sometimes overlooked" for short-term maintenance. For Zone 2, "Category 3G explosion protection is typically required". Gas detection with automatic shutdown is part of its offer [V] https://pyroban.com/platforms-causing-explosions. **The page is silent on Zone 1.**
- A Zone 1 conversion offer was seen only in search results [S]. An Ex 3G scissor, Airo SF 1700-E/L-2E (2009 article) [S] https://www.khl.com/news/airos-new-explosion-proof-scissor/32746.article
- No IPAF, HSE or EI guidance on MEWPs in Zone 1/2 was found.

What the design must provide:
- The area classification drawing overlaid on the MEWP access plan.
- For each set-up point inside a zone, a stated route: an Ex-protected unit (and its availability), or fixed access. The permit route is a question for the author (below).

#### 6. Congestion and entrapment

- HSE FOD 6-2010: operators "trapped between the guardrails or other equipment on the platform and adjacent obstructions" [V] (HSE bulletin URL in table).
- HSE FOD 3-2014: in fatal cases the operator was crushed against a cover over the controls. "Covers/shrouds on machine controls do not protect against entrapment" [V] (same URL). HSE's MEWP page suggests shrouded or protected controls [V]. **The book must give the FOD 3-2014 caveat wherever shrouds are mentioned.**
- HSE RR1180: two guarding types, "pressure sensing devices, and physical barriers". For other scenarios "little or no protection would be given". There was "no common standard to assess their performance" [V] https://www.hse.gov.uk/research/rrhtm/rr1180.htm
- SFPSG (2010): operators, "particularly of boom-type MEWPs", trapped between basket and overhead obstruction [V] (CPA 1002 URL in table). IPAF: secondary guarding "can provide additional protection" [V] (TE-1095 §6.9).
- OSHA: "Do not position aerial lifts between overhead hazards" [V] (fact sheet).

What the design must provide:
- Clear space above and beside each MEWP work point. The operator must not work up into a pipe-rack underside, cable trays or secondary steel.
- No clear boom path: make it a fixed-access location. Secondary guarding is residual [B].

#### 7. Travel routes and set-up space

- OSHA and 1926.453: no travel with the platform raised or with people in the basket, unless the unit is designed for it [V]. EN 280-1:2022 defines "elevated travel position" [V] (BSI).
- IPAF: a restricted drop zone around all parts of the MEWP [V] (TE-1095).
- Manufacturer states: HR21 is 2.27 × 6.62 m, turning radius 3.89 m [V] (Niftylift).

What the design must provide:
- A continuous route from the plant road to each MEWP point, with width, turning radius, headroom and ramps sized for a named machine class.
- A set-up footprint plus drop zone that keeps escape routes clear and stays apart from the laydown zone.

#### 8. Rescue, training, examination

- HSE: "Have a plan for rescuing someone from a MEWP and practise it". Operators need a recognised course and familiarisation on the model [V] (HSE MEWP page). IPAF: the ground control key stays in the base, with a person familiar with the ground controls attending [V] (TE-1095 §6.10).
- IPAF courses: categories 1a/1b/3a/3b, PAL+, MEWPs for Managers [V] (TE-1095 App. 1).
- LOLER reg 9(3)(a)(i): lifting equipment for persons examined "at least every 6 months", or to an examination scheme [V]. A hired MEWP must come with evidence of its last examination [V] https://www.hse.gov.uk/pubns/indg401.pdf
- WAHR reg 12: inspect in position after assembly and after exceptional events. Construction platforms with a 2 m fall: every 7 days [V]. PASMA: towers after assembly or significant alteration [V] https://pasma.co.uk/faqs/inspections/

What the design must provide:
- Ground space at the base for a rescuer, and a basket that can be lowered from the ground controls without fouling.

#### 9. Offshore

- No primary source on offshore MEWP use (deck loads, motion, space) was found.
- [B] Deck point loads, small free deck and weather (items 3, 4, 6) bite harder offshore. On floating units, motion is outside a static-base stability basis unless the manufacturer states otherwise.

What the design must provide:
- Documented deck rating, space and motion criteria for any MEWP use offshore. Whether fixed access is the offshore default goes to the author (question 1).

### Comparison: towers, scissor lifts, podiums

- **Mobile access tower:** BS EN 1004-1:2020 covers 0–8 m outdoors and 0–12 m indoors. Other configurations fall under BS 1139-6:2022 [V]. PASMA: "If the average wind speed reaches 17mph (Beaufort 4, 27km/h or 7.6m/s) you should cease work and dismantle the tower" [V] https://pasma.co.uk/faqs/safety/. It has no engine but is slow to erect in congested modules [B].
- **Scissor lift:** vertical reach only, no outreach over obstructions. Same wind ratings [V, IPAF]. Larger deck, but outdoor capacity may be reduced (IPAF example above) [V]. [B] Suited to open, level areas, rarely to process units.

### Mapping to the lifting matrix

- A MEWP is an **access aid only**. It is never a handling method for equipment parts.
- In the matrix, enter the MEWP in the access column for the task. Each equipment part still needs its own handling method and route to the laydown zone.
- Note machine class, set-up position, zone status and wind exposure on the line.

### Mapping against the author's position

**Hierarchy (carried as synthesised from WAHR reg 6 [V] and INDG401 Fig. 1 [V]):** (1) permanent access, i.e. an existing place of work such as a fixed platform with guard rails, ranks **above** scaffold, tower and MEWP. (2) Scaffold, tower and MEWP sit **at the same step** below it, as collective fall prevention. INDG401's MEWP example says "such as scissor lifts" and does not name booms.

| Author's point | Finding | Relation |
|---|---|---|
| O&G dislikes MEWPs, prefers fixed scaffold | Load (1), EN 280-1 explosive-atmosphere exclusion (5), entrapment (6), bearing (3), wind (4). No operator, EI or IOGP source states the preference | **Supports, indirectly.** The preference is the author's practice |
| Scaffold as the first choice | Neither WAHR nor INDG401 ranks scaffold above a MEWP. Permanent access ranks above both | **Contrasts in part,** as a legal ranking only. The preference rests on practical limits. Design for maintenance first asks: is a permanent platform justified? |
| Exception: very frequent work | OSHA: aerial lifts "replaced ladders and scaffolding on many job sites due to their mobility and flexibility" [V] | **Weak support.** General construction, not specific to frequency |
| Exception: no weight carried | 227–250 kg for two people plus tools; "not a crane" | **Supports** |
| Where MEWPs fit | Short, frequent, person-only tasks; clear boom path; rated standing; unzoned area or Ex unit; fair weather [B, synthesis] | **Consistent** with the air cooler belt-check example |

Scaffold [B]: allows loading bays, equipment parts and long work fronts; costs erection time, its own inspections (WAHR reg 12 [V]), route obstruction and a repeat cost for recurring tasks.

### Questions for the author

1. **Offshore:** is fixed access the default offshore, with MEWPs only where deck rating, space and motion are documented? Have you seen MEWPs used offshore, and on what kinds of installation?
2. **Hot-work permit route:** in Zone 2 (or Zone 1), is a non-Ex MEWP ever allowed under a hot-work or gas-free permit with continuous gas testing? Or is an Ex-protected unit always required?
3. What frequency counts as "very frequent" for you (weekly, monthly, each shift)?
   - **Answered (author, 2026-12-07):** "very frequent are those that happen more frequently than 1 year: scaffolding should not be erected more often than every year in the same place. if a location needs more frequent access then it's either design that should resolve the reach, or as last resort movable scaffolding tower". So: access needed more often than once a year at the same place means no repeated scaffold. First choice: the design resolves the reach (permanent access). Last resort: a mobile scaffold tower. [Open for the author: where a boom MEWP (cherry picker) sits in this order.]
   - **Author, 2026-12-07:** "design for maintenance should resolve reach for frequent activities (filtering element removal!!)". So design for maintenance must provide the reach for frequent activities; filter element removal is his named example.
   - **Author, 2026-12-07:** "if design can't design it, or we're too late (in 90%) to discover, then we use such measures that are less safe than a fix platform." So mobile measures (tower, cherry picker) are fallbacks, used only when the design cannot provide the reach or the need is found too late (at the 90% model review). Both are less safe than a fixed platform. This answers the open point on the MEWP's place: it is a fallback, below a fixed platform.
4. `[ASK: anecdote]` A plant case where a boom MEWP was accepted or refused, and why.

### Not found

- An operator, EI or IOGP statement preferring scaffold to MEWPs.
- IPAF, HSE or EI guidance on MEWPs in Zone 1/2. A certified Zone 1 (2G) boom MEWP from a manufacturer.
- Offshore MEWP guidance (deck loads, motion limits).
- Manufacturer wind ratings and point loads for named booms; ISO 16368 and ANSI A92.20/.24 pages.
- Scaffold load classes and loading bay guidance. The full PASMA Code of Practice.

### Open checks

1. `[CHECK]` EN 280-1:2022 clause text: 12.5 m/s as the normative design value (only the Annex B heading was seen); person mass and tools allowance; group/type classification.
2. `[CHECK]` ISO 16368 and ISO 18893 editions; ANSI/SAIA A92.20/.22/.24 editions; EN 131-7 edition.
3. `[CHECK]` CIPSG 2022 revision: exact title, group name and date (only [S] so far).
4. `[CHECK]` Restricted and unrestricted envelopes on a real boom range chart; operating slope limit.
5. `[CHECK]` Zone 1 MEWP conversion claim (seen only in search results).
6. `[CHECK]` IPAF wind-at-height statement (50% at 20 m), snippet only.
7. `[CHECK]` PASMA 7.6 m/s figure against the current Code of Practice.

## Manual handling limit: source (pointer, 2026-12-07)

The author decided that ISO 11228-1:2021 is the basis of the "below 25 kg" manual handling limit (W1; "20–25 kg" retired, 2026-12-07); the other sources are mentioned only. For the settled note, see Ch. 2 research, "Manual handling limits: which sources give a figure". The ladder and blind limits in this chapter rest on the same source.

## Author's practice: firm study documents (settled 2026-12-07)

Source: the author's practice documents (APD), project deliverables written by him and his colleagues at his firm. They are "not perfect" (author, 2026-12-07). They went through A+B → C → D extraction; the scratch copies are not tracked. Client, firm, site and project names and codes are removed. **Every number is a project value; the author must confirm it before it becomes his rule.** The manual handling threshold is W1 below 25 kg (author: "it's an old tree, threshold was still higher. 25Kg is the correct").
Locator keys: DT decision tree annex; REV review annex; LAY layout annex; CP change proposal; OBS observations report; MR maintainability report; MHS-PDF handling study r2; MHS-R0 handling study r0; MHS-AD handling study r2 (author's draft). Item IDs are the settled unit IDs.

### U1: decision tree, review and layout annexes, observations report, change proposal: Findings and lessons

- [U1-057] (ch: 1,5,8) (loc: REV M02.2, M16, M17, M18, M28) Built-in lifting that does not work: monorail blocked by pipes; monorail not centred over the two pumps it serves and no fixing points against swinging; hoist does not reach a laydown zone outside the containment; motor and pump designed to be lifted but piping above prevents it; hoist does not cover the fan. — use: Ch. 1 / Ch. 5 lesson "a monorail on the drawing is not a handling solution": check the hook path end to end, item to laydown. — review: A+B
- [U1-064] (ch: 1,5) (loc: DT p. 2, 4; REV V01; CP p. 21) Safe vs unsafe hoisting point as a graded distinction: unsafe (bracing in the way, pull at an angle) is penalised but not failed; no hoisting at all leads to dismantling or F. (The maintainability report, outside this unit, adds "double hoisting" to unsafe.) — use: Ch. 5 definition of acceptable hoisting points; Ch. 6 grading. — review: A+B, corrected by D (MR wording flagged as outside unit)
- [U1-068] (ch: 3,5,7) (loc: OBS p. 1, §1.1) Lifting tools overused where safer ground transport was viable (a construction habit); ad-hoc devices, notably scaffolding used as makeshift lifting rigs. — use: Ch. 3 prefer ground transport; Ch. 5 "scaffold is not a lifting structure"; Ch. 7 shutdown supervision. — review: A+B
- [U1-069] (ch: 5,7) (loc: OBS p. 2, §1.4) Monorails throughout the plant unused during the shutdown: no hoists installed, no wear marks; lifting and hoist attachment points not marked anywhere, although by standard practice they are marked during maintenance planning and at the latest by the first maintenance execution. — use: Ch. 7 handover/operations: mark and register lifting points, fit hoists, put them in task lists; Ch. 1 a designed aid nobody knows about is wasted. — review: A+B

### U1: decision tree, review and layout annexes, observations report, change proposal: Item-type practice

- [U1-043] (ch: 5,8) (loc: CP p. 2-5) Condenser cover, east side: beam anchored to the slab above and passing below the pipes gives a lifting point over each lug; temporary hoist fitted for the job. Design considerations: anchors are loaded axially and must follow strict installation standards; headroom stack per U1-023. — use: Ch. 5 worked example of a retrofit lifting beam. — review: A+B
- [U1-044] (ch: 5,8) (loc: CP p. 6-9) Condenser cover, west side: lugs behind a pipe, no crane reach in safe conditions; for major maintenance the bundle extractor also handles the covers; for minor maintenance there is no economical, fast method, and damage on the adjacent pipe shows improvised handling; lowering obstructed by pipes below. Proposal: monorail under the slab to move each cover sideways clear of the exchanger, then lower to grade, one cover at a time. — use: Ch. 8 / Ch. 5: major and minor maintenance each need their own handling solution. — review: A+B
- [U1-045] (ch: 5,8) (loc: REV M27) Exchanger covers on a platform: cover removal not designed, no way to bring a mobile davit onto the platform, covers removed by hand "despite it weighs more than 25 kg". Project value. — use: Ch. 8 / Ch. 5 check: if a mobile davit is the intended aid, the platform needs a route for it. — review: A+B
- [U1-050] (ch: 5,7,8) (loc: CP p. 13-17; REV M11) Cooling-tower screen hoists: beam monorail with several hoists; beam coating failed, rust dripping onto the grating and the galvanised railing below; hoists, lifting and hand chains corroded beyond use; screens therefore lifted by crane, which does not ensure a parallel upward pull. Proposal: remove beams and inspect or replace; recoat per U1-025; stainless hoists (vendor example REMA RIH 500); if the beam is expected to rust, wash it often so rust does not contaminate stainless chains. — use: Ch. 5 material selection for built-in hoists in wet service; Ch. 7 inspection of lifting devices in the maintenance plan. — review: A+B, corrected by D (A's "screen guides" inference removed)
- [U1-052] (ch: 5,8) (loc: REV V01, V03, V04, V10) Valves: no safe hoisting point because of brace positions (unsafe hoisting possible); no hoisting point and a pipe blocking reach and carry-out; cable trays and their columns block reach, no hoisting point above; valve fitted below a pipeline cannot be lifted. — use: Ch. 8 valve checklist: hoisting point above, carry-out path, nothing directly above the valve. — review: A+B

### U1: decision tree, review and layout annexes, observations report, change proposal: Methods and logic

- [U1-007] (ch: 2,3,5,8) (loc: DT p. 2, R3-R5) OTG first steps: designed for lifting? → built-in monorail or davit; if not designed for lifting → mobile davit / forklift / pallet truck access. Not accessible for mobile aids → marker 1 → is removal of the obstruction designed? This routing is logical (no access because something is in the way), not reversed. — use: Ch. 5 order of preference among aids; Ch. 3 ground-transport access check. — review: A+B, corrected by D (B-087 "reversed" rejected)
- [U1-012] (ch: 4,5,8) (loc: DT p. 2, R20-R26) LxC stage 1 (free the item) ladder: built-in lifting > structure usable for safe hoisting > structure usable for unsafe hoisting (marker 10) > dismantling of structure (marker 13; impossible → F; not designed → 14; not bolted → 15; needs crane → 16). — use: Ch. 5 hoisting hierarchy as a checklist ladder; Ch. 8 elevated pumps and motors. — review: A+B
- [U1-015] (ch: 5,8) (loc: DT p. 4, X1-X9b) Exchanger cover removal: elevated USKY → cover removal designed by crane? (yes but not feasible by crane → F); otherwise covers over 50 kg? Light covers → manual removal if accessible; heavy (or inaccessible light) covers → hinged / built-in davit > mobile davit or forklift > hoist on safe point > unsafe hoisting (marker 1) > F. Project value; author to confirm before use as his rule. — use: Ch. 8 exchanger "covers first, then bundle"; Ch. 5 cover-handling hierarchy. — review: A+B
- [U1-016] (ch: 5,8) (loc: DT p. 4, X10-X14) Exchanger bundle: not removable → EVALUATE; no extractor needed → under 50 kg → EVALUATE, else dedicated hoist (none → marker 2); extractor needed → use possible? (no → F) → use safe? (no → marker 3) → CRANE. Project values; author to confirm before use as his rule. — use: Ch. 5 / Ch. 8 bundle extractor checks: space and pull length, then safety, then the crane. — review: A+B
- [U1-018] (ch: 1,5) (loc: DT p. 2-5) Preference ladder implied across the trees: manual (light) > designed / built-in lifting > mobile aid (davit, forklift, pallet truck) > crane under sky > structure as safe hoisting point > unsafe hoisting point > dismantling a bolted obstruction > dismantling a welded one > F. The ladder is D's and A's synthesis; the trees do not rank crane against mobile aids explicitly. — use: Ch. 1 / Ch. 5 "ladder of handling solutions" for design reviews. — review: A only, confirmed (with caveat added by D)
- [U1-023] (ch: 4,5) (loc: CP p. 4) Headroom stack check before choosing a hoist: available gap between pipes and cover measured in the 3D model (inset shows 0.653 m); stack = 200 mm beam + 50 mm clearance to pipe + 310 mm hoist minimum length (vendor example REMA C21, 1000 kg) = 560 mm; stated tolerance "a mere 100 mm" (true arithmetic 93 mm; sling and cover height not in the stack). Project values; author to confirm before use as his rule. — use: Ch. 5 worked stack-up example and figure; Ch. 6 "measure the real gap in the model before proposing a device". — review: A+B (A-034, A-089, B-025, B-074 merged)
- [U1-024] (ch: 5,8) (loc: REV V05) Same stack logic for valves under a designed monorail: available 1674 mm does not fit hoist + chain + trolley + valve; one valve has no monorail above it. Project value. — use: Ch. 5 trap "monorail drawn, stack height not checked". — review: A+B
- [U1-025] (ch: 5,7) (loc: CP p. 14-17) Coating and material for lifting beams in wet service: water-mist exposure → corrosivity category C5, at least C4, "according to ISO12944" (no part number given; categories are in ISO 12944-2 [CHECK]); options: zinc coating, a C5 coating system, or intrinsically resistant material (aluminium / stainless steel); if neither zinc nor resistant, add frequent coating inspection to the maintenance plan. — use: Ch. 5 durability of built-in lifting devices; Ch. 7 maintenance-plan task; cite ISO 12944-2. — review: A+B, corrected by D (source says "zinc coating"; ISO part not given)

### U1: decision tree, review and layout annexes, observations report, change proposal: Terms

- [U1-080] (ch: 5) (loc: DT p. 2, 4; CP p. 3, 22) Aids named: monorail, davit, mobile davit, hinged cover, built-in davit, forklift, transpallet (= pallet truck), dedicated hoist, bundle extractor, temporary hoist on a beam, boom truck crane. — use: Ch. 5 device list cross-check. — review: A+B

### U2: maintainability report (site survey of a built plant): Findings and lessons

- [U2-074] (ch: 1,5,7) (loc: MR p. 48) Mark hoisting points: the marking tells crews the point is structurally safe and shows the design intent. Proposed best practice: weld rated lifting eyes at these points, paint them yellow and mark the maximum load. Some monorails (intent clear from their end stops) were not painted yellow. — use: Ch. 5 rule and checklist; Ch. 7 handover / as-built item; 90 % review line. — review: A+B
- [U2-077] (ch: 1,5,6) (loc: MR p. 15, 23, 27, 28, 32) Built-in lifting defects: no hook point above the lugs; monorail too short (no laydown outside a containment); beam ends short of a lug; one monorail serving two items at an angle; no secondary point for a swing-control hoist; hoists rusted beyond use. — use: Ch. 5 built-in lifting checklist: covers every lug, reaches a laydown zone clear of obstacles, one per item, vertical lift, secondary point, maintained. — review: A+B (merged by D)
- [U2-078] (ch: 5,7) (loc: MR p. 23) Built-in lifting left unmaintained is as bad as none. — use: Ch. 7 life cycle: inspection regime for built-in lifting aids. — review: A+B

### U2: maintainability report (site survey of a built plant): Gaps or weaknesses noticed

- [U2-101] (ch: 5,6,8) (loc: MR p. 31 vs DT p. 2–3) Manual-handling threshold differs between documents: the report's exchanger-cover TM uses 25 kg for "built-in solution or hoist point"; the DT's first gate sends items of 50 kg or less to MANUAL HANDLING. Both project values; author to confirm before use as his rule. — use: the book must give one threshold (or tie it to a cited manual-handling limit). — review: added by D
- [U2-110] (ch: 2,5,6) (loc: MR p. 9 vs p. 16, 21, 43, 44, 47) The declared fleet (forklift, transpallet, mobile davit, articulated crane) omits devices the findings rely on: forklift-mounted jib, trolley, man basket, cherry picker, larger cranes. — use: Ch. 2 / Ch. 5: the declared fleet must list every aid the scoring assumes. — review: added by D

### U2: maintainability report (site survey of a built plant): Item-type practice

- [U2-039] (ch: 5,8) (loc: MR p. 16) Turbine lube oil skid: cable trays and electric tracing block access; fallback is a forklift-mounted jib entering above the trays; vertical piping prevents lifting the pump from above, so on one unit the motor must come off first. Redundancy kept. Grade B. — use: Ch. 8 example of falling back one rung; Ch. 5 forklift jib as an aid. — review: B only, confirmed
- [U2-042] (ch: 1,5,8) (loc: MR p. 12–13) Vertical pumps, redundant pair under a structure, each with a dedicated monorail; designed removal direction "judging from hoist position" (not documented). TM: motor then pump lifted in the designed direction without disturbing the spare. Found: outgoing piping blocks lifting in the designed direction. Pump A: removable the other way after dismantling some isolable piping, without disturbing pump B; grade B. Pump B: the motor lifts as designed, but the pump cannot; the piping on the other side cannot be dismantled without dismantling pump A's piping or risking the piping and surroundings; the monorail's end laydown zone lies between the pumps and pump A's pipes, so removal breaks redundancy; grade F. — use: strong worked example for the Ch. 1 redundancy rule and the Ch. 5 laydown-zone check. — review: A+B (grades and laydown detail from B, confirmed by D)
- [U2-043] (ch: 5,8) (loc: MR p. 14) Finned-tube coil air heater (exchanger): TM = dismantle flanged piping above coil level, extract the coils with dedicated monorails fixed to the pipe-support structure, laydown under the structure, carry away with an articulated mobile crane. Found: coil removal not designed, no lifting method, piping not dismantlable above coil level, supporting structures too close; only way is to lift the whole exchanger off its base and pull the coils by crane. Grade F. — use: Ch. 8 coil-bundle / air-cooler sheet (checklist: flange break above coil level, extraction path, monorail, laydown); Ch. 1 "design the extraction path". — review: A+B
- [U2-044] (ch: 5,8) (loc: MR p. 15) Steam turbine generator package condensers: TM = scaffold from both ends, unbolt the covers and lower them to the ground using built-in lugs and a dedicated monorail or hoist on a dedicated hoisting point. Found: no hoisting points or monorails; no hook can be placed vertically above the lugs; the only available methods put the piping (or at least its insulation) at risk. Grade B. — use: Ch. 8 exchanger cover handling; Ch. 5: a lug without a hook point above it is useless. — review: A+B
- [U2-045] (ch: 1,5,8) (loc: MR p. 31) Heat exchanger covers: TM = covers above 25 kg shall have a built-in solution or a hoist point for removal for cleaning (project value; author to confirm before use as his rule; compare the DT's 50 kg manual-handling gate, U2-101). Found: removal only by building a temporary lifting cage, or by two people holding the cover ("Unsafe"); site crews were rigging from scaffolding. Remark: "Undefined maintainability result[s] in unsafe ideas." Grade C. — use: Ch. 8 exchanger channel-cover rule; Ch. 5 hoist points and manual handling; the remark is a lesson for Ch. 1 "Why bother" (U2-073). — review: A+B
- [U2-047] (ch: 5,8) (loc: MR p. 18) Boiler burners (four per boiler, two platform levels): TM = monorail above each burner for straight extraction, overhanging the platform edge to lower to grade, clear path. Found: no lifting solution; many pipes between burners and open space; inspection requires removing all piping and hoisting is still angled; on level 2 the shed must be dismantled, on level 1 structures must be cut; there is no under-sky position on the platform, so the lifting of the level-1 burners is unresolved. Grade F+. — use: Ch. 8 burner sheet; Ch. 5 rule: the monorail must overhang the platform edge to a drop zone. — review: A+B (level detail corrected by D from B)
- [U2-051] (ch: 5,7,8) (loc: MR p. 23) Cooling tower screens: must be pulled exactly parallel to their rails, upwards; TM = built-in monorail with hoists giving the correct direction. Found: hoists rusted beyond use. Grade F+. — use: Ch. 7: built-in lifting needs its own inspection and upkeep; Ch. 5. — review: A+B
- [U2-054] (ch: 5,8) (loc: MR p. 27) Redundant feed pumps elevated in a containment tank (LxC): TM = a monorail with a laydown zone outside the containment, then transfer to a USKY point. Found: a single monorail between the two pumps gives an unsafe hoisting angle; no designed or available points for a secondary hoist to limit swing. Grade B. — use: Ch. 5: one monorail per item, plus a secondary point for swing control. — review: A+B
- [U2-055] (ch: 5,8) (loc: MR p. 28) Similar recycle pumps in a containment: built-in monorail too short, no laydown zone outside the containment; workaround: dismantle an indicator pole and pull the raised pump out by hand. Grade B. — use: Ch. 5 monorail length / laydown checklist item. — review: A+B
- [U2-058] (ch: 5,8) (loc: MR p. 32) Elevated dedusting fan on a base (LxC): TM = dedicated hoist, then carry to a USKY point. Found: the hoist beam reaches the motor but ends before the fan's lug, so the fan hoist is angled. Grade B. — use: Ch. 5 monorail coverage check against every lifting lug. — review: A+B
- [U2-060] (ch: 3,5,8) (loc: MR p. 34) Bagging machines on an elevated platform: parts and spares must reach the platform easily; found only stair access and no built-in lifting device. Grade B. — use: Ch. 3 vertical material route to platforms (man access is not material access); Ch. 5 built-in hoist. Bulk-solids item, use generalised (U2-112). — review: A+B
- [U2-063] (ch: 5,8) (loc: MR p. 38–42) Control valve TM pattern: valve and actuator either lifted from below with a transpallet at the railing (platform level), or safely hoisted down to a transport device; the device carries it OTG or USKY, or to the lifting device that takes it OTG. — use: Ch. 8 valve handling statement. — review: A+B
- [U2-065] (ch: 5,8) (loc: MR p. 42) Positive case listed as a finding: three on-off valves each with a well-placed dedicated monorail, plus a platform monorail that lowers valves and actuators to grade through removable grating. Graded B without a stated deviation (U2-104). — use: Ch. 5 positive worked example (grating hatch + monorail chain), after the author confirms why it was graded B. — review: A+B
- [U2-066] (ch: 5,6,8) (loc: MR p. 43) Small control valves, USKY in principle, unreachable by any safe means for disassembly: neither a man basket nor a cherry picker can reach. Unmaintainable. Grade F+. — use: Ch. 6: check access for disassembly, not only for lifting; Ch. 5 MEWP / man-basket reach limits. — review: A+B
- [U2-067] (ch: 5,8) (loc: MR p. 44) Valves with a dedicated hoist on the level above, through removable grating, onto a transpallet that takes them under sky: a cable tray blocks the upward lift; workaround: lower to the level below onto a trolley and move to an open-sky position. Grade B. — use: Ch. 5 chain of devices (hoist, grating opening, trolley, crane). — review: A+B
- [U2-070] (ch: 3,4,5) (loc: MR p. 37) Platform area with a single crane-reachable point, unmarked, whose railing must be removed first: maintainability judged good but debatable because the markings are missing. — use: Ch. 3 / Ch. 4: mark crane access points and removable railing sections as design items. — review: A+B

### U2: maintainability report (site survey of a built plant): Methods and logic

- [U2-012] (ch: 1,4,5,6) (loc: MR p. 5, §1.4.2) Consequence has two components: safety and lifting risk. — use: structure of the risk factor in the Ch. 6 scoring sheet. — review: A+B (locator corrected to p. 5 by D; A had p. 6)
- [U2-013] (ch: 1,2,4,5) (loc: MR p. 5, §1.4.2) Lifting-risk list for items On The Ground [OTG], in the report's order: (1) built-in lifting: low; (2) forklift / transpallet: low to moderate; (3) safe single hoisting on the permanent structure: low to moderate; (4) safe single hoisting on a temporary structure: low to moderate; (5) unsafe or double hoisting, or hoisting at an angle, on the structure: moderate to high; (6) the same on a temporary structure: moderate to high; (7) crane in sight of the operator: moderate; (8) crane in sight with a beam under the structure: moderate; (9) crane out of sight: high. The risk labels do not rise steadily with the order (see U2-111). — use: method-preference table for Ch. 2 (choice of method in the lifting matrix), Ch. 4 (crane in / out of sight) and Ch. 5 (devices); the book should give one explicit ranking. — review: A+B (corrected by D: A called it "lowest to highest"; the source gives a numbered list whose risk labels are not monotonic)
- [U2-014] (ch: 1,2,4,5) (loc: MR p. 6, §1.4.2) Lifting-risk list for items Under Sky [USKY]: (1) built-in lifting: low; (2) hoisting to the ground: low to moderate; (3) crane in sight: moderate; (4) crane in sight with a beam under the structure: moderate; (5) crane out of sight: high. — use: second column of the same table; supports the rule "lift in sight of the crane operator" (Ch. 4). — review: A+B
- [U2-015] (ch: 1,3,5) (loc: MR p. 6, §1.4.2) Lifting-risk list for Elevated Enclosed items [LxC]: (1) built-in lifting, then to a USKY point: low to moderate; (2) safe single hoisting on the structure, then USKY: low to moderate; (3) unsafe double hoisting or hoisting at an angle, then USKY: moderate to high. An LxC item always has a two-stage route: a local lift out of the enclosure, then a move to a USKY point for the crane. — use: Ch. 3 two-stage route (local lift, then transfer to a crane point); Ch. 5 monorail / hoist requirement for elevated enclosed items. — review: A+B
- [U2-024] (ch: 2,3,5) (loc: MR p. 9, §1.6) Assumption 2: the handling fleet is declared before scoring: 2.5 t forklift, 2.5 t transpallet (pallet truck), 2.5 t mobile davit, 5 t articulated mobile crane. Capacities are project values; author to confirm before use as his rule. — use: method step "state the assumed device fleet before you score" (Ch. 2, Ch. 3); Ch. 5 list of standard aids. See U2-110 (fleet incomplete). — review: A+B
- [U2-026] (ch: 1,5,6) (loc: MR p. 16) Explicit fallback method: when the designed or ideal method is blocked, take "the next less risky lifting tool" (here a forklift-mounted jib reaching over cable trays). — use: Ch. 6 / Ch. 5 method: step down the lifting-risk list one rung at a time; the grade loss shows the cost of each rung. — review: B only, confirmed (generalised by D from B's item)

### U2: maintainability report (site survey of a built plant): Terms

- [U2-087] (ch: 1,2,3,5) (loc: MR p. 6, 27, 32) LxC = Elevated Enclosed: an elevated item (on a structure, a base or in a containment) not reachable by crane or ground device; needs a local lift, then transfer to a USKY point. The letters are not expanded beyond "Elevated Enclosed". — use: glossary; ask the author what "LxC" stands for. — review: A+B
- [U2-095] (ch: 5) (loc: MR p. 9) Site nicknames for the handling fleet: "mule" (forklift), "frog" (transpallet), "giraffe" (mobile davit), "hydra" (articulated mobile crane). Project slang. — use: optional colour in Ch. 5 only if the author wants it. — review: A+B

### U3: mechanical handling study r2: Deliverable structure

- [U3-042] (ch: 4, 5, 9) (loc: MHS-PDF pp. 91–92) "List of lifting tools" annex with three tables. (a) Lifting means: type, nominal capacity "at least", items served (forklift 3.5; cranes 60/150/230/450/700 t). (b) Slings: quantity, capacity, length, material, usage. (c) Special equipment with required characteristics: spreader beam 60 t, protective sleeves 40 mm × 1500 mm, H-spreader 100 t, 4 swivel rings at 40 t, motorised winch 50 t horizontal, spreader 3.5 t, jib cranes 3 t at 1.5 m and 1.1 t at 2 m (project values). — use: table template for a consolidated mobilisation list (Ch. 5, Ch. 7); a natural software output, aggregating per-item device needs (Ch. 9). — review: A+B (values from B, checked)

### U3: mechanical handling study r2: Findings and lessons

- [U3-060] (ch: 1, 5, 6) (loc: MHS-PDF pp. 25, 32, 48–49, 52, 56, 60–61, 65, 82) Scaffolding is needed for almost every item (2.5, 3, 3.5, 4.5 and 6 m; project values) just to reach flanges, supports and breathers before the lift. It is built again for reinstatement. — use: Ch. 5 scaffolding scope per item; Ch. 1 / Ch. 6 finding: scaffold needed for every routine removal points to a missing platform or a badly placed flange. — review: A+B
- [U3-064] (ch: 1, 5) (loc: MHS-PDF pp. 84–85) Built-in lifting (monorails) proposed for frequent small tasks (bearing covers, trip valve actuator, coupling spacer, turning gear) to avoid roof removal and large-crane mobilisation. The source says nothing about cost or timing. Reading it as a "late retrofit" that would have been cheaper in design is an inference for the author to confirm. — use: Ch. 1 rule example: design the handling of frequent tasks into the plant. — review: corrected by D
- [U3-071] (ch: 5, 7) (loc: MHS-PDF pp. 22, 28–29, 40, 46, 56, 91–92) Special lifting gear comes up per item: spreader beams, H-spreader, swivel hooks, protective sleeves, turnbuckle, vertical guides, bundle extractor, winch, rotor container. The annex collects it so it can be ordered or checked before the shutdown. — use: Ch. 5 / Ch. 7 lesson: list special gear early and check whether the OEM supplies it. — review: B only, confirmed

### U3: mechanical handling study r2: Gaps or weaknesses noticed

- [U3-080] (ch: 4, 5) (loc: MHS-PDF pp. 27–28, 31) Inconsistent headroom wording: casing hook "at least 3.89 m" above the split plane, rotor "maximum hook height is at 3.89 m". The gearbox "sling angle… maximum 15°" has no reference axis (from vertical or horizontal?), and four 15 t slings for 24.3 t come with no angle-factor calculation. — use: Ch. 5: state the angle convention and show the sling-load check. — review: corrected by D (rotor wording added; B's gearbox point kept)
- [U3-087] (ch: 5, 9) (loc: MHS-PDF pp. 22, 39–40, 46, 91–92) Item sections and the annex do not match. The H-spreader (100 t) and swivel rings (4 × 40 t) have capacities only in the annex. The protective sleeves are "40 mm and 50 mm diameter" in the turbine section but "thickness 40 mm" in the annex. The balancing sling (5 t, 18 m) and the vacuum-group spreader (6 t, 6 m) do not show in the annex as extracted. One sling row carries chapter numbers in the item name. The tables are partly garbled in extraction. — use: Ch. 5 consistency check between item sections and the summary; Ch. 9 automatic aggregation. — review: corrected by D (A-082 extended)

### U3: mechanical handling study r2: Item-type practice

- [U3-053] (ch: 8, 5, 6) (loc: MHS-PDF pp. 54–57) Surface condenser tube bundle (shell stays). Build a 6 m scaffold at the front; drain; lift a bundle extractor into place and bolt it to the condenser; pull the bundle with a motorised winch fixed at the extractor end; unbolt and lift the extractor away; lift the bundle clear of the platform onto a truck. Reinsertion is the reverse, with the winch at the opposite end. The 50 t horizontal winch capacity (project value) appears only in the annex (p. 92). — use: Ch. 8 exchanger/condenser entry; Ch. 5 extractor and winch; Ch. 6 review of pulling space, extractor attachment and crane access to the pulled bundle. — review: A+B

### U3: mechanical handling study r2: Methods and logic

- [U3-011] (ch: 5) (loc: MHS-PDF p. 8) Sling material rule: nylon slings with hooks where a single sling needs up to 15 t capacity; steel wire rope with hooks above 15 t. Project value; author to confirm before use as his rule. — use: Ch. 5 accessory selection line, marked [CHECK] against standards. — review: A+B
- [U3-012] (ch: 5, 3) (loc: MHS-PDF pp. 8, 66, 71, 92) Forklift with jib crane, used where a mobile crane cannot reach (under platforms, inside the console). Its capacity is set by the distance from the mast ("tower") and the item weight plus the jib's own weight. Examples: jib 3 t at 1.5 m on a 3.5 t forklift for a 2.52 t pump-motor block; jib 1.1 t at 2 m for the console items. Project values; author to confirm before use as his rule. — use: Ch. 5 "other aids" entry with its sizing logic (capacity at a stated outreach); Ch. 3 wheeled-equipment routes. — review: corrected by D (A lacked the 1.1 t / 2 m rating)
- [U3-015] (ch: 4, 5) (loc: MHS-PDF p. 10) Crane set-up checklist: check the ground for buried cables and pipes; mark the operating area; extend outriggers fully, at least 1 m from manholes and trenches (project value; author to confirm before use as his rule); set up operator–rigger communication; do not overload (the source says "always lift to SWL", see U3-091); no lifting in high wind or rain; barricade the slew radius; one signaller only. — use: Ch. 4 "On site" checklist; cite the standards for the generic parts. — review: A+B
- [U3-016] (ch: 5) (loc: MHS-PDF p. 10) Rigging rules. Do a trial lift a few centimetres off the ground to check slinging, balance and stability. Hitch types named: vertical, choker, basket, and "sling hitch" (multi-sling). Rigging only by certified riggers, who wear a distinctive jacket. Use only the lifting points indicated and provided for the equipment. Gear must be certified and inspected; discard damaged or expired gear. Nylon and polyester slings must be free of grease. — use: Ch. 5 brief reference only; cite rigging standards for the definitions. — review: A+B
- [U3-017] (ch: 4, 5, 7) (loc: MHS-PDF pp. 10–11) Tensioning and floating. Before lift-off, do a tension test for a stable, horizontal weight distribution: a load lifted at an angle overloads the shorter slings. Before lifting above head height, let the load float 50–90 cm off its position to confirm stability (project value; author to confirm before use as his rule). — use: lift-sequence step in Ch. 7 task lists and Ch. 4 "On site". — review: A+B
- [U3-018] (ch: 5) (loc: MHS-PDF p. 11) Tag lines. Guide the load with a pull rope and limit the "angle of the harness" to 30° or as in the service manual. Use one tag line for 1- or 2-sling loads and two for 4-sling loads (project values; author to confirm before use as his rule). The tag line definition is quoted from OSHA §1926.1401. — use: Ch. 5 rule of thumb; cite the regulation directly. — review: A only, confirmed (OSHA citation)
- [U3-019] (ch: 5, 4) (loc: MHS-PDF p. 11) Sling-length change control. If the sling lengths in the study are changed, recheck the sling forces with the sling-tension chart (Figure 3-1 in the body, listed as Figure 4-1 in the list of figures). — use: method note: the study fixes sling lengths and hook heights, so any field change re-opens the rigging check. — review: A+B
- [U3-020] (ch: 5, 8) (loc: MHS-PDF p. 28) Rotor lift. Put protective sleeves on the ropes and hook round the rings in a basket hitch at both ends. Tie the gearbox side to the spreader beam with steel rope and the outer side with an adjustable turnbuckle. Tension with the crane, then adjust the turnbuckle until the beam is level within ±2° (project value; author to confirm before use as his rule). Lift strictly vertically so the rotor does not hit the lower casing, with bolted vertical guides if in doubt. Land on supports whose contact areas are protected and greased. — use: Ch. 8 rotor-removal example; Ch. 5 use of spreader, turnbuckle and guides. — review: corrected by D (merged A "outer side" and B "around the rings")
- [U3-021] (ch: 5) (loc: MHS-PDF p. 22) A balancing sling (nylon, 18 m, 5 t) is listed for the turbine lift "to balance the weight… not to be used for lifting weight". It is listed together with two 40 t steel ropes of unequal length (22 m and 18 m minimum). Project values. — use: Ch. 5 sentence on stabilising versus load-bearing rigging; see U3-079 for the unexplained centre of gravity. — review: corrected by D (A's method item and B's data merged)
- [U3-026] (ch: 1, 5, 6) (loc: MHS-PDF p. 84) In-situ maintenance option: three overhead monorails are proposed. They let covers, bearings, the coupling spacer, a trip valve actuator, the turning gear and spools be handled without significant crane involvement and without removing the shed roof. They also speed up disassembly when a full removal with a large crane is needed. — use: Ch. 1 worked design-for-maintenance example (built-in aid in place of repeated roof removal and large-crane mobilisation); Ch. 6 model review item. — review: A+B
- [U3-027] (ch: 5) (loc: MHS-PDF p. 84) Monorail specification as written: three beams, each ~9.7 m long. Two are at ~16.9 m elevation rated 2.5 t, located by building grid lines. The third is at ~16.4 m rated 1 t, located "about 1 m to the north" (project values; author to confirm before use as his rule). — use: Ch. 5 template for specifying a monorail in a study (location by grid, length, elevation, SWL, items served). — review: A+B
- [U3-028] (ch: 5, 1) (loc: MHS-PDF p. 85) Monorail functions: **A**, take covers off within reach for lubrication or checks; **B**, place items on the railing for local maintenance or to speed up disassembly. Allocation: front bearing cover and trip valve actuator → M1; rear bearing cover, coupling cover and coupling spacer → M2; turning gear motor and assembly → M3; "spools and pipes" with no beam named. — use: Ch. 5 scoping method: one row per item, naming the built-in device and its function. — review: B only, confirmed
- [U3-029] (ch: 5) (loc: MHS-PDF p. 86) Monorail limits. Each beam works alone, never together or at the same time (each is rated on its own). They cannot set items on the ground, only on the railings or platform for storage or local work. — use: Ch. 5 "Traps": a built-in aid with a limited drop does not replace the route to grade, and its limits must be written into the study and the procedure. — review: A+B
- [U3-030] (ch: 7, 5) (loc: MHS-PDF p. 86) When the monorails are added, bolting, hooking, sequence and safety steps stay valid. Only "crane placements" are replaced by the monorails. — use: Ch. 7 revision logic: a design change updates the affected procedure steps, not the whole study. — review: A+B

### U3: mechanical handling study r2: Terms

- [U3-076] (ch: 1, 5) (loc: MHS-PDF p. 84) "In-situ maintenance": repairs and inspections at the equipment's location "without the extensive disassembly or relocation" of large-scale maintenance. Its main advantage is avoiding significant crane use, especially lifts that need the shed roof removed. The proposed monorails "further enhance" it. — use: term for Ch. 1 / Ch. 5. — review: corrected by D (A and B definitions merged)

### U4: mechanical handling study r0: Deliverable structure

- [U4-031] (ch: 5, 4, 9) (loc: MHS-R0 §8 List of lifting tools, TOC p. 88) Lifting-tools annex in three tables: (1) lifting means — type, minimum nominal capacity, items served (forklift 3.5 t; cranes 60 / 150 / 230 / 450 / 700 t); (2) slings — quantity, capacity, length, material, usage; (3) special equipment — item, characteristics (spreader beam 60 t; protective sleeves 40 mm × 1500 mm; H-spreader 100 t; four swivel rings 40 t; motorised winch 50 t horizontal; spreader 3.5 t; jibs 3 t at 1.5 m and 1.1 t at 2 m from the forklift mast). Project values; author to confirm before use as his rule. — use: Ch. 5 table template "lifting tools register" feeding procurement and the shutdown plan; Ch. 9 software output generated from item records (see U4-075 for the inconsistencies). — review: A+B

### U4: mechanical handling study r0: Gaps or weaknesses noticed

- [U4-070] (ch: 4, 5) (loc: MHS-R0 §5.2.4 vs §5.2.5) Hook height above the casing split plane: "at least 3.89 m" for the casing but "maximum hook height is at 3.89 m" for the rotor; contradictory, and the reason (roof, structure or OEM) is not given. — use: Ch. 4 trap: state hook height as a minimum clearance or a maximum limit, with its reason, consistently. — review: A+B
- [U4-075] (ch: 5, 9) (loc: MHS-R0 §5.2.2, §5.4.3, §5.5.2, §5.10.2 vs §8) Device lists in the body and the annex do not agree: protective sleeves "40 mm and 50 mm diameter" in the text vs "thickness 40 mm" in the annex; H-spreader capacity 100 t only in the annex; text says swivel sling hooks, annex says swivel rings; the "2 pcs 1 t 5 m nylon" slings are listed for turbine, gearbox, generator and vacuum group (text shows them for gland condenser and roof, and the roof is not listed); the turbine's 18 m, 5 t balancing sling and the vacuum group's 6 t, 6 m spreader are missing from the annex; usage cross-references to section numbers are wrong ("5.9", "6.9"). — use: Ch. 5 / Ch. 9 argument for one source of device lists, generated from the item records. — review: corrected by D (merges A and B; D added the missing balancing sling, vacuum spreader, swivel term and roof slings)
- [U4-076] (ch: 5) (loc: MHS-R0 §3, §5.3.2, §5.4.3, §5.8.2, §5.9.2) No leg-load calculation shown (number of effective legs, sling angle factor), although the slings are consistent with the 15 t rule (gearbox 24.3 t on four 15 t nylon; generator 79.8 t on four 40 t steel ropes). The forklift check does not show derating at jib outreach (2.52 t block + 3.5 t spreader + jib on a 3.5 t forklift), and the console jib margin is thin (1.01 t emergency motor on a 1.1 t jib at 2 m). Project values. — use: Ch. 5: show the leg-load and forklift-at-outreach checks; margins as a review point. — review: corrected by D (A raised the leg-load point; D added the forklift and jib margin points)
- [U4-079] (ch: 4, 5) (loc: MHS-R0 §1.2, §3.1, §3.2) Weather limits ("high wind and raining conditions", "severe weather") are not quantified. "Do not overload, always lift to SWL" is ambiguous (should be "within SWL"). The 30° tag-line harness angle has no source other than "or as indicated in the service manual". — use: Ch. 4 / Ch. 5: point to the crane manufacturer's wind limits and the lifting plan; avoid copying the wording; cite the governing standard. — review: A+B

### U4: mechanical handling study r0: Item-type practice

- [U4-045] (ch: 8, 5, 1) (loc: MHS-R0 §5.6 Condenser) Surface condenser (~110 t): the shell stays; only the tube bundle (estimated 45.6 t) is extracted: 6 m scaffold at the front; drain water and condensate; crane lifts the bundle extractor into place, bolted to the condenser; a motorised winch fixed to the end of the extractor pulls the bundle; extractor unbolted and lifted away; crane lifts the bundle clear of the platform to transport. Reinsertion: scaffolds both sides, extractor on, winch at the opposite end pulls the bundle in, close heads. — use: Ch. 8 exchanger entry (extractor + winch, crane takes the bundle afterwards); Ch. 5 bundle extractor as a device; Ch. 1 loopback: pull length and extractor space in front of the head. — review: A+B
- [U4-049] (ch: 8, 5) (loc: MHS-R0 §5.10.1–§5.10.3, §5.10.5) Shelter roof as a handled item: main frame beams of four lengths, each in an unremovable and a removable set; removable transverse and bracing beams; removable cover of aluminium panels on purlins; heaviest removable piece the 8 m beam, ~370 kg. Removal from an aerial platform: panel rivets out, panels stacked, stacks lifted on slings or with a sheet clamp; purlins unbolted with a pneumatic wrench; bracings, then beams, lifted away. Reassembly reverses it with sealing tape on panels. Project values; author to confirm before use as his rule. — use: Ch. 8 entry "buildings, shelters and enclosures as obstructions"; Ch. 5 aerial platform use. — review: A+B

### U4: mechanical handling study r0: Methods and logic

- [U4-009] (ch: 5) (loc: MHS-R0 §3 Tools and procedures) Sling material rule: nylon slings with hooks where the required capacity of a single sling is up to 15 t; steel rope with hooks above 15 t (project value; author to confirm before use as his rule). — use: Ch. 5 example of a project rigging-material rule (synthetic vs wire rope by single-leg capacity); flag as threshold to confirm. — review: corrected by D (B's "round/web" is not in the source; dropped)
- [U4-010] (ch: 5, 3) (loc: MHS-R0 §3; §5.8.2; §5.9.2; §8 table 3) Forklift with jib attachment as a lifting means "from above": capacity defined by distance of the load from the mast ("tower"), item weight and the jib's own weight. Worked values (project values; author to confirm before use as his rule): 3.5 t forklift; jib 3 t at 1.5 m from the mast for the 2.52 t pump/motor block, with a 3.5 t spreader; jib 1.1 t at 2 m outreach for console pumps and motors up to ~1 t. — use: Ch. 5 device entry (forklift + jib, capacity always stated at an outreach); Ch. 3 where a forklift path is the transport route. — review: A+B (A's values verified; B gave only the rule and the 2 m outreach)
- [U4-012] (ch: 5, 1) (loc: MHS-R0 §3.1 Rigging) Rigging rules: hitch types (vertical, choker, basket, multi-sling "sling hitch"); trial lift a few centimetres to check slinging, balance and stability before every lift; certified riggers wearing a distinctive jacket; "use only the specific lifting points indicated and foreseen"; certified, inspected gear only; damaged or expired tools and shackles not used; nylon and polyester slings free of grease. — use: Ch. 5 background, mostly covered by standards and rigging handbooks: cite them rather than restate; the designated-lifting-points line supports built-in lifting points in Ch. 1. — review: A+B
- [U4-013] (ch: 5) (loc: MHS-R0 §3.1 Tensioning and floating; Sling length) Tensioning test before lift-off to confirm a stable, horizontal weight distribution; "lifting load in angle overloads the shorter slings"; a sling-tension chart is given so that forces are re-checked if the sling lengths in the study are changed on site. — use: Ch. 5 point: sling lengths in the study are part of the calculation; a site change needs a re-check. — review: A+B
- [U4-014] (ch: 5) (loc: MHS-R0 §3.1 Tag lines) Tag lines: guide the load with a pull rope; harness angle limited to 30° or per service manual; OSHA 1926.1401 definition quoted; one tag line for one- or two-sling loads, two for four-sling loads (project values; author to confirm before use as his rule). — use: Ch. 5 rigging practice table; cite OSHA directly, not via the study. — review: A+B
- [U4-016] (ch: 4, 5) (loc: MHS-R0 §5.3.2) Sling angle as a lift parameter: tip height assumed with the sling angle "set up to maximum 15°" for the gearbox lift on four 10 m nylon slings (project value; author to confirm before use as his rule). — use: Ch. 4 input list: sling angle and sling length set the tip height. — review: A only, confirmed
- [U4-018] (ch: 5, 8) (loc: MHS-R0 §5.2.5 Rotor handling) Rotor lift method: protective sleeves on the ropes; basket hitch at both ends; one end to the spreader beam with steel rope, the other with an adjustable turnbuckle; tension with the crane, then equalise with the turnbuckle until the spreader stays horizontal within ±2° (project value; author to confirm before use as his rule); repeat until stable; lift strictly vertical, with bolted vertical guides "if in doubt"; set down on protected, greased supports. — use: Ch. 5 / Ch. 8 rotor-handling method and checklist. — review: A+B
- [U4-024] (ch: 5) (loc: MHS-R0 §5.10.3, §5.10.4, §5.10.5) Access aids chosen per task: aerial work platform for roof panels, purlins, acoustic panels and horizontal beams (operator tied off); sheet clamp on a sling for panel stacks; pneumatic wrench for purlin bolts; scaffold for enclosure bracings. — use: Ch. 5 examples of choosing MEWP vs scaffold per task. — review: A+B
- [U4-025] (ch: 5, 7, 1) (loc: MHS-R0 §5.3.3, §5.5.4, §5.6.3, §5.6.4, §5.7.4, §5.7.5) Scaffolding listed per task with height and purpose: 2.5 m for the gearbox breather pipe; two 3.5 m at vacuum group vent pipe supports; 6 m at the condenser front for the bundle extractor (6 m on both sides for reinsertion); 3 m next to the turbine for the gland condenser steam inlet; on gland condenser reassembly a further 3 m at the tie point and 4.5 m to remove a blind (removal shows scaffolds in a figure without heights). Project values; author to confirm before use as his rule. — use: Ch. 5 / Ch. 7 scaffolding as a quantified, costed handling resource (height, location, purpose); Ch. 1 lesson: elevated flanges and supports without permanent access create repeated scaffold jobs. — review: corrected by D (A attributed 3 m and 4.5 m to gland condenser removal; source has 4.5 m in reassembly only)
- [U4-027] (ch: 5, 7) (loc: MHS-R0 §5.2.2, §5.4.3, §5.5.2, §5.6.3, §8 table 3) Special lifting gear identified per item at study stage: spreader beams, H-spreader, swivel hooks, protective sleeves, turnbuckle, motorised winch, bundle extractor, forklift jibs. — use: Ch. 5 / Ch. 7: the study produces the special-gear list early enough to buy or rent before the shutdown (the early-procurement use is our reading, not stated in the study). — review: A only, confirmed

### U4: mechanical handling study r0: Terms

- [U4-065] (ch: 5, 7) (loc: MHS-R0 §3.1; §5.2.4, §5.4.5, §5.4.6, §5.5.4) "Apply the lifting procedure": back-reference from each item step to the generic §3.1 procedure (set-up, rigging, tensioning, tag lines). "Hooking scheme": the rigging arrangement figure. "Tensioning and floating": pre-tension and trial lift to check a level load (§3.1 heading). — use: Ch. 7 generic procedure referenced from item procedures; house terms to normalise ("rigging arrangement"). — review: A+B
- [U4-066] (ch: 4, 5) (loc: MHS-R0 whole document; §3.1, §3.2) USKY, OTG and LxC do not appear in this document. There is no abbreviations or definitions section; SWL, PTW and LOTO are used without a glossary, and LOTO is expanded wrongly as "Log Out Tag Out" (correct: Lock Out Tag Out). — use: glossary note; definitions of USKY / OTG / LxC must come from other units. — review: A+B

### U5: mechanical handling study r2, author's draft: Findings and lessons

- [U5-071] (ch: 1,5,8) (loc: MHS-AD §5.2.2, §5.3.1–5.3.3, §5.3.9–5.3.13, §5.3.20, §5.3.21, §5.3.27, §5.6.2) Built-in davits on manholes, lids, filter heads and top elbows recur as the preferred design: the manhole or cover opens in place with no crane. — use: Ch. 1 design-for-maintenance rule (built-in lifting); Ch. 5; Ch. 8 vessel checklist line. — review: A+B
- [U5-073] (ch: 3,5) (loc: MHS-AD §5.2.3, §5.3.8) The trolley must first be craned onto the platform. The source does not state a platform load or landing-area check; that check is the worker's inference. — use: Ch. 3 / Ch. 5 checklist item to add in the book: platform rated for trolley plus load, with a landing area for the trolley. — review: corrected by D (load check marked as inference, not source)
- [U5-080] (ch: 5,8) (loc: MHS-AD §5.2.4, §5.3.22, §5.3.24, §5.3.25, §5.4.3, §5.2.1 fans) Long, slender or delicate parts need shaped supports at set-down: shaped trolleys (pumps), shaped carriages (tube bundles), templates on trailers (reboiler bundles), cradles (fans), shaped wooden supports and spreader frames (long vertical pumps). — use: Ch. 5 handling-aids section; Ch. 8 checklist "what does it sit on once it is down?". — review: A+B

### U5: mechanical handling study r2, author's draft: Gaps or weaknesses noticed

- [U5-098] (ch: 1,2,5) (loc: MHS-AD §4 vs §3.1.1 and §5) Contradiction: §4 asks for permanent lifting appliances for every component over 25 kg including valves, while §3.1.1 sets a separate 2 1/2 in valve cut-off and §5 solves most removals with mobile cranes. — use: the book states the fixed / mobile / portable rule once. — review: A+B
- [U5-102] (ch: 5) (loc: MHS-AD §5.3.17, Figure 5-12) Sling geometry does not obviously match: a two-leg 1500 mm sling with 250 mm eye spacing gives about 85° to horizontal, not 75°; the "under 10%" extra force is true at either angle (about 0.4% at 85°, about 3.5% at 75°). — use: [CHECK] before reuse as a worked example. — review: corrected by D (A's reading kept; B's "derived 75°" dropped; geometry recomputed)
- [U5-103] (ch: 3,5) (loc: MHS-AD §4, §4.1) Editorial: the selection-considerations list has no lead-in sentence; §4.1 lists jacks under "lifting from above". — use: editorial; the book's versions must be complete. — review: A+B

### U5: mechanical handling study r2, author's draft: Item-type practice

- [U5-044] (ch: 8,3,5) (loc: MHS-AD §5.2.1, TOC p. 33) Feed gas compressor in a building (sheet says "turbocompressor"; the steps name a motor and a motor monorail; the reference list names a gas-turbine-driven compressor: driver to confirm): overhead crane for the whole building (1); dedicated monorails with their own laydown areas for coupling, compressor and motor (2, 3, 4); a three-level platform for people. Steps: lift spools and elbows with the overhead crane; take the coupling out with its monorail to its laydown area, then by transpallet / forklift to the lifting area; lift the compressor with its monorail; disconnect and lift the motor if needed with its monorail, then transpallet / forklift; at the lifting area a 20 t crane and a 3.5 t trolley take parts to the workshop. Compressor 14 t; C/3; 40 000 running hours. All values project values. — use: Ch. 8 compressor worked example; Ch. 3 transfer chain (overhead crane → monorail → laydown → forklift → outdoor crane); Ch. 5 fixed devices. — review: corrected by D (driver ambiguous in source; both detail sets merged)
- [U5-048] (ch: 8,5) (loc: MHS-AD §5.2.2, TOC p. 47) Compressor suction / discharge drums and inlet filter: one common monorail on the top platform serves the top elbows of three vessels, laid down beside their operating positions; another vessel's top elbow uses a hoist fixed above it; a flash drum lid has a built-in davit; all manholes have built-in davits so they open in place with no lift. D/2; drums 10 years, filter 5 years. — use: Ch. 5 shared fixed device for a vessel group; Ch. 8 vessels. — review: A+B
- [U5-052] (ch: 8,5) (loc: MHS-AD §5.3.1 to §5.3.3, TOC p. 62–73) Columns: built-in platforms to all manholes and the top; a built-in single-arm (swinging) workshop crane / davit on the top platform lowers the top elbow and lays manhole covers in a safe spot; shutdown valves on side platforms placed within reach of a 40 t crane at defined positions; manholes on built-in davits or hinged "to avoid lifting operations". One column D/3 (crane-lifted valves), two towers C/3. — use: Ch. 8 column entry; Ch. 5 top davit as standard provision; design-for-maintenance example of built-in lifting. — review: A+B
- [U5-054] (ch: 8,4,5) (loc: MHS-AD §5.4.3, TOC p. 201) Flare KO drum and pumps in a 5 m deep pit with stairs and an inner platform to the drum: all work not done inside the pit is supported by a 40 t mobile crane; laydown on the concrete-paved area. The long vertical pump (about 4.2 m, about 1 t) is hooked at two points through a frame that spreads the load and is laid on a shaped wooden support so it does not break. Pump steps: remove "crankcase" (bearing housing?); disconnect motor; remove anchor nuts; lift pump. Values project values. — use: Ch. 8 vertical pump in a pit; Ch. 5 spreader frame for long slender items. — review: A+B
- [U5-056] (ch: 8,5) (loc: MHS-AD §5.3.10, TOC p. 101) Reflux drum inside a large structure (levels at the manhole and the top): valves lowered to platform level with manual hoists attached to the structure at marked points. No check of the attachment points is given. — use: Ch. 5 structure-hung hoists (needs rated, marked attachment points designed in); Ch. 8. — review: A+B
- [U5-059] (ch: 8,5) (loc: MHS-AD §5.3.17 TOC p. 131; §5.3.18 TOC p. 145) Horizontal pump-and-motor pairs (A/B) under a structure: a heavy monorail above pumps and motors for whole-unit removal, and a light monorail / hoists above the pumps for casing covers and rotors. Heavy-monorail laydown in the transit way in front of the skids; cover laydown to one side under the structure, sized to the vendor's minimum disassembly space. Pump and motor are each lifted whole and moved along the transit way to the nearest under-sky point. Pumps 2.4–4.1 t, motors 5.0–5.6 t; C/2. Siblings in §5.3.18 refer to this sheet. — use: the reference worked example for Ch. 8 pumps and Ch. 5 monorails (with U5-019). — review: A+B
- [U5-061] (ch: 8,5) (loc: MHS-AD §5.3.20, TOC p. 154) Dry gas filters: installed davits open the filter for routine maintenance; the ground-level motorised gate valves (18 in, > 500 kg) are removed with a mobile jack davit (hook height 2.5 m minimum) and moved to a collection point. B/3. Values project values. — use: Ch. 8 filter entry; Ch. 5 mobile davit sized by hook height. — review: A+B
- [U5-062] (ch: 8,5) (loc: MHS-AD §5.3.21, TOC p. 158) Adsorbent dryers: platforms to the manholes (bed unloading and maintenance); a top platform with an installed davit lowers the top elbows to grade; actuated valves on high platforms (about 20–22 m) reached by a 40 t+ mobile crane. D/4. Values project values. — use: Ch. 8 dryer entry (unloading and elbow handling). — review: A+B
- [U5-067] (ch: 8,2,5) (loc: MHS-AD §5.3.27, TOC p. 184) Large inlet coalescing filter: a built-in davit on top opens the filter and places the cover on the platform; manhole on a built-in davit. Classed B despite a stated weight of 31.4 t, because only the cover is handled. — use: Ch. 8 filter entry; Ch. 2 point: class follows the handled part, not the vessel. — review: A+B

### U5: mechanical handling study r2, author's draft: Methods and logic

- [U5-009] (ch: 2,5) (loc: MHS-AD §5 intro, TOC p. 24–27) Handling class scale: A = manual handling; B = mobile / portable lifting (mobile chain hoist, davit, etc.); C = fixed lifting (monorail, bridge crane); D = heavy crane lifting. — use: table template for the lifting matrix (Ch. 2); the device ladder for Ch. 5; compare with the decision-tree end states in the DT unit. — review: A+B
- [U5-019] (ch: 5,6,8) (loc: MHS-AD §5.3.17, TOC p. 131) Monorail adequacy check for horizontal pump-and-motor sets (8 points): (1) clearance between the equipment's highest points and the monorail allows a safe lift of motor and pump, and for the rear (rotor) hoists; (2) sling angle stays 75° to horizontal "given the distance of the lifting eyes", allowing a 2200 mm lift with no special rigging; (3) the pump (1300 mm high) can be lifted over the motor's highest point; (4) monorail centred on pump and motor; (5) monorail long enough to reach past the lifting points; (6) overhang over the laydown area at least the largest part's centre-to-end distance (motor needs 900 mm, monorail gives 1200 mm; rotors need 900 mm, hoists give 1800 mm); (7) cover laydown space meets the pump vendor's minimum disassembly space (3190 mm); (8) the transit way takes manual or motorised transport to the nearest under-sky point. All figures project values; author to confirm before use as his rule. — use: ready monorail model-review checklist (Ch. 6) and Ch. 5 method for any fixed lifting beam; strong worked example. — review: A+B (A's A-017/019/020/079 and B-022 merged; 8 points per source)
- [U5-020] (ch: 5) (loc: MHS-AD §5.3.17, Figure 5-12 caption, TOC p. 131) Sling angle figure: 1500 mm sling, 250 mm lifting-eye spacing "as on motor"; extra sling force due to angle stated as under 10%. The source does not derive the 75° of U5-019 from these dimensions (see U5-102). — use: Ch. 5 sling-angle box, only after the geometry is checked; cite the standard for the angle factor. — review: corrected by D (B read 75° as derived from 1500/250; source does not say so)
- [U5-023] (ch: 5) (loc: MHS-AD §4.1, TOC p. 23) Lifting devices in two families: lifting from above (fixed cranes; chain hoists, hooks, monorails, jacks and slings; portable cranes) and lifting from below (trolleys, forklifts). Built-in manhole davits are counted wherever the 3D model shows them. — use: top-level classification for Ch. 5 (note the source puts jacks under "from above"; see U5-103). — review: A+B
- [U5-024] (ch: 5) (loc: MHS-AD §4, TOC p. 21) Plant handling equipment assumed available: handling trolleys (up to 3 t), manual forklifts, chain blocks or hoists, chain hoist with trolley, special dedicated lifting devices where needed, shear legs (1 t), motorised hoists, adjustable gantry crane, temporary door ramps, beam clamps (up to 3 t), tackle, slings, chains and ropes for these loads. Capacities are project values; author to confirm. — use: "standard toolbox" table for Ch. 5; the book should require every study to state its assumed toolbox. — review: A only, confirmed
- [U5-026] (ch: 1,5) (loc: MHS-AD §4, TOC p. 21–22) Rule stated: permanently installed lifting appliances are necessary for equipment needing maintenance, replacement or regular service where any single component exceeds 25 kg; this also applies to valves and other piping items (project value). It is not applied in §5 (see U5-098). — use: candidate Ch. 1 / Ch. 5 design rule, only after the author settles the fixed-vs-mobile logic [CHECK]. — review: A+B
- [U5-027] (ch: 5) (loc: MHS-AD §4, TOC p. 22) Portable lifting appliances are for items with no crane access and no permanent appliance; feasible only with enough free space round the equipment to install the appliance and access to a dropout area. — use: two-condition precondition check for portable devices in Ch. 5. — review: A+B
- [U5-028] (ch: 5) (loc: MHS-AD §4, TOC p. 22) Hoist selection ladder: standard-headroom manual chain hoists and beam trolleys on fixed monorails as far as practical; combined low-headroom trolley-hoists where headroom is limited; electric or air hoists / trolleys where travel length or lift height is excessive; manual chain hoists on lifting eyes where appropriate. — use: decision table for Ch. 5. — review: A+B
- [U5-029] (ch: 1,5,8) (loc: MHS-AD §4, TOC p. 22) Packaged equipment skids should carry integral handling appliances in their supply where necessary. — use: design-for-maintenance / procurement point (Ch. 1, Ch. 5, Ch. 8): put handling devices into the package scope. — review: A+B
- [U5-030] (ch: 3,5) (loc: MHS-AD §4, TOC p. 22) Selection considerations (a bare list): permitted wheel loads for accessways; ease of operation; standard interchangeable units; space requirements. — use: criteria for transfer devices (Ch. 3: wheel loads on accessways) and lifting devices (Ch. 5). — review: A+B
- [U5-032] (ch: 2,5) (loc: MHS-AD §4, TOC p. 22) The handling principle and local facility depend on load size and weight, type and frequency of the handling operation, equipment layout, and the transfer of loads. — use: one-line principle for Ch. 2 / Ch. 5. — review: A+B

### U5: mechanical handling study r2, author's draft: Terms

- [U5-089] (ch: 3,5) (loc: MHS-AD §4, §5 passim) Location and data words used without definition: laydown area / lay-down zone (numbered, tied to a monorail or crane), lifting area (outdoor crane pick-up point), collection point, dropout area, transit way, "weight / dimensions to be handled". — use: Ch. 3 should define one set and use it consistently. — review: A+B

## Standards pass: Ch. 5 lifting devices: runway beams, hoists, overhead cranes, padeyes (settled 2026-12-07)

Settled 2026-12-07 by worker D from A.md, B.md and diff.md. Every difference was rechecked on the primary page with WebFetch, or in the local copy of a primary PDF (HSG221, AD 375, TechMar15, ASME ToC PDFs). **No full CEN, BSI or ASME clause text was read.** All values below are **the source's values, never the author's rule**.

Tag rule (D23), used for the whole group: [V] = publisher, regulator or national standards body page (BSI Knowledge, EVS, ASME catalogue and ToC PDF, osha.gov, hse.gov.uk). [S] = secondary, which includes SCI Advisory Desk notes and NSC technical papers (trade-body commentary on a standard, not the standard's publisher), retailer and index listings, and search snippets. [B] = inference.


### Standards table

| Standard | Title | Current edition / status (replaced) | Publisher | Scope for our topic | Key clauses (locator + content) | Tag | URL |
|---|---|---|---|---|---|---|---|
| BS 2853:1957 | Specification for the design and testing of steel overhead runway beams | Withdrawn 31 Oct 2011 (pub. 8 May 1957). Last amended 1970; Imperial units, allowable stress (AD 375) | BSI | Old design and test standard for fixed runway beams of rolled sections | Publisher's summary only | [V]; [S] history | https://knowledge.bsigroup.com/products/specification-for-the-design-and-testing-of-steel-overhead-runway-beams |
| BS 2853:2011 | Specification for the testing of steel overhead runway beams for hoist blocks | Current, pub. 31 Oct 2011; replaced 1957 edition | BSI | Testing of fixed overhead runway beams of rolled steel sections. Excludes supporting structures, travelling trolleys, lifting appliances, rail-running crane runways | Clauses not read. Keywords: proof loading, deflection tests, marking, SWL [V]. AD 375 [S]: test loads "will govern the design of the bottom flange" (local wheel loads); NCCI to BS EN 1993-6; deflection under SWL measured relative to supports; limit "now corresponds with" EN 1993-6; new unloaded-slope limit; suitability of supporting structure; cantilevers must include support deflections. **Test-load % and deflection value not read.** | [V] page; [S] AD 375 | https://knowledge.bsigroup.com/products/specification-for-the-testing-of-steel-overhead-runway-beams-for-hoist-blocks ; https://www.steelconstruction.info/images/3/3e/AD-375.pdf |
| EN 1993-6 | Eurocode 3. Design of steel structures. Crane supporting structures | BS EN 1993-6:2026, pub. 31 Mar 2026, Current, Under Review. BS EN 1993-6:2007 (+AC:2009) also Current, Under Review. BSI withdraws first-generation UK adoptions on 30 Mar 2028 | CEN / BSI | Cl. 1.1 (2026): "especially to indoor and outdoor overhead crane runway beams", **including monorail hoist blocks**. Interface: "the top of flange on which the crane or hoist block operates". Excludes tracks and suspensions of light crane systems to EN 16851 | 2007 edition, via SCI worked example [S]: Table 7.2 case (a) vertical limit **span/600**, unamplified SLS load; cl. 6.3.2.2(3) stabilising loads in LTB; UK NA NA.2.12 γM,ser = 1.1. 2026 numbering and values not read | [V] status/scope; [S] values | https://knowledge.bsigroup.com/products/eurocode-3-design-of-steel-structures-crane-supporting-structures-1 ; https://knowledge.bsigroup.com/products/eurocode-3-design-of-steel-structures-crane-supporting-structures ; https://newsteelconstruction.com/wp/wp-content/uploads/TechPaper/TechMar15.pdf |
| EN 1991-3 | Eurocode 1. Actions on structures. Actions induced by cranes and machinery | BS EN 1991-3:2006, pub. 29 Sep 2006, Current; corrigenda 1 and 2 (2013, [S]); first-generation withdrawal 30 Mar 2028 | CEN / BSI | Crane actions on runway beams, including test loads | [S] TechMar15: amplification factors and static/dynamic test loads in Tables 2.2 and 2.4; 1.35 on lifted load in Table A.1, UK NA NA.2.6. Values not read | [V] status; [S] locators | https://knowledge.bsigroup.com/products/eurocode-1-actions-on-structures-actions-induced-by-cranes-and-machinery |
| ASME B30.2 | Overhead and Gantry Cranes (Top Running Bridge, Single or Multiple Girder, Top Running Trolley Hoist) | B30.2-2022, stabilized maintenance | ASME | Hand-operated and power-driven top-running overhead and gantry cranes; also cantilever gantry, semi-gantry, wall cranes. Excludes non-vertical lifting, guided loads, personnel | Publisher's summary only | [V] | https://www.asme.org/codes-standards/find-codes-standards/b30-2-overhead-gantry-cranes |
| OSHA 29 CFR 1910.179 | Overhead and gantry cranes | In force | US OSHA | US regulatory floor | (b)(2) new cranes from 31 Aug 1971 to ANSI B30.2.0-1967. (b)(5) rated load "plainly marked on each side of the crane"; each hoist marked, "clearly legible from the ground or floor". (k)(2) "Test loads shall not be more than 125 percent of the rated load unless otherwise recommended by the manufacturer" (a **maximum**, regulator's value) | [V] | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.179 |
| ASME B30.11 | Monorails and Underhung Cranes | Withdrawn; incorporated into B30.17; last edition 2010. Year not settled [CHECK] | ASME | Former US monorail volume | Not read | [S] | ASME page 404; https://shop.standards.ie/en-ie/standards/asme-b30-11-2010-138267_saig_asme_asme_296329 (snippet only) |
| ASME B30.16 | Overhead Underhung and Stationary Hoists | B30.16-2022 (rev. of 2017), issued 6 May 2022, effective +1 year, next 2027 | ASME | Hand chain, electric and air chain and wire-rope hoists for freely suspended, unguided loads. Excludes tensioning, non-vertical, guided loads, personnel | ToC: 16-1.1 Marking; 16-2.2 Testing; 16-3.5 Planned Engineered Lifts. Content not read | [V] | https://www.asme.org/codes-standards/find-codes-standards/b30-16-overhead-underhung-stationary-hoists ; https://www.asme.org/getmedia/a2da9cac-9afc-4247-b1a8-9dd6be0767ce/B30-16_2022_ToC.pdf |
| ASME B30.17 | Cranes and Monorails (With Underhung Trolley or Bridge) | B30.17-2026 (rev. of 2020), issued 15 Jul 2026, effective +1 year (so 2020 edition applies until Jul 2027 [B]), next 2031. Title already "Cranes and Monorails" in 2020 | ASME | Overhead cranes and **monorail systems** with underhung trolley or bridge | ToC: 17-1.1 Markings; 17-1.3 General Construction; 17-1.4 Track Switches, Track Openers, and Interlocks; 17-1.5 Vertical Drop or Lift Sections; 17-1.9 Stops and Bumpers; 17-1.17 Installation; 17-1.18 Trolleys (Carriers), Figs 17-1.18-1/-2 trolley wheel configurations, recommended trolley fit; 17-2.1 Inspection; 17-2.2 Testing; 17-3.4 Planned Engineered Lifts. Content not read | [V] | https://www.asme.org/codes-standards/find-codes-standards/b30-17-cranes-monorails ; https://www.asme.org/getmedia/65455e11-c4b8-4e68-89c7-0f2f5f5d7fce/c-t_b30_17_2026.pdf |
| ASME BTH-1 | Design of Below-the-Hook Lifting Devices | BTH-1-2023 (rev. of 2020), issued 11 Oct 2023, effective +1 year; stabilized maintenance; no 2026 edition seen | ASME | Design-only criteria for devices under B30.20 (padeyes on lifting devices, lifting beams) | ToC: Ch. 2 Lifting Device Classifications (Design Category, Service Class); Table 2-3-1 Service Class; 3-3 Connection Design; Fig. C-3.3.1-1 Pin-Connected Plate Notation; Table B-3-1 Service Class Life; Tables C-1.3-1 to -4 load spectra for Design Categories A and B. **Nd values not read** | [V] | https://www.asme.org/codes-standards/find-codes-standards/design-of-below-the-hook-lifting-devices ; https://www.asme.org/getmedia/92e0982b-1a65-4a8d-9009-7342b004e00f/BTH-1_2023_ToC.pdf |
| ASME B30.20 | Below-the-Hook Lifting Devices | B30.20-2025 | ASME | Marking, construction, installation, inspection, testing, maintenance, operation of below-the-hook devices; also clamps for positioning and anchoring | Publisher's summary only | [V] | https://www.asme.org/codes-standards/find-codes-standards/b30-20-hook-lifting-devices |
| EN 14492-2 | Cranes. Power driven winches and hoists. Part 2: Power driven hoists | BS EN 14492-2:2019, pub. 30 Jun 2019, Current, under review; replaces 2006+A1:2009 | CEN / BSI | Design, information for use, maintenance, testing of electric, hydraulic, pneumatic rope, chain, belt hoists with or without trolleys. Excludes persons, extra requirements for underground-mine explosive atmospheres. Harmonised to 2006/42/EC and 2014/34/EU | Publisher's summary only | [V] | https://knowledge.bsigroup.com/products/cranes-power-driven-winches-and-hoists-power-driven-hoists |
| EN 13001-1 | Cranes. General design. Part 1: General principles and requirements | EN 13001-1:2015 (EVS valid 07.05.2015); replaces EN 13001-1:2004+A1:2009 (BS withdrawn 30 Apr 2015) | CEN | Framework, used with -2 and -3-x. EVS lists Directive 2006/42/EC | Not read | [V] | https://www.evs.ee/en/evs-en-13001-1-2015 ; https://knowledge.bsigroup.com/products/cranes-general-design-general-principles-and-requirements-1 |
| EN 13001-2 | Crane safety. General design. Part 2: Load actions | EN 13001-2:2021 (EVS valid 01.04.2021; BSI pub. 31 Mar 2021); replaces 2014; prA1 listed | CEN | "load actions and load combinations for the calculation of load effects" for proof of competence; not for cranes made before publication | Dynamic factors and test loads: not in abstract, not read ([B] location) | [V] | https://www.evs.ee/en/evs-en-13001-2-2021 |
| EN 13001-3-1 | Cranes. General design. Part 3-1: Limit states and proof competence of steel structure | EN 13001-3-1:2025 (valid 17.03.2025) +AC:2026 (valid 15.10.2026); replaces 2012+A2:2018, withdrawn 17.03.2025. BSI page dated 30 Sep 2026, Designated | CEN / BSI | Static, fatigue, stability proof of crane steel structures. "does not apply to cranes which are designed before the date of its publication as EN" | Publisher's summary only | [V] | https://www.evs.ee/en/evs-en-13001-3-1-2025 ; https://knowledge.bsigroup.com/products/cranes-general-design-limit-states-and-proof-competence-of-steel-structure-2 |
| EN 15011 | Cranes. Bridge and gantry cranes | **BS EN 15011:2026**, pub. 30 Nov 2026, Current. Earlier EN 15011:2020 and 2011+A1:2014 | CEN / BSI | Bridge, gantry, semi-gantry cranes. Light crane systems to EN 16851:2017+A1:2020. Excludes persons, explosive atmospheres; not for cranes made before publication | Publisher's summary only | [V] | https://knowledge.bsigroup.com/products/cranes-bridge-and-gantry-cranes-2 |
| EN 12999 | Cranes. Loader cranes | EN 12999:2020+A1:2025 (EVS valid 01.04.2025; BSI pub. 31 Mar 2025) | CEN | Design, calculation, examination, tests of hydraulic loader cranes "on vehicles or static foundations" (deck/plinth-mounted relevant) | Not read | [V] | https://www.evs.ee/en/evs-en-12999-2020-a1-2025-consolidated |
| EN 13157 | Cranes. Safety. Hand powered cranes (2004 base: "Hand powered lifting equipment") | EN 13157:2004+A1:2009, +AC:2008; BSI "Current, Under Review" | CEN / BSI | Hand chain blocks, lever hoists, jaw winches, hand-powered trolleys, drum winches, pulley blocks. Excludes persons, −10/+50 °C outside range, hazardous materials, **explosive atmospheres** | Not read. Via HSG221 para 233: BS EN 13157:2004 "recommends 2-5% of the SWL depending on the hoist capacity" for the light-load brake test | [V] | https://knowledge.bsigroup.com/products/cranes-safety-hand-powered-cranes ; https://www.evs.ee/en/evs-en-13157-2004-a1-2009-consolidated |
| HSE HSG221 | Technical guidance on the safe use of lifting equipment offshore | 2nd edition 2007 | HSE | UK offshore; section "Lifting points and runway beams" (paras 243-252) | 28 loads on runway beams, trolleys, padeyes: hook load, slings, hoist/trolley weight, hand-chain pull. 54 design and test documents incl. "padeyes, anchor point attachments, runway beams". 56 testing agreed by supplier and competent person. 58 test load not to exceed supplier limits. 231 suspension "should not be of lower rated capacity than the chain hoist". 233 overload test rotates every gear; light-load brake test (see EN 13157); no use below 10 % SWL in normal operation. 243 design to recognised standard. 244 "The SWL of lifting points and runway beams should be clearly marked", specified equipment identified. 246 test to procedures agreed by competent person. 248 dynamic and overload forces "(including overload testing)", non-equal load, lateral, floating motion, load transfer, tear-out, bearing. 249 permanent and positively secured; beam clamps only where permanent points not possible. 250 end stops. 251 no unapproved ad-hoc points. 252 smooth profile, coded welders. 258 new lugs/padeyes on existing structure: competent-person approval. **No test %** | [V] | https://www.hse.gov.uk/pubns/priced/hsg221.pdf |
| EEMUA 101 | Lifting points - a design guide | Edition 2, 2013, current; 1984 edition withdrawn | EEMUA | Design, fabrication, preferred types, marking of lifting points on process plant; rated load for design per point | Publisher's summary (A's earlier fetch); page now 403 | [S] [CHECK] | https://thenbs.com/publicationindex/documents?Pub=EEMUA ; https://www.eemua.org/products/publications/digital/eemua-publication-101 |

### What it means for the chapter

- **Runway beams in UK/EU practice: design to EN 1993-6 with actions from EN 1991-3, test to BS 2853:2011.** Never cite BS 2853 alone as the design standard: the 1957 design edition was withdrawn in 2011.
- **Test load is a design input.** AD 375 says the BS 2853:2011 test load governs bottom-flange local design [S]. HSG221 para 248 says overload testing forces must be in the design [V]. So the test load must be fixed while the beam is designed, not at commissioning [B]. This is the chapter's design-for-maintenance hook.
- **Monorail beams are in EN 1993-6 scope** (2026 cl. 1.1) [V]. The only deflection value found is span/600 (2007 Table 7.2 case (a), via SCI) [S]. Keep it [CHECK], and present it as the Eurocode's value seen in a worked example, subject to edition and National Annex. Do not use "1/250".
- **Supporting steel matters.** BS 2853:2011 limits the slope of the unloaded beam (erection tolerance plus support deflections) and requires support deflection on cantilevers (AD 375) [S]. A good "Back to the drawing board" item.
- **Edition traps.** EN 1993-6:2026 and :2007 coexist in the UK until 30 Mar 2028. EN 15011:2026 (Nov 2026) and EN 13001-3-1:2025+AC:2026 are brand new and do not apply retroactively. B30.17-2026 takes effect only in Jul 2027. Name the edition in the design basis.
- **US citations:** B30.17 for monorails and underhung cranes (B30.11 is gone), B30.16-2022 for hoists, B30.2-2022 for top-running cranes, BTH-1-2023 with B30.20-2025 for below-the-hook devices. The only verified numeric test value is OSHA 1910.179(k)(2)'s 125 % **maximum**. It is a regulator's figure for overhead cranes, not B30.2's and not the author's rule.
- **SWL marking:** HSG221 para 244 (lifting points and runway beams, plus the equipment they are rated for) and OSHA (b)(5) (cranes and hoists, legible from the floor) [V].
- **Hazardous areas:** EN 13157 and EN 15011 exclude explosive atmospheres. EN 14492-2 is harmonised to ATEX 2014/34/EU. A hand chain block for a Zone 1/2 area needs an ATEX basis beyond EN 13157 [B from V].
- **Padeyes:** no design factor or proof-test % was found in any accessible source. Point to BTH-1 Ch. 2 (category, service class), BTH-1 3-3 (connections, pin-connected plates), EEMUA 101 and HSG221 paras 243-258. Keep every value [CHECK].

### Not found

- BS 2853:2011 test-load % and numeric deflection and slope limits.
- EN 1993-6:2026 serviceability table numbers and values; EN 1991-3 test-load factor values.
- B30.2, B30.16 and B30.17 rated-load-test % and marking text; BTH-1 Nd values and service-class cycle ranges.
- EN 13001-2 dynamic factors; test coefficients in EN 14492-2, EN 13157 (directly), EN 15011, EN 12999.
- ASME B30.11 withdrawal year from a primary source.
- EEMUA 101 publisher page (403); LEEA guidance (not reached).
- Any primary source for a padeye/lifting-lug design factor or proof-test %.

### Open checks

1. [CHECK] BS 2853:2011 test loads (static and dynamic), deflection and unloaded-slope limits, with clauses.
2. [CHECK] EN 1993-6:2026 deflection limits for underslung cranes and monorails versus 2007 Table 7.2 (span/600 [S]) and the UK NA.
3. [CHECK] EN 1991-3 Tables 2.2/2.4 test-load factors; status of a second-generation EN 1991-3.
4. [CHECK] B30.11 withdrawal year (ASME B30.17-2015 foreword or Summary of Changes).
5. [CHECK] BTH-1-2023 Ch. 2 Nd per Design Category; whether a Category C exists (not in 2023 ToC).
6. [CHECK] EN 15011:2026 CEN date and what changed against 2020; EN 13001-3-1 BSI 30 Sep 2026 date (AC reissue?).
7. [CHECK] EN 13001-1/-2 and EN 14492-2 citation status under Regulation (EU) 2023/1230.
8. [CHECK] EEMUA 101 Ed. 2 (2013) scope text from the publisher; LEEA guidance on runway beam and lifting point testing.
9. Is EN 16851 (light crane systems: jibs, light tracks) needed in Ch. 5? EN 1993-6 and EN 15011 both refer to it.

## Standards pass: Ch. 5 rigging: slings and components (settled 2026-12-07)

Settled by worker D, 2026-12-07, from A.md, B.md and diff.md (G4-D01 to D21). Every difference was checked on the primary page where it would load. Tags: [V] publisher, regulator or official preview page read; [S] secondary; [B] inference. Every value below is **the standard's value, not the author's rule**. Pages that refused: EUR-Lex (WAF challenge; the same OJ text came from the Publications Office instead), shop.standards.ie (403), ANSI blog and webstore (403), asme.org BTH-1 page (404).


### Standards table

| Standard | Title | Current edition / status (replaced) | Publisher | Scope for our topic | Key clauses | Tag | URL |
|---|---|---|---|---|---|---|---|
| EN 13414-1 | Steel wire rope slings — Safety — Part 1: Slings for general lifting service | EN 13414-1:2003+A2:2008. BSI "Current, Under Review", Designated. DIN EN 13414-1:2020-03 is a corrected edition of the 2009-02 text | CEN/TC 168 | 1- to 4-leg and endless slings from 8–60 mm 6-strand rope (and 8-strand rope to EN 12385-4). Excludes single-use slings with working coefficient < 5 | Publisher's summary: construction, "calculation of WLL, verification, certification and marking". Mode factors **not read** | [V] | https://knowledge.bsigroup.com/products/steel-wire-rope-slings-safety-slings-for-general-lifting-service ; https://www.dinmedia.de/en/standard/din-en-13414-1/313876000 |
| EN 13414-2 | … Part 2: Specification for information for use and maintenance to be provided by the manufacturer | EN 13414-2:2003+A2:2008. BSI "Current, Under Review", Designated | CEN/TC 168 | Use, inspection, discard and maintenance information from the sling manufacturer | Publisher's summary only (discard: cracked, distorted or twisted components, severe corrosion). Clauses not read | [V] | https://knowledge.bsigroup.com/products/steel-wire-rope-slings-safety-specification-for-information-for-use-and-maintenance-to-be-provided-by-the-manufacturer |
| EN 13414-3 | … Part 3: Grommets and cable-laid slings | EN 13414-3:2003+A1:2008. BSI "Current, Under Review", Designated | CEN/TC 168 | Grommets, cable-laid grommets and cable-laid slings (heavy lifts). Ferrule-secured cable-laid slings up to 60 mm | Publisher's summary: construction, WLL calculation, testing, certification | [V] | https://knowledge.bsigroup.com/products/steel-wire-rope-slings-safety-grommets-and-cable-laid-slings |
| EN 818-4 | Short link chain for lifting purposes — Safety — Part 4: Chain slings — Grade 8 | EN 818-4:1996+A1:2008. BSI "Current, Under Review". CEN periodic review closed 2 Sep 2024 (stage 90.60), outcome not shown [S] | CEN/TC 168 | 1- to 4-leg and endless Grade 8 slings, mechanically joined or welded, with EN 818-2 chain | Publisher's summary: "requirements related to safety, methods of rating and testing". EN 818-6 A.1.1.1: EN 818-4 permits an "alternative method of rating" for a single specific lifting application. Rating clause not read | [V]/[S] | https://knowledge.bsigroup.com/products/short-link-chain-for-lifting-purposes-safety-chain-slings-grade-8 ; https://genorma.com/en/project/show/cen:proj:29686 |
| EN 818-6 | … Part 6: Chain slings — Specification for information for use and maintenance to be provided by the manufacturer | EN 818-6:2000+A1:2008 (April 2008; A1 approved 2008-02-10). Supersedes EN 818-6:2000. BSI "Current, Under Review". Type C standard | CEN/TC 168 | Use and maintenance information for EN 818-4/-5 slings | **Read (preview):** 3.1/3.2 inspection vs thorough examination. 5.2: the manufacturer shall state any restrictions on altering a) heat treatment, b) galvanizing. 5.5 a) mass, CoG, attachment points; i) shock loading; m) "use of less than the full number of legs"; n) landing site. 5.6 withdrawal criteria, repairs, records. Table A.1 (Grade 8): 100 % (−40 to 200 °C), 90 % (200–300), 75 % (300–400), not permissible above 400 °C. Footnote: if exceeded, withdraw and refer to the manufacturer. A.1.1.2.2.1: no Grade 8 in acid; no galvanizing or plating without manufacturer approval. A.1.1.3: "Exceptionally hazardous conditions include offshore activities"; a competent person adjusts the WLL. A.1.2.1 before first use; A.1.2.2 before each use. Annex ZA → 98/37/EC, ZB → 2006/42/EC | [V] | https://cdn.standards.iteh.ai/samples/29684/abf21459ac1c447d9b5c16ab4408bd57/SIST-EN-818-6-2001-A1-2008.pdf |
| EN 1677-1 | Components for slings — Safety — Part 1: Forged steel components, Grade 8 | EN 1677-1:2000+A1:2008. BSI "Current, Under Review", Designated | CEN/TC 168 | General requirements for Grade 8 forged components up to 63 t, for EN 818-4, EN 13414-1 and EN 1492-1/-2 slings. Excludes hand-forged and welded components | Publisher's summary: cl. 4 hazards; Annex A basis of tabulated mechanical properties; Annex B example designation; Annexes ZA/ZB relation to Directives | [V] | https://knowledge.bsigroup.com/products/components-for-slings-safety-forged-steel-components-grade-8 |
| EN 1677-2 | … Part 2: Forged steel lifting hooks with latch, Grade 8 | EN 1677-2:2000+A1:2008. BSI "Current", Designated | CEN/TC 168 | Grade 8 latch hooks (eye/clevis, 63 t: [S] [CHECK]) | Not read | [V] | https://knowledge.bsigroup.com/products/components-for-slings-safety-forged-steel-lifting-hooks-with-latch-grade-8 |
| EN 1677-3 | … Part 3: Forged steel self-locking hooks, Grade 8 | EN 1677-3:2001+A1:2008. BSI "Current, Under Review" | CEN/TC 168 | Self-locking hooks, eye or clevis and pin, up to 21.2 t | Publisher's summary (design, materials, heat treatment, marking, certificate) | [V] | https://knowledge.bsigroup.com/products/components-for-slings-safety-forged-steel-self-locking-hooks-grade-8 |
| EN 1677-4 | … Part 4: Links, Grade 8 | EN 1677-4:2000+A1:2008. BSI "Current", Designated | CEN/TC 168 | Master, intermediate master and terminal links, master link assemblies; forged or welded, up to 132 t [S] [CHECK] | Not read (no BSI abstract) | [V] status / [S] scope | https://knowledge.bsigroup.com/products/components-for-slings-safety-links-grade-8 ; https://standards.iteh.ai/catalog/standards/cen/4fd1b334-eb9d-491e-80d1-5611e462dfe9/en-1677-4-2000a1-2008 |
| EN 1677-5 | … Part 5: Forged steel lifting hooks with latch, Grade 4 | EN 1677-5:2001+A1:2008. BSI "Current", Designated | CEN/TC 168 | Grade 4 latch hooks with eye up to 31,5 t | Publisher's summary | [V] | https://knowledge.bsigroup.com/products/components-for-slings-safety-forged-steel-lifting-hooks-with-latch-grade-4 |
| EN 1677-6 | … Part 6: Links, Grade 4 | EN 1677-6:2001+A1:2008. BSI "Current", Designated | CEN/TC 168 | Grade 4 welded master, intermediate master, master link assemblies and terminal links up to 67 t | Publisher's summary | [V] | https://knowledge.bsigroup.com/products/components-for-slings-safety-links-grade-4 |
| EN 1492-1 | Textile slings — Safety — Part 1: Flat woven webbing slings made of man-made fibres for general purpose use | EN 1492-1:2000+A1:2008. BSI "Current, Under Review". **PWI for revision adopted (Decision 01/2023)**: new materials, clearer test criteria. No prEN published | CEN/TC 168 | PA/PES/PP webbing, 25–450 mm. PES/PA −40 to 100 °C; PP −40 to 80 °C. Excludes persons, molten metal, acids, glass, fissile materials; also bag slings, adjustable slings, monofilament, single-use pre-slinging | Publisher's summary: headings "Working load limits and colour codes", maximum testing intervals (Table 5), marking, instructions for use; annexes to 98/37/EC and 2006/42/EC. Content not read | [V] | https://knowledge.bsigroup.com/products/textile-slings-safety-flat-woven-webbing-slings-made-of-man-made-fibres-for-general-purpose-use ; https://standardsdevelopment.bsigroup.com/projects/9023-08225 |
| EN 1492-2 | … Part 2: Roundslings made of man-made fibres for general purpose use | EN 1492-2:2000+A1:2008. BSI "Current, Under Review" | CEN/TC 168 | Roundslings up to 40 t straight lift; 2-, 3-, 4-leg assemblies. Same temperature limits as Part 1. Excludes persons, dangerous materials, cargo lashing | Publisher's summary | [V] | https://knowledge.bsigroup.com/products/textile-slings-safety-roundslings-made-of-man-made-fibres-for-general-purpose-use |
| EN 13889 | Forged steel shackles for general lifting purposes — Dee shackles and bow shackles — Grade 6 — Safety | EN 13889:2003+A1:2008. BSI "Current, Under Review" | CEN/TC 168 (BSI MHE/1) | Grade 6 Dee and bow shackles, 0,5–25 t, "only … shackles with threaded pins" | Publisher's summary: cl. 4 hazards; Annex A safe use; Annex B pin types; Annex C example designation system | [V] | https://knowledge.bsigroup.com/products/forged-steel-shackles-for-general-lifting-purposes-dee-shackles-and-bow-shackles-grade-6-safety |
| ASME B30.9 | Slings | **B30.9-2025**, revision of 2021. Issued 26 Sep 2025, effective 1 year later (so in force since 26 Sep 2026 [B]). Next edition 2030 | ASME | Chain, wire rope, metal mesh, synthetic rope, webbing, polyester and high-performance roundslings | **Contents read:** 9-0.3 Personnel Competence; 9-0.4 Rigger Responsibilities. In each chapter: x.4 Design Factor, x.5 Rated Load, x.6 Proof Test, x.8 Effects of Environment, x.9 Inspection, Removal, and Repair, x.10 Operating Practices. Figures "Angle of Loading" (9-1.5-1, 9-2.5-1 …). Fig. 9-2.10.1-1 D/d ratio, wire rope. Table 9-1.8.1-1 elevated temperature, chain. Table 9-1.9.5-1 minimum link thickness. Table 9-1.10.1-1 basket D/d (chain). Tables 9-2/-4/-5/-6/-7.10.1-1 angle of choke. Nonmandatory App. A sling protection. No rated-load table listed. Clause text not read | [V] | https://www.asme.org/getmedia/011c771d-bc1d-4a78-8e36-7e9c2eafa5ab/c-t_b30_9_2025.pdf ; https://www.asme.org/codes-standards/find-codes-standards/b30-9-slings |
| ASME B30.26 | Rigging Hardware | **B30.26-2026**, issued 26 Feb 2026, revision of B30.26-2015 (R2020). Effective 1 year after issuance (26 Feb 2027 [B]). Next edition 2031 | ASME | "construction, installation, operation, inspection, and maintenance of detachable rigging hardware" | **Contents read:** 26-0.3 Personnel Competence. Ch. 26-1 Shackles; 26-2 Adjustable hardware; 26-3 Compression hardware; 26-4 Links, master link subassemblies, rings, swivels; 26-5 Rigging blocks; 26-6 Detachable load-indicating devices. Each chapter has Design Factor, Rated Loads, Proof Test, Inspection, Repair, and Removal (e.g. 26-1.2, 26-1.3, 26-1.8). Values not read | [V] | https://www.asme.org/getmedia/2c7fb48e-58f4-4ba4-847c-105830fc9d14/c-t_b30_26_2026.pdf ; https://www.asme.org/codes-standards/find-codes-standards/b30-26-rigging-hardware |
| ASME B30.20 | Below-the-Hook Lifting Devices | **B30.20-2025** (30 Apr 2025, BSI catalogue), revision of 2021 [S] | ASME | "marking, construction, installation, inspection, testing, maintenance, and operation" of below-the-hook devices, incl. positioning/anchoring clamps | Not read. 2025 changes per ANSI [S] [CHECK]. Design companion BTH-1 (edition [CHECK]) | [V] edition / [S] changes | https://www.asme.org/codes-standards/find-codes-standards/b30-20-hook-lifting-devices/2025 ; https://knowledge.bsigroup.com/products/below-the-hook-lifting-devices-safety-standard-for-cableways-cranes-derricks-hoists-hooks-jacks-and-slings |
| LEEA COPSULE | Code of Practice for the Safe Use of Lifting Equipment | **Edition 10** (LEEA page: "edition 10.0", "Version 10"; launch date not shown). Predecessor date [CHECK] | LEEA | Industry code of practice; slings in App. 1.A5 | **Read:** 1.A5.4.3.1 use β from vertical; included angle "no longer recommended". 1.A5.4.3.2 uniform load × single-leg WLL: 2-leg 1.4 (0–45°) / 1.0 (45–60°); 3-/4-leg 2.1 / 1.5. 4-leg multipurpose rated as 3-leg. 1.A5.4.3.3 trigonometric n × WLL × cos β. 1.A5.4.3.5: uniform for all multipurpose, trigonometric only single-purpose. 1.A5.5.3.3 two diagonal legs → ⅔. 1.A5.5.3.4 2 of 4 legs → ½. 1.A5.5.4.2 choke 0.8, choke angle ≤ 120°. 1.A5.5.4.4 basket 1.4 at ≤ 45°; two slings 2.1. 1.8 inspection (1.8.1 pre-use and interim; 1.8.3 statutory thorough examination) | [V] | https://copsule.leeaint.com/copsule/en-GB/latest/id-3cb996a1-acca-4c6d-95a8-136d5c1ea596.html ; https://copsule.leeaint.com/copsule/en-GB/latest/id-b00033d7-1613-4daf-d531-03d2776da124.html ; https://copsule.leeaint.com/copsule/en-GB/latest/toc.html ; https://leeaint.com/copsule-v10 |
| Reg. (EU) 2023/1230 | Regulation on machinery, repealing Directive 2006/42/EC and Directive 73/361/EEC | Of 14 June 2023, OJ L 165, 29.6.2023. Applies from **20 January 2027** (Commission, after corrigendum; original OJ Art. 54 reads 14 January 2027) | EU | Art. 2(1)(c): lifting accessories, and (d) chains, ropes and webbing, are "related products" in scope | **Read (OJ text):** Art. 3(5) "lifting accessory … including slings and their components". Art. 51(2) repeal of 2006/42/EC. Art. 52(1): Member States shall not impede making available products placed on the market under 2006/42/EC before the application date. Annex III §4.1.1 definitions (working coefficient, test coefficient, static test). §4.1.2.3 (heading "Mechanical strength") static test coefficient "as a general rule" 1,5 for manually operated machinery or related products, including lifting accessories, and 1,25 for other machinery or related products; dynamic test coefficient "as a general rule, equal to 1,1" (re-verified on EUR-Lex, 2026-12-08). §4.1.2.5 working coefficients "as a general rule": wire rope/rope end 5; chain 4; textile 7; metallic sling components 4; multi-leg WLL from weakest leg, number of legs and configuration reduction factor. §4.3.1 chain/rope/webbing marking and certificate. §4.3.2 accessory marking (material, maximum working load). §4.4.1 instructions (intended use, limits, assembly/use/maintenance, static test coefficient) | [V] | http://publications.europa.eu/resource/celex/32023R1230 ; https://single-market-economy.ec.europa.eu/sectors/mechanical-engineering/machinery_en |

### What it means for the chapter

Proposals for the author, not his rules. Each rests on a locator above.

- **Cite the 2008 EN texts by full designation** (e.g. EN 818-4:1996+A1:2008). Note that BSI marks most of them "Under Review" and that EN 1492-1 has a revision PWI (2023). Do not assume new EN mode-factor tables exist. Re-check before editorial status.
- **Multi-leg rating: cite COPSULE Edition 10 1.A5.4.3.2/.5 by locator.** It is the only free, read source of numeric angle factors in this group. Proposal for design: place lifting points so a 2- or 4-leg sling stays within 45° to the vertical with the available leg lengths and headroom. Carry β, not the included angle, into the preliminary lifting capacity calculation.
- **A 4-leg sling is rated as 3-leg**, and as ⅔ of that on two diagonal legs (1.A5.5.3.3). Asymmetric CoG on equipment parts makes this worse. Design input: give the CoG and a symmetric lug layout.
- **The Regulation's own coefficients (Annex III §4.1.2.5: rope 5, chain 4, textile 7, metallic components 4; static test 1,5)** are the legal general rule for lifting accessories. Cite them by section instead of from memory.
- **Offshore is "exceptionally hazardous" in EN 818-6 A.1.1.3.** A competent person adjusts the WLL. Quote it with the locator; it is not a factor the book invents.
- **Hot equipment parts and acid-wash areas:** EN 818-6 Table A.1 and A.1.1.2.2.1 for Grade 8 chain, EN 1492-1/-2 temperature ranges for textiles. Flag lifts before full cool-down in the design and the item record.
- **Galvanised or plated Grade 8:** only with manufacturer approval (EN 818-6 A.1.1.2.2.1; 5.2 b). This matters for permanent rigging left on offshore equipment parts.
- **Inspection terms:** EN 818-6 3.1/3.2 (inspection vs thorough examination), COPSULE 1.8 (pre-use, interim, statutory thorough examination), ASME x.9 "Inspection, Removal, and Repair". Use each source's terms when citing it. Do not mix them.
- **ASME B30.9-2025 lists no rated-load tables**, only angle-of-loading figures and choke and D/d tables. Rated loads come from the manufacturer [B]. B30.9-2025 is now in force (effective 26 Sep 2026). B30.26-2026 becomes effective 26 Feb 2027 [B].
- **EN 13889 covers threaded-pin Grade 6 Dee and bow shackles to 25 t only.** The hardware register should say which standard covers bolt-type and larger shackles (manufacturer's data or ASME B30.26 Ch. 26-1) [B].
- **Machinery Regulation:** lifting accessories placed on the EU market from 20 Jan 2027 fall under 2023/1230. Those placed earlier under 2006/42/EC can still be made available (Art. 52(1)). This belongs in one sentence in the records and life-cycle part. The current harmonised EN annexes still point to 98/37/EC and 2006/42/EC (checked for EN 818-6 and EN 1492-1).
- **Spreader and lifting beams:** cite ASME B30.20-2025 (and BTH-1 once its edition is confirmed). Do not restate design rules.

### Not found

- Mode factors and rating clauses in EN 13414-1, EN 818-4, EN 1492-1/-2: not read; no values given.
- ASME B30.9 and B30.26 design factors and inspection frequencies: contents only, clause text not read.
- Corrigendum reference to 2023/1230 (OJ number and date) and its corrected text for Art. 51, 52 and 54.
- Outcome of the 2024 EN 818-4 review; any CEN enquiry draft for EN 13414, EN 1677 or EN 13889.
- COPSULE Edition 10 launch date; Edition 9 date; price status.
- ASME BTH-1 current edition.

### Open checks

1. [CHECK] 2023/1230 corrigendum: confirm the OJ reference and that Art. 51(2), 52(1) and 54 now read 20 January 2027 (EUR-Lex blocked automated fetch).
2. [CHECK] asme.org shows "placed on stabilized maintenance" for B30.9, B30.20 and B30.26 on pages with unrendered template fields. This conflicts with the C/T covers (next editions 2030 and 2031). Cite the C/T until ASME confirms.
3. [CHECK] EN 1677-4 scope (forged or welded, up to 132 t) and EN 1677-2 (eye/clevis, 63 t): secondary only.
4. [CHECK] EN 13414-1 replaced edition; EN 1677-1:2000 withdrawal date; EN 13414-3 98/37/EC remark; EN 13414-2 Annex A / EN 1677 claim.
5. [CHECK] B30.20-2025 changes (load-test method, App. A multiple-rated-load marking, adjustable/modular spreader bars) and "revision of 2021": ANSI blog only.
6. [CHECK] COPSULE: Edition 9 (Nov 2019), free availability, foreword "globally applicable".
7. [CHECK] ZA/ZB annexes of EN 13414-1/-2/-3, EN 1677-2 to -6, EN 1492-2, EN 13889, and whether any is cited under 2023/1230.
8. Read EN 13414-1 and EN 818-4 rating clauses (purchased copy) so the book can cite the EN, not only COPSULE.

## Standards pass: Ch. 5: replace publisher's-summary citations with read clauses (settled 2026-12-07)

Settled by worker D on 2026-12-07 from worker A, worker B and comparator C (G6-D01 to G6-D31). Sources: official free previews (BSI preview PDFs at middleware.accord.bsigroup.com; ÚNMS Slovak "náhľad" previews of the EN/ISO text) and publisher or national-body catalogue pages fetched today. The previews show front matter, contents, Clause 1 and sometimes Clauses 2–3. **Any locator from Clause 4 onwards is a contents heading only.** No requirement text was read for those clauses. Values are the standard's values, never the author's rule. Quotes are 25 words or fewer.


### Standards table

| Standard | Title | Current edition / status (replaced) | Publisher | Scope for our topic | Key clauses (locator + what it says) | Tag | URL |
|---|---|---|---|---|---|---|---|
| BS 7985:2013 | Code of practice for the use of rope access methods for industrial purposes – Recommendations and guidance supplementary to BS ISO 22846 | Current; third edition; in effect 30 Sep 2013; supersedes BS 7985:2009. Foreword: "does not represent a full review or revision" | BSI | Rope access as primary access to equipment parts, on- or offshore | **Cl. 1**: applies to "buildings, other structures (on or offshore)" where ropes are "the primary means of access, egress or support". **Foreword**: use "in conjunction with BS ISO 22846-1:2003 and BS ISO 22846-2:2012"; relevant offshore where HSWA 1974 applies. **Cl. 2** cites BS 7883 (anchor devices). **Cl. 3**: 3.1 anchor line, 3.2 supervisor. Contents only: 4 Legislation; 5; 8 selection of equipment; 12 (12.1 flagged for building owners, Cl. 1 Note 1); Fig. 5 anchor arrangements; Annex D wind speed and working height vs working time | [V] preview | https://knowledge.bsigroup.com/products/code-of-practice-for-the-use-of-rope-access-methods-for-industrial-purposes-recommendations-and-guidance-supplementary-to-bs-iso-22846 ; https://middleware.accord.bsigroup.com/pdf-preview?path=Preview%2F000000000030277333.pdf |
| BS 8460:2025 | Safe use of mobile elevating work platforms (MEWPs) – Code of practice | Current; in effect 30 Nov 2025; supersedes BS 8460:2017 (2005 edition also withdrawn) | BSI (MHE/12/1) | Planning, siting, ground, wind, rescue, exiting at height | **Foreword**: full revision "taking into account BS EN 280-1:2022 and BS EN 280-2:2022"; new items include "determining/establish the effect of wind" and "returning a MEWP to service after a period of non-use"; new normative annex on hoist lift height limits. **Cl. 1 not in preview.** Contents only: 6 (6.2 stages of planning); 8.2 Wind; 8.11 Recovery and rescue; 8.12 Ground conditions and supporting structures; 8.16 MEWPs on other structures; 8.17 Exiting the work platform at height; 10.3 Siting and stability; 12 Inspection and maintenance; 13 Thorough examination; Annex E (normative) exiting at height; Annex F (informative) wind speed in height | [V] preview (foreword + contents); scope not read | https://knowledge.bsigroup.com/products/safe-use-of-mobile-elevating-work-platforms-mewps-code-of-practice ; https://middleware.accord.bsigroup.com/pdf-preview?path=Preview%2F000000000030468030.pdf ; https://www.thenbs.com/PublicationIndex/documents/details?DocId=351485&Pub=BSI |
| BS 8681:2024 | Personal fall protection equipment – Anchor systems – Specification for provider competence | Current; in effect 30 Nov 2024 | BSI | Competence of those who design, install and inspect fall-protection anchor systems. Not a design-load standard | **Publisher's summary only**: "Considers duty holder and provider competence requirements for personal fall protection equipment" | [V] catalogue | https://www.thenbs.com/PublicationIndex/documents/details?DocId=344727&Pub=BSI |
| BS EN 12811-1:2003 | Temporary works equipment – Part 1: Scaffolds – Performance requirements and general design | Current; confirmed Mar 2021; supersedes BS 5973:1993. Anticipated CEN corrigendum: none listed | BSI / CEN TC 53 | Scaffold access to equipment parts with no permanent access | **Cl. 1**: "performance requirements and methods of structural and general design for access and working scaffolds"; excludes "platforms suspended by ropes", mobile access towers, power-operated platforms, roof-work protection, temporary roofs. **Introduction**: purpose "a safe place of work with safe access suitable for the work being done". **Cl. 3** 3.1–3.9 (anchorage … design). Contents only: 5, 6, 9 Work on site, 10, Annex A | [V] preview | https://middleware.accord.bsigroup.com/pdf-preview?path=Preview%2F000000000030015900.pdf ; https://www.thenbs.com/PublicationIndex/documents/details?DocId=266770&Pub=BSI |
| BS EN 13155:2020+A1:2025 (+AC:2026) | Crane – Safety – Non-fixed load lifting attachments | Current; BSI publication 30 Apr 2026 incl. AC:2026; supersedes EN 13155:2020 (which followed 2003+A2:2009) | BSI / CEN TC 147 | Lifting beams, clamps, C-hooks, forks, magnets, vacuum lifters under the hook | **Cl. 1**: a)–h) list; covers "the proof of static strength, the elastic stability and the proof of fatigue strength"; "does not generally applies to attachments intended to lift above people"; no requirements for explosive atmosphere, lifting of persons, electrical, hydraulic/pneumatic hazards. **Foreword (A1 changes)**: test-only verification 2 × WLL / 3 × WLL (see D03). **Introduction**: type C, harmonized (Machinery Directive). **Cl. 2**: see D06. Contents only: 5.1.6 Stability during storage; 5.2.6 Lifting beams; 7.1.3 Guidance for maintenance; 7.1.4 Verifications and inspections; 7.2 Marking; Annex A; Annex E (normative) lifting beams | [V] preview | https://knowledge.bsigroup.com/products/crane-safety-non-fixed-load-lifting-attachments-4 ; https://normy.normoff.gov.sk/norma/141485/nahlad/ ; https://www.evs.ee/en/evs-en-13155-2020-a1-2025-consolidated |
| BS EN 14502-1:2010 | Cranes – Equipment for the lifting of persons – Part 1: Suspended baskets | Current (31 Aug 2010); supersedes 2005 edition | BSI / CEN | Crane-suspended personnel baskets, last-resort access | **Scope: publisher's summary only**: "applies to baskets suspended on cranes"; "does not cover the controls for the movement of the basket". Contents only: 5.2 Strength calculations; 5.3 Load lifting attachments; 5.5 Inclination; 5.6 Side guarding; 5.7 Access and exit; 5.8 PPE anchorage; 7.3 Information for the crane driver; 7.5 work from the basket; 8 Marking | [V] contents; scope catalogue | https://middleware.accord.bsigroup.com/pdf-preview?path=Preview%2F000000000030176478.pdf ; https://www.evs.ee/en/evs-en-14502-1-2010 |
| BS EN 280-1:2022 | Mobile elevating work platforms – Part 1: Design calculations – Stability criteria – Construction – Safety – Examinations and tests | Current, **under review** (BSI, 28 Feb 2022); supersedes BS EN 280:2013+A1:2015 | BSI / CEN | What a MEWP is designed for; access selection | **Cl. 1.1**: getting on and off "only at access positions at ground level or on the chassis". **Cl. 1.2**: applies "before MEWPs are first put into service"; excludes a) explosive atmospheres, d) "getting on and off the work platform at changing levels". **Cl. 1.3**: excludes c) unguided work cages (EN 1808), f) mast climbing platforms, h) lifting tables. **Cl. 1.4**: Groups A/B; Types 1–3. Contents only: 4.2.4, 4.3.2 Stabilizers, 4.6, 6, 6.2, Annex B (informative, 12,5 m/s title, see D17), Annex L rescue | [V] preview | https://knowledge.bsigroup.com/products/mobile-elevating-work-platforms-design-calculations-stability-criteria-construction-safety-examinations-and-tests-2 ; https://normy.normoff.gov.sk/norma/134714/nahlad/ |
| BS EN ISO 10855-1:2024 | Offshore containers and associated lifting sets – Part 1: Design, manufacture and marking of offshore containers | Current (BSI, 30 Nov 2024); 2nd edition, "cancels and replaces the first edition (ISO 10855-1:2018)" | ISO TC 67/SC 7, CEN TC 12 | Boat-lifted transport of equipment parts offshore | **Cl. 1**: max gross mass "not exceeding 25 000 kg"; repeated use to, from and between offshore installations and ships; transport-related requirements only. **Introduction**: meets IMO MSC/Circ.860 (1998); "does not cover operational use or maintenance". Contents only: 5.2.2, 5.2.3, 5.4.6, 5.4.8 Pad eyes, 7.3, 7.4, 9, 10 Container data plate, 11 Certificate of conformity | [V] preview | https://knowledge.bsigroup.com/products/offshore-containers-and-associated-lifting-sets-design-manufacture-and-marking-of-offshore-containers-2 ; https://normy.normoff.gov.sk/norma/139971/nahlad/ |
| BS EN 818-4:1996+A1:2008 | Short link chain for lifting purposes – Safety – Part 4: Chain slings – Grade 8 | Current, **under review** (BSI); A1 approved 10 Feb 2008 | BSI / CEN TC 168 | Chain slings for equipment parts | **Cl. 1**: "requirements related to safety, methods of rating and testing" of single- to four-leg and endless slings, grade 8 chain to EN 818-2. **Introduction**: type C; pitch : size 3:1. Contents only: 5.3 (5.3.2 multi-leg); 6.2 Manufacturing proof force; 7.3 (0° to 45°); 9 Information for use; Annex A, B. Still the dated reference in EN 13155+A1 Cl. 2 | [V] preview | https://knowledge.bsigroup.com/products/short-link-chain-for-lifting-purposes-safety-chain-slings-grade-8 ; https://middleware.accord.bsigroup.com/pdf-preview?path=Preview%2F000000000030145710.pdf |
| EEMUA 101 | Lifting points – a design guide (Edition 2) | Edition 2, 2013, Current; 1984 edition withdrawn | EEMUA | Design of lifting points on process plant | **Not read** (eemua.org 403; no official sample) | [V] catalogue (NBS index) for title/edition only | https://thenbs.com/publicationindex/documents?Pub=EEMUA ; https://eemua.org/products/publications/digital/eemua-publication-101 (403) |
| ASME BTH-1-2023 | Design of Below-the-Hook Lifting Devices | 2023; "placed on stabilized maintenance" | ASME | Design of lifting beams, spreaders, lifting attachments (US practice) | **Publisher's summary only**: "minimum structural, mechanical, and electrical design criteria for ASME B30.20"; "apply to the design or modification of below-the-hook lifting devices" | [V] publisher page | https://www.asme.org/codes-standards/find-codes-standards/design-of-below-the-hook-lifting-devices |

### What it means for the chapter

- **Upgrade to Clause 1 now:** BS 7985, BS EN 12811-1, BS EN 13155, BS EN 280-1, BS EN ISO 10855-1, BS EN 818-4. Clause 3 headwords also for BS 7985 and BS EN 12811-1.
- **Cannot be upgraded (publisher's summary only):** BS 8681:2024, BS EN 14502-1 scope, ASME BTH-1-2023. BS 8460:2025 can be cited by foreword and contents headings, not by scope. EEMUA 101: title and edition only.
- **Contents-heading clauses** (EN 13155 5.2.6, BS 8460 8.12/8.17, ISO 10855-1 5.4.8, EN 14502-1 5.8) are "see Clause X" pointers only. The book must not say what they require.
- **EN 13155 edition string:** EN 13155:2020+A1:2025 (+AC:2026). Title "Crane — Safety — …".
- **EN 13155 excludes explosive-atmosphere hazards and lifting of persons, and "does not generally" apply to lifts above people.** For lifting beams and clamps used in hazardous areas, the ATEX check is separate; persons go to EN 14502-1. Slings go to EN 818-4 / EN 13414-1 / EN 1492, not EN 13155.
- **2 × WLL / 3 × WLL:** citable only as what the A1 foreword says changed, and only as the standard's values. [CHECK] Annex A before using them as test values.
- **EN 280-1 is design-to-first-service; BS 8460:2025 covers use.** EN 280-1 Cl. 1.2 d) (changing levels) supports the BS 8460 Annex E topic of exiting at height. The 12,5 m/s figure appears only in an informative annex title. It is not a wind limit and must not be stated as one.
- **ISO 10855-1 is transport-only** and "does not cover operational use or maintenance". Do not cite it for in-plant handling. 25 000 kg is its scope ceiling. Update any 2018 reference to 2024.
- **BS 8681 is a competence standard.** If Ch. 5 cites it for anchor-point design, that is wrong. For anchor design the BS 7985 chain points to BS 7883 / BS EN 795 (not checked here).
- **BS 7985 is supplementary** to BS ISO 22846-1/-2. Cite them together. It covers offshore installations under HSWA 1974 (foreword).
- **BS EN 12811-1 excludes rope-suspended platforms and mobile access towers.** Tower scaffolds need another reference (EN 1004, not checked).
- **EN 280-1 and EN 818-4 are "under review" at BSI.** Recheck before editorial status.

### Not found

- Any official preview of BS 8681:2024, ASME BTH-1-2023 or EEMUA 101.
- Clause 1 of BS 8460:2025 and BS EN 14502-1:2010 (not in BSI previews).
- A primary source for a revision of EN 13155 (genorma date [S] only).
- A primary source for the EN 12079-1 → EN ISO 10855-1 lineage.
- Whether CEN issued the EN 12811-1 corrigendum foreseen in the BS national foreword (NBS lists none).

### Open checks

1. [CHECK] EN 13155 Annex A body: the test multipliers as requirements (foreword only read).
2. [CHECK] EN 13155 revision (genorma.com, 16 Oct 2026, [S]): CEN TC 147 work programme.
3. [CHECK] EN 280-1:2022 and EN 818-4: what "under review" at BSI leads to (prEN or confirmation).
4. [CHECK] EN 12811-1 corrigendum status; CEN TC 53 revision.
5. [CHECK] ISO 10855-1 lineage to EN 12079-1 (B's claim, not on a primary page).
6. [CHECK] EN 14502-1: A's crane-operator/cabin exclusion (translation of a Slovak abstract). Do not cite.
7. [CHECK] ASME BTH-1: edition history (2008–2020) and what stabilized maintenance means for future editions.
8. [CHECK] EEMUA 101 Edition 2 (2013): confirm on eemua.org with a manual browser. Content not read.
9. [CHECK] How Ch. 5 cites BS 8681; replace it with an anchor design reference if it is used as one.
10. Every contents-only locator needs the purchased text before the book says what the clause requires.

## Standards pass: API 660 / API 661 current editions (pointer)

The settled check of the current API 660 and API 661 editions, and the mapping of the clauses this book cites (bundle removal clearance, lifting and pulling lugs, sliding surface, air cooler bundle removal), is in Ch. 8 research.md under "Standards pass: Ch. 5 and Ch. 8". No current-edition clause text was read: cite the 2001 and 2002 clauses with their edition.

## Web check: closing open checks (2026-12-08)

A single worker fetched these official pages on 2026-12-08. They are the sources' values, not the author's rules.
- **Regulation (EU) 2023/1230, Annex III §4.1.2.3 "Mechanical strength"** [V]. Static test coefficient: "(a) manually-operated machinery or related products, including lifting accessories: 1,5"; "(b) other machinery or related products: 1,25". Dynamic: "the coefficient is, as a general rule, equal to 1,1". "Test coefficient" is defined in §4.1.1(d). https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R1230
- **ISO 12944-2:2017** *Paints and varnishes — Corrosion protection of steel structures by protective paint systems — Part 2: Classification of environments*, edition 2, 2017-11 [V]. It "defines atmospheric-corrosivity categories, based on mass loss (or thickness loss) by standard specimens". Last confirmed 2023; stage 90.92 "to be revised", with a working draft under way. The ISO abstract does not list C1–C5/CX; that they sit in this part is [S]. https://www.iso.org/standard/64834.html
- **HSE, "Thorough examinations and inspections of lifting equipment"**: "Updated: 2024-10-29" [V]. The URL is https://www.hse.gov.uk/work-equipment-machinery/thorough-examinations-lifting-equipment.htm (the "thorough-examination-" form returns 404).
- **NORSOK Z-008:2024** *Risk based maintenance and consequence classification*, published 20 December 2024, replaces NORSOK Z-008:2017; the current product [V]. "Utgave 1.0" is the shop's version field, so the NORSOK edition number is still [CHECK]. https://online.standard.no/nb/norsok-z-008-2024

## Calibration for worked examples (2026-12-08)

EIC asked for these (critique round 2). A single web worker ran on 2026-12-08. The values are the sources' own, never the author's rule. "Not read" means the clause text was not seen, so the chapter must not state that value as read.

Tags: [V] read on publisher/regulator/official page; [S] secondary or snippet; [B] inference. "Not read" = clause text not seen.

### PART 1: Design factors

#### (a) ASME BTH-1

- **Current edition: BTH-1-2023**, issued 11 Oct 2023; next edition "scheduled for publication in 2026" [S] (UTEC summary, https://resources.utec.co/mh-duty-cycle/asme-bth-1-design-categories-service-classes/).
- **2023 and 2020 tables of contents** (ASME's own ToC PDFs) list §2-2 "Design Category", §2-3 "Service Class", **Table 2-3-1 "Service Class"** and Table B-3-1 "Service Class Life" [V] (https://www.asme.org/getmedia/92e0982b-1a65-4a8d-9009-7342b004e00f/BTH-1_2023_ToC.pdf ; https://www.asme.org/getmedia/67057cca-00a7-4742-86cb-27ebc85e69b9/BTH-1_2020-Table-of-Contents.pdf). The values themselves are not in the ToC. Clause 3-1.3 text: **not read** on an official page.
- **Nominal design factors:** Category A = 2.00; Category B = 3.00; Category C = 6.00 [S] (UTEC). Category A "restricted to Service Class 0" [S] (UTEC; Mazzella guide).
- **Category C, full wording (2020/2023):** design factors "shall be not less than 6.00 for limit states of yielding or buckling and 7.20 for limit states of fracture and for connection design" [S] (search snippets of unofficial copies of BTH-1-2020 and -2023. **Not read on an ASME page.** Do not cite the unofficial copies.)
- **Fracture/connection values for A and B (2.40 / 3.60):** **not verified.** No reliable source seen. Treat as [CHECK].
- **Category C scope:** "special-application lifting devices" where the factor is set by governing codes, contract requirements or a qualified person [S] (UTEC paraphrase).
- **The edition that introduced Category C:** **not verified**. One snippet suggests the 2017 text already mentions it; it did not show the value. [CHECK] before writing "added in 2020".
- **Service classes (load cycles over the service life):** 0 = 0 to 20,000; 1 = 20,001 to 100,000; 2 = 100,001 to 500,000; 3 = 500,001 to 2,000,000; 4 = over 2,000,000 [S] (Mazzella "BTH Repair vs Replace Guide", https://resources.mazzellacompanies.com/hubfs/Offer%20Documents/Below-the-Hook%20Repair%20Vs%20Replace%20Guide/Mazzella_BTHRepairVsReplaceGuide.pdf; UTEC gives Class 0 ≤ 20,000 and Class 4 > 2,000,000). Mazzella labels it "Table C2-1". ASME's ToC shows that the 2023 table is **Table 2-3-1**. Cite 2-3-1.
- Side fact: a 2025 peer-reviewed paper (PMC12715244) says BTH-1 Category A / Service Class 0 requires "a proof test 125% of the Safe Working Load" [S]. That is a test coefficient, not a design factor; listed for context only.

#### (b) Dynamic factor φ2 (hoist load on runway or monorail beams)

- **EN 1991-3:2006, Table 2.4 (φ1, φ2 …) and Table 2.5 (β2, φ2,min):** φ2 = φ2,min + β2·v_h, where v_h is the steady hoisting speed in m/s [S] (R. Henderson, SCI, "Illustration of fatigue design of a crane runway beam", *New Steel Construction*, Jan 2019, https://www.newsteelconstruction.com/wp/wp-content/uploads/2019/01/NSC_Jan19Tech.pdf: "According to Table 2.5 of BS EN 1991-3, for hoisting class HC3, φ2,min = 1.15 and β2 = 0.51"; it also takes "the upper-bound value of φ1 = 1.1" from Table 2.4).
- **Values for all classes** (Structville, "based on Table 2.5 of Eurocode 1, Part 3", https://structville.com/2022/04/moving-wheel-loads-from-overhead-electric-travelling-cranes.html) [S]:

| Hoisting class | β2 | φ2,min |
|---|---|---|
| HC1 | 0.17 | 1.05 |
| HC2 | 0.34 | 1.10 |
| HC3 | 0.51 | 1.15 |
| HC4 | 0.68 | 1.20 |

  HC3 agrees with the SCI article (two independent [S] sources). HC1, HC2 and HC4 rest on Structville only. The standard's own text: **not read** (no official preview found). EN 1991-3 Annex B (informative) gives guidance on choosing the hoisting class [S].
- Worked check [B]: HC2 at v_h = 0.1 m/s (a typical slow electric chain hoist) gives φ2 = 1.10 + 0.034 ≈ 1.13. Speed value illustrative only.
- **EN 13001-2:** the DIN/iTeh tables of contents show "Table 2 — Values of β2 and φ2,min" and "Table 3 — Values of v_h for estimation of φ2" (2011 edition), with v_h tied to hoist drive classes HD1–HD5 [S]. The 2021 edition computes φ2 by its Formula (3) from the stiffness and hoist drive classes; prA1 (2025) amends parts of clause 4.2 [S] (https://standardsdevelopment.elot.gr/drafts/9767). **Values not read.**

#### (c) Padeyes and lifting points

- **DNV 2.7-1 (offshore containers), 2013 edition:** padeyes designed for a total vertical force of **3·R·g** (5·R·g for a container with one padeye); primary structure 2.5·R·g; sling legs ≤ 45° from vertical [S] (EN 12079 vs DNV 2.7-1 comparison, slideshare). Current DNV-ST-E271 (Edition 2023-03, amended 2024-12 per search result): **not read.**
- **DNV-ST-0378 (offshore and platform lifting appliances), Ed. July 2019 (amended 2020/2021):** crane dynamic coefficient ψ = 1 + V_R·√(C/(W·g)), with a minimum of 1.3 up to 2,500 kN SWL, falling to 1.1 at 5,000 kN [S] (nodynamics.com summary). Padeye or lifting-point factor: **not read.**
- **EEMUA 101 "Lifting points – a design guide", Ed. 2 (2013; first published 1984):** covers design, fabrication, types and marking of lifting points; sets the rated load for design of each point; aligned with Machinery Directive 2006/42/EC; written because no standard existed for lifting-point design on plant [S] (reseller abstracts: Intertek Inform, IHS). **Design factor value not read.**

### PART 2: HSE HSG221 (2nd edition, 2007; ISBN 978 0 7176 6229 6) [V], full text read

Source: https://www.hse.gov.uk/pubns/priced/hsg221.pdf

- **Para 231 (chain hoists):** "Where chain hoists are suspended from trolleys, beams, padeyes etc, this suspension equipment should not be of lower rated capacity than the chain hoist." [V] Cross-refers to paras 243–252. Para 231 rates by **capacity against capacity**. It says nothing about the hoist's own weight.
- **Hoist weight: para 28** is the answer: "the evaluation of loading in the supporting structure, such as runway beams, trolleys, pad eyes etc, should include:" the load on the hook; the weight of slings and attachments; "the weight of the hoist unit/trolley"; and, as appropriate, the hand-chain pull [V]. For routine lifts this is done once at the start and redone only for non-routine operations [V, paraphrase].
- **Para 240 (trolleys):** "Any hoist unit having a greater rated load capacity than the trolley should not be used." [V]
- **Para 248:** the competent person should consider, for lifting points and runway beams, "the magnitude and direction of operational, dynamic and overload forces (including overload testing)" [V]. The para also lists unequal load distribution, lateral forces, installation motion (floating units), load transfer to other points, tear-out/shear-out of pierced parts, and bearing contact area [V, paraphrase].
- Related: para 243 (design to a recognised standard), 244 (SWL marked and the lifting equipment for the point identified), 249 (permanently installed; beam clamps only where permanent points are not possible) [V].

### PART 3: Short facts

1. **ISO 45001:2018, 6.1.2** heading: "Hazard identification and assessment of risks and opportunities"; 6.1.2.1 covers hazard identification [S] (ToC copies, Advisera). ISO OBP preview: **not read** (HTTP 403). Mass limit: none known. ISO 45001 is a management-system standard and sets no numeric limits [B]. Treat as [CHECK] if the book states it.
2. **ISO 31000:2018**: read via the ERA terminology collection, which reproduces "ISO 31000:2018(en)" (ERA is an EU agency; ISO OBP itself **not read**). Tag [V] for ERA, [CHECK] the clause numbers on OBP.
   - 3.1 risk, Note 3: "Risk is usually expressed in terms of risk sources (3.4), potential events (3.5), their consequences (3.6) and their likelihood (3.7)." (https://www.era.europa.eu/era-railway-terminology-collection/risk/term_2/sms_safety_culture_human_and_organisational_factor)
   - Likelihood, Note 1: **yes**, it still ends "…described using general terms or mathematically (such as a probability or a frequency over a given time period)." ERA does not show the number 3.7; Note 3 above cross-refers to "likelihood (3.7)".
3. **HSE L113, 2nd ed. 2014 (amendments 2018):** the HSE book page gives **ISBN 978 0 7176 6586 0** [V] (https://www.hse.gov.uk/pubns/books/l113.htm). The expected "…6586 4" is **wrong** (its check digit fails; the correct check digit is 0). Note: the free PDF's imprint page prints "ISBN 978 0 7176 6588 0" [V], whose check digit also fails (it would be 4). It looks like a misprint in the PDF. Use 978 0 7176 6586 0.
4. **ILO C152:** NORMLEX **not read** (Cloudflare block). Text read from the University of Oslo treaty library [S] (https://jus.uio.no/english/services/library/treaties/03/3-02/ilo_health_dock.html):
   - Art. 22(1): "…tested in accordance with national laws or regulations by a competent person before being put into use for the first time and after any substantial alteration or repair to any part liable to affect its safety." (Art. 22(2): ship's appliances retested at least once in every five years; 22(4): thorough examination and certification after each test.)
   - Art. 23(1): "…shall be periodically thoroughly examined and certified by a competent person. Such examinations shall take place at least once in every 12 months."
   - Note the wording is "put into use", not "taken into use". Confirm on NORMLEX before quoting.
5. **PASMA** [V]: EN 1004-1:2020 "covers standard mobile towers in the height range of 0 to 8m for external (outdoors) use" and "0 to 12m internal (indoors) use" (https://pasma.co.uk/faqs/faqs-product-standard/); towers above these limits fall under BS 1139-6:2021. Wind: "If the average wind speed reaches 17mph (Beaufort 4, 27km/h or 7.6m/s) you should cease work and dismantle the tower." (https://pasma.co.uk/faqs/safety/). The 7.6 m/s is confirmed. The PASMA Code of Practice itself: not read.
6. **ASME B16.48:** current edition **B16.48-2025** (issued 23 May 2025); the 2020 edition is superseded (Intertek: superseded 4 Jul 2025) [S] (ANSI webstore and Accuris listings; the ANSI page returned 403). Weights: ASME's official 2015 preview ToC lists only "Dimensions of Class … Blanks" tables (Tables 1–18) and dimensional appendix I. **No weight tables** [V] for 2015 (https://www.asme.org/getmedia/29d40f25-33c4-4107-b9f3-e60843c219b6/35834.pdf). Whether 2020 or 2025 add weights is [B] unlikely and not read. Weights must come from the dimensions or the manufacturer.
7. **Havtil Facilities Regulations §13** "Materials handling and transport routes, access and evacuation routes", **guideline** (not the regulation text) [V]: "For permanent solutions, stair ladders should be chosen over vertical ladders." The same guideline says work sites "should be designed so that they can be serviced and maintained without the use of temporary equipment such as scaffolding, ladders, etc." (https://www.havtil.no/en/regulations/all-acts/the-facilities-regulations3/III/13).

### Key points for the Ch. 5 worked examples

- **Design factor is not test coefficient.** BTH-1 design factors: A = 2.00, B = 3.00, C = 6.00 (7.20 fracture/connections) are all [S]. Reg. 2023/1230 static 1.5 / 1.25 and dynamic 1.1 are **test** coefficients (§4.1.2.3) [V]. EN 1991-3 φ2 = φ2,min + β2·v_h, e.g. HC2 1.10 + 0.34·v_h [S].
- **Hoist weight in the suspension check:** HSG221 para 231 rates the suspension point against the hoist's rated capacity, and says nothing of weight. **Para 28** adds the weight of the hoist unit or trolley, slings and attachments, and the hand-chain pull to the loading of runway beams, trolleys and padeyes [V]. So: suspension load = hook load + rigging + hoist/trolley weight (+ chain pull); rated capacity of the suspension point ≥ rated capacity of the hoist (para 231) [V].

### Resolving the non-author [CHECK]s in the Ch. 5 draft

| Draft line | [CHECK] | Finding | Action |
|---|---|---|---|
| 188 | ILO C152 Arts 22 and 23 wording on NORMLEX | NORMLEX blocked; Oslo treaty library text [S]: Art. 22(1) "before being put into use for the first time and after any substantial alteration or repair to any part liable to affect its safety"; Art. 23(1) "at least once in every 12 months". | Keep the paraphrase (it matches) with the quote of Art. 23(1); keep a light [CHECK] only if a verbatim Art. 22 quote is used |
| 191 | BS 2853:2011 test loads; secondary source only | Not readable: BS 2853:2011 covers testing only, and no test % has been read. AD 375 [S] says the test load governs bottom-flange design. | Say less: "the test load to BS 2853:2011 governs the local design of the bottom flange (SCI AD 375)", with no %, or drop it |
| 191 | EN 1993-6 limit for monorails, edition and National Annex | span/600 is [S], 2007 edition, Table 7.2 case (a), from an SCI worked example. The 2026 edition covers monorail hoist blocks (cl. 1.1) [V]. The National Annex was not read. | Say less: "a deflection limit set in EN 1993-6 and its National Annex", with span/600 only as "one worked example uses" |
| 206 | ISO 12944 part | **ISO 12944-2:2017**, Classification of environments, ed. 2 [V] | Replace the CHECK |
| 245 | NORSOK S-002 against the current edition, S-002:2025+AC:2026 | The current edition is S-002:2025+AC:2026 [V, earlier check]. Its access/frequency clause (7.7) is not readable. | Say less: cite "NORSOK S-002 (2004, as quoted by McLeod)" and add that the current edition is S-002:2025+AC:2026, where the reader checks the clause |
| 319 | against the current PASMA Code of Practice | PASMA FAQ pages [V]: EN 1004-1:2020 towers 0–8 m outdoors, 0–12 m indoors; above that, BS 1139-6. Wind: at an average 17 mph (7.6 m/s) "cease work and dismantle the tower". The Code of Practice itself was not read. | Cite the PASMA FAQ pages (n.d., accessed 2026-12-08); drop the CHECK. Note the draft's "BS 1139-6:2022" against PASMA's "BS 1139-6:2021" |
| 333 | official English wording on havtil.no | **Confirmed verbatim** in the official English guideline to §13: "For permanent solutions, stair ladders should be chosen over vertical ladders." [V] https://www.havtil.no/en/regulations/all-acts/the-facilities-regulations3/III/13 | Replace "unofficial English translation" with the havtil.no English guideline; drop the CHECK |
| 345 | B16.48 edition; 2005 read, later edition current | The current edition is **ASME B16.48-2025** (issued 23 May 2025) [S]. The 2015 preview ToC shows dimension tables only, no weights [V]. | "ASME B16.48 (2005 edition read; current edition 2025) tabulates dimensions, not weights" |
| 345 | research inference (RF, tolerance, handle add weight) | No source states it. A raised face is part of the B16.48 dimensions; the handle adds mass (geometry) [B]. | Say less or make it the author's statement; mark [CHECK: author] |
| 456 | research inference; no source states the rule (pull limited by exchanger, not machine) | Supporting fact: API 660 (2001) 4.11.3 sets pulling lugs/eyebolt holes for 150 % of bundle weight (2001 values) [S/CHECK current]; HSG221 para 248 requires overload forces in the design of lifting points [V]. No source states the rule as such. | Keep as the author's rule [CHECK: author], citing API 660 (2001) 4.11.3 as support |

## Web check: OSHA 1926.251(a)(4) and NORSOK R-003 scope (2026-12-08)

- **OSHA 29 CFR 1926.251(a)(4)** [V, osha.gov]: "Special custom design grabs, hooks, clamps, or other lifting accessories, for such units as modular panels, …" must be marked with their safe working loads and "shall be proof-tested prior to use to 125 percent of their rated load." This is the regulation's value, not the author's rule. https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.251 (eCFR redirected to a bot check).
- **NORSOK R-003:2017+AC:2018** *Safe use of lifting equipment*, edition 4, published 8 March 2018 [V, online.standard.no]. The product page shows no scope or abstract, and the words "handling" or "material handling plan" do not appear on it. **Whether R-003 defines or uses "material handling plan" cannot be verified from free text.** Do not attribute the term to R-003 without a licensed copy. https://online.standard.no/en/norsok-r-003-2017ac-2018-2
