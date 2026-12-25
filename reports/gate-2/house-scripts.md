# Drawing the house from one plan file

**Question:** once the trailer is chosen, can the house be drawn quickly, without typing its sizes into a script?
**Answer:** yes, shown on two small made-up bodies, one with a floor over the truck and one on one level. **No real house has been drawn.** The owner has since chosen the shorter gooseneck; its plan file is the next step.

## How it works

One plan file (`cad/route/plans/`) holds inside sizes, wheel covers, openings, furniture blocks, weights and their places. `cad/route/models/house.py` makes floor, walls, roof, wheel covers, windows, skylight, door and the glued angles of DEC-027 from it, and puts the loose parts in place. The format is in `cad/route/plans/README.md`.

A house without `status: final`, a date and an existing decision number cannot be released or uploaded.

## What was shown

| | dummy-step | dummy-flat |
| --- | --- | --- |
| Part numbers, placed parts | 123, 128 | 97, 102 |
| FreeCAD to STEP | 1,905 of 1,905 | 1,515 of 1,515 |
| FreeCAD to Blender | 2,289 of 2,289 | 1,821 of 1,821 |
| Clashes, on the road and at home | none in 409 close pairs | none in 285 |

- Eight joints cut out of the drawn body match the heat study's sections cell by cell (CALCULATED). One exception, on purpose: the lower leg of the floor angle runs on under the front door.
- Floor, walls and roof fill their space with no hole and no double wall, against a hand sum.
- Four mistakes planted in a plan file were all caught as clashes (`cad/parity/test-rig/faults.csv`).
- Weights are compared per line with the plan's own list; two lines are wrong on purpose in the examples and are named.

## Review

A separate reviewer tried bodies of real size, 4.7 m with deck and 7.7 m flat. **The drawn shape was sound. The checks around it were not:** nine findings.

| Finding | Now |
| --- | --- |
| Length was measured on drawn parts, without tongue and coupler | From the coupler's front to the rearmost light, given in the plan |
| Undrawn weights did not count against the 12,500 lb | The largest of drawn, plan and budget counts, line by line |
| `dummy: true` let any house be released | Only the two example files, unchanged, may leave |
| Hitch load without water and cargo | Both are required, with places; the share is checked empty and loaded |
| Things only at home, copies and batteries weighed in the wrong place | Corrected, or refused |
| `inside` could hide a real clash | The block must lie completely inside |
| Openings in a wheel cover, in the deck's edge or 7 mm apart passed | Refused; the shell study's wider strips are named in a trial, refused in a final plan |
| Typing errors in weights, places and names passed | Refused in words |
| An angle could cut through a block | Refused |

The fixes were tested, not reviewed again.

## Loose parts added

24 part numbers, 51 pieces (`cad/route/models/devices.py`): heater, smoke relay, refrigerant trough, anchors, battery box in three layers, climate units, pumps, refrigerator, controllers, lamps and more. FreeCAD, STEP and Blender agree, no clashes. **Nearly all are outlines of example products, none is chosen.** Every guess stands beside its part in `cad/route/devices.yaml`.

Found on the way:

- **Wall heaters:** no size was agreed. The example weighs 3.2 kg, two make 6.4, not the 4 counted. The usual type is sunk 102 mm into the wall, which would cut nearly through our 135 mm of foam, so it must hang on the wall or go into furniture. The power has since been settled by others at 1,000 W at the bed and 1,250 W in the rooms, 19 A together; the example drawn is 1,500 W and stands for the size only.
- **Battery packs** are 483 mm wide on the seller's page, the plan counts 470. They still fit the box as drawn before it moved.
- **Refrigerant trough:** only length, depth and rough weight are agreed. Width and holes are guesses to show the place, not sized for the gas.

## Not drawn, because nobody has settled it

Frame, neck and axles; glue strips on the frame; doublers at the step; frames, hinges and locks of door and hatch; leaf of the hatch; seals without a thickness; power bay (kept empty); strap brackets for the anchors.

## Limits

The two real plans have not been run. The parameter file's 8,600 mm length limit is older than the present trailers and must now be set for the chosen trailer. Upload to Onshape not run: no key. Checking weights typed in a plan proves only that they were added up correctly.
