# The whole house on floor plan 5, draft 11 in FreeCAD, STEP and Blender

**2026-12-26. Design draft for looking at and for finding conflicts. Release comes later. Strength, tightness, water, smoke, safety and legality are all unproven.**

**Result: all three programs match and the clash check finds 0 overlaps, on the road and set up at home.** Draft 10 ([its page](house-draft-v10.md), which counts for everything named nowhere here) with the mended plumbing, the garden flap on its rubber seat, supports for the air exchanger and what the wiring gives a place. Shared numbers revision 24; revision 25 came later and changes no shape.

Two sets of files: `th01-house-draft-v11` on the road, `th01-house-draft-v11-home` with both doors' steps hung. They lie in `cad/freecad`, `cad/step` and `cad/blender` on the owner's computer, outside the repository. Pictures, all at home: `reports/gate-2/house-draft-v11/`. New views: X under the sink, Z front corner of the shower, D garden flap, AA air exchanger, AB pressure tank.

## What was run

```
model th01-house-draft-v11, parameters revision 24, job 1a43497de3aa0750, 857 part numbers, 1777 placed parts, mesh detail normal
FreeCAD to STEP     PASS   26673 of 26673 checks
FreeCAD to Blender  PASS   32004 of 32004 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   5607 close pairs in 2 states and 0 steps of movement, 0 unplanned
    travel: 0 overlaps of 0 kinds; home: 0 overlaps of 0 kinds; each counted once: 0 of 0 kinds
FAIL parts list: differs from the released list; no released parts list
RESULT: FAIL, without Onshape
model th01-house-draft-v11-home, parameters revision 24, job 4c2ddf9fb628dd4f, 857 part numbers, 1894 placed parts, mesh detail normal
FreeCAD to STEP     PASS   28428 of 28428 checks
FreeCAD to Blender  PASS   34110 of 34110 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   5607 close pairs in 2 states and 0 steps of movement, 0 unplanned
    home: 0 overlaps of 0 kinds; travel: 0 overlaps of 0 kinds; each counted once: 0 of 0 kinds
FAIL parts list: differs from the released list; no released parts list
RESULT: FAIL, without Onshape
2716 passed, 8 skipped, 2 warnings in 5190.32s (1:26:30)
license lines: all match, 0 corrected
```

**The test line is the whole set** without `test_server.py`, which needs a module this computer lacks, and `test_fire_model.py`, another branch; the long time holds a pause of the computer. `garden_pipes_fit.py` ran again, PASS 0. The remaining FAIL line has one reason: a draft has no released parts list. The clash check looks at the two end states; for the garden flap a new test also sweeps every 4 degrees between shut and open.

## What is new in the drawing

- **Plumbing** (`reports/gate-3/plumbing-three-points.md`): front low pipes 75 to 105 mm higher; both front frost valves in a foam-lined box in the shower's front corner, with outlets 50 mm over the tray's rim; fittings at every foot and both high points; pipes to the kitchen's frost valves, splash plate, lying dry trap, backwater valve and branch into the sink's drain; the rooms unit's own funnel and 25 mm floor hole at 4,440/110; 8 L pressure tank with its strap; can and cup gone; two openings with grilles in the linen strip.
- **Climate** (`reports/gate-3/garden-flap.md`): two hanging leaves on rubber lips, link, drive, end switches; the fixed sheet, film panel to z 2,166 and both panels' channels; strips and angles round the upper garden; two angles, hangers and tray hooks for the air exchanger, hatch below it; sloping tray, heating cable and lip at the outdoor units.
- **Wiring** (`reports/gate-3/wiring-one-supply.md`): alarm box 2 over the bed's door side, level contacts in both funnels, leak tapes, frost sensor in the corner box, water contact in the exchanger's tray, the flap's end switches. **Place still to be chosen:** the hob's request and END buttons with their timers, its contactors, the 20 A converters, both outdoor thermostats, the kitchen's frost sensor.
- **Weight:** the shared numbers were left alone. All of this group's water, tray and carrier parts come to 16.5 kg as drawn, part of it with ASSUMED weights.

**Chosen here, for their threads to look at** (all ASSUMED): places of the pressure tank, valves and outlets inside the page's boxes; depth of alarm box 2, taken from box 1; upper channels 26 wide inside where the page has 23; hatch 585 wide where the page has 580; the dishes under the leak tapes; closing sheets beside both garden posts.

## What the separate reader found

A fresh reader measured this draft and draft 10's last mends: fifteen findings. **Draft 10's mends hold** (floor slots, crest, lid, bath end, gutter, collar), with one slot of 3 mm left at the kitchen cover, closed now. Water falls in every pipe, hose and frost drain that is drawn.

**Mended after the reading, by the author; these mends wait for a second reading:**

- **The garden flap jammed.** The link's rod met the lower axle from 12 to 38 degrees, so the spring could have left the flap half open in smoke. The axles now end at x 2,050 (the page has 2,060). A new test finds the old fault and passes now.
- **Both garden posts had an open gap 43 mm wide beside them, about 856 and 538 cm²,** past the flap and all strips. Closing sheets with soft strips are drawn.
- Leak tapes lay where the first water misses them. Each now lies in a small dish under its pipes' foot.
- The hatch had nothing to hold it over the shower: four turn catches. It is wider, so that the tray passes.
- Knobs of the front corner stood 6 to 8 mm from the walls, now 36 and more.
- Foam strip between fan box and sheet; the outdoor unit's far feet reach the sloping tray; the lip is as wide as the lid.
- Tests on falls, tapes, knobs, hatch and the flap's movement replace weaker ones.

**Open, for the plumbing thread:**

- **The front corner's box is open to the gap behind the shower's sheets, so a dripping valve in it runs behind the sheets, unseen.** It needs an inner lip and a tape.
- That box also needs a lid or a way off, with room for hands, and a seal against the shower.
- The rooms unit's drain is an open pipe between water bay and outdoors: cold air and insects. It needs a trap or flap.

**Open, for the climate and garden threads:**

- The exchanger's filter door asks for 565 mm of free height; 116 are there down to the curtain rail.
- Both closing sheets beside the posts and the strip under the fan box belong on their pages.
- The upper outdoor unit's tray is a closed basin: it would fill and freeze. The climate page names one tray, under the lower unit.

**Still open from drafts 9 and 10:** handrail height, root tray's spout, catch tray 10 mm short, floor tray with leak sensor, 2 mm for the folded steps, bolts and locks of the battery, pipes and tanks under the floor, bath door with 300 cm² free, basin cover 0.3 mm beside the basin. The battery guard's finer simulations were outside this turn.

## To repeat it

As on draft 7's page, with `TH01_NAME=th01-house-draft-v11`. Sizes chosen for the drawing: `cad/route/ceiling_water.yaml`, `fixtures.yaml`, `garden_front.yaml`, `outside.yaml`, `house_changes.yaml`. `tests/test_water_fan_guard_cad.py` holds drawing and pages together.
