# Concept truck: a Rivian R1T on the house's gooseneck

> **Concept for a future truck rated for this load. Today's R1T may not tow this house.** The truck in every rule and guide of this project stays the Ford F-350. Our own drawing from published sizes and photos, not the maker's model; not checked or approved by the maker.

Decision: [DEC-100](../../decisions/DEC-100.md). Program: `cad/truck/`. Written 2026-12-28.

![House and truck](../../cad/truck/pictures/front-left.png)

More: [side](../../cad/truck/pictures/side.png), [coupling](../../cad/truck/pictures/coupling.png), [the mount](../../cad/truck/pictures/mount.png), [90 degrees of turn in the yard place](../../cad/truck/pictures/turn-90.png) (drawn with the standard antenna, which meets the deck there; it takes a flat one), [truck from the front](../../cad/truck/pictures/front-alone.png), [from behind](../../cad/truck/pictures/rear-right.png), [cab](../../cad/truck/pictures/cab.png).

## Why today's truck may not

| | House | Today's R1T | |
| --- | ---: | ---: | --- |
| Weight towed, kg | up to 5,670 | 4,990 | SOURCED, rivian.com, cars.com 2026 |
| Weight on the hitch, kg | about 1,160 | 499, with a weight-distributing hitch | SOURCED, cars.com 2026 Dual Motor Max Pack |
| What the truck may carry in all, kg | 1,160 on the hitch, 148 for the mount, people and luggage on top | 798 | CALCULATED: 3,870 allowed less 3,072 empty, 2026 Dual Motor Max Pack |
| Weight on the rear axle, truck and house together | not worked out | not found | open |
| Gooseneck or fifth-wheel rating | needed | none published | |

## What was drawn from what

The figures with sources are in [`cad/truck/r1t.yaml`](../../cad/truck/r1t.yaml): Dual-motor Premium on 20 in wheels.

- **SOURCED:** length 5,514, width 2,245 with mirrors, wheelbase 3,449, tyre 864, track 1,709, bed 1,373 long, 1,298 wide, 1,275 between the wheel boxes, 465 deep, mm.
- **ASSUMED, judged from photos and the maker's small dimension drawing, about 25 mm either way:** rail 1,356 and bed floor 891 over the road, overhangs, roof line, every curve, cab inside.
- **Nothing known, plain stand-ins:** frame rails, battery, drive units, arms, spare wheel under the bed.
- The height follows the standard ride height, 1,923 with antenna; the published 1,986 is the highest setting.

The maker's name and marks are not in these files.

## The mount

Two box beams 100 x 100 x 8 on the frame, four posts through the bed floor, two channels lengthwise, and a trolley with a 2 5/16 in ball that a screw moves by 430 mm. Four 30 mm pins lock it. The ball has a nut under the trolley. The rings for the safety chains are drawn on the outer face of the channels, which do not move.

**Hand sums** (`cad/truck/hitch_sums.py`, CALCULATED from ASSUMED loads: 2.5 times the hitch weight down, 0.7 g along, 0.3 g sideways): braking, side load and bump all at once use the neck of the ball to 69% in quenched steel, the channels to 61%, the cross-beams to 44%, a chain ring to 43% with the whole house on one chain. Plain S355 would not do for the ball. **They say nothing about the truck's frame. The joint between the beams and that frame is not designed:** the bolts drawn there only show the place. No fatigue, no welds.

**As drawn, a person cannot use the slide with the house coupled.** The pins and the crank are out of arm's reach, and climbing under the raised part is forbidden. A real one needs a motor on the screw, pins that lock by themselves, a sign in the cab that shows the place, and a speed lock in the yard place. While the screw turns, truck or house has to roll 430 mm.

## Does it fit?

House draft 12, checked surface against surface (`cad/truck/fit.py`, SIMULATED from geometry, good to about 10 mm). Hand estimate before: contact at about 27 degrees with the ball in the road place.

| | Road place, ball 50 ahead of the axle | Yard place, ball 380 behind |
| --- | --- | --- |
| Straight and level | nearest 159 mm (coupler to bed floor) | same |
| Turn, level | **touches at 31 degrees:** neck beam at the cab's rear corner. 69 mm left at 25, 15 at 30 | **touches at 81:** deck against the antenna. With a flat antenna free to 95: 78 mm left at 90, 60 at 95 |
| Turn, truck nose up | by 4 degrees: touches at 29, 52 mm left at 25 | flat antenna, at 90 degrees of turn: 36 mm left at 2 degrees nose up; at 3 it all but touches (14 mm, the limit of the check), **at 3.5 it touches** |
| Turn, truck nose down | by 4 degrees: touches at 33 | flat antenna: more room than level |
| Turn, truck leaning | by 4 degrees: touches at 29 on the worse side, 42 mm left at 25 | flat antenna: by 2 degrees 49 mm left; at 90 degrees of turn touches at 11.5 |
| Dip, straight | touches at 22 | free to 24 |
| Crest, straight | touches at 19.5: neck on the bed's rear corner, tailgate up or down | free to 24 |
| Leaning, straight | free to 12 | free to 12 |
| Coupler to the trolley under it | 37 mm, 26 at 15 degrees of dip or crest | same |

So: **the road place is for the road, with 25 degrees of turn as the plan, and the yard place for walking speed on ground within about 2 degrees of level.** A right-angle turn at a street corner can pass 30 degrees, so the slide has to be set before it. That breaks the project's wish for no set-up steps (SYS-019) unless a motor does it; see the decision. In the yard place 128 kg comes off the truck's front axle.

**Coupling** needs the tailgate down. With the house raised until its coupler's lower end is 1,180 mm over the road, 67 mm above the ball, the truck can back under it with at least 176 mm to spare (SIMULATED). The closed tailgate ends at 1,356 and would be hit.

**For clearance only,** a future truck with the needed ratings would still need the slide, a flat antenna and beams joined to its real frame. Nothing in the house touches in these checks, but its coupler's lower end, latch and chains are not finished themselves. None of this makes today's R1T able to tow the house.

Not checked: other ride heights of the truck, draft 13 of the house.

## Files

- `cad/freecad/th01-truck-concept.FCStd`, `cad/step/th01-truck-concept.step`, `cad/blender/th01-truck-concept.blend`: same shapes, in the house's own axes, so opened beside the house file they stand coupled.
- `cad/truck/web/th01-truck-concept.glb`: light version for the page.
- `python cad/truck/with_house.py th01-house-draft-v13` (or another draft) makes one Blender and one FreeCAD file that link both. It was run with draft 12.
- Checks: `cad/parity/th01-truck-concept/summary.txt`.

Result lines of the released build (SIMULATED: compared part by part between the programs):

```
FreeCAD to STEP     PASS   2931 of 2931 checks
FreeCAD to Blender  PASS   3663 of 3663 checks
clash check road place, yard place, tailgate down: 0 overlaps
size over all: 5515 long, 2245 wide, 1923 high, mm; published 5514, 2245, 1923 to 1986
truck 3072 kg (published empty weight, shares ASSUMED), mount 148 kg (CALCULATED from the drawn steel)
RESULT: PASS, without Onshape
```

The clearance figures above were taken on this build. An earlier run on the build before it gave the same within 3 mm and 1 degree.

## Separate reader

A second reader, not the author, compared the drawing with photos and the maker's dimension drawings, recomputed parts of the sums and ran two checks of their own (2026-12-28). 15 findings; the biggest and what became of them:

| Found | Done |
| --- | --- |
| The ball stood loose in its hole, nothing held it down | nut under the trolley drawn, uplift added to the sums |
| The rings for the safety chains stood on the bed's sheet floor | moved to the steel channels, chain load added |
| Side load, braking and bump were not added up; the figures were too low | added up: 69% at most instead of 60% |
| The page's words on slopes in a tight turn were wrong | checked with the truck's own slope, table and limits rewritten |
| "Free to 30 degrees" had no reserve | 25 is the plan |
| By hand the slide cannot be used while coupled | said on this page; motor, self-locking pins, sign and speed lock are conditions |
| A sentence read as if small changes made today's R1T fit to tow | rewritten |
| Five visible differences: nose too short, mirrors, rear side window, flat doors, wheels | redrawn |

Still open from that list: joint to the truck's frame, rear axle rating, other ride heights, how the finished coupler grips the ball. The reader's points on looks were judged by eye again after the corrections, by the author only.

## Next tasks

Nothing here is needed for the house itself. In this order:

1. **Draft 13.** Repeat the clearance check with it: `python cad/truck/fit.py HOUSE_FOLDER road`, then `yard`, then `yard low`, where HOUSE_FOLDER is the house's working folder in `_scratch/cad/` after its build. Done when the table above holds or is corrected.
2. **House and truck in one file.** `python cad/truck/with_house.py th01-house-draft-v13`, once both files lie in `cad/blender` and `cad/freecad`.
3. **Web demo.** Put in `cad/truck/web/th01-truck-concept.glb` with a visible line that today's R1T may not tow this house. Its position is explained at the top of `cad/truck/light.py`. It has not been seen inside the page yet.
4. **When a truck with the needed ratings exists:** get its frame drawing and its tow, hitch, rear axle and combined ratings. Then design the joint of the beams to that frame, with bolts, welds and fatigue. Until then the mount is a picture, not a plan to build from.
5. **The slide:** a motor on the screw, pins that lock by themselves, a sign in the cab, a speed lock in the yard place (DEC-100).
6. **The house's coupler:** its lower end, latch and chains are not drawn. Check how it grips the ball once they are.
7. **Ride height:** repeat the check at the truck's lowest and highest setting.

**The maker's name** stays off the truck unless the owner says otherwise. `cad/truck/badges.py` draws it only with `--badges`, and such a build cannot be released.

## Making the files again

With the project's tools loaded: `python cad/truck/build_truck.py --release` (about 15 minutes, one build at a time), `python cad/truck/light.py cad/truck/web/th01-truck-concept.glb`, and `python cad/truck/look.py shots HOUSE.blend cad/truck/pictures` for the pictures. The clearance log behind the table is `cad/truck/fit_results.txt`.
