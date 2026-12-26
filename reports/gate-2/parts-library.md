# Realistic parts library (2026-12-25, second round)

Real-looking parts for the inside of the house, one source for FreeCAD, STEP and Blender. **Design draft: believable drawings, not engineering.** Sizes without a source word in the yaml files are ASSUMED. Nothing here was checked for strength, fire, water or road shocks.

## What exists

| Group | Files in `cad/route/` | Stands on |
|---|---|---|
| Kitchen, power bay housing | `kitchen.yaml`, `models/kitchen.py` | floor plan 5, frozen (fffbbb7e) |
| Bed, clothes cupboard | `bed.yaml`, `models/bed.py` | floor plan 5 |
| Bath | `bath.yaml`, `models/bath.py` | floor plan 5 |
| Table and two stools | `living.yaml`, `models/living.py` | floor plan 5, with a place on the road |
| Stairs | `stairs.yaml`, `models/stairs.py` | floor plan 5 |
| Garden fittings | `garden_fittings.yaml`, `models/garden_fittings.py` | floor plan 5, garden study 5c729946 |
| Fixtures inside | `fixtures.yaml`, `models/fixtures.py` | floor plan 5 |
| Outside | `outside.yaml`, `models/outside.py` | floor plan 5, roof mounts of DEC-044 |
| Kitchen with garden, first picture | `models/kitchen_garden.py` | draft v4, only for that picture |

`finishes_library.yaml` holds the "Quiet oak" finishes; `dress.py` with `shots.yaml` makes materials, plants, cloth, light and the pictures. Places come from the plan file: set `TH01_PLAN` to it, otherwise the places noted in each yaml count.

## Checks (all run in this work)

| Group | FreeCAD to STEP | FreeCAD to Blender | Collisions | Weight drawn |
|---|---|---|---|---|
| Kitchen, 92 placed parts | 1383 of 1383 | 1659 of 1659 | 0 | 137.0 kg |
| Bed, 40 | 603 of 603 | 723 of 723 | 0 | 56.9 kg |
| Bath, 26 | 393 of 393 | 471 of 471 | 0 | 57.5 kg |
| Table and stools, 23 | 348 of 348 | 417 of 417 | 0 | 8.9 kg |
| Stairs, 17 | 258 of 258 | 309 of 309 | 0 | 8.7 kg |

Weights are CALCULATED from drawn parts, many of them with ASSUMED unit weights; they replace nothing in the weight list. A script compared every group with the other blocks of plan 5 and the shell of draft v4: nothing collides (two grab bars could only be compared by their numbers). `tests/test_parts_library.py` passes.

These numbers are from the first round. Every build ends with one FAIL line that is expected: there is no released parts list yet.

## Separate review of the kitchen, 10 findings

Overlap checks cannot see gaps, blocked exits or missing supports; the reader found those.

- **Fixed here:** worktop, sink cupboard, refrigerator and food drawers had nothing carrying them; the wide sink door covered 290 of the 760 mm of the rear exit (now two leaves); birch drawer and plastic lamp covers close to the pan (now steel and glass); names that sounded as if a fireproof board had been chosen; square worktop corners; plinth across the drain hole; the drain pipe follows `water/plumbing/plumbing.yaml` of 95dab130; hood 606 mm over the hob glass; wall behind the hob to x 4,410; power bay with two smaller doors, a fixed strip for main switch and fire blanket, a rounded corner and a fixed rail under the ceiling fans.
- **Still open:** an open power bay door of about 435 mm leaves about 260 mm of the aisle; the 606 mm over the hob is from memory, no source looked up; the mineral core of the worktop near the hob is counted at 870 kg/m3 from general knowledge, no board chosen; hem and rear corner of the worktop; how worktop and wall panels are fixed; straps for table and stools on the road.
- The corrections still need a second review. Bed, bath, table and stairs were read in the second round, below.

## Second round: garden, fixtures, outside, on house draft v5

Drawn: the garden's beds, trays, lamps and strings as the garden study has them; entrance cupboard, control cabinet, stair wall with coat hooks, breaker panel, place of the main switch, extinguisher, two indoor climate units; six roof panels on strips with wires, rear steps, two outdoor units, wheels, rear lamps, garden window frame, bay hatch, four weather grilles. They replace the plan's plain blocks in `models/house_detail.py`.

**Whole house, last build (model th01-house-draft-v6, 631 part numbers, 1,361 placed parts):** FreeCAD to STEP 20,433 of 20,433, FreeCAD to Blender 24,516 of 24,516. Unplanned collisions: 3 lines of 2 pairs, all the known return pipe GRW-DOS-3532 at the dosing machine's holder. The build still ends with FAIL, for that pipe and because no parts list is released. Drawn mass 3,544 kg, **not** the house's weight. `tests/test_parts_library.py`: 9 passed. Pictures: `parts-library/`, made by `dress.py` with `house_shots.yaml`.

### Separate reader, 12 findings on all groups but the kitchen

An overlap check sees none of these. The corrections still need a second review.

- **Corrected:** handrail rose at 66 degrees over stairs of 43, now parallel; open slot of 15 mm behind three treads closed, treads now have a nose; extinguisher hung beside the wall, now on its end; first and last roof wire 3 mm, glue 6 mm; air under control cabinet and beside breaker panel closed; doors of the clothes cupboard now clear the bed; first real rear step no higher than the others; stair wall's weight halved to the plan's 12 kg; vines and onions no longer grow into ceiling and lamp; warnings about bed, stools and rear way out under the pictures that show them; two wrong source notes.
- **Not corrected, because it is still to be designed:** see the next list.

### Open, with the thread that owns it

| Point | Whose |
|---|---|
| **Rear way out:** nothing carries the plate at the glass door, nothing joins the three steps or keeps them from tipping. Not a usable way out as drawn | layout, trailer |
| **Inside main switch:** the plan leaves 6 mm of depth, no hand can grip that | electrical, layout |
| **Upright grip at the two top stairs:** asked for by the rules check, no place in the plan | layout |
| **Extinguisher:** the plan's place cannot be screwed on. Drawn 39 mm further toward the bath: 483 of 508 mm stay free at the stairs instead of 434, but it stands 25 mm out on the bath's side. Weighs about 1.9 kg instead of 1 (ASSUMED) | layout to decide |
| **Wall arms of the outdoor units:** about 1.1 kN of pull per arm at 3 g (CALCULATED by the reader, rough) on a foam wall | shell |
| Fixings of the control cabinet (35 kg at head height) and breaker panel | shell, electrical |
| Return pipe GRW-DOS-3532 through the machine's holder, about 40 mm to move | garden |
| Upper three lamp bars stand at y 565 to 745, the garden wants 500 at most; the eye rinse is in the way, 15 mm from a 120 V lamp bar | garden, layout, electrical |
| Crosswise roof panel: 9 mm to its neighbour, a wire's end needs 45; its wires are still to be drawn | roof, layout |
| Roof panels' underside about z 2,595, the plan says 2,600 | layout |
| Amber front and side marker lamps and reflectors: asked for by law, no place | trailer, layout |
| Open shower curtain hangs in front of part of the bath window, a second way out | layout |
| Dryer: place open, a plain block; not judged for fire | climate |

## Where to go on

1. The points above, each in its own thread.
2. Seams, trim and drip edges on the skin; the plain blocks still in the house.
3. A second reading of the corrections.

## Traps

- FreeCAD's `measure()` stops with "undefined curve type" on an edge of zero length. It comes from rounding all edges of a block with one radius: use `pebble()` in `models/shapes.py`.
- Wavy surfaces fail the Blender volume check at normal detail; the shower curtain is made of flat strips for that reason. `--detail full` on the bath had not finished after four minutes.
- Single groups are built in the plan's axes, the house in the house's axes; `dress.py` shifts them.
- Run one CAD program at a time and at most two Python checks beside it.
