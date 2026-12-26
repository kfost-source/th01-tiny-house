# ICD-04: electrical and water

Sources: `electronics/power/system.yaml`, `reports/gate-1/electrical.md` (DEC-024), `reports/gate-1/water-system.md` (DEC-023), `sim/water/`. The electrical design is merged; its solar safety addition is PROVISIONAL.

**Supplies:** 24 V DC from one 380 W converter on each battery half (24.2 V), 120 V AC from one inverter on each half (2,200 W when hot), 48 V DC for frost heaters. The minus of the 24 V supply is earthed at one point.

| Load | Water side | Electrical side | Half, off at | State |
| --- | --- | --- | --- | --- |
| Drinking pump P-101 | 38 to 57 W, SIMULATED; 24 V type, curve read for the 12 V type | Inside "garden and water pumps", 60 W, 200 W peak, ASSUMED | B, 35% | **M-06, M-07** |
| Main valve XV-101 | Shuts without power | 10 W, 20 W peak | A, never | **M-06** |
| Lamps UV-101 | Up to 28 W while water flows, SOURCED | Not listed | none | **M-13** |
| Flush pump P-402 | About 157 W by hand sum at 25% efficiency, still to be chosen | Inside the same 60 W row | B, 35% | **M-08** |
| Garden feed P-501, UV-501 | 5 L/min, still to be chosen | Same row, not named | B, 35% | **M-13** |
| House valve XV-102 and top-up valves (no zones any more, plumbing, c948da8) | Top-ups shut without power; XV-102 as in plumbing's report | Not listed | none | **M-13** |
| Water heater E-101 | **1,440 W**, 15 L, SOURCED | **750 W**, ASSUMED | A, 25% | **M-09** |
| Loop pump and loop heater (locked off) | 70 W and 1,700 W, CALCULATED | Not listed | none | **M-13** |
| Frost heaters | See ICD-03 | 190 W, both halves, 48 V | never | Energy under review |
| Hot water a day | 1.7 kWh; 2.2 with the loop | 1.7 | | Agreed, loop left out |

**Earthing and wet places:** 120 V loads sit on ground-fault breakers. Steel or copper water parts join the house earth. No water part over the power bay or battery (HZ-23).

## When one side fails

| Fault | Water does | Electrical does |
| --- | --- | --- |
| Half A lost | Main valve shuts: **no water.** Hot water off | Half B carries on |
| Half B lost | Pump has no supply: **no water,** although the electrical table says it still runs | Half A carries on |
| All power lost | Main valve shuts, feed top-up shuts, nothing pumps. Tank drain by hand gives drinking water | none |
| Leak at an electrical part | Main valve shut within 60 s asked (SAF and SYS-009) | Ground-fault breaker opens |
| Heater dry | Must get no power until full, also with the server off (SAF-34). **No device in any design, M-23** | Its own thermostat only |
| Room unit runs hard | Heater must wait | Asks for it: 2,050 W against 1,940 W from an inverter in the hottest bay. The device is not named, **M-14** |
