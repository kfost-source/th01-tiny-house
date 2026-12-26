# The whole house on floor plan 5, draft 10 in FreeCAD, STEP and Blender

> **Newer: [draft 11](house-draft-v11.md)**, with the mended plumbing, the garden flap on its rubber seat and the second reading of this draft's last mends.

**2026-12-26. Design draft for looking at and for finding conflicts. Release comes later. Strength, tightness, water, smoke, safety and legality are all unproven.**

**Result: all three programs match and the clash check finds 0 overlaps, on the road and set up at home.** Draft 9 ([its page](house-draft-v9.md), which counts for everything named nowhere here) with three changes: battery guard version 5, the garden fan's box in place of the drying duct, and the drinking water over the aisle with walls in the garden tanks. Shared numbers revision 20.

Two sets of files: `th01-house-draft-v10` on the road, `th01-house-draft-v10-home` with both doors' steps hung. They lie in `cad/freecad`, `cad/step` and `cad/blender` on the owner's computer, outside the repository. Pictures, all at home: `reports/gate-2/house-draft-v10/`. New views: T fan box and channel, X under the sink, Y walls of the garden tanks.

## What was run

```
model th01-house-draft-v10, parameters revision 20, job ed7ce822ce98b7fb, 785 part numbers, 1684 placed parts, mesh detail normal
FreeCAD to STEP     PASS   25278 of 25278 checks
FreeCAD to Blender  PASS   30330 of 30330 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   5247 close pairs in 2 states and 0 steps of movement, 0 unplanned
    travel: 0 overlaps of 0 kinds; home: 0 overlaps of 0 kinds
FAIL parts list: differs from the released list; no released parts list
RESULT: FAIL, without Onshape
model th01-house-draft-v10-home, parameters revision 20, job e60fc8424ca32292, 785 part numbers, 1801 placed parts, mesh detail normal
FreeCAD to STEP     PASS   27033 of 27033 checks
FreeCAD to Blender  PASS   32436 of 32436 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   5247 close pairs in 2 states and 0 steps of movement, 0 unplanned
FAIL parts list: differs from the released list; no released parts list
RESULT: FAIL, without Onshape
375 passed in 275.99s (0:04:35)
license lines: all match, 0 corrected
```

**Whole test set: 2,088 passed, 8 skipped** (without `test_server.py`, which needs a module this computer lacks, and `test_fire_model.py`, another branch). The remaining FAIL line has one reason: a draft has no released parts list. `battery_way.py` and `garden_pipes_fit.py` were run again, the second with PASS 0. The clash check finds parts that overlap; leaks, doors that swing and gaps that should be closed are outside it. In the first build one hose failed Blender's "one closed solid" check; it is now drawn as main and branch and passes.

## What is new in the drawing

- **Guard version 5, provisional:** top sheet 3 mm at z 314.5 to 317.5, slots 14 x 16.5 with corners of 2. Runners, strips and slanted front keep 2.5. Drawn mass 38.8 kg (CALCULATED from volume), 39 with bolts in the battery's list.
- **Garden fan's box, provisional:** the duct, its flap and both holes are gone. A box of 500 x 120 x 160 sits on the garden's front with three fans, two flap blades and a grille turned 30 degrees to the rear. Blades are shut on the road and open at home.
- **All pipes, tank walls and the can are provisional:** the plumbing branch is being mended (weight, cooling after a leak, frost valves), and every one of these parts carries the word in its name.
- **Water over the aisle:** cold and hot pipe with foam in a closed channel, a raised lid over both air inlets, covers at the bath, the kitchen and the water bay, frost valves and two funnels that stay in the house. The two holes and pipes under the kitchen floor are gone.
- **Water from the air:** hose with gutter, cup, can of 9 L under the sink, tray under the air exchanger.
- **Garden tanks:** one lift-out wall in each of three tanks, on twelve pegs. A test lifts each wall 30 mm past its pegs.
- **Around it:** the linen cabinet is 55 mm narrower for a closed strip with both pipes; the worktop has one hole with a collar.
- **Weight:** the new water, tray and tank parts come to about 11.7 kg as drawn (CALCULATED from volume and list values). The shared numbers were left alone.

**Choices made here, for their threads to look at:**

- The climate page counts three upper garden panels of 513 mm. The drawing has two of 769, so the first one is split at its full width: film below, fixed sheet with the box above.
- The channel's crossings run on to the walls, which closes two open corners. Peg heights 90, 190 and 290 are ASSUMED.

## Guard version 5: seven runs pass, ten have NO RESULT

`python sim/floor-pack-road/guard_mg5_run.py` ran here to its end, every line in `sim/floor-pack-road/rerun/guard_mg5.txt`. **The question it was made for is still open: every place reads NO RESULT,** since a place needs all three meshes and only the coarse one gave an answer. The guard stays provisional.

| Coarse mesh, cells 2.4 mm (SIMULATED) | Asked | Result |
|---|---|---|
| 3 mm, stone at a slot's edge | 40 kN | PASS, 5.8% of 12 at 50 kN |
| 3 mm, stone over a slot | 40 | PASS, 4.6% at 50 |
| 3 mm, stone between two slots | 40 | PASS, 4.4% at 50 |
| 3 mm, stone on a runner | 40 | PASS, 7.5% at 50 |
| 3 mm, jack before an inner strip | 45 | PASS, 0.1% at 45 |
| 3 mm, jack at the free side | 31 | PASS, 0.5% at 31, 3.5% at 45 |
| 2.5 mm, stone at a slot's edge, for comparison | 40 | PASS, passes 12% at 47.7 |

**Why the finer meshes stop:** the solver CalculiX crashes (memory access error 0xc0000005) 10 to 25 seconds after its start. The mesh of 1.7 mm has 77,377 nodes; it crashes with 1, 2, 4 and 10 cores alike, at about 2.4 GB, with 6 GB of the computer's memory free. The coarse mesh has 50,682 nodes and runs. So the cause fits a size limit in the solver's equation part (a guess, still to be proven), and running it again as it is would give the same. Only 7,725 of the 77,377 nodes lie within 60 mm of the stone.

**The follow-up runs were left out:** `light` was meant for a pass and `4` for a fail at the slot's edge, and there is neither yet.

**For the battery thread, recommended:** keep the fine cells round the stone and make the mesh coarser elsewhere, so that the runs of 1.7 and 1.2 stay under 68,000 nodes. That size runs here to its end.

**Meshes in between, an extra outside the planned runs** (`sim/floor-pack-road/guard_mg5_between.py`, lines in `rerun/guard_mg5-between.txt`). Stone at the slot's edge, 3 mm sheet, each pushed on to the full 50 kN:

| Cells, least number of cells, layers | Nodes | Mean strain at 40 kN | at 50 kN, 12% allowed |
|---|---|---|---|
| 2.4, 1, 2 (planned coarse mesh) | 50,682 | 2.0% | 5.8% |
| 2.2, 1, 3 | 60,163 | 2.6% | 7.3% |
| 1.7, 1, 2 | 58,260 | 3.0% | 8.2% |
| 1.9, 2, 3 | 65,348 | 3.2% | 9.7% |
| 1.7, 2, 3 | 68,183 | 3.2% | 9.8% |

All pass, and the last two agree. This is a good sign for 3 mm, and the planned meshes of 1.7 with four layers and of 1.2 still have to confirm it. Two more meshes (1.7, 2, 2 and 1.2, 3, 2) were stopped for a pause.

All seven coarse runs reached their full push (50 kN for stones, 45 for jacks), checked line by line after a mend in pull request 112 to how the script judges a place. That mend is outside this branch and leaves these seven lines as they are.

## What the separate reader found

Twelve findings; the reader looked before the mends, and the mended places wait for a second reading.

**Mended:** slots in the channel's floor at both low ends (leak water would have dropped out beside the hob); a slot and a paper-thin floor at the high point; the lid's open underside; the gutter that ended before the kitchen cover; the frost lines' fall (2%, now 3.1); the flat floor at the bath end; the kitchen cover, which now stands inside its collar. New tests send rays round the channel and keep these shut.

**Open, for the climate thread:**

- **The garden flap leaks when shut.** About 44 cm² stay open round the blades, and this flap has to hold back smoke and refrigerant. The page's sizes have the same gaps. It needs a stop frame with rubber all round.
- Nothing carries the air exchanger yet. Its tray reaches past it on every side, so the shelf cannot hold it from below.
- The film panel under the fan can rise only 4 mm, so its clips must let it tilt out.
- The bath door needs 300 cm² free; the door itself is still to be drawn.

**Open, for the plumbing thread:**

- Tees at the high points, pipes from the kitchen drops to the frost valves, the splash plate at the spout and a strap for the can.
- The can meets a hinge arm by 2 to 7 mm on its way out. 7 mm further to the front cures it.
- The basin's frost line ends about 30 mm before the floor hole it has to join, the kitchen's before the sink's drain. Traps' real sizes are still to be chosen.
- The basin's cover stands 0.3 mm beside the folding basin.
- From its page: the frost point SAF-22 at the front corner and shaking of the tanks are open.

**Still open from draft 9:** handrail height, root tray's spout, catch tray 10 mm short, floor tray with leak sensor, 2 mm for the folded steps, bolts and locks of the battery, pipes and tanks under the floor.

## To repeat it

As on draft 7's page, with `TH01_NAME=th01-house-draft-v10`. Way of the pipes: `water/plumbing/plumbing.yaml`; sizes chosen for the drawing: `cad/route/ceiling_water.yaml`. `tests/test_water_fan_guard_cad.py` holds drawing and pages together.
