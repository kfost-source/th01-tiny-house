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
| One draw at most 25 L or 5 min | | Controls (C) | Leak hidden behind a tap | **M-11,** feed tank top-up |
| Salt behind the filter | µS/cm | Water to controls | Nutrients in drinking water | Main valve shuts |
| Lamp fault UV-101 | on/off | Water to controls | Untreated water | Main valve shuts |
| Tank levels, 80% alarm, 95% stop | 0 to 100% | Water to controls | Grey: shower, basin. Waste: kitchen, toilet, **dosing drains** | Tank counts as full |
| Hold, and night quiet | on/off | Controls to dosing machine | Waste tank full, power going, night | **No signal input for it, M-05, M-24.** Cutting feed pump P-501 stops new water |
| Dosing state and alarms | text | Dosing machine to controls | Show and pass on | Only `GET /state` on its own computer. Alarm if silent |
| Loop level, pH, salt, temperature | %, 0 to 14, mS/cm, °C | Garden to dosing machine and controls | When to feed | **No owner, M-04, M-18** |
| Nutrient loop flow | on/off | Garden to controls | Loud alarm at once (C) | Counts as stopped |
| Charge of each half | 0 to 100% | Electrical to controls | Steps 45, 35, 25, 12% (C agrees) | Shed by voltage relay (lamps only) |
| `inverter_a_ok`, `inverter_b_ok`, `contactor_a_closed`, `contactor_b_closed`, `tie_closed`, `shore_a` | on/off, A | Electrical to controls | Load choice, alarms | Counts as lost |
| `batt_v`, `batt_i`, `batt_t_min`, `batt_t_max` | V, A, °C | Electrical to controls | Warning before cooling stops | Alarm; charging already stops by thermostat |
| Room and garden temperature, humidity | °C, % | Climate to controls | Units, damper, heat alarm at 28 and 30 °C (C) | Heat alarm works without controllers (C) |
| Carbon dioxide at the bed | ppm | Climate to controls | "Open the hand vent" (C) | Own battery alarm (C) |
| Fresh-air fan turning | on/off, each fan | Climate to controls | Wakes people when it stops (C) | Counts as stopped |
| Refrigerant in the garden | % of limit | Climate to **nobody** | Lamps off, fan on, doors open | **M-02** |
| Backup heater running | on/off | Climate to hood and shower fan | Fans blocked | **M-01** |
| Carbon monoxide | alarm | Own device to backup heater | Heater off within 60 s | Off within 60 s, SAF-23 |

## When the control system is down

| System | What it does alone |
| --- | --- |
| Water | Main valve shuts. It and each zone have a hand lever (SYS-007). Whether the pump then still runs is **not stated** |
| Dosing machine | Goes on by itself, also with a full waste tank |
| Climate | Units hold their last set point by their own thermostat; fans stay on; damper shuts in frost |
| Electrical | Converters, chargers and breakers work by themselves. Loads are **not** shed at 45, 35 and 25% |
| Alarms | Heat, smoke, carbon monoxide and carbon dioxide alarms work alone (C) |
