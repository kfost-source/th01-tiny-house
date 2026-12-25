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
| Backup heater | 20 to 40 W from its **own** 12 V battery, 240 s run-on | Charged from the house or truck; charger not in the load list | none | **M-13** |
| Power bay | none | 71 L/s outdoor air, never from the rooms | | Agreed |
| Battery box | 5 °C or more | Charging stops below 3 °C | | Agreed |

**The hob pauses the garden machines** through a relay (electrical). The climate model does not know this; minor for normal cooking.

## When one side fails

| Fault | Climate does | Electrical does |
| --- | --- | --- |
| Inverter A lost | Until someone switches: garden doors open, doorway fan on, **only while the leak sensor is healthy and quiet** (SAF-25). After that the room unit runs again and the garden follows it | Panel A moved to inverter B by hand. The garden unit, dehumidifier and hob then stay off, **M-15** |
| Inverter B lost | Room unit follows on, garden doors open (same condition), lamps down; no drying | Panel B moved to A by hand |
| Both, or red switch | Cooling lost: PROVISIONAL rule, alarm at once, leave at 30 °C or after 30 minutes. In frost the backup heater runs on its own battery | Alarm battery stays on |
| Fan supply lost | One fan left. 7.5 L/s is accepted (SAF-14); the watts for it are not stated, **M-03** | The other 24 V supply carries on |
| Climate unit draws too much | none | Breaker or inverter opens; half's 120 V loads are lost |
