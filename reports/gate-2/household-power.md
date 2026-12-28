# What the house really uses, and how many days it lives off the grid

2026-12-28. Floor plan 5, two MG batteries of 23.6 kWh together (DEC-055), six roof panels. Everything here is on paper: SIMULATED from a list that is mostly ASSUMED; the first measured house comes later. Data: `electronics/household/` (`loads.yaml` is the list, `household.py` counts, about 4 minutes). **This table replaces the off-grid table of 25 December (`sim/twin/final_table.csv`) for quoting.**

## In short

1. **The house needs a hookup on far more days than Kurt was told:** 196 days a year in Denver where the older table said 129, and 258 to 289 in the other four cities (174 to 203).
2. **The main cause is the relays.** They draw 74 W day and night; the older count held 12. That alone is 2.0 kWh a day from the battery, a fifth of what six roof panels bring in Denver (9.7).
3. **The household list was too small by 3.3 kWh a day on a hookup, 1.7 off the grid,** both with a garden, next to relays and climate standby, which had been found already. The food check's guess was 2 to 4.
4. **4 kWh a day from outside** brings Denver from 53 to 198 normal days; 112 days still fall short. In winter the house lacks more than 4 kWh a day: 14 in Denver's worst month.
5. **What wins most without new panels:** less draw in the relays and in the two 24 V converters, and shorter showers. All seven measures together win 42 to 85 days.
6. **What would win more than all of them:** the eight ground boards, 108 to 229 days. They stay forbidden until the ground protection is solved.

## The days

Normal days / days in the saving mode / **days on which the battery runs out and outside power is needed**. "Worn": battery at 80%, a tenth less sun.

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| No hookup, new | 53 / 116 / **196** | 13 / 67 / **286** | 44 / 64 / **258** | 40 / 64 / **261** | 8 / 68 / **289** |
| 4 kWh a day from outside, new | 198 / 55 / **112** | 107 / 94 / **164** | 120 / 83 / **162** | 141 / 129 / **95** | 84 / 167 / **114** |
| No hookup, worn | 15 / 90 / **260** | 5 / 42 / **319** | 11 / 72 / **282** | 8 / 60 / **298** | 1 / 32 / **332** |
| 4 kWh a day from outside, worn | 147 / 93 / **125** | 56 / 120 / **190** | 97 / 87 / **182** | 102 / 135 / **129** | 42 / 155 / **168** |

- **4 kWh a day:** it comes at 1 kW into the emptier half while that half is under 80%. The bold numbers are days on which even that is too little.
- A day counts as its worst hour. In December and January practically every day needs outside power, in all five cities.
- Whether anybody may sleep over this battery is a separate question; nobody does until a fire engineer has judged it.

On a hookup, living without saving and without a garden, power from the post:

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| kWh a year, new | 2,988 | 4,485 | 3,233 | 3,241 | 3,272 |
| kWh a day, average of the worst month, new | 19 | 26 | 14 | 17 | 12 |
| kWh on the worst day, new | 34 | 39 | 29 | 28 | 22 |
| kWh a year, worn | 3,323 | 4,731 | 3,494 | 3,620 | 3,596 |
| kWh a day, average of the worst month, worn | 19 | 26 | 15 | 18 | 12 |
| kWh on the worst day, worn | 34 | 39 | 29 | 28 | 22 |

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
| Sum without garden, from the battery | 11.4 | 10.1 | 14.0 | |
| **Sum with garden, at the machines** | 12.8 | 9.9 | 15.2 | |
| Sum with garden, from the battery | 13.9 | 10.7 | 16.5 | |

- Heating, cooling, drying and frost come on top, hour by hour from the weather. Together with them the house uses 14 to 17 kWh a day from the battery living normally, 11 to 14 in the saving mode.
- **Relays:** counted coil by coil in the wiring list of 28 December, 111 coils. Mean of a January day off the grid 73.8 W; on a post 103 W by day.
- **New lines:** fixed draw of the 24 V converters (15 W each, careful), second fresh-air fan, gas fans, small fans at the bed, bed door's magnet, earth-leak sensors.
- **Smaller than before:** water valves (three of them now open only while water is wanted), drinking pump, solar controllers, home server. The coils of battery and solar switches are inside the relays' 73.8 W, so the old line of 12 W is gone.
- Hot water is in the list, and stays forbidden until its trial.

## From the older table to this one

Days that need outside power, new battery, no hookup:

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| table of 25 December | 129 | 197 | 203 | 174 | 187 |
| and the relays, 73.8 W for the 12 W of contactors | 171 | 262 | 241 | 248 | 266 |
| and the rest of the new list | 196 | 285 | 256 | 262 | 295 |
| and the shorter house with today's climate machines | 190 | 282 | 258 | 261 | 289 |
| and warm trays and tank mats: this table | 196 | 286 | 258 | 261 | 289 |

Without plants, the shorter house heats and cools about as much as the older one; it saves mostly on drying. So the steady loads decide.

## What wins days back

Days a year fewer with outside power, one change at a time, no hookup, new battery. Ranked by the sum of five cities.

| Change | Denver | Minneapolis | Seattle | Phoenix | Atlanta | State |
| --- | --- | --- | --- | --- | --- | --- |
| eight ground boards of 2.3 kW in all | 121 | 143 | 108 | 196 | 229 | forbidden for now: loose panels may be connected on no ground yet (ground-panels, PR 87) |
| relays at half their draw (goal, way still open) | 28 | 43 | 25 | 28 | 47 | goal |
| fewer or shorter showers (hot water 1.2, 0.95) | 19 | 29 | 18 | 18 | 35 | habit |
| 24 V converters that rest at 5 W, not 15 | 12 | 19 | 11 | 12 | 20 | measure ours first; another maker states 4 W |
| every coil held by an electronic circuit at less current | 13 | 16 | 11 | 12 | 20 | idea, ASSUMED: about 15 W; to be drawn by wiring |
| both battery halves loaded alike (upper bound) | 12 | 17 | 9 | 3 | 10 | nothing saved, only shared: which supply carries the 24 V bar, which half heats the water |
| gas fans at half their draw | 6 | 7 | 7 | 5 | 7 | only after the gas trial; protects people |
| travel and garden controllers asleep | 2 | 3 | 5 | 2 | 7 | decided for now, still to be built |
| inverters in the economy setting | 1 | 2 | 4 | 1 | 3 | decided for now, after a trial |
| one hot meal a day | 1 | 3 | 2 | 0 | 2 | habit |
| dish on for 5 hours a day | -1 | 4 | 3 | 0 | 1 | habit |
| damp rooms warmed to 20.5 C only, without a garden | 0 | 1 | 2 | 0 | 0 | control setting; damper rooms |
| rooms at 18 C in winter | -1 | 2 | 2 | 0 | 0 | habit; with the setting above |
| wiring's three: coil circuits, frugal converters, controllers asleep | 25 | 41 | 22 | 27 | 42 | together |
| the three habits | 23 | 31 | 20 | 19 | 37 | together |
| all of these six and 20.5 C | 48 | 70 | 42 | 67 | 85 | together |
| the same, halves alike | 50 | 76 | 49 | 70 | 88 | together |
| the same, halves alike, and the eight ground boards | 142 | 168 | 153 | 225 | 265 | together |

- **Rule of thumb:** 10 W less, day and night, is worth 6 to 14 days a year.
- **Relays first.** 54 of the 74 W sit in about 90 small relays of 0.36 and 0.5 W each. The large contactors already hold with 2 W after a pull of 47.
- **Measure one converter at rest** before anything is drawn: 15 W is a careful guess, and another maker states 4 W for a similar one. If ours rests at 5 W, those 11 to 20 days are ours for nothing.
- **Showers** win so much because the water is heated in the saving mode too, on the half that carries most of the load.
- **The halves:** A carries 7.5 of the 11.4 kWh of steady loads, because the water heater and the whole 24 V bar hang on it. Sharing them better costs no power.
- **Gas fans, alarms, exchanger and the four controllers that protect people stay on.** Slower gas fans count only after the gas trial.

## For the food model

- **Hookup case:** use the column "on a post". **4 kWh and no-hookup cases:** use "normal", and "saving" in the months in which the garden rests.
- The sums already hold the relays and the climate standby, so the extra 94 W go out again. They hold garden pumps, dosing machine and garden fan, too.
- They leave out garden lamps, drying, heating, cooling and frost, which the food model works out itself.
- "From the battery" already holds the losses. A model that adds its own 9% takes the sums at the machines.

| kWh a day at the machines, with garden | Older list | This list |
| --- | --- | --- |
| Household on a post | 8.6 + 94 W = 10.9 | 15.2 |
| Household off the grid, normal | 10.9 | 12.8 |
| The same in the saving mode | | 9.9 |

## What stays open

- **Two readings decide most:** a converter at rest, and the relays' current on a test board.
- Cooking, lights, dish and showers are guesses about two people. 1 kWh a day from the battery, more or less, moves the count by roughly 25 to 47 days.
- The saving mode heats to 17 °C, cools from 28 and dries from 65% humidity; in Minneapolis the rooms fall to 14 °C in the coldest hour with one unit heating.
- Frost: the count lets people live in the house. Until the cold test, nobody stays aboard at 3 °C or colder.
- Snow on the panels is left out.
- Still to be copied to Kurt's computer.
