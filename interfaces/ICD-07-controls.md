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
| Room unit running, fault | two contacts | Climate to controls | Cooling lost; heater waits (C) | Counts as cooling lost |
| Outside screens, position; wind | up/down, m/s | Climate to controls | Down before the heat, in for wind and travel (C) | Message; by hand |
| Carbon dioxide at the bed | ppm | Climate to controls | "Open the hand vent"; also sounds when fan 1 stops (C) | Own battery alarm (C) |
| Fresh-air fan turning | on/off, each fan | Climate to controls | Wakes people when it stops (C) | Counts as stopped |
| Refrigerant in the garden | % of limit | Climate to relays outside the garden; which design builds them is open | Garden unit and both lamp banks off; air fans, bed fan, sensor and alarm stay on; doorway fan starts (climate's answer, not reviewed) | **M-02** |
| Backup heater running | on/off | Climate to hood and shower fan | Fans blocked | **M-01** |
| Carbon monoxide | alarm contact | Own device to backup heater and both air fans | Heater off within 60 s (SAF-23), both fans to full, by relay too (C), **unless there is smoke** (M-28). Blind to slow leaks: **M-29** | Own battery alarm |
| Smoke | alarm contact | Own device to controls | Both air fans off **until a person resets them** (was 30 minutes); room unit off; it may return after 30 quiet minutes if both smoke alarms are silent and neither has failed. The bed supply fan stops too. Smoke wins over carbon monoxide; both alarms sound, everybody leaves. PROVISIONAL, **M-28** | Own battery alarm |
| Gas | alarm contact | Battery box detector to bay fan and alarm, wired | Bay fan on | Alarm |
| Load cells, departure contacts | kg, on/off | House to controls | Departure check (C) | Not ready to leave |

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
