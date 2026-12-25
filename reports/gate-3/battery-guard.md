# A stronger guard under the floor battery

2026-12-25, **version 3.** For the two MG RS230 of DEC-055 and trailer frame 1.1. Provisional.

- **Simulated:** version 2 on the project's computer. 22 of 26 runs pass, 4 FAIL: a 30 mm stone between two runners tears the sheet at 34 to 38 kN of 40.
- **Version 3 cures that and the rear strips by hand sums, set on those tear loads.** Its 22 runs are prepared and still to come.
- Files: `sim/floor-pack-road/guard_mg3.py` (sums, result `guard_mg3.txt`), `guard_mg3_run.py` (runs), `guard_mg.yaml` (for CAD).

**Recommendation: keep the guard and change two things.**
1. **Fewer and shorter slots:** 14 x 16 mm every 50 instead of 14 x 22 every 30. By our rule the sheet then tears at about 64 kN, and at 42 or more over the whole range of doubt in that rule.
2. **Four steel shoes on the guard, each right under one rear strip.** They carry a jack's push straight up. A strip then reaches 35% of its strength instead of 142%.

Together 1 kg more. The guard weighs about 39 kg and stays 284 mm over the road.

## What the runs taught us

- **The old hand sum looked at the wrong line.** It let the sheet bend beside the runners. The sheet really tore between the slots, where only 16 mm of steel stood between two holes.
- **New rule:** load over the net steel at the slots' ends, with 10 mm of help on each side of the stone. The three tears give 188, 208 and 227 N/mm². We use the lowest.
- **How sure that is:** a fit to three tears on two sheets. 6 to 17 mm of help fit almost as well (the tears then spread by 1.17 to 1.30). So every cure below shows that whole range.
- **The tear loads are read in coarse steps,** so the real ones may lie a few kN lower. The new runs use small steps, and one repeats version 2 that way.
- **Along the runners' webs** the runs stood 40 kN with 5.0% (2.5 mm) and 7.2% strain (2 mm) of 12. More than 40 kN there is still to be shown.
- **The tested place was a lucky one.** With the stone 1 cm farther along, version 2 would tear at about 35 kN by this rule.

## Cures for the sheet

| Way | kg | Tears at the slots, worst place (range of doubt) | Slots, m² | Open underside of the bay |
| --- | --- | --- | --- | --- |
| Version 2, slots 14 x 22 every 30 mm | 37.9 | 35 kN | 0.068 | 49% |
| a. The same slots every 50 mm | 38.4 | 46 kN (31 to 48) | 0.041 | 46% |
| b. Slots as before, 3 mm steel | 43.4 | 42 kN | 0.068 | 49% |
| c. Thirteen runners, 28 mm apart | 39.6 | a 30 mm stone rests on the runners; a 25 mm one reaches the sheet | 0.054 | 48% |
| d. Gaps without slots | 39.2 | no slot to tear at | 0 | 43% |
| **e. Slots 14 x 16 every 50 mm** | **38.6** | **64 kN (42 to 69)** | **0.030** | **46%** |
| f. The same in 2 mm steel | 32.9 | 51 kN (34 to 56) | 0.030 | 46% |

**e is chosen.** All keep 284 mm over the road. **f would save 5.7 kg** and is in the runs too: if every one of its runs passes with less than 9% strain, take it, since the house is over its limit on paper (59 kg by revision 17).

**The price is gas openings:** 0.030 m² of slots instead of 0.068. The fire study still has to judge that. If it needs more, way a is in the runs as well.

## Cures for the rear strips

The load came in through a small foot welded beside each strip, 48 mm off its middle. A jack anywhere under the rear half, 45 kN:

| Way | kg | Strip, share of strength | Load on the foot, its weld takes about 18 kN |
| --- | --- | --- | --- |
| As drawn | 0 | **1.42 FAIL** | **42 kN FAIL** |
| 1. Strip 18 instead of 12 mm thick below | +1.6 | 0.78 | **42 kN FAIL** |
| **2. Shoe on the guard right under each strip** | **+0.3** | **0.35** | **0** |
| 3. Jack only on the painted place | 0 | 0.28 | 8 kN; one near the rear brings 42 |

- **New finding: the foot's weld is weaker than the strip.** The foot meets the strip over only 4 mm. By hand it stands about 18 kN instead of the 29 we counted for the strip.
- **How 2 works:** the shoes are shimmed until they touch. The rear sleeves get 1 mm of play. Eight disc springs under each rear bolt head draw the guard up against the shoes and let an unloaded corner hang up to 2.9 mm lower. The feet then carry only the guard's weight.
- **Shims:** a gap of 0.5 mm at one shoe is harmless. At 1 mm the foot gets 11 of its 18 kN. Check at every fitting: 0.3 mm at most.
- **A shoe takes up to 44 kN,** nearly a whole jack at one corner.
- **The shoes press on the last cross flat, 26 mm past the runners' ends.** Only the two thin plates there carry the push across. By a rough sum they hold about 60 kN; the runs judge it. If they yield there: a 5 mm web under each shoe, 0.04 kg each.
- **The rear sleeves are also the nuts of the battery's corners.** The guard's bolt no longer jams them, so each needs its own lock and torque.

**Look at the fire floor after every lift under the battery, the painted place included.** The crossbar over the strips bends up about 5.5 mm with a jack at the painted place and up to 11 mm at the rear. Only 2.5 mm are free, so it presses on the fire floor both times. Its own strength is fine, 67% at most. More room above it, or a fire floor that takes this push, belongs to the battery and fire threads.

## Sideways and along the road

Only the four front sleeves sit tight now. 15 kN along the road bends them to 33% of their strength, 44% with one lost. Sideways at the rear end they stand about 13 kN by hand; a load for that is still to be set.

## The 40 kN for the stone

Kept as asked. It is our own number: nearly the whole 45 kN of a misplaced jack on one 30 mm point.

## Runs for the project's computer

`python sim/floor-pack-road/guard_mg3_run.py`

22 cases, two at a time, 33,000 to 43,000 elements; a case at the rear may repeat itself up to eight times. `2.5`, `2`, `wider` or `v2` runs one group. Result: `sim/floor-pack-road/rerun/guard_mg3.txt`. Setup as for `guard_mg_run.py`.

| Case | 2.5 mm | 2 mm | way a | version 2 |
| --- | --- | --- | --- | --- |
| Stone between two slots, the worst place, up to 60 kN | x | x | x | |
| The same with a fine mesh; stone at a slot's edge | x | x | | |
| Stone where the first runs had it, small steps | | | | x |
| Jack: painted middle; worst place with one front sleeve lost; near the rear end; right before an inner strip; the same with its shoe 0.5 mm short; rear corner | x | x | | |
| Sliding over a curb | x | x | | |

- **Stones are pushed on past 40 kN** to find the tear. PASS means it comes above 40. Version 2 is expected to FAIL.
- **The rear end hangs on a crossbar that gives way,** as the real one does. A run finds the loads there by repeating itself until they settle within 1 kN. That method was tried on a made-up guard, softer and stiffer than ours.
- **Pass also means:** less than 14 mm of rise under the cradles, and rear strips, foot welds and crossbar under their strength. The rise is measured against a battery that stays put, though the real one lifts along at the rear, so this mark is strict.
- **Outside these runs:** the fire floor's push back, a hit at speed, stones under 30 mm.

## A separate reader's ten findings

All worked in; these corrections are still to be read again. The three largest:
- The first choice, way a at 46 kN, fell to 31 to 40 when the rule was fitted another way. Now way e.
- The first runs held the shoes about 60 times too stiffly and would have hidden a weak rear end. Now the crossbar gives way.
- This page said to look at the fire floor only after a jack at another place. Now after every lift.

## Numbers that change

Entered in `params/th01.yaml`, revision 17, as provisional until the runs are in.

| Number | Version 2 | Version 3 |
| --- | --- | --- |
| Battery guard with sleeves and shoes, kg | 38 | 39 (33 if the 2 mm guard passes) |
| Battery complete, kg | 529 | 530 (524) |
| Slots in the guard, m² | 0.068 | 0.030 |

**For the battery thread:** trim the rear cradle plates to x 3,421 at the four shoes, shorten the four rear sleeves by 1 mm and lock them on their own, foot weld 18 kN. **For CAD:** `guard_mg.yaml`. In house draft 7 the second gas pipe clears the moved post by 11 mm bare, and the battery drops out with 3.0 mm to spare once the guard is off.

# Version 2, the record

Twelve runners closer together instead of nine, 2.5 mm steel, stiffer ends, eight spare blocks. Where it differs, version 3 above counts.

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
