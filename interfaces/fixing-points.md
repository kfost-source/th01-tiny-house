<!-- made by sim/interfaces/fixing_points.py from fixing-points.yaml, do not edit -->
# Every fixing point in walls, floor and roof

2026-12-25. **FIRST LIST, on paper only. Plates are glued in while the panels are made, so nothing on this list can be added later.** Loads CALCULATED by hand sums or taken from the owners' pages; plates from the shell thread, SIMULATED, not reviewed, never pulled. Most places were set here inside each thing's box of floor plan 3 (d357b2d) and **their owners have not said yes.** Plan 4 will move some.

**72 things, 256 points, about 49 kg of plates. 8 things have no place at all, 4 ask more than their plate may carry, 10 plates meet a hole, a corner, a wheel cover or each other.** Do not order panels before these three lists are empty.

x runs from the inside of the front wall to the rear, y from the sun wall to the door wall, z up from the house floor, mm. Load: kN on one point, 1.5 counted in, one neighbour open. If shell's "allowed" already holds a reserve, we count it twice, on the careful side.

## Asks more than the plate may carry

| | Thing | Load | Plate | Allowed |
| --- | --- | --- | --- | --- |
| FP-03 | Garden end frames beside the window | 2.30 | narrow | no value |
| FP-12 | Dosing machine, six bolts under the front rail | 4.90 | floor | 3.6 |
| FP-66 | Bed ladder door side, plates of two bolts | 2.40 | bed ladder | 1.6 |
| FP-67 | Bed ladder sun side, plates of two bolts | 2.40 | bed ladder | 1.6 |

**Dosing machine:** the wall now holds, the floor only one direction at a time. **Drinking tank:** its straps, rated 1.33 kN, are too weak by the same rule. **The ladders:** in normal use just inside their value (1.4 and 1.55 of 1.6 kN on the hardest bolt), with no further 1.5; if a bed ladder's foot slides, a lower bolt gets 2.4 and is over it.

## No place yet

| | Thing | Owner | Points | Load | Why open |
| --- | --- | --- | --- | --- | --- |
| FP-18 | Control cabinet, home server, alarm panel | Controls | 4 | 0.52 | 35 kg in the weight list, no box in the plan |
| FP-19 | Two boxes for alarm batteries and barriers | Electrical | 8 | 0.13 | must stand where battery gas does not come; weight ASSUMED for both |
| FP-20 | Climate units indoors, two | Climate | 8 | 0.14 | 10.8 kg each by its sheet; bare units since 05:28 UTC, new place not drawn |
| FP-21 | Gas sensor, relay and mixing fan at each climate unit | Climate | 4 | 0.06 | not chosen, not weighed (05:33 UTC); kg ASSUMED |
| FP-22 | Dehumidifier | Climate | 4 | 0.27 | no box in the plan |
| FP-33 | Catch tank under the stairs | Plumbing | 4 | 0.50 | 4 kg and 30 L, ASSUMED |
| FP-55 | Extinguisher at the rear glass door | Layout | 2 | 0.13 | fire asks: side away from the gas pipes, z 800 and 1,050, reachable from the threshold, not over the hob, not behind the open door. Only 126 mm of wall lie there between door hole and kitchen block |
| FP-71 | Spare fan with two dampers | Air | 2 | 0.24 | weight assumed, count is a guess; needs an intake of its own |

## Plates that meet something

Under 35 mm to a hole is listed; shell asks for "away from edges" without a number.

| Thing | Where | What |
| --- | --- | --- |
| Drinking tank, straps | floor, 2,380/90 and 2,725/90 and 3,070/90 | plate lies in the wheel cover, not in the floor |
| Drinking tank, end stops | floor, 3,345/310 | plate lies in the wheel cover, not in the floor |
| Bed ladder door side, plates of two bolts | door, -1,550/1,350 and -1,100/1,350 | plate ends 0 mm from the hole of the bed window door side |
| Bed ladder sun side, plates of two bolts | sun, -1,800/1,350 and -1,350/1,350 | plate ends 0 mm from the hole of the bed window sun side |
| Bath ladder, two bars of four bolts | sun, 830/825 | plate ends 0 mm from the hole of the bath window |
| Drinking tank, end stops | floor, 3,345/310 | plate meets that of: Water treatment vessels |

## Above the battery

The battery's fire floor lies under x 2,584 to 3,712, from rail to rail (DEC-055). **These 18 plates are glued in from above and stay blind: no bolt, screw or drill goes through the panel here.** A bolt's length has to be fixed for it.

| | Thing | x/y |
| --- | --- | --- |
| FP-02 | Garden trays, two front feet, two bolts each | 3,194/780, 3,334/780 |
| FP-08 | Low shelves, front feet | 2,632/1,560, 3,200/1,560 |
| FP-11 | Garden glass front, middle foot that unbolts | 2,600/825 |
| FP-17 | Power bay, feet of its frame | 3,351/1,640 |
| FP-27 | Drinking tank, straps | 2,725/800, 3,070/800 |
| FP-28 | Drinking tank, end stops | 3,345/580 |
| FP-30 | Water treatment vessels | 3,457/700 |
| FP-39 | Bay panels 1 and 2 | 3,351/1,790 |
| FP-59 | Load rings in the aisle for the road | 2,590/1,060, 2,590/1,400, 3,480/1,060, 3,480/1,400 |
| FP-73 | Garden glass front, rear post | 3,619/825 |
| FP-77 | Side wall 1, floor | 3,621/330, 3,621/500 |

## The whole list

| | Thing | Owner | In | x | y | z | Points | Load | Plate, allowed | Place | From |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FP-01 | Garden trays, back rail | Garden | sun | 1,660, 2,036, 2,412, 2,788, 3,164, 3,540 | 0 | 540 | 6 | 0.73 | wall, 2.4 | set | rack.py: 0.67 up or down with 0.28 pull |
| FP-02 | Garden trays, two front feet, two bolts each | Garden | floor | 2,114, 2,254, 3,194, 3,334 | 780 | 0 | 4 | 1.12 | floor, 3.6 | set | rack.py, pulled up, a bolt open |
| FP-03 | Garden end frames beside the window | Garden | sun | 1,590, 3,590 | 0 | 1,000, 1,950 | 4 | 2.30 | narrow, no value | drawn | about 1.4 on the frame, up to 2.3 on the bolt from prying (gate3/garden-safe-food 7e871b90). Shell has no value for this plate |
| FP-04 | Vine gutter | Garden | sun | 1,700, 2,300, 2,880, 3,480 | 0 | 705 | 4 | 0.16 | wall, 2.4 | drawn | rack.py |
| FP-06 | High shelves | Garden | sun | 3,667, 4,596 | 0 | 1,400, 1,780, 2,160 | 6 | 0.97 | wall, 2.4 | set | rack report: up and outward together |
| FP-07 | Low shelves, wall | Garden | door | 2,679, 3,266 | 2,146 | 500, 1,200 | 4 | 0.87 | wall, 2.4 | set | rack.py, each nut. One end may go to the power bay's panel |
| FP-08 | Low shelves, front feet | Garden | floor | 2,632, 3,200 | 1,560 | 0 | 2 | 0.87 | floor, 3.6 | set | taken as the wall nuts; no sum of its own |
| FP-09 | Garden glass front, two posts, two bolts each | Interior | floor | 1,581 | 825 | 0 | 1 | 5.20 | post, 8.0 | drawn | front post; the rear one is at the end of the list. garden-front.md: 2.5 a bolt, both at once 5.2 taken as twice 2.6; one alone 2.7 |
| FP-10 | Garden glass front, front post head | Interior | ceiling | 1,541, 1,621 | 825 | 2,440 | 2 | 0.46 | roof, 1.3 | set | garden-front.md, sideways |
| FP-11 | Garden glass front, middle foot that unbolts | Interior | floor | 2,600 | 825 | 0 | 1 | 0.71 | floor, 3.6 | set | garden-front.md, one bolt gone |
| FP-12 | Dosing machine, six bolts under the front rail | Garden | floor | 3,790, 3,920, 4,050, 4,210, 4,340, 4,470 | 640 | 0 | 6 | 4.90 | floor, 3.6 | set | 1.9 kN in one direction at a time, up to 4.9 with all directions at once, one bolt open (garden-dosing-base.md, recount not read again). Moves with plan 4, not for ordering |
| FP-13 | Dosing machine, two wall shoes, four bolts each | Garden | sun | 3,671, 3,801, 4,447, 4,577 | 0 | 238, 488 | 8 | 2.00 | wall, 2.4 | set | hardest bolt, all directions at once, one open. Moves with plan 4, not for ordering |
| FP-14 | Cleaning cupboard | Interior | sun | 1,275, 1,470 | 0 | 300, 1,950 | 4 | 1.77 | wall, 2.4 | set | 16 kg and 40 of contents (Interior, 05:54 UTC) |
| FP-15 | Power bay, wall | Electrical | door | 3,145, 3,290 | 2,146 | 1,400, 2,360 | 4 | 1.96 | wall, 2.4 | set | 85 + 25 + 12 frame + 48 wiring + 12 contactors and fuses + 10 for the two Master LV boxes of DEC-055, unless they are in the 12. Clear of its own hatch only at the rear end |
| FP-16 | Power bay, wall under the hatch | Electrical | door | 2,264, 2,606, 2,955 | 2,146 | 1,355 | 3 | 1.96 | wall, 2.4 | set | the same body |
| FP-17 | Power bay, feet of its frame | Electrical | floor | 2,205, 3,351 | 1,640 | 0 | 2 | 1.96 | floor, 3.6 | set | the weight list has a frame of 12 kg with four posts to the floor and ties to wall and roof, not designed; the two rear posts would stand on the wheel cover or at the wall and are left out |
| FP-18 | Control cabinet, home server, alarm panel | Controls | open | ? | ? | ? | 4 | 0.52 | wall, if it is one, 2.4 | open | 35 kg in the weight list, no box in the plan |
| FP-19 | Two boxes for alarm batteries and barriers | Electrical | open | ? | ? | ? | 8 | 0.13 | wall, if it is one, 2.4 | open | must stand where battery gas does not come; weight ASSUMED for both |
| FP-20 | Climate units indoors, two | Climate | open | ? | ? | ? | 8 | 0.14 | wall, if it is one, 2.4 | open | 10.8 kg each by its sheet; bare units since 05:28 UTC, new place not drawn |
| FP-21 | Gas sensor, relay and mixing fan at each climate unit | Climate | open | ? | ? | ? | 4 | 0.06 | wall, if it is one, 2.4 | open | not chosen, not weighed (05:33 UTC); kg ASSUMED |
| FP-22 | Dehumidifier | Climate | open | ? | ? | ? | 4 | 0.27 | wall, if it is one, 2.4 | open | no box in the plan |
| FP-23 | Air exchanger over the bath | Air | ceiling | 610, 1,090 | 300, 800 | 2,440 | 4 | 0.39 | roof, 1.3 | set | Air says yes, 05:44 UTC, on paper. Soft hangers; its door swings down, so nothing may hang below it |
| FP-24 | Preheater 1 kW | Air | ceiling | 65, 265 | 1,200, 1,410 | 2,440 | 4 | 0.15 | roof, 1.3 | set | Air's proposal, box x 20 to 312, y 1,160 to 1,452, weight assumed. Air asked for two points at y 1,305; with one open the heater would hang from a single one and swing down, so four stand here, Air has to agree. Not shown: 0.3 m to the next bend and 13 mm free above. Layout must confirm it in plan 4 |
| FP-25 | Silencer to the rooms and the flat duct | Air | ceiling | 120, 280 | 230, 660, 1,090 | 2,440 | 6 | 0.11 | roof, 1.3 | set | Air: soft silencer of about 1 kg, assumed; the 5 kg with duct is ample |
| FP-26 | Hood | Interior | door | 3,831, 4,021 | 2,146 | 1,610, 1,810 | 4 | 0.38 | wall, 2.4 | set | the cupboard over it is gone, so it needs a hold of its own |
| FP-27 | Drinking tank, straps | Plumbing | floor | 2,380, 2,725, 3,070 | 90, 800 | 0 | 6 | 2.42 | floor, 3.6 | set | 219 kg full, 3 g and 1.5 on two of three straps. Plumbing counted 0.70 with 2 g, no 1.5 and all three; the strap itself is rated 1.33 |
| FP-28 | Drinking tank, end stops | Plumbing | floor | 2,105, 3,345 | 310, 580 | 0 | 4 | 2.58 | floor, 3.6 | set | 219 kg full at 0.8 g with 1.5, one of two left |
| FP-29 | Garden tanks, straps | Plumbing | floor | 1,765, 1,920 | 90, 790 | 0 | 4 | 1.32 | floor, 3.6 | set | first ring moved from 1,660, Plumbing has to agree. 180 kg full, 3 g and 1.5 on three of four straps; plumbing counted 0.43. Eight rings; the other four are not placed |
| FP-30 | Water treatment vessels | Plumbing | floor | 3,457 | 320, 700 | 0 | 2 | 2.35 | floor, 3.6 | set | moved from 3,500 for the joint plate; 3,457 instead of 3,450 also clears the garden tray foot by 3 mm. Plumbing has to agree |
| FP-31 | Water treatment vessels, back | Plumbing | sun | 3,340, 3,490 | 0 | 400 | 2 | 2.35 | wall, 2.4 | set | the same body |
| FP-32 | Water heater under the stairs | Plumbing | floor | 160, 625 | 1,750, 2,080 | 0 | 4 | 0.64 | floor, 3.6 | set | 10.4 kg and its water, rounded up, ASSUMED |
| FP-33 | Catch tank under the stairs | Plumbing | open | ? | ? | ? | 4 | 0.50 | wall, if it is one, 2.4 | open | 4 kg and 30 L, ASSUMED |
| FP-34 | Toilet | Plumbing | floor | 140, 460 | 1,070, 1,390 | 0 | 4 | 1.50 | floor, 3.6 | set | a person who sways, ASSUMED |
| FP-35 | Grab bar in the shower | Interior | sun | 80, 380 | 0 | 950 | 2 | 1.67 | wall, 2.4 | set | 1,112 N with 1.5, level |
| FP-36 | Level grab bar under the bath window | Anchors | sun | 880, 1,080 | 0 | 700 | 2 | 1.35 | wall, 2.4 | drawn | 0.9 kN with 1.5. Ladder page e84be5b1: 30 mm clear of the ladder's upper bar; whether a hand reaches it over the sill is assumed, to be tried |
| FP-37 | Linen cabinet, the step to the bath window | Interior | floor | 935, 1,115 | 90, 410 | 0 | 4 | 1.50 | floor, 3.6 | set | somebody stands on it, ASSUMED; the weight goes straight down, the plates stop it tipping and jumping. 24 kg with contents |
| FP-39 | Bay panels 1 and 2 | Interior | floor | 2,199, 3,351 | 1,790 | 0 | 2 | 0.16 | floor, 3.6 | set | 5.3 kg each; the low shelves may hang on the second |
| FP-40 | Bay panel 1, back | Interior | door | 2,199 | 2,146 | 300, 850 | 2 | 0.16 | wall, 2.4 | set | the same; counted as one body, though they are two |
| FP-41 | Side wall 1 beside the dosing machine | Garden | sun | 3,621 | 0 | 800, 1,180 | 2 | 0.15 | wall, 2.4 | drawn | bolts sealed, gas-tight to 1,250 mm; weight and middle ASSUMED |
| FP-42 | Bath wall | Interior | floor | 1,195 | 250, 780 | 0 | 2 | 0.90 | floor, 3.6 | set | the grab bar on it, 0.9 at its lower and upper hold; basin 14 kg hangs on it too |
| FP-43 | Bath wall, head | Interior | ceiling | 1,195 | 250, 780 | 2,440 | 2 | 0.90 | roof, 1.3 | set | as its foot. The wall is 2,100 high, two square tubes of 25 mm go on to the ceiling |
| FP-44 | Stair wall | Interior | floor | 100, 1,100 | 1,623 | 0 | 2 | 0.90 | floor, 3.6 | set | somebody leans on it |
| FP-45 | Stairs with drawers | Interior | floor | 810, 940 | 1,720, 2,070 | 0 | 4 | 1.29 | floor, 3.6 | set | 26 kg and 60 of contents, low steps full; the middle is a guess |
| FP-46 | Stairs, top | Interior | front | ? | 1,720, 2,070 | 950 | 2 | 1.29 | wall, 2.4 | set | the same body, held at the step of the house |
| FP-47 | Handrail at the stairs | Interior | door | 930, 550, 150 | 2,146 | 1,194, 1,544, 1,912 | 3 | 1.35 | wall, 2.4 | set | 0.9 kN with 1.5; x and z, 900 over the line of the steps. A second rail bolts through the stair wall |
| FP-48 | Kitchen block, wall | Interior | door | 4,320, 4,590 | 2,146 | 300, 800 | 4 | 1.60 | wall, 2.4 | set | 62 kg and 40 of contents |
| FP-49 | Kitchen block, floor | Interior | floor | 4,470, 4,610 | 1,650 | 0 | 2 | 1.60 | floor, 3.6 | set | the same body; the drain takes the place at the front corner |
| FP-50 | Hob block and worktops, wall | Interior | door | 3,955, 4,186 | 2,146 | 770 | 2 | 1.88 | wall, 2.4 | set | 17 + 16 and 50 of contents |
| FP-51 | Hob block and worktops, floor | Interior | floor | 3,955, 4,180 | 1,650 | 0 | 2 | 1.88 | floor, 3.6 | set | the same body |
| FP-52 | Fridge | Interior | door | 3,441, 3,816 | 2,146 | 300, 750 | 4 | 1.36 | wall, 2.4 | set | 18 kg and 15 of food; its own feet cannot hold it at 3 g |
| FP-53 | Food drawers | Interior | door | 2,276, 2,408, 2,540 | 2,146 | 1,000, 1,210 | 6 | 1.42 | wall, 2.4 | set | 6 kg and 20 of tins, ASSUMED |
| FP-54 | Extinguisher at the entrance | Fire | door | 2,045 | 2,146 | 800, 1,050 | 2 | 0.13 | wall, 2.4 | set | 3 kg, one of two holds left |
| FP-55 | Extinguisher at the rear glass door | Layout | open | ? | ? | ? | 2 | 0.13 | wall, if it is one, 2.4 | open | fire asks: side away from the gas pipes, z 800 and 1,050, reachable from the threshold, not over the hob, not behind the open door. Only 126 mm of wall lie there between door hole and kitchen block |
| FP-56 | Shelf over the rear window | Interior | rear | 4,676 | 690, 1,035, 1,380 | 2,150, 2,350 | 6 | 0.18 | wall, 2.4 | set | 3 kg and 5 of contents |
| FP-59 | Load rings in the aisle for the road | Layout | floor | 1,700, 2,590, 3,480 | 1,060, 1,400 | 0 | 6 | 2.95 | floor, 3.6 | set | 265 kg, 2.8 kN at 252 scaled: 13 table and stools, ASSUMED, 110 ground panels, 95 belongings, 12 rear steps, 35 anchors and straps; three straps, one lost. The slant of a strap makes it more |
| FP-61 | Bed base | Interior | deck | -2,330, -1,405, -480 | 130, 1,520 | 1,149 | 6 | 0.86 | floor, 3.6 | set | 28 kg, mattress and bedding ASSUMED |
| FP-62 | Clothes shelf | Interior | sun | -300, -100 | 0 | 1,300, 1,950 | 4 | 0.80 | wall, 2.4 | set | 15 kg and 30 of clothes. The plan's label allows 10 kg, so this is careful |
| FP-63 | Clothes shelf, foot at its free end | Interior | deck | -310, -185 | 900 | 1,149 | 2 | 0.80 | floor, 3.6 | set | the same body; 950 across, so the wall alone is a long lever |
| FP-64 | Bed wall and door, foot | Interior | deck | -60 | 120, 820, 1,520 | 1,149 | 3 | 1.35 | floor, 3.6 | set | guard 0.9 kN with 1.5 |
| FP-65 | Bed wall and door, head | Interior | ceiling | -60 | 120, 590, 1,060, 1,520 | 2,440 | 4 | 1.05 | roof, 1.3 | set | guard 0.9 kN with 1.5 at 1.0 m over the deck, ASSUMED: 1,000 of 1,291 mm goes to the head. The door's hinge side needs a point close by |
| FP-66 | Bed ladder door side, plates of two bolts | Anchors | door | -1,550, -1,100 | 2,146 | 1,230, 1,350 | 4 | 2.40 | bed ladder, 1.6 | drawn | escape-ladder-design.md: 2.4 on the harder lower bolt if the foot slides, 1.4 on an upper one in normal use. Shell has to answer. The page has bolts at 100 and 350 mm from the window's middle in one place, 125 and 375 in another; the first stands here |
| FP-67 | Bed ladder sun side, plates of two bolts | Anchors | sun | -1,800, -1,350 | 0 | 1,230, 1,350 | 4 | 2.40 | bed ladder, 1.6 | drawn | the same |
| FP-68 | Bath ladder, two bars of four bolts | Anchors | sun | 830 | 0 | 325, 825 | 2 | 1.55 | bath ladder, 1.6 | drawn | bolts at x 530, 730, 930, 1,130, one joined frame; hardest bolt, nothing to spare. Shell has to run the whole frame and confirm the length |
| FP-69 | Grab bars at the bed window, door side | Anchors | door | -1,900, -750 | 2,146 | 1,490, 1,890 | 4 | 1.35 | wall, 2.4 | drawn | 0.9 kN with 1.5; 100 mm outside the hole. Not checked against blind, flap and mattress |
| FP-70 | Silencer for used air | Air | ceiling | 370, 525 | 570, 1,050, 1,530 | 2,440 | 6 | 0.02 | roof, 1.3 | set | Air's points, inside x 333 to 562, y 530 to 1,578; weight assumed |
| FP-71 | Spare fan with two dampers | Air | open | ? | ? | ? | 2 | 0.24 | wall, if it is one, 2.4 | open | weight assumed, count is a guess; needs an intake of its own |
| FP-72 | Grab bars at the bed window, sun side | Anchors | sun | -2,150, -1,000 | 0 | 1,490, 1,890 | 4 | 1.35 | wall, 2.4 | drawn | 0.9 kN with 1.5; 100 mm outside the hole. Not checked against blind, flap and mattress |
| FP-73 | Garden glass front, rear post | Interior | floor | 3,619 | 825 | 0 | 1 | 5.20 | post, 8.0 | drawn | as the front post. The dosing machine's bolts start at x 3,790 now, so the two no longer share a plate; Garden would still like one larger plate for both |
| FP-74 | Garden glass front, rear post head | Interior | ceiling | 3,650 | 775, 875 | 2,440 | 2 | 0.46 | roof, 1.3 | set | garden-front.md, sideways; both bolts behind the post, clear of the skylight |
| FP-75 | Bay panel 2, back | Interior | door | 3,351 | 2,146 | 300, 950 | 2 | 0.16 | wall, 2.4 | set | at z 300 one plate with the fridge, x 3,291 to 3,501 |
| FP-76 | Stair wall, head | Interior | ceiling | 100, 1,100 | 1,623 | 2,440 | 2 | 0.90 | roof, 1.3 | set | as its foot; the same square tubes as at the bath wall |
| FP-77 | Side wall 1, floor | Garden | floor | 3,621 | 330, 500 | 0 | 2 | 0.15 | floor, 3.6 | drawn | the same body |

## Outside: no plate and no value yet

Shell's plates sit behind the inner skin. **For the outer skin nobody has a value.**

| Thing | Owner | Where |
| --- | --- | --- |
| Rear outdoor unit, 25 kg | Climate | x 4,823 to 5,193, y 1,500 to 2,220, floor height; whether on the frame or the wall is not said |
| Two battery gas pipes, never joined: clamps every 0.5 m, folding joint at the roof edge, a catch for the folded top | Gas, Pack, Build | sun-side rear corner, x 4,960 and 5,095, to 1.5 m over the roof panels. Raised, one pipe: 57 N and 43 Nm in a 22 m/s gust, 241 N and 180 Nm at 45 (floor-battery-duct.md). Road shake not counted |
| Bed ladder's hook plates on the outside | Anchors | flat steel of 5 mm is too weak (420 N/mm²); thicker or folded, not sized |
| Post beside each bed and bath window, two sockets each, 1.5 kN in any direction | Anchors | x -810 (door side) and -1,060 (sun side), and 1,200 at the bath window; at sill height and 0.8 m higher. **Possible clash:** at the beds the lower socket comes close to the front edge of the rear grab bar's plate |
| Pads for the bath ladder's legs, 1.5 kN push each | Anchors | 0.75 m under its plates |
| Sun rollers at the garden window and the skylight, side rails | Windows, Shell | 1.2 kN a screw was assumed for an insert glued into the outer skin; nobody has a value. Windows proposes a solid glass-fibre strip in the hole's side edges, or screws into the window's frame. Until then the rollers stay in above 10 m/s, about 60 N a screw. The framed screens sit on the window leaves and need no plate |
| Insulated entry steps at both doors: hooks that carry steps, rail and a person | Layout, Build | front door and rear glass door, about 16 kg each, ASSUMED; no load on the hooks known. The rail stands on the lower part of the steps, not on the door frame |
| Tail lamps, marker lamps, dish, sensors | Trailer, Network | lamp place clashes with the gas pipes |
| Two roof anchor plates 600 x 160 x 8, ten M8 each, 22.2 kN | Shell | 900 and 3,500 mm behind the pin; solved in deck-shell.md |
| Roof panels on glass-fibre strips | Air | glued on the outside, no plate (roof-panel-mounts.md) |

## Holes that are known to be missing here

- Four holes for the battery leads, two a battery, each with a gas-tight steel sleeve. **Not placed.** The plugs are at the front end, x 2,744, y about 829 and 1,318; no hole may cross the fire floor, x 2,584 to 3,712; the power bay stands at x 2,246 to 3,046, the wheel cover begins at y 1,894. That leaves about x 2,250 to 2,540 in front of the battery (Electrical, Pack, Shell).

## Small things, a nut without a plate

- Exit lights 12, sirens 3, smoke, gas, carbon monoxide, heat and leak sensors, thermometers.
- Lamps at bed and door, buttons, breaker labels, sockets, cable and pipe clips.
- Bed fan (about 2 kg, Air: screw nuts in the fixed strip over the bed doorway), doorway fan, shower fan, garden air fans, dampers, grilles.
- Blinds, curtains, fire board behind the hob (12 kg on many screws), window blinds.

## How it was counted, and what is not in it

- A stiff body on equal springs, 3 g up or down, 0.8 along and 0.5 across at once, times 1.5, each point open in turn. Real things bend and rest on the floor or wall, which mostly helps. **Things without a place are counted as an even share: a lower bound.** Loads taken from owners' pages follow their rules.
- The weight list has no line of its own for the plates; a cupboard's plate takes two nuts 50 mm apart; small screw nuts, glue and the panels' foam that falls away are not counted.
- **Not in it:** windows and doors (own frames), glue and bolts between house and frame (ICD-09), tanks and battery under the floor (on the frame), wall cupboards that plan 3 no longer has, Wall heater (no electric heaters since 05:22 UTC), third mushroom box (not in the first build), refrigerant troughs, side wall 2, the outdoor unit and boxes hung on the neck.
- Every plate is aluminium in a glass-fibre wall. **Whether one that joins hand and frame counts as live metal is for electrical** (the ladder plates do).
