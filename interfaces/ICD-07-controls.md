# ICD-07: control system with all others

**PROVISIONAL.** The control design (DEC-025) is not in the repository yet. What is marked C comes from that thread's working values on 2026-12-24 and must be checked against its report. Everything else is what the other designs ask for.

## Rules both sides follow

- Signals once a second; older than 10 s counts as lost (C).
- A lost signal is treated as the dangerous value. No side waits for the server to become safe.
- Protection that people depend on is wired or mechanical first. Software may only ask earlier, never replace it.
- No software may close a battery contactor (C, electrical agrees).
- Topic names as in the brief, for example `th01/water/zone2/leak`.

## Signals

| Signal | Unit, range | From, to | Used for | When lost or failed |
| --- | --- | --- | --- | --- |
| Main valve, open or shut | on/off | Controls to water | Leak, mode, salt, lamp fault | Shuts without power |
| Flow, pressure at the pump | 0 to 8 L/min, 0 to 4 bar | Water to controls | Leak: 38 s asked by water, 40 s found (C) | Main valve shuts |
| Tap switches | on/off, one per tap | Water to controls | Tells a leak from a tap | Tap counts as shut |
| One draw at most 25 L or 5 min | | Controls (C) | Leak hidden behind a tap. "Allow long draws", 30 minutes, for the first filling | Agreed, M-11 |
| Salt behind the filter | µS/cm | Water to controls | Nutrients in drinking water | Main valve shuts |
| Lamp fault UV-101 | on/off | Water to controls | Untreated water | Main valve shuts |
| Tank levels, 80% alarm, 90% stop of the waste tank (was 95%), **never of the acid rinse** | 0 to 100% | Water to controls | Grey: shower, basin. Waste: kitchen, toilet, **dosing drains** | Waste and grey count as full (C). Drinking and feed tank: counted as nothing yet, only a message |
| Fill meter on the shore water | L | Water to controls | Filling stops at the tank's size (C) | Filling by eye |
| Hot tank thermometer | °C | Water to controls | 60 °C kept, Legionella (C, M-20) | Counts as too cold: message |
| Pipe temperature | °C | Water to controls | Frost: warn and drain (C) | Counts as frost; the frost valves need no signal |
| Feeding permit `feed_permit` | dry contact, closed = may feed (C) | Controls to the level unit, which shows the machine full loops without it | 8 to 20 h, 33 L free in the waste tank (C) | **No feeding,** with an alarm. See "The level unit" |
| Emergency stop of the feed `doser` | on/off (C) | Controls, and a waste level switch by wire, to feed pump P-501 | Waste tank at 90% (was 95%) | Pump off, **eye rinse stays on**. The machine then waits for a person |
| Dosing state and alarms | text | Dosing machine to controls | Show and pass on | Only `GET /state` on its own computer. Alarm if silent |
| Loop level, litres arrived, pH, salt, temperature | %, L, 0 to 14, mS/cm, °C | Garden to the level unit and controls | When to feed; the machine checks that what it sent arrived | Unit shows full: no feeding, alarm. Sensors not chosen, **M-04, M-18** |
| Nutrient loop flow | on/off | Garden to controls | Loud alarm at once (C) | Counts as stopped |
| Charge of each half | 0 to 100% | Electrical to controls | Steps 45, 35, 25, 12% (C agrees) | Voltage relay: lamps by electrical, lamps **and** 120 V loads by controls (C), **M-26** |
| `inverter_a_ok`, `inverter_b_ok`, `contactor_a_closed`, `contactor_b_closed`, `tie_closed`, `shore_a` | on/off, A | Electrical to controls | Load choice, alarms | Counts as lost |
| `batt_v`, `batt_i`, `batt_t_min`, `batt_t_max` | V, A, °C | Electrical to controls | Warning before cooling stops | Alarm; charging already stops by thermostat |
| Room and garden temperature, humidity | °C, % | Climate to controls | Units, damper, heat alarm when cooling is lost or at 28 °C, "leave" at 30 °C, cold message at 8 °C (C) | Own contacts of the wall panel and of the climate controller sound the alarm without the server (C) |
| Room unit running, fault | two contacts | Climate to controls | Cooling or heating lost (C) | Counts as lost |
| Outside screens, position; wind | up/down, m/s | Climate to controls | Down before the heat, in for wind and travel (C) | Message; by hand |
| Carbon dioxide at the bed | ppm | Climate to controls | At 2,000 ppm "open a bed window wide" (SAF-14; the small hand vent is not enough, M-30); also sounds when fan 1 stops (C) | Own battery alarm at 2,000 ppm (C, setting still 2,500, N-25) |
| Fresh-air fan turning | on/off, each fan | Climate to controls | Wakes people when it stops (C) | Counts as stopped |
| Refrigerant in the garden | % of limit | Climate to relays outside the garden; which design builds them is open | See "Refrigerant leak" below. **Prepared, not switched on** | Counts as a fault: message, garden doors stay shut, doorway fan stays off (SAF-25). **M-02** |
| Carbon monoxide | alarm contact | Own device to both air fans | 10 ppm for an hour, or 9 over 8 hours, wakes everybody; 35 ppm within 60 s (SAF-23). **Source unknown: an engine outside, a fire or the battery. Everybody out.** Fans off with smoke **or battery gas** (M-28). Otherwise both fans to full, as decided for a burner in the house; **that burner is gone, and with an engine outside the fans may draw it in: climate decides again.** Not programmed: **M-29** | Own battery alarm |
| Smoke | alarm contact | Own device to controls | **Every fan that moves room air off until a person resets it** (SAF-14): both air fans, bed fan, dehumidifier, shower, doorway and wet-pad fan, **and the hood** (decided 2026-12-25, provisional until a fire engineer answers). Hob off. Both climate units off; **nothing comes back by itself:** a person resets after the release of SAF-45. (SAF-22 would allow a return after a single sensor's alarm, with two of three clear for 30 minutes and none rising; not planned.) The program brings the room unit back after 10 minutes, **which is wrong.** Smoke wins over carbon monoxide; everybody leaves. PROVISIONAL, **M-28, N-19, N-20** | Own battery alarm |
| Battery gas | alarm contacts from the pack and from the rooms | By wire to the alarms, the relays and the stop loops, then controls | **Every room fan off and everything that can spark or heat off:** climate units, dehumidifier, hob, electric heaters, preheater, water heater, lamps, dosing machine, warmers, charging, then inverters ([ICD-14](ICD-14-floor-battery.md), section 4). Everybody out. No fan at the battery until a fire engineer decides. **Not wired, N-42** | Counts as gas |
| One battery half off, cause not known | contact | Electrical to alarms, controls | Alarm at the bed too: **everybody out first.** Changing over to the other half comes after that and only keeps the house from freezing | Counts as off. **N-52** |
| Road contact | on/off | House to controls and fans | Both air fans, bed fan, both climate units off on the road. Today it reaches fan 1 only | Counts as driving: not ready, message. **N-40** |
| Load cells, departure contacts | kg, on/off | House to controls | Departure check (C) | Not ready to leave |

## Refrigerant leak

From climate's review, 2026-12-25. **Prepared, but not switched on until the maker or a refrigeration technician confirms it.** Until then a leak sounds "gas, get out" and people leave; that part does not wait. No part of the chain has been built or tested, and SAF-25 stays not met with it.

| Part | On a leak | Why |
| --- | --- | --- |
| People | **Out at once, entrance door left open;** by a bed window if the way past the garden is doubtful. No switch, plug or flame on the way | First line of defence |
| Both compressors | Off | May slow the leak. It does not stop it: the pressure stays in the pipes |
| Room unit's own fan | **On,** whichever unit leaks | Mixes the gas, so none lies on the floor |
| Garden unit's own fan | Off when the garden unit leaks | It would blow the gas out of the garden |
| Fresh-air fans 1 and 2 | On | Thin the gas |
| Bed fan, doorway fan | Off | They would carry the gas to the bed and between garden and rooms |
| Hob, electric heaters, preheater, dehumidifier, water heater, both lamp banks, **dosing machine** (electrical cuts its 24 V feed from outside; the machine stays unchanged; restart only by the check in [ICD-01](ICD-01-dosing-machine.md)) | Off, by relays outside the gas area | Could light it |
| Leak sensor and alarm | On | |

**Order with other alarms** (provisional): smoke or battery gas wins, then every fan that moves room air stops. **The old battery bay had a fan of its own that ran on battery gas; the pack under the floor has none** until a fire engineer decides (SAF-14 still points here for it). An unknown gas counts as battery gas for now. That also stops the fans that would thin out a real refrigerant leak: a question for the technician. After a leak nothing returns by itself, also not after a power cut: a person resets it once SAF-45 is met.

**Not settled, for climate, electrical and the technician:**

- **The control design says otherwise in one point:** its list (`reports/gate-1/controls-next.md`, 3.4) never cuts the bed fan on a leak. It follows climate's older answer and has to change if this table is confirmed.
- **Garden unit's fan when the room unit leaks:** climate has not said. If it may be off then too, one rule serves both leaks and the controls need not know which unit leaks.
- **The room unit has no leak sensor** in any design; the only one planned hangs in the garden.
- **Not in climate's list:** dehumidifier (a compressor with its own refrigerant), garden fans, hood, shower fan, UV lamps, pumps, sockets. Lamps come from the earlier answer to M-02 and are kept here.
- **In frost** everything that heats is off. People need the warm vehicle of SAF-43, and the water parts must drain by themselves (SAF-22).
- **The red switch stops the fans** too, so it is not for a leak. Its label: "Only for smoke or fire you see, or when somebody can't let go of a live part. Never for a smell, hissing or a gas alarm." (M-39).

## The level unit

Decided on 2026-12-24 for M-04, M-05, M-11 and M-24: a small unit between our level sensors and the unchanged dosing machine. Without the permit it shows full loops; with it, never more than 20 L of free room. The food thread designs it. Tried on the machine's own simulator with assumed loops (`sim/interfaces/`, SIMULATED):

| Built as | Result in 4 days |
| --- | --- |
| CUT: it cuts the level off at "20 L free" | From nearly empty loops one delivery each, then the machine sees a loop that did not rise, **raises an alarm and stops feeding it** |
| FLOW: it adds an offset, held from the first litre that arrives until 150 s after the last | Works, **except** when the permit ends in the 9 seconds between the start of a delivery and its first litre: then the same alarm, and that loop runs dry |
| **IDLE: the offset changes only while the machine says it is idle, and 150 s after the last litre** | Works in all five cases tried: at most 20 L each, no alarm, no start without a permit, also when the permit ends while mixing or as a delivery starts, and with arrival meters 0.02 L wrong |
| The same with loops entered as 50 L | **Never feeds,** without an alarm: the machine waits until 45% of the loop is free, and is never shown that |
| Permit by cutting feed pump P-501 | If a loop gets low at night the machine starts, finds no water and stops until a person comes. Begun at 20 h: no delivery in 4 days. Begun at 9 h: no stop |

**So:** use the IDLE rule, with the machine's own state from `GET /state`, and no feeding when that is silent; keep offset and hold through a power cut, because a restart in mid delivery gives the alarm too (reviewer's run); enter at most 44 L for each loop in the machine; pass on the litres that arrived as well, because the machine compares them; and the controls need their own alarm for "loop low, nothing delivered". `tests/test_dosing_unit.py` repeats these runs for the final design. **Not tried:** a feed tank that runs empty (the simulated supply never ends; the next batch can begin 25 s after the last), and real sensors.

## When the control system is down

| System | What it does alone |
| --- | --- |
| Water | Main valve shuts. It and each zone have a hand lever (SYS-007). The pump stops too (C): by hand only what the pressure tank holds, about 1.6 L, and the tank's own drain |
| Dosing machine | No permit, so it finishes its batch and begins no other. The wired waste level switch still stops P-501 |
| Climate | Units hold their last set point by their own thermostat; fans stay on; damper shuts in frost |
| Electrical | Converters, chargers and breakers work by themselves. The steps at 45, 35 and 25% do not happen; the voltage relay is the last step, **M-26** |
| Alarms | Heat, smoke, carbon monoxide and carbon dioxide alarms work alone (C) |
