# What runs around the clock, and what may rest off the grid

2026-12-25. **Paper only: nothing bought, switched or measured.** Table: [loads.yaml](../../electronics/standing-loads/loads.yaml). Sums: [standing.md](../../electronics/standing-loads/standing.md), SIMULATED with the counting of [more-normal-days.md](more-normal-days.md): six roof panels, five habits, water kept hot all day, no garden.

**Result.** About 203 W run day and night, 5.4 kWh a day out of the battery. Two fifths of it (2.1 kWh, hot water included) protects people and stays on. **What the coordinator has provisionally decided wins about 12 normal days a year; taps shut at night, a sixth habit the owner may switch on, add 6 more.** One inverter instead of two at night is already in the plan, so it wins nothing more. But first the table gets worse: loads were forgotten.

| Mean of five cities, days a year | Normal | Hookup | kWh a day against today's table |
| --- | --- | --- | --- |
| Five habits, as counted until now | 130 | 149 | |
| **With forgotten loads and better figures** | **125** | **153** | 0.14 more |
| The same with two MG battery boxes | 118 | 162 | 0.38 more |
| **Decided, provisional,** on top of the second row | **138** | **141** | 0.21 less |
| **Taps shut at night too,** sixth habit, off by default | **143** | **134** | 0.37 less |
| Frugal boards for the safety controllers too, not now | 148 | 130 | 0.48 less |

**Decided by the coordinator, provisional, 2026-12-25:** both inverters in economy setting after a test with the climate units and the exchanger; 1.5 W counted for the resting solar controllers; travel and garden controllers asleep; relay coils at a lower holding current; one frugal small board for the home server. **Taps shut from 22 to 6 h only as a sixth saving habit that the owner switches on:** only on battery, never the default, counted apart from the five habits. On shore power the taps stay open. The button for cold water and toilet always works. Not now: frugal boards for the safety controllers. The climate units' waiting draw comes with the choice of the machine.

## Everything that is on

W at the machine, kWh out of the battery. S sheet or page, C counted, A ASSUMED.

| Load | W | kWh a day | From | Owner | What for | Protects people |
| --- | --- | --- | --- | --- | --- | --- |
| alarms, gas and water sensors, escape lights | 25.5 | 0.70 | A | electrical and controls | fire, gas, leak and frost watch, way out in the dark | **yes** |
| small controllers and their sensors | 22 | 0.61 | A | controls | six boards at 2 W, coils 4, sensors 4, gateway and screen 2 | partly |
| refrigerator | 18.75 | 0.52 | C | daily power | food; 0.45 kWh a day, small model | no |
| water heater keeping hot | 19 | 0.50 | C | plumbing | 0.4 to 0.5 kWh a day through the jacket; germ rule | **yes** |
| tap valves held open | 18 | 0.50 | A | plumbing | they fall shut without power: leak and scald guard; back to 28 W if no frugal hot valves are found | partly |
| air exchanger | 16 | 0.42 | A | climate | fresh air, SAF-14 | **yes** |
| standby of battery packs and 24 V converters | 15 | 0.37 | S | electrical | six old packs 7.7, two converters 7.7 | no |
| two inverters at rest | 13.75 | 0.34 | S | electrical | 11 W each; B already off 18 hours a day | no |
| battery and solar contactors | 12 | 0.29 | A | electrical | held shut by power, so they open when it fails | **yes** |
| home server | 8.9 | 0.24 | A | home server | screens, history, messages; the house runs without it | no |
| two climate units waiting | 6.25 | 0.16 | A | climate | 5 W each; the garden unit only 6 hours a day, as long as inverter B is on | partly |
| other small fans, average | 5.4 | 0.15 | A | climate | 0.13 kWh a day for all of them; which ones was never listed | partly |
| solar controllers at rest | 6 | 0.15 | A | electrical | one forum figure | no |
| drinking pump, average | 5 | 0.14 | A | plumbing | 80 W for about 35 minutes a day is 2 W on average | no |
| phone network router | 3 | 0.08 | S | network | carries warnings to a phone far away | partly |
| bed door holder | 3 | 0.08 | S | bed fire | lets the bed door shut in a fire; 125 mA at 24 V by a maker's sheet (dormakaba); has its own battery (DEC-046), its charger's loss is not in | **yes** |
| earth-leak sensors on the roof leads | 3 | 0.08 | A | electrical | three at 1 W | **yes** |
| bed fan, average | 2.1 | 0.06 | A | climate | fresh air at the bed while people sleep | **yes** |

- **Three were forgotten in the day tables:** climate units waiting, bed door holder, earth-leak sensors on the roof leads. Together about 0.32 kWh and 11 normal days.
- **Two are counted too high:** solar controllers (Victron's tables give 10 mA and under 20 mA at 48 V, so 1.5 W for both instead of 6) and the drinking pump (80 W for about 35 minutes is 2 W, ASSUMED).
- **The battery's control box:** MG, 8.7 W for each (its sheet, read as text, also names 5.6 W, for which model is not clear), 0.42 kWh a day for two against 0.18 for the old packs: about 8 normal days fewer. RoyPow's sheet for its box gives no own use: ask before choosing.
- **No figure yet, not in the sums:** siren and night alarm board, low carbon monoxide meter, a water mist standing by. Those protect people, so whatever they need, they get.
- **Garden:** no pumps run without plants. The dosing machine (36 W) must be switched off when the garden is empty, or it costs about 1 kWh a day.

## What stays on

Alarms, gas and water sensors, escape lights, air exchanger, bed fan, door holder, earth-leak sensors, contactors (they open when power fails, so holding them is the guard), hot water (germ rule). Of the controllers: panel, water, climate and power.

## What may rest

One at a time, against the five habits. The twin's line is its 3.0 normal days for each 0.1 kWh, counted without the habits.

| What | State | kWh a day | Normal days won | By the twin's line | Extra cost, ASSUMED | Owner | What must be true first |
| --- | --- | --- | --- | --- | --- | --- | --- |
| travel and garden controllers asleep | decided, provisional | 0.11 | 4.4 | 3.3 | $0 | controls | panel, water, climate and power controllers never sleep; the panel must know asleep from dead; the road contact wakes the travel controller at once |
| frugal small computer as home server | decided, provisional | 0.1 | 3.8 | 3.1 | still unknown | home server | upper bound: 3.6 W idle with cables and nothing running, 1 to 2 for its disk; not measured under our own work, no model or price |
| relay coils held with less current | decided, provisional | 0.07 | 2.1 | 2.0 | $20 | controls | a coil that lets go must still fall to the safe side; shaking on the road and heat tested |
| inverters in the maker's economy setting | decided, provisional | 0.07 | 2.3 | 2.0 | $0 | electrical | maker's manual: about 20% less; its data sheet: 7 instead of 11 W, which would double this; test with climate units and exchanger |
| taps shut from 22 to 6 h, a button opens them | sixth habit, owner switches it on; plumbing agrees on paper | 0.15 | 6.8 | 4.6 | $20 | plumbing | main valve not switched; owner switches it on, only on battery, not the default; the clock only shuts, in series behind the latches, and never feeds a reset; the button never overrides a trip, leak, frost or germ guard, opens cold water and the toilet's valve only, and can be pressed again without limit (burn or acid on the skin); in the morning cold first, hot 5 s later and only with pressure; daily flush between 6 and 22 h; relief valve PSV-102 fitted |
| other four controllers on frugal boards | not now | 0.11 | 4.4 | 3.3 | $80 | controls | not now: their code is under repair; no board chosen; never asleep, the watchdogs stay as they are |

**Not worth it:** a relay that cuts the climate units while they are idle. 0.06 kWh, 1.6 days, against a part that can keep heating or cooling away in frost or heat. **Better:** measure what they draw while waiting. Owners of other makes write of 1 to 30 W, some of 40 to 100 W in cold for warming the compressor. If ours does that, the forgotten load is far larger. The maker's sheet does not say.

**Looked at and left out:** the inverters' search mode (2 W): by Victron's manual it starts at about 100 W and drops out at 40, so the 16 W exchanger would stand still. Solar contactors opened at night by a clock: a safety part gets a second job. Valves or contactors that stay as they are without power: they would no longer fall shut or open. Router off: it carries warnings to a phone far away.

## How sure

- **Most of the 203 W is ASSUMED,** also the largest line, alarms and sensors. When the parts are chosen the sum moves either way.
- The three savings at the controllers are controls' own guesses, nothing tried. Plumbing read from the wiring list that the night shut-off is no trip; nobody tried it. It asks to count 19 W for the four valves instead of 18: under one normal day, not counted again.
- The bed fan stands on battery half A in the twin; climate's plan puts it on the other half. Small effect.
- Warmth that the machines give the rooms was left as it was. Less of it means a little more heating in winter and less cooling in summer.
- Days are read from a model of three weather years. Differences under about 3 days mean nothing.
- **Cheapest next proof:** a clamp meter for direct current on each fuse on the bench, one hour. Plug-in meters read wrong at small loads.

## Sources

[SmartSolar 150/35](https://www.victronenergy.com/media/pg/Manual_SmartSolar_MPPT_150-35__150-45/en/technical-specifications.html), [SmartSolar 250/60](https://www.victronenergy.com/media/pg/Manual_SmartSolar_MPPT_150-60_up_to_250-70/en/technical-specifications.html), [MultiPlus-II 120 V, economy and search mode](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/configuration.html), [MG Master LV](https://www.master-instruments.com.au/files/battery_information/mg_master_lv___technical_specifications_1.pdf), [RoyPow box](https://roypow.com/rv-ess/uploads/PDU-Data-Sheet.pdf), [small computers measured at the plug](https://raspberry.tips/en/faq/raspberry-pi-power-consumption-update-2026-all-models-compared), climate units of other makes [1](https://www.greenbuildingadvisor.com/question/disappointing-phantom-load-on-27-2-seer-fujitsu-9rls2-minisplit), [2](https://greenbuildingadvisor.com/question/mini-split-phantom-load). Other figures come from the owners' pages: electrical `electronics/power/system.yaml`, controls' power table, DEC-045, [daily-power.md](daily-power.md), [quiet-air.md](quiet-air.md). Pages were read through a tool that extracts text.

**Checked:** one separate review, 10 findings, worked in. It split the controllers into three steps, halved the inverters' gain, took the main valve out of the night shut-off, marked more watts as ASSUMED and found the small fans. The result fell from 27 to 23 days, 12 of them decided. This version still needs a second review.
