# The whole house on floor plan 5, draft 9 in FreeCAD, STEP and Blender

**Overtaken by [draft 10](house-draft-v10.md).**

**2026-12-26. Design draft for looking at and for finding conflicts. Release comes later. Strength, tightness, safety and legality are all unproven.**

**Result: all three programs match, and for the first time the clash check finds 0 overlaps, on the road and set up at home.** Draft 8 ([its page](house-draft-v8.md), which counts for everything named nowhere here) with three changes: battery guard version 4, door steps version 2, the garden's open points. Stands on main fc810bab, shared numbers revision 20.

Two sets of files: `th01-house-draft-v9` on the road, `th01-house-draft-v9-home` with both doors' steps hung. They lie in `cad/freecad`, `cad/step` and `cad/blender` on the owner's computer, outside the repository. Pictures, all at home: `reports/gate-2/house-draft-v9/`. New views: O, P and W steps, V root tray.

## What was run

```
model th01-house-draft-v9, parameters revision 20, job c5de7e43da4e0457, 729 part numbers, 1594 placed parts, mesh detail normal
FreeCAD to STEP     PASS   23928 of 23928 checks
FreeCAD to Blender  PASS   28710 of 28710 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   3601 close pairs in 2 states and 0 steps of movement, 0 unplanned
    travel: 0 overlaps of 0 kinds; home: 0 overlaps of 0 kinds; each counted once: 0 of 0 kinds
FAIL parts list: differs from the released list; no released parts list
RESULT: FAIL, without Onshape
model th01-house-draft-v9-home, parameters revision 20, job 4c9b4d5cce1abbc5, 729 part numbers, 1711 placed parts, mesh detail normal
FreeCAD to STEP     PASS   25683 of 25683 checks
FreeCAD to Blender  PASS   30816 of 30816 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   3601 close pairs in 2 states and 0 steps of movement, 0 unplanned
    home: 0 overlaps of 0 kinds; travel: 0 overlaps of 0 kinds; each counted once: 0 of 0 kinds
FAIL parts list: differs from the released list; no released parts list
RESULT: FAIL, without Onshape
284 passed in 217.82s (0:03:37)
license lines: all match, 0 corrected
```

The remaining FAIL line has one reason: a draft has no released parts list. The match checks were run before `dress.py` added surfaces and plants. The clash check finds parts that overlap; doors that swing and gaps that should be closed are outside it.

## What is new in the drawing

- **Guard version 4, provisional, since one of its ten runs FAILS (below):** the battery's frame hangs 8 mm lower with a crossbar of 12, tubes at z 550 to 630. Slots start with their front edge at x 2,787, so they moved 7 mm to the rear. Rear bolts M8 in holes of 17. The small tooth beside each shoe is gone. Guard 36.6 kg (CALCULATED from its volume). Bolts, studs, springs, locks and shims are still to be drawn.
- **Door steps version 2:** level treads on hinged links, hung in jaws. The rear flight has its handrail toward the door side, the front flight toward the rear, so each rail stands on the side away from its door's hinge. Both flights are built from the same parts except two treads, two cages and the knees, which are mirror pictures.
- **They fold into 1,344 x 685 x 198 mm**, the same as the study's own sum, with rail, posts and glued knees lying flat under the links. Place on the road: x 2,490 to 3,834. A test keeps this. **Room sideways is about 2 mm in all** between the cover of the garden's floor gap and the space kept for the packet: layout should give it more. The foot panels with wheels ride in a crate whose place is still to be named.
- **Frame:** front sleeves with a base plate of 20, and a plate of 300 x 280 x 10 at x 4,210.
- **Garden:** return pipe 3532 runs over the machine's holder; the last known clash is gone. One root tray, leaning 4% to its low corner, with two outlets, a spout, a flat bar, ribs and eight packers. Inner box in the leaf tank, siphon hole in the riser. Ten 28 V lamp rails with twenty strips in place of six 120 V bars. Catch tray under the eye rinse with its hose. Side wall 1 has its notch and a seal block. Two panels over the glass front, rail of 38 mm.
- **Chosen here, for the garden thread to look at:** shape of the two combs (open toward the room, so that the lines can be laid in), one more corner in feed line 3521 so that it passes under the next outlet's elbow, first bend of the catch tray's hose, height and wall of the clay baskets.
- **Drying duct: as in draft 8, provisional.** The climate thread is finding it a better place.

## Guard version 4: ten simulations

**Nine of ten pass, one FAILS** (SIMULATED on this computer, `python sim/floor-pack-road/guard_mg4_run.py`, every line in `sim/floor-pack-road/rerun/guard_mg4.txt`). The frame's cure works: under a jack of 45 kN every part keeps clear of the fire floor. **The guard itself is still open:** with the finest mesh a stone at a slot's edge tears it below the 40 kN asked.

| Case | Asked | Result |
|---|---|---|
| Frame, jack at front end, middle | 45 kN | PASS, battery rises 8.8 of 14 mm free |
| Frame, jack at front corner | 45 | PASS, battery 5.0 of 14; strain 1.08% at one spot of the front tube |
| Frame, jack on the painted middle | 45 | PASS, battery 6.6 of 14 |
| Frame, jack at rear end, middle | 45 | PASS, crossbar 10.6 of 14.5, battery 10.2 of 14 |
| Frame, jack at rear corner | 45 | PASS, crossbar 6.6 of 14.5 |
| Stone 30 mm at a slot's edge, fine mesh | 40 | PASS, tears at 43.6 |
| **Same place, finer still** | 40 | **FAIL, tears at 36.8;** strain at 40 kN 15.9%, 12 allowed |
| Stone 30 mm between two slots, finer still | 40 | PASS, tears at 43.9 |
| Stone 30 mm on a runner, fine mesh | 40 | PASS, 11.3% of 12 even at 60 kN |
| Jack at the free side, pushed on to 45 | 31 | PASS, 0.6% at 31 kN, 4.1% at 45 |

"Tears" means the strain passes 12%. **At the slot's edge the answer still falls with each finer mesh** (43.6, then 36.8), so the true value is open and may be lower still. The battery thread decides: thicker sheet, a stiffened slot edge, slots elsewhere, or a tear criterion that suits the mesh. Until then the guard's shape in this drawing is provisional.

**Since then:** the guard's sizes in `guard_mg.yaml` are version 5. Drawn again from today's files the guard is neither the one above (36.6 kg) nor version 5: the model gives the runners the top sheet's 3 mm instead of 2.5, about 41.9 kg by volume instead of 38.9, sharp slot corners and the old name. CAD has to mend that first.

## What the separate reader found

Eight findings, none on strength or on hands. **Mended:** siphon hole drawn, combs open to one side and reaching the wall, floor tray and leak sensor named as still to be drawn, joint of the lamp rods named, wrong comment on the rail's height corrected.

**For the steps thread:**

- **The handrail is lower than "900 over the edges" sounds.** It is drawn as `steps.py` counts it, 900 over the tread at the post. Over the line through the treads' front edges its middle is 827, its top 851 mm. US rules for house stairs ask 864 (34 in, from memory). About 15 mm more reaches that and needs the knee's sum again: it has 1.57 of 1.5 now.

**For the garden thread:**

- **The spout of the root tray may miss the floor tray.** Its lip ends 3 mm before the glass front's lower beam and 13 above it. Water at the pump's 3 L a minute flies about 9 mm (reader's estimate), so part of it lands on the beam and may run to the walkway, past the leak sensor. A lip turned down, or a drip plate, would lead it back. A sliding leaf passes the lip with 1 mm.
- **The catch tray ends at x 3,100, the rinse bag at 3,110.** Drips from the last 10 mm fall on the drinking tank. The tray should reach 3,120; the space is free.
- **Floor tray with leak sensor has no drawing yet.** Three overflows and a hose end over it, and it is a condition for the first run of any loop.
- Outlet 1 stands 4 mm past the end of the root tank below it: a leaking joint drips beside the tank.
- The clay baskets, 480 x 380, lie under the tray's lip of 15: opening 945, two baskets 960. The first one has to come out tilted.
- The tray's leaning rim comes within 1.3 mm of the leaf tray; the page says 5 to 7.

**Still open from before:** kitchen water pipes behind the garden (plumbing), bolts and locks of the battery, support of the rinse bag and its tray, 25 L catch for rinsed-off acid, handrail for the steps' landing plate.

## To repeat it

As on draft 7's page, with `TH01_NAME=th01-house-draft-v9`. Checks: `python cad/route/battery_way.py`, `python cad/route/garden_pipes_fit.py` (both run here: battery's way out 3.0 mm at the tightest place with the guard off and the gas outlet bare; pipes PASS 0). `garden/open_points_fit.py` patches the drawing as it was before this draft; `tests/test_garden_points_and_steps_cad.py` now holds drawing and page together.
