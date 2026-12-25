# Equipment, furniture and joints as loose CAD parts

**Question:** can everything that does not depend on the trailer be drawn now, ready to place?
**Answer:** yes, as 38 equipment part numbers (56 pieces) and 86 joint part numbers (89 pieces). FreeCAD, STEP and Blender agree. Most equipment parts are **outlines that reserve space, not designs**. Nothing is placed in the house. Onshape is still to be run: no API key.

## What was drawn

- **Equipment** (`cad/route/models/equipment.py`): dosing machine, tanks, water heater space, toilet, shower, basin, two outdoor climate units, two reserved indoor climate spaces, backup heater and fuel, two inverters, battery box with six packs, kitchen, cupboards, shelves, storage stairs, benches, table top, bed, two grow racks, mushroom rack, six roof panels, eight ground panels.
- **Joints of DEC-027** (`cad/route/models/joints.py`), as 1 m pieces: wall to floor, wall to roof, wall corner, window edge, skylight edge, wheel cover, door sill, power bay partition, step over the truck, glue strip on the frame, and the doubler plate at the step.
- **Sizes** follow `interior/cad_blocks.csv` (DEC-022) by themselves. Better figures are named one by one in `cad/route/equipment.yaml`. Joint sections were compared cell by cell with the heat study.

## Checks

| | Equipment | Joints |
| --- | --- | --- |
| FreeCAD to STEP | 1,011 of 1,011 | 1,338 of 1,338 |
| FreeCAD to Blender | 1,179 of 1,179 | 1,605 of 1,605 |
| Clashes | none | none |

## Weight against the mass list

`cad/parts/equipment-weights.csv` and `joint-weights.csv`. **This is a weak check for most parts:** an outline carries the weight typed from the list or from a study, so agreement proves nothing. The rows that say something:

| Part | Drawn | List | Why |
| --- | --- | --- | --- |
| Angles and glue at the panel edges, gooseneck | 70.6 kg | 73.5 kg | Volume of the drawn angles, and glue by sum. The study used 1,900 kg/m³, the shared file has 1,820 for profiles |
| Table top | 3.9 kg | 14 kg | 880 x 746 x 40 mm of honeycomb board. About 10 kg remain for leg and leaves, which have no size |
| Greywater, waste, drinking and garden tanks | 53.4 kg | 65 kg | The water study counts bare tanks; the plan's rows are higher, probably with straps |
| Basin | 11 kg | 14 kg | The plan's row holds the 3 kg shower fan |
| Outdoor climate units | 49.8 kg | 50 kg | Makers' sheets, SOURCED |
| Inverters | 38 kg | 38 kg | Maker's sheet, SOURCED |

## No agreed size, so still to be drawn

`cad/route/equipment.yaml`, last list: each part, what is known and what is missing. The ones that hold up the house drawing most: indoor climate units and dehumidifier, the three garden tanks one by one, wall thickness of all tanks, pumps and filters, inside of the grow racks, roof panel mounts, the machine's road mounts, frame bolts and inserts. Left out on purpose: power bay, breaker boxes, solar controllers.

## To be updated

Changing after this drawing, listed in `cad/route/equipment.yaml`: waste tank 120 L (600 x 1,180 x 185 mm clear inside), screens outside instead of shades inside, a second small fan for the bed space, a 20 Ah alarm battery, and the power bay's new place.

## Two conflicts for other work

- **Outdoor climate units do not fit their space properly.** The example for the rooms is 330 mm deep and the plan's space is 330 mm. Its maker asks for at least 76 mm behind it, about 406 mm in all. Stacked, the two leave 19 mm of 1,070 (SOURCED sizes).
- **The greywater tank may hold too little or weigh too little.** 8.4 kg means a wall of about 3 mm. At 5 mm it is about 14 kg. With the 30 mm of insulation the moisture study asks for inside the same outline, it holds about 112 L instead of 120 (CALCULATED).

## Small differences found between studies

- Outside angles at roof and corner are 2 mm in the heat drawing, 1.5 mm in the weight sum, and at the roof 1.5 mm in the strength model too. Drawn: 1.5 mm.
- The heat drawing lets a thin skin cross the foam at the wall corner and the wheel cover. The CAD keeps the foam whole.
- The outside angle under the step lies where the heat drawing has the steel beam. To be settled with the neck.
- The inverter maker's page now gives 572 x 277 x 147 mm; the project has 578 x 277 x 148, which is drawn.
- The foam inside window frames is still to be chosen. The wall foam stands in for it.

## Limits

Reviewed by a separate reviewer: 10 findings and 4 small ones. The worst: a missing skin on the power bay wall that the random-point test let through, an outdoor unit drawn too small, and a file release that could stop halfway. All fixed or stated here; the fixes were tested, second review still due. No part here is a design to build from. The outlines are solid blocks, so openings, doors and clearances inside them are still to be shown. Glue lines, seals without a wall thickness and the pane spacer are still to be drawn.
