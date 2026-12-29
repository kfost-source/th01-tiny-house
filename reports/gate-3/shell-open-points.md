# Shell: open points after house draft 12

2026-12-28, design stage. Loads by hand and by simulation, pull tests are planned ([DEC-083](../../decisions/DEC-083.md)). It continues [the page on the outdoor units](../gate-2/shell-rear-units.md) and wins where the two differ. House axes in mm: x from the front wall, y from the sun wall, z from the floor. An engineer checks all of it before a build. Kurt's computer still needs a copy.

**In short**

- **The new pipe holes hold,** seven round ones and one slot, one of them in the roof, each with a glass-fibre sleeve glued to foam and both skins.
- **The wall foam behind the hardest bolt of the outdoor units came to 1.02 of our own limit in the 45 m/s storm.** A block of stronger foam there brings it to about 0.8.
- **With one post open in that storm the steel posts yielded** (235 MPa against about 205). With walls of 3 mm they reach 199, under yield. **Small spots at the edges of the holes beside the stubs' welds go over their yield, by the model already on the road: 114 MPa, 105 is yield** (101 with the older posts). The shaker test has to judge them.
- **The units' own feet are still unproven,** because the makers' papers are silent. **Until a trial shows them, travelling with the units mounted stays forbidden,** as it already is for the welds. Straps over the units were tried on paper and left: they slow a fall and let the unit slide.
- **The garden's 25 L tank hangs on the walls;** its spreader in the floor is dropped, four plates in the walls take its place.
- **The bar for the rinse bag, rail B with the garden rack, and the cupboard FP-14 with 40 kg have their fixings.** The first two need a block of stronger foam over the garden window; the cupboard's bolts move.
- **Folded steps, crates and the air exchanger's two cuts are counted (section 4b).** The step's stops hold on the ring plates, two new rings fit at x 4,575, both cuts hold with a lower upper edge on the far wall. **Interior has since drawn a stop for the crates; it holds on paper (section 4d).** The garden rack's rear bolts and the dosing machine's mount hold too (section 4c).
- **Weight: 6.1 kg in,** the steps' stops and the crates' rings in interior's list. The garden floor's 26.9 kg are booked already.

## 1. Holes for pipes

`sim/deck-shell/floor_holes.py`: the whole shell on its frame, every road and storm case, glue whole and gone, SIMULATED on cells of 100 mm without the hole. At a bare round hole the skin's stress is three times as high and the foam's shear twice (by hand).

| Hole | Place | Cut | Skin at the edge, share of 75 MPa | Foam beside a bare hole, share of the allowed half strength |
| --- | --- | --- | --- | --- |
| Heater's drain, floor | **67/1,690** (65 asked) | **50** (45 asked) | 0.53 | 0.83 |
| Heater's second way, D7, floor | 440/1,667 | 42 | 0.46 | 0.42 |
| **Front tank's two vents, one slot,** floor | x 519 to 611, y 1,569 to 1,611 | **92 x 42, ends round** | 0.61 | 0.69 |
| Tank's overflow up, floor | 4,330/500 | **42** (36 asked) | 0.56 | 0.66 |
| Tank's overflow down, floor | 4,330/180 | **42** (36 asked) | 0.84 | 0.51 |
| Rooms unit's own drain, floor | 4,440/110 | 35, pipe of 25 | 0.59 | 0.41 |
| Frost drains, floor | 4,560/110 | 60 | 0.59 | 0.41 |
| Tank's vent, roof | 4,376/104 | 42 | 0.23 | 0.09 |

**Rules for all of them**

- **Round, cut with a hole saw, edges smooth.** A sleeve of glass fibre, wall 3, as long as the panel is thick, glued to the foam all round and to both skins. It is far stiffer than the foam it replaces, and it keeps water out of the foam. **The sleeve goes in before the pipe.**
- **The front tank's vents share one slot.** Plumbing asked for two holes of 38 or 42 at x 540 and 590, y 1,590. They stand 50 apart, so only 8 to 12 of floor would stay between them, and that thin web would crack first. One oval sleeve, 92 x 42 outside and 86 x 36 inside, passes both pipes of 32 at their places with 2 all round. The hole asked before at 600/1,667 goes.
- **Why 42:** the pipe is 32 outside; a sleeve of 42 by 36 leaves 2 all round for soft sealant. Plumbing's newest pipe for the heater is 40 outside: a cut of 50 with a sleeve of 50 by 44 passes it, 2 farther to the rear so that the cut stays clear of the corner angle. The frame has nothing there.
- Room beside them: the heater's hole begins 2 from the inside corner angle (x 40) and ends 28 before the front dirty tank (x 120). **Two floor plates have to make room for it:** the stair wall's (FP-44, x 100, y 1,623) is cut to y 1,563 to 1,655, 92 in place of 120, for 0.9 kN about 1.7 allowed (by share of its area); the water heater's (FP-32, x 160, y 1,750) begins at x 112 in place of 100, for 0.7 kN. The overflow's first hole begins 7 from floor plate 3 (x 4,302); its second ends 49 before the rail's flange (y 250). At least 70 of whole floor stay between any two holes.
- **Dosing machine's rear foot, plate 3 of 4 mm, all pulls at once:** foam 0.53 with and without the overflow's holes on the 30 mm mesh, about 0.7 with the 1.30 that thin plates ask on a coarser one. The old drain's hole in plate 3 stays closed, because drain D5 is gone.
- **Roof panel 4 may begin at y 160.** It ends at 2,214, 9 before the roof's edge angle. Its glued strips move with it. The vent's flange, 80 across, lies on bare roof skin, y 64 to 144, 16 before the panel.
- **The trailer agrees to the floor holes (2026-12-28), by the frame's file, geometry only.** 67/1,690 with a cut of 50 ends 48 before the nearest bolt heads; 4,330/500 is free. **Condition at 4,330/180, because the rear leg stands beside it: below the floor's underside only x 4,312 to 4,348, y 162 to 198 may be used.** So the sleeve of 42 ends flush with the underside, and only the 32 mm pipe goes on.

## 2. Outdoor units: posts and studs

**Posts are now stainless tube 20 x 3** in place of 20 x 2. Outside nothing changes, so trays, collars and the holes in the arms stay.

| Posts | 20 x 2 | 20 x 3 |
| --- | --- | --- |
| Highest stress on the road, any wall bolt open | 133 MPa | 113 |
| Storm of 45 m/s, all posts in place | 126 | 103 |
| **Storm with one post open, more than SAF-08 asks; yield about 205 (ASSUMED grade 304)** | **235** | **199** |
| Edge of the arm's hole, road / storm with a post open; 240 is yield | 172 / 222 | 174 / 241 |
| Edge of the stub's hole near its weld, 105 is yield; road / storm / storm with a post open | 101 / 136 / 240 | 114 / 146 / 258 |

The stiffer post hands a little more to the holes. **The stub's edge goes from 101 to 114 MPa on the road, over the 105 beside a weld,** and the arm's edge in the storm with a post open to 241, where 240 is yield. These are peaks at one edge; averaged over the section the stub stays under 40, so a small spot bends once and passes its load on. The stress there swings an eighth more, and a weld's life falls with about its third power: roughly a third shorter (by hand).  **The shaker test PT-55 looks at this edge first.** A stub of 4 mm was tried and gave no clear gain in the model. **So the rule stays: cross bolts are looked at before every drive, posts, arms and stubs after every storm.**

**Stud at each foot.** Climate's joint stays as it is in [climate-draft12.md](climate-draft12.md), section 2: low nut M8 with glue in the thread **and a split pin through the stud over the nut,** sleeve 2 shorter, 10 Nm to begin with. Shell adds only what stops the stud from turning in the post:

- Stud M8, stainless class 70, screwed into the post's plug (25 long) **after all welding is done, because welding would halve the strength of its cold-worked steel.** Then a spring pin of 3 mm, stainless, goes across through post, plug and stud, 20 below the post's top, flush on both sides so that it passes the tray's collar. The thread has handed over its pull there.
- **The pin is hidden once the tray is on** (its collar ends at z 317 and 982, the pin sits at 310 and 975). So a line of paint across nut and stud shows any turning, and the pin itself is looked at whenever a post is out. A new stud means unit and post out, pin driven through.
- **Low nut: strong enough.** 12.8 kN by its class. Tightening gives 5 to 8.3 kN, the pull 1.1 at most: 0.73 of it at the hardest.
- Sideways the squeezed sleeve carries 8.5 Nm at the least tightening; 8.1 come in the storm with all posts, 9.8 with one open. If it opens, the stud alone takes the storm at 0.72 of its yield, 0.89 with a post open.

**Feet of the units, the open point.** Asked of one foot: 1.4 kN down, 1.1 up, 0.7 sideways. The makers' papers say nothing about it.

- **Straps over the lid, tried on paper and left.** With torn feet the storm pushes a unit sideways with 0.86 kN and rubber holds about 0.1 of it. The unit slides off its posts before the straps are tight. They would also cross the fan and press on the tray's foam rim.
- **So the rule: until one unit has passed the trial of tray-fit.md, section 5 (pull at one foot, then hours of shaking), travelling with mounted units is forbidden.** The house then travels before they are mounted, or stays parked. The same condition already stands for the welds (PT-55).
- **Parked it is open as well:** the storm of 45 m/s asks 0.65 kN up of one foot, 1.02 with a post open. Until the trial, **nobody stays within 3 m of the units once 15 m/s are forecast** (distance ASSUMED), the same wind that already sends everybody out. The rear door leads past them, so people leave by the side door, and before that wind.

## 3. Outdoor units: wall

**Half a pad at the lowest bolt, y 1,671, z 60: yes, as CAD drew it.** The upright, from z 35, stands on the edge angle up to z 60 and on the pad, z 60 to 90, above it. Bolt at 10 kN: 5 MPa on both together, 10 if one half carried all of it. Pad of glass-fibre sheet, 40 wide, 2.0 thick or as the angle measures, set in sealant. The bolt's hole cuts a half circle of 4.5 from the angle's edge, 60 wide: file it round.

**Stronger foam behind the two upper bolts at the corner** (y 2,125, z 480 and 760), `wall.py`, only the piece of wall round them, SIMULATED. It gives 0.81 as the whole wall does.

| Way, storm of 45 m/s | kg | 30 mm mesh | 20 mm mesh |
| --- | --- | --- | --- |
| As before: plate 120 x 200 x 5, plain foam | | 0.81 | |
| Plate 160 x 230 x 6 | +0.3 | 0.68 | |
| **Plate as before, block of PVC foam of 80 kg/m³ behind it** | **+0.7** | **0.60 in the block, 0.27 in the plain foam** | **0.63 / 0.29** (shorter block, top bolt alone) |

- **With the check plate's 1.12 and the house's own load about 0.8,** where 1.02 stood before. With one wall bolt open as well, more than SAF-08 asks, about 1.0 with everything counted, 1.44 before (the second reader's run of this block with both bolts: 0.88 before the 1.12).
- **Block: y 1,960 to 2,146, z 360 to 940, full depth of the foam,** glued on all sides. It is the foam of the garden floor's strip, so one sheet serves both. Its strength (1.0 MPa pull, 0.9 shear) is ASSUMED: sheet and sample first.
- On the road the plates at the wall's foot stay as they were, at most 0.94 with the house's load. The other top bolt pulls with 1.09 kN in the storm; its plate of 120 x 160 stands away from the corner.
- The pull test of a corner plate (PT-56, 2.4 kN) now needs a sample with this block.

## 4. Plates in walls and floor

All behind the **inner** skin, with threaded bushes flush with it, loads by hand (`small_parts.py`), one bolt open, 3 g with 1.5 and the tank full although it rides empty.

| For | Wall | Plate, mm | Bolts M6 | Hardest pull on a bolt | Allowed |
| --- | --- | --- | --- | --- | --- |
| Garden tank, ledge | sun | x 4,410 to 4,630, z 870 to 945, 3 thick | four, z 908 | 0.28 kN | 1.2 |
| Garden tank, front rail | rear | y 181 to 281, z 862 to 962, 4 thick | two, y 231, z 887 and 937 | 0.19; parked with the tie gone 0.42 | 1.2 |
| Garden tank, tie and first strap strip, one piece | sun | x 4,397 to 4,477, z 1,000 to 1,370, 3 thick | tie x 4,427, z 1,225 and 1,275; straps x 4,445, z 1,020, 1,160, 1,350 | 0.30 | 1.2 |
| Garden tank, second strap strip | sun | x 4,590 to 4,630, z 1,000 to 1,370, 3 thick | x 4,610, same heights | 0.07 | 1.2 |
| **Rinse bag's bar** | sun, over the garden window | x 2,860 to 3,040, z 2,305 to 2,395, 4 thick | two, x 2,900 and 3,000, z 2,345 | 0.40 full, 0.43 on the road, 1.24 in the trial with 100 kg | trial at 0.47 of the allowed, with the block below |
| **Rail B and the rack's end frame, one plate** | sun | **x 3,085** to 3,235, z 2,305 to 2,425, 5 thick | rail B x 3,129 and 3,209, z 2,394; **rack x 3,117, z 2,335,** straight through its upright | rack 1.4, rail 0.2 | 0.57 to 0.61 of the allowed, with the block below |
| **Rack's lower bolt, vine gutter** | sun, under the window | **x 3,000 to 3,235, z 590 to 790, 5 thick** | rack x 3,117, z 690; gutter x 3,050, z 705 | 2.7 | 0.8 to 0.9, section 4c |
| **Dosing machine's two shoes** | sun | **x 3,135 to 3,385 and 4,042 to 4,292, z 190 to 530, 5 thick** | four M8 each, x 3,233 and 3,287, 4,140 and 4,194, z 306 and 383 | 1.46, one of four open | 0.9, section 4c |
| **Water treatment, strips 1 and 2** | sun | x 4,410 to 4,630, z 740 to 820 and 600 to 680, 3 thick | **x 4,440 and 4,600 at most,** z 780 and 640 | 0.64 | 0.97 of the allowed |
| Water treatment, strips 3 and 4 | sun | same x, z 450 to 530 and 190 to 270, 3 thick | same x, z 490 and 230 | 0.22 | 0.5 and 0.4 of the allowed |
| Water treatment, rear | rear | y 80 to 230, z 440 to 570, 4 thick | four, y 120 and 190, z 480 and 530 | 0.46 | 0.7 of the allowed |

- **Water treatment: yes to all five plates, with the rear bolts at x 4,600.** At x 4,610 a bolt stands 20 from the plate's end and strips 1 and 2 go to 1.1 to 1.2, **over the limit;** higher strips (100, 110), 4 mm sheet or one large plate leave that as it is, only the distance to the end helps. `sim/fixings/water_plates.py`, all neighbours pulling at once, both bolts of a strip at the full load, 1.12 for the model in it. SIMULATED. The garden tank's ledge plate stays at 0.6, the dosing machine's rear shoe at 0.86 with its 5 mm plate. The old vessel plates at x 3,310 and 3,550 go. Weight: 0.8 kg.
- **Block of the stronger foam over the garden window's rear end: x 2,850 to 3,300, z 2,300 to 2,440, full depth.** Both plates sit in it. In plain foam rack and rail use 1.47 of the allowed at the hole's corner. `garden_floor.py "over the garden"`, 20 mm mesh, SIMULATED; for the mesh add about a tenth, which puts the prying case at its limit: garden has since put the bolt straight through the upright, so it pulls 1.4 kN without prying.
- **Garden tank:** the places are garden's newest (branch gate3/garden-tank-stand, 10 mm off the sun wall). **CAD draws tank and plates only once garden's 3D check of that stand has passed.**
- The 1.2 comes from a plate of 80 x 80 x 4 (`sim/fixings/results.txt`); the thinner and longer ones here are taken as equal to it (ASSUMED), with loads a third of it or less.
- **Garden tank's strap at x 4,445, z 1,160 and the tie's bolts at x 4,427** stand 65 apart or more. The plates end at x 4,630, before the inside angle (x 4,636). The outdoor units' plates are 1.3 m away.
- **Rinse bag:** the bar may bear at most 50 off the wall, and its own wall plate stands at z 2,320 to 2,370. Yes to the two inserts 45 above the window's hole.
- **Rail B:** its end plate covers z 2,364 to 2,424 and so the rack's old bolt. The rack's bolt goes down to z 2,335. Above z 2,400 the end plate stands on the inside angle: 2 mm of packing below it. Climate's condition stays: the strip above the garden's rear end is closed round the rail, and the slot at z 612 to 674 keeps 430 cm² free.
- **Entrance cupboard FP-14 with 40 kg inside and 16 of its own: 1.72 kN, only 1.45 allowed at its old places,** because the bath ladder's plate lies 5 beside it (`fixing_points.py`). **Its bolts move to x 1,335 and 1,535, same heights: 1.75 kN of 1.80.** The list has counted 40 kg all along.
- **Folded steps, 100 kg with everything on them. Rings: yes. Stops: drawn by interior, counted in section 4b.** The four load rings FP-59 move to **x 2,440 and 3,884, y 1,090 and 1,420,** plates as listed. There 4.05 kN are allowed; a ring gets 3.9 if one ring is open and all act as one stiff body, 1.5 with one strap lost. The new places also end the front ring's clash with floor plates 1 and 2. Rings lie flush, as they stand in the way out.
- **The two straps run lengthwise and almost upright, so they hold the packet down and hardly stop it from sliding.** SAF-08 asks for **1.2 kN lengthwise and 0.74 kN sideways,** with 11 mm of room to the garden's foot and the refrigerator. **Interior has drawn two stop bars for that,** bolted into the rings' plates; section 4b counts them. With them the steps weigh 60 kg and the crates ride behind them. SAF-08 stays unmet there until the pull test.

## 4b. Stop bars, crates' rings and the exchanger's cuts

Interior's page `reports/gate-2/plan-5-places.md` (gate2/plan-5-places 3a2c6977) and climate's larger slots (gate3/climate-leak-paper 2f2bdfe3) asked for these.

**Rings.** `sim/fixings/aisle_rings.py`: loads by hand (CALCULATED), foam and skins by model (SIMULATED, 30 mm). Steps 60 kg, crates 50 kg, 1.5 in every load, any one ring open. The floor carries the push downward, so only the upward pull counts here.

| Asked | Answer | Upward on the hardest ring, kN | Left for tightening the straps, all on one ring |
| --- | --- | --- | --- |
| Stop bar in front, 0.74 more | **Yes** | 1.17 + 0.74 = 1.91 of 4.05 | 2.1 |
| Stop bar at the rear, 0.76 more, and the crates' straps on the same rings | **Yes** | 1.64 + 0.76 = 2.40 of 4.05 | **1.6, two straps share it** |
| 2.1 along the floor on the plate's M8 | **Yes** | glue between plate and skin 0.19 MPa; the bolts thread into the plate's own bushes | |
| New rings at x 4,610 (**struck out on 2026-12-29: the crates leave, and their plate would meet the rear beam of 4i**) | **No:** the plate would end at x 4,690, the wall begins at 4,676, its inside angle at 4,636. **Yes at x 4,575,** y 1,090 and 1,420, in plates x 4,470 to 4,630, 25 off their middle | 0.98 of 2.5 | 1.5 |

- **Straps are tightened by hand to at most 0.7 kN each** (70 kg of pull). A ratchet reaches several times that and would use up the rear ring alone. Interior chooses a strap with a buckle pulled by hand, or one that shows its tension.
- Counted the older, harder way, 4 g downward taken as if it pulled, the rear ring gets 4.04 of 4.05 kN, with nothing left for tightening.
- **The model reads low:** one ring at 5.3 kN, full load by the table, gives 0.78 of the foam's allowed stress. Against that 0.78, the rear ring at 4.04 uses 0.62, the front one at 3.07 uses 0.47. A new ring at 4.0 uses 0.97, so its limit is 3.2, and 2.5 with its neighbour beside it.
- **New rings:** plates 160 x 160 x 8, y as the rings, all flush. A ring's cup is 60 wide, x 4,545 to 4,605; the crates end at x 4,544. **Crates 5 forward, x 3,945 to 4,539,** gives room and still clears the stop's foot (x 3,944).
- **The strap across the crates has no place on these four rings,** which lie under the crates. Interior names its own points, then shell counts them.
- **Those straps hold the crates down and leave them free to slide: SAF-08 asks for 0.59 kN forward, 0.37 rearward and sideways.** Forward they would lean on the folded steps' rear bar, which is sized for the steps alone. **Interior draws a stop for the crates.** The glass door is 132 behind them.

**Two cuts in the side walls.** `sim/deck-shell/air_cuts.py`: whole shell on its frame, every road and storm case, glue whole and gone, cells of 100 mm and smaller at the cuts, SIMULATED. Both skins and the foam are taken out over the whole cut, more than the ducts need.

| Cut, final | x | z | Skin beside it, of 75 MPa | Foam's shear beside it, of 0.10 MPa |
| --- | --- | --- | --- | --- |
| **Outlet, sun wall: yes as asked, larger** | 50 to 190 | **1,980 to 2,250** | 14 (12 without the cut) | 0.014 |
| **Intake, far wall: yes up to z 2,395 only** | **90 to 310** | **2,215 to 2,395** | 55 (26 without) | 0.059 |

- **Slots in the outer skin:** outlet z 1,980 to 2,110, intake z 2,215 to 2,325: climate's 130 and 110 high, both top edges 25 lower than before.
- **Why the far cut stops at z 2,395:** from z 2,400 the inside angle glues the roof to the wall. A cut to 2,440 holds in the model (50 MPa), and it would open that glue joint over 250 mm at a corner where rain and wind work. **So the flat duct comes in 31 lower and 30 farther forward: x 90 to 310, z 2,299 to 2,395 at the wall.**
- **50 mm of wall stay between intake and the hood's opening (x 360), the hardest spot.** One cell across it reads 40 MPa, three cells 55 at the lower corner, and a sharper look would read more. **So a strip of glass fibre 2 thick is glued on the inner skin there, x 310 to 360, z 2,190 to 2,395,** beside its 0.8 (its help is left out of the figures). If interior has the room, x 60 to 280 is kinder: 32 in place of 40 MPa on the same coarse cells.
- The hood flap's frame and the box's glue share those 50 mm: 25 for each. CAD checks it.
- The rest of the shell stays as it was: against the same cells without cuts, with all glue gone, bed windows, door and hatch keep their figures within 0.02, the bath window goes from 2.58 to 2.46. The lowest anywhere is the bed window on the sun side, 1.61 with all glue gone, the same with and without the cuts; coarser cells give 2.0 there.
- **How to build it:** corners rounded, 20 or more; a glass-fibre box 2 thick in each cut, glued to foam and both skins, so wet air stays out of the foam; its floor falls outward. The inner skin is cut only where a duct comes in, the outer only at the slot. The old holes (sun x 860 to 1,010, far x 120 to 340 at z 2,355) go.
- **Weight:** two boxes 0.85, glue 0.2, foam out 0.3: +0.7 kg. Interior's 2.1 kg for the new rings and plates cover the plates' 1.1.

## 4c. Garden rack's rear bolts and the dosing machine's mount

Asked by garden (gate3/garden-tank-stand 5755752c, [its page](garden-draft12.md), section 6) and by the machine's holder (gate3/machine-hold a5ed6229, DEC-089). `sim/fixings/garden_wall.py`, SIMULATED with every neighbour pulling too. The wall's lower edge over the wheel cover (z 172, x under 4,153) counts as free.

The model reads low by about 12%, as in `shell-rear-units.md`, so the last column has **1.12 in it.**

| Asked | Answer | Model | **With 1.12** |
| --- | --- | --- | --- |
| Rack, upper plate from x 3,085, bolt at x 3,117 | **Yes.** It ends 5 above the window's hole, inside the stronger foam; the hole is in the run | 0.57 to 0.61, garden 0.66 | **0.74** |
| Rack, new lower plate x 3,000 to 3,235, z 590 to 790 | **Yes.** It ends 10 below the hole, in the run | 0.70 to 0.74 | **0.83** |
| Dosing machine's wall plates, 1.5 kN on one screw with one of four open | **Yes, as 250 x 340 x 5, z 190 to 530,** middles x 3,260 and 4,167. The holder drew 370, z 178 to 548; 340 keeps 18 to the wall's lower edge and 60 to the rack's plate | 0.76 to 0.80 | **0.90** |
| Each foot 3.4 kN, sum of its screws, up to 2.9 on one of them (first asked: 3.1 and 2.6) | **Yes, with plate 3 of 6 mm. These are the limits** | front 0.70; rear 0.62 | **0.78; 0.69** |
| The same with plate 3 of 4 mm, already at 3.1 and 2.6 | **Unmet: plate 3 goes back to 6 mm** | rear 0.96 | **1.08** |

- With every garden pull at once the strip of stronger foam under the drinking tank is the hardest place of plate 2: 0.75, 0.84 with 1.12. Plate 3 ends 7 beside the overflow's hole (4,330/500), and that hole is in the runs.
- Along the wall (by hand): a shoe's 2.9 kN puts 0.03 MPa on its plate's glue and 7 MPa in the skin, the rack's 1.78 kN 0.04 and 6.
- **The limit is a plate's, so 2.4 kN a screw is withdrawn here.** Wall: 1.6 kN on one screw (1.46 in the runs gives 0.90, the rest by proportion) with 1.0 on two others at once, straight out. Floor: 2.9 on one screw, 3.4 on a foot.
- **The tray rail (z 543) stands in the way:** its 120 plate would reach up to z 603, 13 into the rack's lower plate. **Its last plate becomes x 2,990 to 3,110, z 485 to 585, bolt at x 3,050, z 530.** Counted with 0.73 kN. Garden agrees (1d37fa42): six bolts at x 1,640, 1,922, 2,204, 2,486, 2,768 and 3,050, all z 530; plan 4's places go.
- **Side wall 1's two bolts (garden 883a126a), M6, 0.17 kN each: yes.** x 3,188, z 750 goes into the rack's lower plate, which keeps its 0.83 (0.70 on 14 mm cells with and without it). x 3,188, z 1,180 gets its own plate, x 3,138 to 3,238, z 1,130 to 1,230, 3 thick, 0.08 kg, 38 beside the window's hole; its load is a seventh of what such a plate holds (1.2 kN, by the table). Both bushes are closed at the bottom and sealed under the head, so gas stays out of the foam.
- Rack, tray rail and front shoe pull together in the runs.
- `garden/floor_points.py` and `garden_floor.py` now hold 3.4 kN a foot; the drawing's rules still pass: 6.0 of 6.3 kN with the glass front's rear post, 7.12 of 7.3 there with the tray's foot as well. **That corner is now full.**
- **Leak tray's two keepers and drip strip on the wheel cover (gate3/machine-hold 609c2e44): yes, glued only.** Near y 208 to 265, x 3,255 to 4,125 (ff5f3af4). **When the machine rolls in over the cover, each wheel stands on an aluminium strip 80 wide or more,** 1.5 thick at least: 0.1 of the foam's allowed 0.15 MPa (by hand). The lid is 40 of plain foam under 0.8 of glass fibre, so every screw or hole there is forbidden. The tray with 7.8 L presses about 35 N on each hook, 0.01 MPa on the foam of 0.30 (by hand). **The hooks carry the tray only: nobody stands or sets the machine down on them.** Keepers need a glued foot of 40 x 40 or more, skin sanded, epoxy. The thin bead along the cover's other edges: yes, on top of the finished inside angles, about 5 high, open only toward the tray.
- Weight: rack's lower plate 0.63, upper 0.03, plate 3 0.5: +1.2 kg. The shoes' plates stand in DEC-089's 2.58 kg and lose 0.2.

## 4d. Crates and steps tied down as interior drew them

Interior's page `reports/gate-2/steps-on-and-off.md` (gate2/plan-5-places 018b0330). `sim/fixings/aisle_loads.py`, CALCULATED: steps (60 kg taken, 43 now) and crates (66.5 kg) as two stiff bodies, straps tightened to 0.6 kN that only pull, bars and floor that only push, 1 of play, floor without friction. One strap, loop or ring open in turn. The bars' stiffness is a hand sum (290 N/mm at an end); webbing and corners are ASSUMED. Webbing, bars and corners were run at half and twice, play at 0 and 3.

| Pull on the hardest ring plate, straps, loops and stop together, kN | One load at a time | **All together at 60%** | Allowed |
| --- | --- | --- | --- |
| x 2,440 | 1.2 to 1.4 | 1.0 | 4.05 |
| **x 3,884** | **2.2 to 2.7** | **1.7 to 1.8** | 4.05 |
| x 4,575 | 1.4 to 1.5 | 0.9 to 1.0 | 2.5 |

- **The rings and plates hold on paper.** Interior's 3.6 kN by hand adds a strap's tightening on top of its load; in the model the load first uses the tightening up.
- **All together at 60% is milder than one at a time everywhere,** so the bar's 1.47 beside a weld stays its lowest factor, 1.5 already in the load.
- **One strap of a cross lost, 3 g bump: the load rolls about the other strap.** One side of the crates lifts by 17 mm (9 to 34 by the webbing; 26, up to 49, with a whole ring open), the steps by 28 (15 to 55). The corners of the stops, 95 high, still catch both. **The crates' top leans 28 sideways (15 to 54), the steps' 6 (4 to 11, and 6 are free to the refrigerator, 5 to the garden's foot).** So in that one case the steps may touch their neighbours; every strap is checked before every drive; **the third strap of section 4e ends the case of a lost strap.** The blow on landing is still without a sum, for the pull test and the shaking trial.
- **This counts crates and what lies on them as one body. The rail posts lie at y 870 to 1,065, beside the straps' y 1,090 to 1,420, and hang on the belt alone:** 0.3 kN upward for 9.7 kg. **So the belt goes round crates and load together, and there are two of it,** one at each end. Interior draws them.
- **What lies on the crates, 34 kg, ends 10 before the rear wall.** With one loop of a pair lost it moves about 7 mm rearward in 0.5 g, 14 in softer webbing (by hand). **Interior ends it 20 or more before the wall, or puts a pad there.**
- **SAF-08 stays unmet in the aisle until the pull test.**

## 4e. Glass door's stay, and a third strap over crates and steps

Interior's round of d06ae4a8 (`reports/gate-2/steps-on-and-off.md`). `sim/fixings/door_stay.py`, SIMULATED; shares with 1.12 in them, as in 4c.

**The stay's eye on the rear wall: yes, 80 nearer to the door and 25 higher.** At the drawn place, y 360, one bolt would sit behind the battery's gas pipes (y 110 to 320, 28 off the wall) and under the frame's bar up the rear wall (middle y 323). At y 420 the lever is shorter, so the load grows from 3.0 to **3.6 kN out of or into the wall, 2.9 along it,** 1.5 in both (CALCULATED from interior's 890 N at the leaf's edge).

| Part | Size and place |
| --- | --- |
| Eye and bolts | eye at **y 420, z 80** (917 over the road), 280 from the hinge line; two M8 stainless **through the wall at y 375 and 465, z 80,** nuts that lock, 2.6 kN on the harder one |
| **Plate inside** | aluminium **240 x 160 x 6, y 300 to 540, z 0 to 160,** glued between inner skin and foam when the panel is made; the floor's inside angle is glued over it. Heads sunk flush |
| Foot outside | aluminium 110 x 60 x 5, y 365 to 475, glued and sealed to the skin; carries the 2.9 kN along the wall: 0.44 MPa on its glue |
| Sleeves | aluminium 14 x 2 round each bolt, from foot to plate, glued in. They hand a push inward to the plate; the foot alone would crush the foam |

- **Used: 0.86 to 0.92 of our limit.** Thicker plates bring nothing more. A plate that begins above the inside angle, at z 45, fails (1.8 and more at the smaller load).
- **The eye's middle stands at most 25 off the wall.** The foot stays flat on the skin, beside the frame's bar: that bar may reach to y 360 at most (its width is open, CAD has yet to draw it).
- **Interior draws the bars again:** 448 long in place of 488 with 4.6 kN in it, the slide starts 168 from the hinge line, the short bar 177. Then the leaf's rail and stop.
- Weight: plate 0.62, foot 0.09, bolts and sleeves 0.18: **+0.9 kg.**

**The crates' landing blow: the floor is over our limit.** 15 to 20 kN on one long edge of the heap use 1.25 to 1.67 of it, in the foam's shear behind the edge, about 0.6 to 0.8 of the foam's full strength. The pressure under the mat (0.13 MPa) is inside its limit; the bending of the floor between the rails decides. A real blow is shorter than this standing load, while finer cells read higher (1.00, then 1.12 before the correction). **So: over the limit, by how much is still open.**

**So the third strap comes: one over the crates and one over the steps,** the same webbing, straight along y 1,090 on the rings that are there.

| | Two straps, one lost | **Three straps, one lost** |
| --- | --- | --- |
| Lift of the crates in a 3 g bump | 9 to 34 mm | **0** |
| Lift of the steps | 15 to 55 mm | **0** |
| Hardest ring, x 3,884, with its stop | 2.2 to 2.7 kN | 2.8 to 3.0 of 4.05 kN |

- The steps need it as much: 43 kg on narrow plastic blocks land harder than crates on a mat.
- The mat stays. Weight: **+1.2 kg** for the two straps, in interior's list.
- **Unmet: a whole ring plate torn out.** Then all straps on it go at once, a load still lifts 13 to 55 mm, and the floor sees that blow. The stops' corners reach 95 up, so they should still catch it (by height only). The rings carry 1.36 times their load or more, and their pull test decides.

## 4f. Outdoor units moved toward the sun side

The units stood 53 too wide for the road. **60 toward the sun side, climate's figure: yes from the rear wall.** `sim/rear-units/units_moved.py`, bolts CALCULATED, wall SIMULATED at 30 mm mesh, 1.12 in the shares.

| | Before | Now |
| --- | --- | --- |
| Posts under the feet, y | 1,671 and 2,169 | 1,611 and 2,109 |
| **Uprights and bolts, y** (z 60, 480, 760 stay) | 1,671 and 2,125 | **1,655 and 2,109** |
| Post straight through its arm / in the stub | door side / corner | corner / door side: the mirror image |
| Hardest pull, road / storm | 0.91 / 1.16 kN | the same |
| Wall at the upper two bolts, storm, near / corner upright | about 0.8 at the corner | 0.45 / 0.43 |

- Plates move 16 with the bolts; those at the corner still end at y 2,144. Ending at 2,128 they would use 0.56 in place of 0.43. The foam block y 1,960 to 2,146 stays. No weight changes.
- The list's hole "pipes to the rear unit", y 1,520 to 1,600, z 250 to 330, is an old line: climate's holes are at y 2,020, 600 and 1,851. Holes are left out of the wall's model: keep 20 or more to a plate.
- Any other shift: corner upright under its post, the other 454 beside it.

## 4g. The lighter house in wind (DEC-094)

**Wet 10 and six straps at 15 stand. Dry 13.5 stands only in air of -5 °C or warmer; in deep cold it is 13.** That was so with the older weight too, the cold case had been left out. With two asleep 117 kg less, 5,083 kg; at the lightest, water low and belongings out, 37 less: 4,578 lived in, 4,383 empty. `sim/ground-anchors/lighter.py`, the older runs' model in steps of 0.1 m/s, 1 degree of slope. CALCULATED, quasi-static.

| Real gust, m/s | Limit | Before, -5 °C | Now, -5 °C | **Now, -20 °C** |
| --- | --- | --- | --- | --- |
| Own front legs and chocked wheels, 1.5 kept, wet (grip 0.2): empty / lived in / two asleep | 10 | 10.5 / 10.7 / 11.2 | 10.5 / 10.6 / 11.1 | **10.2 / 10.3 / 10.8** |
| The same, dry (0.4) | 13.5 | 13.6 / 13.8 / 14.5 | 13.5 / 13.8 / 14.4 | **13.1 / 13.4 / 14.0** |
| Six straps, one gone, 1.3, wet: empty / lived in | 15 | - / 16.5 | - / 16.4 | **15.7 / 16.0** (empty before 15.8) |

- **Please use 13 for dry ground, all year.** Less the 7 for a wrong forecast that still gives the 6 m/s on the anchors page. The lighter house itself costs about 0.1 m/s.
- With the weight 20 higher and 21% of it on the front, as the new design has it, the legs hold 0.8 to 1.2 more. That stays out of the limits until the house is weighed.
- **The bans stay: nobody sleeps aboard without six tested anchors (SAF-17).**

## 4h. The two folding steps (DEC-094)

Interior's steps, `reports/gate-2/quick-steps.md` on gate2/plan-5-places (486db8f9). `sim/fixings/step_pivots.py`, SIMULATED, loads with 1.5 on top of interior's: 16.5 kN outward with the handrail's push and 4.5 down on the worse pivot, a third of it on the other; 1.12 for the model in the shares.

> **2026-12-29: the front part is on hold.** Interior now goes for a front step that folds away under the floor and hangs on the trailer's frame, which takes these loads out of the floor. The figures below stay as the reason; build and draw nothing at the front from them. The rear part counts.

**Front pivots: yes for one person. For two at once the floor is over our limit as drawn, 1.1 to 1.25. One change cures it: the seat on the frame 70 lower, z -370 in place of -300.** The pull at the pivot then falls by a fifth, to about 1.0 of our limit at most.

| Plate behind the floor's inner skin, two people | Share of our limit |
| --- | --- |
| Interior's 80 x 200 x 6 | 1.5, **fails** |
| 120 x 200 x 5 | 1.3 to 1.4, **fails** |
| **160 x 240 x 5 a side, y 1,866 to 2,106, middle x 1,160 and 1,826; pivot's cheeks on it** | **1.1; 1.25 if the side wall holds in place of the rail's glue** |
| Larger plates, stronger foam, a glass-fibre strip along the door's edge | no better |

- **What 1.25 means:** the foam would break at about 2.4 times two people of 2 kN with the push at the handrail; interior asks 2.5.
- **Weak spot: the foam at the corner of the door's hole, x 1,050 and 1,936, y 2,116,** and in front of the plate. The skin uses 0.3, the plate's glue 0.43 of 1.0 MPa.
- **From floor to frame** all of it, 22 kN with 1.5, goes through the glue on the rail: about 0.4 MPa over 1.2 m. With that glue torn the 24 bolts of brackets a and b, right at the pivots, carry 0.9 kN each sideways; 1.3 is the most they see in the storm (by hand).
- **Slots: yes.** Counted 40 wide and cut right through at both pivots, more than drawn. Line them with 1.5 of glass fibre, glued to both skins; they may end no nearer than 80 to the door hole's corners.
- **Spring brackets, 1.5 kN: yes, but x 1,098 and 1,925 lie inside the door's opening** (x 1,040 to 1,946). The brackets have to reach in from the wall beside it: plates 120 x 160 x 4 behind the inner skin, x 900 to 1,020 and 1,966 to 2,086, z 160 to 320. Load along the wall, glue 0.2 MPa with the lever, by hand.
- **Catches when folded, 0.17 kN; rear catches and handle, 0.12 kN: yes,** M6 in plates of 80 x 80 x 4. At the rear wall beside the hole's far edge (22 off) 1 kN would be the limit.
- **Weight in the shell: 1.7 kg** (two floor plates 1.04, spring plates 0.4, rear and catches 0.25).
- **Handrails or treads on the walls: only as interior has it.** A step held by the floor alone fails at 8.7 kN a bolt, and a handrail on the rear wall beside the units fails at 1.3 of our limit (`step_places.py`): so frame, guard bar and seats carry.

**For interior to change:**

1. Seat of the front step at z -370.
2. **The rear handrail, y 1,505, now stands in the outdoor units:** they moved 60 toward the sun side and begin at y 1,500.
3. Spring brackets as above. The extinguisher (FP-54, x 2,045, z 800 and 1,050) and the stair's handrail (FP-47, x 930, z 1,194) stand beside the door too: keep the front catches clear of both.

**Trailer** counts the lower seat's arms and the twist of 2.4 kNm in the guard bar. Until the load tests nobody relies on either step; today's flights count.

## 4i. Steps that turn over into the house (interior's form E)

Interior's flights (`quick-steps.md` and `quick-steps-parts.md` at 5fde5a52): pivots 125 above the floor, front y 2,076, rear x 4,616. Loads, two people of 2 kN on one edge **and** 890 N at the handrail at once: front 8.1 along the floor and 3.2 down, rear 9.0 and 3.6, 0.9 across on both; 1.5 on top of all. `sim/fixings/step_solid.py`, SIMULATED on a 30 mm mesh; shares with 1.12 in them.

**The floor alone fails at both doors, 5.6 to 8 times over the limit. With a hidden beam under each pedestal, a strut glued through the floor down to the frame and a block of stronger foam round each strut it holds on paper: 0.97 of our limit at the front, 0.94 at the rear, about 10 kg in all.**

**This is the third drawing.** A separate reader refused the first (beams 31 beside the plates) and the second (bolts too wide for a beam of 50, inner ends in the way of frame bolts). **The third works these findings in; its author alone has read it.**

| Part, each side | Front | Rear |
| --- | --- | --- |
| **Beam:** aluminium tube **80 wide, 50 high, walls 4,** right under the inner skin, glued in when the panel is made, free of welds; at most 65 and 84 N/mm² with its bolt holes, 160 allowed | **middle x 1,274,** y 1,720 to 2,115; **middle x 1,822,** y 1,735 to 2,115 (a frame bolt stands at 1,824/1,718) | **middle y 929 and 1,350,** x 4,150 to 4,662 |
| **Strut through the floor:** glass-fibre tube, 50 across, walls 6, glued to both skins and the foam | y 2,065 to 2,115, down to the frame's arm | x 4,622 to 4,662, down to the last cross-member (x 4,612 to 4,714) |
| **Stronger foam** (80 kg/m³), whole depth | 220 wide, y 1,900 to 2,170 | 200 wide, x 4,530 to 4,730 |
| **Foot** between beam and inner skin | aluminium 140 x 180 x 5, y 1,935 to 2,115 | none |
| **Inner end** | M10 with a sleeve through the beam into the frame's bracket, 4.3 kN: x 1,274 two, in the holes 1,247 and 1,297/1,746; x 1,822 one, in 1,824/1,753 | plate 140 x 160 x 6 under the skin, x 4,100 to 4,260, y 868 to 1,008 and 1,280 to 1,420; 3.3 kN lift |
| **Pedestal's bolts,** M10, two in a row and **50 apart across,** into an aluminium bar 60 x 12 inside the beam | **y 1,940 and 2,090** | **x 4,492 and 4,642** |
| Pull of the inner row; push of the outer; hardest bolt | 9.7; 14.5; 6.5 kN | 10.3; 15.7; 6.8 kN |
| **Slot for the plate over the sill** | from y 2,128 outward, x 1,259 to 1,289 and 1,807 to 1,837 | **from x 4,671,** y 914 to 944 and 1,335 to 1,365 |

| Share of our limit (half of the foam's strength) | Front | Rear |
| --- | --- | --- |
| **As drawn** | **0.97** | **0.94** |
| Nobody on the sill | 0.85 | 0.91 |
| Plain foam instead of the blocks: **over** | 1.02 | 1.09 |
| Frame half as stiff: **over at the front** | **1.12** | 0.98 |
| Struts without any hold on the frame: **over, about 0.6 of the foam's strength** | 1.31 | 1.23 |
| Person on 300 x 80 of the sill in place of 300 x 140: **over at the front** | 1.07 | 0.98 |

- **Door's sill plate has to spread a foot over 300 x 140,** 140 of it outward to inward.
- **What does not lie under the 5 or 6 mm plate** is packed with glass-fibre strip, so the beam lies level.
- **Loads for the frame: 9.1 kN down at each front strut, 8.7 at each rear one, 1.5 in them,** as if the floor carried nothing. The model reads less, 2.7 and 3.3, because the floor shares.
- **On the road at 1 g** a tight strut carries 0.15 to 0.25 kN at the front and 0.5 at the rear.
- **The slots** are reckoned as cut through the whole floor; they are 60 deep. Corners round, lined with glass fibre, liner glued to the inner skin.
- **Lying flights on the road,** 0.7 kN up a flight, 0.35 on one catch: yes, a glued plate 80 x 80 x 4 each; interior's 120 x 120 is larger.
- **Weight, by hand:** beams 4.8, bars 1.6, blocks 1.2, struts 1.1, inner plates 0.7, feet 0.7: about 10.

**Interior's four questions (5fde5a52)**

1. **Pivots 31 further in: yes,** with the beams above. **Condition: the pedestal's base moves 50 inward over the pivot,** so that it reaches from 50 outside to 190 inside: front y 1,886 to 2,126, rear x 4,426 to 4,666, bolts as in the table. As drawn, its outer row stands past the beam's end and the base covers the slot.
2. **Spring posts: yes by hand, for the floor.** A jammed spring (4.3 kN, 0.67 kNm) gives about 4.5 kN on a pedestal bolt, 6.8 with 1.5: as much as two people. The fifth bolt goes on the beam's middle, y 1,900 and x 4,440. **The widened base itself is still open:** its sum belongs to the pedestal.
3. **Rings for the canisters: stop at x 4,230 to 4,630, y 240 to 540.** The drinking tank's overflow pipe comes up through the floor at 4,330/500 and runs across at z 185 to 195 to 4,330/180, right through that place. Free of it is x 4,360 to 4,630. Two canisters pull at most about 1 kN on a ring (by hand, one strap alone); a plate as for the other rings allows 2.5. **Next: interior gives a new place, then the plate is run.**
4. **Front stay: yes,** as below.

**Asked of the trailer: arms in line with the plates, x 1,274 and 1,822** (drawn at 1,243 and 1,853), and its sum for 9.1 down at y 2,090 together with the push at the arm's end.

**Front leaf's stay: yes at x 782, z 80.** Bar 4.9 kN: 3.9 out of or into the wall, 3.0 along it. The same parts as at the glass door (4e): plate aluminium **240 x 160 x 6, x 662 to 902, z 0 to 160,** two M8 through the wall at **x 737 and 827, z 80,** foot 110 x 60 x 5 outside, sleeves 14 x 2. Used 0.92. **+0.9 kg.**

## 4j. Garden's own way out through the sun wall

Plumbing's `garden-water-out.md` (3223b6e9). **Yes, at the asked place:** round cut 40 at x 1,586, z 392, and a pocket in the outer skin 110 x 110 (x 1,531 to 1,641, z 337 to 447), 60 deep. `sim/fixings/garden_outlet.py`.

- The wall carries at most 6 N/mm² there in every road and storm case, glue whole or gone (`garden_outlet.py house`); four times that at the pocket's corners, 75 allowed. **Corners round with 20.**
- The garden rail's bolt at 1,640/530 uses 0.33 with the pocket, 0.32 without. Between its plate and the pocket stay 23: keep them.
- **Pocket lined with a glass-fibre pan 2 thick, flange 20 all round glued to the outer skin,** its back glued to the foam, the sleeve 36 glued into the pan and the inner skin. A person at the hose, 300 N with 1.5: 0.07 of 0.15 N/mm² (by hand). Behind the pan 75 of foam stay, so the place is a colder spot; the pan's lower edge drains outward.
- About +0.3 kg with pan and sleeve, less the foam.

## 4k. Indoor units on the rear wall

The upper corner screws of the fixing list lie in climate's new pipe holes. **The screws give way, the holes stay.** The maker's mounting plate is still unread, so the wall gets **strips** (climate's proposal), aluminium 100 high and 3 thick, glued behind the inner skin:

| | Door side unit | Sun side unit |
| --- | --- | --- |
| Upper strip, z 2,180 to 2,280 | y 1,437 to 2,066 | y 80 to 709 |
| Lower strip, z 2,020 to 2,120 | y 1,437 to 1,960 | y 80 to 540 |

One unit pulls about 0.6 kN out of the upper row (10.8 kg, 3 g and 0.8 g, 1.5 on top, by hand). **Two screws 200 apart, each with the whole 0.6: 0.52 of our limit** (`garden_outlet.py strips`). Screws M5 in blind nuts, at least 25 from a strip's edge. +1.8 kg against 1.3 for single plates. **Screw places stay open until the real plate or its drawing is in hand, before the rear panel is closed.**

## 5. Weight, line by line

CALCULATED from sizes unless marked.

| Part | kg | Line it belongs to |
| --- | --- | --- |
| Eight posts 20 x 3 in place of 20 x 2 | +0.4 | outdoor units' uprights, 8.4 |
| Block of stronger foam behind the two upper bolts, less the plain foam | +0.7 | the same |
| Studs and pins in place of bolts | 0 | the same |
| **Outdoor units' mount, new sum** | **9.5** | 8.4 before |
| Eight sleeves in floor and roof, one of them oval | +0.9 | hard points |
| Four plates and 14 bushes for the garden's tank | +0.7 | hard points |
| Plate for the rinse bag's bar | +0.2 | hard points |
| Block of stronger foam over the garden window | +0.4 | hard points |
| Shared plate for rail B and the rack, 0.21, in place of two single ones | 0 | hard points |
| Rings FP-59 and cupboard FP-14 moved | 0 | |
| Boxes in the exchanger's two cuts, less foam | +0.7 | hard points |
| Rack's lower plate 0.63, upper plate 0.03, floor plate 3 of 6 mm 0.5 | +1.2 | hard points; garden floor |
| Glass door's stay: plate, foot, bolts, sleeves | +0.9 | rear door |
| Stops for the folded steps; two rings and plates for the crates | in interior's list | interior |
| Folding steps' hidden beams, 4i, 10.0 (DEC-097 has booked 5.2) | +4.8 | steps |
| Front leaf's stay, 4i | +0.9 | front door |
| Garden's outlet, pan and sleeve, 4j | +0.3 | hard points |
| Strips for the indoor units, 1.8 in place of 1.3, 4k | +0.5 | hard points |
| **All without the last four, DEC-083** | **+6.1** | |
| **The last four** | **+6.5** | |

**Garden floor plates before plate 3 went back to 6 mm: 26.9 kg as drawn with bushes and strip** against 25.4 in shell's older sum. Revision 28 booked the 26.9, so nothing is left to book. **The garden's and the bar's plates may already hide in the 42 kg for hard points (ASSUMED there):** shared numbers decides.

## 6. Lists

- **CAD:** sleeves and holes of section 1 (as in its table, with the slot), plate 3 without the drain's hole, roof panel 4 from y 160; posts 20 x 3, plug with stud, pin, low nut; both foam blocks; half pad as drawn; plates of section 4 (the garden tank's four wait for garden's 3D check); FP-14 and FP-59 at their new places, FP-32 and FP-44 cut.
- **CAD and interior, from section 4e:** the stay's eye at y 420, z 80 with plate, foot and sleeves; a third strap over crates and one over the steps.
- **CAD, from section 4c:** rack's two plates, tray rail's last plate, dosing machine's wall plates 250 x 340, middles x 3,260 and 4,167, z 360, floor plate 3 of 6 mm.
- **CAD and interior, from section 4b:** outlet cut x 50 to 190, z 1,980 to 2,250; intake cut x 90 to 310, z 2,215 to 2,395; strip of glass fibre beside the intake; new rings x 4,575 struck out (4i); crates 5 forward.
- **Climate:** your foot joint stays, the post brings a pinned stud; travel with mounted units only after the feet's trial.
- **Plumbing:** holes 42 for pipes of 32; the front tank's two vents through one slot; heater's drain at x 67 in place of 65, cut 50.
- **Garden:** four plates; rack's bolts at x 3,117, z 690 and 2,335; the tray rail's last plate (section 4c); rail B's packing.
- **Interior:** bar's lever at most 50; two belts round crates and load, what lies on the crates ends 20 or more before the rear wall, straps tightened to 0.6 kN at most; cupboard's bolts at x 1,335 and 1,535.
- **Trailer:** overflow's second hole at 4,330/180, cut 42, and the heater's hole at 67/1,690, cut 50.
- **Fixing list (`interfaces/fixing-points.yaml`):** FP-03's rear points x 3,595 become x 3,117, z 690 (2.7 kN) and x 3,117, z 2,335 (1.4 kN); side wall 1, FP-41, moves to x 3,188, z 750 (in the rack's plate) and 1,180, its floor heads FP-77 to x 3,184, y 355 and 450; the rail FP-01 moves to garden's six new bolts, z 530; dosing machine's wall shoes to section 4c's places; the glass door's stay, rear wall, y 375 and 465, z 80, plate 240 x 160 x 6, 2.62 kN on the harder bolt; two new rings at x 4,575, y 1,090 and 1,420, plate floor 160 with its middle at x 4,550, 2.5 kN with tightening; FP-59 with 4.0 kN, tightening in it; the holes of exchanger outlet and bed air intake at section 4b's places; the plates of section 4 as new lines, FP-14 and FP-59 to their new places; FP-32 and FP-44 cut beside the heater's hole; FP-06's old point at x 4,596 goes, it meets the garden tank's strip and garden's rack page has that shelf end at x 4,190.
- **Shared numbers:** the table of section 5; PT-56 with the foam block; a trial of one unit's feet beside PT-55, as a condition for travelling with mounted units. Open and unmet stay: SAF-08 until the pull tests, the welds' long life (PT-55), the units' feet.

## 7. Files

`sim/deck-shell/floor_holes.py`, `air_cuts.py`, `sim/fixings/aisle_rings.py`, `garden_wall.py`, `aisle_loads.py`, `door_stay.py`, `sim/rear-units/small_parts.py`, `unit_arms.py`, `unit_posts.py`, `wall.py`, `sim/fixings/garden_floor.py`, results beside them, `tests/test_rear_units.py`. All runs were made in the cloud.

## 8. Readers

First version: refused by a fresh separate reader with ten findings: straps that cannot hold a unit, a weld that softens the stud, the middle wall bolt left out of the foam run, FP-14 over its plate, folded steps free to slide, the stub's edge over yield on the road, the rack's prying bolt, the garden stand's own stop sign, one floor hole left out, small wording. All ten are worked in above. Second version, another fresh reader: refused until three points were mended (a nut lock that climate had already struck out, two floor plates under the heater's hole, a pin called visible that a tray hides), and six smaller ones. They asked for places and words, no new simulation, and are worked in; **these last mends are read by their author only,** and so are the two openings over the front dirty tank, added after that.

Section 4b: a further fresh reader accepted it with seven mends (strap tension, a ring under the crates, a finer run beside the intake and smaller ones). All are worked in, with new runs for the ring and the wall, **read by their author only.**

Sections 4c and 4d: another fresh reader accepted with eight mends (shoe bolts 6 mm off, stiffness of the bars, the model's low reading, movement sideways, the posts beside the straps and smaller ones). All are worked in with new runs, **read by their author only.**

Section 4e: a fresh reader accepted with five mends (a bolt behind the gas pipes, the frame's bar, unlike cases in the strap table, the mat, the size of the blow). All are worked in, the eye with new runs, **read by their author only.**

Water plates and sections 4f to 4h: a fresh reader sent 4g back (deep cold was missing) and accepted the rest with mends (door frame plates against the fixing list, loads without a script, the old pipe hole). Worked in; 4h is new since, with interior's own sizes. **The mends and 4h are read by their author only.**

Sections 4i to 4k: a fresh reader accepted the front stay, 4j and 4k with small mends and refused 4i's first drawing; another refused its second. **All mends and the third drawing of 4i are read by their author only.**

## 9. Next tasks, for whoever picks this up (project paused 2026-12-29)

In this order:

1. **A fresh separate reader for section 4i,** third drawing: `step_solid.py`, results in `results-step-solid.txt`. One finer run each (`python sim/fixings/step_solid.py 22 "as drawn"`, about 5 GB of memory, one at a time).
2. **Trailer:** front arms to x 1,274 and 1,822, sum for 9.1 kN down; the give of arm and last cross-member from a model of the frame. A frame half as stiff as ASSUMED puts the front at 1.12.
3. **Interior:** pedestal's base 50 inward, sum of the widened base, new place for the canisters; then shell sizes their two ring plates.
4. **Climate:** wall strips for the indoor units (4k) are provisional until the maker's plate or its drawing is in hand, before the rear panel is closed.
5. **Shared numbers:** weights of section 5, last four lines, and the places of sections 4i to 4k into the fixing list; panels stay unordered until that list is empty.
6. **CAD:** lists of section 6, beams, struts, slots and foam blocks of 4i, pocket of 4j.
7. **Real tests:** PT-55 (outdoor units' mount), PT-56 (foam block), pull tests for SAF-08. All stay unmet until then.
