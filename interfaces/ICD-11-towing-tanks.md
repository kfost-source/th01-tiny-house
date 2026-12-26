# ICD-11: towing and water tanks

Sources: DEC-012, DEC-016, DEC-023, `reports/gate-1/tongue-load-and-sway.md`, `water-system.md`, requirements SAF-05, SAF-35, SAF-46, hand sums in `sim/interfaces/more_sheets.py`. PROVISIONAL: tank places of `gate2/interior-short`, axles 5.67 m behind the pin and hitch loads from the trailer study's rerun (not in the repository yet), `gate1/controls`.

**The rule in one line: the house drives with 55 kg of water, in two tanks, and nothing else.** As drawn, two of the five tanks are twice as wide as the sway rule allows, so they may only ride empty.

## 1. Weight and balance

Hitch 1,125 kg planned, 1,256 worst, never above 1,420 (PROVISIONAL). A tank ahead of the axles adds to the hitch, one behind takes away.

| Tank | Holds | On the road | Full tank changes the hitch by |
| --- | --- | --- | --- |
| Drinking water | 200 L | 30 L | +18 kg |
| Garden, two parts | 156 L | 25 L | +40 kg |
| Waste, right behind the front wall | 120 L | 5 L or less | **+59 kg** |
| Greywater, over the axles | 120 L | 0 | -2 kg |
| Caught water | 25 L | 0 | +12 kg |

CALCULATED. With everything full the house is **561 kg heavier** than planned and the hitch at about 1,240 kg. The hitch survives that; **the 5,670 kg limit does not**, since the house has no spare weight today. So the tanks, not the hitch, decide.

- **Order for emptying:** waste first, then grey, garden to 25 L, drinking water to 30 L.
- **No drive to a dump with a full waste tank, as drawn.** It adds 115 kg to a house with no spare weight, puts about 20.4% on the hitch (20.2% shown is the limit) and swings at 0.51 a second, the house's own rate. SAF-05's exception for this trip looks at weight and hitch, not at moving water (**N-15**). Pump it out where the house stands.
- Who owns the travel water: water system, 30 L; garden, 25 L. Other studies say 20 and 15 (**N-14**).

## 2. Moving water

DEC-012: no free water surface wider than **0.6 m** across the house. The house swings at about 0.5 times a second; water that swings at the same rate feeds the sway. On the old trailer, half-full tanks 1.2 m wide raised the swing from 15 to 48% at 105 km/h (SIMULATED).

| Tank | Widest free surface | Wave, road fill | Wave, half full | Meets 0.6 m? |
| --- | --- | --- | --- | --- |
| Drinking water | 0.70 m | **0.44 a second** | 0.76 | No, unless its wall runs lengthwise (3 kg counted, still to be drawn) |
| Garden | 0.79 m | **0.50 a second** | 0.81 | No |
| Greywater | 1.30 m | empty | 0.27 | **No** |
| Waste | 1.20 m | 0.11 | 0.37, full 0.51 | **No** |
| Caught water | 0.49 m | empty | 0.93 | Yes |

CALCULATED for a plain box. The planned 55 L are small: about 44 kg swing against more than 5,000, and 100 kg in cells up to 0.8 m added almost nothing in the older model. **But both road fills swing at the house's own rate,** so this must be run again on the final trailer. A greywater or waste tank that is forgotten half full is the real danger. **N-15**

**Each tank gets** a lengthwise wall wherever a free surface over 0.6 m can occur, with holes low and high so that it still drains and vents; fixings for its **full** weight at 3 g, 0.8 g and 0.5 g, although it rides empty; a sealed cover and a vent that does not spill at 0.5 g.

## 3. Fluid

| Item | Value | Owner |
| --- | --- | --- |
| On the road | Main valve shut, pumps off, pipes and heater empty | Water |
| Exception | One small garden pump runs on 24 V, half B (M-19). It must not start a siphon out of the loops | Garden |
| Drain time | Waste and grey through a stub 300 mm above the road. **All tanks took 27 minutes in the water study; SAF-22 asks 10** | Water, M-52 |
| Tank breaks | 200 L through a 25 mm hole: 0.66 L/s at first (CALCULATED). The pan's drain must take that and end outdoors, not toward the battery | Water, SAF-35 |
| Neighbour | The battery trays under the floor lie by the wheels ([ICD-14](ICD-14-floor-battery.md)); which tank has to move is still to be settled. No joint or drain above them | Water, pack and trailer, **N-09** |
| Frost | Under-floor tanks ride empty; 30 L inside may freeze on a long stop | Water |

## 4. Data

| Signal | From | Used for |
| --- | --- | --- |
| Level of each tank | Probe, and a separate float at road level | READY lamp: every tank at or below its travel level |
| Weight and hitch load | Load cells and scale ticket | READY lamp: 18.7 to 20.2% shown on the hitch, 12,250 lb shown at most (SAF-05). Shared numbers and control code have 18 to 21% and 1,191 kg: M-47, **N-16** |
| Dump valves shut and capped | Contact | Departure list |
| **Each battery gas pipe down and caught** | Two contacts on each pipe, "down and caught" and "up and locked", shown in the cab and at the bed; broken wire or lost link counts as neither | Departure list, **and a person looks at both.** Raised 4,972 mm above the road, folded about 3,472, height limit used 4,110 (CALCULATED, rules study). READY dark until both are down |

A float must read right on a slope of 3%. The controls' test accepts **70 L of water instead of 55** as inside its error: **N-14**.

## When one side fails

| Fault | Water does | Towing does |
| --- | --- | --- |
| Level probe wrong | Float disagrees, READY stays dark | Do not drive; read the sight glass |
| Battery gas pipe up, or its signal lost | Nothing | Do not start: it would break off and hit bridges and branches. Shown on the road: stop at the next safe place and look |
| Dump valve leaks on the road | Waste on the road | Hitch gets lighter by at most 2.5 kg |
| Lengthwise wall breaks | Nobody notices | Sway grows only if that tank is part full |
| Drinking tank breaks loose | 30 L, full pipe torn, main valve shut | 30 kg and the tank move; fixings are for the full 200 kg |
| Tank left part full | READY dark | Do not start. Found out on the road: stop at the next safe place and empty it. **No speed has been shown to be stable with a part-full tank** |
| Sway starts on the road | Nothing | **No agreed instruction for the driver exists** (locked house wheels make it swing further, sway study). Afterwards check tanks and weight. **N-15** |
