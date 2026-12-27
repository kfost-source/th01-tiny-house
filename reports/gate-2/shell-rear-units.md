# Shell: raised outdoor units, garden post, roof leads

2026-12-27, design stage, loads by hand and by simulation; pull tests are planned. House draft 11, meltwater's third design and wiring's DEC-071 (e6b33e06). An engineer checks all of it before a build. Kurt's computer still needs a copy.

**In short**

- **The wall arms as drawn fail with the units 35 cm higher:** 6.2 kN on one bolt at 3 g with another bolt open, 2.6 allowed. In the 45 m/s storm 2.9. **Two light aluminium uprights with three bolts each cure it: 0.84 kN a bolt.** 5.6 kg. They pass through the wall side of the lower warm tray, which needs two notches.
- **The garden front's post with the tank ring holds as it is.** 5.6 kN use 0.56 of what we allow. The limit of 5.3 came from a smaller plate.
- **Wiring's saddle for the roof leads holds,** with its hole and box 20 mm lower.
- **Weight: 5.6 kg in, 5.8 kg out, so the likely sum stays at 5,669.7 of 5,670 kg.** The saving is thinner garden floor plates, 6 mm in place of 8, with a strip of stronger foam beside the rail. **The two changes belong together:** the uprights alone put the house at 5,675.5, over the limit.

## 1. Outdoor units on the rear wall

`sim/rear-units/unit_arms.py` (frame of bars, CALCULATED), `wall.py` (solid model of the wall, SIMULATED, 30 mm mesh). Unit 26 kg, tray 3 kg (ASSUMED but for the unit's 24.8, SOURCED). Loads: the list of SAF-08 with gravity (4 g down in all, 2 g up, 0.8 forward, 0.5 back and sideways, all at 60%), times 1.5, any one bolt open. Storm 45 m/s once, wind factors 1.9 sideways and 1.5 up (ASSUMED).

| Way | Hardest pull on a bolt, road / storm, kN | Highest stress, MPa | Unit moves, mm | |
| --- | --- | --- | --- | --- |
| Four steel arms, plate 100 high, bolts 60 apart, as in draft 11 | **6.2** / 2.9 | 925 | 113 | **fails** |
| Four aluminium arms, plate 200 high | 2.3 / 1.4 | 168 | 24 | at the limit of 2.4 to 2.6 |
| **Two uprights, three bolts each** | **0.80 / 0.84** | 126 in the steel posts, 69 in the aluminium | 8 | **chosen** |
| Two uprights, four bolts each | 0.76 / 0.81 | 114 | 7 | little gained |
| Two uprights, two bolts each | 1.05 / 0.96, 2.0 along the wall | 209 | 13 | posts over their limit |

The earlier 1.1 kN an arm left out the factor 1.5, the open bolt and the higher posts.

**With one post under a unit open** and all wall bolts in place: posts 173 MPa on the road, 217 in the storm, where stainless tube yields at about 205 (ASSUMED grade 304). **So a storm with an open post bends the posts a little; the pull on the wall is then 0.96 kN.** That pair is more than SAF-08 asks. The posts' bolts belong on the check before every drive.

**Aluminium: alloy 6061-T6 or 6082-T6 with filler 5356.** Beside a weld it yields at about 105 MPa (ASSUMED, from memory of the US aluminium manual, sheet still to be read), 69 are used with the 1.5 in it. The common alloy 6063 has only about 55 there and is out.

**Feet of the two outer posts of each unit.** They stand 44 mm beside the arm's middle. Foot: a stub of the same 40 x 40 x 2 tube, 45 long, welded on the arm's side; the post stands on it with a through bolt M8, sleeve inside, plastic washers between steel and aluminium. By hand: 47 Nm on the road, 25 MPa in the stub (CALCULATED).

**The wall:** share of what we allow (half of the foam's strength; the check plate reads 0.89 where 1.0 is right, so times 1.12).

| Six plates behind the outer skin | kg | Road, one bolt open | Storm | Storm and one bolt open, more than SAF-08 asks |
| --- | --- | --- | --- | --- |
| **80 wide x 120 high x 4, chosen** | 0.62 | 0.77 | 0.85 | 1.24: 62% of the foam's strength |
| 120 x 120 x 5, run with the top bolts at z 900, a tenth less load | 1.17 | 0.63 | 0.67 | 1.05 |

Outer skin at most 0.16. The house's own load comes on top: skin at most 27 MPa of 75; core shear at most 0.026 MPa of 0.10, at the wall's foot beside the door, away from the hardest bolt. In the storm the foam then stands at 0.89 (pull and shear square to each other), 1.11 if both peaks simply added up in one spot: over our half-strength limit, 56% of the strength. The hole of 75 mm for the meltwater: skin within 150 mm of it at most 18 MPa, about 56 at its edge (three times and a little), of 75.

**Parts and weight (CALCULATED from the sizes, bolts and welds ASSUMED)**

| Part | kg |
| --- | --- |
| Two uprights 40 x 40 x 2, aluminium, z 35 to 905 | 1.44 |
| Four arms 40 x 40 x 2, 375 long | 1.23 |
| Four short struts under the arms, 40 x 20 x 2, 95 by 95 | 0.33 |
| Eight posts, stainless tube 20 x 2 | 0.86 |
| Six plates in the wall | 0.62 |
| Four stubs with caps | 0.2 |
| Bolts, sleeves, washers, rubbers, pads, caps, welds | 1.1 |
| **All; meltwater counts 0.2 of the posts already** | **5.8, so 5.6 more** |

The steel arms drawn in draft 11 weigh about 4.5 kg. The weight list holds mounts only inside the climate line of ducts and fans, without a number of their own, so all 5.6 are counted here.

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
| **Garden floor: plates 1 and 2 of 6 mm, plate 3 under the dosing machine's rear of 4 mm, strip of PVC foam of 80 kg/m³ over the rail** | **5.8** | at the plates 0.89, strip 0.79, plate 3 0.65 | **yes** |
| Same with the lighter roof foam of 48 kg/m³ | 6.9 | beside the rail 1.01 | no |
| Same with plain floor foam | 7.9 | beside the rail 1.07 | no |
| Plates 5 mm | 11 | 1.04 at the plates | no |
| Strengthened corners of the power bay | 2.9 | margin in the storm falls from 2.05 to 1.72, on a finer mesh 1.41; our aim is 2.0 | no |
| Strengthened corners of the garden window | 4.3 | margin 1.50 | no |

- **The strip cures an old weak spot too.** Today's floor uses 1.03 beside the rail, about 1.17 with the house's own loads (110% was read before). With the strip 0.79, and about 0.9 with the house's loads added straight (by hand).
- Strip: x 1,430 to 3,400, y 252 to 420, full depth of the foam, 2.1 kg more than plain foam. Its strength (1.0 MPa pull, 0.9 shear) is ASSUMED, a little under what such foam is sold with; sheet and sample first.
- Mesh 30 mm for the strip, 45 for the rest; near plates times 1.22 at 8 mm, 1.25 at 6, 1.30 at 4 (reader's check).
- The bushes need 6 mm of thread or a collar; the pull of one bush in 6 mm goes into the pull test.
- Outside the shell: the leads of the loose ground panels, about 5 kg (wiring's own proposal).

## 5. Open

- Shaking for thousands of miles: welds of the arms, rubber under the units. A road test or a shaker is planned; no number yet.
- The unit's own feet and shell at 3 g: the maker's sheet is silent.
- Wind factors are ASSUMED. The example unit's feet decide the posts' places.
- Refrigerant pipes of the raised units are still to be drawn.

## 6. Lists

**CAD**

1. Rear wall: uprights at y 1,671 and 2,125, z 35 to 905; M8 at z 60, 480 and **842** (between arm and strut, so the head stays free). Plates 80 wide x 120 high x 4 behind the **outer** skin: at y 1,671 middle on the bolt, at y 2,125 from **y 2,064 to 2,144**, because the corner's inner angle follows. Bolts end in the plate, foam stays whole behind it.
2. Uprights stand in the gap behind the units (96 to 104 mm) and **cross the lower warm tray's wall edge** (tray from x 4,823, z 240 to 295): two notches, x to 4,860, y 1,648 to 1,694 and 2,102 to 2,148, each with a rim as high as the tray's. Upper tray: stands on the arms, uprights end under it. 2 mm pad where they lie on the skin beside the rear edge angle.
3. Arms' upper faces stay at z 240 and 905. Strut from the arm, 95 out, to the upright, 95 below.
4. Posts 20 x 2 at x 4,949 and 5,159, y 1,671 and 2,169; tray collars grow from 10 to 20 mm. The posts at y 2,169 stand 44 mm beside the arm, on a stub of the arm's tube (section 1).
5. 7 mm are left between the upright at y 2,125 and the drain's boot at y 2,098.
6. Floor plates 1 and 2 of 6 mm, plate 3 of 4 mm, upper faces where they are; foam strip x 1,430 to 3,400, y 252 to 420. Saddle box and gland lower.

**Climate**

1. **Lower tray: two notches with rims at the wall edge,** on the side the water runs to; 4 mm stay to the drain's boot. Check spill at 3% tilt, freezing at the rims and the cable's path again. The upper tray stays whole.
2. Uprights cover 80 of 720 mm behind each unit: count it in the air it draws. Collars 20 mm in the trays; every post leads heat out of the tray.
3. Each unit foot: M8 with a rubber that cannot pull off; 0.66 kN pull, 1.1 with a neighbour open.
4. Draw the pipes for the higher units.

**Wiring:** gland z 2,370 or lower, box z 2,324 to 2,423. **Garden and interfaces:** own limit for post and ring, 6.3 kN on 6 mm; `garden/floor_points.py` still says 8 mm and 5.3.

**Shared numbers**

1. Outdoor units' frame and wall plates: **+5.6 kg** at x about 4,950.
2. Garden floor plates 31 to 25.2 kg with their foam strip: **-5.8 kg.**
3. **Take both or none.** Together -0.2: likely sum 5,669.9 to 5,669.7. The weight line of the plates runs 20 to 36, so its spread moves along.
4. SAF-08: uprights calculated, test planned; state unchanged.

All runs for these points were made in the cloud; Kurt's computer has nothing to run for them.

## 7. What the separate reader changed

A fresh reader refused the first version. Eleven points, all worked in: the uprights cross the lower tray; the top bolts sat behind the welded arms; the lighter foam strip was at its limit; no alloy was named; the outer posts had no foot; the small parts were too light (0.5 kg); the shifted plates; three rounded numbers. **The mends (bolts at 842, stronger foam, stubs) are read by their author only.**
