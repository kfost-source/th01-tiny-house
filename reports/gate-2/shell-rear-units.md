# Shell: raised outdoor units, garden post, roof leads

2026-12-27, third version, design stage, loads by hand and by simulation; pull tests are planned. House draft 11, climate's [tray page](../gate-3/tray-fit.md) (792268ac). An engineer checks all of it before a build. Kurt's computer still needs a copy.

> **Newer: [shell-open-points.md](../gate-3/shell-open-points.md) (DEC-083, 2026-12-28).** It wins on the posts (20 x 3), the studs at the feet, straps over the units, the foam behind the top bolt at the corner, and the mount's weight (10.1 kg).

**In short**

- **The wall arms as drawn in draft 11 fail with the units 35 cm higher:** 6.7 kN on one bolt at 3 g with another bolt open, 2.6 allowed. **Two aluminium uprights with three bolts each cure it:** 0.91 kN a bolt on the road, 1.16 in the 45 m/s storm. **There the wall's foam stands at to slightly over our own limit, about 62% of its strength.**
- **New in this version:** the top bolt sits under the strut at **z 760,** where a spanner reaches it. **The posts pass through the arms,** as climate proposed, and a bolt M8 across holds each of them. **All square tubes have walls of 3 mm:** with 2 mm the wall bends to its yield round the holes, and the welds' long life gets shorter still.
- **The garden front's post with the tank ring holds as it is.** 5.6 kN use 0.56 of what we allow. The limit of 5.3 came from a smaller plate.
- **Wiring's saddle for the roof leads holds,** with its hole and box 20 mm lower.
- **Weight: 8.4 kg for the whole mount in, about 4.5 out for the old arms (ASSUMED), 5.6 out in the garden floor.** The 3 mm walls are 1.2 of it.
- **Still open, and a condition before the house travels with units on it: the long life of the welds.** **By hand a bump of 1 g up and down goes over their limit,** the everyday 0.3 g stays under it. A trial on a shaker has to show it.

## 1. Outdoor units on the rear wall

`sim/rear-units/unit_arms.py` (frame of bars, CALCULATED), `wall.py` (solid model of the wall, SIMULATED, 30 mm mesh). Unit 26 kg, tray 3, arms, posts and joints 2 a unit (ASSUMED but for the unit's 24.8, SOURCED). Loads: the list of SAF-08 with gravity (4 g down in all, 2 g up, 0.8 forward, 0.5 back and sideways, all at 60%), times 1.5, any one bolt open. Storm 45 m/s once from four sides, on unit and tray, wind factors 1.9 sideways and 1.5 up (ASSUMED), **each with the lift and without:** the lift helps the top bolts when the wind pulls the unit off the wall.

| Way | Hardest pull on a bolt, road / storm, kN | Highest stress, MPa | Unit moves, mm | |
| --- | --- | --- | --- | --- |
| Four steel arms, plate 100 high, bolts 60 apart, as in draft 11 | **6.7** / 3.7 | 989 | 121 | **fails** |
| Four aluminium arms, plate 200 high | 2.5 / 1.7 | 177 | 26 | at the limit of 2.4 to 2.6 |
| **Two uprights, bolts at z 60, 480, 760, tubes 40 x 40 x 3** | **0.91 / 1.16** | 133 in the steel posts, 59 in the aluminium | 8 | **chosen** |
| The same, tubes of 2 mm | 0.90 / 1.19 | 146, 81 | 10 | holes and welds at their limit |
| Tubes of 2, four bolts each | 0.84 / 1.14 | 121, 78 | 9 | little gained |
| Tubes of 2, two bolts each | 1.25 / 1.31, 2.1 along the wall | 231, 110 | 17 | posts over their limit |

The earlier 1.1 kN an arm left out the factor 1.5, the open bolt and the higher posts.

**Rubber under the units:** stiff as metal or free to tilt, both ends were run. Soft rubber: 0.90 / 1.16 kN on the wall, 129 MPa in the posts, 63 in the aluminium.

**One post open** (its bolt lost, any of the upper four), all wall bolts in place: posts 175 MPa on the road, 235 in the storm, where stainless tube yields at about 205 (ASSUMED grade 304); 1.28 kN on a wall bolt, 1.33 with soft rubber. **So a storm with an open post bends the posts a little.** That pair is more than SAF-08 asks. The cross bolts belong on the check before every drive; **a bent post is replaced after a storm.**

**Aluminium: alloy 6061-T6 or 6082-T6 with filler 5356.** Beside a weld it yields at about 105 MPa (ASSUMED, from memory of the US aluminium manual, sheet still to be read), 63 are used with the 1.5 in it. 25 mm or more from a weld it is about 240. The common alloy 6063 has only about 55 beside a weld and is out.

**Long life of the welds: open.** A bump of 1 g up and the same down swings the stress by 17 MPa in the uprights and 12 in arms and struts, 21 and 17 with a wall bolt open. Such welds last at a swing of about 10 to 15 (from memory, still to be read). Trailers feel 1 g seldom and 0.3 g all the time. **So 1 g goes over the welds' limit by hand, 0.3 g (5 to 6) stays under it. A trial on a shaker comes before the house travels with units on it.** At the holes' edges the swing is 57 MPa in the arm, away from welds, and 34 in the stub, near one; both belong to the same trial, and so do the upright's bolt hole at z 760 (about 60 with a wall bolt open) and the post at its ring's weld (about 44). With 2 mm walls it would be 23 in the uprights. Look at the welds, also those of the rings, before every drive.

**Upright at its bolt hole, z 760** (by hand): 63 MPa across the section less the holes, about 150 at the hole's edge, 240 is yield; the nearest weld is 30 away.

### Posts through the arms

`sim/rear-units/unit_posts.py`: loads from the frame, thin walls round the holes SIMULATED as shell elements, straight-line material. Climate's way is accepted with two changes: walls of 3 mm, and the bolt goes across in place of the one from below.

- **Post:** stainless tube 20 x 2, from 40 below the arm's upper face to 90 above it, through holes of 20.5 in both walls of the arm (y 1,671) or stub (y 2,169). It bends the arm by pushing the two holes' edges opposite ways: 1.1 kN on the road, 1.4 in the storm, 2.7 with a post open.
- **Cross bolt M8,** stainless, class 70, locking nut, through both side walls and the post, 30 below the arm's upper face: along y in the arm, along x in the stubs. Holes 8.5. By hand, with the whole 1.36 kN on it: 14 MPa across; bending between arm wall and post wall, 9.5 apart, 6.5 Nm: 130 MPa in the shank, 210 if the thread lies there, 450 is yield; 29 MPa at the aluminium's holes, 43 at the post's. The post has 55 MPa beside that hole on the road, 130 in the storm with a post open. (An M6 would reach its yield in the thread.)
- **Play and salt:** posts, bolts and holes are set in a polyurethane sealant that stays soft, which fills the 0.25 mm of play and keeps steel off the aluminium. Plastic washers under heads, nuts and ring.
- **Ring 25 across, 3 thick, welded on the post, rests on the arm.** If the cross bolt is lost, the ring still carries the push; for the pull the post then counts as open, as above.

| Highest local stress at the holes, MPa | Arm, 240 is yield | Stub, hole 14 mm from its weld, 105 is yield there |
| --- | --- | --- |
| **Road, any wall bolt open** | 172 | 101 |
| **Storm** | 142 | 136, a small spot bends |
| Road, cross bolt lost, push on the ring alone | 172 | 151, a small spot bends |
| One post open: road / storm, the storm more than SAF-08 asks | 158 / 222 | 155 / 240, a small spot bends |
| For comparison, 2 mm walls: road, cross bolt / ring alone | 244 / 253 | 143 / 313 |

These are peaks at one edge of a hole. Averaged over the whole cross section the stub has under 40 MPa (by hand), so a peak over 105 bends a spot and then hands its load on.

**Stub:** tube 40 x 40 x 3, 45 long, y 2,145 to 2,190, welded all round on the arm's side, a plastic cap in its open end, **no weld there.** About 50 Nm at its weld on the road, 19 MPa.

**The wall:** share of what we allow (half of the foam's strength; the check plate reads 0.89 where 1.0 is right, so times 1.12).

| Six plates behind the outer skin | kg | Road, one bolt open | Storm | Storm and one bolt open, more than SAF-08 asks |
| --- | --- | --- | --- | --- |
| **Chosen, 5 thick:** 80 wide x 120 high; 120 x 120 at the corner's foot; top 120 x 160, top at the corner 120 x 200 | 1.17 | **0.82,** finer 0.90 | **0.91,** finer **0.99** | 1.32, finer 1.44: 72% of the foam's strength |
| The same plates, 4 thick | 0.93 | 0.93 | 1.06 | 1.50 |

**"Finer":** a separate reader ran the corner plate on cells of 30, 20 and 15 mm and got 0.81, 0.88 and 0.97, still rising a little, so our 30 mm reads too low there; the load on one point exaggerates somewhat the other way. The finer values count.

The plates beside the corner reach only 19 past their bolts, so they push unevenly on the foam; that is why they are larger. Outer skin at most 0.20. The house's own load comes on top: skin at most 27 MPa of 75; core shear at most 0.026 MPa of 0.10, at the wall's foot beside the door, away from the hardest bolt. With it the foam stands at **1.02** in the storm (pull and shear square to each other), 1.25 if both peaks simply added up in one spot, 62% of the strength; on the road at most 0.94 and 1.16. **So the storm goes slightly over our own limit of half the strength.** We leave it there: 45 m/s is the empty house's storm, and the pull test of a corner plate has to show 2.4 kN. The hole of 75 mm for the meltwater: skin within 150 mm of it at most 18 MPa, about 56 at its edge (three times and a little), of 75.

**Parts and weight (CALCULATED from the sizes, bolts and welds ASSUMED)**

| Part | kg |
| --- | --- |
| Two uprights 40 x 40 x 3, aluminium, z 35 to 905 | 2.09 |
| Four arms 40 x 40 x 3, 335 long | 1.61 |
| Four struts under the arms, 40 x 20 x 2, 121 between the middle lines | 0.29 |
| Four stubs 40 x 40 x 3, 45 long, plastic caps | 0.24 |
| Eight posts, stainless tube 20 x 2, 130 long, rings | 0.99 |
| Six plates in the wall | 1.17 |
| Six wall bolts with bushes, sleeves, washers | 0.45 |
| Eight cross bolts M8 | 0.27 |
| Eight foot joints (washer, plate, plug, bolt, two rubbers) | 1.05 |
| Pads, caps, sealant, weld metal | 0.25 |
| **All** | **8.4** |

Climate's 0.15 kg for longer posts and the 0.25 kg "stronger posts" in the list are inside this sum. The old steel arms, about 4.5 kg, stand in the 10 kg "mounts of the climate units, second mount and pipes" (`sim/air-exchanger/air-parts.csv`) and come out. **That share is a guess (ASSUMED):** nobody ever split the 10 kg by part.

## 2. Garden front's post with the tank ring

`sim/fixings/garden_post.py`, SIMULATED, 45 mm mesh, times 1.22 for the mesh. Post 2.7 kN with its front bolt gone, ring 2.9 kN, 100 mm apart on the 8 mm plate.

| Case | Foam at the pair, share of the allowed half strength |
| --- | --- |
| Post and ring, 5.6 kN | **0.56** |
| With every other pull and both rings in full | 0.64 |
| Ring moved 60 mm to x 1,760 | 0.51 |

**Cure: a limit for this plate instead of more metal.** The pair may carry about 8.7 kN on 8 mm, 6.3 on 6 mm. The rule of 5.3 stays for single plates of 160 x 160.

## 3. Saddle for the roof leads

Wiring's way 4 at x 3,200, 154 mm behind the hatch in the power bay. `sim/deck-shell/roof_leads.py`, `sim/shell-joints/roof_leads_heat.py`.

- **Strength holds.** Storm, all glue gone: skin at most 8.6 MPa in the wall and 11.9 at the roof's edge. Even five times that at the notch is 60 of 75. The foam behind the 69 mm box is the tight spot: about 0.09 of 0.10 MPa.
- **Warmth holds for room air.** Coldest inside spot 15.9 °C at -10 °C outdoors, 13.1 behind things; room air wets a surface at 11.6. Garden air (16.3) would wet it, so the bay stays closed to the garden.
- **Change:** the wall's glued inner angle ends at z 2,400. So **gland centre at z 2,370 or lower, box about z 2,324 to 2,423.**
- Corners of cut and box round, 10 mm or more. Laps 25 mm a side and 60 along. The saddle covers part of the hatch corner's strengthening on the outer face: glue it over, leave the strengthening whole.
- Still to be tested: pull and water on one glued sample.

## 4. What may lose weight

| Part | Saves, kg | Result, share of what we allow | Take it? |
| --- | --- | --- | --- |
| **Garden floor: plates 1 and 2 of 6 mm, plate 3 under the dosing machine's rear of 4 mm, strip of PVC foam of 80 kg/m³ over the rail** | **5.6** | at the plates 0.89, strip 0.79, plate 3 0.65 | **yes** |
| Same with the lighter roof foam of 48 kg/m³ | 6.9 | beside the rail 1.01 | no |
| Same with plain floor foam | 7.9 | beside the rail 1.07 | no |
| Plates 5 mm | 11 | 1.04 at the plates | no |
| Strengthened corners of the power bay | 2.9 | margin in the storm falls from 2.05 to 1.72, on a finer mesh 1.41; our aim is 2.0 | no |
| Strengthened corners of the garden window | 4.3 | margin 1.50 | no |

- **The strip cures an old weak spot too.** Today's floor uses 1.03 beside the rail, about 1.17 with the house's own loads (110% was read before). With the strip 0.79 on a 30 mm mesh, before any correction for the mesh; with that and the house's loads added straight **about 1.0 of our half-strength limit** (by hand).
- Strip: x 1,430 to 3,400, y 252 to 420, full depth of the foam, 2.1 kg more than plain foam. Its strength (1.0 MPa pull, 0.9 shear) is ASSUMED, a little under what such foam is sold with; sheet and sample first.
- Mesh 30 mm for the strip, 45 for the rest; near plates times 1.22 at 8 mm, 1.25 at 6, 1.30 at 4 (reader's check).
- **Bushes with a fixed collar in all three plates:** plate 3 of 4 mm holds only three turns of M8, and the machine's feet come off at every stop. The 5.6 kg count collars and foam filling. The pull of one bush goes into the pull test.
- Outside the shell: the leads of the loose ground panels, about 5 kg (wiring's own proposal).

## 5. Open

- Shaking for thousands of miles: welds (section 1), rubber under the units. Shaker or road test planned.
- The unit's own feet and shell at 3 g: the maker's sheet is silent.
- Wind factors are ASSUMED. The example unit's feet decide the posts' places.

## 6. Lists

**CAD, final list for draft 12** (trays, boot, cords, pipes, foot joints: section 6 of the [tray page](../gate-3/tray-fit.md), items 1 to 8, with the changes in 4 and 5 here)

1. **Uprights:** two, 40 x 40 x 3, on the wall's outer face (x 4,815 to 4,855), middle at y 1,671 and 2,125, z 35 to 905. M8 at z **60, 480 and 760,** hole 9 through both walls, a sleeve in the tube. **The skin is at x 4,813, the edge angle's leg stands 2.2 proud of it: 2 mm plastic pads, 40 x 60, at every wall bolt that stands on bare skin** (all three at y 1,671), so both uprights stand straight. Bolt M8 x 55, sleeve 12 outside and 34 long.
2. **Wall plates,** 5 thick, behind the **outer** skin, foam stays whole behind them; each with a threaded bush M8, 10 long with a collar, in place of a bare thread:

| | z 60 | z 480 | z 760 |
| --- | --- | --- | --- |
| y 1,671 | y 1,631 to 1,711, z 0 to 120 | y 1,631 to 1,711, z 420 to 540 | y 1,611 to 1,731, z 680 to 840 |
| y 2,125 | y 2,024 to 2,144, z 0 to 120 | y 2,064 to 2,144, z 420 to 540 | **y 2,024 to 2,144, z 660 to 860** |

   The corner's inner angle follows at y 2,146.
3. **Arms:** four, 40 x 40 x 3, x 4,855 to 5,190, upper faces at z 240 and 905, y as the uprights. **Struts** 40 wide x 20 x 2, middle line from **x 4,910, z 220** to **x 4,835, z 125** (lower) and from **x 4,910, z 885** to **x 4,835, z 790** (upper), cut at the faces of arm and upright. **Stubs** at the arms of y 2,125: y 2,145 to 2,190, x 4,929 to 4,969 and 5,139 to 5,179, same heights, plastic cap.
4. **Posts:** eight, 20 x 2, at x 4,949 and 5,159, y 1,671 and 2,169, z 200 to 330 and 865 to 995; ring 25 x 3 on the arm (z 240 to 243 and 905 to 908); top by the tray page's foot joint. Holes 20.5 through upper and lower wall of arm or stub. The struts' welds end at x 4,911, 28 before the first hole.
5. **Cross bolts:** eight M8 x 60, middle at z 210 and 875, holes 8.5, along y at y 1,671, along x in the stubs. They replace the tray page's bolt M8 with washer from below.
6. **Spanner room, tried in draft 11** (`sim/moisture/meltwater_fit.py`): 46 straight out from every wall bolt, 20 beside every cross bolt's head and nut, free of house and trays; 31 to the lower unit's top (by hand). Wall bolts are reached with the units off.
7. **Metal and joints:** uprights, arms, struts, stubs of 6061-T6 or 6082-T6, filler 5356; posts, rings and bolts stainless. Welds all round at arm to upright and stub to arm, throat 3; strut at both ends all round, throat 2; ring to post all round. Holes drilled after welding. Upright and arm ends closed with plastic caps. Plastic washers under heads, nuts and rings; soft polyurethane sealant in the post and bolt holes.
8. **Garden floor:** plates 1 and 2 of 6 mm, plate 3 of 4 mm, upper faces where they are, bushes with collars; foam strip of 80 kg/m³ at x 1,430 to 3,400, y 252 to 420.
9. **Roof leads:** gland centre at z 2,370 or lower, box z 2,324 to 2,423.

**Climate:** posts accepted, with the two changes above; the trays stay as on your page. Where the two pages differ on top bolts, post bolts or foot loads, this one wins. Pull at one unit foot 0.7 kN, 1.1 with a post open. **Push down 1.36 kN with a wall bolt open on the road,** 1.2 with a post open: the foot has to show 1.4 down, your table says 1.1.

**Wiring:** gland z 2,370 or lower, box z 2,324 to 2,423. **Garden and interfaces:** own limit for post and ring, 6.3 kN on 6 mm; `garden/floor_points.py` still says 8 mm and 5.3.

**Shared numbers**

1. Outdoor units' mount, all parts: **8.4 kg** at x about 4,950. Out: old wall arms about 4.5 (ASSUMED), "stronger posts" 0.25; climate's +0.15 for longer posts is inside.
2. Garden floor plates 31 to 25.4 kg with foam strip and collars: **-5.6 kg.**
3. **Take all of it together.** The weight line of the plates runs 20 to 36, so its spread moves along.
4. SAF-08: uprights calculated, test planned; state unchanged.

All runs for these points were made in the cloud; Kurt's computer has nothing to run for them.

## 7. Readers

First version: refused with 11 points. Second reading, by the thread that keeps the shared numbers: "not yet", the top bolt behind the strut, the posts without a way for their load, the old arms counted twice, and six smaller points. Third, a fresh reader of the second version: refused, 11 points, first the storm without lift and the wind on the trays. Fourth, a fresh reader after the last calculation: **accepted with eight corrections,** all in the text above (finer mesh, wording on the welds, pads, weld and bolt details). The corrections are read by their author only.
