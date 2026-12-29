# The whole house on floor plan 5, draft 12 in FreeCAD, STEP and Blender

**Newer: [draft 13](house-draft-v13.md), the last one.**

**2026-12-26. Design draft for looking at and for finding conflicts. Release comes later. Strength, tightness, water, frost, smoke, wiring, safety and legality are all unproven.**

**Result: all three programs match and the clash check finds 0 overlaps, on the road and set up at home.** Shared numbers revision 27. Draft 11 ([its page](house-draft-v11.md), which counts for everything named nowhere here) with the outdoor units on their two uprights, both warm trays with one drain through the wall, the harder floor under the garden, the roof leads' saddle and places for what wiring asked.

Two sets of files: `th01-house-draft-v12` on the road, `th01-house-draft-v12-home` with both doors' steps hung. They lie in `cad/freecad`, `cad/step` and `cad/blender` on the owner's computer, outside the repository. Pictures, all at home: `reports/gate-2/house-draft-v12/`. New views: AC uprights and trays with the units taken off, AD units and pipes, AE drain under the sink, AF wiring's boxes, AG roof leads, AH plates in the floor.

## What was run

```
model th01-house-draft-v12, parameters revision 27, job 801c2f010f4aed91, 973 part numbers, 2034 placed parts, mesh detail normal
FreeCAD to STEP     PASS   30528 of 30528 checks
FreeCAD to Blender  PASS   36630 of 36630 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   6714 close pairs in 2 states and 0 steps of movement, 0 unplanned
    travel: 0 overlaps of 0 kinds; home: 0 overlaps of 0 kinds; each counted once: 0 of 0 kinds
FAIL parts list: differs from the released list; no released parts list
RESULT: FAIL, without Onshape
model th01-house-draft-v12-home, parameters revision 27, job 44a93943cc69890c, 973 part numbers, 2150 placed parts, mesh detail normal
FreeCAD to STEP     PASS   32268 of 32268 checks
FreeCAD to Blender  PASS   38718 of 38718 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   6714 close pairs in 2 states and 0 steps of movement, 0 unplanned
    home: 0 overlaps of 0 kinds; travel: 0 overlaps of 0 kinds; each counted once: 0 of 0 kinds
FAIL parts list: differs from the released list; no released parts list
RESULT: FAIL, without Onshape
2975 passed, 8 skipped, 2 warnings in 2437.46s (0:40:37)
license lines: all match, 0 corrected
```

**The test line is the whole set** without `test_server.py`, which needs a module this computer lacks, and `test_fire_model.py`, another branch. `garden_pipes_fit.py` ran again, PASS 0. The remaining FAIL line has one reason: a draft has no released parts list. The clash check looks at the two end states; tests sweep the garden flap and turn the hatch's catches.

## What is new in the drawing

Own files: `cad/route/outdoor_units.yaml`, `shell_points.yaml`, `electric_places.yaml` and the programs of the same names in `cad/route/models/`.

- **Mount of the outdoor units,** section 6 of [shell's page](shell-rear-units.md): two uprights with arms, struts and stubs, six wall bolts with plates and bushes behind the skin, eight posts with cross bolts, pads, caps.
- **Warm trays,** section 6 of [the tray page](../gate-3/tray-fit.md): both trays with foam, collars, sump and notch, cords, thermostats, cut-outs, fuses, four thermometers, two water contacts, boot with a sleeve that slides up, foot joints with rubber and hats, soft covers on the arms' ends and a rubber bead on each tray's rear edge.
- **Drain,** [meltwater.md](../gate-3/meltwater.md): one pipe through the rear wall and the sink cupboard's end board, lying dry trap, backwater valve, branch into the sink's drain, cap in the spout for the road.
- **Refrigerant pipes** of both units in their foam, along the points of `sim/moisture/tray_fit.py`; gutter over the rear door, drip cap, clips, spare coil, room for the valves; in both wall holes foam, a tube for wiring's cables and an outside plate on sealant.
- **Floor:** plates of 6, 6 and 4 mm with 37 bushes at the bolts of `garden/floor_points.py`, a strip of 80 kg/m³ foam over the rail.
- **Roof leads:** soft saddle over the roof's edge, box, rising gland, cover, four leads.
- **Wiring,** [wiring-warm-trays.md](../gate-3/wiring-warm-trays.md): two closed boxes at the rear wall between door and sink with 70 mm between them, a lockable switch and its label below, START and END of the hob, two outdoor thermostats, the kitchen's frost sensor, two mats with thermostats and a contact at 2 °C at each dirty tank.
- **Curtain rail of the shower** in open hooks with a pin, so that it lifts off for the exchanger's filter.

Weight as drawn, the shared numbers were left alone: mount 7.3 kg (shell's sum with fixings 8.4), foot joints 0.8, trays with soft edges 3.0, drain 0.6, pipes with clips and coil 2.7, gutter and drip cap 0.5, floor plates with bushes and strip 26.9 (shell's 25.4), roof leads 0.6, wiring's parts about 4.6 (almost all ASSUMED).

## Faults of draft 11, mended

- **Hatch catches** turn on a screw in the shelf, 18 outside the joint: shut they carry 30 mm of the hatch, turned they are clear of it.
- **Flap:** axles end at x 2,049, the rod passes them 2 mm away and keeps 1 mm to every arm it only passes, by washers.
- **Over the closing sheets** both end sheets have a folded foot that lies on the cupboard and on side wall 1. The 1 x 52 mm slot at the cut-back foot has a soft strip.
- **Tests** now look for all five faults that slipped through: rays through the closed gaps, foam strip all round the fan's box, each foot on its rubber, catches turned, 1 mm at the rod. The garden's slot is measured too: at least 700 cm² straight past the tray.
- **Thirteen faults put in on purpose, the five old ones among them: all 13 caught.**

**Unchanged, for climate:** the leaf presses up to 0.47 mm deeper into its lip on the way; the fan box's strip bears on 2 mm only at x 1,605. **For plumbing:** water may run on along the sloping bath pipe past its tape.

## Chosen here, for their threads to look at

All ASSUMED.

**Shell**

- **The lowest wall bolt at y 1,671 has skin only above z 60;** below it the floor's edge angle stands 2.0 proud. The pad there is half a pad, z 60 to 90. The upright bears on angle and pad together.
- **Roof leads at x 3,207 instead of 3,200:** the end of a panel's wire is drawn at x 3,174. Cut in the roof 47 wide.
- 0.2 mm stay between uprights and angle at y 2,125, 0.7 at the corner angle, for sealant.
- Weight of the plates with bushes and strip: 26.9 kg as drawn.

**Climate**

- **Bends of the refrigerant pipes are drawn with 30 mm radius.** One maker asks for 100. At the wall hole and behind the units there is no room for that: a formed elbow or another way is needed.
- **A stud with a low nut holds each unit's foot, in place of your bolt M8 from above:** under the housing a bolt has 6 mm to come out and needs 20. The nut comes off, then the unit lifts by 24. The low nut's strength is still to be looked up.
- Unit's foot 52 wide, so that the washer of 40 lies in it.
- The upper tray has a collar of 14 mm that hangs in the boot's pipe; two clips hold the boot on the wall.
- The lower cord starts beside the sump at y 1,880, 29 from the spout. The page starts it at the spout, where the sump stands now.
- Drip cap ends at y 2,080, before the corner's angle.

**Plumbing**

- **The branch sits on the bend of the sink's drain:** that bend ends at z 90 and the cupboard's floor begins at z 85, so no straight piece is left for it. Raising the bend by about 45 cures it.
- Dry trap, valve and branch are outlines; the branch is 56 wide where the page has 50.

**Wiring**

- The two boxes at y 1,496 to 1,592, z 1,250 to 1,470 and 1,540 to 1,760, their order inside, the switch at z 1,050 to 1,180 and all sensors' places. **They stand beside the column of air under the leak fans and off the sink's bowl;** climate and wiring still have to agree on the place. 36 mm beside the rear door's opening, 105 deep. The one switch for both feeds is a single part again, as your page asks.
- The cables' way from the boxes to both wall tubes and outdoors is still to be drawn. The tubes are 16 inside.
- One outdoor thermostat hangs under the house, the other on the door side's wall at x 3,560, z 1,250: sun there is still to be judged.

**Garden and interfaces:** `garden/floor_points.py` still says 8 mm and 5.3 kN; plates 1 and 2 are drawn 6 mm.

## What the separate reader found

A fresh separate reader measured the drawing's sources and the pictures: ten findings. All ten were worked in by the author. The same reader then measured the mends and what the first reading had left out, after the last change of the drawing. Only two test lines and this page changed after that.

**Mended:**

- **Both electric boxes stood in the air stream of the leak fans, over the sink.** They moved beside it, see below.
- **The units could be unbolted nowhere:** a bolt had 6 mm to come out. Stud and low nut; measured, a unit lifts by 24 and slides out.
- Both refrigerant holes were three quarters open to the weather. Now over 90% filled, with an outside plate.
- The lower tray was caught by the boot's pipe. With the sleeve pushed up by 20 it slides out to the rear.
- At the spouts stood water contacts where the page asks for thermometers.
- Gutter, spare coil, boot and two sensors hung on nothing. Soft covers on the arms' ends were missing.
- No room for cables at the glands. A test line that was always true. An empty picture.

**Open, by danger:**

1. **Boxes and switch now stand beside the way out,** 36 mm from the rear door's opening, 105 deep, the upper one at the height of a head. And the nearest leak fan blows 20 mm beside them, so its jet may still brush the relay. **Climate and wiring decide the place;** a flatter box, round edges and the smoke test with the boxes in place are the next step.
2. **The stud of the units' feet needs a lock of its own** (glue or pin), and the low nut's strength has to be shown for 1.4 kN (climate, shell).
3. **The boot's heating cable now ends 76 mm above the open end,** 32 before, so that the sleeve can slide. A likely first place for ice (climate).
4. **The cable tubes are 16 inside:** two round cables of 8 at most. One cable each, or larger tubes (wiring).

**Found good by measuring:** both readings found no overlap with the house, on the road and with the steps hung; mount, trays and wall plates at the pages' numbers; the drain falls 3.2 to 4.7% in every run before its drop; no shell part cut into loose pieces; the flap runs free over its whole way; the garden front's sheets still lift out, the lower rear one after the sliding leaf is moved; the curtain rail lifts out of its hooks; both doors under the sink swing clear of the new drain.

**Beyond both readings:** strength, screws of the lids, joints of the branch, electrical safety.

**From drafts 9 to 11, still open:** the front corner's valve box needs an inner lip, a lid and a tape; the rooms unit's drain a trap or flap; handrail 851 of 864 mm; fixings of battery and steps; pipes and tanks under the floor; bath door.
