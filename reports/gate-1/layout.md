# Floor plan

> 2026-12-24, after this report: the weight study (DEC-016) changed the masses to 4,280 kg, the axle place to 5.62 m and the planned tongue load to 1,060 lb, and moved the battery box and axle mount 50 mm forward. Weights, axle places and sway figures below are the ones before that. See `weight-savings.md`.

**Question:** do the garden, the full-size dosing machine, the tanks and two people fit in 13.8 m², with two ways out and a house that tows well?
**Answer:** it fits, on paper. Plan B passes every space check, keeps the 6 m² garden and has walkways about 0.72 m wide. In simulation it settles at 88 km/h in every loading the departure check would let through. At 105 km/h it passes only as planned; 10% of the cargo at the rear wall already puts it a hair over the limit. **The weight is the bad news: with items nobody had counted, the likely margin is about 2% instead of 9.4%.** The battery now sits beside the way out instead of all across it, and a fire engineer must still judge both ways out. CALCULATED and SIMULATED from ASSUMED places and masses.

![The three plans](../../layout/plans.png)

## Plan B, from the truck end to the rear

| Zone | What is there |
| --- | --- |
| Front, 0.94 m | Bathroom: shower with 0.8 x 0.8 m clear, toilet, small basin with the 25 L tank for caught water below |
| Entrance | Door on the curb side, 0.70 m clear. Opposite: cleaning cupboard with the mushroom chamber, and a desk with a window. Drying and fresh-air machines hang from the ceiling, 2.11 m headroom |
| Middle, sun side | One closed glass garden, 3.0 m long with sliding fronts: root trays at 0.5 m, vines above them behind the glass and under the skylight, stacked shelves beside them. Drinking water (200 L), garden water (155 L) and the water treatment under the trays |
| Middle, far side | Kitchen with the water heater inside, power bay opened only from outside, dosing machine between two full walls, fridge and pantry |
| Rear, 1.4 m | Two benches and a table by day, a 1.4 x 2.1 m bed at night, window across the rear |
| Under the floor | Battery ahead of the axles on the sun side, beside the walkway; greywater over them, waste tank behind them |
| On the tongue | Outdoor unit of the mini-split |

The garden takes 17.3% of the floor; the brief allows about 20%.

## Results

| Check | Asked | Plan B | Label |
| --- | --- | --- | --- |
| Blocks that overlap or leave the room, 3D model | 0 | 0 of 32 blocks, wheel covers included | CALCULATED |
| Narrowest way: door to lounge, bed to door / bed to bathroom | 600 mm (ASSUMED) | 720 / 660 mm | CALCULATED |
| Growing area, sun wall / trays / shelves / microgreens | 2.0 / 1.5 / 2.0 / 0.5 m² | 2.09 / 1.50 / 2.0 / 0.5 | CALCULATED |
| Glass, sun side / other / skylight | 4.5 / 2.5 / 2.0 m² | 4.49 / 2.50 / 2.00 | CALCULATED |
| Room in front of the dosing machine | 700 mm (ASSUMED) | 726 mm | CALCULATED |
| Dosing machine fits through the aisle and door, seen from above | yes | yes. It still needs a ramp or lift: it stands 110 mm above the floor and the floor is 837 mm above the ground | CALCULATED |
| Eight ground panels on edge in the aisle for the road | 360 mm plus 100 | 726 mm | CALCULATED, thickness ASSUMED |
| Two ways out (SYS-011) | door, and an opening reachable from the bed | window 1,150 x 1,230 mm, 0.4 m above the mattress, 5.1 m from the door. **1.84 m down to the ground** | CALCULATED |
| Daylight: hours with 300 lux on 75% of the open floor (SYS-015) | 50% | 92 to 95%, 86 to 93% without the skylight | SIMULATED |
| Battery packs with walls, insulation and plugs in their box | 6 | 6, in a box of 1,660 x 530 x 380 mm | CALCULATED, pack size SOURCED |
| Axle tubes clear of the boxes, axles moved 100 mm forward to 200 mm back, 100 mm of travel | clear | clear by at least 10 mm | CALCULATED, tube places ASSUMED |
| Lowest box above the road | 300 mm (ASSUMED) | 317 mm | CALCULATED |
| Ready to tow | 4,536 kg, 10% margin | 4,110 kg, 9.4%, **28 kg short of the margin** | CALCULATED |

## Weight that was not counted

The 4,110 kg is the budget. These items are in no budget line. All are ASSUMED, kg; `layout/uncounted.csv`.

| Item | Low | Likely | High | Why |
| --- | --- | --- | --- | --- |
| Wet root media left in the trays | 15 | 85 | 150 | 1.5 m2, 100 to 150 mm deep, 150 to 225 L at 0.5 to 0.7 kg/L drained; low end is a mist or net-pot system |
| Living plants | 8 | 15 | 25 | 6 m2 at 1.5 to 4 kg/m2 |
| Water left in channels and pipes | 3 | 8 | 15 | film and pipe fill after draining |
| Garden front and end panes with sliders | 15 | 30 | 75 | about 6.5 m2; plastic sheet to 4 mm glass |
| Fire barrier over the battery and around the power bay | 10 | 25 | 50 | about 5 m2 of board or blanket with facing |
| Battery box heating and stone guard | 5 | 12 | 20 | heater mats, insulation, thicker bottom plate |
| Heated covers for the two tanks under the floor | 5 | 12 | 20 | insulation, heater, lower shell |
| Dosing machine base and road mounts | 10 | 20 | 35 | no mounts exist, ICD-01 |
| Side walls of the dosing machine bay | 5 | 12 | 20 | 2.6 m2 with vent and lock |
| Dosing machine parts chosen in December | 2 | 5 | 8 | filter fan, closed top tubes, ramp, ICD-01 |
| Ground panel anchors and road straps | 8 | 15 | 30 | eight panels, DEC-006 |
| House tie-downs | 10 | 20 | 35 | four straps and ground anchors, roof plan safety finding |
| Outside storage for the ground panels | 3 | 8 | 15 | rack or cover for use when parked |
| Larger waste tank | 1 | 3 | 5 | 60 to 80 L |
| Tank and pump for caught water | 2 | 4 | 6 | 25 L, DEC-007 |
| Vacuum or pumped toilet | 3 | 8 | 15 | over a simple toilet |
| Ladder at the bed window | 2 | 4 | 6 | 1.84 m drop |
| Wet media in the shelves and at the vines | 3 | 10 | 25 | 2.5 m2 of thin mats and vine pots |
| Wheel covers and their frames | 8 | 12 | 20 | about 2 m2 of tough sheet, two sides, each 2.02 m long |
| Outside doors for battery and inverter bay | 4 | 8 | 15 | frames, seals, locks and vents |
| Drip barrier and pipe insulation under the floor | 2 | 6 | 10 | pan under the garden tank, insulated pipes |
| **Sum** | **124** | **322** | **600** | |

| | Ready to tow | Margin | Gap to the 10% rule |
| --- | --- | --- | --- |
| Budget only | 4,110 kg | 9.4% | 28 kg |
| All items at the low end | 4,234 kg | 6.7% | 152 kg |
| **Most likely** | **4,432 kg (9,771 lb)** | **2.3%** | **350 kg** |
| Average expected, because surprises are mostly upward | 4,459 kg | 1.7% | 376 kg |
| All items at the high end | 4,710 kg | **over the 10,000 lb cap** | 628 kg |

If the items vary on their own, the sum is good to about ±80 kg. Nine budget lines are first guesses too, and that is not in this range. The largest of them is the 382 kg for frame, tongue, coupler and jacks: the reviewer thinks it looks light, and it is still to be sized. **The chassis should be drawn for the full 4,536 kg.**

## Safety points that are open

1. **Fire and escape.** The battery is beside the way from bed to door, no longer all across it: 660 mm of floor stays clear, but 0.31 m² of its box is under floor people stand on, by the desk and the entrance. The inverter bay is 3.0 m from the bed window instead of 1.4 m. So a fire in the middle leaves the window for the bed. It leaves the door for the bathroom only if the fire is not at the front of the kitchen or of the battery, both of which reach the entrance (DEC-014). The cooktop belongs at the far end of the kitchen. Still needed: a fire barrier around the battery and the bay, vents that open away from both exits, and a ladder at the window. The bathroom has only one way out; a hatch in the front wall, about 0.65 m wide between shower and toilet, is worth a study, though the outdoor cooling unit stands in front of it. A fire engineer must judge this.
2. **Battery under the floor.** It must not be charged below freezing, so it needs heating. The garden tank stands above it, so it needs a drip barrier. It also needs outside access: a rail stands at its side and only 317 mm is free below it, for packs of 45 kg.
3. **Acid beside a home.** The dosing machine has full walls on both sides. The inverter bay stands between it and the food counter, and the closed fridge on its other side. The bay needs a lock, a vent and a chemical-safety review. No bleach at the kitchen sink.
4. **Ground panels.** The 130 kg stack travels strapped in the aisle. When parked in high wind it has no place that keeps the aisle open. Outside storage must be designed.
5. **Drinking water** sits 40 mm from the nutrient tank in a warm garden: separate walls, insulation and an air gap.

## Towing

Axle centre 5.68 m behind the ball. Same models, truck and 5% limit as the towing study, now with a gust and a passing truck too. The table gives the worst of the three.

| Loading | Tongue load | Swing left, 105 km/h | 88 km/h |
| --- | --- | --- | --- |
| As planned | 1,069 lb, 11.8% | 3.8% | 0.8% |
| 10% of cargo at the rear wall | 1,046 lb, 11.5% | **5.04%, just fails** | 1.0% |
| 10% of cargo at the front wall | **1,108 lb, 8 over the 1,100 lb limit** | 3.0% | 0.7% |
| Waste tank full | 1,032 lb, 11.2% | **6.5%, fails** | 1.2% |
| Dosing machine left full | 1,063 lb, 11.6% | 4.1% | 0.9% |
| No cargo, no water | 1,078 lb, 13.1% | 2.0% | 0.5% |
| Axles 100 mm too far forward | 936 lb, 10.3% | **13.7%, fails** | 2.6% |
| 70% of cargo at the rear, tongue just at 10% | 906 lb, 10.0% | **27.7%, fails** | 4.7% |
| All cargo at the rear wall | 836 lb, 9.2% | **85%, fails** | **8.1%, fails** |

At the real weight the 1,100 lb limit leaves less room. With the axles set for 1,090 lb:

| Weight, axle place | Planned | 10% cargo rear | 10% cargo front | Waste tank full |
| --- | --- | --- | --- | --- |
| Likely 4,432 kg, 5.65 m: swing at 105 km/h | 4.0% | **5.8%, fails** | 3.2% | **6.7%, fails** |
| tongue load | 1,090 lb, 11.2% | 1,067 lb, 10.9% | **1,129 lb, over** | 1,052 lb, 10.6% |
| Full 4,536 kg, 5.63 m: swing at 105 km/h | 4.9% | **6.2%, fails** | 3.5% | **7.2%, fails** |
| tongue load | 1,090 lb, 10.9% | 1,066 lb, 10.7% | **1,129 lb, over** | 1,051 lb, 10.3% |

At 88 km/h all of these stay at or under 1.4%. At 4,536 kg, 11% of the weight is exactly 1,100 lb, so the brief's 11 to 12% band has no room left there. The brief's wish to be steady at 105 km/h with 10% of the load in the wrong place is **unmet**.

With the uncertain truck, tyre and wind values varied, 70% of combinations pass the turn at 105 km/h as planned, 63% with 10% of the cargo at the rear. At 88 km/h it is 98% and 96%. So the 88 km/h design speed stays. **The departure check must block towing below 10% tongue load and above 1,100 lb.** The combined study's 2.5% used rough places; the real ones give 3.8%.

Side to side, the boxes put the balance point 7 mm toward the curb on the road.

## What the plan costs

- **A little sun for the crops.** Garden glass, furniture and deep window openings leave the vines 6.5 instead of 7.9 mol/m²/day and the trays 3.7 instead of 4.4, year average with shades in use. Lamps need about 0.4 kWh/day more. The crop plan has been rerun with this; the best month still gives about 660 g/day.
- **The bed is made up every evening.** The brief's 60 seconds with one hand is still to be shown.
- **Pumped waste.** The waste tank sits behind the axles to keep the hitch load down, about 4 m from the toilet. It needs a vacuum toilet or a pump.
- **Reach.** The trays are 0.8 m deep and the vines hang above them. A small person may need the trays to slide.

## Method

`layout/layouts.yaml` holds every block of the three plans with its place, liters and share of the mass budget. `layout/check_layout.py` tests fit, walkways (widest round body that can pass, 10 mm grid), free space in front, tanks, glass, garden area, escape, wheels and the way out for the dosing machine. `layout/model.py` rebuilds plan B in 3D with build123d, writes `cad/envelopes/layout.step`, reads it back and looks for clashes. `sim/towing/layout_sway.py` and `sim/daylight/layout_daylight.py` reuse the earlier models with these places.

## Checks

- Masses add up to the shared budget line by line, or the script stops.
- Seventeen tests; fifteen break the plan on purpose and must be caught.
- Daylight: with all windows closed the model reads zero light. Three times more rays change the average by 0.1% and any one spot by up to 2.2%. Direct light by hand sum, nothing in the way: 0.037, 0.044 and 0.063 for skylight, far and rear windows, and sun side, against 0.033, 0.044 and 0.039 traced. The sun side is lower because the plants stand in front of it.
- STEP file: 32 blocks written, 32 read back, same volume.
- **A separate reviewer** made 12 findings on the first draft and rebuilt its masses and tongue load. The largest changed the plan: the inverter left its place under the bed, the waste tank moved back because filling it overloaded the hitch (1,143 lb), the acid machine got walls, the battery box became narrower, and the garden got room for its front. 
- **A second separate review** of the corrected plan made 12 findings. It confirmed masses, balance and axle place with its own sums. The box under the floor was too small for six packs with insulation and plugs, and it stood where the axle tube goes when the axles move forward. Both are fixed: a larger box, more air over the axles, 100 mm of forward travel instead of 200. Wheel covers, water heater, treatment and catch tank now have blocks. Two more battery places were compared (DEC-014). The weight list grew by 76 kg, mostly wet root media. The reviewer then checked the fixes and found the wheel covers too short for the promised axle range; they now cover all of it. That last change was tested, review still due.
- A fault found on the way: `sim/towing/dosing_machine.py` could not run on the live numbers, because the check that guards the baseline study stopped it. Fixed.

## What this does not cover

No part is designed; these are blocks that reserve space. Frame rails, axle tubes, axle travel and brackets are ASSUMED (`under_floor` in `layout/layouts.yaml`). Kitchen, fridge cupboard and both side walls are cut around the wheel covers, 230 mm deep and 100 mm high, long enough for every axle place. Still to be checked: body sizes beyond walkways, noise at the pillow, summer heat with the garden under the skylight (SYS-016), pipes and ducts, frost protection of the tanks under the floor, chassis cross-members and springs against the boxes under the floor, wall strength with 4.5 m² of glass in one side wall, and road shock on the dosing machine (ICD-01). Escape sizes come from judgment, because NFPA 1192 is UNREAD. The plan has not been called safe by anyone qualified.

## What the chassis must respect

The chassis is now sized and drawn: `reports/gate-1/chassis.md`. Its numbers replace the frame, axle and tongue figures in this report.

- Draw it for 4,536 kg. Tongue load 1,090 lb at most as planned, never over 1,100 lb or under 10%.
- Axle centre 5.68 m behind the ball for the budget weight, 5.65 m likely, 5.63 m at the cap. The mount moves 100 mm forward and 200 mm back.
- Rails at least 1.5 m apart inside, with 25 mm free to every box. Between rail and tyre space there are only 93 mm for rail and spring.
- Battery box x 1,320 to 2,980 and y 350 to 880 in layout coordinates, bottom 317 mm above the road, 316 kg. Greywater tank over the axles with its bottom 547 mm above the road, waste tank behind them.
- Axle tubes no higher than 500 mm above the road at full travel, and no more than 150 mm ahead of the wheel centre.
- The floor and the foot of both side walls are open over 1.98 m for the wheels, enough for the whole axle range. The covers need spray and tyre-debris protection under the inverter bay and the dosing machine.
- **No full-width cross-member fits at floor level** over x 1,320 to 2,980, 3,270 to 4,170 and 4,640 to 5,240, because the boxes start 3 mm under the floor. Either the floor spans 1.5 m there or the boxes drop, and the battery box has only 17 mm to spare above the 300 mm road limit.
- The battery box cannot grow to the rear by more than about 10 mm before it meets the axle tube range.
- Weigh the frame on paper first. Every kilogram over 382 comes out of a margin that is already too small.

**Next:** chassis engineer draws the frame; climate engineer reruns heat and moisture with this garden; then about 350 kg must be saved or dropped.
