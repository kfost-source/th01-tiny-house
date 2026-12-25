# Test plan for the connections, Gate 3

**DRAFT**, 2026-12-24. Run so far, all in part: IT-07 with assumed loops, IT-12 for the scheme, IT-16 as a table, IT-24 for dead pipes. See [first tests](first-tests.md) and [dead pipes](dead-pipes.md). It says how each connection (ICD-02 to ICD-07) and each safety point will be proven **by simulation or check**. Tests on real parts belong to a later gate and are only named. Trailer, body and positions are left out until the trailer is chosen; a test that needs them is marked **waits for the body**.

**Pass limits** come from the requirement named beside them. Where no requirement gives one, our own value is marked PROPOSED and needs its owner's yes.

**When:** *now* = the inputs exist; *answer* = an owner must settle a mismatch or choose a part first; *body* = waits for the body.

**Rules for every test:** a hand sum first, then the model; the model must catch at least one fault planted on purpose; result, version and input files are saved next to it; a pass on assumed inputs is written "passes with assumed inputs". A simulation pass never means "safe".

## Seven of the thirteen safety points

The other six are proven below: M-27 by IT-12, M-28 by IT-22, M-30 by IT-13, M-31 by IT-25, and M-29 by IT-02 and M-32 by IT-06 here. Written steps for the first five tests: [test procedures](test-procedures.md); for IT-03, IT-05 and IT-06: [part 2](test-procedures-2.md).

| Test | Proves | Check | Input needed | Tool | Pass | When |
| --- | --- | --- | --- | --- | --- | --- |
| **IT-01** | M-22, SAF-15, SAF-39: electrical bay and dosing machine apart | Overlap seen from above; where 8.9 L of stock or 4.5 L of acid runs on a sloping floor; where its vapour is led | New place for one of them, floor slope, tray | `interior/check.py`, later the FreeCAD clash check | No part of the bay above the machine's outline; no spill reaches the bay or the battery box; tray holds 110% of the largest bottle. 0.5 m or more between them (SAF-39) | body |
| **IT-02** | M-01, M-29, SAF-23: extraction never with the backup heater | (a) Truth table of the lock with every supply lost, every wire broken and every relay stuck, one at a time, the heater's 240 s run-on and a shut window with the hood included. (b) Pressure in the house with each allowed set of fans | (a) Drawing of the lock. (b) Leakage and volume of the body, fan curves | (a) Python table. (b) CONTAM | (a) Each fan locked out by hardware; a second way to stop the burner outside its electronics. Heater or its run-on together with a fan in no case; hood never with every window shut. At 10 ppm of carbon monoxide for an hour, and within 60 s at 35 ppm, the heater stops and people are woken; it stays locked until a person resets it at the heater. The 60 s come from the makers' data, then a test. (b) 5 Pa or less below outdoors | (a) answer, (b) body |
| **IT-03** | M-02, SAF-25: refrigerant leak | (a) Whole charge spread evenly in the closed garden, by hand. (b) Slow and fast leak with layers of heavy gas, all fans off. (c) If the answer is a sensor: the chain sensor, fan, both lamp banks off, with each part failed | Charge of the chosen unit, lower explosive limit and concentration limit **read in ASHRAE 34**, garden volume | (a) Hand sum. (b) Fire Dynamics Simulator. (c) Python table | 25% or less of the lower explosive limit **everywhere**, with every fan off, concentration limit kept, oxygen 19.5% or more. Leaving out the jet itself is PROPOSED, for the refrigeration technician. (c) cannot replace this limit unless SAF-25 is changed | (a) now: **about 39% closed, fails**; climate's two openings give 19 to 25% for a leak in 4 minutes, and 46% on the floor of the rooms in 1 minute (climate, after its review), which **fails**. (b) next, with the openings. **Later gate, on real parts:** a smoke or tracer gas test of the openings, and acceptance by a refrigeration technician |
| **IT-04** | M-16, SAF-15: no chlorine with acid | Search of every parts, cleaning and supplies list; review of the tank cleaning steps | Cleaning method chosen by water | Python search, then a chemical safety specialist | No chlorine product on any list **and none brought in by any cleaning step**; labels at the bay and the sink. If a chlorine day is kept, SAF-15 must be changed first, and the specialist accepts the rinsing of tank, pipes and waste tank | answer |
| **IT-05** | M-20, SAF-12: hot water in every mode | Tank temperature minute by minute through a week of each of the eight modes, with every change between modes, draws and layers in the tank | Heater size (M-09), control rule, heat loss | `sim/interfaces/gas_and_heater.py`, begun | SAF-12: set to 60 °C or more; when the coldest point stays below 55 °C for more than 2 h, no hot water at any tap before all of it was at 60 °C for 60 minutes or 70 °C for 5, saving modes included; a normal second shower does not set this off; a warning from the thermometer | answer |
| **IT-06** | M-23, M-32, SAF-34: heater never dry | Truth table: tank empty, half full, full, frost valve open; server off; each sensor and the heater's own relay stuck either way, one at a time | Drawing of the block | Python table | No power in any empty or half-full case, nor while a shut valve parts the heater from its pressure tank (M-32). One stuck part may not lead to heating dry (PROPOSED). Full tank, thermostat bridged: relief at 4 bar, cut-out at 90 °C, valve at 99 °C, each stuck in turn (procedure G). Later 10 of 10 on the bench | answer |
| **IT-07** | M-04: garden gets the right water | 30 days with the real loop sizes, sensors read right, then each sensor missing, stuck high and stuck low | Loops, sensors, pumps, and **a device outside the machine that shuts an outlet**: unchanged, the machine feeds by the clock when a sensor is lost and cannot pass | Dosing machine's own simulator with that device modelled around it, `sim/interfaces/` | Delivered within 10% of the plants' use; no loop above 95% or below 30%; a lost sensor stops feeding that loop and sounds within 60 s (all PROPOSED) | answer. Run today with assumed loops and no sensors: **fails, 121 L/day** |

## ICD-02: water, garden and dosing machine

| Test | Proves | Check | Input needed | Tool | Pass | When |
| --- | --- | --- | --- | --- | --- | --- |
| **IT-08** | M-11: feed line and feed tank | Pressure and flow at the machine's inlet with a clean and a clogged filter; level of the feed tank through the largest delivery | Pump P-501, filter, loop size, pipe length as a range | WNTR for flow and pressure; a separate tank sum for the feed tank, because the dosing simulator always assumes 8 L/min | 5.5 L/min or more (5 needed, 10% spare PROPOSED), 0.28 bar or more at the inlet valve; tank never empty in a batch | answer |
| **IT-09** | M-05, M-12: waste tank | Power lost at every step of a batch, with the waste tank from empty to 95%; one month of normal use with cleaning; then the level switch stuck, and the controllers off | Level switch, P-501 cut-off, rinse volumes | Dosing simulator, joined to the tank sums of `sim/water/` | Not one litre over the rim; alarm at 80% comes a day before the stop (PROPOSED) | answer |
| **IT-10** | M-10: changing hardness | 30 days of coil water topped up with tap water of 0.5 to 2.5 meq/L; pH and salt in the loops | Mixing rule, five typical tap waters | Dosing simulator for the alarm; PHREEQC for pH, because the simulator's loop pH is a fixed 6.1 | No stop by the "water changed" alarm; pH within the crop plan's range | answer |
| **IT-11** | M-17, M-25, SAF-13: age of coil water, and Away | Hour by hour, catch against use, for each study city and month | Hourly catch from the house model, drain rule, longest time away | `sim/moisture/house.py` output with a small Python tank model | Water used or drained within 24 h; loops above 30% (PROPOSED) for the stated time away | answer |
| **IT-12** | M-27, SAF-11: nothing gets back into drinking water | Fault table for each open drop: overflow blocked, valve stuck open, level switch stuck, alone and in pairs; then the flooded drops as pipes in the scheme; suction in the pipes | Pipe bores, overflow sizes | `interfaces/first_tests.py`; WNTR for suction. The checker alone proves nothing here: it treats every open drop as intact | No single fault gives a wet path to a tap; pairs are listed; every drop 25 mm or more and twice the bore. Dye and laboratory tests stay open | now for the scheme, once written; answer for sizes |
| **IT-24** | SAF-12: cold water stays cold | Tank and pipe temperature through the hottest week in each study city; list of dead pipes; 3 days without use | Place and insulation of tank and pipes, body | Python heat balance with the house model | 25 °C or less, or the alarm after 24 h; no dead pipe longer than 1 m; flush after 3 days | dead pipes: now. Rest: body |

## ICD-03: climate, water and garden

| Test | Proves | Check | Input needed | Tool | Pass | When |
| --- | --- | --- | --- | --- | --- | --- |
| **IT-13** | M-03, M-30, SAF-14: air at night | Two people asleep for 8 h, both fans, then one stopped, bed curtain open and shut | Fan curve with watts, ducts, body volume and leakage | CONTAM | Carbon dioxide at the pillow 1,500 ppm or less; with one fan stopped 1,800 or less and 7.5 L/s or more to the bed; alarm at 2,000; a stopped fan sounds an alarm; 10 L/s or more to the bed space in normal running. All fans off: with a bed window opened wide at the alarm the meter falls below 1,500 ppm | Fan data: answer. Rest: body |
| **IT-14** | M-15, SYS-004: humidity, also with one machine lost | Year in five cities; then one inverter, one climate unit or the dehumidifier lost for 3 days | New load rule, body | `sim/moisture/house.py` for the machines; EnergyPlus for living and sleeping zone apart, because `house.py` has one room zone | 95% of hours in the band; for the 3 days a stated limit, to be set by climate | body |
| **IT-25** | M-31, SAF-21, SAF-22: cooling or all power lost | Cooling lost at noon and at midnight in the hottest July days; all power lost at -37 °C; damper, frost heaters and backup heater each failed as well | Body, outside screens, backup heater sized again | `sim/moisture/house.py`, cross-check in EnergyPlus | Sleeping area 35 °C or less, and 26 °C wet-bulb or less, for 24 h, and other rooms at most 3 °C above outdoors; first alarm when cooling is lost or at 28 °C, second at 30 °C, also after any one other failure. In the cold 18 °C in the room and above 0 °C at every water part for 24 h untouched and 72 h with refilling, alarm at 4 °C; heat returns after any one failure, but never the burner after a carbon monoxide alarm; with the burner locked out or dead in such cold, 10 °C or more in the rooms for 60 minutes, long enough to have left within 2 h, and nobody asleep there when the forecast low is under -20 °C except on shore power with two fixed heaters tried that evening (SYS-006); drinking pipes, heater and pump drain by themselves before any part reaches 0 °C; damper shuts by itself below 2 °C | body |
| **IT-15** | M-18: nutrient water temperature | Loop water through the hottest and the coldest week | Loop volumes, pump heat, lamp heat, garden air | Python heat balance, inputs from the house model | 18 to 22 °C, or the owner's reason for another band | answer |

## ICD-04: electrical and water

| Test | Proves | Check | Input needed | Tool | Pass | When |
| --- | --- | --- | --- | --- | --- | --- |
| **IT-16** | M-06, M-07, M-19, M-26, SYS-006, SYS-007: which loads survive | For every single supply lost, every charge step and every mode: tap water, main valve, nutrient pumps, fans, escape lights, alarms | Load list with half, step and mode for each load; today it has no modes and one shared pump row | Python table from `electronics/power/system.yaml` | Water shut off by itself on a leak; tap water back within 60 s by hand after any single loss (PROPOSED); drinking pump on until the last step; nutrient pumps back within 60 minutes after any single loss (PROPOSED); in Travel the chosen garden pump and no other. SYS-006 for every row of `safety/fmea.csv`: 10 lux on both ways out for 90 minutes, alarms sound, 7.5 L/s of fresh air; if a person must let it in, an alarm wakes sleepers first | In part now, **expected to fail on M-06 and M-07**; whole after the answer |
| **IT-17** | M-21, SYS-009: leaks | 0.5 L/min at the end of every zone: taps shut, tap running, server off, power lost. Leak before the main valve and at the tank; 0.5 L into each pan | Number of zones, control rules | Control system's simulated house with `sim/water/` | Flow stopped 60 s later, every time; pans sound and shut within 60 s. Behind an open tap 5 L or less may leave. **Two likely failures against the 60 s:** a hidden leak behind a running tap can take 5 minutes, about 2.5 L (control thread's notes), and with power lost the 1.6 L in the pressure tank, behind the main valve, can feed a leak for about 190 s | after the control design is merged |

## ICD-05: electrical and climate

| Test | Proves | Check | Input needed | Tool | Pass | When |
| --- | --- | --- | --- | --- | --- | --- |
| **IT-18** | M-08, M-09, M-13, M-14: power by the minute | One hot, one cold and one cooking day, all loads by the minute, each half, each inverter, each 24 V supply; then one inverter lost | Full load list with watts, starts and hours | `electronics/power/size.py`, extended by a day profile; motor starts as a separate worst-case sum | Inverter at or below its rating for the bay temperature (1,940 W in the hottest bay), start at or below 5,500 W; 24 V supply at or below 380 W | answer |
| **IT-19** | M-07, M-13, SYS-003: 72 hours without sun | Average day of each month in five cities, battery aged to 80% | Full load list, body | `electronics/power/size.py` with the house model, **extended to switch off every load at its step**; today it does so for the lamps only | Never below 20% charge; water, fridge, fresh air, alarms and lights never stop; rooms 16 to 30 °C | answer and body |

## ICD-06: electrical, garden and dosing machine

| Test | Proves | Check | Input needed | Tool | Pass | When |
| --- | --- | --- | --- | --- | --- | --- |
| **IT-20** | M-08: supply dips and planned switch-off | Voltage at the machine while each pump on that supply starts; then shedding asked for at every step of a batch | Converter's overload behaviour, pump start currents, cable | OpenModelica; dosing simulator for the batch | 22.0 V or more at the machine; a planned switch-off never cuts a running batch | answer |
| **IT-21** | M-24, SYS-010: night noise | Sum of all sources at the pillow; hours in which the machine may start | Sound power of each machine, walls and distances | Python noise sum | 30 dBA or less each hour from 22 to 6; no batch in those hours | Hours: answer. Level: body |

## ICD-07: controls with all others

| Test | Proves | Check | Input needed | Tool | Pass | When |
| --- | --- | --- | --- | --- | --- | --- |
| **IT-22** | M-28; every signal of ICD-07 | Each signal lost, stuck, late and wrong, one at a time, in every mode | Control design, final signal list | Control system's simulated house; Renode once there is firmware | The action in ICD-07 follows within its time, at most 60 s for safety; no single wrong signal silences an alarm | after the control design is merged |
| **IT-23** | SYS-006, SYS-007, SYS-008: controllers and server off | 30 days without server, then without any controller | The same, list of hand controls | Control system's simulated house, then review line by line | Every safety action still happens; every automatic function has a hand way, safety ones in 60 s or less | after the control design is merged |

## Owner's handbook with all others

| Test | Proves | Check | Input needed | Tool | Pass | When |
| --- | --- | --- | --- | --- | --- | --- |
| **IT-26** | M-33, M-34, M-35, M-36, M-37, M-38, M-39, M-40, M-41, M-42, M-43, M-44, M-45, M-46, M-47, M-48, M-49, M-50, M-51, M-52, M-53, M-54, M-55, M-56, M-57, M-58 | Walk through every card and routine in `handbook/`, one step at a time: does the thing named exist, can one person reach it in time, does any other text say otherwise? Then the same with two faults at once | Answers of the owners, final layout | Table first; control system's simulated house; a trial with people in a mock-up comes later | No step without a rule and a part; no two texts disagree; no † left | table: now; rest after the trailer choice |

## Order of work

1. **Now, without waiting:** IT-16 in part, IT-12 for the scheme, the list of dead pipes in IT-24, IT-03 (a) with the limits read in the standard.
2. **After the owners' answers,** in this order: IT-02 (a), IT-06, IT-05, IT-04, IT-07, then IT-18 with IT-20, then the water tests.
3. **After the control design is merged:** IT-17, IT-22, IT-23.
4. **After the trailer choice:** IT-01, IT-02 (b), IT-13, IT-14, IT-19, IT-21, IT-24, IT-25.

The most useful single input is the **full load list** (M-13): IT-16, IT-18, IT-19 and IT-20 all need it.

## What this plan cannot prove

- Laboratory tests of water, a real gas leak, a real cut of power in a batch, and noise in the real house stay open for the test gate.
- The dosing machine's simulator is that project's own model of itself, never compared with a real machine.
- The final word on fire, refrigerant, chemicals, water germs and electricity belongs to a specialist in each.
- **Which safety rule has no test here:** [safety-coverage.md](safety-coverage.md).
- Limits of IT-02, IT-05, IT-06, IT-13, IT-16 and IT-25 were brought up to the safety rules on 2026-12-25 (SAF-12, 14, 21, 22, 23, 34, SYS-006); nothing has been run against them, and no second person has checked them.
- **Checked** by a separate reviewer: 14 findings on the plan and on `check.py`, all acted on. The corrections were not reviewed again.
