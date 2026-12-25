# Does the house power itself? Six roof panels against what two people use

2026-12-25. SIMULATED hour by hour over three weather years, six battery packs in two halves. Runs: `python electronics/power/no_garden.py`, then `python electronics/power/roof_only.py`. **Checked:** a separate reviewer rebuilt Denver and Phoenix with a loop of their own and got the same; five smaller findings are worked in, and those last changes still need a second review. The wall and swing-out runs still need a review.

**Answer: no. Six roof panels do not carry two people all year in any of the five cities, not even without a garden and with every saving found so far.** With the savings, summer about works in Denver and Seattle, winter does not. Phoenix is short in high summer, when it cools, and a little in winter.

**An earlier table was about 3 kWh a day too low** (8.7 to 11.6). It used old lump values. Now the table `daily` in `electronics/power/system.yaml` feeds every run here, and a test holds it against the 72-hour saver sum.

## What the house uses in a day without a garden

Yearly average, taken from the battery. No lamps, no plants, no garden pumps. Heating, cooling, drying, frost and coil fans are SIMULATED; the rest is mostly ASSUMED (`daily` says which). Savings: `reports/gate-2/daily-power.md` on branch `gate2/daily-power`, the refrigerator at 0.45 kWh because it is built in.

| kWh a day: today / with savings | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Cooling | 1.48 / 1.32 | 1.15 / 0.98 | 0.53 / 0.44 | 4.77 / 4.43 | 2.25 / 1.91 |
| Hot water | 1.83 / 1.72 | 1.83 / 1.72 | 1.83 / 1.72 | 1.83 / 1.72 | 1.83 / 1.72 |
| Cooking | 1.29 / 0.75 | 1.29 / 0.75 | 1.29 / 0.75 | 1.29 / 0.75 | 1.29 / 0.75 |
| Dish and server | 1.21 / 0.53 | 1.21 / 0.53 | 1.21 / 0.53 | 1.21 / 0.53 | 1.21 / 0.53 |
| Lights and room devices | 0.90 | 0.90 | 0.90 | 0.90 | 0.90 |
| Heating | 1.11 / 1.33 | 2.20 / 2.48 | 0.54 / 0.74 | 0.02 / 0.04 | 0.28 / 0.37 |
| Refrigerator | 0.78 / 0.51 | 0.78 / 0.51 | 0.78 / 0.51 | 0.78 / 0.51 | 0.78 / 0.51 |
| Air exchanger | 0.77 / 0.41 | 0.77 / 0.41 | 0.77 / 0.41 | 0.77 / 0.41 | 0.77 / 0.41 |
| Water valves held open | 0.76 / 0.49 | 0.76 / 0.49 | 0.76 / 0.49 | 0.76 / 0.49 | 0.76 / 0.49 |
| Alarms, sensors and escape lights | 0.69 | 0.69 | 0.69 | 0.69 | 0.69 |
| Small controllers | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 |
| Inverters switched on | 0.53 / 0.33 | 0.53 / 0.33 | 0.53 / 0.33 | 0.53 / 0.33 | 0.53 / 0.33 |
| Contactor coils | 0.38 / 0.29 | 0.38 / 0.29 | 0.38 / 0.29 | 0.38 / 0.29 | 0.38 / 0.29 |
| Drying the air | 0.03 / 0.04 | 0.39 / 0.48 | 0.55 / 0.63 | 0.03 / 0.04 | 0.83 / 1.03 |
| Standby of packs and converters | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 |
| Drinking pump and small fans | 0.28 | 0.28 | 0.28 | 0.28 | 0.28 |
| Coil fans | 0.18 / 0.16 | 0.19 / 0.18 | 0.14 | 0.44 / 0.41 | 0.35 / 0.34 |
| Solar controllers at rest | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 |
| Frost warmers | 0.10 | 0.32 | 0.01 | 0.00 | 0.01 |
| Phone-network router | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |
| **Total** | **13.5 / 11.0** | **14.9 / 12.5** | **12.4 / 10.0** | **15.9 / 13.0** | **14.3 / 11.7** |
| **Six roof panels bring** | **9.9** | **7.7** | **7.3** | **11.8** | **9.1** |

Not in it: the air exchanger's frost heater, about 8 kWh a year in Denver and 78 in Minneapolis. The inverters' 11 W each may already be part of their 93%; then 0.1 to 0.2 is counted twice.

## Power still needed from outside

Counted at the battery; at the plug 5 to 10% more (ASSUMED).

| No garden: kWh a year, days a year | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Today's design | 1,509, 278 | 2,763, 332 | 2,034, 280 | 1,690, 315 | 2,073, 340 |
| **With the savings** | 879, 157 | 1,935, 256 | 1,367, 226 | 823, 244 | 1,141, 273 |
| With the savings, no switched pair | 1,064, 259 | 2,041, 313 | 1,409, 259 | 922, 300 | 1,190, 324 |

| kWh a month from outside, with the savings | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Denver | 266 | 135 | 64 | 10 | 0 | 0 | 0 | 0 | 0 | 28 | 162 | 214 |
| Minneapolis | 472 | 298 | 132 | 39 | 3 | 23 | 28 | 63 | 69 | 130 | 247 | 431 |
| Seattle | 266 | 203 | 131 | 44 | 1 | 0 | 0 | 14 | 61 | 149 | 227 | 271 |
| Phoenix | 86 | 28 | 1 | 0 | 0 | 30 | 137 | 170 | 125 | 85 | 69 | 92 |
| Atlanta | 165 | 109 | 40 | 18 | 51 | 56 | 132 | 118 | 104 | 59 | 117 | 171 |

**With a garden or more panels, today's design.** No garden at all:

| kWh a year, days a year | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| **Six on the roof** | 1,509, 278 | 2,763, 332 | 2,034, 280 | 1,690, 315 | 2,073, 340 |
| Plus 1.5 kW upright on the sun wall | 549, 120 | 1,646, 204 | 1,271, 198 | 502, 136 | 878, 216 |
| Plus four swing-out, in for wind only | 698, 128 | 1,819, 195 | 1,320, 187 | 145, 85 | 635, 151 |
| Plus four swing-out, in on workdays too | 1,095, 171 | 2,360, 275 | 1,737, 234 | 1,011, 221 | 1,465, 270 |
| Plus eight loose, tilted, every day | 197, 43 | 964, 114 | 673, 127 | 6, 2 | 95, 29 |

A garden that takes what the sun leaves over (lamps shrink or stop when the battery is low):

| kWh a year, days a year | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| **Six on the roof** | 1,858, 321 | 3,232, 348 | 2,556, 331 | 1,943, 348 | 2,544, 357 |
| Plus 1.5 kW upright on the sun wall | 799, 166 | 2,164, 278 | 1,730, 238 | 750, 198 | 1,428, 288 |
| Plus four swing-out, in for wind only | 924, 160 | 2,264, 256 | 1,750, 229 | 381, 163 | 1,114, 235 |
| Plus four swing-out, in on workdays too | 1,418, 233 | 2,869, 319 | 2,204, 268 | 1,293, 257 | 2,001, 321 |
| Plus eight loose, tilted, every day | 377, 86 | 1,266, 150 | 1,031, 168 | 124, 32 | 369, 80 |

The full garden plan, no lamp ever cut:

| kWh a year, days a year | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| **Six on the roof** | 6,761, 365 | 9,251, 365 | 8,814, 365 | 7,368, 365 | 9,048, 365 |
| Plus 1.5 kW upright on the sun wall | 5,182, 365 | 7,957, 365 | 7,678, 365 | 5,727, 365 | 7,712, 365 |
| Plus four swing-out, in for wind only | 4,726, 363 | 7,977, 365 | 7,258, 365 | 4,670, 365 | 7,210, 365 |
| Plus four swing-out, in on workdays too | 6,040, 365 | 8,802, 365 | 8,264, 365 | 6,456, 365 | 8,409, 365 |
| Plus eight loose, tilted, every day | 1,839, 190 | 5,160, 330 | 5,125, 331 | 1,702, 219 | 4,529, 325 |

Electrical counts the full garden with every lamp on all year; the food page stops at 12 kWh a day beyond the sun and gives the garden only part of that lamp light, so it needs less from outside. How much light that is, the food study is running again.

**The food study's own hand sums are 19 to 29% lower.** The study of a whole year in the house's computer model ran our code again and got our Seattle and Phoenix figures exactly, 8,814 and 7,368. Ours count as the careful ones. One known fault: 9% loss on the lamps fits 120 V bars and is too much for 48 V strips.

- **Loose panels may not be connected with today's wiring** ([why](electrical-safety.md)). They are here only to show what is lost.
- **Swing-out panels:** the wind takes a share by city from the hinged-panel study's first version, spread evenly over all hours. The mounts study has since found them heavier (155 to 177 kg) and worth less, so these rows are on the kind side.

## Thin panels on the sun side wall, 1.5 kW

**Dropped 2026-12-25:** the plan has room for about 400 W only, 170 to 240 kWh a year. The figures stay as a record.

| kWh a day | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Wall in December | 4.6 | 2.3 | 1.7 | 5.7 | 4.4 |
| Wall in January | 4.4 | 3.1 | 2.4 | 5.7 | 4.5 |
| Wall over the year | 4.4 | 3.6 | 3.2 | 4.6 | 3.7 |
| Six roof panels in December | 4.7 | 2.3 | 1.7 | 6.5 | 5.1 |
| Six roof panels in January | 5.3 | 3.3 | 2.4 | 7.0 | 5.6 |

**In December the wall brings about as much as the whole roof with little more than half the panels.** Without a garden it cuts the outside power by about two thirds in Denver and Phoenix and by about 40% in Minneapolis and Seattle. Snow slides off, nothing moves, no wind rule. **Still to be looked at:** whether 1.5 kW fits between windows and doors, shade from trees and neighbours, a house parked facing another way, heat behind the panels, weight, and **the shock rule: a wall panel is within reach.** A cracked one is the same danger as a bared lead, so it needs a sheet in front or a low voltage, and the 30 mA sensor.

## Splitting six roof panels between two halves

- **Three in a row on each half: not with the parts chosen.** 183 V in the cold; the earth-fault device ends at 150 V, and the shock grows from 244 to about 370 mA.
- **Single panels side by side: no.** 42 V in normal sun cannot charge a 48 V battery.
- **Chosen as base: three pairs. One fixed to each half, the third switched to the half that needs it,** at 6 and 14 o'clock in these runs, with two mechanically locked two-pole contactors, switched without current, about 1.7 kg (ASSUMED). It leaves a dead half at once and never picks one. It saves 26 to 143 kWh a year with the savings in, most in Denver.
- **Half A carries more than B.** The dish and the water valves should be fed from both halves, each through its own isolated converter and a diode, so that a dead half cannot pull the other down.

## Two small circuits for the fire study

**Hob.** At most 1,800 W on 120 V, 15 A, on its 20 A circuit. **A hob over 1,800 W does not fit** the pauses worked out for inverter B. Contactor: two-pole, 25 A, 120 V coil, for example [Eaton C25BNB225A](https://www.rexelusa.com/usr/Brand/Eaton/Eaton-C25BNB225A-25A%2C-2P%2C-Definite-Purpose-Contactor/p/541231), 0.27 kg by a search summary; its heating-load rating is still to be read. It holds itself in after a press of a "cooking" button, through the rest contacts of the smoke relays. **Smoke, a dead relay or a power cut drops it, and it stays off until somebody presses again.** So it draws its 7 to 10 VA only while cooking. If it welds, the hob's own pan sensor is the second guard.

**Bed door.** A 24 V magnet that lets go without current, for example the [ESDR24](https://www.tlc-direct.co.uk/Technical/DataSheets/ESP_Fireline_21/ESDR24_Datasheet.pdf): 200 N, 50 mA, 0.36 kg by a search summary, so 1.2 W. Its own battery, 25.6 V and 7 Ah lithium iron phosphate: 179 Wh, 115 when aged and not run flat, against 86 for 72 hours, or 108 if the magnet needs 1.5 W. About 1.9 kg (ASSUMED). Charged from both halves through a fuse and a diode each and two frost switches. **The smoke relays' contacts lie in a row in the magnet's own wire:** any alarm, a broken wire, a dead relay or an empty battery shuts the door. A buzzer sounds with a quarter left. No 120 V part and no program lies in that line. Test it with the house power off.

## How wrong this can be

- If sun and use are each off by 10%, the six-panel figures move by 25 to 45% (reviewer). **Round them when passing them on.**
- The house model still has the old bumper-pull body and lamps of 2.8 instead of 3.2 µmol/J. So the "full garden plan" is the older one instead of the 620 g/day plan of DEC-021.
- Too kind: no snow, dirt, or shade on the roof, no extra loss at low sun (about 5% a year, 10% in winter).
- Too harsh for the garden: with six panels the model uses the winter plan all year, without vines or root trays. The sun through the glass alone could give these about a fifth of full light (reviewer).
