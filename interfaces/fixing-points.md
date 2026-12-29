<!-- made by sim/interfaces/fixing_points.py from fixing-points.yaml, do not edit -->
# Every fixing point in walls, floor and roof

2026-12-28. **FIRST LIST, on paper only. Plates are glued in while the panels are made, so nothing on this list can be added later.** Loads CALCULATED by hand sums or taken from the owners' pages; plates from the shell thread, CALCULATED, not reviewed, never pulled. Places from their owners or set here, **checked one by one against floor plan 5. What later decisions withdrew or moved is corrected; the full check against house draft 12 is still to come.**

**87 things, 249 points, about 75 kg of plates. 7 things have no place at all, 11 ask more than their plate may carry, 24 plates meet a hole, a corner, a wheel cover or each other.** Do not order panels before these three lists are empty.

x runs from the inside of the front wall to the rear, y from the sun wall to the door wall, z up from the house floor, mm. Load: kN on one point, 1.5 counted in, one neighbour open. Allowed: shell's table with a factor of 2 inside, less near a hole, and less near another plate by how hard that one is pulled.

## Asks more than the plate may carry

| | Thing | Load | Plate | Allowed |
| --- | --- | --- | --- | --- |
| FP-03 | Garden front end frame beside the window | 2.30 | wall | 1.52 |
| FP-15 | Power bay, wall | 2.24 | wall | 1.43 |
| FP-16 | Power bay, wall under the hatch | 2.24 | wall | 1.72 |
| FP-18 | Control cabinet with home server | 2.83 | wall 160 | 1.65 |
| FP-48 | Kitchen block, wall | 1.95 | wall | 1.33 |
| FP-50 | Hob block and worktops, wall | 2.02 | wall | 1.36 |
| FP-52 | Fridge | 1.41 | wall | 1.37 |
| FP-53 | Food drawers | 1.56 | wall | 1.31 |
| FP-66 | Bed ladder door side, four plates of two bolts | 2.40 | bed ladder | 1.90 |
| FP-67 | Bed ladder sun side, four plates of two bolts | 2.40 | bed ladder | 1.90 |
| FP-91 | Long garden tanks, wall side | 2.90 | wall, if it is one | 2.40 |

**Three ways out, for the owners to choose:** a larger plate from shell's table; plates further apart; or, behind power bay, kitchen, hob, fridge and food drawers, **one continuous plate instead of single ones,** for which shell has no value yet. The floor under the garden has three long plates of 6 mm in Garden's drawing. **Plate 1 carries 6.55 of 7.3 kN at its hardest spot.** Weakening by holes is not in the sum for these two plates. Loads along the floor are not in these numbers. **The ladders:** the bath holds only with the glass-fibre strip in the hole's edge; without it 0.8 kN is left of 1.55. The beds' lower bolts do not hold yet if the foot slides: **until they do, a bed ladder is not shown as a way out in that case.**

## No place yet

| | Thing | Owner | Points | Load | Why open |
| --- | --- | --- | --- | --- | --- |
| FP-19 | Two boxes for alarm batteries and barriers | Electrical | 8 | 0.17 | must stand where battery gas does not come; weight ASSUMED for both |
| FP-21 | Gas sensor and relay at each climate unit | Climate | 4 | 0.04 | not chosen, not weighed (05:33 UTC). **Each unit also needs a gas fan of 110 L/s that always runs (SAF-25); plan 5 has none and its weight is not in here**; kg ASSUMED |
| FP-55 | Extinguisher at the rear glass door | Layout | 2 | 0.18 | fire asks: side away from the gas pipes, z 800 and 1,050, reachable from the threshold, not over the hob, not behind the open door. Only 126 mm of wall lie there between door hole and kitchen block |
| FP-71 | Spare fan with two dampers | Air | 2 | 0.32 | weight assumed, count is a guess; needs an intake of its own |
| FP-82 | Alarm panel by the entrance door | Controls | 2 | 0.18 | not in the cabinet: a person going out has to see it (network thread, 06:08 UTC). Weight and count ASSUMED, already in the 35 kg of the cabinet |
| FP-91 | Long garden tanks, wall side | Plumbing | 2 | 2.90 | how their back edge is held down is not solved |
| FP-96 | Bed door, post and hinges | Windows | 2 | 0.35 | plan 5 has the post at x -30 to 0, y 2,106 to 2,146; the bed wall's last points are at y 1,520 |

## Plates that meet something

Under 20 mm to a hole is listed: there a plate loses up to a fifth of its value, and in a hole it cannot be (shell, 06:04 UTC).

| Thing | Where | What |
| --- | --- | --- |
| Power bay, feet of its frame | floor, 2,205/1,640 | plate lies 19 mm in the hole of the battery lead A plus |
| Climate unit at the door side of the rear wall | rear, 2,016/2,070 | plate lies 96 mm in the hole of the refrigerant pipes of the garden unit |
| Water heater under the stairs | floor, 160/1,750 | plate ends 8 mm from the hole of the heater's drain |
| Stair wall | floor, 100/1,623 | plate lies 18 mm in the hole of the heater's drain |
| Bed ladder door side, four plates of two bolts | door, -1,700/1,270 and -1,450/1,270 and -1,200/1,270 and -950/1,270 | plate ends 0 mm from the hole of the bed window door side |
| Bed ladder sun side, four plates of two bolts | sun, -1,950/1,270 and -1,700/1,270 and -1,450/1,270 and -1,200/1,270 | plate ends 0 mm from the hole of the bed window sun side |
| Bath ladder, two bars of four bolts | sun, 830/810 | plate ends 0 mm from the hole of the bath window |
| Climate unit at the sun side of the rear wall | rear, 659/2,070 | plate lies 41 mm in the hole of the refrigerant pipes of the rooms unit |
| Long floor plate 1, x 1,430 to 2,400 | floor, 1,915/588.5 | plate ends 10 mm from the hole of the drain at 2440/660 |
| Long floor plate 1, x 1,430 to 2,400 | floor, 1,915/588.5 | plate ends 16 mm from the hole of the drain at 2440/480 |
| Long floor plate 2, x 2,480 to 3,391 | floor, 2,935.5/588.5 | plate ends 10 mm from the hole of the drain at 2440/660 |
| Long floor plate 2, x 2,480 to 3,391 | floor, 2,935.5/588.5 | plate ends 16 mm from the hole of the drain at 2440/480 |
| Bar of the rinse bag, over the garden window | sun, 2,950/2,350 | plate ends 5 mm from the hole of the garden window |
| Rail B over the garden, one plate with the rack's upper bolt | sun, 3,160/2,365 | plate ends 5 mm from the hole of the garden window |
| Garden rack, lower rear bolt, with the vine gutter's last | sun, 3,117.5/690 | plate ends 10 mm from the hole of the garden window |
| Long floor plate 3, x 4,032 to 4,302 | floor, 4,167/685 | plate ends 7 mm from the hole of the overflow, up |
| Control cabinet with home server | sun, 1,297/2,125 and 1,297/2,350 | its own plates meet: one longer plate |

## Above the battery

The battery's fire floor lies under x 2,584 to 3,732, from rail to rail (DEC-055). **These 5 plates are glued in from above and stay blind: no bolt, screw or drill goes through the panel here, nor within 0.6 m of it.** A bolt's length has to be fixed for it.

| | Thing | x/y |
| --- | --- | --- |
| FP-08 | Low shelves, front feet | 2,632/1,560, 3,200/1,560 |
| FP-17 | Power bay, feet of its frame | 3,351/1,640 |
| FP-39 | Bay panels 1 and 2 | 3,351/1,790 |
| FP-94 | Long floor plate 2, x 2,480 to 3,391 | 2,935.5/588.5 |

## The whole list

| | Thing | Owner | In | x | y | z | Points | Load | Plate, allowed | Place | From |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FP-01 | Garden trays, back rail | Garden | sun | 1,640, 1,922, 2,204, 2,486, 2,768, 3,050 | 0 | 530 | 6 | 0.73 | wall, 1.20 | set | Garden (gate3/garden-tank-stand 1d37fa42); the last plate x 2,990 to 3,110, z 485 to 585, stays under the rack's lower plate. rack.py: 0.67 up or down with 0.28 pull |
| FP-02 | Garden trays, two front feet, two bolts each | Garden | floor | 2,114, 2,254, 3,194, 3,334 | 780 | 0 | 4 | 1.12 | shared 1 and 2 | set | rack.py, pulled up, a bolt open |
| FP-03 | Garden front end frame beside the window | Garden | sun | 1,585 | 0 | 1,000, 1,950 | 2 | 2.30 | wall, 1.52 | drawn | the rear frame has lines of its own (rail B, rack's lower bolt). About 1.4 on the frame, up to 2.3 on the bolt from prying; places agreed by Garden (gate3/garden-safe-food 0a40e609) |
| FP-04 | Vine gutter | Garden | sun | 1,700, 2,150, 2,600 | 0 | 705 | 3 | 0.16 | wall, 1.65 | drawn | rack.py; the fourth bolt, x 3,050, sits in the plate of the rack's lower bolt |
| FP-06 | High shelves | Garden | sun | 3,667, 4,190 | 0 | 1,400, 1,780 | 4 | 0.97 | wall, 2.36 | set | rack report: up and outward together; plan 5 has one tier, box z 1,300 to 1,850, so this load is on the careful side. Its rear end stands at x 4,190; the old point at 4,596 met the feed tank's strip (DEC-083) |
| FP-07 | Low shelves, wall | Garden | door | 2,679, 3,266 | 2,146 | 500, 1,200 | 4 | 0.87 | wall, 1.37 | set | rack.py, each nut. One end may go to the power bay's panel |
| FP-08 | Low shelves, front feet | Garden | floor | 2,632, 3,200 | 1,560 | 0 | 2 | 0.87 | floor, 2.22 | set | taken as the wall nuts; no sum of its own |
| FP-09 | Garden glass front, front post | Interior | floor | 1,581 | 825 | 0 | 1 | 2.70 | shared 1 | drawn | Interior (gate2/plan-2-check b43a5f58): 2.5 kN up at one bolt with 1.3 down at the other, 2.7 at one if its neighbour is gone; the whole foot pulls up 1.2 |
| FP-10 | Garden glass front, front post head | Interior | ceiling | 1,541, 1,621 | 825 | 2,440 | 2 | 0.46 | roof, 0.65 | set | garden-front.md, sideways |
| FP-11 | Garden glass front, middle foot that unbolts | Interior | floor | 2,600 | 825 | 0 | 1 | 0.71 | shared 2 | set | garden-front.md, one bolt gone |
| FP-12 | Dosing machine, rear floor foot, four M8 | Garden | floor | 4,167 | 690 | 0 | 1 | 3.40 | shared 3 | drawn | DEC-089 and shell (DEC-083, section 4c): bolts x 4,137 and 4,197, y 670 and 710; 3.4 on the foot, up to 2.9 on one screw, which are the limits: 0.62 to 0.69 of the allowed with plate 3 of 6 mm |
| FP-13 | Dosing machine, two wall shoes | Garden, Shell | sun | 3,260, 4,167 | 0 | 360 | 2 | 1.50 | shoe wall, 1.60 | drawn | DEC-089 and shell (DEC-083, section 4c): four M8 each, x 3,233 and 3,287, 4,140 and 4,194, z 306 and 383; kN of the hardest screw with one of four open, 1.0 on two others at once. The load is for one screw, not for the plate |
| FP-14 | Cleaning cupboard | Interior | sun | 1,335, 1,535 | 0 | 300, 1,750 | 4 | 1.75 | wall, 1.80 | set | 16 kg and 40 of contents (Interior, 05:54 UTC); plan 5: x 1,215 to 1,560, 849 deep. On the road 36 kg of contents, label 40 (DEC-084). Moved 60 to the rear, clear of the bath ladder's plate (DEC-083) |
| FP-15 | Power bay, wall | Electrical | door | 3,145, 3,290 | 2,146 | 1,400, 2,360 | 4 | 2.24 | wall, 1.43 | set | 85 + 25 + 8 breaker panel (whether it hangs here is ASSUMED) + 12 frame + 48 wiring + 12 contactors and fuses + 10 for the two Master LV boxes of DEC-055, unless they are in the 12. Clear of its own hatch only at the rear end |
| FP-16 | Power bay, wall under the hatch | Electrical | door | 2,264, 2,606, 2,955 | 2,146 | 1,355 | 3 | 2.24 | wall, 1.72 | set | the same body |
| FP-17 | Power bay, feet of its frame | Electrical | floor | 2,205, 3,351 | 1,640 | 0 | 2 | 2.24 | floor, 2.29 | set | the weight list has a frame of 12 kg with four posts to the floor and ties to wall and roof, not designed; the two rear posts would stand on the wheel cover or at the wall and are left out |
| FP-18 | Control cabinet with home server | Controls | sun | 1,297, 1,455 | 0 | 2,125, 2,350 | 4 | 2.83 | wall 160, 1.65 | set | box of plan 5 over the cleaning cupboard, x 1,215 to 1,560, y 0 to 600, z 1,995 to 2,440. Controls and network have to say yes: it is high, needs the folding step, and must be ventilated |
| FP-19 | Two boxes for alarm batteries and barriers | Electrical | open | ? | ? | ? | 8 | 0.17 | wall, if it is one, 2.40 | open | must stand where battery gas does not come; weight ASSUMED for both |
| FP-20 | Climate unit at the door side of the rear wall | Climate | rear | 4,676 | 1,487, 2,016 | 2,070, 2,230 | 4 | 0.43 | wall, 1.25 | set | box x 4,476 to 4,676, y 1,387 to 2,116, z 1,998 to 2,290 (coordinator, 06:38 UTC); 10.8 kg by its sheet, points set here inside the box |
| FP-21 | Gas sensor and relay at each climate unit | Climate | open | ? | ? | ? | 4 | 0.04 | wall, if it is one, 2.40 | open | not chosen, not weighed (05:33 UTC). **Each unit also needs a gas fan of 110 L/s that always runs (SAF-25); plan 5 has none and its weight is not in here**; kg ASSUMED |
| FP-23 | Air exchanger over the bath | Air | ceiling | 610, 1,090 | 300, 800 | 2,440 | 4 | 0.43 | roof, 0.77 | set | Air says yes, 05:44 UTC, on paper. Soft hangers; its door swings down, so nothing may hang below it |
| FP-24 | Preheater 1 kW | Air | ceiling | 65, 237 | 1,360, 1,530 | 2,440 | 4 | 0.13 | roof, 0.71 | set | box of plan 4, y 1,300 to 1,592; four points, because two on one line let it swing down with one open. Weight assumed |
| FP-25 | Silencer to the bed | Air | ceiling | 50, 140 | 150, 500, 850 | 2,440 | 6 | 0.05 | roof, 0.70 | set | box of plan 4, x 5 to 185, y 0 to 1,000; soft, about 1 kg and its straight duct, assumed |
| FP-26 | Hood | Interior | door | 3,831, 4,021 | 2,146 | 1,610, 1,810 | 4 | 0.38 | wall, 1.74 | set | the cupboard over it is gone, so it needs a hold of its own; the upper points stand 150 mm over its box, so it needs two arms up |
| FP-27 | Drinking tank, three cross ties on the floor | Plumbing | floor | 2,270, 2,725, 3,055 | 385, 640 | 0 | 6 | 3.50 | shared 1 and 2 | set | Garden's places (gate3/garden-safe-food 6a13fd25), Plumbing has to say yes and check that the tank may reach 225 mm past the last tie. Two bolts each, 60 mm apart along y, sized for 5 kN. All six share 2.6 kN lengthwise when braking |
| FP-29 | Long garden tanks, front rings | Plumbing | floor | 1,700, 1,900 | 775 | 0 | 2 | 2.90 | shared 1 | set | one of two straps lost (gate3/garden-safe-food 6a13fd25), Plumbing has to say yes |
| FP-32 | Water heater under the stairs | Plumbing | floor | 160, 625 | 1,750, 2,080 | 0 | 4 | 0.70 | floor, 1.67 | set | 10.4 kg and its water, rounded up, ASSUMED. The plate at 160/1,750 is cut beside the heater's drain hole at 67/1,690 (DEC-083) |
| FP-34 | Toilet | Plumbing | floor | 140, 460 | 1,070, 1,390 | 0 | 4 | 1.50 | floor, 3.27 | set | a person who sways, ASSUMED |
| FP-35 | Grab bar in the shower | Interior | sun | 80, 360 | 0 | 950 | 2 | 1.67 | wall 160, 2.00 | set | 1,112 N with 1.5, level |
| FP-36 | Level grab bar under the bath window | Anchors | sun | 880, 1,080 | 0 | 680 | 2 | 1.35 | wall, 1.38 | drawn | 0.9 kN with 1.5. Ladder page e84be5b1: clear of the ladder's upper bar; whether a hand reaches it over the sill is assumed, to be tried |
| FP-37 | Linen cabinet, the step to the bath window | Interior | floor | 935, 1,115 | 90, 410 | 0 | 4 | 1.50 | floor, 2.52 | set | somebody stands on it, ASSUMED; the weight goes straight down, the plates stop it tipping and jumping. 24 kg with contents |
| FP-39 | Bay panels 1 and 2 | Interior | floor | 2,199, 3,351 | 1,790 | 0 | 2 | 0.18 | floor, 2.21 | set | 5.3 kg each; the low shelves may hang on the second |
| FP-40 | Bay panel 1, back | Interior | door | 2,199 | 2,146 | 300, 850 | 2 | 0.18 | wall, 1.30 | set | the same; counted as one body, though they are two |
| FP-41 | Side wall 1 beside the dosing machine | Garden | sun | 3,188 | 0 | 750, 1,180 | 2 | 0.19 | wall, 1.94 | set | Garden's place (gate3/garden-tank-stand 883a126a). The one at z 750 sits in the rack's lower plate, the one at z 1,180 in a plate of 100 x 100 of its own. Bolts sealed, gas-tight to 1,250 mm; weight ASSUMED |
| FP-42 | Bath wall | Interior | floor | 1,195 | 250, 780 | 0 | 2 | 0.90 | floor, 2.34 | set | the grab bar on it, 0.9 at its lower and upper hold; basin 14 kg hangs on it too |
| FP-43 | Bath wall, head | Interior | ceiling | 1,195 | 250, 780 | 2,440 | 2 | 0.90 | roof, 1.05 | set | as its foot. The wall is 2,100 high, two square tubes of 25 mm go on to the ceiling |
| FP-44 | Stair wall | Interior | floor | 100, 1,100 | 1,623 | 0 | 2 | 0.90 | floor, 1.82 | set | somebody leans on it. The plate at x 100 is cut beside the heater's drain hole (DEC-083) |
| FP-45 | Stairs with drawers | Interior | floor | 810, 940 | 1,720, 2,070 | 0 | 4 | 1.30 | floor, 1.94 | set | 26 kg and 60 of contents, low steps full; the middle is a guess |
| FP-46 | Stairs, top | Interior | front | ? | 1,720, 2,070 | 950 | 2 | 1.30 | wall, 2.40 | set | the same body, held at the step of the house |
| FP-47 | Handrail at the stairs | Interior | door | 930, 550, 150 | 2,146 | 1,194, 1,544, 1,912 | 3 | 1.35 | wall, 2.40 | set | 0.9 kN with 1.5; x and z, 900 over the line of the steps. A second rail bolts through the stair wall |
| FP-48 | Kitchen block, wall | Interior | door | 4,320, 4,590 | 2,146 | 300, 800 | 4 | 1.95 | wall, 1.33 | set | 62 kg and 40 of contents |
| FP-49 | Kitchen block, floor | Interior | floor | 4,470, 4,610 | 1,650 | 0 | 2 | 1.95 | floor, 2.07 | set | the same body; the drain takes the place at the front corner |
| FP-50 | Hob block and worktops, wall | Interior | door | 3,955, 4,186 | 2,146 | 770 | 2 | 2.02 | wall, 1.36 | set | 17 + 16 and 50 of contents |
| FP-51 | Hob block and worktops, floor | Interior | floor | 3,955, 4,180 | 1,650 | 0 | 2 | 2.02 | floor, 2.81 | set | the same body |
| FP-52 | Fridge | Interior | door | 3,441, 3,816 | 2,146 | 300, 750 | 4 | 1.41 | wall, 1.37 | set | 18 kg and 15 of food; its own feet cannot hold it at 3 g |
| FP-53 | Food drawers | Interior | door | 2,276, 2,408, 2,540 | 2,146 | 1,000, 1,210 | 6 | 1.56 | wall, 1.31 | set | 6 kg and 20 of tins, ASSUMED |
| FP-54 | Extinguisher at the entrance | Fire | door | 2,045 | 2,146 | 800, 1,050 | 2 | 0.18 | wall, 1.52 | set | 3 kg, one of two holds left |
| FP-55 | Extinguisher at the rear glass door | Layout | open | ? | ? | ? | 2 | 0.18 | wall, if it is one, 2.40 | open | fire asks: side away from the gas pipes, z 800 and 1,050, reachable from the threshold, not over the hob, not behind the open door. Only 126 mm of wall lie there between door hole and kitchen block |
| FP-59 | Load rings in the aisle for the road, folded steps | Layout | floor | 2,440, 3,884 | 1,090, 1,420 | 0 | 4 | 4.00 | floor 160, 4.05 | drawn | new places by shell (DEC-083, section 4b): steps 60 kg with their stop bars and the crates' straps 2.40 upward on the hardest ring, the rest up to 4.0 is for tightening, 4.05 allowed. **Each strap tightened by hand to 0.7 kN at most.** Rings lie flush, they stand in a way out |
| FP-61 | Bed base | Interior | deck | -2,330, -1,405, -480 | 130, 1,520 | 1,149 | 6 | 1.06 | floor, 3.60 | set | 28 kg, mattress and bedding ASSUMED |
| FP-62 | Clothes shelf | Interior | sun | -300, -100 | 0 | 1,300, 1,950 | 4 | 1.01 | wall, 1.80 | set | 15 kg and 30 of clothes. The plan's label allows 10 kg, so this is careful |
| FP-63 | Clothes shelf, foot at its free end | Interior | deck | -310, -185 | 900 | 1,149 | 2 | 1.01 | floor, 1.87 | set | the same body; 950 across, so the wall alone is a long lever |
| FP-64 | Bed wall and door, foot | Interior | deck | -60 | 120, 820, 1,520 | 1,149 | 3 | 1.35 | floor, 2.31 | set | guard 0.9 kN with 1.5 |
| FP-65 | Bed wall and door, head | Interior | ceiling | -60 | 120, 590, 1,060, 1,520 | 2,440 | 4 | 1.05 | roof 120, 1.34 | set | guard 0.9 kN with 1.5 at 1.0 m over the deck, ASSUMED: 1,000 of 1,291 mm goes to the head. The door's hinge side needs a point close by |
| FP-66 | Bed ladder door side, four plates of two bolts | Anchors | door | -1,700, -1,450, -1,200, -950 | 2,146 | 1,270 | 4 | 2.40 | bed ladder, 1.90 | drawn | upper bolts 1.4 of 2.05 kN. **A lower bolt gets 2.4 if the foot slides, 1.9 allowed: does not hold yet** (gate2/ladders-lower-sills 3775dd44). One plate for an upper and a lower bolt, bolts at 125 and 375 mm from the window's middle; the page also says 100 and 350, where these plates would overlap. It ends about 1 mm over the deck floor |
| FP-67 | Bed ladder sun side, four plates of two bolts | Anchors | sun | -1,950, -1,700, -1,450, -1,200 | 0 | 1,270 | 4 | 2.40 | bed ladder, 1.90 | drawn | the same |
| FP-68 | Bath ladder, two bars of four bolts | Anchors | sun | 830 | 0 | 225, 810 | 2 | 1.42 | bath ladder, 1.55 | drawn | bolts at x 530, 730, 930, 1,130, z 225 and 825, hooks at 200 mm (coordinator, 06:43 UTC; the ladder page still has rows 0.50 m apart, then 1.55 of 1.55). **The strip in the hole's edge is safety-critical.** Shear is not known to be in shell's value |
| FP-69 | Grab bars at the bed window, door side | Anchors | door | -1,900, -750 | 2,146 | 1,490, 1,890 | 4 | 1.35 | wall, 1.56 | drawn | 0.9 kN with 1.5; 100 mm outside the hole. Not checked against blind, flap and mattress |
| FP-70 | Silencer for used air | Air | ceiling | 415, 515 | 330, 750, 1,170 | 2,440 | 6 | 0.02 | roof, 0.72 | set | box of plan 4, x 375 to 555, y 250 to 1,250; weight assumed. Air gave x 370 and 525, y up to 1,530 from plan 3 |
| FP-71 | Spare fan with two dampers | Air | open | ? | ? | ? | 2 | 0.32 | wall, if it is one, 2.40 | open | weight assumed, count is a guess; needs an intake of its own |
| FP-72 | Grab bars at the bed window, sun side | Anchors | sun | -2,150, -1,000 | 0 | 1,490, 1,890 | 4 | 1.35 | wall, 1.56 | drawn | 0.9 kN with 1.5; 100 mm outside the hole. Not checked against blind, flap and mattress |
| FP-73 | Garden glass front, rear post, and dosing machine's front foot | Interior, Garden | floor | 3,215 | 757 | 0 | 1 | 6.00 | shared 2 | drawn | foot 3.4 and post 2.6 (garden/floor_points.py). Post bolts x 3,120 and 3,218, y 825; foot bolts x 3,231 and 3,291, y 670 and 710. Interior (gate2/plan-2-check b43a5f58): 2.5 kN up at one bolt with 1.3 down at the other, 2.7 at one if its neighbour is gone; the whole foot pulls up 1.2 |
| FP-74 | Garden glass front, rear post head | Interior | ceiling | 3,650 | 775, 875 | 2,440 | 2 | 0.46 | roof, 0.75 | set | garden-front.md, sideways; both bolts behind the post, clear of the skylight |
| FP-75 | Bay panel 2, back | Interior | door | 3,351 | 2,146 | 300, 950 | 2 | 0.18 | wall, 1.80 | set | at z 300 one plate with the fridge, x 3,291 to 3,501 |
| FP-76 | Stair wall, head | Interior | ceiling | 100, 1,100 | 1,623 | 2,440 | 2 | 0.90 | roof, 0.91 | set | as its foot; the same square tubes as at the bath wall |
| FP-77 | Side wall 1, floor | Garden | floor | 3,184 | 355, 450 | 0 | 2 | 0.19 | shared 2 | set | the same body |
| FP-78 | Climate unit at the sun side of the rear wall | Climate | rear | 4,676 | 130, 659 | 2,070, 2,230 | 4 | 0.43 | wall, 1.25 | set | box y 30 to 759, the same heights; as the other one |
| FP-79 | Pots pull-out | Interior | door | 2,330, 2,550 | 2,146 | 300, 780 | 4 | 1.74 | wall, 1.94 | set | new in plan 4: 14 kg and 30 of contents, x 2,216 to 2,616 |
| FP-82 | Alarm panel by the entrance door | Controls | open | ? | ? | ? | 2 | 0.18 | wall, if it is one, 2.40 | open | not in the cabinet: a person going out has to see it (network thread, 06:08 UTC). Weight and count ASSUMED, already in the 35 kg of the cabinet |
| FP-91 | Long garden tanks, wall side | Plumbing | open | ? | ? | ? | 2 | 2.90 | wall, if it is one, 2.40 | open | how their back edge is held down is not solved |
| FP-92 | Narrow garden tank, rings | Plumbing | floor | 2,020, 2,062 | 235, 775 | 0 | 4 | 1.13 | shared 1 | set | gate3/garden-safe-food 6a13fd25; stops at both ends, their bolts are not drawn yet |
| FP-93 | Long floor plate 1, x 1,430 to 2,400 | Garden, Shell | floor | 1,915 | 588.5 | 0 | 1 | 6.55 | long 1, 7.30 | drawn | garden/floor_points.py: y 135 to 925 up to x 2,233, from there 252 to 925. Hardest spot: the garden tray's front foot with its three tanks, 6.55 of 7.3 for a pull with all its near neighbours; 0.89 in shell's run with every pull at once, SIMULATED |
| FP-94 | Long floor plate 2, x 2,480 to 3,391 | Garden, Shell | floor | 2,935.5 | 588.5 | 0 | 1 | 7.12 | long 2, 7.30 | drawn | garden/floor_points.py: hardest spot is the glass front's rear post with the dosing machine's front foot and the tray's foot, 7.12 of 7.3: this corner is full. Blind bolts only, the battery is below |
| FP-95 | Mixing fans under the ceiling | Climate | ceiling | 2,150, 2,850 | 1,175, 1,295 | 2,440 | 4 | 0.06 | roof, 0.85 | set | strip of plan 5, x 2,100 to 2,900, y 1,135 to 1,335; four fans, none chosen |
| FP-96 | Bed door, post and hinges | Windows | open | ? | ? | ? | 2 | 0.35 | wall, if it is one, 2.40 | open | plan 5 has the post at x -30 to 0, y 2,106 to 2,146; the bed wall's last points are at y 1,520 |
| FP-97 | Feed tank T-501, ledge on the sun wall | Garden, Shell | sun | 4,520 | 0 | 908 | 1 | 0.28 | tank ledge, 1.20 | drawn | DEC-083, four M6 at z 908, tank full although it rides empty |
| FP-98 | Feed tank T-501, front rail on the rear wall | Garden, Shell | rear | 4,676 | 231 | 912 | 1 | 0.42 | tank rail, 1.20 | drawn | DEC-083, two M6 at z 887 and 937; 0.19 on the road, 0.42 parked with the tie gone |
| FP-99 | Feed tank T-501, tie and first strap strip | Garden, Shell | sun | 4,437 | 0 | 1,185 | 1 | 0.30 | tank strip, 1.20 | drawn | DEC-083, one piece: tie x 4,427, z 1,225 and 1,275; straps x 4,445, z 1,020, 1,160, 1,350 |
| FP-100 | Feed tank T-501, second strap strip | Garden, Shell | sun | 4,610 | 0 | 1,185 | 1 | 0.07 | tank strap, 1.20 | drawn | DEC-083, x 4,610, same heights |
| FP-101 | Bar of the rinse bag, over the garden window | Interior, Shell | sun | 2,950 | 0 | 2,350 | 1 | 1.24 | rinse bar, 2.60 | drawn | DEC-083 and DEC-084: two M6 at x 2,900 and 3,000, z 2,345; 0.43 on the road, 1.24 in the trial with 100 kg. Only with the block of stronger foam x 2,850 to 3,300, z 2,300 to 2,440; bar at most 50 off the wall |
| FP-102 | Rail B over the garden, one plate with the rack's upper bolt | Garden, Shell | sun | 3,160 | 0 | 2,365 | 1 | 1.40 | rail and rack, 2.50 | drawn | DEC-083: rail B x 3,129 and 3,209, z 2,394; rack x 3,117, z 2,335, straight through its upright (section 4c), 0.57 to 0.61 of the allowed, 0.66 on garden's finest mesh. With the same foam block |
| FP-103 | Load rings behind the folded steps, crates (until DEC-097's steps are built, then out) | Layout | floor | 4,550 | 1,090, 1,420 | 0 | 2 | 2.50 | crate ring, 2.50 | drawn | rings at x 4,575, 25 off the middle of their plates (DEC-083, section 4b), flush: 50 kg of crates, holders, plate and beam give 0.98 upward, 1.5 are left for tightening, 0.7 a strap at most. A stop against sliding and the cross strap's points are still to be drawn |
| FP-104 | Garden rack, lower rear bolt, with the vine gutter's last | Garden, Shell | sun | 3,117.5 | 0 | 690 | 1 | 2.70 | rack low, 2.70 | drawn | DEC-083, section 4c: rack x 3,117, z 690, carries all weight of the rear frame; gutter x 3,050, z 705 |
| FP-105 | Long floor plate 3, x 4,032 to 4,302 | Garden, Shell | floor | 4,167 | 685 | 0 | 1 | 3.40 | long 3, 3.40 | drawn | garden/floor_points.py: y 505 to 865, the dosing machine's rear foot; back to 6 mm (section 4c) |
| FP-106 | Water treatment, pressure tank | Plumbing, Shell | sun | 4,520 | 0 | 640, 780 | 2 | 0.64 | bay strip, 0.66 | drawn | water_bay_holder in water/plumbing/plumbing.yaml: M6 at x 4,440 and 4,600, z 640 and 780; 12.5 kg with all water, though it rides drained |
| FP-107 | Water treatment, pump, lamp, house valve, switches | Plumbing, Shell | sun | 4,520 | 0 | 230, 490 | 2 | 0.22 | bay strip, 0.66 | drawn | water_bay_holder in water/plumbing/plumbing.yaml: M6 at x 4,440 and 4,600, z 230 and 490; 7.5 kg with all water, though it rides drained |
| FP-108 | Water treatment, filter with PS-101 | Plumbing, Shell | rear | 4,676 | 155 | 505 | 1 | 0.46 | bay rear, 1.20 | drawn | water_bay_holder in water/plumbing/plumbing.yaml: M6 at y 120 and 190, z 480 and 530; 4.5 kg with all water, though it rides drained |

## Outside: no plate and no value yet

**Shell, 06:04 UTC: the standard plate glued behind the outer skin holds 2.6 kN of straight pull,** 3 kN along the wall if it acts at most 30 mm off the skin. CALCULATED, not reviewed. Places below are still open.

| Thing | Owner | Where |
| --- | --- | --- |
| Two outdoor climate units, one over the other | Shell, Climate | on two uprights at the rear wall, six wall bolts with plates and bushes behind the skin (shell-rear-units.md, house draft 12). The house travels with them only after the shaker test PT-55; pull test PT-56 |
| Two battery gas pipes, never joined: clamps every 0.5 m, folding joint at the roof edge, a catch for the folded top | Gas, Pack, Build | sun-side rear corner, x 4,960 and 5,095, to 1.5 m over the roof panels. Raised, one pipe: 57 N and 43 Nm in a 22 m/s gust, 241 N and 180 Nm at 45 (floor-battery-duct.md). Road shake not counted |
| Bed ladder's hook plates on the outside | Anchors | flat steel of 5 mm is too weak (420 N/mm²); thicker or folded, not sized |
| Post beside each bed and bath window, two sockets each, 1.5 kN in any direction | Anchors | x -810 (door side) and -1,060 (sun side), and 1,200 at the bath window; at sill height and 0.8 m higher. **Possible clash:** at the beds the lower socket comes close to the front edge of the rear grab bar's plate |
| Pads for the bath ladder's legs, 1.5 kN push each | Anchors | 0.75 m under its plates |
| Sun rollers at the garden window and the skylight, side rails | Windows, Shell | 1.2 kN a screw was assumed for an insert glued into the outer skin; nobody has a value. Windows proposes a solid glass-fibre strip in the hole's side edges, or screws into the window's frame. Until then the rollers stay in above 10 m/s, about 60 N a screw. The framed screens sit on the window leaves and need no plate |
| Steps at both doors: landings, hooks, folding flights | Trailer, Shell | hung on the frame (DEC-062, DEC-073, door-steps.md); the rail stands on the landing. Joints on paper, tests to come |
| Tail lamps, marker lamps, dish, sensors | Trailer, Network | lamp place clashes with the gas pipes |
| Two roof anchor plates 600 x 160 x 8, ten M8 each, 22.2 kN | Shell | 900 and 3,500 mm behind the pin; solved in deck-shell.md |
| Roof panels on glass-fibre strips | Air | glued on the outside, no plate (roof-panel-mounts.md) |

## Holes that are known to be missing here

- Steel sleeves for the six holes of the battery leads and signals. Electrical and shell agree on places and 32 mm; fire still has to (ICD-14).
- A hole or notch where the rear tank's drain at x 3,800, y 400 meets long floor plate 2 (Garden, Plumbing, Shell).
- Garden floor by the newest shell sum: plates 1 and 2 of 6 mm, a third of 4 mm under the dosing machine's rear, foam strip over the rail (shell-rear-units.md). The third plate is drawn in house draft 12 and still missing in the sums here.

## Small things, a nut without a plate

- Clear film frames that close the garden to the ceiling, about 3 kg together; stair rail, padded edge, shelf and lamps at the bed.
- Exit lights 12, sirens 3, smoke, gas, carbon monoxide, heat and leak sensors, thermometers.
- Lamps at bed and door, buttons, breaker labels, sockets, cable and pipe clips.
- Bed fan (about 2 kg, Air: screw nuts in the fixed strip over the bed doorway), doorway fan, shower fan, garden air fans, dampers, grilles.
- Blinds, curtains, fire board behind the hob (12 kg on many screws), window blinds.

## How it was counted, and what is not in it

- A stiff body on equal springs, SAF-08 as settled on 2026-12-25: 3 g bump, 0.8 g forward, 0.5 g rearward, 0.5 g sideways, each by itself and always with gravity (so 4 g down, 2 g up), then all together at 60%; times 1.5, each point open in turn. **The rule is passed on by the coordinator; the requirements file does not have it yet.** Loads taken from Garden's shelf page still add all three in full, the careful side. Real things bend and rest on the floor or wall, which mostly helps. **Things without a place are counted as an even share: a lower bound.** Loads taken from owners' pages follow their rules.
- The weight list has no line of its own for the plates; a cupboard's plate takes two nuts 50 mm apart; small screw nuts, glue and the panels' foam that falls away are not counted.
- **Not in it:** windows and doors (own frames), glue and bolts between house and frame (ICD-09), tanks and battery under the floor (on the frame), wall cupboards that plan 3 no longer has, Wall heater (no electric heaters), mushroom boxes (first build), dryer, refrigerant troughs, side wall 2, the outdoor unit and boxes hung on the neck.
- Every plate is aluminium in a glass-fibre wall. **Whether one that joins hand and frame counts as live metal is for electrical** (the ladder plates do).
