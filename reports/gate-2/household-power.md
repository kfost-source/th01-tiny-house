# What the house really uses, and how many days it lives off the grid

2026-12-28. Floor plan 5, two MG batteries of 23.6 kWh together (DEC-055), six roof panels. Everything here is on paper: SIMULATED from a list that is mostly ASSUMED; the first measured house comes later. Data: `electronics/household/` (`loads.yaml` is the list, `household.py` counts, about 4 minutes). **This table replaces the off-grid table of 25 December (`sim/twin/final_table.csv`) for quoting.**

**2026-12-29: these counts move the third pair of roof panels to the emptier half twice a day, and no drawing holds such a switch. With that pair fixed on half A, as wired now, the days are 182 / 266 / 241 / 256 / 278 without a garden and 258 / 310 / 268 / 300 / 329 with its machines ([solar-on-roof-wiring.md](../gate-3/solar-on-roof-wiring.md)). Panels on the ground are out for good (DEC-093).**

## In short

All days below are for the house **without a garden**, unless a line says otherwise.

1. **The house needs a hookup on far more days than the older table said:** 187 days a year in Denver instead of 129, and 250 to 272 in the other four cities (174 to 203).
2. **The main cause is the relays.** They draw 74 W day and night; the older count held 12. That is 1.9 kWh a day from the battery, a fifth of what six roof panels bring in Denver (9.7).
3. **With the garden's pumps, dosing machine and fan** it is 208 days in Denver and 265 to 293 elsewhere. Lamps and drying come on top of that.
4. **4 kWh a day from outside** brings Denver from 71 to 197 normal days; 118 days still fall short, most of them from November to March.
5. **What wins most without new panels:** less draw in the relays, shorter showers, and 24 V converters that rest at less. Three changes in the wiring and three habits together win 37 to 81 days.
6. **What would win more than all of them:** the eight ground boards, 98 to 206 days. They stay forbidden until the ground protection is solved.
7. **The household list the food model used is too small** by 4.8 kWh a day on a post and 2.4 off the grid, with a garden (last section but one).

## The days

House without a garden, except in the two lines that say so. Normal days / days in the saving mode / **days on which the battery runs out and outside power is needed**. "Worn": battery at 80%, a tenth less sun.

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| No hookup, new | 71 / 108 / **187** | 14 / 79 / **272** | 42 / 71 / **252** | 57 / 58 / **250** | 7 / 89 / **269** |
| 4 kWh a day from outside, new | 197 / 50 / **118** | 105 / 95 / **165** | 117 / 85 / **163** | 158 / 121 / **86** | 94 / 163 / **109** |
| No hookup, with the garden's pumps, dosing machine and fan, new | 21 / 137 / **208** | 5 / 71 / **289** | 10 / 90 / **265** | 17 / 83 / **266** | 2 / 71 / **293** |
| 4 kWh a day, with the garden's pumps, dosing machine and fan, new | 136 / 103 / **127** | 49 / 137 / **180** | 87 / 99 / **179** | 97 / 160 / **108** | 31 / 197 / **137** |
| No hookup, worn | 27 / 97 / **242** | 4 / 48 / **314** | 11 / 77 / **277** | 18 / 63 / **284** | 1 / 41 / **323** |
| 4 kWh a day from outside, worn | 161 / 72 / **132** | 59 / 119 / **188** | 92 / 92 / **181** | 113 / 134 / **119** | 52 / 158 / **155** |
| Days a year with 3 °C or colder | 188 | 178 | 83 | 15 | 75 |

- **4 kWh a day at the plug,** 3.7 at the battery: it comes at 1 kW into the emptier half while that half is under 80%. The bold numbers are days on which even that is too little.
- A day counts as its worst hour. In December and January practically every day needs outside power, in all five cities.
- **The last line counts days on which the rules send people away today:** until the cold test nobody stays aboard at 3 °C or colder. The table counts those days as lived in, with cooking, showers and warm trays.
- The two garden lines leave out the warmth of pumps and dosing machine in the rooms.
- Whether anybody may sleep over this battery is a separate question; nobody does until a fire engineer has judged it.

On a hookup, living without saving and without a garden, power from the post:

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| kWh a year, new | 2,890 | 4,547 | 3,345 | 2,802 | 3,173 |
| kWh a day, average of the worst month, new | 19 | 27 | 15 | 16 | 12 |
| kWh on the worst day, new | 35 | 40 | 30 | 26 | 23 |
| kWh a year, worn | 3,225 | 4,793 | 3,606 | 3,181 | 3,498 |
| kWh a day, average of the worst month, worn | 20 | 27 | 15 | 16 | 13 |
| kWh on the worst day, worn | 35 | 40 | 30 | 26 | 23 |

The post carries this easily: 30 A at 120 V give up to 69 kWh a day at 80%.

## The renewed list, kWh a day

| Line | Normal | Saving | On a post | Source |
| --- | --- | --- | --- | --- |
| relays and contactors | 1.77 | 1.77 | 2.40 | CALCULATED |
| alarms, gas, water and salt sensors, escape lights, radio | 0.61 | 0.61 | 0.61 | ASSUMED |
| gas fans in the two trays | 0.43 | 0.43 | 0.43 | SOURCED |
| leak sensors at the climate units | 0.07 | 0.07 | 0.07 | ASSUMED |
| bed door's magnet and its charger | 0.07 | 0.07 | 0.07 | ASSUMED |
| earth-leak sensors on the roof leads | 0.07 | 0.07 | 0.07 | ASSUMED |
| fresh-air exchanger, everyday step | 0.38 | 0.38 | 0.38 | ASSUMED |
| second fresh-air fan | 0.12 | 0.12 | 0.12 | ASSUMED |
| bed fan, mixing fans, transfer fan | 0.19 | 0.19 | 0.19 | ASSUMED |
| hood and shower fan | 0.05 | 0.03 | 0.09 | ASSUMED |
| climate units waiting | 0.15 | 0.12 | 0.24 | ASSUMED |
| six controllers with sensors and screen | 0.43 | 0.43 | 0.43 | ASSUMED |
| home server | 0.13 | 0.12 | 0.13 | ASSUMED |
| phone-network router | 0.07 | 0.07 | 0.07 | SOURCED |
| satellite dish | 0.40 | 0.12 | 0.60 | SOURCED |
| two battery boxes with their cell boards | 0.51 | 0.51 | 0.51 | SOURCED |
| two 24 V converters, fixed part | 0.72 | 0.72 | 0.72 | ASSUMED |
| inverters switched on | 0.33 | 0.26 | 0.53 | SOURCED |
| solar controllers at rest | 0.04 | 0.04 | 0.04 | SOURCED |
| tap valves held open | 0.18 | 0.06 | 0.40 | CALCULATED |
| drinking pump, water lamp, flush pump | 0.02 | 0.01 | 0.02 | CALCULATED |
| hot water | 1.60 | 1.60 | 2.10 | CALCULATED |
| cooking | 0.90 | 0.50 | 1.20 | ASSUMED |
| lights and room devices | 0.80 | 0.50 | 1.00 | ASSUMED |
| refrigerator | 0.45 | 0.45 | 0.45 | SOURCED |
| garden pumps (garden) | 1.32 | 0.33 | 1.32 | ASSUMED |
| dosing machine (garden) | 0.86 | 0.22 | 0.86 | SOURCED |
| garden fan with its flap (garden) | 0.10 | 0.07 | 0.10 | SOURCED |
| **Sum without garden, at the machines** | 10.5 | 9.3 | 12.9 | |
| Sum without garden, from the battery | 11.1 | 9.8 | 13.7 | |
| **Sum with garden, at the machines** | 12.8 | 9.9 | 15.2 | |
| Sum with garden, from the battery | 13.5 | 10.5 | 16.0 | |

- Heating, cooling, drying and frost come on top, hour by hour from the weather. Together with them the house uses 14 to 17 kWh a day from the battery living normally, 11 to 14 in the saving mode.
- **Relays:** counted coil by coil in the wiring list of 28 December, 111 coils. Mean of a January day off the grid 73.8 W; on a post 103 W by day.
- **Losses:** converters and inverters stand in the list with what they draw at rest; the bus figures hold only the part that grows with the load. Heat of relays, converters and inverters goes outdoors with the air of the power bay.
- **Inverter B** also counts 11 W in each hour in which a climate unit or a warm tray runs on it.
- **New lines:** fixed draw of the 24 V converters (15 W each, careful), second fresh-air fan, gas fans, small fans at the bed, bed door's magnet, earth-leak sensors.
- **Smaller than before:** water valves (three of them now open only while water is wanted), drinking pump, solar controllers, home server. The coils of battery and solar switches are inside the relays' 73.8 W, so the old line of 12 W is gone.
- Hot water is in the list, and stays forbidden until its trial.

## From the older table to this one

Days that need outside power, without a garden, new battery, no hookup:

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| table of 25 December | 129 | 197 | 203 | 174 | 187 |
| and the relays, 73.8 W for the 12 W of contactors | 171 | 259 | 239 | 244 | 262 |
| and the rest of the new list | 186 | 276 | 250 | 258 | 284 |
| and the shorter house with today's climate machines | 182 | 269 | 252 | 248 | 269 |
| and warm trays and tank mats: this table | 187 | 272 | 252 | 250 | 269 |

Without plants, the shorter house heats and cools about as much as the older one; it saves mostly on drying (Phoenix: cooling 4.1 kWh a day, was 4.2; Atlanta: drying 0.6, was 0.9). So the steady loads decide.

## What wins days back

Days a year fewer with outside power, one change at a time, without a garden, no hookup, new battery. Ranked by the sum of five cities.

| Change | Denver | Minneapolis | Seattle | Phoenix | Atlanta | State |
| --- | --- | --- | --- | --- | --- | --- |
| eight ground boards of 2.3 kW in all | 103 | 125 | 98 | 193 | 206 | forbidden for now: loose panels may be connected on no ground yet (ground-panels, PR 87) |
| relays at half their draw (goal, way still open) | 24 | 34 | 21 | 35 | 40 | goal; same conditions |
| fewer or shorter showers (hot water 1.2, 0.95) | 17 | 26 | 15 | 22 | 31 | habit |
| 24 V converters that rest at 5 W, not 15 | 6 | 19 | 9 | 13 | 15 | measure ours first; another maker states 4 W |
| every coil held by an electronic circuit at less current | 9 | 15 | 9 | 9 | 16 | idea, ASSUMED: about 15 W; the relay must still fall open when power goes, also from a failed circuit, and pull in again hot (70 °C) after a blink |
| both battery halves loaded alike (upper bound) | 7 | 15 | 7 | 4 | 10 | nothing saved, only shared: which supply carries the 24 V bar, which half heats the water |
| travel and garden controllers asleep | 1 | 2 | 4 | 3 | 4 | decided for now, still to be built |
| gas fans at 85 and 95% speed | 1 | 2 | 2 | 2 | 4 | only once a real tray is measured at 110 L/s or more (drying-duct.md); full speed until then |
| inverters in the economy setting | 0 | 1 | 2 | 3 | 3 | decided for now, after a trial with climate units and exchanger; the maker's search mode is forbidden on A, it would stop the fresh air |
| one hot meal a day | 1 | 2 | 0 | 2 | 2 | habit |
| dish on for 5 hours a day | 0 | 1 | 1 | 2 | 1 | habit |
| damp rooms warmed to 20.5 C only, without a garden | 0 | 3 | -2 | 0 | -2 | control setting; damper rooms |
| rooms at 18 C in winter | 1 | -1 | -2 | 0 | -2 | habit; with the setting above |
| wiring's three: coil circuits, frugal converters, controllers asleep | 21 | 33 | 21 | 33 | 38 | together |
| the three habits | 17 | 29 | 17 | 23 | 32 | together |
| wiring's three and the three habits | 39 | 60 | 37 | 75 | 81 | together |
| the same, halves alike | 40 | 68 | 47 | 77 | 82 | together |
| the same, halves alike, and the eight ground boards | 131 | 150 | 140 | 217 | 243 | together |

- **Rule of thumb:** 10 W less, day and night, is worth 6 to 11 days a year.
- **Relays first.** 54 of the 74 W sit in 84 coils that are made of about 129 small relays of 0.36 and 0.5 W. The large contactors already hold with 2 W after a pull of 47.
- **These relays cut in danger.** Any saving circuit has to let them fall open when power goes and when the circuit itself fails, and pull in again hot, at 22 V, after a short blink. Shaking and heat are tested before use.
- **Measure one converter at rest** before anything is drawn: 15 W is a careful guess, and another maker states 4 W for a similar one. If ours rests at 5 W, those 6 to 19 days are ours for nothing.
- **Showers** win so much because the water is heated in the saving mode too, on the half that carries most of the load.
- **The halves:** A carries 7.3 of the 11.1 kWh of steady loads, because the water heater and the whole 24 V bar hang on it. Sharing them better costs no power.
- **Gas fans, alarms, exchanger and the four controllers that protect people stay on.** The gas fans may go down to 85 and 95% speed at most, and only once a real tray is measured at 110 L/s or more.
- **Cooler rooms win nothing here:** cooler air is damper, and the exchanger then runs longer.

## For the food model

| kWh a day at the machines, with garden | Older list in the model | This list | More |
| --- | --- | --- | --- |
| On a post | 8.1 + 94 W = 10.4 | **15.2** | 4.8 |
| Off the grid or with 4 kWh, living normally | 10.4 | **12.8** | 2.4 |
| The same, garden resting | 10.4 | **11.1** | 0.7 |
| Saving mode, people save too | | 9.9 | |

- **Three things must go out of the model when this list goes in:** its lump of 7.3 kWh (`params-bumper-pull.yaml`), its extra 0.8 for hot water (`HOT` in `garden/spare_weight.py`, both in the hourly books and in the crop program), and the 94 W of relays and standby. All three are inside these sums.
- **The sums hold** garden pumps, dosing machine and garden fan. **They leave out** garden lamps, drying, heating, cooling and frost.
- **Garden resting:** pumps and dosing machine at a quarter, people live normally. The saving mode is for hours in which the battery is really low.
- **Frost:** warm trays and tank mats of the new house use 0.9 kWh a day in Denver and 1.4 in Minneapolis, mean of the year; the model still has the older house's battery and tank heaters (0.1 and 0.2).
- A model that adds its own 9% loss takes these sums as they are; the true losses are about 5%.
- Line by line: `electronics/household/list.csv`.

## What stays open

- **Two readings decide most:** a converter at rest, and the relays' current on a test board.
- Cooking, lights, dish and showers are guesses about two people. 1 kWh a day from the battery, more or less, moves the count by roughly 20 to 45 days.
- The saving mode heats to 17 °C, cools from 28 and dries from 65% humidity; in Minneapolis the rooms fall to 14 °C in the coldest hour with one unit heating.
- Frost: see the last line of the first table.
- Left out, small or rare: the exchanger's frost heater (8 to 78 kWh a year, runs on a post only), the doorway fan (35 W, only with one climate unit dead; today's wiring starts it by itself, so it needs a switch), the garden's feed pump, snow on the panels.
- **Read by a separate reader:** twelve findings. The largest: the days were for a house without a garden and the text hid it. Eleven are worked in; the twelfth (cooling higher in the new house) compared a house with plants and is answered above with numbers. The mends are read by the author only.
- Still to be copied to Kurt's computer.
