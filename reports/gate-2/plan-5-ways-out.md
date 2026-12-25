# Floor plan 5: ways out and reach

**2026-12-25. Closes gaps the drawings found (`reports/gate-2/parts-library.md` on `gate2/parts-library-2`). No wall and no big block moves.** Places only: strengths are hand sums from ASSUMED sections, everything is still to be built, tried or approved. Sizes in mm, plan axes; "road" means above the road.

**Result: on paper the rear way out has steps in one piece that hang on the house. Its use as a way out has to wait:** the parts have no final sizes, nobody has built or stepped on them, and the trailer study still has to confirm the bar.

**One separate reader, 10 findings, worked in or listed as open here. The corrections still need a second reading.**

## 1. Rear glass door

| Way to carry the plate | For | Against |
| --- | --- | --- |
| **A. Holder over the rear guard bar (chosen)** | moves with the house; no hole in bar or rail; all comes off for the road | bar is still to be calculated for it by the trailer study |
| B. Brackets on the rear wall | short | about 1.1 kN pull on a foam wall that already carries the outdoor units |
| C. A stand on the ground | nothing on the house | stays behind when the house slides: ruled out by `leaving-a-live-house.md` |

**What CAD draws**

- **Two holders,** steel, middles at y 800 and 1,360, each 50 wide. Two legs, 8 thick, stand on both sides of the guard bar (x 4,935 to 5,007, road 535 to 635 by frame version 1) and reach 10 below it; a pin runs there, so they are held against jumping off. A clamp screw with rubber stops them sliding along the bar. No hole in bar or rail. Posts 125 high, 72 deep, on top an arm 8 x 40, x 4,820 to 5,033.
- **Plate:** glass-fibre grating, x 4,816 to 5,063, y 750 to 1,410, 25 thick, **top 60 below the floor.** With 8 a little snow on it would have stopped the door, which opens outward. More than 60 of snow still does: it has to be cleared.
- **Steps, one folding piece:** four treads, 255 deep, five rises of 157 below the plate. Treads at road 628, 471, 314, 157 (before: three loose treads, rises of 209). Two glass-fibre tubes 40 x 20 x 3 on each side, joined to the treads by pins.
- **They lock stiff when open,** with a pin on each side that can be seen from the door. The top hooks into both holders, the foot of the uppermost side plates presses on the holders' posts. So the flight stays up like a bracket when the rear rises and the lower end leaves the ground.
- **Lower end:** rubber skids and a hinged tail of 1,000 in two halves, a rung every 250, that lies folded on the ground. With the rear risen the lowest tread is about 0.65 m up; the tail then hangs like a short ladder. Whether it drops by itself in grass or snow: to be tried.
- **Handrail** on the door side, glass fibre, 38 round, middle at y 1,490, from x 5,110 on, posts and tube all at y 1,471 or more, 900 above the tread edges. 51 stay to the outdoor unit for the hand. **Nothing of it ahead of x 5,110:** the open door leaf (hinge y 700, 760 wide) reaches y 1,448 at x 4,950 and 1,400 at x 5,110.
- **A stay that catches the door leaf** at 90 degrees or more. The battery's gas pipes stop it at about 160. By the reader's hand sum wind of 22 m/s pushes with about 530 N on the leaf, and it swings over plate and upper treads. Stay and hinges have no sizes yet.
- **Lamp with its own battery** over the door, on with every alarm.
- **Insulation:** glass fibre alone is expected to miss the 24,000 ohm asked, wet and dirty. So rubber skirts at both hooks, pins of glass fibre or in sleeves, and the holders' steel covered where a hand or shoe can touch it.
- **On the road** in the aisle, under the straps, from below: steps with tail and rail, x 2,490 to 3,740, y 860 to 1,520, z 0 to 200; table and stools to z 650; plate and both holders to z 887.

**Hand sums,** `interior/short/rear_steps.py`, CALCULATED, one person 1.33 kN on one spot:

| | Rear on its legs | Rear risen, steps held only at the top |
| --- | --- | --- |
| Turning at the guard bar | 0.21 kNm by the plate's wall edge | **1.28 kNm,** 1.9 at a test load of 2 kN |
| Holder's post, all on one holder | 30 MPa | 185 MPa: too near for mild steel, take a grade of 345 or make it deeper |
| Pull at the pin below the bar, both holders | 2.2 kN | **17 kN** |
| Pull at the hooks | | 10 kN |
| Arm at the wall's edge | 74 MPa | |
| Steps' sides, person in the middle | 56 MPa | still to be calculated as a locked bracket |

- Bending of the bar with two people on the steps and one on the plate: 1.0 kNm. The turning of 1.3 to 1.9 kNm comes on top: **trailer has to confirm bar and arms for both.**
- Sideways push of 890 N on the rail: 0.8 kNm, 1.2 kN as a pair of forces in the treads. Clamp and pins still to be sized.

**Rules that come with it**

- **2.8 m free behind the rear wall,** y 50 to 2,110 on the ground: steps, tail, a slide of 0.4 m, 0.6 to step off. The 1 m written for the outdoor units is too little.
- **Arriving:** front steps out of the truck, one person inside. Plate, holders, table and stools go to the entrance end first, because the packet fills 660 of the aisle's 692. Then two people pass the steps out by the glass door (760 for 660). They weigh up to about 20 kg (ASSUMED). One person alone: still to be shown.
- **Nobody sleeps in the house before both sets of steps are hung, locked and stepped on.** On the road nothing may hang on the bar.
- To test: insulation wet and dirty; 2 kN on tread, plate edge and rail, also with the lower end in the air; hanging them up in the dark; snow on the plate.

## 2. Inside main switch

**On the bath wall's room side: x 1,210 to 1,290, y 800 to 890, z 1,450 to 1,700, start button beside it.** It may stand 80 out, so there is room for a real handle, with a collar round it against bumps. The height keeps it above the head of somebody on stool 1, right in front of it.

| Way out | Distance from the walking line (reader's hand sum) |
| --- | --- |
| Rear room to front door | 0.7 m, in reach in passing |
| Bed to rear door | 0.6 m, in reach in passing |
| Bed to front door | 1.0 m: **do not go back for it** |
| Rear room to rear door | this way does not go past it: **do not go for it** |

That belongs on the emergency card. The red switch outside stays for these cases.

- 1.26 m from the front door's hole; 1.25 is asked, so that nobody reaches it from the grass. That rules out every place right beside the door.
- The old objection, a climate unit at 0.55 m, is gone: both units hang at the rear.
- Way back, if electrical wants short wires: a pocket 70 deep in the power bay's fixed strip. It is passed from the rear room only, and farther from the bed.
- **Two conditions:** the entrance cupboard gets a rolling front, because a swinging leaf hits the switch and a folding one clears it by about 2. The switch covers 75 of its 345 width at that height. The bath door is forbidden to slide on the room side of that wall.
- As decided before: with gas or refrigerant nobody touches a switch.

## 3. Extinguisher

**On the front face of bay panel 1: x 2,092 to 2,184, y 1,600 to 1,700, z 700 to 1,150.** The shifted place at the stair wall is out.

- The stairs keep their full 508. The bath keeps its doorway.
- 0.5 m from the front door's hole, behind the aisle's edge and behind the breaker panel's face, so its working space stays free.
- The panel is 30 thick: two screws into inserts. The bottle counts 2 kg now.
- **Against it:** the power bay is right above. In a bay fire nobody should fetch it: everybody leaves.

## 4. Grip and lamps

- **Grip at the top stairs:** upright tube, 30 round, on the deck side of the bed wall, x -100 to -70 with feet to the wall at -30, y 1,565 to 1,595, z 1,250 to 1,750. 40 free behind it for the hand, 43 from the wall's edge, so that fingers stay clear of the closing bed door. It takes nothing from the 453 beside the open door. Bolted through the wall with a plate; still to be calculated. To be tried on the cardboard model.
- **Lamps on the sides,** flat type, 6 proud, 95 long, the same on both sides:

| | x | z | Road |
| --- | --- | --- | --- |
| Amber lamp, front | -2,540 to -2,445 | 1,215 to 1,240 | 2.06 m |
| Amber reflector, front | -120 to -25 | 190 to 250 | 1.04 to 1.10 m |
| Red lamp and reflector, rear | 4,690 to 4,785 | 190 to 250 | the same |

- **Two amber clearance lamps on the front wall,** y -110 to -15 and 2,161 to 2,256, z 2,370 to 2,395, x from -2,590 forward. Left out of the plan file, because its check allows nothing ahead of the wall: CAD draws them.
- Heights: side lamps at least 381 over the road ([49 CFR 393.11](https://www.law.cornell.edu/cfr/text/49/393.11), the carriers' table; read in a search summary). Reflectors 381 to 1,524: from memory. The raised front is too high for a reflector, so it sits at the front of the lower body. Legal has to confirm.
- 6 proud keeps the width at exactly 2,438. Nothing thicker fits.

## 5. Power bay's front

**Proposed, electrical decides: no doors, but two closed panels, 433 wide each, held by screws that stay in them, taken off only with the power off.** The bay is opened from outside (DEC-022), so a door inside is unnecessary.

- The aisle keeps its 692 at all times; with a door open it was 259. The wall between bay and room has no leaf that can stand open in a fire.
- Fire blanket stays on the fixed strip, x 3,050 to 3,366. The main switch leaves it.
- Sliding leaves would need gaps in a fire wall; four narrow ones would still leave about 400.
- **Condition:** electrical confirms that nothing used daily or monthly sits behind the panels. The battery cut-off box is there and has to be set back after a fault: from the outside hatch, or from elsewhere? If it needs a door inside, one leaf of 290 before it leaves about 400 of the aisle. The outside hatch ends at x 3,046, so what stands behind the strip is reached from it only sideways.

## Checks

- Plan check: nothing missing. Clash check PASS, 588 close pairs, 0 unplanned. **It leaves out handrail, tail, hooks, clamps, door swing and front clearance lamps:** they are in no plan block, only checked by hand. FreeCAD to STEP 4383 of 4383, to Blender 5259 of 5259. The drawing tool still ends in FAIL on weight, 6,114 kg, for the reason in [plan-5.md](plan-5.md).
- 5,547 kg of 5,670, hitch share 19.3% (CALCULATED). 7 kg more than before; the insulated steps' 20 kg were already counted at this place.
- Also taken over: guard bar and tail lamps 25 lower, 535 to 635 over the road, as frame version 1 has them.

## Waits for

- **Trailer:** guard bar and arms for 1.3 to 1.9 kNm of turning and 1.0 of bending.
- **Electrical:** closed panels at the bay; switch moves from the bay's front, so `wiring-plans.md` has to follow.
- **Legal:** side and front lamps, reflector heights.
- **CAD:** everything under "What CAD draws", the lamps, grip, switch, extinguisher, panels.
- **Nobody yet:** sizes of hooks, locks, pins and door stay; the front door's steps need the same design.
