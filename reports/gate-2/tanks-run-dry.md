# Do the tanks run really dry before driving?

**Status: concept, on paper.** The sway study found that a tank a quarter full is the dangerous one on the road, not a full one (simulated, floor plan 2).

**Clean water: yes, on paper,** if the house stands within 1° of level, every hole in the inner walls is open, and the valve stays open until it stops running. **Dirty water: not shown.** Paper, solids and grease are in no sum.

Litres that stay, in the worst direction of lean (CALCULATED with an edge of 2 mm at each drain, ASSUMED):

| Tank | Level | 1° | 2° | 3° |
| --- | --- | --- | --- | --- |
| Drinking, 200 L, floor falling 2%, one inner wall, as now planned | 0.2 | 0.2 | 4.0 | **9.0** |
| The same with the old 1% | 0.2 | 2.6 | 7.5 | 12.6 |
| Front, grey, 89 L | 0.2 | 1.3 | 4.7 | **8.1** |
| Front, toilet, 33 L | 0.1 | 0.2 | 0.6 | 1.0 |
| Rear, 64 L | 0.2 | 0.7 | 2.6 | 4.4 |

## The danger: a blocked hole

Each part of a dirty tank behind an inner wall drains through one 40 mm hole. If food or hair blocks it, **up to 40 L stay in the front tank and 23 to 27 L in the rear.** The outlet stops running, a probe at the lowest point reads zero, and the count of litres starts again. Everything would say "empty".

- **So every part gets its own level strip.** READY needs all of them, the probe, the count, and a tilt of 1° or less while draining. Written into `plumbing.yaml`; not drawn, not tested.
- **The person's rule:** rinse, level to 1°, valve open at least 3 minutes and until one minute after the last run, then shut. **Looking at the outlet alone is not enough.**
- **Holes must lie in line with the drain.** At the end of a wall instead, up to 7 L stay at 2°.

## More inner walls against a forgotten quarter

How many times a second the water swings (hand formulas; the drinking tank with its step over the wheel cover). The house itself swings about 0.5 times.

| Tank | Today | With more walls | Adds |
| --- | --- | --- | --- |
| Drinking, 50 L | 0.54 | **one at the step, y 264: 0.89 and 1.19. Taken, provisional** | 1.3 kg, a second hand hole for cleaning |
| | | one at y 440: 0.73 and 1.31 | 1.3 kg |
| | | two, y 264 and 510: 1.2 to 1.6 | 2.5 kg |
| Rear, a quarter full | 0.55 to 0.73 | four at y 741, 960, 1,189, 1,443 instead of two: 0.94 to 1.14 | 0.5 kg |
| Front, grey, a quarter full | 0.6 to 0.7 | two more at y 690 and 1,510: 1.1 to 1.45 | 1.0 kg |

- **With less water it is slower again:** 0.6 with 20 L in the drinking tank and one wall; 0.6 to 1.0 in the dirty tanks at a tenth.
- **Dirty tanks: four walls each, adopted provisionally** after the sway study: [under the floor](under-the-floor.md). Each wall is one more hole that can block, so every part needs its level strip.
- "Empty before driving" stays the rule in any case.

Sums: `water/plumbing/run_dry.py`. **Review:** one separate reviewer, 10 points together with [water off-grid](water-off-grid.md). The worst was the blocked hole. All acted on; this version was not reviewed again. The wall at the step was added after the review.
