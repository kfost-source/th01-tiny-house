# The dosing machine in the house model

2026-12-25. Nutrient Dosing Machine 3.11.0 (Copyright 2026 Kurt Foster, CERN-OHL-P-2.0), unchanged, at the place floor plan 5 gives it. The machine is still to be built, so every size and weight is from its model.

**Result: a light model of the machine stands in FreeCAD, STEP and Blender from one source, and the three match.** 55 kinds of part, 86 pieces, 162.5 kg empty (CALCULATED by the machine's project). No two of its parts overlap. Not on Onshape. **The full version, every part of the machine, stands at the same place and matches too.** The garden's plumbing has [its own page](garden-pipes.md).

![From the screen end](dosing-machine-screen-end.png)
![From the outlet end](dosing-machine-outlet-end.png)

The walls, floor and grey base in the pictures are stand-ins for looking only. Colors were chosen for the pictures.

## Which version for what

| | Light | Full |
| --- | --- | --- |
| What it is | `cad/route/dosing_machine.yaml` and `models/dosing_machine.py` | The machine project's own matched FreeCAD and Blender pair, 2,101 parts without liquids, laid in at the same place |
| Use | House model, clash checks, weight, plumbing | Close pictures, questions about the machine's inside |
| State | Built and checked | Placed and checked: `python cad/route/dosing_machine_full.py FOLDER`. The files, about 160 MB, are made when needed and not in the repository |
| Left out | Screws, cables, inner hoses, small fittings, labels, cups. 10.6 kg of these and 5.0 kg of allowance are in the frame's weight, with the center of gravity set to match | Nothing |

The outside agrees with the machine's own data within 1.3 mm. Below, its data reach 5.1 mm lower: there the wheel boxes are larger than the wheels.

**Place:** a half turn about the vertical, no mirror image. x = 4,178.8 - machine x, y = 632.3 - machine y, z = 175 + machine z. The model reads the block from the plan file and moves with it.

## Connections

House axes, mm: x from the inside of the lower front wall to the rear, y from the sun side, z from the lower floor. Positions CALCULATED from the machine's model.

| Connection | Size | x | y | z | Points to |
| --- | --- | --- | --- | --- | --- |
| Outlet 1 | push fitting for 12.7 mm tube, 9.5 inside | 3,245 | 562 | 547 | front of the house |
| Outlet 2 | same | 3,245 | 457 | 547 | front |
| Outlet 3 | same | 3,245 | 352 | 547 | front |
| Outlet 4 | same | 3,245 | 247 | 547 | front |
| Outlet 5 | same | 3,245 | 142 | 547 | front |
| Outlet 6 | same | 3,245 | 562 | 667 | front |
| Outlet 7 | same | 3,245 | 457 | 667 | front |
| Outlet 8 | same | 3,245 | 352 | 667 | front |
| **Outlet 9, the drain for rejected water** | same | 3,245 | 247 | 667 | front |
| Water in, BH-02 | 3/4 in garden hose thread; male or female is unstated | 3,949 | 53 | 769 | sun side wall, 53 mm away |
| Tray drain, valve worked by hand | about 13 mm | 3,930 | 655 | 399 | walkway |
| Water wand, hangs at the screen end | its own 1.5 m hose | 4,104 | 592 | 1,215 at the top | up |
| Power in, gland M20 at the control box | cable from the adapter | 4,087 | 192 | 552 | down |
| Mains adapter on its tray, cord with plug | | 4,034 to 4,139 | 240 to 460 | 413 to 447 | cord coiled beside it |
| Cables to the garden, two glands M25 | crop kit socket X20 (24 V and data) and SV-S | 4,057 | 207 | 551 | down |

- **SV-S, a shutoff valve at the house tap, belongs to the machine but is not in its model.** It has no place in the house yet.
- X20 is a terminal on the board inside the control box. Which of the two M25 glands its cable uses is not stated in the model.
- **No part looks like a maker's own CAD file.** The machine's parts list and licence page say all were drawn by the project; the outlines of board parts come from the KiCad library (CC BY-SA with its design exception) and are not in the light model.

## Checks

`python cad/route/build.py dosing_machine`:

```
FreeCAD to STEP     PASS   1308 of 1308 checks
FreeCAD to Blender  PASS   1566 of 1566 checks
FreeCAD to Onshape  NOT RUN
clash check PASS   123 close pairs, 0 unplanned
mass drawn 162.500 kg, center 3741.8, 358.3, 687.0 mm
```

The run as a whole still says FAIL, for one reason: there is no released parts list to compare with, because this model has not been released.

`python cad/route/dosing_machine_source.py FOLDER --check` compares size and weight with the machine's own data; FOLDER is its repository.

**Full version,** 2,101 parts and the picture on the screen:

```
FreeCAD 26.3.0: 2102 objects, Blender 5.3.1: 2102, in both 2102
largest difference in place or turn: 0.00039 (limit 0.01 mm)
outside of FreeCAD and Blender: 0.0 mm apart (limit 0.3)
RESULT: MATCH
```

This compares places and the outside. That each shape is the same in both files is the machine project's own check, not repeated here. The machine reaches 1.4 mm past the plan's block toward the rear and 0.3 toward the walkway.

**Still to be checked:** against other parts of the house (walls, holder, shelves), by a separate reader, and against a real machine.
