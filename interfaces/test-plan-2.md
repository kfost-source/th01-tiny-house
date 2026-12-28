# Test plan, part 2: ICD-08 to ICD-11 and the climate sequences

**2026-12-28: read this page with the newer decisions.** Diesel heater, separate dryer, mushroom box, wet-pad fan and water zones are out of the design (DEC-058, DEC-061, DEC-076); a step or row that tries one of them falls away. Limits for cold, wind and battery come from the requirements and [ICD-13](ICD-13-cold-night-alarm.md), whatever a row here says. No test on this page has been run on hardware.

Continues [test-plan.md](test-plan.md). **Draft**, planned, none run. Written for the shorter gooseneck.

| Test | Proves | Check | Input needed | Tool | Pass | When |
| --- | --- | --- | --- | --- | --- | --- |
| **IT-27** | ICD-08: N-02, N-04: air and light at the bed | Carbon dioxide at the pillow over a night with plants in the dark, curtain and door, each fan stopped; light at the pillow with lamps off and stuck on | Plant breathing, final curtain or door | House air model; Radiance | 1,500 ppm, 1,800 with one fan stopped; 1 lux | Now, on the chosen plan |
| **IT-28** | ICD-09: N-06, N-07, N-08: glue gone | 3 g, 0.8 g and 0.5 g with every glue line gone, on the corrected frame; frame alone in the same cases; life of the bolts | Corrected frame; insert pull tests | Same shell and frame models as before | 1.5 or more on yield, 80,000 km | After the frame rerun |
| **IT-29** | ICD-10: N-12: panels at speed | Lift on each roof panel, air under it included; mount with one fixing open | Roof shape, mount design | Flow simulation, then hand check | 2.0 or more at 105 km/h with 20 m/s | After the panel number is fixed |
| **IT-30** | ICD-11: N-15: moving water | Sway at 88 km/h with road fills, then with each tank forgotten half full, the waste tank also full, with and without lengthwise walls | Tank drawings, final weights | Chrono sway model | 5% swing or less after three cycles; the half-full case is reported, not passed | With the final sway run |
| **IT-31** | Climate sequences: N-17, N-18, N-19, N-20, N-21, N-22, N-36, N-42, N-43 | Every row of every sequence in the simulated house, each machine faulted before, during and stuck wrong | The missing machines and signals in the controls | Control system's simulated house | The next row follows; no forbidden pair of machines ever runs together | After the controls know the machines |
| ICD-13: cold night alarm, N-43, N-47, N-48, N-49 | Every watch with sensor, wire, relay, supply and timer broken in turn; flat battery, no server; loudness; ten normal nights; a trial with sleepers | Drawing by electrical, second review | Simulated house, then bench | Both chains warn in every row; no false call | Before anybody sleeps there in frost |
| ICD-14: battery pack under the floor, N-50 to N-54 | The checks of [section 6](ICD-14-floor-battery.md) | Pack, duct and floor drawn; the owner's yes to a laboratory | Bench, cold chamber, shake test, fire test | As in the sheet | After the place is chosen |
| ICD-12: battery on carts, out | Its five checks stand in [section 9 of the sheet](ICD-12-battery-carts.md) and get no test numbers: carts are out |  |  |  |  |  |

These tests are not in the table of [safety coverage](safety-coverage.md) yet; its owner adds them. All limits are quoted from the requirements; IT-27 to IT-31 change none.
