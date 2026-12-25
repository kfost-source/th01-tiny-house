# Damp grass and the sun it costs

Written by `dry_grass.py`. CALCULATED from three years of weather-model hours without rain, snow or wind. South-facing, no losses.

Share of the year's sun on ground panels at 50 degrees that each rule leaves, %. Range: 250 or 900 Wh/m2 to dry it.

| City | sun at 50 degrees, kWh/m2 a year | flat, kWh/m2 a year | flat against 50, year / Dec, % | whole-day rule | hour rule (range) | hour rule with a guess at rain | the same, December | the same, November to February | days a year with use |
|---|---|---|---|---|---|---|---|---|---|
| Denver | 1999 | 1785 | 89 / 55 | 86 | 66 (56 to 73) | 65 | 39 | 40 | 319 |
| Minneapolis | 1576 | 1396 | 89 / 55 | 17 | 51 (43 to 58) | 34 | 1 | 5 | 153 |
| Seattle | 1429 | 1314 | 92 / 55 | 3 | 46 (39 to 53) | 16 | 0 | 2 | 59 |
| Phoenix | 2259 | 2132 | 94 / 59 | 94 | 75 (65 to 82) | 74 | 58 | 61 | 358 |
| Atlanta | 1744 | 1645 | 94 / 61 | 13 | 61 (52 to 70) | 33 | 24 | 22 | 158 |

## Flat (tray and roof), kWh/m2 a day, nothing taken off

| City | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Denver | 2.6 | 3.8 | 4.7 | 5.9 | 6.5 | 6.9 | 7.1 | 6.2 | 5.5 | 4.2 | 2.9 | 2.3 |
| Minneapolis | 1.6 | 2.8 | 4.0 | 4.6 | 5.9 | 5.7 | 6.1 | 5.1 | 4.2 | 2.9 | 1.8 | 1.1 |
| Seattle | 1.2 | 1.7 | 2.9 | 4.4 | 5.8 | 6.3 | 7.1 | 5.2 | 3.9 | 2.4 | 1.3 | 0.8 |
| Phoenix | 3.4 | 4.5 | 5.5 | 7.4 | 8.1 | 8.5 | 7.8 | 6.8 | 6.1 | 5.1 | 3.8 | 3.2 |
| Atlanta | 2.8 | 3.3 | 4.5 | 5.5 | 5.4 | 6.2 | 6.0 | 5.6 | 4.7 | 4.3 | 3.1 | 2.5 |

## Tilted 50 degrees on the ground, kWh/m2 a day, nothing taken off

| City | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Denver | 4.2 | 5.7 | 5.6 | 5.9 | 5.5 | 5.5 | 5.9 | 5.9 | 6.3 | 6.1 | 4.9 | 4.3 |
| Minneapolis | 2.9 | 4.3 | 4.9 | 4.7 | 5.3 | 4.8 | 5.3 | 5.0 | 5.0 | 4.3 | 3.2 | 2.1 |
| Seattle | 2.1 | 2.5 | 3.4 | 4.6 | 5.3 | 5.4 | 6.3 | 5.2 | 4.7 | 3.5 | 2.2 | 1.5 |
| Phoenix | 5.6 | 6.2 | 6.2 | 6.9 | 6.3 | 6.1 | 5.9 | 6.0 | 6.5 | 7.0 | 6.0 | 5.5 |
| Atlanta | 4.4 | 4.4 | 5.0 | 5.1 | 4.5 | 4.8 | 4.8 | 5.0 | 4.8 | 5.6 | 4.8 | 4.2 |
