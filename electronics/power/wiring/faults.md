<!-- written by wiring.py, do not edit -->
# One fault at a time

SIMULATED by `electronics/power/wiring.py` on the plan as written: 204 lines, 122 relays and contactors, 713 contacts, both halves and both boards. Timers count as finished. **It checks the plan, not a real house.**

| What happens | All parts well | One wire broken | One contact stuck closed, and what then still runs | One relay stuck in, and what then still runs | One whole sensor or switch says "well" for ever |
| --- | --- | --- | --- | --- | --- |
| **Main switch off** | as planned | nothing | nothing | nothing | MAIN: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DRYER, EXCHANGER, GARDENFAN, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, PREHEATER, ROOMUNIT, SHOREA, SHOREB, SOLARA, SOLARB, SPAREFAN, STRIPSA, STRIPSB, TRUCKCHARGE, WARMA, WARMB, WATERHEATER, supply BUSA, supply BUSB, supply SH |
| **Red switch off** | as planned | nothing | nothing | nothing | RED: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DRYER, EXCHANGER, GARDENFAN, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, PREHEATER, ROOMUNIT, SHOREA, SHOREB, SOLARA, SOLARB, SPAREFAN, STRIPSA, STRIPSB, TRUCKCHARGE, WARMA, WARMB, WATERHEATER, supply BUSA, supply BUSB, supply SH |
| **Battery gas** | as planned | nothing | nothing | nothing | nothing |
| **Refrigerant** | as planned | nothing | nothing | nothing | RGR: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DOSING, DRYER, GARDENFAN, GARDENPUMPS, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, NO SOUND, PREHEATER, ROOMUNIT, STRIPSA, STRIPSB, UVLAMP, WATERHEATER, WATERPUMP |
| **Gas fan without air** | as planned | nothing | nothing | nothing | nothing |
| **Smoke** | as planned | nothing | nothing | nothing | nothing |
| **Carbon monoxide** | as planned | nothing | nothing | nothing | nothing |
| **On the road** | as planned | nothing | nothing | nothing | PARK: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DOSING, DRYER, EXCHANGER, GARDENFAN, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, PREHEATER, ROOMUNIT, SPAREFAN, STRIPSA, STRIPSB, UVLAMP, WATERHEATER, WATERPUMP, XV101+XV102, XVIN |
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
| Small relay with linked contacts, 3 make + 1 break or 2 + 2, Elesta SIR 4 sensitive, full coil power (coil S; weight with holder A) | 58 | 3.5 | 18.7 | 15.8 | 17.3 |
| Sealed contactor Gigavac GV200, 48 V, about 2 W held (S), with own contact | 12 | 4.6 | 12.0 | 12.0 | 4.0 |
| The same with six contacts, Elesta SIR 6 sensitive | 42 | 2.7 | 20.0 | 20.0 | 20.0 |
| Contactor inside the maker's box: counted with the battery | 2 | 0.0 | 0.0 | 0.0 | 0.0 |
| Contactor Eaton DILM25-01(RDC24), 24 V, 0.9 W held (S) | 19 | 10.1 | 16.2 | 0.9 | 6.3 |
| Real off-delay timer, 0.5 s or 10 s, lets go late without power (A, none chosen) | 6 | 0.5 | 3.6 | 3.6 | 3.6 |
| Half of a mechanically locked pair of the same make (weight and 0.9 W: A) | 4 | 2.2 | 1.8 | 1.8 | 1.8 |
| **Together** | 143 | 23.6 | 72 | 54 | 53 |
