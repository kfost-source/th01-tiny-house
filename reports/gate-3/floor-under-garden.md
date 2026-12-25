# One drawing of the floor plates under the garden

2026-12-25. `python garden/floor_points.py` checks and draws. CALCULATED; places from plumbing (gate2/quick-drain 4ae34c8b and its corrections), interfaces and the garden. No separate reader yet.

**Result: single plates do not fit, seven shared ones do.** As single plates, those of drinking tank, treatment vessels and garden feet overlap or lie only millimetres apart, and plates 10 mm apart hold just 1.55 kN each. Shared, every bolt has 25 mm to its plate's edge, plates stand 40 mm apart or more, and no plate meets a pipe or the wheel cover.

![Floor plates from above](floor-under-garden.svg)

| Plate | x, y | Carries | All pulls together / allowed, kN |
| --- | --- | --- | --- |
| A | 1,990 to 2,240, 165 to 515 | narrow garden tank, drinking tank | 4.6 / 8.1 |
| B | 1,990 to 2,340, 555 to 805 | narrow garden tank, garden foot, drinking tank | 5.8 / 8.1 |
| C | 2,625 to 2,825, 260 to 460 | drinking tank | 3.5 / 3.6 |
| D | 2,570 to 2,820, 530 to 880 | drinking tank, glass front's middle foot | 4.2 / 8.1 |
| E | 3,140 to 3,490, 255 to 505 | drinking tank, treatment vessels | 6.6 / 8.1 |
| F | 3,110 to 3,460, 555 to 805 | drinking tank, vessels, garden foot | **7.7 / 8.1** |
| G | 3,520 to 3,770, 570 to 920 | dosing machine's front foot, glass front's rear post | **7.7 / 8.1** |

- **What moved:** only the narrow garden tank's rings, to x 2,020 and 2,062. At 2,110 one stood on the garden foot's bolt.
- **C to G lie wholly or partly over the battery** (x 2,540 to 3,760): blind bolts only, nothing goes through the floor.

## For shell to check

- **8.1 kN is shell's value for one load on one long plate.** Here two or three loads pull at different places, some near an edge. F and G first.
- Whether 40 mm between plates is enough. Only 10 mm has a number.
- C has 0.1 kN to spare. A long plate fits there too.

## Not in it

- **The two long garden tanks,** x 1,610 to 1,970: plumbing's plate for their rings ends 20 mm from B. It should end at x 1,950 or be one long plate. How their back edge is held down is not solved.
- Real plate and bolt sizes, tolerances in gluing, sideways loads.
