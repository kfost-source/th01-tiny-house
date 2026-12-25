# Can the walls carry load, and what if the glue fails?

**Question:** can the glued body take side load and twist with its real openings, and does the house stay on its frame if the glue fails? (DEC-018, DEC-020, DEC-027)

**Answer for the shorter gooseneck, the trailer chosen on 2026-12-25: yes, in the model,** if 128 extra bolts back up the glue, the corners of big openings are strengthened, and the parked house is held in strong wind (`reports/gate-2/ground-anchors.md`). **With every glue line gone the bolts alone hold 3 g, side load and braking,** lowest 1.6. Glue must not be the only hold: with bolts at one place only, the long gooseneck moved about 85 mm at 0.5 g sideways and failed.

Everything here is SIMULATED or CALCULATED. Everything is still to be built and tested.

## Results, lowest safety factor (60 mm mesh)

2.0 is wanted on glue, foam and skins, 1.5 on metal. Bolts are measured against 3.0 kN each, an ASSUMED value that already holds a factor of three.

| Case | Lowest | Body moves at 0.5 g sideways |
| --- | --- | --- |
| Road, 3 g, 0.5 g sideways, braking, one wheel up; glue whole | all 2.0 or better | 16 mm |
| One rail's glue gone | front wall glue **1.8** at 3 g | 16 mm |
| Both rails' glue gone | rail metal 1.6, front wall glue **1.8**, bolts 2.0 | 16 mm |
| All glue gone, road | rail metal 1.6, bolts 2.0 | 16 mm |
| Thrown up at 1 g net, glue whole | neck glue **0.93** at the very front | |
| The same, all glue gone | floor foam 1.95 | |
| Storm of 45 m/s, glue whole | glue ends **0.34**, rail metal **1.43** | |
| Storm of 45 m/s, all glue gone | rail metal **1.32** at the front leg, deck foam **1.5**, floor foam **1.55**, bolts 1.9 | |

- **With all glue counted as gone nothing falls below 1.0.** Bold values miss the margin wanted.
- **Glue will start to peel** at its ends in a severe storm and on very hard bumps. Look at the front ends of the glue after each such event.
- Most of the 16 mm is the open rail rolling, not the body sliding. Open rails need web brackets or a closed section, and **a plate at the front leg and strap.**
- **Frame and shell are in one model,** each with its own stiffness, so neither counts on a borrowed figure from the other. The frame is the one before its weight cut (0.21 m risers, thinner pin beam not in). **A lighter frame needs a new run of twist and 3 g.**
- Still not covered: the battery moved to a locker at the rear; it hangs behind the wheels here (361 kg, x 6,440 to 7,050).

## Extra in the shell

| | Weight |
| --- | --- |
| 128 M8 bolts in blind inserts: 40 on each rail, 12 on each neck beam, 12 in each rear bar. 0.12 kg each, ASSUMED | 15 kg |
| Two steel bars up the rear wall, 100 x 8 x 500 mm | 6 kg |
| 2 mm more glass fibre inside and outside at 20 places: garden window, rear window and power hatch (4 corners each), door, bed window, both sides at the step, 4 feet of the end walls; firmer foam at the garden window | 20 kg |
| Two roof anchor plates with their patches | 12 kg |
| **Together** | **about 53 kg** |

This replaces the 25 kg "stiffer shell at the step" of the weight list. All places as data for the drawing: `sim/deck-shell/places.csv`.

## Roof anchor for a person working up there

Two plates of 600 x 160 x 8 mm aluminium with one eye each and 10 M8 inserts, on the centre line between the panel rows, 900 and 3,500 mm behind the pin.

- **The roof under the anchor holds.** With 22.2 kN (5,000 lb for each person, 29 CFR 1910.140) pulled sideways, along, up or over the edge, the lowest value is 1.5 beside the gooseneck's skylight; elsewhere 2.4 or more (SIMULATED, 90 mm mesh). About 2.2 kN on each bolt and as much again from tilting, against 9 kN at break, which the pull test must show.
- **Only as a leash that stops the person before the edge.** At 3.4 m a rope that catches a fall would let them hit the ground first (judgement). One person at a time, everyday ground straps on: a hard pull at roof height could otherwise tip the empty house.
- The roof is 2.4 m wide, so there is no place far from an edge. **Clean panels from a platform beside the house; go up only for repairs.**

## Asked by the other threads

| Question | Answer (SIMULATED, 90 to 100 mm mesh unless noted) |
| --- | --- |
| Glass door down to the floor in the rear wall, 760 x 1,930 mm | **Holds.** Twist stiffness unchanged. Its two top corners reach 1.1 plain and 1.7 with 2 mm more glass fibre on 400 x 400 mm. More glass or firm foam there changes nothing, because the weak spot lies just below; **the same 2 mm made 1,000 mm high beside the door gives 2.2** and costs 1.6 kg more. Edges about 2 kg lighter than round the rear window, door not counted. `rear_door.py` |
| Twist stiffness (shear stiffness times thickness) with all openings | 2,250 N/mm in the lower house, 3,700 in the raised part; 2,140 and 3,560 with a front door of 906 x 2,050 mm; as a whole 32 and 22 MN·m². The trailer study's 1,900 is on the safe side |
| 13 kNm of twist, all through the bare shell | Skins and window edges 6.7 or more, neck glue 14, rail glue 1.1, if the frame feeds in the whole twist at the front end |
| Rail glue in the whole house, 100 mm mesh | **2.7 or more in every road case, 4.2 in side load.** The shell then carries up to 10 kNm, but the twist enters along the whole rail. With one rail glue gone, or all of it, the bolts hold: see above. Nothing to add |
| Front door 906 x 2,050 mm with its own rear top corner strengthened by 2 mm | Lowest 2.4 at 3 g. The hinge edge carries the door's 31 kg at 3 g: 0.9 kN down and 0.25 kN pull at the top hinge; rear door 43 kg: 1.3 and 0.3 kN (CALCULATED). Screws need a strip of solid glass fibre in the edge |
| Neck and raised floor 60 or 86 mm higher | Nothing against it. Same roof: 4 to 5 kg lighter, all values within 0.1. Roof 60 mm higher too: 10 kg heavier, rail in the storm 1.40 instead of 1.46 |
| Snow of 1.9 kPa beside a skylight of 1,943 x 966 mm (SAF-29) | Sag 11 mm or 1/207, 1/180 asked; lowest 3.4, with twice the snow 1.8. 70 mm mesh, `roof_load.py` |
| Wind lifting the solar panels, 45 m/s, wind factor 2.5 (DEC-044) | Roof lowest 3.8. Under the feet of the 15 strips the foam sees about 0.01 MPa, CALCULATED |

## Rules that hold for any body

| Part | Rule |
| --- | --- |
| Skins | 1.2 mm outside, 0.8 mm inside is enough away from corners |
| Openings | 300 mm between them, 500 mm from any step in the wall. **Above the wheel cut-out a strip of 300 mm is not enough:** on the bumper-pull it reached 0.8 plain and 1.3 with patches at 3 g |
| Glued edge angles (DEC-027) | enough as planned: 38 N/mm at most, 0.5 MPa in the glue, about 12 against an ASSUMED 6 MPa (long gooseneck) |
| Glue on the frame | elastic strip 50 x 5 mm |
| Fixed bolts | 8 M8 a side near the front wall, the only place that holds lengthwise |
| Back-up bolts | M8 in blind inserts, holes in the metal slotted **lengthwise** so it can shrink, in groups of 4 at most 1.0 m apart. **None in the rail's top flange within 300 mm of an axle hanger, or behind the neck's overlap** (2,950 to 3,550 mm behind the pin) |

## Inputs

- Openings, door and battery: interior study, branch `gate2/interior-short`, commit c6f245f. **Wheel cut-outs** 252 mm into the room, 172 mm above the floor and 1.8 m long, closed by a 42 mm sandwich box; they were missing in earlier runs.
- 5,670 kg on the road, axles 5,670 mm behind the pin, 17.3% on it. Changes against the long gooseneck: `sim/deck-shell/bodies.yaml`.

## Earlier runs

- **Long gooseneck,** dropped for its weight: all glue gone, 15 mm and at least 2.1 on the road, 1.2 in the storm. Neck corner at 3 g 13 kNm a side with the shell glued against 30.7 for steel alone: **do not size the frame on this help.** Twist stiffness (shear stiffness times thickness) 2,700 N/mm in the lower part, 3,700 in the raised part, against 1,900 assumed by the trailer study.
- **Bumper-pull,** still to be chosen: held too, but with 156 bolts, 16-bolt rear bars and more patches above the wheels. Its fine runs were done before the wheel cut-outs were in and do not count.

## How sure is this?

- **Solver checks:** plate, deep wall, tube in twist and beams within 0.4% of hand answers. Forces balance.
- **Mesh:** strengthened skins read 1.5 at the door on 80 mm and 2.0 on 60 mm in the long gooseneck, because results on coarse meshes are not averaged.
- **Reviewed three times** by separate reviewers, each time with errors found and corrected; the anchors by a fourth. The wheel cut-outs, the new axle place and the last runs came after the third review.
- **Not covered:** insert pull-out from foam, peeling, creep and ageing of glue, skin strengths (ASSUMED), fatigue of the shell, dynamics, uneven play and knocking in the slots, warping of open rails, fire, straps that pull off the rail's middle.
- Wind factors (side 2.0, lift 1.3 for severe) are from memory of the wind codes, UNREAD.

## Open condition: the bolts

**The 3.0 kN allowed on each M8 is ASSUMED, still to be proven.** It must be shown before anything is drilled:

1. Make panels of the real floor, deck and wall (same skins, foam, glue), at least 400 mm square, one potted M8 insert each. Five panels for each case: straight pull, sideways pull, pull at 45 degrees, and an insert 60 mm from an edge.
2. Pull each until it breaks and log force against movement. Repeat five of each at 60 °C and five after 30 days of damp heat.
3. Load five more sideways between 0.3 and 1.5 kN a million times, then pull them.
4. **Pass:** the weakest of every five breaks at **9.0 kN** or more, three times what is allowed, and moves less than 0.6 mm at 3.0 kN, the stiffness the model counts on.
5. If they break lower, the allowed value becomes a third of the weakest result and the bolt count goes up to match. Every bolt figure here scales with it. At 3.0 kN the least spare in any case is 1.9, so the bolts still reach 1.0 if only 1.6 kN proves right.
6. Test a group of four at the real spacing too, and one whole bar with its bolts.
7. Pull the elastic glue strip in the same way, new and aged: 2.5 N/mm² or more is assumed.

Files: `sim/deck-shell/` (`shell.py`, `shell_house.py`, `house.yaml`, `bodies.yaml`, `places.py`, `places.csv`, `roof_anchor.py`, `results-gooseneck.txt`; long gooseneck `results.txt`, `results-other.txt`; bumper-pull `results-bumper-pull.txt`), `tests/test_deck_shell.py`. Run `python sim/deck-shell/shell_house.py short lean 60`; the second word may also be `side`, `storm`, `rebound`, `tip`, `edges`, `gone`.
