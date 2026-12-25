# Ground panels on wet grass: results

Made by `touch.py`. CALCULATED from `inputs.yaml`. Voltages are the worst cold morning, battery minus earthed. Currents use 500 ohm, a worst case.

Which fault gives which voltage was judged by hand, not simulated. Zero volts to earth means no intended path back.

| Option | What fails | Faults | Volts to earth | Volts between two bared parts | mA through a person, worst | Band | What must act | Volts that stay |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Today | lead or plug bared | 1 | 122 | 122 | 244 | electrocution | nothing acts | 122 over 30 |
| Today | panel cut | 1 | 122 | 61 | 244 | electrocution | nothing acts | 122 over 30 |
| Today | metal backing live, its earth wire broken | 2 | 122 | 0 | 244 | electrocution | nothing acts | 122 over 30 |
| 1. Screened lead | lead cut | 1 | 122 | 122 | 244 | electrocution | the screen trips the house end; the panel end stays live | 122 over 30 |
| 1. Screened lead | panel cut | 1 | 122 | 61 | 244 | electrocution | nothing acts | 122 over 30 |
| 2. Shutdown at the panel | lead cut | 1 | 122 | 122 | 244 | electrocution | shutdown units, up to 30 s | 1 |
| 2. Shutdown at the panel | panel cut | 1 | 122 | 61 | 244 | electrocution | shutdown unit cannot reach the panel | 61 over 30 |
| 3. Stands or mats | lead cut | 1 | 122 | 122 | 244 | electrocution | nothing acts | 122 over 30 |
| 4. Mount off the ground | lead cut | 1 | 122 | 122 | 244 | electrocution | nothing acts | 122 over 30 |
| 5. Converter at the panel, 120 V AC lead | lead bared | 1 | 120 | 120 | 240 | deadly (AC) | ground-fault breaker, then the converter stops itself | 0 |
| 5. Converter at the panel, 120 V AC lead | lead bared, breaker dead | 2 | 120 | 120 | 240 | deadly (AC) | nothing acts | 120 over 30 |
| 5. Converter at the panel, 120 V AC lead | panel cut | 1 | 0 | 61 | 122 | cannot let go | no path to earth | 61 over 30 |
| 6a. Small panels, booster not isolated | lead, plug or panel bared | 1 | 29 | 29 | 58 | cannot let go | nothing has to act | 29 |
| 6a. Small panels, booster not isolated | booster shorted, plug out | 1 | 57 | 57 | 114 | cannot let go | contacts in the box, not designed; the inlet is touch-proof | 57 over 30 |
| 6a. Small panels, booster not isolated | booster shorted, panel connected | 1 | 57 | 57 | 114 | cannot let go | 10 A fuse, time unknown | 0 |
| 6a. Small panels, booster not isolated | booster shorted, lead bared | 2 | 57 | 57 | 114 | cannot let go | contacts in the box, not designed | 57 over 30 |
| 6a. Small panels, booster not isolated | shared minus wire loose in the box | 1 | 86 | 29 | 172 | cannot let go | nothing acts; true value unknown | 86 over 30 |
| 6a. Small panels, booster not isolated | campsite post miswired, lead bared | 2 | 120 | 29 | 240 | deadly (AC) | shore guard, not chosen | 120 over 30 |
| 6b. Small panels, isolated converter at the house | lead, plug or panel bared | 1 | 0 | 29 | 58 | cannot let go | no path to earth, nothing has to act | 29 |
| 6b. Small panels, isolated converter at the house | converter's isolation broken, lead whole | 1 | 57 | 57 | 114 | cannot let go | insulation check, not designed; the lead is insulated | 57 over 30 |
| 6b. Small panels, isolated converter at the house | converter's isolation broken, lead bared | 2 | 57 | 57 | 114 | cannot let go | insulation check, not designed | 57 over 30 |
| 6a and 6b | two panels plugged in a row by mistake | 1 | 58 | 58 | 117 | cannot let go | plugs that cannot fit each other | 58 over 30 |

## One panel, coldest morning

| Panel | Normal V | Worst V | Worst V with the harsher temperature figure |
| --- | --- | --- | --- |
| 430 W | 58.0 | 60.9 | 64.0 |
| 175 W | 27.8 | 29.2 | 30.7 |

## Power and leads

- Panels: today 3.44 kW, small 2.80 kW.
- Reaching the battery in full sun: Today 3.28 kW (100%), Isolated converter 3.06 kW (93%), 6a, boosters 2.53 kW (77%), 6b, isolated 2.32 kW (71%).
- Leads, 15 m: today 1.7% loss, 7 kg; small 6.8% loss, 25 kg.

## Added weight, price and set-up time (low / likely / high)

| Option | kg | USD | Minutes, one person |
| --- | --- | --- | --- |
| screened | 3 / 6 / 10 | 300 / 700 / 1,500 | 0 / 1 / 3 |
| shutdown | 4 / 5 / 7 | 360 / 450 / 700 | 0 / 0 / 1 |
| stands | 6 / 12 / 20 | 150 / 400 / 900 | 2 / 4 / 8 |
| mount | 15 / 30 / 50 | 500 / 1,500 / 4,000 | -5 / 0 / 10 |
| ac | 18 / 24 / 32 | 1,400 / 1,900 / 2,800 | 0 / 2 / 5 |
| small | 16 / 18 / 21 | 3,700 / 5,000 / 7,500 | 0 / 3 / 8 |
| 6b, isolated | 24 / 26 / 29 | 3,700 / 5,500 / 10,000 | 0 / 3 / 8 |

Small and 6b are at least these figures: boards, feet, hold-downs, contacts and the fused 57 V cable to the box are not counted.
