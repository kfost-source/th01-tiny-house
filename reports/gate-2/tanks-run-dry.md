# Do the tanks run really dry before driving?

> **Floor plan 5 changed this:** drinking tank 165 L, new places. [Plumbing in floor plan 5](plumbing-plan-5.md) counts where the two differ.

**Status: concept, on paper.** The sway study found that a tank a quarter full is the dangerous one on the road, not a full one (simulated, floor plan 2).

**Clean water: yes, on paper,** if the house stands within 1° of level, every hole in the inner walls is open, and the valve stays open until it stops running. **Dirty water: still to be shown.** Paper, solids and grease are in no sum.

Litres that stay, in the worst direction of lean (CALCULATED with an edge of 2 mm at each drain, ASSUMED):

| Tank | Level | 1° | 2° | 3° | Limit of the sway study |
| --- | --- | --- | --- | --- | --- |
| Drinking, floor falling **3%** (was 2) | 0.2 | 0.2 | **0.9** (was 4.0) | 7.2 | 4 |
| Front dirty tank, both kinds, **4% and 2%** (was 2 and 1) | 0.2 | 0.3 | **2.0** (was 5.3) | 5.5 | 3 |
| Rear dirty tank, **3% and 1.5%** (was 2 and 1) | 0.2 | 0.3 | **1.6** (was 2.6) | 3.4 | 2 |

- **All three limits hold up to 2° out of level, on paper. At 3° none does.** A separate reviewer's own sum: 1.2, 2.0 and 1.7 L at 2°. The reviewer found that ours had the drinking tank's wall in the wrong place and no fall along the step; corrected here. **The step over the wheel cover must fall 3% both ways too, with its hole at the drain's end; with 2% one way 4.8 L stay.** The drains of the dirty tanks lie at the middle of the tank's width; the litres the tanks hold were worked out for a drain at the side, which is 2 to 3 L careful. So the step stays: level the house to 1°, see it on the tilt sensor or a bubble level at the drain handles, then drain.
- **Cost:** rear tank 61 instead of 64 L (2.9 days), front tank 10 mm lower to keep its 122 L, drinking tank still 200 L with 6 to spare, about 0.8 kg more foam under the floors.
- A blocked hole breaks every limit: next section.

## One wall across each garden tank

Asked by the sway study for the 25 L that travel in the three garden tanks (12, 8 and 5 L).

| Tank, inside | Water on the road | Swings a second now | With one wall in the middle |
| --- | --- | --- | --- |
| Leaves, 772 x 162 mm | 96 mm deep | 0.61 | **1.15** |
| Sun wall, 772 x 162 mm | 64 mm | 0.51 | **0.99** |
| Root trays, 527 x 174 mm | 55 mm | 0.68 | **1.31** |

- **It fits: about 0.3 kg each, 1 kg for all with guides** (CALCULATED, 4 mm plastic).
- **A loose plate that slides into two guides and lifts out for scrubbing.** Full height, not perforated, because holes let water through and slime grows in them. At its foot a gap of 60 x 40 mm over the pump's well, so the pump draws from both halves: at 0.2 L/s that costs less than 1 mm of height while the gap is under water. Below its 40 mm top the far half stands up to 17 mm higher, so about 1 L comes late.
- **Roots don't reach it:** they grow in trays and channels, not in these tanks.
- **To watch:** the garden's page fears that 1 to 1.5 swings a second come near the trailer's own bouncing (1.5 to 2). Sway has to run it. The plate must not rattle or float up: a latch at the lid.
- **The garden thread agrees:** it suits pump, cleaning and roots.

## The danger: a blocked hole

Each part of a dirty tank behind an inner wall drains through one 40 mm hole. If food or hair blocks it, **up to 40 L stay in the front tank and 23 to 27 L in the rear.** The outlet stops running, a probe at the lowest point reads zero, and the count of litres starts again. Everything would say "empty".

- **So every part gets its own level strip.** READY needs all of them, the probe, the count, and a tilt of 1° or less while draining. Written into `plumbing.yaml`; still to be drawn, still to be tested.
- **The person's rule:** rinse, level to 1°, valve open at least 3 minutes and until one minute after the last run, then shut. **Looking at the outlet alone falls short.**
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

Sums: `water/plumbing/run_dry.py`. **Review:** one separate reviewer, 10 points together with [water off-grid](water-off-grid.md). The worst was the blocked hole. All acted on; this version still needs a second review. The wall at the step, the steeper floors and the garden tanks' wall came after the review.
