<!-- written by wiring.py, do not edit -->
# One fault at a time

SIMULATED by `electronics/power/wiring.py` on the plan as written: 179 lines, 108 relays and contactors, 557 contacts, both halves and both boards. Timers count as finished. **It checks the plan, not a real house.**

| What happens | All parts well | One wire broken | One contact stuck closed, and what then still runs | One relay stuck in, and what then still runs | One whole sensor or switch says "well" for ever |
| --- | --- | --- | --- | --- | --- |
| **Main switch off** | as planned | nothing | nothing | nothing | MAIN: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DRYER, EXCHANGER, GARDENFAN, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, PREHEATER, ROOMUNIT, SHOREA, SHOREB, SOLARA, SOLARB, SPAREFAN, STRIPSA, STRIPSB, TRUCKCHARGE, WARMA, WARMB, WATERHEATER, supply BUSA, supply BUSB, supply SH |
| **Red switch off** | as planned | nothing | nothing | nothing | RED: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DRYER, EXCHANGER, GARDENFAN, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, PREHEATER, ROOMUNIT, SHOREA, SHOREB, SOLARA, SOLARB, SPAREFAN, STRIPSA, STRIPSB, TRUCKCHARGE, WARMA, WARMB, WATERHEATER, supply BUSA, supply BUSB, supply SH |
| **Battery gas** | as planned | nothing | nothing | nothing | nothing |
| **Refrigerant** | as planned | nothing | nothing | nothing | RGR: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DOSING, DRYER, GARDENFAN, GARDENPUMPS, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, NO SOUND, PREHEATER, ROOMUNIT, STRIPSA, STRIPSB, WATERHEATER |
| **Smoke** | as planned | nothing | nothing | nothing | nothing |
| **Carbon monoxide** | as planned | nothing | nothing | nothing | nothing |
| **On the road** | as planned | nothing | nothing | nothing | PARK: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DOSING, DRYER, EXCHANGER, GARDENFAN, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, PREHEATER, ROOMUNIT, SPAREFAN, STRIPSA, STRIPSB, WATERHEATER, WATERPUMP, XV101+XV102, XVIN |
| **Frame live** | as planned | nothing | nothing | nothing | nothing |
| **Battery case too cold** | as planned | nothing | nothing | nothing | nothing |
| **Cells frozen, case warm** | as planned | nothing | nothing | nothing | nothing |
| **Battery too hot** | as planned | nothing | nothing | nothing | nothing |
| **Lamp switch at the bed** | as planned | nothing | BEDL.A in line 602A: BARSA, STRIPSA; BEDL.B in line 602B: BARSB, STRIPSB; KL2A in line 603A: STRIPSA; KL2B in line 603B: STRIPSB; KL4A in line 604A: BARSA; KL4B in line 604B: BARSB | KL2A: STRIPSA; KL2B: STRIPSB; KL4A: BARSA; KL4B: BARSB | BEDL: BARSA, BARSB, STRIPSA, STRIPSB |
| **Floor wet** | as planned | nothing | nothing | nothing | FLOOR: WATERPUMP, XV101+XV102, XVIN |
| **Fire outside** | as planned | nothing | nothing | nothing | nothing |

**Single faults that stop all fresh air by themselves** (danger comes first, so a broken wire in the alarm chain stops the fans; 'fresh air stopped' must then wake people): line 112; line 427; line 428; line 429; line 430; line 431; line 432; line 433; line 439; line 402; line 403; line 408; line 409; line 410; line 411; line 412; line 413; line 414; line 415; line 8091; line 8092; frozen ARST.

## Relays and contactors

| Part | Number | kg | W held, day on a post | W held, off the grid, room unit only | W held, night on battery, both units |
| --- | --- | --- | --- | --- | --- |
| Small relay or timer, four linked contacts, on a rail (A, 0.2 to 0.5 W) | 95 | 5.7 | 27.9 | 25.5 | 26.7 |
| Sealed contactor Gigavac GV200, 48 V, about 2 W held (S), with own contact | 12 | 4.6 | 12.0 | 12.0 | 12.0 |
| Contactor inside the maker's box: counted with the battery | 2 | 0.0 | 0.0 | 0.0 | 0.0 |
| Contactor Schneider LC1D25BL, 24 V (S) | 19 | 10.1 | 43.2 | 2.4 | 16.8 |
| Half of a mechanically locked pair, LC2D25 with the same coil (weight S, 2.4 W coil A) | 4 | 2.2 | 4.8 | 4.8 | 4.8 |
| **Together** | 132 | 22.6 | 88 | 45 | 60 |
