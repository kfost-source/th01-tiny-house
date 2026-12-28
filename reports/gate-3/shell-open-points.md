# Shell: open points after house draft 12

2026-12-28, design stage. Loads by hand and by simulation, pull tests are planned ([DEC-083](../../decisions/DEC-083.md)). It continues [the page on the outdoor units](../gate-2/shell-rear-units.md) and wins where the two differ. House axes in mm: x from the front wall, y from the sun wall, z from the floor. An engineer checks all of it before a build. Kurt's computer still needs a copy.

**In short**

- **The new pipe holes hold,** seven round ones and one slot, one of them in the roof, each with a glass-fibre sleeve glued to foam and both skins.
- **The wall foam behind the hardest bolt of the outdoor units came to 1.02 of our own limit in the 45 m/s storm.** A block of stronger foam there brings it to about 0.8.
- **With one post open in that storm the steel posts yielded** (235 MPa against about 205). With walls of 3 mm they reach 199, under yield. **Small spots at the edges of the holes beside the stubs' welds go over their yield, by the model already on the road: 114 MPa, 105 is yield** (101 with the older posts). The shaker test has to judge them.
- **The units' own feet are still unproven,** because the makers' papers are silent. **Until a trial shows them, travelling with the units mounted stays forbidden,** as it already is for the welds. Straps over the units were tried on paper and left: they slow a fall and let the unit slide.
- **The garden's 25 L tank hangs on the walls;** its spreader in the floor is dropped, four plates in the walls take its place.
- **The bar for the rinse bag, rail B with the garden rack, and the cupboard FP-14 with 40 kg have their fixings.** The first two need a block of stronger foam over the garden window; the cupboard's bolts move.
- **Still open: the folded steps.** Their straps have rings, while what stops them sideways and lengthwise is still to be drawn.
- **Weight: 3.3 kg in,** the steps' stops still to come. The garden floor's 26.9 kg are booked already.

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
| **Rail B and the rack's end frame, one plate** | sun | x 3,105 to 3,235, z 2,305 to 2,425, 5 thick | rail B x 3,129 and 3,209, z 2,394; **rack x 3,145, z 2,335** (2,370 before) | rack 1.4, rail 0.2 | 0.55 of the allowed; 0.90 if the rack's bolt pulls 2.3 by prying; with the block below |

- **Block of the stronger foam over the garden window's rear end: x 2,850 to 3,300, z 2,300 to 2,440, full depth.** Both plates sit in it. In plain foam rack and rail use 1.47 of the allowed at the hole's corner. `garden_floor.py "over the garden"`, 20 mm mesh, SIMULATED; for the mesh add about a tenth, which puts the prying case at its limit: **garden draws the rack's bracket so that it does not pry, with its bolt in the middle of its foot.**
- **Garden tank:** the places are garden's newest (branch gate3/garden-tank-stand, 10 mm off the sun wall). **CAD draws tank and plates only once garden's 3D check of that stand has passed.**
- The 1.2 comes from a plate of 80 x 80 x 4 (`sim/fixings/results.txt`); the thinner and longer ones here are taken as equal to it (ASSUMED), with loads a third of it or less.
- **Garden tank's strap at x 4,445, z 1,160 and the tie's bolts at x 4,427** stand 65 apart or more. The plates end at x 4,630, before the inside angle (x 4,636). The outdoor units' plates are 1.3 m away.
- **Rinse bag:** the bar may bear at most 50 off the wall, and its own wall plate stands at z 2,320 to 2,370. Yes to the two inserts 45 above the window's hole.
- **Rail B:** its end plate covers z 2,364 to 2,424 and so the rack's old bolt. The rack's bolt goes down to z 2,335, its pull rises by 2%. Above z 2,400 the end plate stands on the inside angle: 2 mm of packing below it. Climate's condition stays: the strip above the garden's rear end is closed round the rail, and the slot at z 612 to 674 keeps 430 cm² free.
- **Entrance cupboard FP-14 with 40 kg inside and 16 of its own: 1.72 kN, only 1.45 allowed at its old places,** because the bath ladder's plate lies 5 beside it (`fixing_points.py`). **Its bolts move to x 1,335 and 1,535, same heights: 1.75 kN of 1.80.** The list has counted 40 kg all along.
- **Folded steps, 100 kg with everything on them. Rings: yes. Stops: still to be drawn.** The four load rings FP-59 move to **x 2,440 and 3,884, y 1,090 and 1,420,** plates as listed. There 4.05 kN are allowed; a ring gets 3.9 if one ring is open and all act as one stiff body, 1.5 with one strap lost. The new places also end the front ring's clash with floor plates 1 and 2. Rings lie flush, as they stand in the way out.
- **The two straps run lengthwise and almost upright, so they hold the packet down and hardly stop it from sliding.** SAF-08 asks for **1.2 kN lengthwise and 0.74 kN sideways,** with 11 mm of room to the garden's foot and the refrigerator. **Interior draws a frame or stops for that,** bolted into the rings' plates, and counts their weight. Until then the steps' ride in the aisle stays unmet against SAF-08. The crates on top, up to z 600, need the same.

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
| Stops for the folded steps | open | interior |
| **All** | **+3.3** | |

**Garden floor plates: 26.9 kg as drawn with bushes and strip** against 25.4 in shell's older sum. Revision 28 booked the 26.9, so nothing is left to book. **The garden's and the bar's plates may already hide in the 42 kg for hard points (ASSUMED there):** shared numbers decides.

## 6. Lists

- **CAD:** sleeves and holes of section 1 (as in its table, with the slot), plate 3 without the drain's hole, roof panel 4 from y 160; posts 20 x 3, plug with stud, pin, low nut; both foam blocks; half pad as drawn; plates of section 4 (the garden tank's four wait for garden's 3D check); FP-14 and FP-59 at their new places, FP-32 and FP-44 cut.
- **Climate:** your foot joint stays, the post brings a pinned stud; travel with mounted units only after the feet's trial.
- **Plumbing:** holes 42 for pipes of 32; the front tank's two vents through one slot; heater's drain at x 67 in place of 65, cut 50.
- **Garden:** four plates; rack's bolt at z 2,335 with a bracket that does not pry; rail B's packing.
- **Interior:** bar's lever at most 50; stops for the steps; cupboard's bolts at x 1,335 and 1,535.
- **Trailer:** overflow's second hole at 4,330/180, cut 42, and the heater's hole at 67/1,690, cut 50.
- **Fixing list (`interfaces/fixing-points.yaml`):** the plates of section 4 as new lines, FP-14 and FP-59 to their new places; FP-32 and FP-44 cut beside the heater's hole; FP-06's old point at x 4,596 goes, it meets the garden tank's strip and garden's rack page has that shelf end at x 4,190.
- **Shared numbers:** the table of section 5; PT-56 with the foam block; a trial of one unit's feet beside PT-55, as a condition for travelling with mounted units. Open and unmet stay: SAF-08 until the pull tests, the welds' long life (PT-55), the units' feet.

## 7. Files

`sim/deck-shell/floor_holes.py`, `sim/rear-units/small_parts.py`, `unit_arms.py`, `unit_posts.py`, `wall.py`, `sim/fixings/garden_floor.py`, results beside them, `tests/test_rear_units.py`. All runs were made in the cloud.

## 8. Readers

First version: refused by a fresh separate reader with ten findings: straps that cannot hold a unit, a weld that softens the stud, the middle wall bolt left out of the foam run, FP-14 over its plate, folded steps free to slide, the stub's edge over yield on the road, the rack's prying bolt, the garden stand's own stop sign, one floor hole left out, small wording. All ten are worked in above. Second version, another fresh reader: refused until three points were mended (a nut lock that climate had already struck out, two floor plates under the heater's hole, a pin called visible that a tray hides), and six smaller ones. They asked for places and words, no new simulation, and are worked in; **these last mends are read by their author only,** and so are the two openings over the front dirty tank, added after that.
