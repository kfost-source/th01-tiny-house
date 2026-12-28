# ICD-06: electrical with garden and dosing machine

**Brought up to main c2ab1f71 on 2026-12-28** (DEC-057, 068, 069, 076, 077). Sources: `electronics/power/wiring.yaml`, `reports/gate-3/wiring-one-supply.md`, `garden-open-points.md`, `garden-draft12.md`, ICD-01, dosing machine 3.11.0, `sim/interfaces/dosing_cases.csv`.

## Dosing machine

| Item | Dosing side | Electrical side | State |
| --- | --- | --- | --- |
| Voltage | Runs from 21 to 30 V, no new batch below 22 V, cuts off at 19.8 V, back at 20.8 V. SOURCED | 24.0 V on supply B, 1.0% lost in the cable | Agreed |
| Power | 36 W average, 237 W peak, asks for a **338 W** supply, 30% spare included. SOURCED | Converter of 20 A on B, shared; 19.5 A in the worst minute | M-08 settled on paper: B carries it, and the machine rests while supply A is gone |
| Fuse, cable | Own fuse near the source | 15 A, 10 AWG, 9.8 A | Agreed |
| Off at | Must keep its power through a batch | 35% charge; watch KVA when A is gone, back after 30 minutes | "Finish the batch, then off" for the charge step (M-05, M-07). **KVA cuts at once,** and a person looks before it goes on |
| Place | Holds sulfuric acid and nitrate salts in use | Sun side, x 3,206 to 4,203; the inverters stand in the power bay, off to the front | M-22 settled in floor plan 5 |
| Noise | 55 dBA target, no night setting found | none | M-24: feeding from 8 to 20 h |
| Data cable | USB, screen computer on its own supply | Isolate every data link to 48 V equipment | Open |

**Loses power in a batch:** all valves close, it waits for a person, then drains 16 to 23 L for a 20 L delivery, 26 to 33 L for a 29 L one (SIMULATED), into its own can of 16 L (DEC-057).

## Garden

| Load | Garden side | Electrical side | Supply, off at | State |
| --- | --- | --- | --- | --- |
| Lamps | 400 W over trays and vines, all on **28 V**, because they hang near the rinse bag; 16 h a day | Two banks behind converters from 48 V | A and B, half at 45%, off at 35% | `system.yaml` still says 760 W: Electrical |
| Lamps, ways to stop | 30 °C in the garden by two switches; dark from 22 to 6 h | Two clocks and a hand switch at the bed | | N-04: drawn, trial to come |
| Loop pumps, three | Shelves and sun wall in pulses; root trays | 55 W, 120 start, with feed pump and lamp | B; a quarter of the time below 35%, off at 12% | M-07: may plants stand a quarter of the time? Garden |
| Leak tape under the garden | A wet or cut tape stops all loop pumps and feed valves | Tape in their common wire, change-over contact with timer | | **No loop runs before that is built and tried** |
| Feed pump P-501, lamp UV-501, valve XV-104 | Rear corner over the water pumps | On relays KSPK1 and KSPK2 | B, 24 V | Agreed (DEC-076, DEC-077) |
| Nutrient water, 18 to 22 °C | No chiller; the garden is cooled to 24 °C when the water passes 24 (DEC-032) | none | | M-18: climate sets that value |

## When one side fails

| Fault | Garden and dosing do | Electrical does |
| --- | --- | --- |
| Half B lost | Machine and all nutrient pumps stop; 1 to 4 h before film crops wilt (ASSUMED) | Water by hand |
| Supply A lost | Machine rests, garden pumps run on | B carries the shared bar |
| Refrigerant warning at 3% | Machine, lamps, pumps and feed off together | Same two relays |
| Nutrient water on 24 V parts | Leak tape | Its own fuse opens; the 24 V minus is earthed at the bar |
