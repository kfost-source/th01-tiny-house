# Does the house power itself? Six roof panels against what two people use

2026-12-25. SIMULATED hour by hour over three weather years, six battery packs in two halves. Runs: `python electronics/power/no_garden.py` and `python electronics/power/roof_only.py`. A separate reviewer rebuilt the six-panel and eight-extra-panel cases for Denver and Seattle, and the no-garden year for all five cities, with a loop of their own and got the same. The wall and swing-out runs and the daily list were not reviewed.

> **Too low, being corrected (2026-12-25).** The line automation is an old lump value. The load list in `electronics/power/system.yaml` adds water valves held open, contactor coils, standby, inverter idle and sensors: by a first hand sum about 2.7 kWh a day more in every city. Then six roof panels do not reach the yearly average in any of the five cities, and every outside-power figure below is too low. Use the lines and the script, not the totals.

**Answer: no. Six roof panels do not carry two people all year in any of the five cities, not even without a garden.** On the yearly average they just cover the use in Denver and Phoenix. Summer works, winter does not: Denver is short from October to March, Seattle from September to March.

## What the house uses in a day without a garden

Yearly average, no lamps, no plants, no garden pumps. Heating, cooling, drying and frost are SIMULATED; the other lines are ASSUMED base values of the winter mode.

| kWh a day | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Hot water | 1.7 | 1.7 | 1.7 | 1.7 | 1.7 |
| Cooling | 1.2 | 0.9 | 0.4 | 4.1 | 1.7 |
| Automation | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 |
| Cooking | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 |
| Heating | 1.3 | 2.4 | 0.7 | 0.0 | 0.4 |
| Losses in inverters and chargers | 0.8 | 0.9 | 0.7 | 0.9 | 0.8 |
| Fans | 0.7 | 0.8 | 0.7 | 1.0 | 0.9 |
| Room devices | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 |
| Refrigerator | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 |
| Drying the air | 0.0 | 0.5 | 0.6 | 0.0 | 1.0 |
| Frost warmers | 0.1 | 0.3 | 0.0 | 0.0 | 0.0 |
| **Total** | 9.7 | 11.2 | 8.7 | 11.6 | 10.3 |
| **Six roof panels bring** | 9.9 | 7.7 | 7.3 | 11.8 | 9.1 |

**Hot water is counted at 1.7.** The water study's newest figure is 1.6 with a foam jacket round the heater, 2.0 without, 1.0 in the saver mode.

**The two inverters use 11 W each just by being on** (maker's data sheet, SOURCED): 0.5 kWh a day, more than half of the losses line. One could sleep at night and when no 120 V machine of its half is needed.

**Automation is probably counted too low.** The load list has server and Starlink at 45 W and the small controllers at 22 W: 1.6 kWh if nothing sleeps. A router of 4 to 12 W is not in it.

## Power still needed from outside

Counted at the battery; at the plug 5 to 10% more (ASSUMED). The roof is split evenly between the two halves.

**No garden at all**

| kWh a year, days a year | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| **Six on the roof** | 767, 170 | 1,649, 230 | 1,071, 214 | 528, 243 | 723, 235 |
| Plus 1.5 kW upright on the sun wall | 374, 94 | 1,114, 144 | 648, 154 | 60, 52 | 153, 65 |
| Plus four swing-out, in for wind only | 457, 109 | 1,270, 158 | 716, 152 | 3, 3 | 173, 77 |
| Plus four swing-out, in on workdays too | 643, 135 | 1,483, 189 | 939, 185 | 188, 106 | 399, 137 |
| Plus eight loose, tilted, every day | 132, 29 | 760, 98 | 326, 97 | 0, 0 | 14, 5 |

**A garden that takes what the sun leaves over** (lamps shrink or stop when the battery is low)

| kWh a year, days a year | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| **Six on the roof** | 848, 197 | 1,918, 285 | 1,358, 248 | 755, 266 | 1,174, 306 |
| Plus 1.5 kW upright on the sun wall | 397, 117 | 1,250, 181 | 853, 187 | 194, 91 | 460, 174 |
| Plus four swing-out, in for wind only | 475, 123 | 1,394, 187 | 914, 179 | 34, 21 | 393, 145 |
| Plus four swing-out, in on workdays too | 701, 155 | 1,694, 239 | 1,190, 218 | 391, 162 | 804, 230 |
| Plus eight loose, tilted, every day | 215, 60 | 924, 153 | 554, 167 | 98, 35 | 299, 93 |

**The full garden plan, no lamp ever cut**

| kWh a year, days a year | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| **Six on the roof** | 5,410, 365 | 7,900, 365 | 7,463, 365 | 6,017, 365 | 7,697, 365 |
| Plus 1.5 kW upright on the sun wall | 3,831, 365 | 6,606, 365 | 6,327, 365 | 4,376, 365 | 6,362, 365 |
| Plus four swing-out, in for wind only | 3,385, 341 | 6,626, 365 | 5,952, 365 | 3,332, 352 | 5,860, 365 |
| Plus four swing-out, in on workdays too | 4,689, 359 | 7,451, 365 | 6,913, 365 | 5,105, 363 | 7,058, 365 |
| Plus eight loose, tilted, every day | 1,120, 140 | 4,076, 319 | 4,200, 339 | 945, 162 | 3,475, 307 |

Electrical counts the full garden with every lamp on all year; the food page stops at 12 kWh a day beyond the sun and gives the garden only 42 to 67% of that lamp light, so it needs less from outside.

- **Loose panels may not be connected with today's wiring** ([why](electrical-safety.md)). They are here only to show what is lost.
- **Swing-out panels:** the wind takes a share by city from the hinged-panel study's first version, spread evenly over all hours. The mounts study has since found them heavier (155 to 177 kg) and worth less, so this row is on the kind side.

## Thin panels on the sun side wall, 1.5 kW

| kWh a day | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Wall in December | 4.6 | 2.3 | 1.7 | 5.7 | 4.4 |
| Wall in January | 4.4 | 3.1 | 2.4 | 5.7 | 4.5 |
| Wall over the year | 4.4 | 3.6 | 3.2 | 4.6 | 3.7 |
| Six roof panels in December | 4.7 | 2.3 | 1.7 | 6.5 | 5.1 |
| Six roof panels in January | 5.3 | 3.3 | 2.4 | 7.0 | 5.6 |

**In December the wall brings about as much as the whole roof with little more than half the panels.** It halves the outside power without a garden in Denver, and more than that in Phoenix and Atlanta. Snow slides off, nothing moves, no wind rule. **Not looked at:** whether 1.5 kW fits between windows and doors, shade from trees and neighbours, a house parked facing another way, heat behind the panels, weight, and **the shock rule: a wall panel is within reach.** A cracked one is the same danger as a bared lead, so it needs a sheet in front or a low voltage, and the 30 mA sensor.

## Where to save first

| | Saves, kWh a day | Costs |
| --- | --- | --- |
| **1. Automation: let the server and Starlink sleep but for 2 to 3 hours,** small controllers at 16 W | about 1.1 against the load list, 0.7 against the table | Phone messages of the house come later; alarms have their own phone unit |
| **2. Room heat from the diesel heater** | up to 2.4 in Minneapolis, 1.3 in Denver, yearly average | Fuel; it may not run while people sleep |
| **3. Hot water:** heating once a day from spare sun, on low-power days | about 0.6 to 1.0 | Warm water only from 13:00 to 17:45 (water study). Heat recovery and a heat pump save too little for their size |
| In Phoenix first: outside screens, a better room unit | part of 4.1 | Not calculated here |

The reviewer's own sum with all room heat from fuel and automation at 0.8 kWh: Denver 273 instead of 767 kWh a year, Seattle 779 instead of 1,071.

**What may sleep, ASSUMED watts:** server and Starlink (45 W), the gateway (1 W), the travel and garden controllers with their sensors (5 W). **Never:** panel, water, climate and power controllers, leak strips, airflow and carbon dioxide sensors, smoke and carbon monoxide wires, watchdogs, all alarms with a battery of their own (list of the controls study).

## Splitting six roof panels between two halves

- **Three in a row on each half: not with the parts chosen.** 183 V in the cold; the earth-fault device ends at 150 V, and the shock grows from 244 to about 370 mA.
- **Single panels side by side: no.** 42 V in normal sun cannot charge a 48 V battery.
- **Proposed: three pairs. One fixed to each half, the third switched to the half that needs it,** with two mechanically locked two-pole contactors, switched without current, about 1.7 kg (ASSUMED). It leaves a dead half at once and never picks one. The runs above count an even split, which this comes close to; the daily-life simulation is trying it.

## Two small circuits for the fire study

**Hob.** At most 1,800 W on 120 V, 15 A, on its 20 A circuit. **A hob over 1,800 W does not fit** the pauses worked out for inverter B. Contactor: two-pole, 25 A, 120 V coil, for example [Eaton C25BNB225A](https://www.rexelusa.com/usr/Brand/Eaton/Eaton-C25BNB225A-25A%2C-2P%2C-Definite-Purpose-Contactor/p/541231), 0.27 kg by a search summary; its heating-load rating was not read. It holds itself in after a press of a "cooking" button, through the rest contacts of the smoke relays. **Smoke, a dead relay or a power cut drops it, and it stays off until somebody presses again.** So it draws its 7 to 10 VA only while cooking. If it welds, the hob's own pan sensor is the second guard.

**Bed door.** A 24 V magnet that lets go without current, for example the [ESDR24](https://www.tlc-direct.co.uk/Technical/DataSheets/ESP_Fireline_21/ESDR24_Datasheet.pdf): 200 N, 50 mA, 0.36 kg by a search summary, so 1.2 W. Its own battery, 25.6 V and 7 Ah lithium iron phosphate: 179 Wh, 115 when aged and not run flat, against 86 for 72 hours, or 108 if the magnet needs 1.5 W. About 1.9 kg (ASSUMED). Charged from both halves through a fuse and a diode each and two frost switches. **The smoke relays' contacts lie in a row in the magnet's own wire:** any alarm, a broken wire, a dead relay or an empty battery shuts the door. A buzzer sounds with a quarter left. No 120 V part and no program lies in that line. Test it with the house power off.

## How wrong this can be

- If sun and use are each off by 10%, the six-panel figures move by 25 to 45% (reviewer). **Round them when passing them on.**
- The house model still has the old bumper-pull body and lamps of 2.8 instead of 3.2 µmol/J. So the "full garden plan" is the older one, not the 620 g/day plan of DEC-021.
- Too kind: no snow, dirt, or shade on the roof, no extra loss at low sun (about 5% a year, 10% in winter).
- Too harsh for the garden: with six panels the model uses the winter plan all year, without vines or root trays. The sun through the glass alone could give these about a fifth of full light (reviewer).
