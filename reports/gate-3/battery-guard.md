# A stronger guard under the floor battery

2026-12-25. For the two MG RS230 of DEC-055 and trailer frame 1.1. **CALCULATED by hand and with a small grid of beams. The simulations are prepared but are still to be run. Provisional.** Sums: `sim/floor-pack-road/guard_mg.py`, result `guard_mg.txt`. For CAD: `guard_mg.yaml`.

**Recommendation: twelve runners closer together instead of nine, 2.5 mm steel, stiffer ends and eight spare blocks.** By hand it carries a stray jack and a lost sleeve, and just carries the 30 mm stone. Its height over the road stays 284 mm. It weighs about 38 kg; the battery's list has 37 for the guard, and the guard as drawn weighs about 24.

A separate reader found nine things in the first version. They are mended below, but **nobody has read the mended version again.**

## What was wrong

- **The gaps.** Between two runners 60 mm of thin sheet lay open, with slots across it. A jack's head of 50 mm or a stone reached that sheet and pulled it through (shell study, SIMULATED).
- **The sleeves.** The old guard partly hung like a hammock and pulled on its sleeves sideways, by up to 63 kN. An M10 stands about 28 in shear alone, and its sleeve bends at about 11. So nothing here counts on that pull.
- **The free height is less than we said.** Under the cradles' bearers only 14 mm are free instead of 28 or 34. The old guard rose 10 to 21 mm in the shell study's runs, so it could have pressed on a cradle.
- **"One sleeve missing" was really two:** the shell study's model was half a guard, mirrored, so both inner rear sleeves were gone. The new guard is checked for that too.

## Ways compared

Load a jack can put on it, from bending alone. Needed: 45 kN anywhere, 31 at the free side.

| Way | kg | Jack in the middle / worst place / free side, kN | One sleeve lost, worst place | 30 mm stone, share of strength | Open underside of the bay |
| --- | --- | --- | --- | --- | --- |
| 0. As drawn, 2 mm | 24 | 27 / 26 / 22 | 26 | **5.0** | 51% |
| 1. Thicker sheet, 3 mm | 33 | 47 / 46 / 35 | 44 | **2.2** | 51% |
| 1. Thicker sheet, 4 mm | 42 | 71 / 65 / 50 | 42 | **1.2** | 51% |
| 2. Four more supports, 2 mm | 30 | 27 / 26 / 22 | 26 | **5.0** | 51% |
| 3. A flat bar in every gap, 2 mm | 37 | 41 / 40 / 33 | 40 | **1.3** | 46% |
| 4. Closer runners, 2 mm | 32 | 52 / 35 / 26 | 35 | **1.3** | 49% |
| 4. Closer runners, 2.5 mm, first version | 37 | 51 / 50 / 36 | 50 | **1.4** | 48% |
| **5. Twelve runners, 2.5 mm, narrow slots** | **38** | **75 / 52 / 37** | **52** | **0.96** | **49%** |

- **Ground clearance is the same for all: 284 mm.**
- **The method is on the careful side.** It gives the old guard 27 kN in the middle, where the shell study's simulation reached 45 without a tear. The elastic movement fits better: 10.0 mm here, 11.7 there.
- **More supports are useless here,** because the guard bends between the two rows. A row in the middle has nothing to hold on to: the batteries hang there.
- **If the 2 mm version of way 4 passes its simulation, it saves about 6 kg.** Both are prepared.

## The chosen guard

- Runners 42 wide with 34 mm between them. A 50 mm jack head always meets a runner. A 30 mm stone sits almost against the webs: 0.65 of the strength between runners, **0.96 on a runner, so with nothing to spare.** The simulation decides.
- Slots of 14 x 22 mm, so no rod of 15 gets through. They end before the bending lines beside the webs. Together 0.068 m² instead of 0.096. The bay's underside stays 49% open instead of 51. **The fire study still has to see that.**
- It rises about 3 mm under a jack in the middle and 4 at the worst place (elastic, stiff supports), of 14 free.
- Closed runners hold water, so each gets a drain hole at both ends.

**Fixing to the frame:** eight M10 cap screws from below into the threaded sleeves under the battery's four front legs and four rear feet. From there the load goes into the two cross tubes and the rails. No new hole in the rails. Beside each sleeve a steel block stands 1 mm under the same cradle plate, so a corner keeps its support after losing a sleeve or bolt. Bolts and sleeves use at most 19% under the guard's weight in bumps and 15 kN along the road.

## What is left to solve

- **A jack toward the rear is still wrong.** One rear strip of the battery's frame carries 29 kN. With 45 kN under the guard the hardest strip gets 22 at the middle, 29 at 480 mm from the front end and 41 near the rear end. That takes the strips as stiff; softer ones share better. **By this sum the rear strips are now the weak part; the guard is stronger.** The battery study has to stiffen them or accept it. Until then: jack only on the painted place; behind house x 3,200 it is forbidden.
- **The plug cables hang down to the guard's top.** They need at least 15 mm of air, or the guard rises into them.
- Stones thinner than 30 mm, a hit at speed, and the softer steel beside welds (0.9 ASSUMED) are still to be shown.

## The gas pipes' guard

The three flat bars of 8 x 40 mm stay as the battery study drew them: underside 290 mm, clamped to the sun-side rail's lower flange, no hole and no weld.

**One change for frame 1.1:** the rear bar's post moves inward, from y 400 to 440 to **y 470 to 510.** The angles that hold the frame's last cross-member reach to y 466, and the post's steel band would have hit them. The bar gets 70 mm longer, 0.2 kg. By hand with 10 kN upward: bar 48%, post 20%, its cap 58%. The weakest part is still the rail's flange under a hook, 85% (battery study).

**For CAD to check:** the second gas pipe must be bare there; with its 25 mm jacket it would touch the post. The two guards stay clear of each other. Still to be solved: the bare pipes between this guard and the riser.

## Simulations to run on the project's computer

**Still to be run.** Only mesh, loads and the reading of a made-up result were checked. With CalculiX as for `guard.py`:

`python sim/floor-pack-road/guard_mg_run.py`

26 runs, two at a time, 13 for each thickness, 32,000 to 37,000 elements each. `2.5` or `2` runs one thickness. Result: `sim/floor-pack-road/rerun/guard_mg.txt`.

**Pass:** the load is reached, strain stays under 12%, no bolt pulls more than 20 kN, no spare block has to pull, and the guard rises less than 14 mm under the cradles, 18 at the rear plates and 34 elsewhere. The supports are springs whose stiffness is ASSUMED. A line with "TOO MUCH FOR ONE STRIP" is about the battery's frame. Until these runs pass, the guard stays provisional.

## Numbers that change

For "Keep shared numbers and rules current"; `params/th01.yaml` is untouched.

| Number | Was | Now |
| --- | --- | --- |
| Battery guard with sleeves, kg | 37 in the list, about 24 as drawn | 38 |
| Guard under the gas pipes, kg | 7 | 7.2 |
| Battery complete, kg | 528 | **529** |
| Guard's rear end, house x | 3,427 | 3,431 |
| Slots in the guard, m² | 0.096 | 0.068 |
| Free height over the guard, mm | 28 | **14**, under the cradles' bearers |

## What the separate reader found

| Finding | Now |
| --- | --- |
| Bolt heads and washers were too big for the space between the end flats | 26 mm between them, cap screws, washers cut at the rear corners |
| Stone and worst place had no margin once the softer steel beside welds counts everywhere | Counted; twelve runners and narrower slots |
| The runs left out the worst place and both rear sleeves lost | Added, and three runs with softer steel beside the welds |
| Stiff supports in the runs would have given false alarms about the strips | Springs; pull and sideways force are printed |
| Jack limit too far to the rear, slot area too large | 3,200 and 0.068 |
| Sleeve's own bending, cables, bolt heads under the plates | In the text and the pass marks |

**The reader confirmed:** the grid's balance against a beam solved by hand, the lost sleeves, the 14 mm, the shell study's mirrored half, the fit of the blocks and of the pipe guard's post. Still to be checked by anybody: weld sizes, wear, a hit at speed.
