# ICD-06: electrical with garden and dosing machine

Sources: `electronics/power/system.yaml`, `reports/gate-1/electrical.md`, ICD-01, dosing machine 3.11.0 (`v3_requirements.csv`, `v3/README.md`), `sim/interfaces/dosing_cases.csv`.

## Dosing machine

| Item | Dosing side | Electrical side | State |
| --- | --- | --- | --- |
| Voltage | Runs from 21 to 30 V, no new batch below 22 V, cuts off at 19.8 V, back at 20.8 V. SOURCED | 24.2 V, 1.0% lost in the cable | Agreed while the supply is not overloaded |
| Power | 36 W average, 237 W peak, asks for a **338 W** supply, 30% spare included. SOURCED | 380 W converter shared with pumps, refrigerator, fan and lights | **M-08** |
| Fuse, cable | Own fuse near the source | 15 A, 10 AWG, 9.8 A | Agreed |
| Half, off at | Must not lose power in a batch | B, off at 35% | **M-05, M-07** |
| Place | Holds sulfuric acid and nitrate salts in use | Inverters and controllers in a closed bay right above it (PROVISIONAL) | **M-22** |
| Noise | 55 dBA target, no night setting found | none | M-24: feeding from 8 to 20 h (PROVISIONAL) |
| Data cable | USB, screen computer on its own supply | Isolate every data link to 48 V equipment | Open |

**Loses power in a batch:** all valves close, it waits for a person, then drains 16 to 23 L for a 20 L delivery, 26 to 33 L for a 29 L one (SIMULATED). So "off at 35%" must mean "finish the batch, then off".

## Garden

| Load | Garden side | Electrical side | Half, off at | State |
| --- | --- | --- | --- | --- |
| Lamps | 16 h a day, day and night split set by the crop | 760 W, 48 V, two banks, 40 and 60% | A and B, half at 45%, off at 35% | Agreed |
| Lamps, last step | none | Voltage relay, off at 49.6 V, on at 53.0 V, ASSUMED | | Agreed |
| Nutrient loop pumps | Three, must run all day; not sized | Inside "garden and water pumps" | B, 35% | **M-07** |
| Air movement in the garden | Needed | Not listed | none | **M-13** |
| Nutrient water cooling or heating | 18 to 22 °C | Not listed | none | **M-18** |

## When one side fails

| Fault | Garden and dosing do | Electrical does |
| --- | --- | --- |
| Half B lost | Machine and all nutrient pumps stop; 1 to 4 h before film crops wilt (ASSUMED) | Its paper says: water by hand. A plug-in link to A can be moved |
| 24 V supply overloaded | Voltage falls, machine stops in mid batch | Still to be studied |
| Nutrient water on 24 V parts | Pan sensor | Its own fuse opens; the 24 V minus is earthed at the bar |
