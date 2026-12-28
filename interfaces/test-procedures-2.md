# Test procedures, part 2: refrigerant, empty heater, hot water

**2026-12-28: read this page with the newer decisions.** Diesel heater, separate dryer, mushroom box, wet-pad fan and water zones are out of the design (DEC-058, DEC-061, DEC-076); a step or row that tries one of them falls away. Limits for cold, wind and battery come from the requirements and [ICD-13](ICD-13-cold-night-alarm.md), whatever a row here says. No test on this page has been run on hardware.

**DRAFT,** 2026-12-24. Rules, evidence folder and places to run are those of [part 1](test-procedures.md). Nothing here is tested on real parts, and a pass never means "safe". Limits come from `main`; rows marked **in review** come from branch `gate3/safety-review`, still to be merged. Most of those are stricter. **The one for hot water is softer,** so H shows both.

| | Test | Can start now | Must wait | First answer |
| --- | --- | --- | --- | --- |
| **F** | Refrigerant leak | Mixed-air sum, RAN | Model with layers; technician | **Closed garden fails.** With climate's openings a leak within 1 minute still fails, and a slower one can when the garden is warm |
| **G** | Water heater empty or too hot | Table and pressure, RAN | Drawing, chosen parts, bench | **One stuck probe or relay heats an empty tank. A stuck thermostat heats a full one without limit.** Nothing drawn stops either |
| **H** | Hot water in every mode | One week in minutes, RAN | Real tank loss; water specialist | **Home fails the limit on `main`,** passes the one in review. Energy saver refuses showers unless they follow the heating closely |

---

## F. Refrigerant leak (IT-03, SAF-25, M-02)

**Question.** All 0.49 kg from the garden unit gets into the closed garden. Can it burn, and can people breathe?

**Set up now:** `sim/interfaces/gas_and_heater.py`: garden 4.2 m³, gas evenly mixed, every fan off. With climate's answer: two openings of 1,000 cm² that cannot be shut, 1.8 m apart in height. The heavy mixture flows out at the floor and air comes in at the top.

**Set up later:** Fire Dynamics Simulator with the real garden, trays and plants, **and the room the gas flows into**, with the leak at the unit's joints; gas data from the refrigerant's safety sheet. **The gas is taken as R-32; no report names the garden unit's gas. To be confirmed.**

**Run**

1. `python sim/interfaces/gas_and_heater.py --write` renews `gas_and_heater.csv`; then `python -m pytest tests/test_gas_and_heater.py`.
2. **Read the concentration limit in ASHRAE 34** for the chosen unit's gas. It is still to be read.
3. Model with layers: the whole charge in 1, 4 and 10 minutes and in 10 hours; openings free, half covered by leaves, and one fully covered; garden 0 to 10 K warmer than the rooms; fans off.
4. The other unit: the same into the rooms, the bed place and the bathroom with its door shut. Its charge is unstated; today's sum takes 0.49 kg.
5. The chain of ICD-07, "Refrigerant leak", once drawn: sensor, both compressors, the units' own fans, bed fan, doorway fan, hob, heaters, both lamp banks; each part dead or stuck, one at a time, and the sensor's supply lost.

**Planted fault,** RAN: shut both openings. The test must fail, and does: 38%.

| Pass limit | From |
| --- | --- |
| 25% or less of the lowest amount that can burn, in the smallest space the gas can reach, **every fan off** | SAF-25 |
| At or under the concentration limit of ASHRAE 34; oxygen 19.5% or more | SAF-25 |
| The limit holds everywhere outside the jet itself (PROPOSED, for the technician) | none yet |
| On a leak: garden unit and both lamp banks off, by relays outside the garden, whatever single part fails (PROPOSED; it does not replace the first line) | M-02 |

**Results of today,** share of the lowest amount that can burn. CALCULATED; the limit for R-32, 19.1 lb per 1,000 cubic feet or 0.306 kg/m³, is SOURCED from [Trane](https://elibrary.tranetechnologies.com/public/commercial-hvac/Literature/White%20Paper/VRFWPR001BEN_04132026.pdf):

| Whole charge let out in | Openings free | Half covered | Climate's own figure |
| --- | --- | --- | --- |
| 1 minute | **29%** | **32%** | **30%** |
| 4 minutes | 17% | 23% | 19 to 25% |
| 4 minutes, garden 6 K warmer than the rooms | 24% | **28%** | unstated |
| 10 minutes | 10% | 15% | |

| No openings, or another space | Share | Oxygen, limit 19.5% |
| --- | --- | --- |
| Garden, evenly mixed | **38%** | 19.8% |
| Garden, gas in the lowest half / quarter | **76% / 153%** | **18.6% / 16.4%** |
| Bed place, evenly mixed / lowest half | 22% / **44%** | 20.2% / 19.6% |
| Whole house, evenly mixed | 5% | 20.8% |

**Reading it.** Our simpler sum agrees roughly with climate's at equal temperatures. **Lamp warmth works against the openings:** warm air wants to rise while the gas wants to sink. **Even mixing is the kind case:** a layer of gas can burn and can lack oxygen. So until the layer model says otherwise, plan for **no ignition source anywhere in the garden, nor near the openings on the room side.** ASHRAE's concentration limit is probably about as strict as the 25% (from memory, to be read).

**Save also:** highest share at 5 heights every second, the amount of gas above the limit, oxygen, flow through each opening. **Later gate:** smoke or tracer gas test of the openings with grown plants, and acceptance by a refrigeration technician.

---

## G. Water heater empty or too hot (IT-06, SAF-34, M-23)

**Question.** Can the heater get power without being full? Does it stop by itself when its thermostat sticks?

**Set up now:** the same script. Tank empty, half full or full; heat always asked for, except where a probe or relay holds it off. Two designs: **one** water probe at the top of the tank with one relay, as electrical answered; and **two**, each with its own relay, in a row. No software in either.

**Set up later:** the drawing, with the real probe, relays, frost valve and drain; the heater maker's sheet with its own high-limit switch.

**Run**

1. The same command. Seven states: nothing broken, or one of six faults.
2. With the drawing: the frost valve opens while the heater is on; power lost and back with the tank half drained; scale or foam on a probe; the two probes shorted together by water in one plug.
3. Thermostat stuck on: temperature against time, up to the high-limit switch, then the relief valve. **A calculation only.** On real parts this is a guarded bench test by a professional, never done in the house.
4. Heating from 8 to 65 °C with every tap shut: pressure tank in order, without its filling, waterlogged, and **with the heater's zone valve shut**.

**Planted fault,** RAN: one probe that always says "wet". With one probe the table must show power into an empty tank, and does.

| Pass limit | From |
| --- | --- |
| No power with the tank empty or half full, server off; later ten out of ten on the bench | SAF-34 |
| The same with any one part stuck, or one cause that fools both probes (PROPOSED) | M-23 |
| 3.5 bar or less after heating from 8 to 65 °C with every tap shut; relief valve opens at 4 bar into a drain that can be seen | SAF-34 |
| Thermostat bridged: a separate cut-out, reset by hand, stops the heater at 90 °C or less; a valve for temperature and pressure, 99 °C, sized for full power, opens to the same drain that can be seen; water never above 99 °C, ten out of ten times | SAF-34, in review |

**Results of today:**

| Part broken | One probe and relay | Two in a row |
| --- | --- | --- |
| Nothing | right | right |
| Probe always says "wet" | **heats an empty tank** | right |
| Relay welded shut | **heats an empty tank** | right |
| Probe always says "dry", or relay stays open | cold water, no danger | the same |
| **One cause fools both probes:** scale, foam, water in a shared plug | heats an empty tank | **heats an empty tank** |
| **Thermostat welded, tank full** | **heats without limit** | **heats without limit** |

**So the proposal has three parts:** two probes of different kinds with their own cables, each with its own relay; a heat cut-out on the element itself, reset by hand; and a valve for temperature and pressure. The maker's own high-limit switch may do the second; its sheet must say so. Two relays also need a check that finds one welded shut, or the second is alone without anyone knowing (SAF-41).

| Pressure after heating from 8 to 65 °C, CALCULATED | |
| --- | --- |
| Pressure tank in order | 3.1 bar, passes |
| Its filling has fallen to 0 bar | **3.7 bar** |
| Waterlogged, 1 L of gas left | **4.3 bar: only the relief valve holds it** |
| **Heater's zone valve shut** | **No room at all: the relief valve must open at every heating** |

**The last row is a new mismatch, M-32.** The water diagram has the pressure tank before the zone valves and the heater behind them. Shutting that valve, by hand or on a leak, while the heater runs takes away its room to expand. The heater must be off whenever that valve is shut, or needs an expansion tank on its own side.

**Save also:** the table, the drawing's revision, the maker's sheet, temperature and pressure curves.

---

## H. Hot water in every mode (IT-05, SAF-12, M-20)

**Question.** Does the 15 L tank ever hold lukewarm water that people then shower in?

**Set up now:** the same script: tank as 15 layers of 1 L, 35 W of standing loss (ASSUMED), cold water at 18 °C, thermostat at the bottom set to 62 °C. Each day two 12 L showers at 40 °C one right after the other, and 14 sink draws of 1 L, one each hour from 7:30 to 20:30; or 15 of them at three meals. **Assumed and not in any design:** while blocked, the heater runs until all water is warm enough, whatever its thermostat says.

**The limit on `main`:** after **any** time below 55 °C the tank is heated to 60 °C before any water is drawn. **The rule in review, tested here:** when the coldest point stays below 55 °C for more than 2 hours, nobody showers until all of the water was at 60 °C or more for 60 minutes. A normal second shower must not set it off.

**Run**

1. The same command: a week of Home, Energy saver, load shedding at night, and three days without heater, with 750 W and 1,440 W.
2. Still to add: Arrival with water at 8 °C, Away with draining after 3 days, Winter, Maintenance, Emergency, Travel, and every change between modes.
3. Then with the real loss of the chosen tank, and with the thermostat where its maker puts it.

**Planted fault,** RAN: the rule switched off. The table must then show showers taken although the tank was below 55 °C for hours, and does.

| Pass limit | From |
| --- | --- |
| Stored hot water 60 °C or more; after any time below 55 °C heated to 60 °C before water is drawn, saving modes included | SAF-12 on `main` |
| Tank **set to** 60 °C or more, and the rule above in every mode; or 70 °C for 5 minutes | SAF-12, in review |
| A thermometer with a warning | SAF-12 |
| A normal second shower does not set it off; water at the tap within the scalding limit of SAF-18 all the while | SAF-12, in review |
| Two showers a day still possible in every mode that promises them (PROPOSED) | none yet |

**Results of today,** 14 showers asked for in the week, CALCULATED:

| Mode | Heater | Showers refused: sinks used hourly / hot side shut while blocked / sinks used at meals | Longest time with a coldest point below 55 °C |
| --- | --- | --- | --- |
| Home | 750 / 1,440 W | 0 | 0.8 / 0.2 h |
| Home, thermostat a third of the way up | both | 0 | 1.6 h; **2.1 h in the reviewer's finer model, which breaks the rule** |
| Energy saver, heating 11 to 15 h, showers at 7 | both | **14 / 14 / 14** | 20 h |
| Energy saver, heating 11 to 15 h, showers at 16 | both | **14** / 0 / 0 | 20 h |
| The same, showers at 17 / 17:30 / 18 | both | hot side shut: 0 / **7** / **14** | 20 h |
| Heater off from 18 to 6 h, showers at 7 | 750 W | **13 / 13 / 13** | 12 h |
| The same | 1,440 W | 7 / 7 / **13** | 12 h |
| No heater for three days | both | 6 / 6 / 6 | 69 h |

**Reading it**

1. **On `main` even Home fails:** the coldest point drops to about 20 °C at every shower, so nobody could shower second, or wash hands in between. The rule in review repairs that. Whether 2 hours is acceptable is for a water specialist.
2. **"Heater once a day" works only with showers right after heating:** within 2 hours of the first hot water drawn after the heater stops. Later the rule blocks them. By then the second shower can also turn cool.
3. **Sinks can hold the block.** Each litre lets cold water in and starts the 60 minutes again. Used at least hourly through all four hours of heating, the tank always stays locked; used at meals it is released. Shutting the hot side during the hold ends this, but **not with the heater's zone valve** (M-32): block the hot outlet behind the tank.
4. **The hold needs its own heating command.** With the thermostat alone and a tank losing 20% more, 10 to 14 of 14 showers are refused in Energy saver.
5. **70 °C is not possible with the example heater:** its top setting is 63 °C (SOURCED in the water report). Set to exactly 60 °C it may never have **all** water at 60; set it to about 62.
6. The thermostat must feel the bottom of the tank, where water stays cold longest.

**Save also:** temperature of each layer every minute, each refused shower, energy per day. **Later gate:** laboratory test after 14 days without use. The holding times are for a water specialist to confirm.

---

## Next procedures

Loss of heating (SAF-22), spills between power bay and dosing machine (IT-01), then the power-loss tests, once the load list is filled.
