# One drawing of the floor plates under the garden

2026-12-25. `python garden/floor_points.py` checks and draws. CALCULATED; places from plumbing (gate2/quick-drain 4ae34c8b and its corrections), interfaces and the garden. One separate reader, six findings, worked in, not read again.

**Result: single plates do not fit, seven shared ones and one small one do.** As single plates, those of drinking tank, treatment vessels and garden feet overlap or lie only millimetres apart, and plates 10 mm apart hold just 1.55 kN each. Shared, every bolt has 25 mm to its plate's edge, plates stand 40 mm apart or more, and no plate meets a pipe or the wheel cover.

![Floor plates from above](floor-under-garden.svg)

| Plate | x, y | Carries | All pulls together / allowed, kN |
| --- | --- | --- | --- |
| A | 1,990 to 2,240, 165 to 515 | narrow garden tank, drinking tank | 4.6 / 8.1 |
| B | 1,990 to 2,340, 555 to 805 | narrow garden tank, garden foot, drinking tank | 5.8 / 8.1 |
| C | 2,625 to 2,825, 260 to 460 | drinking tank | 3.5 / 3.6 |
| D | 2,570 to 2,820, 530 to 880 | drinking tank, glass front's middle foot | 4.2 / 8.1 |
| E | 3,140 to 3,490, 265 to 515 | drinking tank, treatment vessels | 6.6 / 8.1 |
| F | 3,110 to 3,460, 555 to 805 | drinking tank, vessels, garden foot | **7.7 / 8.1** |
| G | 3,520 to 3,770, 570 to 920 | dosing machine's front foot, glass front's rear post | 5.0 / 8.1 |
| H | 3,561 to 3,681, 270 to 520 | side wall 1, two bolts | 0.3 / 3.6 |

- **What moved:** only the narrow garden tank's rings, to x 2,020 and 2,062. At 2,110 one stood on the garden foot's bolt.
- **Side wall 1:** its second floor bolt moves from y 500 to 460, or its plate would stand 10 mm from G.
- **C to H lie wholly or partly over the battery** (x 2,540 to 3,760): blind bolts only, nothing goes through the floor.

## For shell to check

- **8.1 kN is shell's value for one load on one long plate.** Here two or three loads pull at different places, some near an edge. F first.
- Whether 40 mm between plates is enough. Only 10 mm has a number.
- C has 0.1 kN to spare. A long plate fits there too.

## Loads along the floor

They come on top of the pulls and are in no number of the table. With factor 1.5, CALCULATED:

| | Along the road, kN | Across, kN |
| --- | --- | --- |
| Drinking tank, 219 kg, all six points together | 2.6 | 1.6 |
| Narrow garden tank, 51 kg | 0.6 | 0.4 |
| Dosing machine, front foot | 1.3 | 0.7 |
| Glass front, rear post | 0.6 | not summed here |
| Treatment vessels, 48 kg, all points together | 0.6 | 0.4 |

**Straps across the narrow garden tank do not stop it sliding along the road.** Plumbing's stops: two strips of 60 x 8 mm under it at y about 290 and 700, turned up 80 mm at both ends, bolted to A and B; their bolts are not in the drawing yet. For them the tank becomes x 1,978 to 2,150, 20 mm shorter.

**What the smaller narrow tank costs:** with the 40 mm at the glass front it holds about a sixth less, 36 L in place of 43. Its loop then gets at most 16 L at a time and its levels are set again (CALCULATED). So it serves the root trays, which drink least (ASSUMED).

## Not in it

- **The two long garden tanks,** x 1,610 to 1,970: plumbing's plate for their rings ends 20 mm from B. It should end at x 1,950 or be one long plate. How their back edge is held down is not solved.
- Real plate and bolt sizes, tolerances in gluing, sideways loads.
