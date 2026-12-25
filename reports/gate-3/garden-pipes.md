# Garden plumbing in the house model

2026-12-25. Floor plan 5 (gate2/interior-short c114e0d4), hose plan of the garden (gate3/garden-safe-food 83bc23e4), dosing machine unchanged ([its page](dosing-machine-in-house.md)). Drawing only: nothing built, no flow, strength or leak test.

**Result: the tanks, pumps and all lines find room without touching the machine, and FreeCAD, STEP and Blender match.** The strip between the sun wall and the machine takes all returns, so no drain has to cross above the machine and the high shelf need not go up. **Side wall 1 cannot come out in one piece the way the hose plan says.** What else does not fit is listed below.

![Machine, tanks and lines](garden-pipes.png)
![The three tanks](garden-pipes-tanks.png)
![Machine's outlets, side wall 1 left out](garden-pipes-behind-wall.png)

Orange: root trays. Green: leaves. Magenta: sun wall. Blue: returns from the high shelf. Red: rejected water. Shelf, trays, gutter, drinking tank and walls are stand-ins in the pictures.

## What is drawn

`cad/route/garden_pipes.yaml` (sizes), `cad/route/models/garden_pipes.py` (49 parts), `cad/route/garden_pipes_fit.py` (checks). Numbers TH01-WAT-FRS-3501 to 3506 and TH01-GRW-DOS-3511 to 3595.

| Part | How | Tag |
| --- | --- | --- |
| Three tanks | Two of 170 x 740 x 432 mm for sun wall and leaves, 43 L; a narrow one for the root trays | sizes ASSUMED, places from the plan |
| Feeds | Outlets 5, 3 and 2 through straight stubs and an elbow, round to the sun wall with one bend of 63.5 mm, each to its own valve and meter, ending above the water | way SOURCED from the hose plan |
| Pumps | Three in the water, sealed, low voltage, so nothing that switches lies below the gas slot | ASSUMED |
| Shelf supply | 22 mm, up behind the machine at x 3,218, to the middle of the shelf | ASSUMED |
| Shelf returns | One for each end, 32 mm inside, joined only at the leaf tank | rule SOURCED |
| Tray outlets | **Leaf tray over the leaf tank, root trays from x 2,115 over the narrow tank: each drains straight down** | chosen here |
| Rejected water | Outlet 9, over the platform, valve, coupling, can | SOURCED, details ASSUMED |

## Checks

```
FreeCAD to STEP     PASS   738 of 738 checks
FreeCAD to Blender  PASS   885 of 885 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   154 close pairs, 0 unplanned
overlaps with the machine: 0
```

The run as a whole says FAIL for one reason: no released parts list to compare with.

- **Returns of the high shelf:** at least 15.0% fall everywhere, no dip. They pass 38 and 75 mm above the wheel cover (CALCULATED from the model). The lower ends stand full of water up to the tank's level.
- **Drain hose over the platform: yes, it falls all the way,** 45 mm on 580, 7.8%, and 4.8% if the floor is 3% off level the wrong way. It clears the platform by 16 mm. Its lowest height at the edge, z 197, is chosen here; the garden gave none.
- **Weight drawn: about 21 kg** empty, clamps, floats, probes, straps, cables and control box not in it.
- Compared with the plan's blocks: only side wall 1 is crossed, where holes are planned.

## What does not fit, or not as thought

| | What | Proposal | Whose |
| --- | --- | --- | --- |
| 1 | **Side wall 1 cannot leave in one piece.** After the elbows are off it can move forward the 30 mm that free the stubs. Then the drinking tank (to z 515) stops it below, the glass front's rear post stops it toward the walkway, and the garden's rear pane from z 1,250 stops it from being lifted. Hand check on the plan's boxes | Two pieces, cut at about z 515, the upper one going forward with the trays out. The rack's rear end frame must then leave z 515 to 1,250 open; for plan 5 it is not drawn | Layout, garden, CAD |
| 2 | **Side wall 1 needs a notch besides the three holes:** open toward the sun wall, 47 mm wide, z 345 to 450, for the shelf's supply and two returns. How it is made gas-tight is open | Notch with a soft collar | Garden, climate |
| 3 | **The narrow tank holds 33 L, not 36,** with 37 mm of air under its lid; at 36 it is full to the brim | Set the root loop's levels for 33 L | Garden |
| 4 | **The leaf tray shrinks to 450 x 780 mm, 0.35 m², not 0.40.** The gutter of the vines needs a strip of 60 mm before it for its drain | Accept, or lead that drain elsewhere | Garden |
| 5 | The elbow of outlet 3 and the tube from outlet 2 pass each other with about 2 mm | Turn, as planned; measure real elbows first | Garden |
| 6 | The funnel for the machine's leak tray cannot stand on the can's lid: the platform covers it. It stands before the can, to y 717 | As drawn | Garden, layout |
| 7 | The drain hose passes the outlet-end wheel at the walkway side only a few mm outside its turning circle | Lock that wheel turned inward | CAD |
| 8 | Glass, rack, shelf and holder for plan 5 were not drawn yet, so the lines were not checked against their real parts | CAD thread checks the whole house | CAD |

**Not drawn:** water inlet and shutoff valve at the house tap (plumbing plans them), the drip lines in the trays, outlets' strainers, floats, probes, level unit, floor tray, leak sensors, straps, clamps, cables, float switches of the can.
