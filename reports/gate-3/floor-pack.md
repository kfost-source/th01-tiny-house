# Battery in the floor: which finished battery, and where

**Decided on 2026-12-25: [DEC-055](../../decisions/DEC-055.md), both MG RS230 in one place between the axle tubes.** This page is the study behind it, drawn for two places; its positions and weights are out of date. Comparison: [three ways](floor-battery-ways.md).

**Rear zone, no longer open on paper: the road study asks 580 mm free of anything hard ahead of the guard bar's back. The rear cross tube now has 613, the battery itself 693 or more.** It rests on the trailer study's new axle place, 5.63 m behind the pin, which waits for its review.

2026-12-25. **DRAFT on paper: hand sums and makers' papers. Nothing bought, built or tested, no maker contacted. Not shown fit to sleep over: nobody sleeps aboard with this battery until a fire engineer says otherwise. No product is chosen.** The owner asked for a battery low in the floor like an electric car's, about 27 kWh, already designed and engineered, of a modern kind common in electric vehicles, no lead, always on board.

## Answer

**One finished battery meets both musts by its maker's manual: it works at 48 V and has an outlet for a gas pipe. It is the MG RS230, and it was found late, so no other study has read it yet. Provisionally it is the first candidate to draw with, still to be chosen.** Against it: 23.6 kWh instead of about 27, it hangs 16 mm lower than our own limit, and its maker wants a dry place. Two others each miss a must. All three fit one frame. A fourth, Expion360, stays below as the reserve with a listing.

| Two halves | **MG RS230, two** | RoyPow MBmax14.3H, two | EPT 48 V, two |
| --- | --- | --- | --- |
| **Its maker's words on the place** | **Our open frame breaks them today:** "moisture free, non-condensing and protected against fluid". First candidate only if the maker accepts a splash cover | Still to be found | No manual read |
| Strongest at | **Both musts, wiring** | Gas outlet, tight case, spread | Size |
| Made for | Vehicles, ships, off-grid | Ships and boats | Boats |
| **Outlet for a gas pipe** (must) | **Yes,** for an 80 mm pipe, at the rear end ([manual](https://s3.us-east-1.amazonaws.com/medusajs.cloud-data-prod-use1-20241127093450366600000001/ebc77ce6215f8f313ff%2Foffgridcentrum-6091628818836-mg-rs230-battery-51-2v-230ah-11-8-kwh-slp-handleiding-01KZ2SFKEY2J5ACW8B4D57CE2W.pdf) page 22) | **Yes,** valves on the back | **Missing** |
| **Runs alone at 48 V** (must) | **Yes, with the maker's control box** Master LV, sold separately (page 11) | **Still to be shown.** [Approval](https://approvalfinder.dnv.com/api/approval/document?id=TAE0000523) with a box of unknown size; brochure starts at two in a row | **Likely** by its [page](https://eptechnologies.dk/lv-solid-state/); no manual read |
| Fire does not spread to the next cell | "No thermal runaway propagation between cells", IEC 62619 test 7.3.3 (page 23). **No numbers, report not seen** | Approval says so, **no numbers** | **Missing.** The ship version passed |
| Listing an RV inspector expects (UL 1973 or 2054) | **Missing.** Lloyd's and inland ship approval, words differ on whether finished | **Missing.** The inspector would have to agree beforehand; no published case found (`floor-battery-rules.md`) | **Missing.** The same |
| Energy | **23.6 kWh** | 28.7 | 28.6 |
| Bare, kg. With everything: only once road, fire and this study agree | 190 | 224 | 204 |
| Lowest point, 300 mm asked | **284,** if the spread study agrees | 315 | 312 |
| Case, use in frost | Steel, IP65 ([data](https://downloads.mgenergysystems.eu/api/v1/resources/232f487f-84dd-46da-ac12-a6ba2c848fde?inline=true)); the manual wants a **moisture-free place**; -20 °C | IP67, -20 °C | Stainless steel, IP65, -10 °C |
| Public price | None; control box $849 for 400 A ([shop](https://bluemarine.com/products/mg-master-lv-24-48v)) | None found | None found |

**If no maker answers, none of the three can go under this house.** MG's words forbid the place, RoyPow needs a box nobody has published, EPT has no way out for the gas. **My pick to keep working on would then be RoyPow:** IP67, a gas outlet and a ship approval on spreading. What it lacks is a paper; what the others lack is part of the battery or the place.

- **MG for the wiring** (electrical study): on paper the best of the four. One control box a half; charging held to 69 A, load about 54; wired signals for charging, discharging and emergency stop; charging from 0 °C, no heater inside; the two boxes use 0.42 kWh a day; short circuit 3.1 to 6.6 kA. Against it: live leads up to the bay, a contactor in plus only, so we add one in minus, and the box's own manual could not be read, so how it latches and fails is unknown. **Aged and cold a half gives about 8.5 kWh, just what climate asks at +7 °C.**
- **MG's height is still to be solved.** With 40 mm of air over the guard, as the road study wants, it ends at 274 mm. With 10 instead of 20 mm of air above the fire floor it ends at 284, level with the axle tubes; the fire study allows that; the spread study confirms it for 30 minutes, if the fire floor touches the house floor nowhere, also when it shakes. With 30 instead of 40 mm over the guard it would be 294; the road study says yes, provisionally, until a simulation shows the guard moves less than 25 mm. A thinner fire floor is out: 41 mm hold 39 minutes at 800 °C by the fire study's sum, 21 mm only 12. The 6 mm over the battery cannot go: the spread study wants more air there, not less. The energy cannot grow: a third battery does not fit.
- **Reserve, Expion360 Edge, eight:** the only one with UL 1973, made for RVs, wiring data clearest, 24.6 kWh, 518 kg with its closed tray, $6,400 to $22,000. No gas outlet, no spread test. Eight in one layer do not fit; two layers of two a half do, 1,126 x 450 x 210 mm, but its closed tray leaves 4 mm of air instead of 20. **An open frame is not the vented compartment its manual asks for:** it lets air in, but also spray and stones, and the warranty leaves out road debris. It would need the closed box that the fire study turned down. Its switches close again by themselves after a short circuit, tries again every 60 seconds, so our contactor has to latch at the first trip. Between 0 and 10 °C it takes only 12 A of charging a battery, 48 a half, while up to 95 can come (electrical study).
- **What would settle it:** one report from MG and answers from RoyPow and EPT, [below](#what-only-a-maker-or-a-laboratory-can-answer).
- **"Solid state" on EPT's page** means less than it sounds: the approval of its ship version calls the cells **"semi-solid-state LFP"**, iron phosphate with much of the liquid replaced, not all.
- **Is it what electric vehicles use?** Iron phosphate, yes: over 55% of the batteries put into electric vehicles worldwide in 2025 ([IEA](https://iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries)), among them base versions of the Ford Mustang Mach-E and Rivian R1 ([InsideEVs](https://insideevs.com/news/784963/lfp-overtakes-nickel-battery-chemistry/)). In the US the share is low and falling (same IEA page). **No source ties any of them to a road car;** MG names electric vehicles as a use. A car's own battery runs at several hundred volts and does not suit a 48 V house. About 30 batteries for golf carts and small vehicles were read by the cooling study: none has a gas outlet or a spread test.

![The two places, seen from above and from the side](floor-pack-mg.svg)

![Drawing sheet: one half in cut](floor-pack-sheet.svg)

## MG RS230: what the manual says

Manual version 1.2 of 2024-11-08, printed page numbers. SOURCED; read as text, drawings of the maker not opened. **No other study has read it yet.**

| | Value | Where |
| --- | --- | --- |
| Size, weight | 653 x 389 x 288 mm, 95 kg | Data sheet |
| Use | "hybrid or electric vehicles, vessels, industrial machinery and solar off-grid applications" | Chapter 4 |
| Control box | "must be used in combination with a MG Master HV or MG Master LV"; up to 96 V with Master LV | Chapter 2, page 11 |
| **Master LV, 24 to 48 V** | 426 x 225 x 117 mm; 150 A 4.4 kg, 400 A 4.9 kg; main contactor and pre-charge inside; IP22, so indoors; -20 to 50 °C | [Its data](https://www.master-instruments.com.au/files/battery_information/mg_master_lv___technical_specifications_1.pdf) |
| Gas outlet | At the rear end with its own pressure relief, "to connect piping with an inner diameter of 80 mm"; flange kit MG3000473; drain at the lowest point, air nozzle to clear it | Pages 18, 22, 32, 33 |
| Power, data, cooling and flooding plugs | All at the front end | Page 17 |
| Spread | "has no thermal runaway propagation between cells as tested according to the IEC-EN62619 test 7.3.3" | Page 23 |
| Flooding system | Optional, 12 litres from a pressure tank; not in our weight | Pages 23, 30 |
| Way of mounting | Four brackets, M8 at 20 Nm; upright in every picture, no other position named; at most 22.5 degrees of lean while moving, longest side along the smallest lean | Pages 33, 36 |
| Lasting current | 230 A; 115 recommended, 69 with air alone. We allow 100; one inverter needs about 52, half the roof panels bring 55 (cooling study). **At our daily load** it stays within its limits outside Phoenix if the air under the house is not much warmer than the weather report. 100 A is not lasting in summer: a worn battery at 35 °C passes 45 °C after 1 to 1.5 hours (SIMULATED by the cooling study) | Data sheet |
| Charging | Stops at 0 and 45 °C, or 55 with the "performance" setting, which stays off | Page 51 |
| Use | Stops at -20 and 55 °C | Page 51 |
| Case | Steel, IP65; sensors for humidity and leaks inside | Data sheet, page 52 |
| **Place** | **"must be placed in a space that is moisture free, non-condensing and protected against fluid (water, oil etc.) ingress"** | Page 28 |
| Approval | Lloyd's and inland ships "in progress" in this version | Page 16 |

- **Our frame does not meet the words of page 28.** A splash cover, sheets on four sides that end below the battery with an open underside, would stop most spray and leave the gas its way out, for about 5 kg (ESTIMATED, not in the list). It stops neither mist nor dew, so "non-condensing" stays unmet outdoors. Only the maker can say whether the IP65 case is enough. It is on the question list, not sent.
- **The outlet end faces a rail,** so its pipe has about 390 mm of room instead of 20. The drawing still shows RoyPow's pipe.
- **Two control boxes, one a half,** belong in the power bay, 9.8 kg, with a second contactor of ours in the minus lead.

## If the pipe does not take the gas

Table of the fire study (CALCULATED, one rough rule, review still due). The mark is for lasting harm: 95 ppm over 10 minutes, scaled to 30 seconds. "Nobody" means no way out that we can show.

| Battery | Where the gas goes | Who can still get out |
| --- | --- | --- |
| RoyPow, pipe blocked at the top, folded or slipped | Second mouth at 3.6 m, if its membrane opens | Front door at the first alarm, still to be shown. Sun-side bed window 2 to 6 times over the mark |
| RoyPow, low run blocked | Weakest joint, **under the floor** | **Nobody.** One cell: bed windows 4 to 15 times over |
| **EPT, no outlet found** | **Under the floor, every time** | **Nobody.** So it is out for fire unless the maker offers an outlet |
| Expion360, one small cell | Under the floor | Bed windows under the mark, front door 1 to 2 times over |
| Expion360, fire through one whole battery | Under the floor | **Nobody.** 13 to 50 times over |

RoyPow's switch box, size not published, belongs to its line as a gap. **MG RS230 gets RoyPow's lines** (fire study, manual not opened there): blocked at the top, second mouth, sun-side bed window about 2 to 5 times over the mark; low run blocked, under the floor, nobody. Open: where its own relief opens if the pipe is blocked, and how many cells were set off in its test.

**These lines count one cell. The spread study says: plan for a whole battery, 16 cells.** By the fire study's rough sum one cell a minute stays under the mark from the high mouth; all within 30 seconds goes over the danger to life.

## The place: one half between the axle tubes, one behind the wheels

Both lie across the house. x from the inside of the front wall, mm. CALCULATED; crash, crest and fire distances from the road and fire studies.

| | Both ahead of the wheels | **Split (adopted, provisional)** |
| --- | --- | --- |
| Hitch share, at least 18.8% asked | 20.5% | **18.7 to 18.8%, just under what is asked** |
| Bed window from a leak below | 2.6 m | **3.7 and 4.9 m** |
| Front door | 0.7 m | About 1.1 m from the front half |
| Hit from the rear | Far away | From the battery to the body 616 mm, to the back of the guard bar 693; the rear tube to the bar 613. 580 asked: met on paper |
| Clears a road crest of | 16 degrees | **29 degrees** |
| Burning tire | One tire near a corner | **Tires on both sides of both halves: its weak point** |

- **Half A,** with its cross tubes: x 2,743 to 3,368, battery 2,823 to 3,288. Plumbing keeps x 3,370 to 3,650 for drains. **Half B:** 3,652 to 4,277, battery 3,732 to 4,197, so it stays ahead of the crash zone's start at 4,213; its rear tube does not. Its front tube is also the frame's cross-member, 80 x 60 x 4 steel with a frame joint at each end; the trailer study has to check it. **The crash check must show that guard bar and rails stop the blow within 616 mm.**
- **Under the axle tubes** 284 mm are free, less than under the battery's guard.
- **Hitch:** 18.0% to 18.2% with the axles at 5.63 m, **under the 18.8 asked.** Our sum has all belongings aboard and not the tank that moves ahead. **Trailer and weight have to settle the axle place.**
- **The frame gives way (trailer study, simulated, review still due):** no crossed flats any more, cross-members at x 2,533, and at 3,703 half B's front tube. The rear dirty tank moves to x 1,860 to 2,460, its drains run indoors.

## All batteries read

"Fits" means the bay with frame, 20 mm of moving air, and at least 300 mm above the road. Sizes and words SOURCED from makers' papers; whole weight and height CALCULATED.

| Battery | Size, mm | kWh / kg | Cells | Made for | Spread test | Gas outlet | Fits? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **EPT 48 V,** two ([page](https://eptechnologies.dk/lv-solid-state/)) | 810 x 425 x 250 | 28.6 / 204 | Semi-solid iron phosphate, 280 Ah by the ship version | Boats | Missing; [ship version passed](https://approvalfinder.dnv.com/api/approval/document?id=TAE000054J) | Missing | Yes, 312 mm |
| **RoyPow MBmax14.3H,** two ([DNV](https://approvalfinder.dnv.com/api/approval/document?id=TAE0000523), [brochure](https://www.roypow.com/uploads/ROYPOW-High-Volt-Marine-Battery-System-Brochure-Ver.-May-20-2025.pdf)) | 800 x 465 x 247 | 28.7 / 224 | Iron phosphate blocks, 280 Ah | Ships and boats | "No cell-to-cell propagation", no numbers | Yes, metal valves on the back | Yes, 315 mm |
| **Expion360 Edge 51.2 V 60 Ah,** eight ([manual](https://nomadicsupply.com/wp-content/uploads/2026/05/ex2-manual-48v-10-2-24.pdf), [shop](https://expion360.com/products/51-2v-60ah-ex2-edge-smarttalk-vhc)) | 558 x 450 x 105 | 24.6 / 243 | Iron phosphate, small round 26650 | **RVs** | Missing | Missing | No, 4 mm of air, and it needs a closed tray |
| **RoyPow S51150A-A,** four ([brochure](https://www.roypow.com/uploads/ROYPOW-LiFePO4-Batteries-for-Golf-Carts-Brochure-Ver.-September-02-2026.pdf)) | 800 x 360 x 218 | 30.7 / 260 | Iron phosphate | **Golf carts, low-speed and utility vehicles** | Missing | Missing | No, a half is 721 mm long |
| **RoyPow S51230L,** two (same) | 532 x 563 x 296 | 23.6 / 190 | Iron phosphate | **The same vehicles** | Missing | Missing | No, and 262 mm |
| **Vanguard Fi7.0L,** four ([page](https://www.vanguardpower.com/en-gb/batteries/lithium-ion-battery-packs/fixed-battery-packs/48v-7-0kwh-long-fixed-battery)) | 876 x 264 x 284 | 28 / not given | Not named; 58.8 V full points to a nickel type (our reading) | **Golf carts, mowers, small diggers** | "If one cell fails, it will not spread", no numbers | Missing | No, and 274 mm |
| **MG RS230,** two ([manual](https://s3.us-east-1.amazonaws.com/medusajs.cloud-data-prod-use1-20241127093450366600000001/ebc77ce6215f8f313ff%2Foffgridcentrum-6091628818836-mg-rs230-battery-51-2v-230ah-11-8-kwh-slp-handleiding-01KZ2SFKEY2J5ACW8B4D57CE2W.pdf), [data](https://downloads.mgenergysystems.eu/api/v1/resources/232f487f-84dd-46da-ac12-a6ba2c848fde?inline=true)) | 653 x 389 x 288 | 23.6 / 190 | Iron phosphate blocks, 230 Ah | **Electric vehicles,** ships, machines, off-grid | IEC 62619 test 7.3.3, no numbers | Yes, 80 mm | Not yet, 284 mm |
| Flash 51.2 V 210 Ah, two ([brochure](https://www.transfluid.eu/wp-content/uploads/2026/03/BELLMARINE_GB_02.2026_LQ.pdf)) | 630 x 605 x 281 | 21.4 / 224 | Iron phosphate blocks, 105 Ah | Boats, machines | [DNV: passed](https://www.transfluid.eu/wp-content/uploads/2024/05/TAE00003SJ-DNV-TA-Battery-Systems-extension-2_watermark.pdf) | Still to be found | No, and 276 mm |
| Victron SuperPack NG, six ([manual](https://www.victronenergy.com/upload/documents/Lithium_SuperPack_NG/219778-Lithium_SuperPack_NG-pdf-en.pdf)) | 871 x 198 x 173 | 30.7 / 246 | Iron phosphate | Brackets for vehicles | Missing for the pack | 3/4 inch thread | No, 147 mm too long |
| AllSpark chassis mount, six ([shop](https://www.offroadliving.com.au/products/batteries-chassis-underbody-lithium-batteries-allspark-chassis-mount-48v-100ah-lithium-battery)) | 550 x 300 x 200 | 30.7 / 308 | Iron phosphate, 100 Ah | **Hangs under vehicles** | Missing | Vent fitting | No; Australia only |
| **Epoch 48 V 150 Ah,** four, made to join two at most (manual read by the cooling study, `battery-vehicle-48v.md`) | 504 x 390 x 250, IP67, stainless steel | 30.7 / 244 | Iron phosphate, 150 Ah, how joined unstated | **Golf carts, neighborhood and utility vehicles,** $2,899 each, alone at 48 V | Missing | Missing, small vent "do not cover or seal it" | Along the road yes; terminals on top need about 20 to 30 mm more height; without the board on the guard that is just possible, but the frame would have to be about 1,000 wide. Single cells cannot be read, 40 kg more than EPT |

- **Way of lying:** no paper of RoyPow or EPT read here answers it for the batteries drawn; EPT's newer ship flyer says upright only. Upright is how both are drawn. Lying across the driving direction is mentioned by none.
- **Connectors, valves, bolts:** EPT names direct M10 cable connections; RoyPow has its valves on the back. **No drawing of either could be read, so "fits" means the outside shape only.** In particular, whether the pipe can reach RoyPow's valves inside 20 mm of air is open.
- **Lasting current of each half,** 100 A asked: MG 230 (69 recommended with air alone), EPT 220, RoyPow 100 or 140 (its papers disagree), Expion360 240 for four.

## How it is meant to be built

From the house floor down, mm: open air 20, fire floor 41, straps 6, battery 247 to 288, steel frame 4, moving air 40, guard 27. Lowest point 315 (RoyPow), 312 (EPT), 284 (MG, with less air above); 300 is the limit.

- **No gas-tight tray.** Gas that lights in a closed tray gives 2 to 4 bar; the lid drawn before was counted at 0.16. So the battery hangs in one open steel frame, 858 x 465 inside its stops, that takes MG, RoyPow or EPT with packers, and the pipe sits straight on its own valves. **The price: gas that leaks past the pipe comes out under the house, and the poison sum has to be made again for that.** EPT has nothing to put a pipe on.
- **What keeps things off the battery now:**
  - Water: its own case. RoyPow's IP67 means short dipping. **EPT's IP65 means spray only, so it does not meet the road study's wish for 1 m of water.** Plugs need their own cover.
  - Stones and jacks: a slotted steel plate with no fire board on it, on five steel posts under each cross tube, 40 mm below the frame. A 45 kN jack under a middle post asks 15.9 kNm of the tube, which is why its wall is 4 mm (road study, gate3/floor-pack-road f2b2e4c).
  - Gas on its way out: 0.32 m² beside the plate (0.29 to 0.38 by the spread study, because the cross tubes cross it), 0.10 in the slots, **and both ends of each bay open.** With 0.35 m² at each end the fire study counts about 0.04 bar for one cell, 0.27 with the ends shut. The high tubes drawn here leave 0.27 m², 0.24 with MG: about 0.05 to 0.06 bar, **enough for one cell** (fire study, by hand). About 30 litres of gas can stay under the fire floor, so no cable joint, plug or switch there. For all 16 cells it is still to be shown. So no cable, box or jacket in those ends, and the frame's end plates need large holes, still to be drawn. The drain outlets stand in one of them, in the shadow of the cross tube: allowed if nothing hangs lower than the tube, no joint sits over a battery and the part in the bay is metal.
  - Tire fire: board on the frame, not on the battery: 25 mm outside both rails with a skirt, 10 inside. **The underside is bare to flames.** **Open ahead of and behind each battery and 292 mm wide from below on each side. The gas needs that opening; a tire's flames can use it too. The road study does not reach the 60 minutes asked:** the rail holds 21 to 35 with fire gas inside.
  - Drips from above: the fire floor covers both bays, but its joints and a slope for water are still to be drawn. Low trays under the house's pumps failed the plumbing review.
- **Tubes high or low? Open on the numbers.** The road study's low version, tubes 336 to 416 mm above the road with the guard bolted under them, takes 143 kg for tubes, angles, frames, guard and rail shields; the high one drawn here takes 180, **37 kg more.** High ones meet the rail at half its height, so a side hit runs from rail to rail. Low ones touch only its lowest 21 mm; the rail would have to be held by the house floor as well, about half of the push, and that joint is still to be checked. MG does not fit over low tubes.
- **Fire floor:** steel, two microporous boards of 20 with staggered joints, steel, rail to rail over both bays, hung on the rails and held down against about 4 kN a bay if gas lights below it, no screw over the battery. **The 20 mm of open air lie above it, towards the house floor.** The gap is closed towards the front door by a steel angle. Its long sides have steel mesh and a strip of 30 x 4 mm that must swell to at least 5 times its thickness to shut the 20 mm (ASSUMED; no product chosen, none tested).
- **How long the fire floor holds: no minutes can be promised yet** (spread study 2a737e8, SIMULATED or by hand). The air above it hardly moves, so its sum gives 52 to 60 °C at the house floor after 30 minutes and 156 to 207 after 60. Not in that sum:
  1. The aluminium rails end 0.5 mm under the house floor, behind 10 mm of board: a way round the fire floor. **Still to be solved.**
  2. Between the halves the house floor was bare round the drains. **The fire floor now runs in one piece over both halves,** x 2,630 to 4,277; collars round the drain pipes are still to be drawn.
  3. If half the gas burns, or one cell fails every 10 seconds, its underside passes 1,000 °C, where the sum ends.
  4. Hot gas can collect under it, still to be calculated. Holes for pipe and cables at its edge have to be closed, still to be drawn.
- **The 6 mm over the battery are too little in the worst case:** with moving air one failed 280 Ah cell stays alone up to 40 °C and takes others at 45. 18 mm of moving air over the lid would just hold 45; EPT then ends at 300 mm, RoyPow at 303, MG at 272. **We plan with all 16 cells anyway.**
- **Air or board round the battery?** Settled for spread: **free air at the battery, board only on the frame.** Board wrapped round it turns one failed cell into a whole battery in the spread study's model. **The price is weather** (cooling study, SIMULATED, under review): the battery follows the outdoor temperature within about 6 hours. So no lowest forecast under the maker's limit, -10 °C for EPT and -20 for RoyPow and MG, on the day before and during the stay; charging only above 3 °C at the cells; highest forecast 35 °C, charging stops at 42 °C in the cells. **Phoenix from June to September is out,** 49 °C, MG 50. No cooling loop, as long as the air under the parked house is at most about 3 K warmer than the weather report; at 8 K Atlanta fails too. **So room for a loop stays free until that is measured.** MG has its own path for cooling water. Heater pads of 400 W a half, only with outside power. A winter cover only with nobody inside.
- **Mounts:** two steel tubes 80 x 60 x 4 of strength 700 a half, bolted from rail to rail, one ahead of the battery and one behind it; the frame's end plates join them. With one end loose at 20 g along the road 321 of 700 N/mm², lowest frequency 38 Hz, 30 asked, guard and posts counted (the anchor study gets 25 along the road without help from the frame). One end gives the rail up to 16 kN along and 13 across. **A push from the side now goes through the tubes from rail to rail, past the battery, so nothing has to fold.** For that each tube end has to touch the rail web over a thin plastic plate, **no gap.** **The side push is still to be shown:** the rail's 7.4 mm web bends at about 51 kN a tube, 24 near a weld, where 100 are asked (anchor study). The short arms drawn before are given up: the reviewer showed that the frame could not hold them.
- **Read by the anchor study** (`open-frame-hanging-review.md`, by hand). Braking, potholes and one lost bolt are no problem on paper. **Still to be solved:**
  1. No second hold: battery, frame and guard hang on the same four tube ends. A steel hook or strap at each end has to rest on something other than the web bolts.
  2. Rail angles in steel, not aluminium, which goes first in a tire fire.
  3. Pad plates on both webs at every tube end, then a simulation of rail and tube.
  4. A jack under the middle bends the tube by about 14 mm and presses the battery into the fire floor, 6 mm above it. After any jack mark nobody sleeps there before the fire floor has been looked at.
  5. Joints between frame and tubes, still to be drawn. Slots in the guard at most 12 mm wide, so that no bolt gets through.
- **Along the road** steel stops hold the battery, 22 kN at 20 g, not the straps. Whether a maker allows stops at the case and carrying it at both ends is a question to them. Frame, bolts and angles are still to be checked, and the rails stay aluminium.
- **Gas pipes:** one for each half, 80 mm inside and 82 outside because MG's manual asks for the inner size, never joined, 1.0 mm wall in the low run and 0.6 in the riser, under the cross tubes and the guard bar, up at the sun-side rear corner, 718 mm from the glass door's opening, 3.7 m from front door and bath window, 6 m from the bed windows, to 1.5 m above the panels. The top folds for the road; a switch shows at the bed whether it is up. Jacket: about 77 °C outside at 300 °C gas, 109 at 500. Where they cross behind the bar, 0.45 to 0.55 m above the road and 220 mm beside the rear steps, they need a cover. Gaps now 12 mm under the cross tubes, 14 under the guard bar and 4 behind it. **On MG:** flange kit MG3000473, a steel bellows of 100 mm, a clamp on the battery's frame within 150 mm, the air nozzle right behind the flange, a drip collar over both (gas study). **A slope for water is still to be drawn:** 20 mm a metre need 79 mm for the long pipe, which fits only if the axle tubes end at z 386 instead of 436; the trailer study is asked.
- **A pipe that blocks at night:** a second mouth on the same riser at about 3.6 m behind a membrane at 4 kPa, and a blow test that repeats itself through the night. The low mouth is for emergencies only: about 2 to 6 times the poison mark at the sun-side bed window for one large cell (fire study). A blocked low run is found by the blow test only.
- **Fuse at the battery itself,** 150 A for each half, with a clamp and a service plug that can be reached from outside. **Plus and minus go up into the power bay on the door side, past the edge of the fire floor and never through it or beside the gas pipe;** each in its own insulating pipe, and where they enter the house in a gas-tight steel sleeve with a seal that swells in heat, because a plastic pipe alone would be a chimney; contactors, pre-charge and measuring sit there (electrical study). The box on the rear wall is gone. Frost and charge-heat switches stop only the chargers.
- **Limits from the rules study** (`changes-against-rules.md`): main fuse within 457 mm of where the battery joins the house's wiring, in its own tight case that a hand can reach (RV low-voltage standard 2020; the 2025 edition is unread). **Reach under the floor is still to be shown:** the guard or a hatch has to allow it. Both tail lamps need a free place at one height, as far back as pipes and climate unit; the riser hides a lamp on the sun side from the side view. The guard bar's lower edge is at the legal most of 560 mm, so the bare pipes under it have 14 mm and no room for a jacket. Joint and lever of the folding pipe stay within the jacket's width.
- **Water contacts** at the lowest point of each guard, wired to both sirens; a broken wire counts as wet.

## What it weighs

CALCULATED; everything but the batteries ASSUMED or from sister studies. Each part by itself: `sim/floor-pack/results.txt`. **More than half of the weight is not battery:** about 140 kg only hang it, because a bare battery without a tray needs its own tubes, stops and frame.

| kg, both halves | MG RS230 | RoyPow | EPT | Expion360, closed tray |
| --- | --- | --- | --- | --- |
| Batteries | 190 | 224 | 204 | 243 |
| Hanging: cross tubes, rail angles, frames | 140 | 140 | 140 | 144 |
| Guard with its hangers | 50 | 50 | 50 | 50 |
| Fire floor under the house | 49 | 49 | 49 | 49 |
| Fire shields on the rails | 19 | 19 | 19 | 19 |
| Gas pipes with second mouths | 43 | 43 | 43 | 42 |
| Jackets on the pipes | 6 | 6 | 6 | 6 |
| Cables, fuses, contactors | 38 | 50 | 30 | 30 |
| Heater pads | 2 | 2 | 2 | 2 |
| Warning in the cab | 2 | 2 | 2 | 2 |
| **Together, at least** | **539** | **586** | **546** | **589** |

**Draft: not to be quoted before road, fire and this study agree.**

- **Not in it:** MG's flooding system and a splash cover, covers for plugs and low pipes, sensors, the pump for the blow test. RoyPow's two boxes are a guess of 10 kg each, their size is not published.
- **The open frame saves nothing** against the closed tray, once cross tubes, stops and end plates are counted.
- **Against the plan:** version 3 with all 270 kg of belongings aboard is 5,659 kg, about 403 of them for the battery in several lines (375 battery, 12 heating and stone guard, and by assumption half of 33 for fire barrier and doors). With this battery it is 5,795 to 5,842 kg against 5,670, **over.** With the owner's plan of carrying 209 kg elsewhere the weight study gets 5,571 kg for a battery of 455 kg, so about 5,655 to 5,702 here. That figure is being renewed; no margin is promised.
- **Target 400 kg (coordinator): not reached, and each reading adds parts.** Two batteries, fire floor, pipes and wiring alone make about 328 kg with MG; what hangs and guards them has to be under 100 to get there. What could still go, ESTIMATED by hand:

| Saving | kg | Needs |
| --- | --- | --- |
| **Low cross tubes with the guard bolted on** (not with MG) | **37** | Road and trailer: the rail held by the house floor in a side hit |
| Rail angles only as high as the bolts need | 5 | Trailer study |
| End plates of the frames 3 mm with holes | 5 | Our own check |

- **Aluminium cross tubes: no.** At the size that fits, 80 x 60 x 5, they save 10 to 11 kg but shake at about 26 Hz, 30 asked, and are lost in minutes in a tire fire.
- Earlier figures between 347 and 495 kg were too low, because parts were missing.

## Ways out in a battery fire (fire study)

Everybody leaves at the first alarm. In bed: the bed windows. In front and in the bath: front door, then bath window. **At the rear: forward over both halves, or the glass door, which is not the first way. People there have no two ways that share nothing, so this is still to be solved.** Both halves count as one fire.

## What is still to be shown

1. That a fire in one cell stays there, for any of these batteries.
2. That the gas goes up the pipe, and what a leak under the open frame does to people. One 280 Ah cell gives 14 to 32 g of hydrogen fluoride (ordinary liquid).
3. What the outlet above the roof does in a fast burst. By the gas study neither large nor middle cells pass our mark.
4. That shield, fire floor and frame hold in a real fire.
5. That a maker allows a towed house, salt, this frame and this way of lying.
6. **That live leads from battery to power bay are good enough to sleep over.** For drawing and bench they are; better would be sealed contactors at the battery, if a maker proves them (electrical study).
7. That the trailer's new frame is strong enough; its simulation still needs a review.

## What only a maker or a laboratory can answer

Best value first. **All of it needs the owner's yes. Costs ASSUMED unless a source is named.**

| | Question | Who | Likely cost |
| --- | --- | --- | --- |
| 0 | Test report 7.3.3: how many cells set off, what counted as passed, gas amounts and seconds. Where does the relief open if the pipe is blocked, what is the air nozzle for; use under a towed house in an open frame: is IP65 enough, or IP65 with a splash cover that is open below, although the manual wants a moisture-free place? Way of mounting, the manual of Master LV, price | MG | $0 |
| 1 | One battery alone at 48 V: with which box, how large, can each cell be read? Drawing with valves and plugs. May it be carried at both ends, with stops at the case? | RoyPow | $0 |
| 2 | A manual. Is there a version with a gas outlet, and does the ship version's fire test cover the 48 V one? Built-in switch, pre-charge, fuse size and what it can break, cell data and signals? | EPT | $0 |
| 3 | Fire test in numbers: cells set off, litres, seconds, poison, pressure at the valve | Both | $0 if they share it |
| 4 | Judgement of gas, distances and sleeping above it | Fire engineer | $3,000 to 10,000 |
| 5 | Would you accept this battery without a UL listing, on which papers? | Inspector | $0 to 500 |
| 6 | Do you offer a sealed contactor inside the battery, and what does it do in gas that can burn? | All | $0 |
| 6b | Towing, salt, way of lying, price | Both | $0 |
| 7 | One battery set off, gas and spread measured | Laboratory | $15,000 to 40,000 ([module test](https://sunlithenergy.com/ul-9540a-test-method-battery-energy-storage/)) |
| 8 | Frame, pipe, shield and fire floor with one battery set off | Laboratory | $25,000 to 60,000 for a comparable unit test (same source); ours may cost more |
| 9 | Mounts, stamped | Engineer | $2,000 to 6,000 |

## Checks

- `python sim/floor-pack/pack.py` writes `results.txt`; `sheet.py` and `sketch.py` draw; `tests/test_floor_pack.py`: 21 passed.
- Hitch: pipes, box, cables and rail shields at their own places, the rest at the middle of the two bays; the moved tank is not in the sum.
- Sister studies, most still to be reviewed: `floor-pack-fire-review.md`, `battery-spread.md`, `floor-battery-duct.md`, `floor-battery-rules.md`, `battery-floor-heat.md`, `ICD-14-floor-battery.md`.
- Two separate reviews, 12 and 10 findings, and the fire study's reading are worked in. The second found the short arms and the unheld guard. The cross tubes that replace them were read by the anchor study, whose findings are listed above and not all solved.
