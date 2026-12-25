# Side wind on the garden window

Written by `python sim/windows/side_wind.py`. CALCULATED from published pressures (SOURCED); places from the plan af72790. All as a share of the rule's wind pressure (49.2 m/s).

| Case | Share |
| --- | --- |
| Outwards: Road, rule speed, torn-off air lies down at 2.4 m | 0.89 |
| Outwards: Road, the whole window in the strong strip | 1.17 |
| Outwards: Road, strong strip, a truck overtakes at 75 mph a lane apart | 1.52 |
| Outwards: Road, strong strip, a truck overtakes very close | 1.80 |
| Outwards: Road, strong strip, a window or door left open towards the wind | 1.72 |
| Outwards: Parked, storm of 45 m/s from the front | 0.75 |
| Outwards: Parked, storm of 45 m/s from the rear | 0.85 |
| Inwards: Parked, storm of 45 m/s straight on the window | 1.01 |
| Inwards: the same with a window left open on the pulling side | 1.45 |

Wind factor at which twice the wind brings the glass to its limit, outwards / inwards; glass sealed at 1,600 m, real weight of the air.

| Air | kg/m³ | Outer pane 3.9 mm, chosen | Outer pane 3.2 mm, before |
| --- | --- | --- | --- |
| sea level, -10 °C | 1.34 | 1.74 / 1.41 | 1.60 / 1.12 |
| sea level, -20 °C | 1.39 | 1.63 / 1.31 | 1.50 / 1.02 |
| sea level, -30 °C | 1.45 | 1.52 / 1.20 | 1.41 / 0.93 |
| sea level, mild | 1.20 | 2.15 / 1.79 | 1.92 / 1.46 |
| 2,600 m, 0 °C, sun on the glass | 0.94 | 2.13 / 2.74 | 1.70 / 2.45 |
| 2,600 m, 10 °C, strong sun on the glass | 0.91 | 1.97 / 2.61 | 1.53 / 2.38 |
| 3,300 m, 0 °C, sun on the glass | 0.86 | 1.98 / 2.67 | 1.51 / 2.46 |
