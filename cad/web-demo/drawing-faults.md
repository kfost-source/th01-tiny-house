# Demo walk-through: what has to change in the house drawing (draft 12)

2026-12-28. Seen in the demo at kfost.com/th01-demo and traced to main 78e89376. Positions are plan axes in mm (demo = plan + 2,437 / -1,073 / +845).

| # | Part | Where | What is wrong | Source |
|---|---|---|---|---|
| 1 | Front door, SHL-DOR-21xx | far side, x 1,040 to 1,946 | No handle, lever, push bar or hinges on either face | openings.yaml, "undrawn" |
| 2 | Rear glass door, SHL-DOR-20xx | rear, y 700 to 1,460 | The same. windows-and-doors.md says the outside handle has no place yet: needs a decision | openings.yaml, "undrawn" |
| 3 | Bed and bath windows, SHL-WIN-21xx/22xx | | No push bar, red handle, latches or hinges | openings.yaml, "undrawn" |
| 4 | Post beside the window, SHL-WIN-2303 (3 pieces) | x 1,219, -1,041 (sun side), -791 (far side), 100 off the wall | The owner's "floating rods". Sockets are not drawn, so 80 mm of air to the wall | ladder_parts.yaml |
| 5 | Grab bar inside, SHL-WIN-2302 (6 pieces) | both sides of each window, 60 off the wall | Brackets are not drawn, 44 mm of air (28 at the sunk bar) | ladder_parts.yaml |
| 6 | Clear film, GRW-SUN-311x, 316x, 319x | garden front y 806 to 844; end sheets | Named "clear film" but has finish FIN-SPACE-GARDEN, which is opaque. Plants are hidden from the room | garden_front.py line 53 |
| 7 | Dosing machine | x 3,206 to 4,203, wheels at z 175 | "Platform under the wheels" is in "undrawn", so the wheels hang 175 above the floor. Already in work | dosing_hold.yaml |
| 8 | Front and rear legs, 4 | frame-v1.yaml: from the pin x 2,350 and 6,730, y 750 | Undrawn, so the parked house rests on its wheels and the nose hangs free | trailer.yaml line 4 |
| 9 | grab bar at the bath window, INT-STR-2011 | x 1,110 to 1,140, z 960 to 1,460 | Old placeholder block (looks like loose timber), replaced by the sunk bar; should go | gooseneck-7400.yaml line 107 |
| 10 | eye and skin rinse, INT-STR-2009 | x 2,790 to 3,110, z 1,700 to 2,100 | Old placeholder block, looks like a wooden crate in the garden window. Coordinator: the rinse is now a bag on a bar with a folding tub, so the block goes | gooseneck-7400.yaml line 98 |
| 11 | Frost pipe under the floor, out and forward | x 4,150 to 4,585, y -125 to 140, z -280 to -200 | CORRECTED (first listed as the greywater tank). A white box 60 mm under the floor with no hangers, stands out at the sun side behind the wheels | gooseneck-7400.yaml |
| 12 | Wheels | both axles | Hubs and axle arms undrawn, 13 to 16 mm of air | trailer.yaml line 4 |
| 13 | Shower head and toilet pedal | bath | Shower head 20 mm clear of its arm, pedal 28 mm clear of the toilet | bath.yaml |

Only in the demo, its own fault: the tomato plants. The page spreads eight vines over 2.0 m of an older, longer garden, so the last two stand in and behind side wall 1. The eight strings in the drawing are right (x 1,720 to 3,010, y 68).

How it was found: all 1,508 separate pieces of the demo model were checked for anything with more than 12.5 mm of air on every side, then looked at one by one. Slips thinner than that stay unseen. The demo model is a simplified copy, so a joint can also be missing there only.
