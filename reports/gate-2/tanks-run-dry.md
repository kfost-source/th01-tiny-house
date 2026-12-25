# Do the tanks run really dry before driving?

**Status: concept, on paper.** The sway study found that a tank a quarter full is the dangerous one on the road, not a full one (simulated, floor plan 2).

**Yes, on paper, if the house stands within 1° of level and the valve stays open until it stops running.** Litres that stay, in the worst direction of lean (CALCULATED with an edge of 2 mm at each drain, ASSUMED):

| Tank | Level | 1° | 2° | 2°, floor twice as steep |
| --- | --- | --- | --- | --- |
| Drinking, 200 L, floor falling 2% as now drawn | 0.2 | 0.2 | 3.8 | – |
| The same with the old 1% | 0.2 | 2.5 | 7.7 | – |
| Front, grey, 89 L | 0.2 | 1.3 | 4.7 | 1.8 |
| Front, toilet, 33 L | 0.1 | 0.2 | 0.6 | 0.2 |
| Rear, 65 L | 0.2 | 0.8 | 2.6 | 0.9 |

- **How a person sees it:** level to 1° first. Valve open until one minute after the last run, then shut. A clear piece of pipe at each outlet would show it; **not drawn yet.**
- **How the house sees it:** a pressure probe at the lowest point, a strip on the wall and the count of litres. Each is taken to see more than 5 L (ASSUMED); a lost one counts as "not empty", and READY stays off.
- **The drinking tank now has a floor falling 2% instead of 1%.** It still holds 212 L, 12 more than wanted.

## More inner walls against a forgotten quarter

How many times a second the water swings, a quarter full (hand formula for each part between two walls):

| Tank | Today | With more walls | Adds |
| --- | --- | --- | --- |
| Drinking | 0.6 | one at y 440: 1.1 to 1.3 | 1.3 kg and a second hand hole for cleaning |
| Rear | 0.55 to 0.73 | four at y 741, 960, 1,189, 1,443 instead of two: 1.0 to 1.1 | 0.5 kg |
| Front, grey | 0.6 to 0.7 | two more at y 690 and 1,510: 1.1 to 1.5 | 1.0 kg |

The house itself swings about 0.5 times a second. At a tenth full the water is slower again, 0.6 to 0.9. **Whether that cures it, only sway's model can say;** the walls are drawn after that. The rule "empty before driving" stays in any case.

Sums: `water/plumbing/run_dry.py`.
