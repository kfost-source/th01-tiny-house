# What must a battery be, so that everybody gets out?

2026-12-25. Asked by the coordinator. **Worked backwards from the ways out, hand sums:** `sim/fire/battery_spec.py`. Place and method: [battery-on-board.md](battery-on-board.md). Nobody contacted, nothing tested, no battery here is called safe.

**NOT REVIEWED by a second reader yet.** A separate review was started and an automatic safety filter stopped it without findings. **Do not choose or rule out a product with this page alone.** The author's own check: sums repeated by a test, one figure worked back by hand.

**Changed at 04:39 UTC:** the owner wants the battery low in the floor, like in an electric car. The side notch below is the first case worked out; [the figures for a pack in the floor](#a-sealed-pack-in-the-floor-with-a-duct) follow after it. The marks and the search table hold for both.

**Result: no pack found meets it on paper today. Two kinds come near, both only if a test shows that one failing cell does not set off the next.**

1. **Many small cells** (3 to 6 Ah cylinders): one cell gives so little that even the front door 2.5 m away stays under our mark in light wind. **The plainest way, because nothing has to work.**
2. **A tight pack with its own gas outlet, piped up,** cells of 100 Ah or less. More reach, but pipe, joints and case must hold.

**Best chance: both together. Out: cells of 280 or 314 Ah that vent low,** that is the Discover and EG4 kind: one single cell is 3 to 8 times too much at the bed window and 14 to 36 times at the front door.

Mark: 95 ppm of hydrogen fluoride for 10 minutes, lasting harm ([EPA](https://epa.gov/aegl/hydrogen-fluoride-results-aegl-program)). For shorter bursts scaled: 425 ppm for 30 seconds, 134 for 5 minutes. **EPA gives nothing below 10 minutes, the scaling is ASSUMED;** unscaled the amounts are about 4 and 1.4 times smaller. Yield 16 to 36 g a kWh, unburnt iron phosphate, one study.

## 1. How much may come out?

Light wind straight at the opening:

| Way out | In 30 seconds | In 5 minutes |
| --- | --- | --- |
| Front door, 2.5 m | **1.0 g** of hydrogen fluoride (0.2 unscaled), 41 L of all gas | 3.2 g, 410 L |
| Nearer bed window, 5.3 m | 4.5 g (1.0), 184 L | 14 g, 1,840 L |

**Poison is the tighter limit, not burnable gas,** except for a very low yield. On a calm night everything must be about 7 times less.

| One cell | Gives | Front door | Bed window |
| --- | --- | --- | --- |
| **Cylinder 3.3 Ah** | 0.2 to 0.4 g, 2 L | **0.2 to 0.4 of the mark** | under 0.1 |
| Cylinder 6 Ah | 0.3 to 0.7 g, 4 L | 0.3 to 0.7 | 0.1 to 0.2 |
| 50 Ah | 2.6 to 5.8 g, 35 L | 2.6 to 5.8 times | 0.6 to 1.3 |
| 100 Ah | 5 to 12 g, 70 L | 5 to 12 times | 1.1 to 2.6 |
| 280 Ah | 14 to 32 g, 197 L | 14 to 32 times | 3.2 to 7.2 |
| 314 Ah | 16 to 36 g, 221 L | 16 to 36 times | 3.6 to 8.0 |

**So in 30 seconds at most 9 to 20 Ah may fail for the front door, 39 to 88 Ah for the bed window.** A 50 or 100 Ah cell instead of 280 helps the sleepers, not the people in the rooms.

## 2. What "one cell does not set off the next" brings

**It is worth more than any other point, and nothing works without it.** Four cells instead of one is four times all the figures above. A whole 12 V pack of 1.3 kWh in small cylinders gives 20 to 46 g: no better than a big cell. **Only the test counts,** at least a module test by UL 9540A with the count "cells in thermal runaway: 1". "Passed" is not that count: Pytes passed with 16 of 16.

- Battle Born, sold for RVs, builds a 100 Ah pack of [120 cylinders, not touching each other](https://battlebornbatteries.com/blogs/articles/battle-born-battery-safety-by-design). The maker says this lowers the risk of spreading. **No test result is given,** and no UL 9540A is named.
- The test starts one cell in a new, still pack. A crash, water or a wrong charge can start several.

## 3. What a gas pipe brings

By the interfaces thread's sum (`gas-in-wind.md`, `gate3/battery-carts`), a pipe ending 1.5 m above the panels leaves at every window and door only 0.08% of gas from a 220 L cell. **One 100 Ah cell is then 22 to 50 ppm, one of 314 Ah 70 to 158: under the scaled mark, and the 100 Ah cell even under the unscaled 95.** That rests on one assumed factor. Calm air is not summed.

- **Flush with the roof edge is no good:** worse than low at the rear in the same sums.
- **The case must hold.** With one 100 Ah cell only 9 to 20% may leak low at the unit (2 to 4% unscaled), or the front door is over the mark again. A hood of ours cannot promise that.
- **Burst:** all gas in 10 seconds at 300 °C (ASSUMED), 6 m of pipe. 100 Ah: 6 kPa in the case with a 19 mm pipe, under 0.1 with 50 mm. 280 Ah: 51 and 0.5 kPa. **So start with the pack's thread and widen to 50 mm at once.** 6 kPa on a lid of 0.17 m² is already about 100 kg.
- **The pipe holds air, so gas and air mix in it and can burn back.** A flame stop at the pack is a new part that can clog. Not solved here.
- **A joint outlet for all packs: no,** unless a test shows it. Hot gas of one would enter the others. One pipe a pack, side by side.
- **Practical:** outlet about 4.9 m above the road, over the legal height, so it folds for the road and must be put up at each stop. The pack must know it is up. Steel that stands acid, a cap against rain, insects and ice, falling all the way back without a sack for water.
- Victron's SuperPack NG has a [3/4 inch vent connection, to be led outside in closed rooms](https://www.victronenergy.com/media/pg/Lithium_SuperPack_NG/en/safety-precautions.html), and is IP65, but may not stand in heavy rain or sun. Its page describes no fire test. Its cell size we did not find.

**Is the pipe the best chance?** For big cells the only one. For small cells that do not spread it adds little. With a middle cell (50 to 100 Ah) both are needed.

## 4. Other kinds of cell

| Kind | What we found | Verdict |
| --- | --- | --- |
| Lithium titanate | [More gas than iron phosphate](https://eprints.whiterose.ac.uk/id/eprint/227052/8/1-s2.0-S2352152X24008739-main.pdf), less than cobalt kinds. No poison figure. Usually the same fluorine salt inside (from memory). 576 kg for our energy (battery cooling thread) | No |
| Sodium | No figure for its poison found. Also fluorine salts as a rule (from memory) | Not shown better |
| Semi-solid | No figure for a finished pack found | Not shown better |
| **Iron phosphate, small cylinders** | The same review: pouch cells give about ten times the poison of cylinders. Its middle for iron phosphate as a whole is higher than ours, 50 to 100 g a kWh, mostly from fires | **Best lead** |

If 100 g a kWh were true, a 3.3 Ah cylinder still gives 1.1 g: right at the front door's mark.

## A sealed pack in the floor with a duct

**Our open bay under the floor failed because gas filled the space there. A tight pack with a duct is another case only while all gas goes through the duct.** What leaks into the underfloor space counts as before. So two amounts matter: what leaves the duct's end, and what leaks.

**The most hydrogen fluoride that may come out, by where the duct ends.** Grams in 30 seconds / in 5 minutes, scaled mark; unscaled in brackets. Last column: all gas in 30 seconds up to a quarter of the burnable limit.

| Duct ends | Nearest way out needed | Poison | All gas |
| --- | --- | --- | --- |
| **Rear edge, middle** | Front door, 3.1 m | **1.6 (0.3) / 4.9 (3.5) g** | 64 L |
| | Nearer bed window, 5.8 m | 5.4 (1.2) / 17 (12) | 221 L |
| **Side edge behind the wheels** | Front door on the same side, 2.5 m | **1.0 (0.2) / 3.3 (2.3)** | 42 L |
| | Nearer bed window, 5.3 m | 4.6 (1.0) / 14 (10) | 186 L |
| **1.5 m above the panels** | Every opening | **97 (22) g in 30 seconds** | no limit reached |

- **A rear or side end is enough only for one small cell:** 14 to 31 Ah at the rear edge for the front door. One 100 Ah cell gives 5 to 12 g.
- **Above the roof: one 100 Ah cell passes even the unscaled mark, one of 280 Ah (14 to 32 g) only the scaled one.** It rests on one assumed factor. Calm air is not summed, and the end lies above the legal height, so it folds.
- **Rear glass door: lost** with an end at the rear edge.
- **Leak into the space under the floor:** at most as much as at the side edge, 1.0 g in 30 seconds. For one 100 Ah cell that is 9 to 20% of its gas, for one of 280 Ah 3 to 7%. **To be shown by a test with the duct on.**
- **People sleep and sit over it.** The pack's lid, the floor's shield for 30 minutes and every hole in the floor are part of the way out. Nothing here covers fire coming up through the floor.
- **The duct must end where no fan, heat pump, heater or hatch draws in,** 3 m at least, and never under the bed.

## The table to search with

| Point | Must | Better |
| --- | --- | --- |
| Cells that fail one after another | **All together within the 5 minute figures** | |
| Cells that fail in the module or unit test (UL 9540A) | **1. The number itself in the report** | The same started at a corner, in the middle, and by overcharge |
| Size of one cell, gas low at the unit | **6 Ah or less** | 3.3 Ah |
| Size of one cell, own gas outlet piped up | **100 Ah or less** | 50 Ah |
| Hydrogen fluoride of the failing unit, low / piped above the roof | At most 1 g in 30 s, 3 g in 5 minutes / at most 20 g | A tenth: then a calm night is covered too |
| All gas of the failing unit, low / piped | At most 40 L in 30 s / what the pipe carries without lifting the lid | 5 L |
| Case, if piped | Tight, thread 3/4 inch or more, maker allows a pipe; under 10% leaks at the case in a test with the pipe on | A pipe for each pack, tested as sold |
| Flame outside in the test | None | None with the pipe on, nor at its end |
| Place | Maker allows a vehicle, outside, road spray and salt, the position it hangs in | IP65 or more, vibration test named |
| Heat signal from each pack | To our alarm, and it says which pack | Time from warning to first gas in the report: 3 minutes or more |
| Weight for about 27 kWh | Trailer thread | |

**Ask first:** makers of RV packs with small cylinders, for a module test that counts cells. Asking needs the owner's yes; published papers do not.

## Still to be shown

All of it by test. One study gives the yield; that gas and poison go with energy is ASSUMED. The wind rule is rough at these distances. A pack that catches fire as a whole, by crash or water, is over every mark here: then only distance and time are left.
