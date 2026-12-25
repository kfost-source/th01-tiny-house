# The whole house on floor plan 5, second draft in FreeCAD, STEP and Blender

**2026-12-25. Design draft for looking at and for finding conflicts. Still to be released, review by a second person still due, nothing here is shown to be strong, tight, safe or legal.**

Stands on: floor plan 5 (gate2/interior-short 5844de14), trailer frame version 1 (gate1/neck-frame d4b363aa), battery in the floor (gate2/floor-pack afbea51a), garden plumbing (gate3/machine-in-house cf52e594), parts library (gate2/parts-library baae4a91).

Files: `cad/freecad/th01-house-draft-v5.FCStd`, `cad/step/th01-house-draft-v5.step`, `cad/blender/th01-house-draft-v5.blend`. The Blender file has plants, kitchen things and a duvet added for the pictures; they are not parts of the design. FreeCAD and STEP carry no colors. Pictures: `reports/gate-2/house-draft-v5/`.

## What was run

```
model th01-house-draft-v5, parameters revision 11, job 5cc4ed324298b4af, 575 part numbers, 1092 placed parts
FreeCAD to STEP     PASS   16398 of 16398 checks
FreeCAD to Blender  PASS   19674 of 19674 checks
FreeCAD to Onshape  NOT RUN
clash check FAIL   2542 close pairs in 2 states, 3 unplanned
    travel: 2 overlaps of 2 kinds; home: 1 overlaps of 1 kinds; each counted once: 2 of 2 kinds
RESULT: FAIL
```

FAIL has two reasons: the conflict below, and a draft has no released parts list. The first draft had 41 kinds of overlap. The parity checks were run before `dress.py` added surfaces and plants; it moves and reshapes no part.

The drawn mass, 3,526 kg, is **not the weight of the house**. Blocks carry the plan's figures and many parts are missing.

**The conflict that is left:** the return pipe of the high shelf (GRW-DOS-3532) runs through the wall shoe and the end bar of the dosing machine's road holder (GRW-DOS-2121, 2101), at the machine's front end near the sun wall, 1.2 m over the road, 1.5 cm3 at most. The pipe or the shoe has to move about 40 mm. Not solved here, because both ends belong to the garden's side.

**Overlaps are all this check sees.** It does not see gaps, things that cannot be reached or put in, or missing supports.

## Battery's way in and out (SIMULATED, `python cad/route/battery_way.py`)

- Drops straight down with the axles 20 mm forward, at their place or 20 mm back, **only with nothing fitted on the gas outlet**. Smallest gap 3 mm.
- With 35 mm fitted on the outlet it touches the rear axle tube when the axles stand 20 mm forward, and in two of three places when the axle clamps are counted. Nothing may stay fitted there while a battery goes up or down.
- Its steel ring goes in from above: 3 mm to the 12 mm hangers, 1 mm to the glued angles. One millimetre is less than any builder's tolerance, so the angles need to give way or go in later.
- Axles are drawn at 5,630 behind the pin. The frame's file plans 5,610, which lies inside the range tried.

## Part by part, block, missing

- **Part by part:** shell with skins and foam, windows, glass door, ladder plates and grab bars, kitchen, bed and clothes cupboard, bath, table and stools, stairs, garden rack, trays, lamps and glass front, garden tanks and pipes, light model of the dosing machine and its road holder, battery ring, battery gas pipes, trailer frame.
- **Plain blocks (86 part numbers):** water tanks, water heater and treatment, climate units, air ducts, cupboards at the entrance, electrical boxes, dryer (place still open), solar panels, side walls 1, lamps and plate at the rear, switch box outside, batteries, bought garden window, clear films.
- **Missing:** house plumbing and all pipes under the floor from plumbing's list, cables, frame joints and bolts, springs, brakes, legs, jacks, lights, chains, two backing plates behind the outside switch box, strip over the garden's cross rail, kitchen window, stair landing, the hood's air flap, truck.

## Open points

1. Garden's side: the six points at the end of `reports/gate-3/garden-pipes.md`. The first tray is 40 mm shorter now (their point 4); side wall 1 in two pieces with hooks, the rack's lowest tie at z 518 to 543 and folds of 25 at most are still to be drawn.
2. The fixed grip at the front door and the grab bar in the bath wall were the same bar. It is sunk into the wall with a closed box (SHL-WIN-2305). Its fixing is still to be calculated.
3. The bed's boards stand 2 mm off the floor to clear a glued angle.
4. Seen in the pictures: the fire extinguisher stands in the way at the foot of the stairs, on the way out from the bed. By floor plan 5 it covers y 1,612 to 1,712 at x 1,172 to 1,262; the stairs run from y 1,638 to 2,146, so 434 of their 508 mm stay free beside it (CALCULATED). Its place needs another look.
5. No separate reader has looked at this draft. The dosing machine's holder needs one too.
6. Three programs that came with the garden's branch carry a license line that `tools/license_check.py` wants different: `dosing_machine_full.py`, `dosing_machine_source.py`, `garden_pipes_fit.py`. Left for their author.

## To repeat it

Set `TH01_PLAN` to the plan file of gate2/interior-short 5844de14 and `TH01_NAME=th01-house-draft-v5`, then `python cad/route/build.py house_detail` (2 minutes) and `python cad/route/battery_way.py`. Pictures: `python cad/route/dress.py JOBFOLDER cad/route/house_shots.yaml OUT.blend PICTURES --plan PLAN --surfaces interior/scheme/surfaces.yaml`.
