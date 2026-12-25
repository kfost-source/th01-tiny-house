# The whole house, first draft in FreeCAD, STEP and Blender

**Draft from floor plan version 4 (gate2/interior-short 0f121d72), 2026-12-25. Not released, not reviewed by a second person, nothing here is shown to be safe.** Renewed whenever a larger part is added.

Files: `cad/freecad/th01-house-draft-v4.FCStd`, `cad/step/th01-house-draft-v4.step`, `cad/blender/th01-house-draft-v4.blend`. FreeCAD and STEP carry no colors yet; Blender has those of `interior/scheme/surfaces.yaml`, chosen by eye. Pictures: `reports/gate-2/house-draft-v4/`.

## What was run

```
model th01-house-draft-v4, parameters revision 11, 300 part numbers, 491 placed parts
FreeCAD to STEP     PASS   7368 of 7368 checks
FreeCAD to Blender  PASS   8841 of 8841 checks
FreeCAD to Onshape  NOT RUN
clash check FAIL   843 close pairs in 2 states, 134 unplanned
    travel: 81 overlaps of 41 kinds; home: 53 overlaps of 36 kinds; each counted once: 81 of 41 kinds
```

The result is FAIL because of the clashes and because a draft has no released parts list. The parity checks were run on the Blender file before `looks.py` changed its materials; `looks.py` moves and reshapes nothing. The three files were copied to the project folder and opened there: 491 solids in the STEP file, 491 pieces in Blender.

The model's drawn mass, 3,249 kg, is **not the weight of the house**: blocks carry the plan's figures, many parts are missing.

## Drawn part by part, and still a plain block

- **Part by part:** walls, floors, roof with their skins and foam; windows, skylight, glass door, front door leaf; ladder plates and grab bars; garden shelves, trays, lamps, glass front; road holder of the dosing machine; battery with steel ring, end plates, fire floor, guard and gas pipes under the floor; neck, risers, rails, axle tubes, wheels.
- **Block:** kitchen, bed, bath, stairs, cupboards, table and seats, power bay, climate units, tanks, dosing machine, solar panels, gas riser at the rear.
- **Missing:** plants, all pipes and cables but the two gas pipes, joints of the frame, springs, hangers, brakes, diagonals, legs, jacks, lights, chains, coupler's lower end, frames and locks of the doors, power bay hatch, kitchen window, stair landing, the hood's air flap, battery cradles, truck.

## Overlaps, all 41 kinds

Volume of the largest one, cm3 (SIMULATED geometry). "both" is driving and parked.

| Part | runs into | cm3 | when |
| --- | --- | --- | --- |
| Frame rail | Floor outside skin | 536.5 | both |
| dosing machine | End bar for the road | 243.6 | travel |
| Frame rail | Floor foam | 223.5 | both |
| Cross-member between the rails | Outside angle 60 x 60 x 2, floor, end | 192.6 | both |
| Cross-member between the rails | Floor outside skin | 183.6 | both |
| Cross-member between the rails | Floor foam | 153.0 | both |
| shower | Grab bar inside, brackets not drawn | 101.8 | both |
| Cross-member between the rails | Outside angle 60 x 60 x 2, floor, end | 93.0 | both |
| Frame rail | Wheel cover far side, outside skin | 67.0 | both |
| Frame rail | Wheel cover sun side, outside skin | 67.0 | both |
| bath wall | Grab bar inside, brackets not drawn | 63.2 | both |
| dosing machine | Leg in front of the machine | 41.6 | both |
| Axle tube, hangers and arms not drawn | Frame rail | 34.2 | both |
| Upright on the wall, high shelves | Inside angle 40 x 40 x 2, wall corner | 30.4 | both |
| Frame rail | Wheel cover far side, firm foam | 27.2 | both |
| Frame rail | Wheel cover sun side, firm foam | 27.2 | both |
| entrance cupboard | Grab bar inside, brackets not drawn | 23.8 | both |
| dosing machine | Shoe on the wall, front end | 18.5 | both |
| dosing machine | Shoe on the wall, rear end | 18.5 | both |
| dosing machine | Brace from leg to rail | 15.6 | both |
| Foot toward the wall | Inside angle 40 x 40 x 2, floor, end | 14.6 | both |
| Frame rail | Outside angle 60 x 60 x 2, floor, end | 12.2 | both |
| Frame rail | Outside angle 60 x 60 x 2, floor, end | 8.2 | both |
| dosing machine | Pad of a tongue, meets the tube's end | 5.8 | travel |
| Shoe on the wall, rear end | Inside angle 40 x 40 x 2, wall corner | 5.1 | both |
| Coupler tube, outline of the lower end missing | Pin beam | 4.6 | both |
| rear guard bar | Gas pipe of battery 1, under the floor | 3.2 | both |
| rear guard bar | Gas pipe of battery 2, under the floor | 2.9 | both |
| dosing machine | Plate of a tongue | 2.7 | travel |
| Pad of a tongue, meets the tube's end | Shoe on the wall, front end | 2.7 | travel |
| Pad of a tongue, meets the tube's end | Shoe on the wall, rear end | 2.7 | travel |
| Rail on the floor | Inside angle 40 x 40 x 2, floor, end | 2.1 | both |
| Side beam | End plate at the plugs | 1.9 | both |
| Side beam | End plate at the gas outlets | 1.9 | both |
| side wall 1, removable end | Foot angle at the floor | 1.3 | both |
| Rail of the frame at the high shelves | Inside angle 40 x 40 x 2, roof, end | 1.1 | both |
| side wall 1, removable end | Post, floor to ceiling | 0.9 | both |
| Frame rail | Wheel cover far side, inside skin | 0.7 | both |
| Frame rail | Wheel cover sun side, inside skin | 0.7 | both |
| Battery MG RS230 11.8 kWh, our outline | Gas pipe of battery 1, under the floor | 0.6 | both |
| Battery MG RS230 11.8 kWh, our outline | Gas pipe of battery 2, under the floor | 0.6 | both |

**134 is both states added up.** On the road there are 81 overlaps, parked 53. Counted once, 81 remain, because everything that overlaps parked also overlaps on the road. Each state was always judged on its own, so none of them comes from mixing the two; the summary now also counts them apart. All 81 are really in the drawing.

| Group | Kinds | What it is | Who changes it |
| --- | --- | --- | --- |
| Rails and cross-members in the floor | 8 | The frame study has the rails' top at 699.5 over the road, the plan the floor's underside at 692: 7.5 mm (cross-members 8) | trailer, with floor plan |
| Rails and wheel covers | 6 | The covers' inner sides reach into the rails' flange | trailer, with shell |
| Axle tubes and rails | 1 | Tube's top at 411, rail's lower edge at 394.5: 16.5 mm. Real arms and height are not drawn | trailer |
| Grab bars at the bath window | 3 | In shower, bath wall, entrance cupboard | floor plan 5 |
| Dosing machine and its holder | 7 | The machine is a block that contains the holder's space | goes with the real machine, dosing machine thread |
| Pads on the wall shoes, on the road | 2 | The pads run into the shoes by a corner | this thread |
| Holder's feet, rail and shoe, garden's uprights and rail, against the shell's inside angles | 5 | Need notches or packers | this thread; the feet garden |
| Removable wall and garden post | 2 | Wall block meets post and foot angle | floor plan 5 |
| Gas pipes and rear guard bar | 2 | The bar needs two openings, or the pipes another way out | battery |
| Battery ring, pipe ends, coupler | 5 | Joints not drawn as joints | this thread |

**Tight, no overlap:** the gas pipes pass the axle tubes' clamps (top at 436) with 20 mm; the axles may still move 10 mm back or 30 forward. Below the rear cross tube 45 mm, below the ring's rear bar 29 mm. The two pipes touch each other if they slant toward the sun side from x 4,450 behind the pin; turned squarely at 4,480 and 4,600 they keep 18 mm.

## Make it again

Files named here from other branches are `interior/scheme/surfaces.yaml` and `cad/route/plans/gooseneck-7400.yaml` of floor plan 4.

```
TH01_PLAN=<plan 4> TH01_NAME=th01-house-draft-v4 python cad/route/build.py house_detail
python cad/route/looks.py _scratch/cad/house_detail <plan 4> <surfaces.yaml> cad/route/house_shots.yaml OUT.blend PICTURES --samples 160
python cad/route/caption.py cad/route/house_captions.yaml PICTURES CAPTIONED
```
