# ICD-11: towing and water tanks

**Brought up to main c2ab1f71 on 2026-12-28.** Sources: `reports/gate-2/sway-88.md` (it wins on moving water), `params/th01.yaml` revision 29, requirements SAF-05, 35, 46, 48, 50, DEC-012, 036, 055, 066, `reports/gate-3/plumbing-open-points.md`. Older hand sums: `sim/interfaces/more_sheets.py`.

**The rule in one line: the house drives with 25 L in the garden's tanks and every other tank drained** (27 kg counted, 2 of them left in the drinking tank).

## 1. Weight and balance

Axles 5,610 mm behind the hitch pin. Hitch **1,200 kg at the full 5,670 kg, 21.2%, 1,176 at the likely weight** (CALCULATED); the scale must show 1,070 to 1,225 kg and 18.8% or more. A tank ahead of the axles adds to the hitch, one behind takes away. The likely sum of the house is 5,554 kg, 116 under the limit; the middle of the estimate is 5,640, **30 under.**

| Tank | Holds | On the road |
| --- | --- | --- |
| Drinking water, x 2,440 on, over the battery | 165 L | Empty, about 2 L stay |
| Garden: leaves 38.9, sun wall 40, roots 30.5 at their full marks | 109 L | 25 L in all |
| Front dirty tank, behind the front wall | 120 L | Empty |
| Rear dirty tank, x 3,775 to 4,435 | 63 L | Empty |
| Garden's feed tank, rear corner | 25 L | Empty |

**Why empty** (older hand sum of 2026-12-25, tanks and axles of that day, kept as the reason for the rule): with everything full the house was **561 kg heavier** than planned, and a full waste tank alone put 20.4% on the hitch. Today's tanks are smaller; the answer is the same, because the house has no weight to spare.

- **Order for emptying:** garden to 25 L by its own way outdoors, then both dirty tanks, then the drinking tank by its hand drain.
- **No drive to a dump with a full dirty tank** (SAF-05): it is emptied where the house stands.
- **By hand all water is out in about 38 minutes; the drinking water in 11.9 to 14.5, 10 asked** (SAF-22 unmet, M-52).

## 2. Moving water

DEC-012: no free water surface wider than **0.6 m** across the house. The house swings at about 0.5 times a second; water that swings at the same rate feeds the sway. On the old trailer, half-full tanks 1.2 m wide raised the swing from 15 to 48% at 105 km/h (SIMULATED).

| Water aboard (sway study, SIMULATED, 5% allowed) | Swing left |
| --- | --- |
| Garden tanks at 25 L, roots wet | 2.6% |
| Drinking tank without walls, a quarter full | **6.4%** |
| 30 L in the drinking tank | **5.9%** |
| Rear dirty tank with two walls, a quarter full | **8.1%** |
| Rear dirty tank, blocked hole, believed empty, 18 L | **8.6%** |
| **Four walls in each dirty tank, as drawn now** (`water/plumbing/plumbing.yaml`), 5 to 40 L | 3.3% at most |

So little water is worse than much. The older hand sum found the reason: road fills swing at the house's own rate, 0.44 a second in the drinking tank and 0.50 a second in the garden, against about 0.5 for the house.

**How empty is empty? Settled, N-55:** the sway study asks for at most 4 L in the drinking tank, 3 in the front and 2 in the rear dirty tank, and withdrew 8, 5 and 3. SAF-05 and SAF-48 say the same; the program's READY still takes 8 L of drinking water and 3 in the dirty tanks. **Until it follows, check the smaller figures by hand.**

**Each tank gets** a lengthwise wall wherever a free surface over 0.6 m can occur, with holes low and high so that it still drains and vents; fixings for its **full** weight at 3 g, 0.8 g and 0.5 g, although it rides empty; a sealed cover and a vent that does not spill at 0.5 g.

## 3. Fluid

| Item | Value | Owner |
| --- | --- | --- |
| On the road | Main valve shut, water pumps off, pipes and heater empty | Water |
| Exception | The garden's pumps run in short pulses on 24 V, half B (M-19, ICD-02 "A move"), without starting a siphon out of the loops | Garden |
| Hot parts | The heater's 16 L of up to 65 °C drain through a floor hole at x 65, y 1,690; the heater stays empty until that hole is drawn and agreed | Water, trailer |
| Tank breaks | 0.66 L/s at first through a 25 mm hole (CALCULATED). A tray round the drinking tank holds or drains all of it, ahead of the battery | Water, SAF-35: room for the tray and a trial with water are still to come |
| Neighbour | The battery hangs under the floor from x 2,584 to 3,732 ([ICD-14](ICD-14-floor-battery.md)). No drain or hole from x 2,540 to 3,760; the rear dirty tank begins behind it at 3,775, and the gas pipes pass under that tank | Water, pack and trailer, **N-09** |
| Frost | Tanks ride empty; what stays in drains and traps may freeze | Water |

## 4. Data

| Signal | From | Used for |
| --- | --- | --- |
| Level of each tank | Probe in each part, and a separate float at road level | READY lamp by SAF-50; the limits differ, **N-55** |
| Weight and hitch load | Load cells and scale ticket | READY lamp: 1,070 to 1,225 kg and 18.8% or more shown on the hitch, 12,250 lb shown at most (SAF-05). The program reads the same figures from the shared file: N-16 and M-47 are settled |
| Wind | Meter at the house and forecast | READY lamp: 10 m/s at most, 30 calm minutes watched (SAF-50) |
| Dump valves shut and capped | Contact | Departure list |
| **Each battery gas pipe down and caught** | Two contacts on each pipe, "down and caught" and "up and locked", shown in the cab and at the bed; broken wire or lost link counts as neither | Departure list, **and a person looks at both.** Raised 4,972 mm above the road, folded about 3,472, height limit used 4,110 (CALCULATED, rules study). READY dark until both are down |

A float must read right on a slope of 3%.

## When one side fails

| Fault | Water does | Towing does |
| --- | --- | --- |
| Level probe wrong | Float disagrees, READY stays dark | Do not drive; read the sight glass |
| Battery gas pipe up, or its signal lost | Nothing | Do not start: it would break off and hit bridges and branches. Shown on the road: stop at the next safe place and look |
| Dump valve leaks on the road | Waste on the road | Hitch gets lighter by at most 2.5 kg |
| Inner wall breaks | Nobody notices | Sway grows only if that tank is part full |
| Drinking tank breaks loose | About 2 L, pipe torn, main valve shut | The empty tank moves; fixings are for the full 165 kg |
| Tank left part full | READY dark | Do not start. Found out on the road: stop at the next safe place and empty it. **No speed has been shown to be stable with a part-full tank** |
| Sway starts on the road | Nothing | Card 10: grip the wheel, small slow movements, foot off the pedal, on a straight road pull the trailer brake lever firmly until the swing stops. Afterwards check tanks and weight. N-15 is settled |
