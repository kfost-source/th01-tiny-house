# The floor under garden and dosing machine on three plates

2026-12-28, fifth version: dosing machine's feet 3.4 kN each in place of 2.51, plate 3 back from 4 to 6 mm ([shell, section 4c](shell-open-points.md)). 2026-12-27, fourth version: thinner plates and stronger foam by [shell](../gate-2/shell-rear-units.md). `python garden/floor_points.py` checks and draws. CALCULATED; places from plumbing, interfaces, interior and the garden.

**Result: three aluminium plates of 6 mm carry every pull inside our limits, 25.9 kg with bushes and a strip of stronger foam** (31 with 8 mm before). Shell simulated all pulls at once: 0.89 of what we allow. A pull test comes next.

![Three plates from above](floor-under-garden.svg)

| Plate | x | y |
| --- | --- | --- |
| 1 | 1,430 to 2,400 | 135 to 925; from x 2,233 on 252 to 925 (floor plan 5 has the wheels 40 mm further forward) |
| 2 | 2,480 to 3,391 | 252 to 925 |
| 3, dosing machine's rear foot | 4,032 to 4,302 | 505 to 865 |

Plate 2 does not run on to plate 3: nothing pulls between them, and that saves about 11 kg.

**The foam:** a strip of 80 kg/m³ at x 1,430 to 3,400, y 252 to 420, over the frame's rail.

**The rule.** We measure from bolt to bolt; each bolt stands 100 mm or more from the plate's edge. **Two pulls nearer than 250 mm: 6.3 kN together** (shell, SIMULATED for post and ring on 6 mm). **A pull with all its near neighbours: 7.3** (a group of 6.55 kN uses 0.89 with every pull at once). Separate plates of 160 x 160 keep 5.3.

- **Hardest pair:** the glass front's front post and the long garden tanks' first ring, 86 mm apart, **5.5 kN** of 6.3.
- **Hardest group:** the glass front's rear post with the dosing machine's front foot and tray foot, 7.12 kN of 7.3; before the feet of 3.4 kN it was the garden tray's front foot with its three tanks, 6.55.
- **The drinking tank's two rows** now stand 250 mm apart, so they count singly.
- **No bolt is nearer than 100 mm to an edge.**

## Load ring and drains

- **The front load ring of floor plan 5, x 2,455, y 880, has to move to y 1,090 or more.** A wider or shifted gap does not help: the ring pulls up to 4.6 kN (interfaces) and stands 205 mm from the drinking tank's rear row, 6.0 together against 6.3 with the thinner plates, too little to spare. The gap stays where the tank's two pipes come up, x 2,440.
- **The old hole at x 3,800, y 400 goes** (plumbing). The garden tray's drain through plate 3 at x 4,192, y 546 goes too ([garden after draft 12](garden-draft12.md)); a plate drawn with that hole holds as well. The funnel's hole is at x 4,352, y 590, beside the plate.

## Places

| | x | y |
| --- | --- | --- |
| Drinking tank, now x 2,170 to 3,115 | 2,270, 2,590, 2,890 | 355 and 415, 665 and 725 |
| Garden tray's front feet | 2,114 and 2,254; **2,850 and 2,990** | 780 |
| Glass front | 1,532 and 1,630; 2,600; **3,120 and 3,218** | 825 |
| Dosing machine's feet | 3,231 and 3,291; 4,137 and 4,197 | 670 and 710 |
| Side wall 1, heads for its hooks | 3,184 | 355 and 450 |
| Long garden tanks' front rings | 1,700 and 1,900 | 775 |
| Narrow garden tank's rings | 2,020 and 2,062 | 235 and 775 |

**The drinking tank reaches 225 mm past its last points;** 77 MPa of 160 in its beams, fine (plumbing).

**Battery below x 2,540 to 3,760:** blind bolts only there. The treatment vessels have left this floor.

## Loads along the floor

They come on top of the pulls and are in no number above. With factor 1.5, CALCULATED:

| | Along the road, kN | Across, kN |
| --- | --- | --- |
| Drinking tank, about 185 kg, all six points together | 2.2 | 1.4 |
| Narrow garden tank, 51 kg | 0.6 | 0.4 |
| Dosing machine, front foot | 1.3 | 0.7 |
| Glass front, rear post | 0.6 | not summed here |

**Straps across the narrow garden tank do not stop it sliding along the road.** Plumbing's stops: two strips of 60 x 8 mm under it at y about 290 and 700, turned up 80 mm at both ends; their bolts are not in the drawing yet. For them the tank becomes x 1,978 to 2,150, 20 mm shorter.

**What the smaller narrow tank costs:** with the 40 mm at the glass front it holds about a sixth less, 36 L in place of 43. Its loop then gets at most 16 L at a time and its levels are set again (CALCULATED). So it serves the root trays, which drink least (ASSUMED).

## Not in it

- One separate reader looked at this version, six findings, worked in, second reading still due.
- How the long garden tanks' back edge is held down.
- Tolerances in gluing, and how such large plates are glued without air under them.
- Whether each pull is spread over its bolts evenly.
