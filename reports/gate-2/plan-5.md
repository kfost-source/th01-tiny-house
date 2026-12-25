# Floor plan 5 of the shorter gooseneck, the one CAD builds

**2026-12-25. Trial status.** The trailer is the owner's choice: 7.4 m body, bed over the truck. Every size below comes from `interior/short/plan.py`; `cad/route/plans/gooseneck-7400.yaml` is written from it. Nothing here is built, and nothing is called safe or road legal.

**Result: the plan has no unplanned overlaps, and the arrangement the owner liked is kept. The eating place may not be used yet, and nobody sleeps aboard with this battery until a fire engineer has judged its gas (DEC-055).**

## What it is

| | Value | Evidence |
| --- | --- | --- |
| Weight on the road | about 5,505 kg of 5,670, with 120 kg of belongings in the truck | CALCULATED; the weight study's list (`sim/weight/chosen/`, about 5,519 likely, 5,609 in the middle) counts for the sum, this one for the balance |
| Hitch share | 19.3%, at least 18.8 asked | CALCULATED, axles 5.63 m behind the pin |
| Load over the truck | 141 kg of 145 | CALCULATED |
| Growing area | trays 1.10 m², vine wall 1.61, high shelf 0.56, low shelves 1.20 | CALCULATED; the garden study's own count differs, it leaves out what cannot be reached |
| Storage | 0.98 m³ by share of box, not measured in real litres | CALCULATED, shares ASSUMED |
| Glass | 4.30 m² sun side, 2.23 other walls, 1.72 roof | CALCULATED |
| Way through the house | 700 mm at the narrowest | CALCULATED |

## Places that are new

- **Dosing machine 450 mm forward and 45 toward the walkway,** x 3,206 to 4,203, y 50 to 660, unchanged itself. Its screen, stop button and main switch are on its rear end; there 473 mm are now free, and nothing may stand in them. The garden loses 450 mm of trays and vines, about 20 g of food a day of 400 (garden study). The high shelf goes up to z 1,600 to 1,950, so the machine can be filled from the top. Side wall 1 and the last trays lift out for its front service door.
- **Water treatment** under the power bay, above a closed duct with the battery leads. Drinking tank 165 mm shorter, 170 L instead of 200 in this plan.
- **Finished floor 845 mm above the road,** 8 more than before. What hangs under it keeps its height over the road; the rear guard bar's lower edge is 520.
- **Battery** after DEC-055, between the axle tubes. Rear dirty tank behind the rear axle.
- **Climate units:** bare indoor units on the rear wall, one over the plant shelf, one over the sink. Both outdoor units on the rear wall, door side, one above the other. The front place is free.
- **Garden** closed to the ceiling with clear film in light frames that lift out, about 3 kg (ASSUMED). Rear end at x 3,155 to 3,170, y 0 to 804, 1.3 m ahead of the room unit. A strip goes up into the skylight's shaft.
- **Entrance cupboard** 849 deep and 1,990 high, control cabinet above it. No mushrooms in the first build.
- **Bed:** smoke door hinged at the door-side wall, opens over the stairs. 453 mm stay beside the top steps only: provisional until somebody has climbed a full-size cardboard model.
- **Kitchen:** one worktop without a joint, fire wall beside the refrigerator, no window behind the hob. Hood air comes in at x 360 to 860, z 2,075 to 2,295.
- **Can for the dosing machine's rejected batches:** a drawer under the machine. Under a bench by the glass door it would have left 486 of 760 mm of the way out.

## Daylight, SIMULATED for plan 4

Share of daytime hours when three quarters of the lower room has 300 lux or more, garden side to the south:

| | Seattle | Denver |
| --- | --- | --- |
| Plan the owner compared at first (83a4a1b) | 85% | 89% |
| Plan 4, skylight 1.74 m², old surfaces | 86% | 89% |
| Plan 4, 1.74 m², warm white surfaces | 87% | 90% |
| Plan 4, 2.00 m², warm white surfaces | 88% | 91% |

- **Decided: the small skylight, 1.72 m² in plan 5.** 2.00 m² would add one point. The roof panels' safety wires need another path: only 10 mm are free beside its curb at the front and on the door side, 34 at the rear.
- **Two mistakes of the light model, repaired.** It drew the garden's glass front as a solid wall, so 66% and 73% told earlier for plan 3 are void. And the check with three times the rays compared a file of another house in every run of the finalists, so it proved nothing there. Now it differs by 0.4% on average, 3.0% at the worst point.
- One sensor reads zero light in plan 4, so its figures may be slightly low.

## What it misses

| | Now | Asked |
| --- | --- | --- |
| Seats | 2.6 m from the room unit, in line with its air stream | none in or beside the stream. **Not to be used before a gas test** |
| Room unit | 0.79 m from the dosing machine, 59 mm over the glass door's hole | 1 m from electrical devices, clear of ways out |
| Garden unit | 0.40 m from the hood, 73 mm over the glass door's hole, wider than the sink below | the same, and over fixed furniture |
| Hood opening | 180 mm from the front door's hole | 300; shell decides |
| Battery guard | lowest point 284 mm above the road | 300 (accepted in DEC-055) |
| Headroom at the stairs | 1,521 mm | 1,880 |
| Weight margin | 3% | 10% |

## Open

- **The garden front's rear post now ends under the skylight's hole,** so no ceiling holds its head. Drawn is a rail that runs on to the ceiling behind the hole; nobody has calculated it.
- **Water treatment above battery leads,** with only a closed duct between them, and the duct shares 100 mm behind the food drawers with the bay's air pipe. Electrical, fire and plumbing have not read it.
- Floor holes: the garden tray's new place is not known yet. The hole into the rear tank, x 3,800, y 400, now lies under the can for rejected batches.
- The rear guard bar may move about 120 mm back so that the gas pipes fit ahead of it (trailer study). Drawn at its old place.
- The machine's front mount needs garden's longer floor plate, not drawn. Its 24 V switch hangs on the garden front's rear post. The 60 L cleaning tub is meant to fold into the entrance cupboard, not drawn.
- Outdoor units one above the other: the 50 mm between them is ASSUMED, the maker's distances for air have not been read. The lower one starts 40 mm beside the glass door's hole; gas from a leak outdoors could reach that door.
- How the doors open after the front has slid down, where the eight loose panels go in a storm, and headroom at the bed: not worked out.
- The garden's top will be three clear panels that swing out, with aluminium ends: about 13 kg more than the film drawn here, and about 13% less light in the darkest places (told by the interior thread, not in the numbers above).
- A frame part crosses the front dirty tank (trailer study).
- Upper gas pipes are drawn in their road position only. Steps are drawn as packets.
- Daylight for plan 5. The full test suite, which GitHub runs with the pull request. Nothing is in Onshape.

## Checks

- Plan check: nothing missing. FreeCAD to STEP 3798 of 3798, to Blender 4557 of 4557, PASS. Clash check PASS, 571 close pairs, 0 unplanned.
- The drawing tool ends with FAIL on weight, 6,084 kg: for each budget line it takes the largest of drawn, planned and old budget.
- Plan 3 and plan 4 were read by the interior thread. **Plan 5 has not been read by a separate reviewer yet.**
- Run it: `PANELS=6 python interior/short/plan.py`, then `interior/short/cad_plan.py`, `interior/short/finalists.py short daylight`, `pytest tests/test_interior_short.py`.
