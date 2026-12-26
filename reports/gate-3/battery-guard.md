# A stronger guard under the floor battery

2026-12-26, **version 4: the same guard under a battery frame that hangs 8 mm lower.** For the two MG RS230 of DEC-055 and trailer frame 1.1. Provisional.

- **Simulated:** the 2.5 mm guard passes all ten runs of version 3. The 2 mm guard is out.
- **Problem found:** a jack under the guard presses crossbar **and battery** against the fire floor.
- **Cure, by hand sums:** the battery's steel frame hangs 8 mm lower, its rear bar 12. With 45 kN under the guard at least 3.7 mm then stay free on paper, 1.9 after what the sum leaves out, 0.9 once the fire floor sags by its allowed 1 mm. Runs are prepared and still to come.
- **Second problem, found by the reader:** the front legs were hollow where the guard pushes. By hand the cradle plate there FAILS at twice its strength. Cure: a steel foot in each leg, together 1.1 kg.
- Files: `sim/floor-pack-road/frame_rise.py` (sums, result `frame_rise.txt`), `lower_frame.yaml` and `guard_mg.yaml` (for CAD), `guard_mg4_run.py` (runs).

| | Before | Now |
| --- | --- | --- |
| Guard's underside over the road, mm | 283.5 | **280.5** (280 is the limit of step R4; the axle tubes stay lowest, 230) |
| Air between battery and fire floor, mm | 6 | 14 |
| Air between crossbar and fire floor, mm | 2.5 | 14.5 |
| Air between guard and battery, mm | 34 | 29 |
| Slots in the guard, m²; bay open below | 0.030; 46% | the same |
| Guard with bolts and shoes, kg | 39 (37 in the battery list) | the same |
| Battery complete, kg | 530 | **531** |

## The push on the fire floor

The first sum took the front end as rigid and looked at the crossbar alone. **The front tube bends too, and it lifts the battery.** New sum: the whole frame and the guard as one elastic grid, the tubes free to turn at the rails, 45 kN at 54 places under one half (the other mirrors it). CALCULATED. A separate reader's own model gave the same within 0.3 mm.

| Part, mm | Highest rise | At the painted place | Curb, 30 kN | Free before | Free now | Spare on paper |
| --- | --- | --- | --- | --- | --- | --- |
| Rear strips | 10.4 | 6.9 | 4.0 | **2.5 FAIL** | 14.5 | 4.1 |
| Crossbar | 10.1 | 6.6 | 3.9 | **2.5 FAIL** | 14.5 | 4.4 |
| Straps over the front legs | 10.3 | 7.2 | 4.3 | **6.5 FAIL** | 14.5 | 4.2 |
| Battery, rear lifting ears | 10.3 | 6.9 | 4.0 | **6.0 FAIL** | 14.0 | 3.7 |
| Battery, front lifting ears | 9.5 | 6.9 | 4.1 | **6.0 FAIL** | 14.0 | 4.5 |
| Front tube | 8.4 | 5.6 | 3.2 | 10.5 | 18.5 | 10.1 |
| Corner plates | 4.6 | 3.4 | 2.3 | 6.5 | 14.5 | 9.9 |

**What the paper leaves out, about 1.8 mm:** shear in the tubes 0.36, a push of 47 instead of 45 kN 0.45, play in the M12 about 1 (ESTIMATED). Play in the side beams' M10 at the rear tube would add 0.8. **So these four become fitted bolts in reamed holes.** The tubes really rest farther in than counted, which helps by 1 or more. **So the fire floor may sag 1 mm at most, and at fitting at least 13 mm have to be measured over the battery and 13.5 over crossbar, strips and straps.** The fire floor's hold is still to be drawn.

## Ways out

| Way | kg | Highest rise of crossbar or strips / of the battery, mm | Verdict |
| --- | --- | --- | --- |
| **1. More free height: frame 8 lower, crossbar and strip tops 12** | **0** | 10.4 / 10.3, with 14.5 / 14 free | **Chosen** |
| 2. Stiffer: crossbar wall 8 instead of 5 | +4 | 9.2 / 9.5 | FAIL, 2.5 / 6 free |
| 2b. Every tube, beam and the bar of solid steel | +167 | 5.2 / 5.1 | FAIL at the crossbar |
| 3. Stop at the rear tube: two ties from the crossbar's middle | +2 | 9.6 / 9.5 | FAIL, the rear tube bends too |
| 3b. Stop at the axle hangers: crossbar led on to both sides | +6 | 10.4 / 10.2 | FAIL, hardly any help |
| 3c. Ties, both stops and thicker walls together | +33 | 7.2 / 7.1 | FAIL |
| 4. Raise the fire floor | 0 | 10.4 / 10.3 | out: it would use up the 10 mm of air under the house floor, which the fire study needs |

**A post through the fire floor is out as well:** the fire floor has to stay without a hole.

**What way 1 changes:**
- **Cross tubes, side beams, legs, strips, cradles and batteries move as one.** So the crash sums of DEC-055 stay. Only the crossbar sits 4 mm lower against the rest, and the strips end 4 mm lower with it.
- **At the rails** the bolts through the web stay in place. The angles' legs along the tube, the shoe under it and the two M12 move down 8 mm. In a 20 g crash the shared bolts get up to 1.4 kN more each, of 39: about 69% instead of 65.
- **Ground:** the guard alone moves only 3 mm down, because its sleeves get 5 mm shorter. Stones and curbs still meet an axle tube first, 50 mm lower. With a flat tire and the wheel on its stop about 101 mm stay instead of 104.
- **Guard against the cradles:** 9 mm are free instead of 14. By the same grid it comes 4.3 mm closer at most.
- **Gas:** the outlets go from z 528 to 520, and both pipes still fall all the way. 72 mm stay over the axle tube with 5 of tolerance, about 23 between crossbar and bare pipe, about 33 under the rear cross tube. **The 25 mm jacket has to start behind the rear cross tube,** or only 8 mm stay there.
- **Gas way out:** the slots stay as they were. The openings at both ends, between axle tube and cross tube, shrink by 5%, from 0.250 to 0.238 m² each.
- **Above the battery** the air grows from 6 to 14 mm. More air to cool it, and also about 13 litres more room where gas can gather. **The fire and gas studies have to judge the last three points.**

**The rule after a lift stays for now:** only a professional lifts there, on the painted place, and looks at the fire floor. It can go once the frame's runs pass and a real lift has been measured.

## Strength under the jack

45 kN at the worst place of each part, by hand:

| Part | Share of strength |
| --- | --- |
| Front tube / crossbar | 66% / 70%; 73% / 78% if the steel beside welds has only 0.9 |
| **Cradle plate over the hollow front leg, as drawn** | **198% FAIL** |
| New foot in the front leg: plate 66 x 66 x 8 with cut corners, steel 700, M10 thread, welded to the four walls | 63% |
| Front sleeves, yield 640 or more (plain S235 would FAIL) | 56% |
| Straps over the front legs / their welds | 51% / 27% |
| Side beams' M10 / crossbar's end welds | 36% / 49% |
| Tube ends: M12 / M16 in the rail | 27% / 23% |

**The guard itself** stands 45 kN anywhere but along its two free sides. There its own sum gives about 41 kN; 31 are asked.

## Results of version 3's runs

SIMULATED on the project's computer, every line in `sim/floor-pack-road/rerun/guard_mg3.txt`.

| Sheet | Runs | Stone of 30 mm tears it at, 40 kN asked | Most strain with a jack, 12% tears |
| --- | --- | --- | --- |
| **2.5 mm** | **10 of 10 pass** | 59.5 kN; 52.4 with a fine mesh | 0.5% |
| 2 mm | 10 of 10 pass | 50.1; 42.5 with a fine mesh, strain 11.1% at 40 kN | 4.8% |
| 2.5 mm, longer slots | 1 of 1 passes | 56.0 | only the stone was run |
| Version 2, to check our rule | FAIL, as expected | 32.9 | only the stone was run |

- **2.5 mm stays.** At a slot's edge the coarse run gives 55.6 kN; a fine one may give about 49 (CALCULATED).
- **The fine mesh lowered the tear by 12%,** so one finer still is in the next runs.
- Rear strips carry 32% of their strength, the rear feet nothing.

## Answers for CAD

- **`x_from: 2787` is the front edge of the first slot:** it runs from 2,787 to 2,801, the last from 3,337 to 3,351. The runs had it so; the drawing has to move its slots 7 mm to the rear.
- **Holes at the rear bolts:** the four rear bolts become M8 with a head of 13 mm and eleven disc springs 16 x 8.2 x 0.8. The hole shrinks from 23 to 17 mm. So 2 mm of steel stay to the side flats and 4.5 to the cross flats, and the weld at the two outer holes goes on the outside. They only hold the guard up: 0.3 kN each. An unloaded corner may hang 2.8 mm lower, 3.3 are free.
- **Sleeves:** steel with yield 640 or more, two flats of 15 mm, a 1 mm tab washer above each. Front 22 mm high, M10 right through. Rear 19 mm, M10 from above, M8 from below, 8 mm of full thread each; bolts M8 x 35 shortened to 32.
- **Locks:** each sleeve is also the nut of a battery corner, so the tab washer holds it, and a spanner holds its flats whenever a guard bolt is turned. The rear bolts get steel wire through drilled heads to a hole in the rear cross flat, above the lowest face.
- **Underside:** every weld ground flush.
- **New parts:** four front feet, `front_foot_1` to `4` in `lower_frame.yaml`.

## Runs still to come

`python sim/floor-pack-road/guard_mg4_run.py`

Ten cases, two at a time; result `sim/floor-pack-road/rerun/guard_mg4.txt`. `frame` or `guard` runs one half.

- **Frame, five cases, 45 kN:** jack at the front end's middle and corner, painted middle, rear end's middle and corner. The lower frame as solid walls, 23,000 elements, steel 700 at 0.9 of its strength, plain plates at 0.8. The load goes on and comes off again. **PASS** means every part keeps 3 mm to the fire floor, at most 0.5 mm of rise stays once the load is off, and the tubes' ends hold the whole load. The 3 mm cover the 1.8 above and 1 mm of sag.
- **PASS leaves out:** bolts and welds, which stand on the hand sums above; play in bolts; the bend of the rails. Batteries and cradles are left out too, though they would help.
- **Guard, five cases, 2.5 mm:** 30 mm stone at a slot's edge with a fine mesh and one finer still, between two slots finer still, right on a runner; a jack at the free side, pushed on from the 31 kN asked to 45.
- **Outside all runs:** a hit at speed, stones under 30 mm, sideways load at the rear end, fire.

## What the fresh reader found

Two separate readers. The first had ten findings; after they were worked in, the second read the final sizes and had seven, worked in as well. **The last corrections are still to be read again.** The first confirmed the rise and the choice of way 1 and both cleared the sizes as a provisional layout for CAD. **Final drawings wait for the runs.** The largest findings:
- The hollow front legs, above.
- With the guard at 275.5 mm the house would have failed its own limit of 280 at step R4. Now 280.5 as drawn. **Under its own weight the frame hangs lower: 0.3 mm of bend plus up to 1 of bolt play, so 279 to 280 without a cure.** Cure: thin steel packers at the tubes' ends at fitting, until 280 or more is measured with batteries and guard hung.
- The frame's runs could have said PASS with bent steel, and held the tube ends against twist, which flattered them by 0.6 mm. The first mending still held the ends; the second reader measured 0.6 mm too kind. Now each end rests on one upright line, and a test checks it.

## Numbers that change

For "Keep shared numbers and rules current"; `params/th01.yaml` is untouched. Guard's underside 280.5 mm, battery's underside 346.5, gas outlets z 520, air over the battery 14. Battery complete 531 kg (530); guard 39 and slots 0.030 m² stay. Step R4 says "284 drawn": now 280.5. **`ICD-14` asks 30 mm of air between guard and battery: 29 are left, 1 short.** Its owner decides; the guard comes about 6 mm closer at most (CALCULATED).

**For the battery thread:** DEC-055 and `dec-055.yaml` take the heights and the front feet of `lower_frame.yaml`. **For the trailer thread:** both battery tubes sit 8 mm lower in the rails, z 550 to 630.

# Version 3: slots and shoes

By hand before its runs; the results stand above. Heights here are those before the frame went 8 mm lower.

## What the runs of version 2 taught us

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

**The price is gas openings:** 0.030 m² of slots instead of 0.068. The fire study still has to judge that. If it needs more, way a passes its one run as well (tears at 56 kN).

## Cures for the rear strips

The load came in through a small foot welded beside each strip, 48 mm off its middle. A jack anywhere under the rear half, 45 kN:

| Way | kg | Strip, share of strength | Load on the foot, its weld takes about 18 kN |
| --- | --- | --- | --- |
| As drawn | 0 | **1.42 FAIL** | **42 kN FAIL** |
| 1. Strip 18 instead of 12 mm thick below | +1.6 | 0.78 | **42 kN FAIL** |
| **2. Shoe on the guard right under each strip** | **+0.3** | **0.35** | **0** |
| 3. Jack only on the painted place | 0 | 0.28 | 8 kN; one near the rear brings 42 |

- **New finding: the foot's weld is weaker than the strip.** The foot meets the strip over only 4 mm. By hand it stands about 18 kN instead of the 29 we counted for the strip.
- **How 2 works:** the shoes are shimmed until they touch. The rear sleeves get 1 mm of play. Disc springs under the rear bolt heads draw the guard up against the shoes and let an unloaded corner hang up to 2.9 mm lower. The feet then carry only the guard's weight.
- **Shims:** a gap of 0.5 mm at one shoe is harmless. At 1 mm the foot gets 11 of its 18 kN. Check at every fitting: 0.3 mm at most.
- **A shoe takes up to 44 kN,** nearly a whole jack at one corner.
- **The shoes press on the last cross flat, 26 mm past the runners' ends.** Only the two thin plates there carry the push across. By a rough sum they hold about 60 kN; the runs judge it. If they yield there: a 5 mm web under each shoe, 0.04 kg each.
- **The rear sleeves are also the nuts of the battery's corners.** The guard's bolt no longer jams them, so each needs its own lock and torque.

## Sideways and along the road

Only the four front sleeves sit tight now. 15 kN along the road bends them to 33% of their strength, 44% with one lost. Sideways at the rear end the four front sleeves alone stand about 13 kN by hand (more now that they are shorter); a load for that is still to be set.

## The 40 kN for the stone

Kept as asked. It is our own number: nearly the whole 45 kN of a misplaced jack on one 30 mm point.

## A separate reader's ten findings

All worked in; these corrections are still to be read again. The three largest:
- The first choice, way a at 46 kN, fell to 31 to 40 when the rule was fitted another way. Now way e.
- The first runs held the shoes about 60 times too stiffly and would have hidden a weak rear end. Now the crossbar gives way.
- This page said to look at the fire floor only after a jack at another place. Now after every lift.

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
