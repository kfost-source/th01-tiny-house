# The whole house, draft 13 in FreeCAD, STEP and Blender

**2026-12-29. The last house model before the project was archived. A design draft for looking at and for finding conflicts. Strength, tightness, water, frost, smoke, wiring, safety and legality are all unproven.**

**The clash check finds 0 overlaps, on the road and set up at home. The match of the three programs failed in the first full build: 25 of 42,573 checks between FreeCAD and STEP, 14 of 51,084 between FreeCAD and Blender.** Most are marker points that a later cut had left beside their part; four are odd shapes. The markers are mended in the drawing, a second build follows and its figures replace these.

Plan: floor plan 5 on the 7.4 m gooseneck, shared numbers revision 31 by their own mark, with the entries up to revision 33 (solar panels on the roof only) in. Everything named nowhere here counts as on the pages of [draft 12](house-draft-v12.md) and [draft 11](house-draft-v11.md).

Two sets of files: `th01-house-draft-v13` on the road, `th01-house-draft-v13-home` parked with both doors' steps hung. They lie in `cad/freecad`, `cad/step` and `cad/blender` of the project folder, outside the repository. Pictures: `reports/gate-2/house-draft-v13/`.

## What was run

```
model th01-house-draft-v13, parameters revision 31, job 3faa0f02c18afde9, 1485 part numbers, 2837 placed parts, mesh detail normal
FreeCAD to STEP     FAIL   42548 of 42573 checks
FreeCAD to Blender  FAIL   51070 of 51084 checks
FreeCAD to Onshape  NOT RUN
clash check FAIL   10062 close pairs in 2 states and 0 steps of movement, 0 unplanned
    travel: 0 overlaps of 0 kinds; home: 0 overlaps of 0 kinds; each counted once: 0 of 0 kinds
RESULT: FAIL, without Onshape
model th01-house-draft-v13-home, parameters revision 31, job f137c5169730ca8b, 1485 part numbers, 3004 placed parts, mesh detail normal
FreeCAD to STEP     FAIL   45053 of 45078 checks
FreeCAD to Blender  FAIL   54076 of 54090 checks
FreeCAD to Onshape  NOT RUN
clash check FAIL   10062 close pairs in 2 states and 0 steps of movement, 0 unplanned
    home: 0 overlaps of 0 kinds; travel: 0 overlaps of 0 kinds; each counted once: 0 of 0 kinds
RESULT: FAIL, without Onshape
```

- **The clash check says FAIL with 0 overlaps** because it still expected one planned overlap, preheater in its shelf. The shelf has an opening there now, so the old rule goes.
- One FAIL line more in every draft: there is no released parts list.
- **First try stopped** between STEP and Blender: FreeCAD could not name one curved edge while it wrote lines for the overlay picture. The truck thread's helper takes that edge's two ends instead. It touches the picture only.

**Whole test set, at 3b5e9aaa: 3,328 passed, 11 failed, 8 skipped, 96 minutes.** Without `test_server.py` (a module is missing on this computer) and `test_fire_model.py` (another branch). Later changes had the test files they touch run again, the whole set stayed at that one run. Three failures were mended after it. **Eight are open:**

| Test | Why it fails |
|---|---|
| `test_climate_draft12`, three tests; `test_rear_boxes::test_house_as_drawn` | They compare climate's changes with the drawing of draft 12. Draft 13 has the changes built in, so the old entries are gone. They need new comparison figures |
| `test_outdoor_units_cad::test_wiring_places` | The power bay's inside weighs 86.3 kg as drawn, the test expects 85 |
| `test_fmea::test_report_names_every_single_failure` | The report names FM-P16, which left the table with the ground panels |
| `test_trace::test_links_lead_somewhere_and_gaps_are_listed` | DEC-094 is named and lives on `gate4/quick-to-move`; it closes with that branch |
| `test_names::test_no_two_files_share_a_name` | Only on this computer: untracked files of the fire model share a name with the server's |

**Hanging parts, `cad/route/afloat.py`:** PASS, 63 loose spots at a gap of 1 mm, all 63 with a reason in `cad/route/afloat.yaml`, on the road and at home. Most are loose parts of bought devices, drawn as their makers show them.

**Road width:** every part lies inside 2,438 mm on the road (`tests/test_draft13_parts_cad.py`).

**Battery's way in from below:** all nine cases pass with 15 mm fitted on the gas outlet: axles 20 ahead, in place and 15 back, each with the axle tubes in place and 5 off. Smallest gap 3 mm, at the front leg (`cad/route/battery_way.py`).

## What is new

The first list came from a walk through the web demo; Kurt saw doors without handles, rods in the air and a floating dosing machine.

- **Doors and windows** (`hardware.yaml`): handles, push bars with red flaps, latches, strikers, hinges, gas springs, guard bars of the bed windows.
- **Dosing machine** stands in its holder, held on the road by its mount (`dosing_hold.yaml`).
- **Ladder** posts in sockets, **grab bars** on brackets, **garden film** clear so that the plants show.
- **Under the house** (`undercarriage.yaml`, `trailer.yaml`): hubs, axle arms, hangers with four knees, parked legs, cradle for the treated greywater tank.
- **Battery's fire floor** (`floor_battery.yaml`): main board, loose strips, closing pieces at the rear knees, fibre, tongues; wool jackets and caps on the hangers.
- **Water treatment** in the rear corner, feed tank, pressure tank, their pipes and wall plates (`waterways.yaml`, `feed_tank.yaml`).
- **Aisle on the road** (`aisle.yaml`): crates, straps, stops, folded steps.
- **Air ducts, power bay, low power box** with a lid that shuts on a seal, solar on the roof only.
- **Outdoor units** 60 mm toward the sun side, inside the road width.
- **Rear end** with lamps, reflectors and strips by the legal page.

## Two separate readers

The first read the parts as they came in; its findings were mended on the way. The second read the finished drawing at 3b5e9aaa. It found the ways out, knees, outdoor units and water treatment right, and eleven faults elsewhere. Eight are mended: seat, seal and sloped floor of the low box; the carrier plate's place; strips over the battery frame's ends; the stale weight table and its wrong lines; two tests that looked at too little; two reasons in the hanging check that were too wide. **Three are open:** the shore plug's pull, the hangers' bolts, the clash of the landing's rail and stand. **The mends themselves had no second pair of eyes.**

## Known clashes

The check above reports 0 overlaps because these two parts are missing from the drawing:

- **Handrail of the rear door's landing:** 19 mm into the outdoor units.
- **Stand that takes the rear steps off:** 35 mm into them.

Interior redesigns both. **The rear steps stay out of use until both are solved.**

## Missing from the drawing

- **Fire boards inside and outside the frame rail beside the battery,** about 24 kg. They belong to the battery's design; the drawing left them out. The heat covers count only together with them.
- **The hangers' own bolts,** their holes, the weld, washers and shims.
- Cables from push bars to latches, springs of the bars' arms, door stay of the front door, screws and seals in general.
- Small pipes, elbows, clips and heating cables; most cables of the house.
- 20 mm steps in the fire floor's joints; clamp for the shore cord; stay of the low box's lid.

## Weight

`house-draft-v13-weights.csv`, 803 part numbers with the line of the booked list each belongs to, made by `python cad/route/weight_table.py`. The shared numbers book nothing from it. Its sums are lower bounds, because many small parts are undrawn. **Window hardware is drawn with 22.8 kg and booked with 15.8.** The likely weight stays with `params/th01.yaml`.

## Chosen here, ASSUMED

- Outside handles of both doors: on the upright at the latch side, 0.9 to 1.1 m over the floor, a lever behind the grip, half a millimetre inside the road width.
- Low box: seal 8 wide and 2 thick, two rubber lips round the cord.
- Greywater cradle: a hand sum gives about 101 MPa at 3 g with a factor of 1.5; the strength page is still to be written.

## Draft 14, the next task

Draft 13 is closed. A next draft starts with these, each with its source branch:

1. **Fire boards of the frame rail:** `rail_fire_boards` in `sim/floor-pack/dec-055.yaml`, `gate2/battery-notch`. Trailer asked for water gaps and bare stretches at the axle tubes; take the newest state.
2. **Heat covers at the hangers,** 11 kg: `fire_covers_smallest`, same file. The rear floor sheet meets the rear dirty tank, whose lid is at z 697; plumbing says whether the tank can hang 25 lower.
3. **Hangers' own bolts** with holes, and **20 mm steps** in the fire floor's joints.
4. **Tip-in steps in place of today's** (DEC-097): `reports/gate-2/quick-steps-parts.md` and `sim/quick-steps/turnover.yaml`, `gate2/plan-5-places`. Settle pedestals and spring posts beside the bath wall (5 mm free at most), the ear for the spring, the base under the post. Front arms 76 x 102 x 6.35 with a rail plate of 20, from trailer. This also removes the two known clashes.
5. **Garden's own water pipe** through the sun wall, and the **garden's relay box,** 200 x 200 x 90 mm.
6. **24 V converters A and B** in their new places: `electronics/power/bay.yaml`, `gate4/wiring-garden-water-out`.
7. **Low box:** inlet and plug 2 mm higher, inlet z -283 to -188, plug z -385 to -283. That leaves 38 for the pull; the page asks 40.
8. **Stay of the front door's leaf.**
9. The eight open tests above, and a new separate reader.

**How to build it:** `cad/route/README.md`. One part group: `python cad/route/build.py NAME`; the whole house: `TH01_PLAN=cad/route/plans/gooseneck-7400.yaml TH01_NAME=th01-house-draft-v14 python cad/route/build.py house_detail`, once more with `TH01_HOME=1` for the parked house; then `cad/route/dress.py` for pictures and `cad/route/light_model.py` for the web demo's file. The engineering toolset has to be loaded first.

Light model for the web demo and the joined files of house and truck: they follow with the last commit.
