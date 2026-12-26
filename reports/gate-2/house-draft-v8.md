# The whole house on floor plan 5, draft 8 in FreeCAD, STEP and Blender

**Overtaken by [draft 9](house-draft-v9.md).**

**2026-12-25. Design draft for looking at and for finding conflicts. Release comes later. Strength, tightness, safety and legality are all unproven.**

Draft 7 ([its page](house-draft-v7.md), which counts for everything named nowhere here) with two changes: battery guard version 3 (gate3/battery-guard-2 e424fac8) and the shared drying's duct and flap (`reports/gate-3/garden-dryer.md`). Stands on main cd2afce6.

Two sets of files as before: `th01-house-draft-v8` on the road, `th01-house-draft-v8-home` set up with both doors' steps. They lie in `cad/freecad`, `cad/step` and `cad/blender` on the owner's computer, outside the repository. Pictures, all at home: `reports/gate-2/house-draft-v8/`. New ones: T duct, U guard's shoes.

## What was run

```
model th01-house-draft-v8, parameters revision 16, job 7e48a37c5dbc6071, 685 part numbers, 1454 placed parts, mesh detail normal
FreeCAD to STEP     PASS   21828 of 21828 checks
FreeCAD to Blender  PASS   26190 of 26190 checks
FreeCAD to Onshape  NOT RUN
clash check FAIL   2712 close pairs in 2 states and 0 steps of movement, 3 unplanned
    travel: 2 overlaps of 2 kinds; home: 1 overlaps of 1 kinds; each counted once: 2 of 2 kinds
RESULT: FAIL, without Onshape
model th01-house-draft-v8-home, parameters revision 16, job f330ecc984c81f08, 685 part numbers, 1505 placed parts, mesh detail normal
FreeCAD to STEP     PASS   22593 of 22593 checks
FreeCAD to Blender  PASS   27108 of 27108 checks
FreeCAD to Onshape  NOT RUN
clash check FAIL   2712 close pairs in 2 states and 0 steps of movement, 3 unplanned
    home: 1 overlaps of 1 kinds; travel: 2 overlaps of 2 kinds; each counted once: 2 of 2 kinds
RESULT: FAIL, without Onshape
127 passed in 36.00s
license lines: all match, 0 corrected
```

FAIL has two reasons: garden pipe GRW-DOS-3532 still runs into the dosing machine's road holder (GRW-DOS-2121, 2101; the garden thread owns the fix), and a draft has no released parts list. The match checks were run before `dress.py` added surfaces and plants. The clash check finds parts that overlap; doors that swing are outside it.

## What is new in the drawing

- **Guard version 3:** slots 14 x 16 every 50 mm, four steel shoes right under the rear strips, spare blocks only at the front, rear sleeves 1 mm shorter, larger holes under the rear bolts. Cradle plates end 4 mm before the shoes. Drawn guard 36.6 kg (CALCULATED from its volume), 37 in the battery list. Each shoe stands 0.5 mm under its strip; shims fill that when it is fitted.
- **Battery's way out** (SIMULATED, `battery_way.py`): the same as in draft 7, 3.0 mm at the tightest place once the guard is off and the gas outlet is bare.
- **Drying duct:** 150 mm round, 364 mm long with its flap, spring drive, two ceiling clips and a hole through the end of the shelf over the bath. Lowest point 2,239 mm over the floor. About 3 kg, ASSUMED.
- **Opening in the garden's end sheet** in front of the garden fan, 150 x 130 mm, with a rubber frame. Draft 7 had a closed sheet there, so the fan had no garden air. Size chosen here; the garden front's thread has to agree.

## The duct is only a first place. Four things are open

1. **Air for the rooms.** The duct takes the whole outlet of the garden fan. The drying page wants 60 L/s into the rooms, 30 of them on to the exchanger. As drawn, a shut flap leaves the fan blowing into a dead end, and the everyday drying by the climate units stops with it. It needs a branch or an opening of its own.
2. **The control cabinet stays shut.** Its door opens about 7 degrees and then meets the garden fan's block; the duct follows at 8 to 10. The fan was in the way before the duct came.
3. **The cabinet's screen is hidden:** the duct passes 45 mm in front of it. Screen and alarm buttons were already asked for at eye height.
4. **The exchanger's end is a guess.** Its ports, its filter door and the way it joins the bath's used air still have to be read from the maker's sheet.

**Recommendation:** climate and layout settle these together before anyone draws the duct finer. A likely way: move the cabinet's screen and buttons to eye height, and turn the fan so that it blows into a small box with one outlet to the room and one to the duct.

## Guard version 3: 22 simulations

**21 of 22 PASS, 1 FAIL as expected** (SIMULATED, CalculiX, every line in `sim/floor-pack-road/rerun/guard_mg3.txt`). The FAIL is version 2 run once more to calibrate the hand rule. **The 2.5 mm guard passes all ten of its runs. PASS here speaks of the guard and its strips. The fire floor above is outside it, and the crossbar reaches it in all ten** (next to last point below).

| Sheet | Runs | Smallest tear load simulated, 30 mm stone, 40 kN asked | Most strain in a run with the jack, 12% tears |
| --- | --- | --- | --- |
| **2.5 mm, drawn** | 10 of 10 pass | 52.4 kN, fine mesh, between two slots; about 49 at a slot's edge (CALCULATED) | 0.5% |
| 2 mm, 5.7 kg lighter | 10 of 10 pass | 42.5 kN, fine mesh, between two slots; about 37 at a slot's edge (CALCULATED) | 4.8% |
| 2.5 mm with wider slots | 1 of 1 passes | 56.0 kN | only the stone was run |
| Version 2, for calibration | FAIL | 32.9 kN | only the stone was run |

- **Stay with 2.5 mm.** The battery page takes the 2 mm sheet only if every run stays below 9% strain; it reaches 11.1 and 10.0% at 40 kN. The stone at a slot's edge was run with the coarse mesh only and tears the 2 mm sheet at 43.9 kN. The fine mesh lowered the other stone case by 15%; the same here gives about 37 kN, under the 40 asked (CALCULATED).
- **The hand rule was too kind.** In small steps version 2 tears at 32.9 kN; the first runs read 38 in coarse steps. Scaled by that, the rule's 64 kN for version 3 becomes about 55, close to the simulated 52 to 60.
- **How far the finer mesh would still go is unproven:** 2.5 mm fell from 59.5 to 52.4 kN with one step finer, and strain at 40 kN rose from 3.9 to 6.8%. The slot's edge is the weaker place and has only a coarse run, 55.6 kN; the same drop gives about 49 (CALCULATED). A fine run there comes next.
- **Rear strips now carry at most 32% of their strength,** the crossbar 53% (55 with 2 mm). Feet carry nothing in any run. Largest load on one shoe 41 kN.
- **The crossbar presses on the fire floor in every run.** 2.5 mm are free; it rises 2.9 mm sliding over a curb and 3.7 to 9.5 with a jack. The verdict leaves this out, and so do the runs leave out the floor's push back. Look at the fire floor after every lift and after every curb the guard touched. More room or a floor that takes the push belongs to the battery and fire threads.
- **Outside these runs:** a stone right on a runner (version 2 stood it at 40 kN with 5.0% strain), a jack at the free side, a hit at speed, stones under 30 mm, sideways load at the rear end, the slots' effect on gas (0.030 m², fire study).

## What the separate reader found

First reading, ten points. **Mended:** the closed sheet before the fan, a skin of 0.01 mm left on the cradle plates over each shoe, two captions, the list of what is still to be drawn. The four duct points above are the reader's. A second reading found the corrections and the simulation numbers right, and seven smaller points, worked in here or listed below.

**Still in the drawing, for the next rebuild:**

- A small tooth, 3.5 x 2 x 8 mm, stays on a cradle plate beside a shoe. It misses the shoe by 4 mm.
- The slots are drawn 7 mm farther forward than simulated: `x_from: 2787` was read as a slot's middle, the simulation starts the first slot there. The battery thread says which holds.
- The simulation left a gap of 24 x 20 mm at the rear bolts and whole side flats; drawn is a 23 mm hole that cuts the outer side flats.

**For the battery thread:**

- The 23 mm holes under the two outer rear bolts reach 1 mm into the side flats, right at a weld, and leave 1.5 mm of strip beside the cross flats. The 20 mm disc springs clear the side flats by 0.5 mm. Smaller springs or bolts farther in would help.
- The battery's own bolts need holes in the cradle plates, threads in the rear feet and an end plate in the open front legs. Locks for the rear sleeves are also still to be designed.

**For the trailer thread, unchanged:** the steps' joint between hooks and side tubes, loose plates, folded size, hinge side of the front door (draft 7's page).

## To repeat it

As on draft 7's page, with `TH01_NAME=th01-house-draft-v8`. The guard's runs: `python sim/floor-pack-road/guard_mg3_run.py`.
