# Frame of the shorter gooseneck, version 1

> 2026-12-25. Status: Concept, for layout and CAD. Data for drawing: `chassis/frame-v1.yaml`. Models: `sim/gooseneck/neck_frame.py`, `foot.py`, `savings.py`, `rail_local.py`, `legs.py`, `compare.py`, sizes in `neck.yaml`. Trailer: DEC-036. The frame of the older 8.6 m gooseneck is in this file's history.

**Question:** can neck, risers and lower frame of the 7.4 m house carry bumps, bends, braking and the parked house at 5,670 kg, and what do they weigh? (VT-02, VT-03, SYS-001)
**Answer:** **on paper yes, at 88 km/h, with 1.85 or better on yield where 1.5 is asked.** The frame weighs about **1,590 kg, range 1,460 to 1,770,** with axles and wheels, without a spare wheel. Its life of 80,000 km hangs on a guessed ride. Nothing was built or measured, and no licensed engineer has seen it.

## What it is

- **Neck:** two steel 8 in beams, the front 0.9 m lighter, a closed tube at the hitch, one light channel ahead and one in the corner, two flat braces.
- **Both corners are one bent piece of plate a side.** Upper: inner radius 250 mm, web 8, flanges 16. Lower: radius 200, web 14, flanges 18, steel of 450 yield; it runs on as the overlap bolted to the rail. Earlier corners from welded beams with gussets wore out too early.
- **A 4 x 3 in tube between the two lower corners,** bolted on with end plates. A weld on the corner's web there would have used 1.2 to 1.5 of its life.
- **Rails:** 12 in aluminium channel, flanges outward, with 12.7 mm plates on the web behind the overlap and beside the axles. Four aluminium cross-members at x 3,305, 3,890, 4,500 and 7,100, and the battery's two steel tubes at 5,061 and 6,129 (DEC-055).
- **Axles:** middle 5,630 mm behind the pin, tubes 6 x 4 in, wall 6.35 mm, at 230 to 382 mm above the road so that they pass 12.5 mm under the rails, in a notch of the hangers. That is the lowest part of the house.
- **Heights:** top of the rails 699.5, underside of the floor 700, finished floor 845, 8 mm more than before because the floor is drawn 145 mm thick.
- **Rear guard bar:** 120 mm further back than drawn before, on plates that run straight back from the rails, so that the battery's gas pipes rise between bar and wall. Place only, not run on this frame.

## Results

SIMULATED, sections and weld classes ASSUMED. 5,670 kg, up to 22.5% on the hitch, frame alone and with a shell on stiff and hinged joints.

| Part | Lowest on yield, 1.5 asked | Case | Use of the life limit |
| --- | --- | --- | --- |
| Neck beams | 3.9 | 3 g shock | 0.92 |
| Neck, light front part | 2.7 | 0.5 g sideways with 0.4 g braking | 0.84 |
| Upper corner, plate model | 2.3 | 3 g | 0.81 planned nose, 0.85 light nose |
| Lower corner, plate model, steel of 450 yield | 2.5 | 3 g | 0.86 planned nose, **0.95 light nose** |
| Neck cross-members | 2.7 | sideways with braking | 0.07 |
| Beam at the hitch, plate model | **1.85** | house brakes dead, truck stops both at 0.5 g | 0.64 |
| Tube between the feet | 3.0 | sideways with braking | not judged |
| Rail, plate model | 1.86 | 3 g, web behind the front plate | 0.53 without holes in the flanges, **1.00 with** |
| Rail beside the axles, plate model | 1.86 | 0.5 g sideways | not judged |
| Axle tube / hangers | 3.5 / 3.7 | sideways | 0.86 / 0.56 |
| Cross-member ends: rail bolts, angle, tube bolts | 5.1 / 8.2 / 1.66 | worst of all cases | not judged |
| Hanger bolts, shared with the battery's tubes, ten M16 | 41% of the grip | braking 0.8 g | 0.49 in the web, 0.63 in the hanger |
| Overlap bolts | 17 kN on one M16, friction holds 22 | 3 g | |


- **Life** means use of the limit for 80,000 km at 0.20 g rms, over 1 misses. **The 0.20 g is a guess.** At 0.30 g every use rises 1.5 times and the corners last about 24,000 km. A cheap acceleration logger on the first drives has to settle it.
- **Wheels:** the first wheel lifts at about 0.5 g sideways, the model tips between 0.55 and 0.60. With body lean 0.45 to 0.50 on the road (reviewer's estimate). An earlier message of ours put it lower; that was a fault in the search for lifted wheels, now replaced.
- **A light nose is the foot's hard case:** at the same hitch load, less weight ahead of the riser bends it more. 540 kg, the lightest the weight list allows, is run. So no loading rule is needed.

## Found in the last runs

- **The plates beside the axles were too thin.** With 8 mm the rail's web there reached 1.34 at 0.5 g sideways. Now 12.7 mm: 1.9 at the axles' final place.
- **The axles stood in the wrong place in our runs at the heaviest hitch load:** 90 mm too far back, because the program moved them to reach that load. They now stay at 5,630 and the load moves instead. In the beam model the corner loads fall 1 to 7%, so the corner runs, done before, are on the hard side. They were not repeated.
- **The axle tubes ran through the rails** (found by the first whole-house model). They now hang 54 mm lower, and 26 mm further back because the arm stands steeper. Corner loads change by less than 0.3% (run at 46 mm).

## Limits that belong to version 1

| Limit | Value |
| --- | --- |
| Total | 5,670 kg |
| On the hitch | 1,225 kg on the scale, for the truck's sake. The frame was run to 1,276 |
| Speed | 88 km/h |
| Axle place | 20 mm either way of 5,630, drilled after weighing the bare house, then fixed. No slots |
| Holes | none in the rails' flanges from x 2,300 to 5,000, none in any flange of neck, corners or riser |
| Welds | none on the axle tube near its hangers, none on the lower corner's web and flanges beyond those drawn |
| Front legs | rated 52 kN each, twice the worst load. Never test an anchor while one leg stands low |

## Weight

The reviewer's 1,580 kg, from parts each with a low, likely and high weight, plus 12 for the thicker plates beside the axles, rounded. The sum of the likely values is 1,543; most parts can only turn out heavier. All parts with weights and places are in `chassis/frame-v1.yaml`. The spare wheel rides in the truck. Weakest figure: the axles, 291 kg, without a maker's sheet.

## Checks

- Five separate reviews by someone other than the author. They withdrew two of our answers (the first foot, and the tipping figure) and moved the tube between the feet.
- The reviewer ran the lower corner on their own with the aluminium rail beside it, checked the wheels in five cases (forces balance to 41 N) and the lower flange by hand.
- Corner models on two meshes, 9 and 6 mm: at most 0.07 apart in life use. Rail plates on 20 and 12 mm: at most 0.5 apart where the safety is over 4, 0.05 where it is lowest.

## Open

The clamp that holds the axle tube to its hangers (one on a single face could use twice the hanger's life, reviewer's estimate; check it before steel is cut), the axle maker's chart for a hub 84 mm above the tube, bolts and end plate of the tube between the feet, weld of the lowered neck member, slip and heat in the overlap, a trial piece bent and welded, legs, jacks and pads as real parts, coupler and safety chains, rear guard and lamps, crash sums for the battery, the wider track of 2,160 mm, the truck's rear axle and tyres, a frame and body run together. **A licensed engineer has to review it before anything is built or towed (DEC-020).**

**Older outputs:** `compare.txt`, `rail_local.txt`, `rail_both.txt` and `legs.txt` were made on earlier forms of the frame and were not repeated. Version 1 stands on `savings.txt`, `foot.txt` and `hanger_bolts.txt`. `savings.txt` was run with the axle tubes 8 mm higher and 26 mm further forward; the parts near the axles were run again at the final place.
