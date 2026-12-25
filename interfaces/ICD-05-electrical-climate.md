# ICD-05: electrical and climate

Sources: `electronics/power/system.yaml`, `reports/gate-1/electrical.md`, `reports/gate-1/climate-units.md`, `backup-heat-extraction.md`. PROVISIONAL: `solar-safety.md`, `dark-days-and-damp.md`.

| Load | Climate side | Electrical side | Half, off at | State |
| --- | --- | --- | --- | --- |
| Room unit | 750 to 950 W, up to 1,100 W, 115 V, SOURCED | 1,000 W, 1,700 W start, ASSUMED | A, 25% | **M-14** |
| Garden unit | The same | 900 W, 1,500 W start, ASSUMED | B, 35% | **M-14** |
| Circuit | Own circuit, 17 A wiring | 12 AWG, 20 A breaker | | Agreed |
| Dehumidifier | 580 W, on a socket that can go to **either** inverter | 580 W, 3,600 W start, on panel B; the whole panel can be switched to A | B, 35% | **M-15** |
| Fresh-air fans | 15 L/s in every mode; 1.0 kWh/day, so 42 W | 15 W "on low" at the end | A and B, never | **M-03** |
| Doorway fan, refrigerant sensor | From the battery side | Not listed | none | **M-02, M-13** |
| Hood | 95 L/s | In a 100 W kitchen row | B, 25% | Agreed |
| Shower fan, garden fans, damper, coil pumps | Needed | Not listed | none | **M-13** |
| Lamps off on a refrigerant leak | Needed at once | Two lamp banks, one on each half; relays act on voltage only | A and B | **M-02** |
| Wet-pad fan at the bed | none | **Out of the design** (climate, 05:04 UTC): nobody shelters at the bed in heat | none | N-37 |
| Power bay | none | 71 L/s outdoor air, never from the rooms | | Agreed |
| Battery pack | Held at 8 to 10 °C by a warmer of its own ([ICD-14](ICD-14-floor-battery.md)) | Charging stops at 4 °C, back at 6; stops at 40 to 42 °C. **These switches stop the chargers only, never the battery contactors** | each half its own | **N-50, N-51** |

**The hob pauses the garden machines** through a relay (electrical). The climate model does not know this; minor for normal cooking.

## When one side fails

| Fault | Climate does | Electrical does |
| --- | --- | --- |
| Inverter A alone lost, its battery half alive | Until someone switches: garden doors open, doorway fan on, **only while the leak sensor is healthy and quiet** (SAF-25). After that the room unit runs again and the garden follows it | Panel A moved to inverter B by hand. The garden unit, dehumidifier and hob then stay off, **M-15** |
| Inverter B alone lost, its battery half alive | Room unit follows on, garden doors open (same condition), lamps down; no drying | Panel B moved to A by hand |
| **One battery half dark, or both, cause still unknown** | Cooling, heat and one or both fans lost. **Everybody out at once** (N-52); it may be a failing cell | Sirens on their two batteries, exit lights on a battery in each lamp (table in [ICD-14](ICD-14-floor-battery.md), section 4). **Nobody goes in to change over until the cause is known** |
| Red switch pressed by a person | Both halves dark. People are leaving for the reason they pressed it | The same. Started again by **one start button, inside** (project lead, 05:02 UTC) |
| Fan supply lost | One fan left. 7.5 L/s is accepted (SAF-14); the watts for it are unstated, **M-03** | The other 24 V supply carries on |
| Climate unit draws too much | none | Breaker or inverter opens; half's 120 V loads are lost |
