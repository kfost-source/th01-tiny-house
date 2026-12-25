# Realistic parts library: state at the pause (2026-12-25)

Real-looking parts for the inside of the house, one source for FreeCAD, STEP and Blender. **Design draft: believable drawings, not engineering.** Sizes without a source word in the yaml files are ASSUMED. Nothing here was checked for strength, fire, water or road shocks.

## What exists

| Group | Files in `cad/route/` | Stands on |
|---|---|---|
| Kitchen, power bay housing | `kitchen.yaml`, `models/kitchen.py` | floor plan 5, frozen (fffbbb7e) |
| Bed, clothes cupboard | `bed.yaml`, `models/bed.py` | floor plan 5 |
| Bath | `bath.yaml`, `models/bath.py` | floor plan 5 |
| Table and two stools | `living.yaml`, `models/living.py` | floor plan 5, with a place on the road |
| Stairs | `stairs.yaml`, `models/stairs.py` | floor plan 5 |
| Garden fittings | `garden_fittings.yaml`, `models/garden_fittings.py` | **old, longer garden of draft v4: does not fit plan 5** |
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

Every build ends with one FAIL line that is expected: there is no released parts list yet. The background of the pictures (shell, other rooms) is house draft v4, not plan 5.

## Separate review of the kitchen, 10 findings

Overlap checks cannot see gaps, blocked exits or missing supports; the reader found those.

- **Fixed here:** worktop, sink cupboard, refrigerator and food drawers had nothing carrying them; the wide sink door covered 290 of the 760 mm of the rear exit (now two leaves); birch drawer and plastic lamp covers close to the pan (now steel and glass); names that sounded as if a fireproof board had been chosen; square worktop corners; plinth across the drain hole; the drain pipe follows `water/plumbing/plumbing.yaml` of 95dab130; hood 606 mm over the hob glass; wall behind the hob to x 4,410; power bay with two smaller doors, a fixed strip for main switch and fire blanket, a rounded corner and a fixed rail under the ceiling fans.
- **Still open:** an open power bay door of about 435 mm leaves about 260 mm of the aisle; the 606 mm over the hob is from memory, no source looked up; the mineral core of the worktop near the hob is counted at 870 kg/m3 from general knowledge, no board chosen; hem and rear corner of the worktop; how worktop and wall panels are fixed; straps for table and stools on the road.
- The corrections were not reviewed again. Bed, bath, table and stairs had no separate review yet.

## Where to go on

1. **Garden fittings.** Wait for the rack drawn for plan 5 by the dosing machine's thread (DEC-059, from gate3/garden-safe-food 83bc23e4): three trays of 490 mm at 493 mm steps, y 0 to 780, x about 1,650 to 3,130, high shelf's pan at z 1,655. Then fit lids, pots, lamps and pipes to it.
2. **Outside:** skin and trim, roof panels, lights, trailer wheels.
3. New kitchen picture with the garden, on the rebuilt whole house.
4. Skylight 35 mm narrower and the extinguisher beside the front door: both in the plan, not in these groups.

## Traps

- FreeCAD's `measure()` stops with "undefined curve type" on an edge of zero length. It comes from rounding all edges of a block with one radius: use `pebble()` in `models/shapes.py`.
- Wavy surfaces fail the Blender volume check at normal detail; the shower curtain is made of flat strips for that reason. `--detail full` on the bath had not finished after four minutes.
- Single groups are built in the plan's axes, the house in the house's axes; `dress.py` shifts them.
- Run one CAD program at a time and at most two Python checks beside it.
