# Shell: open points after house draft 12

2026-12-28, design stage. Loads by hand and by simulation, pull tests are planned ([DEC-083](../../decisions/DEC-083.md)). It continues [the page on the outdoor units](../gate-2/shell-rear-units.md) and wins where the two differ. House axes in mm: x from the front wall, y from the sun wall, z from the floor. An engineer checks all of it before a build. Kurt's computer still needs a copy.

**In short**

- **The new pipe holes hold,** four in the floor and one in the roof, each with a glass-fibre sleeve glued to foam and both skins.
- **The wall foam behind the hardest bolt of the outdoor units came to 1.02 of our own limit in the 45 m/s storm.** A block of stronger foam there brings it to about 0.8.
- **With one post open in that storm the steel posts yielded** (235 MPa against about 205). With walls of 3 mm they reach 199, under yield. **The edges of the arms' holes still bend in small spots in that case,** which is harder than SAF-08 asks.
- **The units' own feet are still unproven,** because the makers' papers are silent. Two straps over each unit now keep it on its arms if all four feet tear. They are part of the build.
- **The garden's 25 L tank hangs on the walls;** its spreader in the floor is dropped, four plates in the walls take its place.
- **The bar for the rinse bag, the cupboard FP-14 with 40 kg and the straps over the folded steps have their fixings.**
- **Weight: 3.1 kg in.** The garden floor's 26.9 kg are booked already.

## 1. Holes for pipes

`sim/deck-shell/floor_holes.py`: the whole shell on its frame, every road and storm case, glue whole and gone, SIMULATED on cells of 100 mm without the hole. At a bare round hole the skin's stress is three times as high and the foam's shear twice (by hand).

| Hole | Place | Cut | Skin at the edge, share of 75 MPa | Foam beside a bare hole, share of the allowed half strength |
| --- | --- | --- | --- | --- |
| Heater's drain, floor | **67/1,690** (65 asked) | **50** (45 asked) | 0.53 | 0.83 |
| Tank's overflow up, floor | 4,330/500 | **42** (36 asked) | 0.56 | 0.66 |
| Tank's overflow down, floor | 4,330/180 | **42** (36 asked) | 0.84 | 0.51 |
| Frost drains, floor | 4,560/110 | 60 | 0.59 | 0.41 |
| Tank's vent, roof | 4,376/104 | 42 | 0.23 | 0.09 |

**Rules for all five**

- **Round, cut with a hole saw, edges smooth.** A sleeve of glass fibre, wall 3, as long as the panel is thick, glued to the foam all round and to both skins. It is far stiffer than the foam it replaces, and it keeps water out of the foam. **The sleeve goes in before the pipe.**
- **Why 42:** the pipe is 32 outside; a sleeve of 42 by 36 leaves 2 all round for soft sealant. Plumbing's newest pipe for the heater is 40 outside: a cut of 50 with a sleeve of 50 by 44 passes it, 2 farther to the rear so that the cut stays clear of the corner angle. The frame has nothing there.
- Room beside them: the heater's hole begins 2 from the inside corner angle (x 40) and ends 28 before the front dirty tank (x 120). The overflow's first hole begins 7 from floor plate 3 (x 4,302); its second ends 49 before the rail's flange (y 250).
- **Dosing machine's rear foot, plate 3 of 4 mm, all pulls at once:** foam 0.53 with and without the overflow's holes, 0.24 beside them (30 mm mesh). The old drain's hole in plate 3 stays closed, because drain D5 is gone.
- **Roof panel 4 may begin at y 160.** It ends at 2,214, 9 before the roof's edge angle. Its glued strips move with it. The vent's flange of 40 round the pipe lies on bare roof skin, y 64 to 144, 24 clear of the inside angle below and 16 before the panel.
- **Trailer still has to say yes to the overflow's second hole:** the shell is content with it.

## 2. Outdoor units: posts, studs, straps

**Posts are now stainless tube 20 x 3** in place of 20 x 2. Outside nothing changes, so trays, collars and the holes in the arms stay.

| Posts | 20 x 2 | 20 x 3 |
| --- | --- | --- |
| Highest stress on the road, any wall bolt open | 133 MPa | 113 |
| Storm of 45 m/s, all posts in place | 126 | 103 |
| **Storm with one post open, more than SAF-08 asks; yield about 205 (ASSUMED grade 304)** | **235** | **199** |
| Edge of the arm's hole, road / storm with a post open; 240 is yield | 172 / 222 | 174 / 241 |
| Edge of the stub's hole near its weld, 105 is yield; road / storm / storm with a post open | 101 / 136 / 240 | 114 / 147 / 258 |

The stiffer post hands a little more to the holes. These are peaks at one edge, a small spot bends there and passes its load on. **So the rule stays: cross bolts are looked at before every drive, posts, arms and stubs after every storm.**

**Stud at each foot.** The post ends in a plug 25 long with a thread M8 through it.

- Stud M8, stainless class 70, screwed through the whole plug, **its lower end welded to the plug's underside before the plug is welded into the post.** The thread carries the pull, the weld only stops it from turning. No glue, no pin. A damaged stud means a new post, held by one cross bolt.
- **Low nut M8, 4 high, stainless class 035, with the tab washer bent over.** It holds 12.8 kN by its class (from memory of ISO 3506, sheet still to be read). Asked: 1.1 kN pull and 5 kN from tightening, 0.48 of it.
- Push of 1.4 kN goes through rubber and plate into the post; nut and stud stay out of it.
- **Tighten to about 8 Nm** (5 kN, ASSUMED friction). The steel sleeve then stands squeezed and carries 0.7 kN sideways up to 8.5 Nm of bending; 9.8 Nm come in the storm with a post open. The stud alone takes that at 0.89 of its yield, on the road with all posts at 0.38.

**Straps: two for each unit, four in all,** front to back over the lid at y 1,671 and 2,125, polyester 25 wide with a stainless buckle, edge guards 60 long at the lid.

- With all four feet torn a strap's leg pulls with **0.48 kN** in the storm (by hand). A webbing sold for 5 kN or more is ten times that.
- Front end: an eye bolted M8 through both side walls of the arm, middle 12 from its end. Rear end: round the arm close to the upright.
- **They hold against falling and tipping.** Against sliding the studs still have to stand, so a loose unit stays a reason to stop.
- **Climate has to say yes:** 25 mm of webbing cross the fan's side at two places and pass outside the tray's front rim. Sunlight eats webbing: new ones every three years (ASSUMED).
- The maker's data or our own trial (tray-fit.md, section 5) stay the proof for the feet.

## 3. Outdoor units: wall

**Half a pad at the lowest bolt, y 1,671, z 60: yes, as CAD drew it.** The upright, from z 35, stands on the edge angle up to z 60 and on the pad, z 60 to 90, above it. Bolt at 10 kN: 5 MPa on both together, 10 if one half carried all of it. Pad of glass-fibre sheet, 40 wide, 2.0 thick or as the angle measures, set in sealant. The bolt's hole cuts a half circle of 4.5 from the angle's edge, 60 wide: file it round.

**Stronger foam behind the top bolt at the corner** (y 2,125, z 760), `wall.py`, only the piece of wall round this bolt, SIMULATED. It gives 0.81 as the whole wall does.

| Way, storm of 45 m/s | kg | 30 mm mesh | 20 mm mesh |
| --- | --- | --- | --- |
| As before: plate 120 x 200 x 5, plain foam | | 0.81 | |
| Plate 160 x 230 x 6 | +0.3 | 0.68 | |
| **Plate as before, block of PVC foam of 80 kg/m³ behind it** | **+0.4** | **0.60 in the block, 0.26 in the plain foam** | **0.63 / 0.29** |

- **With the check plate's 1.12 and the house's own load about 0.8,** where 1.02 stood before. With one wall bolt open as well, more than SAF-08 asks, 0.85 x 1.12 = 0.95.
- **Block: y 1,960 to 2,146, z 580 to 940, full depth of the foam,** glued on all sides. It is the foam of the garden floor's strip, so one sheet serves both. Its strength (1.0 MPa pull, 0.9 shear) is ASSUMED: sheet and sample first.
- On the road the plates at the wall's foot stay as they were, at most 0.94 with the house's load. The other top bolt pulls with 1.09 kN in the storm; its plate of 120 x 160 stands away from the corner.
- The pull test of a corner plate (PT-56, 2.4 kN) now needs a sample with this block.

## 4. Plates in walls and floor

All behind the **inner** skin, with threaded bushes flush with it, loads by hand (`small_parts.py`), one bolt open, 3 g with 1.5 and the tank full although it rides empty.

| For | Wall | Plate, mm | Bolts M6 | Hardest pull on a bolt | Allowed |
| --- | --- | --- | --- | --- | --- |
| Garden tank, ledge | sun | x 4,410 to 4,630, z 870 to 945, 3 thick | four, z 908 | 0.28 kN | 1.2 |
| Garden tank, front rail | rear | y 181 to 281, z 862 to 962, 4 thick | two, y 231, z 887 and 937 | 0.19; parked with the tie gone 0.37 | 1.2 |
| Garden tank, tie and first strap strip, one piece | sun | x 4,397 to 4,477, z 1,000 to 1,370, 3 thick | tie x 4,427, z 1,225 and 1,275; straps x 4,445, z 1,020, 1,160, 1,350 | 0.30 | 1.2 |
| Garden tank, second strap strip | sun | x 4,590 to 4,630, z 1,000 to 1,370, 3 thick | x 4,610, same heights | 0.07 | 1.2 |
| **Rinse bag's bar** | sun, over the garden window | x 2,860 to 3,040, z 2,305 to 2,395, 4 thick | two, x 2,900 and 3,000, z 2,345 | 0.40 full, 0.43 on the road, 1.24 in the trial with 100 kg | 1.55 |
| **Rail B and the rack's end frame, one plate** | sun | x 3,105 to 3,235, z 2,305 to 2,425, 5 thick | rail B x 3,129 and 3,209, z 2,394; **rack x 3,145, z 2,335** (2,370 before) | 1.4 and 0.2 together | 2.2 |

- The 1.2 comes from a plate of 80 x 80 x 4 (`sim/fixings/results.txt`); the thinner and longer ones here are taken as equal to it (ASSUMED), with loads a third of it or less.
- **Garden tank's strap at x 4,445, z 1,160 and the tie's bolts at x 4,427** stand 65 apart or more. The plates end at x 4,630, before the inside angle (x 4,636). The outdoor units' plates are 1.3 m away.
- **Rinse bag:** the bar may bear at most 50 off the wall, and its own wall plate stands at z 2,320 to 2,370. Yes to the two inserts 45 above the window's hole.
- **Rail B:** its end plate covers z 2,364 to 2,424 and so the rack's old bolt. The rack's bolt goes down to z 2,335, its pull rises by 2%. Above z 2,400 the end plate stands on the inside angle: 2 mm of packing below it. Climate's condition stays: the strip above the garden's rear end is closed round the rail, and the slot at z 612 to 674 keeps 430 cm² free.
- **Entrance cupboard FP-14 with 40 kg inside and 16 of its own: 1.72 kN of 2.4.** The list has counted 40 all along; its four plates stay.
- **Straps over the folded steps, 100 kg with everything on them:** the four load rings FP-59 move to **x 2,440 and 3,884, y 1,090 and 1,420,** plates 160 x 160 x 8 as listed, 5.3 kN allowed. A ring gets 3.9 kN if steps and rings were one stiff body with one ring open, 1.5 with one strap lost. **Two straps run lengthwise, each rated 5 kN or more, and a stop on the floor before and behind the packet takes 1.2 kN of braking:** the straps stand almost upright and hold little lengthwise. The new places also end the clash of the front ring with floor plates 1 and 2. **Rings stay flush with the floor,** as they lie in the way out. The older 182 kg of load on these rings would need 4.6 kN or more and a new sum.

## 5. Weight, line by line

CALCULATED from sizes unless marked.

| Part | kg | Line it belongs to |
| --- | --- | --- |
| Eight posts 20 x 3 in place of 20 x 2 | +0.39 | outdoor units' uprights, 8.4 |
| Block of stronger foam behind the top bolt, less the plain foam | +0.41 | the same |
| Four straps with buckles, eyes, edge guards (ASSUMED) | +0.9 | the same |
| Studs, low nuts, tab washers in place of bolts | 0 | the same |
| **Outdoor units' mount, new sum** | **10.1** | 8.4 before |
| Sleeves of the overflow (two), heater's drain, frost drains, roof vent | +0.5 | hard points |
| Four plates and 14 bushes for the garden's tank | +0.7 | hard points |
| Plate for the rinse bag's bar | +0.2 | hard points |
| Shared plate for rail B and the rack, 0.21, in place of two single ones | 0 | hard points |
| Rings FP-59 moved | 0 | |
| **All** | **+3.1** | |

**Garden floor plates: 26.9 kg as drawn with bushes and strip** against 25.4 in shell's older sum. Revision 28 booked the 26.9, so nothing is left to book. **The garden's and the bar's plates may already hide in the 42 kg for hard points (ASSUMED there):** shared numbers decides.

## 6. Lists

- **CAD:** sleeves and holes of section 1 (42, 42, 50, 60, 42), plate 3 without the drain's hole, roof panel 4 from y 160; posts 20 x 3, plug with stud, low nut; straps with eyes; foam block; half pad as drawn; six plates of section 4; rings FP-59.
- **Climate:** straps over the units; studs, nut and 8 Nm for the foot joint.
- **Plumbing:** holes 42 for pipes of 32; heater's drain at x 67 in place of 65, cut 50.
- **Garden:** four plates; rack's bolt at z 2,335; rail B's packing.
- **Interior:** bar's lever at most 50; rings and stops for the steps.
- **Trailer:** overflow's second hole at 4,330/180, cut 42, and the heater's hole at 67/1,690, cut 50.
- **Fixing list (`interfaces/fixing-points.yaml`):** the plates of section 4 as new lines, FP-59 to its new places.
- **Shared numbers:** the table of section 5; PT-56 with the foam block. Open and unmet stay: SAF-08 until the pull tests, the welds' long life (PT-55), the units' feet.

## 7. Files

`sim/deck-shell/floor_holes.py`, `sim/rear-units/small_parts.py`, `unit_arms.py`, `unit_posts.py`, `wall.py`, `sim/fixings/garden_floor.py`, results beside them, `tests/test_rear_units.py`. All runs were made in the cloud.
