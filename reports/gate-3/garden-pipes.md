# Garden plumbing in the house model

2026-12-25. Floor plan 5, frozen (gate2/interior-short fffbbb7e), hose plan of the garden (gate3/garden-safe-food 83bc23e4), plant rack of the CAD route (gate2/house-draft b8649a1c), dosing machine unchanged ([its page](dosing-machine-in-house.md)). Drawing only: nothing built, no flow, strength or leak test.

**Result: tanks, pumps and lines find room without touching the machine, the rack, the floor rings or the straight straps over the tanks. FreeCAD, STEP and Blender match.** The strip between sun wall and machine takes all returns, so no drain crosses above the machine.

**Still to be solved: the drains of the two long root trays.** The garden wants an outlet in every corner. The front one has a single outlet here, the rear one none. With the front end high by 3%, about 12 L would stand in them (reviewer's sum).

![Machine, tanks and lines](garden-pipes.png)
![The three tanks](garden-pipes-tanks.png)
![Machine's outlets, side wall 1 left out](garden-pipes-behind-wall.png)

The colors only tell the loops apart. Orange: root trays. Green: leaves. Magenta: sun wall. Blue: returns from the high shelf. Red: rejected water. Shelf, trays, gutter, drinking tank and walls are stand-ins in the pictures.

## What is drawn

`cad/route/garden_pipes.yaml` (sizes), `cad/route/models/garden_pipes.py` (53 parts), `cad/route/garden_pipes_fit.py` (checks), `tests/test_machine_in_house.py`. Numbers TH01-WAT-FRS-3501 to 3506 and TH01-GRW-DOS-3511 to 3595.

| Part | How | Tag |
| --- | --- | --- |
| Three tanks | Two of 170 x 740 x 432 mm for sun wall and leaves, a narrow one for the root trays | sizes ASSUMED, places from the plan |
| Feeds | Outlets 5, 3 and 2 through straight stubs and an elbow, one bend of 63.5 mm at the sun wall, own valve and meter, ending above the water | way SOURCED from the hose plan |
| Pumps | Three in the water, sealed, low voltage, so nothing that switches lies below the gas slot | ASSUMED |
| Shelf supply | 22 mm, up behind the machine, over side wall 1, to the middle of the shelf | ASSUMED |
| Shelf returns | One for each end, 32 mm inside, an outlet in each corner, joined only at the leaf tank | rule SOURCED |
| Leaf tray | An outlet of 25 mm in each corner, each with its own falling pipe into the leaf tank | rule SOURCED |
| Rejected water | Outlet 9, over the platform, valve, coupling, can | SOURCED, details ASSUMED |

## How full the tanks may be

When a pump stops, the water in pipes and trays comes back. The first drawing left no room for it and would have spilled 3 to 7 L from the leaf tank: found by the reviewer. Now the overflow's edge is the full mark **with the pumps stopped**.

| Tank | Overflow edge | Fill to at most, pumps in pulses | After a long run | Brim |
| --- | --- | --- | --- | --- |
| Sun wall | 42.5 L | 41 L | 41 L | 49.9 L |
| Leaves | 42.5 L | **38.5 L** | **34.5 L** | 49.9 L |
| Root trays | 33 L | 31.5 L | 31.5 L | 35.9 L |

CALCULATED; the litres that come back (4, or 8 after a long run, and 1.5) are the garden's estimates. **The garden's level unit has to count with the pumps stopped.** If it stops filling at 42 L while the leaf pump runs, up to 7.5 L go to the floor tray.

## Checks

```
FreeCAD to STEP     PASS   798 of 798 checks
FreeCAD to Blender  PASS   957 of 957 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   179 close pairs, 0 unplanned
overlaps with the machine: 0
overlaps with floor rings and straps: 0
overlaps with the rack, first tray shortened: 0
tests/test_machine_in_house.py 12 passed
```

The build as a whole says FAIL for one reason: no released parts list to compare with.

- **Returns of the high shelf:** at least 15.0% fall everywhere, no dip, 38 and 79 mm above the wheel cover.
- **Drain hose over the platform:** falls 45 mm on 580, 7.8%, or 4.8% if the floor is 3% off level the wrong way. 16 mm above the platform. The last 50 mm, through the coupling, are level.
- **Weight drawn:** 21.4 kg empty. Clamps, floats, probes, straps, cables and control box are not in it.

## What does not fit, or is a risk

| | What | Proposal | Whose |
| --- | --- | --- | --- |
| 1 | **Root trays: one outlet for eight corners.** The drinking tank (top z 515) leaves no height for a falling pipe below them, and the rack's front feet close the front | Compare three ways: a tray floor that slopes to the front, trays set higher with a pipe below them, a shallower drinking tank | Garden |
| 2 | **The leaf tank can empty through its pipes.** The two shelf returns enter 190 mm under the water: a torn seal there lets out about 23 L. The shelf supply dips outside the tank: broken at its low point it siphons about 14 L | A small air hole in the supply inside the tank; welded, not clamped, pipe stubs; floor tray sized for it | Garden, plumbing |
| 3 | **The rack's first tray has to begin at x 1,668,** 40 mm later than drawn there. Agreed with the garden (leaf tray 0.35 m²) | Change it in the rack's drawing | CAD |
| 4 | One pump feeds shelf (z 1,760) and leaf tray (z 625). Without a brake nearly all water takes the low way | Hand valve drawn at the tray's branch; to be tried, 18 W may be too little | Garden |
| 5 | Side wall 1 in one piece: blocked by the rack's rear end frame and the glass front on the drawings, not tested as a movement | Two pieces, accepted ([DEC-059](../../decisions/DEC-059.md)) | CAD |
| 6 | Side wall 1's notch at the sun wall: 47 wide, now z 345 to 457 | Fitted seal | Garden |
| 7 | Feeds run low between machine and tank, so plant food stays in them | Accept, or rinse with the last litre | Garden |
| 8 | Lines of one loop cross the lid of another: a drip would mix them | No joint above a lid | Garden |
| 9 | The elbow of outlet 3 and the tube of outlet 2 pass with 2 to 3 mm | Clip together or sleeve | Garden |
| 10 | The vines' gutter has one drain, at its front end | Second one, or accept | Garden |
| 11 | The drain hose passes the outlet-end wheel only about 7 mm outside its turning circle | Lock the wheel turned inward | CAD |

**Still to be drawn:** water inlet and shutoff valve at the house tap (plumbing plans them), drip lines, strainers, floats, probes, pump wells, loose plates against sway, level unit, floor tray, leak sensors, straps, clamps, cables, the can's float switches. The strap paths are assumed straight.

**Review:** one separate reader, nine findings, worked in as above. The corrections still need a second reading. A picture then showed one more fault, a drain arm with an open end; it is corrected and tested for.

## Paused here, 2026-12-25: what the next one picks up

1. **Side wall 1 in two pieces with its hooks: still to be drawn, still to be tried.** Sizes are in `reports/gate-3/outlet-hoses.md` of gate3/garden-safe-food 83addccc. Draw it as its own group, try the way in (20 mm nearer the walkway, down, 20 toward the sun wall), then have a separate reader look at the hooks.
2. **The garden's top screws do not meet the rack yet.** They are meant for the rack's rear end frame at z 500. That frame starts at z 543, its lowest tie at z 560. Proposal, box arithmetic only: that tie at z 518 to 543, level with the back rail.
3. **The upper piece has little way out:** 25 mm between the end frame (to x 3,130) and the garden's rear pane (from x 3,155), and the wall's folds are 30 deep. Folds of at most 25 would pass. To be tried in the model.
4. The rack's first tray 40 mm shorter at its front (row 3 above).
5. The notch in the garden's page still says z 345 to 450; the lines now need 345 to 457.
6. Drains of the root trays (row 1).

**To repeat the checks:** set `TH01_PLAN` to the plan file of gate2/interior-short fffbbb7e, then `python cad/route/build.py garden_pipes` and `python cad/route/garden_pipes_fit.py`.
