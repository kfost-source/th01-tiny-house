# Sliding trays: results

Written by `tray.py`. CALCULATED; weights of the gear, gust factor and days away ASSUMED. Nothing tested.

## Trays

| Tray | panels | rail, mm | gear, kg | worst rail at the roof edge, kN down / up, 15 m/s | the same stuck out at 22 m/s |
|---|---|---|---|---|---|
| D6 | 6 | 100 x 40 x 3 | 85 | 3.1 / 1.4 | 5.7 / 4.0 |
| D4 | 4 | 80 x 40 x 3 | 76 | 2.1 / 1.0 | 3.8 / 2.7 |
| L3 | 3 | 50 x 40 x 2.5 | 49 | 1.1 / 0.5 | 2.0 / 1.4 |
| L2 | 2 | 50 x 40 x 2.5 | 41 | 1.3 / 0.6 | 2.4 / 1.6 |
| R2 | 2 | 50 x 40 x 2.5 | 41 | 1.3 / 0.6 | 2.4 / 1.6 |
| S2 | 2 | 50 x 40 x 2.5 | 41 | 1.3 / 0.6 | 2.4 / 1.6 |

## Versions

| Version | panels out / in | skylight covered when in | house, kg (low to high) | house against a ground set of as many panels, kg | hitch, kg (low to high) | centre of gravity, mm | empty house tips, m/s, factor 1.2 / 2.0 | lived in, 1.2 / 2.0 | strapped: factor left at 22 m/s |
|---|---|---|---|---|---|---|---|---|---|
| R6 six fixed on the roof, nothing moves | 6 / 6 | 0% | -111 (-111 to -111) | -6 | -15 (-15 to -15) | +11 | 23.9 / 23.9 | 26.9 / 26.9 | 1.50 |
| S6 tray of six across, plus two fixed | 12 / 6 | 82% | +60 (+43 to +111) | +60 | +34 (+29 to +48) | +72 | 19.5 / 17.6 | 21.9 / 19.8 | 0.99 |
| S4 tray of four across, plus two fixed | 10 / 5 | 5% | +22 (+7 to +68) | +57 | +70 (+60 to +99) | +59 | 20.7 / 19.1 | 23.3 / 21.5 | 1.12 |
| T5 short trays, three and two lengthwise, plus two fixed | 11 / 5 | 0% | +50 (+32 to +103) | +67 | +53 (+46 to +77) | +68 | 20.5 / 18.9 | 23.1 / 21.3 | 1.11 |
| T4 short trays, two and two lengthwise, plus two fixed | 10 / 6 | 0% | +27 (+11 to +76) | +62 | +76 (+65 to +108) | +60 | 21.1 / 19.7 | 23.8 / 22.2 | 1.17 |
| T2 one short tray of two lengthwise, sun side, plus two fixed | 8 / 6 | 0% | -42 (-50 to -18) | +28 | +31 (+25 to +46) | +36 | 22.4 / 21.5 | 25.2 / 24.2 | 1.31 |
| T2r one short tray of two lengthwise, door side, far back, plus two fixed | 8 / 5 | 0% | -42 (-50 to -18) | +28 | -10 (-11 to -9) | +36 | 22.4 / 21.5 | 25.2 / 24.2 | 1.31 |
| T4r short trays, two lengthwise at the truck end on the sun side and two at the rear on the door side, plus two fixed | 10 / 5 | 0% | +27 (+11 to +76) | +62 | +35 (+29 to +53) | +60 | 21.1 / 19.7 | 23.8 / 22.2 | 1.17 |

Strapped: the shell study's 1.5 for the empty house with three straps a side at 22 m/s, cut in the ratio of the tipping moments. A rough scaling, not a new strap sum.

Garden window: direct sun taken by tray S2, year / December, %: Denver 5 / 0, Minneapolis 5 / 0, Seattle 7 / 0, Phoenix 6 / 1, Atlanta 6 / 1.

## Daylight hours a year the trays stay in, and share of the year's sun lost to that

| City | wind only, in from 10 m/s gusts | wind only, in from 15 | wind and errands (3 x 4 h a week) | wind and work (weekdays 8 to 17) |
|---|---|---|---|---|
| Denver | 615 h, 13% | 134 h, 3% | 1152 h, 33% | 2605 h, 70% |
| Minneapolis | 1207 h, 31% | 90 h, 2% | 1635 h, 45% | 2835 h, 74% |
| Seattle | 466 h, 10% | 18 h, 0% | 1017 h, 29% | 2509 h, 68% |
| Phoenix | 213 h, 4% | 24 h, 0% | 803 h, 25% | 2438 h, 67% |
| Atlanta | 668 h, 15% | 55 h, 1% | 1170 h, 34% | 2548 h, 70% |

Harder reading, gusts of 1.7 times the reading and one more hour in after each: share of the year's sun lost, wind only / with errands / with work, %: Denver 23 / 41 / 73, Minneapolis 45 / 57 / 79, Seattle 21 / 37 / 71, Phoenix 9 / 29 / 69, Atlanta 28 / 43 / 73.

All hours of the year with gusts of 15 m/s or more (day and night): Denver 168, Minneapolis 126, Seattle 28, Phoenix 28, Atlanta 76.

Snow a tray can hold when out, if the rails are sized for wind at 22 m/s: 36 kg/m2, about 36 cm fresh (100 kg/m3) or 9 cm wet (400 kg/m3).

## Sunlight, not electricity, after wind and days away (home): kWh a day on 1 m2 of each working panel, added up

| | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | year |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Denver, share of sun with trays in, % | 10 | 12 | 24 | 38 | 18 | 6 | 3 | 13 | 8 | 9 | 12 | 10 | 13 |
| Denver R6 | 16 | 23 | 28 | 36 | 39 | 41 | 42 | 37 | 33 | 25 | 17 | 14 | 29 |
| Denver S6 | 30 | 43 | 50 | 58 | 71 | 80 | 84 | 69 | 63 | 48 | 32 | 26 | 54 |
| Denver S4 | 25 | 36 | 41 | 48 | 59 | 67 | 70 | 58 | 53 | 40 | 27 | 22 | 45 |
| Denver T5 | 27 | 39 | 45 | 52 | 64 | 73 | 76 | 63 | 58 | 44 | 29 | 24 | 50 |
| Denver T4 | 25 | 36 | 43 | 50 | 60 | 67 | 70 | 59 | 53 | 40 | 27 | 22 | 46 |
| Denver T2 | 20 | 29 | 35 | 43 | 50 | 54 | 56 | 48 | 43 | 33 | 22 | 18 | 38 |
| Denver T2r | 20 | 29 | 34 | 41 | 49 | 54 | 56 | 47 | 43 | 32 | 22 | 17 | 37 |
| Denver T4r | 25 | 36 | 41 | 48 | 59 | 67 | 70 | 58 | 53 | 40 | 27 | 22 | 45 |
| Minneapolis, share of sun with trays in, % | 26 | 29 | 45 | 36 | 36 | 21 | 36 | 22 | 27 | 30 | 29 | 32 | 31 |
| Minneapolis R6 | 10 | 17 | 24 | 28 | 36 | 35 | 37 | 31 | 26 | 18 | 11 | 7 | 23 |
| Minneapolis S6 | 17 | 29 | 37 | 45 | 59 | 62 | 61 | 56 | 45 | 30 | 18 | 11 | 39 |
| Minneapolis S4 | 14 | 24 | 31 | 38 | 49 | 52 | 51 | 47 | 37 | 25 | 15 | 9 | 33 |
| Minneapolis T5 | 15 | 26 | 33 | 41 | 53 | 56 | 55 | 51 | 40 | 27 | 16 | 10 | 35 |
| Minneapolis T4 | 14 | 25 | 32 | 40 | 51 | 53 | 53 | 48 | 38 | 26 | 16 | 10 | 34 |
| Minneapolis T2 | 12 | 21 | 28 | 34 | 43 | 44 | 45 | 40 | 32 | 22 | 13 | 8 | 28 |
| Minneapolis T2r | 12 | 20 | 26 | 32 | 41 | 42 | 43 | 38 | 31 | 21 | 13 | 8 | 27 |
| Minneapolis T4r | 14 | 24 | 31 | 38 | 49 | 52 | 51 | 47 | 37 | 25 | 15 | 9 | 33 |
| Seattle, share of sun with trays in, % | 15 | 11 | 12 | 13 | 13 | 11 | 8 | 9 | 2 | 15 | 10 | 13 | 10 |
| Seattle R6 | 7 | 10 | 17 | 27 | 34 | 38 | 42 | 31 | 23 | 14 | 8 | 5 | 21 |
| Seattle S6 | 13 | 19 | 33 | 50 | 64 | 72 | 81 | 59 | 46 | 26 | 14 | 9 | 41 |
| Seattle S4 | 11 | 16 | 27 | 41 | 54 | 60 | 68 | 49 | 38 | 22 | 12 | 8 | 34 |
| Seattle T5 | 12 | 18 | 30 | 45 | 59 | 65 | 74 | 54 | 42 | 24 | 13 | 8 | 37 |
| Seattle T4 | 11 | 16 | 28 | 42 | 54 | 60 | 68 | 50 | 38 | 22 | 12 | 8 | 34 |
| Seattle T2 | 9 | 13 | 22 | 34 | 44 | 49 | 55 | 40 | 31 | 18 | 10 | 6 | 28 |
| Seattle T2r | 9 | 13 | 22 | 34 | 44 | 48 | 55 | 40 | 31 | 18 | 10 | 6 | 27 |
| Seattle T4r | 11 | 16 | 27 | 41 | 54 | 60 | 68 | 49 | 38 | 22 | 12 | 8 | 34 |
| Phoenix, share of sun with trays in, % | 5 | 2 | 4 | 13 | 8 | 3 | 4 | 1 | 1 | 3 | 1 | 4 | 4 |
| Phoenix R6 | 20 | 27 | 33 | 44 | 48 | 50 | 46 | 41 | 36 | 31 | 23 | 19 | 35 |
| Phoenix S6 | 40 | 52 | 64 | 82 | 92 | 99 | 91 | 82 | 72 | 60 | 45 | 37 | 68 |
| Phoenix S4 | 33 | 44 | 54 | 69 | 77 | 82 | 76 | 68 | 60 | 50 | 37 | 31 | 57 |
| Phoenix T5 | 36 | 48 | 59 | 75 | 84 | 90 | 83 | 75 | 66 | 55 | 41 | 34 | 62 |
| Phoenix T4 | 33 | 44 | 54 | 70 | 78 | 83 | 76 | 68 | 60 | 50 | 37 | 31 | 57 |
| Phoenix T2 | 27 | 35 | 43 | 57 | 63 | 66 | 61 | 55 | 48 | 41 | 30 | 25 | 46 |
| Phoenix T2r | 27 | 35 | 43 | 56 | 62 | 66 | 61 | 55 | 48 | 40 | 30 | 25 | 46 |
| Phoenix T4r | 33 | 44 | 54 | 69 | 77 | 82 | 76 | 68 | 60 | 50 | 37 | 31 | 57 |
| Atlanta, share of sun with trays in, % | 26 | 39 | 30 | 22 | 4 | 14 | 3 | 8 | 6 | 16 | 20 | 21 | 15 |
| Atlanta R6 | 17 | 20 | 28 | 33 | 33 | 38 | 37 | 34 | 29 | 26 | 19 | 15 | 27 |
| Atlanta S6 | 29 | 33 | 47 | 59 | 65 | 71 | 73 | 66 | 56 | 47 | 33 | 27 | 51 |
| Atlanta S4 | 24 | 27 | 39 | 49 | 55 | 59 | 61 | 55 | 47 | 40 | 28 | 23 | 42 |
| Atlanta T5 | 26 | 29 | 42 | 54 | 60 | 65 | 67 | 60 | 51 | 43 | 30 | 25 | 46 |
| Atlanta T4 | 25 | 29 | 41 | 51 | 55 | 60 | 61 | 55 | 47 | 40 | 28 | 23 | 43 |
| Atlanta T2 | 21 | 24 | 34 | 42 | 44 | 49 | 49 | 45 | 38 | 33 | 24 | 19 | 35 |
| Atlanta T2r | 20 | 23 | 33 | 41 | 44 | 48 | 49 | 44 | 38 | 32 | 23 | 19 | 34 |
| Atlanta T4r | 24 | 27 | 39 | 49 | 55 | 59 | 61 | 55 | 47 | 40 | 28 | 23 | 42 |

## Sunlight, not electricity, after wind and days away (errands): kWh a day on 1 m2 of each working panel, added up

| | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | year |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Denver, share of sun with trays in, % | 34 | 34 | 43 | 54 | 36 | 25 | 23 | 31 | 31 | 31 | 31 | 38 | 33 |
| Denver R6 | 16 | 23 | 28 | 36 | 39 | 41 | 42 | 37 | 33 | 25 | 17 | 14 | 29 |
| Denver S6 | 26 | 38 | 44 | 52 | 64 | 72 | 75 | 63 | 56 | 42 | 29 | 22 | 49 |
| Denver S4 | 22 | 31 | 37 | 43 | 54 | 60 | 63 | 52 | 46 | 35 | 24 | 18 | 41 |
| Denver T5 | 23 | 34 | 40 | 46 | 58 | 65 | 68 | 57 | 50 | 38 | 26 | 20 | 44 |
| Denver T4 | 23 | 33 | 39 | 46 | 56 | 62 | 64 | 54 | 48 | 37 | 25 | 19 | 42 |
| Denver T2 | 19 | 28 | 34 | 41 | 47 | 52 | 53 | 46 | 40 | 31 | 21 | 16 | 36 |
| Denver T2r | 18 | 26 | 32 | 38 | 45 | 50 | 52 | 44 | 39 | 30 | 20 | 16 | 34 |
| Denver T4r | 22 | 31 | 37 | 43 | 54 | 60 | 63 | 52 | 46 | 35 | 24 | 18 | 41 |
| Minneapolis, share of sun with trays in, % | 47 | 52 | 55 | 51 | 47 | 35 | 49 | 35 | 43 | 46 | 49 | 54 | 45 |
| Minneapolis R6 | 10 | 17 | 24 | 28 | 36 | 35 | 37 | 31 | 26 | 18 | 11 | 7 | 23 |
| Minneapolis S6 | 15 | 25 | 34 | 41 | 54 | 57 | 56 | 52 | 41 | 27 | 16 | 10 | 36 |
| Minneapolis S4 | 12 | 21 | 29 | 34 | 45 | 48 | 47 | 43 | 34 | 23 | 13 | 8 | 30 |
| Minneapolis T5 | 13 | 22 | 30 | 37 | 48 | 51 | 50 | 47 | 36 | 24 | 14 | 9 | 32 |
| Minneapolis T4 | 13 | 22 | 31 | 37 | 48 | 50 | 50 | 45 | 36 | 24 | 14 | 9 | 32 |
| Minneapolis T2 | 11 | 20 | 27 | 32 | 42 | 42 | 44 | 38 | 31 | 21 | 12 | 8 | 27 |
| Minneapolis T2r | 11 | 18 | 25 | 30 | 39 | 40 | 41 | 36 | 29 | 19 | 12 | 7 | 26 |
| Minneapolis T4r | 12 | 21 | 29 | 34 | 45 | 48 | 47 | 43 | 34 | 23 | 13 | 8 | 30 |
| Seattle, share of sun with trays in, % | 40 | 35 | 32 | 30 | 30 | 26 | 27 | 26 | 24 | 39 | 34 | 41 | 29 |
| Seattle R6 | 7 | 10 | 17 | 27 | 34 | 38 | 42 | 31 | 23 | 14 | 8 | 5 | 21 |
| Seattle S6 | 11 | 17 | 29 | 45 | 59 | 66 | 73 | 54 | 41 | 23 | 13 | 8 | 37 |
| Seattle S4 | 9 | 14 | 24 | 38 | 49 | 55 | 61 | 45 | 34 | 19 | 11 | 7 | 30 |
| Seattle T5 | 10 | 15 | 26 | 41 | 53 | 60 | 66 | 49 | 37 | 20 | 11 | 7 | 33 |
| Seattle T4 | 10 | 15 | 25 | 39 | 51 | 57 | 63 | 46 | 35 | 20 | 11 | 7 | 31 |
| Seattle T2 | 8 | 13 | 21 | 33 | 42 | 47 | 53 | 39 | 29 | 17 | 9 | 6 | 26 |
| Seattle T2r | 8 | 12 | 20 | 31 | 41 | 46 | 51 | 37 | 28 | 16 | 9 | 6 | 25 |
| Seattle T4r | 9 | 14 | 24 | 38 | 49 | 55 | 61 | 45 | 34 | 19 | 11 | 7 | 30 |
| Phoenix, share of sun with trays in, % | 26 | 24 | 24 | 30 | 28 | 22 | 24 | 21 | 24 | 25 | 27 | 27 | 25 |
| Phoenix R6 | 20 | 27 | 33 | 44 | 48 | 50 | 46 | 41 | 36 | 31 | 23 | 19 | 35 |
| Phoenix S6 | 35 | 47 | 58 | 75 | 83 | 89 | 82 | 74 | 64 | 54 | 39 | 33 | 61 |
| Phoenix S4 | 30 | 39 | 48 | 62 | 69 | 74 | 68 | 61 | 53 | 45 | 33 | 27 | 51 |
| Phoenix T5 | 32 | 42 | 52 | 67 | 75 | 81 | 74 | 67 | 58 | 48 | 35 | 30 | 55 |
| Phoenix T4 | 30 | 40 | 49 | 64 | 71 | 76 | 70 | 63 | 55 | 46 | 34 | 28 | 52 |
| Phoenix T2 | 25 | 33 | 41 | 54 | 60 | 63 | 58 | 52 | 46 | 38 | 28 | 24 | 44 |
| Phoenix T2r | 24 | 32 | 40 | 52 | 57 | 61 | 56 | 50 | 44 | 37 | 27 | 23 | 42 |
| Phoenix T4r | 30 | 39 | 48 | 62 | 69 | 74 | 68 | 61 | 53 | 45 | 33 | 27 | 51 |
| Atlanta, share of sun with trays in, % | 43 | 50 | 47 | 37 | 26 | 31 | 22 | 26 | 28 | 36 | 37 | 41 | 34 |
| Atlanta R6 | 17 | 20 | 28 | 33 | 33 | 38 | 37 | 34 | 29 | 26 | 19 | 15 | 27 |
| Atlanta S6 | 26 | 31 | 42 | 54 | 58 | 64 | 66 | 60 | 49 | 42 | 30 | 24 | 46 |
| Atlanta S4 | 22 | 25 | 35 | 45 | 48 | 54 | 55 | 50 | 41 | 35 | 25 | 20 | 38 |
| Atlanta T5 | 23 | 27 | 38 | 49 | 53 | 58 | 59 | 54 | 45 | 38 | 27 | 22 | 41 |
| Atlanta T4 | 23 | 27 | 37 | 47 | 50 | 55 | 56 | 51 | 43 | 37 | 26 | 21 | 40 |
| Atlanta T2 | 20 | 24 | 33 | 40 | 42 | 47 | 46 | 43 | 36 | 31 | 22 | 18 | 33 |
| Atlanta T2r | 19 | 22 | 30 | 38 | 40 | 45 | 45 | 41 | 34 | 30 | 21 | 17 | 32 |
| Atlanta T4r | 22 | 25 | 35 | 45 | 48 | 54 | 55 | 50 | 41 | 35 | 25 | 20 | 38 |

## Sunlight, not electricity, after wind and days away (work): kWh a day on 1 m2 of each working panel, added up

| | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | year |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Denver, share of sun with trays in, % | 73 | 71 | 81 | 87 | 69 | 64 | 60 | 70 | 65 | 72 | 70 | 70 | 70 |
| Denver R6 | 16 | 23 | 28 | 36 | 39 | 41 | 42 | 37 | 33 | 25 | 17 | 14 | 29 |
| Denver S6 | 20 | 29 | 34 | 40 | 51 | 56 | 59 | 48 | 44 | 32 | 22 | 18 | 38 |
| Denver S4 | 17 | 24 | 28 | 34 | 43 | 47 | 50 | 40 | 37 | 27 | 18 | 15 | 32 |
| Denver T5 | 17 | 25 | 29 | 34 | 45 | 49 | 52 | 42 | 39 | 28 | 19 | 15 | 33 |
| Denver T4 | 18 | 27 | 32 | 39 | 47 | 51 | 54 | 45 | 40 | 30 | 20 | 16 | 35 |
| Denver T2 | 17 | 25 | 30 | 37 | 43 | 46 | 48 | 41 | 37 | 27 | 19 | 15 | 32 |
| Denver T2r | 15 | 22 | 26 | 32 | 39 | 42 | 44 | 37 | 33 | 24 | 17 | 13 | 29 |
| Denver T4r | 17 | 24 | 28 | 34 | 43 | 47 | 50 | 40 | 37 | 27 | 18 | 15 | 32 |
| Minneapolis, share of sun with trays in, % | 82 | 81 | 82 | 75 | 78 | 66 | 69 | 68 | 72 | 81 | 79 | 79 | 74 |
| Minneapolis R6 | 10 | 17 | 24 | 28 | 36 | 35 | 37 | 31 | 26 | 18 | 11 | 7 | 23 |
| Minneapolis S6 | 12 | 20 | 28 | 35 | 44 | 46 | 49 | 41 | 33 | 21 | 13 | 8 | 29 |
| Minneapolis S4 | 10 | 17 | 23 | 29 | 36 | 39 | 41 | 34 | 28 | 17 | 11 | 7 | 24 |
| Minneapolis T5 | 10 | 17 | 24 | 30 | 38 | 41 | 42 | 36 | 29 | 18 | 11 | 7 | 25 |
| Minneapolis T4 | 11 | 19 | 27 | 32 | 41 | 42 | 45 | 38 | 31 | 20 | 12 | 8 | 27 |
| Minneapolis T2 | 10 | 18 | 25 | 30 | 38 | 39 | 41 | 35 | 28 | 19 | 11 | 7 | 25 |
| Minneapolis T2r | 9 | 16 | 22 | 27 | 34 | 35 | 37 | 31 | 25 | 16 | 10 | 6 | 22 |
| Minneapolis T4r | 10 | 17 | 23 | 29 | 36 | 39 | 41 | 34 | 28 | 17 | 11 | 7 | 24 |
| Seattle, share of sun with trays in, % | 74 | 72 | 74 | 69 | 66 | 63 | 64 | 68 | 68 | 74 | 68 | 73 | 68 |
| Seattle R6 | 7 | 10 | 17 | 27 | 34 | 38 | 42 | 31 | 23 | 14 | 8 | 5 | 21 |
| Seattle S6 | 9 | 13 | 22 | 35 | 46 | 52 | 57 | 41 | 31 | 18 | 10 | 6 | 28 |
| Seattle S4 | 7 | 11 | 18 | 29 | 38 | 43 | 48 | 34 | 26 | 15 | 8 | 5 | 24 |
| Seattle T5 | 8 | 11 | 19 | 30 | 40 | 46 | 50 | 36 | 27 | 16 | 9 | 5 | 25 |
| Seattle T4 | 8 | 12 | 20 | 32 | 42 | 47 | 52 | 38 | 28 | 17 | 9 | 6 | 26 |
| Seattle T2 | 7 | 11 | 19 | 29 | 38 | 43 | 47 | 34 | 26 | 15 | 8 | 5 | 24 |
| Seattle T2r | 7 | 10 | 17 | 26 | 34 | 39 | 43 | 31 | 23 | 14 | 8 | 5 | 21 |
| Seattle T4r | 7 | 11 | 18 | 29 | 38 | 43 | 48 | 34 | 26 | 15 | 8 | 5 | 24 |
| Phoenix, share of sun with trays in, % | 71 | 68 | 69 | 69 | 69 | 65 | 63 | 66 | 68 | 67 | 72 | 68 | 67 |
| Phoenix R6 | 20 | 27 | 33 | 44 | 48 | 50 | 46 | 41 | 36 | 31 | 23 | 19 | 35 |
| Phoenix S6 | 26 | 35 | 43 | 58 | 63 | 68 | 64 | 55 | 48 | 41 | 29 | 25 | 46 |
| Phoenix S4 | 22 | 29 | 36 | 48 | 53 | 56 | 53 | 46 | 40 | 34 | 24 | 21 | 38 |
| Phoenix T5 | 23 | 31 | 38 | 50 | 55 | 59 | 56 | 48 | 42 | 36 | 25 | 22 | 40 |
| Phoenix T4 | 24 | 32 | 40 | 53 | 58 | 62 | 58 | 50 | 44 | 37 | 27 | 23 | 42 |
| Phoenix T2 | 22 | 29 | 36 | 49 | 53 | 56 | 52 | 46 | 40 | 34 | 25 | 21 | 39 |
| Phoenix T2r | 20 | 26 | 32 | 44 | 48 | 51 | 47 | 41 | 36 | 31 | 22 | 19 | 35 |
| Phoenix T4r | 22 | 29 | 36 | 48 | 53 | 56 | 53 | 46 | 40 | 34 | 24 | 21 | 38 |
| Atlanta, share of sun with trays in, % | 75 | 74 | 78 | 66 | 69 | 65 | 63 | 69 | 72 | 71 | 71 | 75 | 70 |
| Atlanta R6 | 17 | 20 | 28 | 33 | 33 | 38 | 37 | 34 | 29 | 26 | 19 | 15 | 27 |
| Atlanta S6 | 21 | 26 | 34 | 45 | 44 | 52 | 50 | 45 | 37 | 33 | 24 | 19 | 36 |
| Atlanta S4 | 17 | 21 | 28 | 37 | 36 | 43 | 42 | 38 | 31 | 28 | 20 | 16 | 30 |
| Atlanta T5 | 18 | 22 | 29 | 39 | 38 | 45 | 44 | 39 | 32 | 29 | 21 | 16 | 31 |
| Atlanta T4 | 19 | 24 | 32 | 41 | 40 | 47 | 46 | 42 | 34 | 31 | 22 | 18 | 33 |
| Atlanta T2 | 18 | 22 | 30 | 37 | 37 | 43 | 41 | 38 | 31 | 28 | 20 | 16 | 30 |
| Atlanta T2r | 16 | 20 | 26 | 33 | 33 | 38 | 38 | 34 | 28 | 25 | 18 | 15 | 27 |
| Atlanta T4r | 17 | 21 | 28 | 37 | 36 | 43 | 42 | 38 | 31 | 28 | 20 | 16 | 30 |
