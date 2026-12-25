<!-- written by wiring.py, do not edit -->
# One fault at a time

SIMULATED by `electronics/power/wiring.py` on the plan as written: 244 lines, 152 relays and contactors, 963 contacts, both halves and both boards. Timers count as finished. **It checks the plan, not a real house.**

| What happens | All parts well | One wire broken | One contact stuck closed, and what then still runs | One relay stuck in, and what then still runs | One whole sensor or switch says "well" for ever |
| --- | --- | --- | --- | --- | --- |
| **Main switch off** | as planned | nothing | nothing | nothing | MAIN: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, EXCFAST, EXCHANGER, GARDENFAN, GARDENFLAP, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, PREHEATER, ROOMUNIT, SHOREA, SHOREB, SOLARA, SOLARB, SPAREFAN, STRIPSA, STRIPSB, TRUCKCHARGE, WARMA, WARMB, WATERHEATER, supply BUSA, supply BUSB, supply SH |
| **Red switch off** | as planned | nothing | nothing | nothing | RED: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, EXCFAST, EXCHANGER, GARDENFAN, GARDENFLAP, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, PREHEATER, ROOMUNIT, SHOREA, SHOREB, SOLARA, SOLARB, SPAREFAN, STRIPSA, STRIPSB, TRUCKCHARGE, WARMA, WARMB, WATERHEATER, supply BUSA, supply BUSB, supply SH |
| **Battery gas** | as planned | nothing | nothing | nothing | nothing |
| **Refrigerant** | as planned | nothing | nothing | nothing | RGR: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DOSING, EXCFAST, GARDENFAN, GARDENFLAP, GARDENPUMPS, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, NO SOUND, PREHEATER, ROOMUNIT, STRIPSA, STRIPSB, UVLAMP, WATERHEATER, WATERPUMP |
| **One gas fan of the room unit without air** | as planned | nothing | nothing | nothing | GFR 1: BARSA, BARSB, COOKER, DOSING, GARDENUNIT, HOB, PREHEATER, ROOMUNIT, STRIPSA, STRIPSB, UVLAMP, WATERHEATER, WATERPUMP |
| **One gas fan of the garden unit without air** | as planned | nothing | nothing | nothing | GFG 3: BARSA, BARSB, COOKER, DOSING, GARDENUNIT, HOB, PREHEATER, ROOMUNIT, STRIPSA, STRIPSB, UVLAMP, WATERHEATER, WATERPUMP |
| **Garden at 30 °C** | as planned | nothing | nothing | nothing | nothing |
| **No air through the exchanger** | as planned | nothing | nothing | nothing | AIRX: PREHEATER |
| **Half A off, exchanger still** | as planned | nothing | nothing | nothing | nothing |
| **Smoke** | as planned | nothing | nothing | nothing | nothing |
| **Carbon monoxide** | as planned | nothing | nothing | nothing | nothing |
| **On the road** | as planned | nothing | nothing | nothing | PARK: BARSA, BARSB, BEDFAN, COOKER, DOORFAN, DOSING, EXCFAST, EXCHANGER, GARDENFAN, GARDENFLAP, GARDENUNIT, HOB, HOOD, HOODFLAP, MIXFANS, PREHEATER, ROOMUNIT, SPAREFAN, STRIPSA, STRIPSB, UVLAMP, WATERHEATER, WATERPUMP, XV101+XV102, XVIN |
| **Frame live** | as planned | nothing | nothing | nothing | nothing |
| **Battery case too cold** | as planned | nothing | nothing | nothing | nothing |
| **Cells frozen, case warm** | as planned | nothing | nothing | nothing | nothing |
| **Battery too hot** | as planned | nothing | nothing | nothing | nothing |
| **Lamp switch at the bed** | as planned | nothing | BEDL.A in line 602A: BARSA, STRIPSA; BEDL.B in line 602B: BARSB, STRIPSB; KL2A in line 603A: STRIPSA; KL2B in line 603B: STRIPSB; KL4A in line 604A: BARSA; KL4B in line 604B: BARSB | KL2A: STRIPSA; KL2B: STRIPSB; KL4A: BARSA; KL4B: BARSB | BEDL: BARSA, BARSB, STRIPSA, STRIPSB |
| **Floor wet** | as planned | nothing | nothing | nothing | FLOOR: WATERPUMP, XV101+XV102, XVIN |
| **Fire outside** | as planned | nothing | nothing | nothing | nothing |

**Single faults that stop all fresh air by themselves** (danger comes first, so a broken wire in the alarm chain stops the fans; 'fresh air stopped' must then wake people): line 112; line 427; line 428; line 429; line 430; line 432; line 433; line 402; line 403; line 408; line 409; line 410; line 411; line 412; line 413; line 414; line 415; line 8091; line 8092.

## The lock after heat or gas: chosen stories

Every order of switching stands in `lock-walk.md`; this table tells single stories with the whole house in it. The danger comes, goes away again, and the owner then tries everything within reach: both switches off and on, START and BOX inside and outside, jammed buttons, every reset, a power loss of the whole house. **"nothing" means: no fault of this kind lets a battery half come back without the professional's key.**

| What happened | All parts well | One wire broken | One contact stuck closed | One relay stuck in | One whole sensor or switch says "well" for ever |
| --- | --- | --- | --- | --- | --- |
| **Battery gas** | stays locked | nothing | nothing | nothing | nothing |
| **Battery gas, during the filling** | stays locked | nothing | nothing | nothing | nothing |
| **Battery at 45 °C** | stays locked | nothing | nothing | nothing | nothing |
| **Battery at 45 °C, during the filling** | stays locked | nothing | nothing | nothing | nothing |
| **Battery at 53 °C** | stays locked | nothing | nothing | nothing | nothing |
| **Battery at 53 °C, during the filling** | stays locked | nothing | nothing | nothing | nothing |
| **Power bay at 75 °C** | stays locked | nothing | nothing | nothing | nothing |
| **Power bay at 75 °C, during the filling** | stays locked | nothing | nothing | nothing | nothing |
| **Water at the batteries** | stays locked | nothing | nothing | nothing | nothing |
| **Water at the batteries, during the filling** | stays locked | nothing | nothing | nothing | nothing |
| **Fire outside** | stays locked | nothing | nothing | nothing | nothing |
| **Fire outside, during the filling** | stays locked | nothing | nothing | nothing | nothing |
| **Both halves drop out, nobody switched** | stays locked | nothing | nothing | nothing | nothing |
| **Half trips right after its start** | stays locked | nothing | nothing | nothing | nothing |
| **Box refuses to run** | stays locked | nothing | nothing | nothing | nothing |

## Relays and contactors

| Part | Number | kg | W held, day on a post | W held, off the grid, room unit only | W held, night on battery, both units |
| --- | --- | --- | --- | --- | --- |
| Small relay with linked contacts, 3 make + 1 break or 2 + 2, Elesta SIR 4 sensitive, full coil power (coil S; weight with holder A) | 97 | 5.8 | 30.6 | 26.6 | 28.1 |
| Sealed contactor Gigavac GV200, 48 V, about 2 W held (S), with own contact | 12 | 4.6 | 12.0 | 12.0 | 4.0 |
| The same with six contacts, Elesta SIR 6 sensitive | 50 | 3.2 | 21.0 | 20.5 | 20.5 |
| Contactor inside the maker's box: counted with the battery | 2 | 0.0 | 0.0 | 0.0 | 0.0 |
| Contactor Eaton DILM25-01(RDC24), 24 V, 0.9 W held (S) | 19 | 10.1 | 15.3 | 0.9 | 6.3 |
| Real off-delay timer, 0.3, 0.5, 1.5 or 10 s, lets go late without power (A, none chosen). KRX has to pull in within 20 ms | 10 | 0.8 | 6.0 | 6.0 | 6.0 |
| Half of a mechanically locked pair of the same make (weight and 0.9 W: A) | 4 | 2.2 | 1.8 | 1.8 | 1.8 |
| **Together** | 194 | 26.7 | 87 | 68 | 67 |
