# Side wind on the garden window

Written by `python sim/windows/side_wind.py`. CALCULATED from published pressures (SOURCED); places from floor plan 5 (fffbbb7e). All as a share of the rule's wind pressure (49.2 m/s).

| Case | Share |
| --- | --- |
| Outwards: Road, rule speed, torn-off air lies down at 2.4 m | 0.96 |
| Outwards: Road, the whole window in the strong strip | 1.20 |
| Outwards: Road, strong strip, a truck overtakes at 75 mph a lane apart | 1.55 |
| Outwards: Road, strong strip, a truck overtakes very close | 1.83 |
| Outwards: Road, strong strip, a window or door left open towards the wind | 1.75 |
| Outwards: Parked, storm of 45 m/s from the front | 0.81 |
| Outwards: Parked, storm of 45 m/s from the rear | 0.83 |
| Inwards: Parked, storm of 45 m/s straight on the window | 1.03 |
| Inwards: the same with a window left open on the pulling side | 1.47 |

Wind factor at which twice the wind brings the glass to its limit, outwards / inwards; glass sealed at 1,600 m, real weight of the air.

| Air | kg/m³ | Outer pane 3.9 mm, chosen | Outer pane 3.2 mm, before |
| --- | --- | --- | --- |
| sea level, -10 °C | 1.34 | 2.22 / 1.71 | 2.04 / 1.34 |
| sea level, -20 °C | 1.39 | 2.06 / 1.57 | 1.91 / 1.21 |
| sea level, -30 °C | 1.45 | 1.91 / 1.45 | 1.79 / 1.10 |
| sea level, mild | 1.20 | 2.77 / 2.19 | 2.48 / 1.78 |
| 2,600 m, 0 °C, sun on the glass | 0.94 | 2.58 / 3.56 | 2.04 / 3.18 |
| 2,600 m, 10 °C, strong sun on the glass | 0.91 | 2.38 / 3.36 | 1.82 / 3.07 |
| 3,300 m, 0 °C, sun on the glass | 0.86 | 2.38 / 3.44 | 1.79 / 3.17 |
