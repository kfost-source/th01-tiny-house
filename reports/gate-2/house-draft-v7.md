# The whole house on floor plan 5, draft 7 in FreeCAD, STEP and Blender

**2026-12-25. Design draft for looking at and for finding conflicts. Not released. Nothing here is shown to be strong, tight, safe or legal.**

Stands on: main 0e1fab4b (floor plan 5 with the ways out, trailer frame 1.1), realistic parts of draft 6 (gate2/parts-library-2 28640483), battery guard version 2 (gate3/battery-guard ff1c6e6c), wiring plans (gate3/wiring-plans 0110818c), leak trays (gate3/gas-leak-fix fa8c382).

**Two sets of files**, because some things stand there only at home: `th01-house-draft-v7` is the house on the road, `th01-house-draft-v7-home` the house set up, with both doors' steps. Each in `cad/freecad`, `cad/step` and `cad/blender`. The Blender file of the home set also has colors, plants, kitchen things and a duvet for the pictures; they are not parts of the design. Pictures: `reports/gate-2/house-draft-v7/`, all of them at home.

## What was run

```
model th01-house-draft-v7, parameters revision 16, job 6d4e66be1cea0deb, 678 part numbers, 1446 placed parts, mesh detail normal
FreeCAD to STEP     PASS   21708 of 21708 checks
FreeCAD to Blender  PASS   26046 of 26046 checks
FreeCAD to Onshape  NOT RUN
clash check FAIL   2704 close pairs in 2 states and 0 steps of movement, 3 unplanned
    travel: 2 overlaps of 2 kinds; home: 1 overlaps of 1 kinds; each counted once: 2 of 2 kinds
RESULT: FAIL, without Onshape
model th01-house-draft-v7-home, parameters revision 16, job ee6bd20c3b1e03bd, 678 part numbers, 1497 placed parts, mesh detail normal
FreeCAD to STEP     PASS   22473 of 22473 checks
FreeCAD to Blender  PASS   26964 of 26964 checks
FreeCAD to Onshape  NOT RUN
clash check FAIL   2704 close pairs in 2 states and 0 steps of movement, 3 unplanned
    home: 1 overlaps of 1 kinds; travel: 2 overlaps of 2 kinds; each counted once: 2 of 2 kinds
RESULT: FAIL, without Onshape
127 passed in 33.53s
license lines: all match, 0 corrected
```

FAIL has two reasons: the garden pipe below, and a draft has no released parts list. The parity checks were run before `dress.py` added surfaces and plants. The drawn mass is **not the weight of the house**.

**The conflict that is left:** the garden pipe GRW-DOS-3532 runs into the wall shoe and the end bar of the dosing machine's road holder (GRW-DOS-2121, 2101). The garden thread owns that fix.

## What is new in the drawing

- **Trailer frame 1.1:** turned tube behind the neck with four ribs, inside plates to 3,758 behind the pin, two shorter cross-members, one-piece guard arms, floor brackets on the rails and on the neck, two sleeves for the front steps.
- **Steps at both doors,** hung on the frame, the same flight twice (`cad/route/door_steps.yaml`). On the road the rear one is only an empty room of the plan's size.
- **Ways out:** main switch on the bath wall, extinguisher on bay panel 1, grip at the top stairs, power bay behind two screwed panels, a rolling front on the entrance cupboard instead of a door that would hit the main switch, side lamps and two front lamps.
- **Battery guard version 2** with its slots, runners and blocks, and the pipe guard's moved post. **The second gas pipe clears that post by 11 mm when bare.** A 25 mm jacket there would hit it.
- **START and BOX buttons** for each battery half under a clear lid below the main switch; **reset box** beside the breaker panel, also with a lid. Its place is a proposal, layout has not agreed yet.
- **Leak trays with 4 and 3 fans** under the two climate units, provisional. **No dryer**, provisional.

## Does the climate unit's air hit the tray?

**Yes, when it blows steeply down** (CALCULATED from the drawn unit, whose outlet shape is ASSUMED). The outlet's lower edge sees the tray's lip at 31 degrees down, its middle at 46, its upper edge at 59. So the stream starts to hit the lip at 31 degrees, half of it does at 46, all of it from 59 on. The gas report had put the limit at 39. The unit's flap itself does not touch the tray in its drawn, shut place. Heating usually blows steeper than that, so this can still sink the tray. The maker's drawing of the unit decides.

## Guard under the battery: 26 simulations (SIMULATED, CalculiX)

All lines: `sim/floor-pack-road/rerun/guard_mg.txt`. Run with `python sim/floor-pack-road/guard_mg_run.py`; the solver needs the toolset's `mingw-w64\bin` folder on the path.

- **22 of 26 pass, 4 fail.** All four failures are the 30 mm stone between two runners at 40 kN. The chosen 2.5 mm sheet tears at 38 kN, the 2 mm sheet at 37, and at 34 when it is soft beside the welds. **So the chosen guard is not passed.** The hand sums had it just holding (0.96).
- **Two lines that say PASS carry a warning:** with a jack near the rear end one rear strip of the battery's frame takes 31.6 kN (2.5 mm) or 32.1 (2 mm), and it is good for 29. That needs the painted jack place or stronger strips.
- Jacks at the painted middle, at the worst place and with lost sleeves pass in both thicknesses.

## Battery's way in and out (SIMULATED, `python cad/route/battery_way.py`)

With the longer guard drawn: drops straight down with nothing on the gas outlet, axles 20 mm forward, in place or 20 mm back; smallest gap 3 mm. With 35 mm fitted on the outlet it touches the axle tube when the axles stand 20 mm forward. With the axle clamps counted as well it also touches with the axles in place. So nothing may stay fitted on the outlet while a battery goes up or down.

## What the separate reader found

Ten points. Mended: the steps' lock plate was only one more folding link, now it stands slanting; the folded tail lay where people step off; the battery's gas pipe was still folded at home; the main switch's handle sat too deep in its collar; four bolt holes missing in the front sleeves' plates. The corrections were not read again.

**Open, for the threads that own the design:**

1. **The steps cannot be built as they are.** No joint between the head with the hooks and the side tubes is designed, although the whole load passes there. Both plates lie loose on their arms and reach 30 mm past them, so they can tip or slide. The head covers 39 of the first tread's 255 mm.
2. Order: hang the steps first, lay the plate after. It covers the hooks.
3. The front door has to be hinged at its rear edge, or its leaf hits the handrail.
4. The folded steps do not fit the plan's packet of 1,250 x 660 x 200 mm: the treads are 255 deep and stand on edge when folded.
5. **The rear steps are not a proven way out.** Nobody has built or tried them.

## Not drawn, still

Pipes and tanks under the floor from plumbing's list, cables, frame joints, springs, brakes, jacks, lights on the frame's wiring, chains, two plates behind the outside switch box, buttons and flap on that box, contents of the reset box, brackets, grille and drain of the leak trays, sleeves' caps, the truck. Batteries and water tanks are plain blocks.

## To repeat it

Set `TH01_PLAN=cad/route/plans/gooseneck-7400.yaml` and `TH01_NAME=th01-house-draft-v7`, then `python cad/route/build.py house_detail`. For the home set also `TH01_HOME=1` and the name with `-home`. Pictures: `python cad/route/dress.py JOBFOLDER cad/route/house_shots.yaml OUT.blend PICTURES --plan PLAN --surfaces interior/scheme/surfaces.yaml`.
