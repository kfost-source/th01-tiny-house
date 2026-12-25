<!-- made by sim/windows/windows.py, do not edit -->
# Windows and doors: numbers

CALCULATED from `windows.yaml`; labels of the inputs stand there. Heat through our own frame: SIMULATED, `frame.csv`.

## Size, weight, heat

| Opening | Hole, mm | Glass seen, mm | Frame | Glass | Glass, kg | Frame, kg | Hardware, kg | All, kg | Weight list, kg | Change, kg | U, whole | Sun let in, whole |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| garden | 1,850 x 1,500 | 1,696 x 1,346 | bought fixed | triple laminated 3.9 | 69 | 17 | 0.0 | 86 (81 to 92) | 79 | +7 | 0.78 | 0.48 |
| kitchen | 586 x 860 | 432 x 706 | bought fixed | triple laminated | 9 | 7 | 0.0 | 16 (14 to 19) | 17 | -1 | 0.88 | 0.37 |
| bath | 660 x 1,160 | 520 x 1,020 | own frame | triple tempered | 11 | 10 | 3.9 | 25 (23 to 27) | 25 | -0 | 1.10 | 0.41 |
| bed, sun | 950 x 800 | 810 x 660 | own frame | triple laminated | 16 | 9 | 5.3 | 31 (29 to 33) | 25 | +6 | 1.09 | 0.41 |
| bed, door | 950 x 800 | 810 x 660 | own frame | triple laminated | 16 | 9 | 5.3 | 31 (29 to 33) | 25 | +6 | 1.09 | 0.41 |
| rear door | 760 x 1,930 | 620 x 1,790 | own door | triple tempered | 22 | 15 | 6.6 | 44 (42 to 47) | 45 | -0 | 1.02 | 0.44 |
| **all six** |  | 5.30 m² |  |  | 144 | 68 | 21 | **233** (219 to 253) | 215 | **+18** (+4 to +38) | **0.94** |  |

Not chosen:

| Option | Frame | Glass | All, kg | Weight list, kg | Change, kg | U, whole | Sun let in, whole |
| --- | --- | --- | --- | --- | --- | --- | --- |
| garden, tempered instead of laminated | bought fixed | triple tempered | 61 (56 to 67) | 79 | -18 | 0.78 | 0.49 |
| garden, own frame | own fixed | triple laminated 3.9 | 86 (85 to 87) | 79 | +7 | 0.84 | 0.49 |
| garden, thinner outer pane, 3.2 mm | bought fixed | triple laminated | 82 (77 to 88) | 79 | +3 | 0.78 | 0.49 |
| bed, tempered instead of laminated | own frame | triple tempered | 26 (24 to 28) | 25 | +1 | 1.09 | 0.41 |
| bath, laminated inside | own frame | triple laminated | 30 (28 to 32) | 25 | +5 | 1.10 | 0.41 |
| bed, vacuum glass alone in our frame | own frame | vacuum | 26 (25 to 29) | 25 | +2 | 0.99 | 0.35 |
| rear door with the maker's 6 mm panes | bought door | door 6 | 71 (64 to 81) | 45 | +27 | 0.81 | 0.17 |
| rear door, bought (reserve), 3.9 mm panes | bought door | door 3.9 | 58 (50 to 68) | 45 | +13 | 0.82 | 0.18 |

The weight list's own rates, 24.5 kg/m² of glass, 1.5 kg/m of frame and 4 kg of locks, are put on the same holes.

## Front door

| Way of building | Hole in the wall, mm | All, kg | Weight list, kg |
| --- | --- | --- | --- |
| bought | 920 x 2,057 | 42 (34 to 52) | 28 |
| own | 906 x 2,050 | 33 (31 to 35) | 28 |

Straight-fibre strips in the rear door's two uprights: 0.6 kg, counted above.

## Ways out

| Opening | Clear way, mm | Oval 610 x 432 passes |
| --- | --- | --- |
| bath | 484 x 1,072 | yes |
| bed, sun | 774 x 712 | yes |
| bed, door | 774 x 712 | yes |
| rear door | 560 x 1,780 | yes |

Rear door with the push bar in the way, door at 90°: 493 mm at the bar's height.

## Wind on the road

49.2 m/s (SAF-08), wind factors of the latch study. Whole-plate sum, `plate.csv`: largest stress anywhere, corners and edges too. A tempered pane may see 65 MPa.

| Opening | Factor outwards | Pull, Pa | Outer / inner pane, MPa | Times stronger | 2 times (SAF-08) | Factor at which 2 is reached | Times stronger in the upper case |
| --- | --- | --- | --- | --- | --- | --- | --- |
| garden | 1.55 | 2,298 | 23 / 20 | 2.8 | yes | 2.20 |  |
| kitchen | 1.3 | 1,927 | 9 / 5 | 7.3 | yes | 5.80 |  |
| bath | 1.7 | 2,520 | 20 / 18 | 3.3 | yes | 3.55 | 2.5 at 2.5 |
| bed, sun | 1.7 | 2,520 | 13 / 11 | 5.1 | yes | 5.45 | 4.0 at 2.5 |
| bed, door | 1.7 | 2,520 | 13 / 11 | 5.1 | yes | 5.45 | 4.0 at 2.5 |
| rear door | 1.4 | 2,076 | 26 / 25 | 2.5 | yes | 1.85 |  |

Reserve rear door, bought: rating 1,915 Pa, 0.92 times the wind.

The outer pane alone, if a seal leaks or a tube lets the gas follow the wind: garden 1.3, kitchen 3.6, bath 2.2, bed, sun 2.7, bed, door 2.7, rear door 1.6 times.

Glass sealed at 1,600 m, anywhere from sea level (gas 30 K colder) to 2,600 m (20 K warmer): the wind factor that uses up twice the strength, outwards / inwards: garden 1.63 / 1.54, kitchen 4.55 / 3.15, bath 3.26 / 3.07, bed, sun 3.12 / 2.87, bed, door 3.12 / 2.87, rear door 2.22 / 2.13.

## Leaf with a latch or hinge open

Three latches and three hinges, corners and middle. The glass is not counted as a help, the leaf's twist is left out.

| Opening | Upright, kN m² | Load on the side, N | End one open: corner moves, mm | Middle one open: edge bows, mm | Glass follows, MPa |
| --- | --- | --- | --- | --- | --- |
| bath | 4.0 | 1,353 | 11 | 6 | 6 |
| bed, sun | 4.0 | 1,349 | 5 | 1 | 11 |
| bed, door | 4.0 | 1,349 | 5 | 1 | 11 |
| rear door | 15.7 | 2,116 | 18 | 11 | 4 |

## Height above sea

The gas between sealed panes pushes them apart when the house climbs. Highest climb above the place where the glass was sealed, m, no tube; in brackets with the gas 20 K warmer too. 4,950 means no limit found.

| Opening | Parked, calm | With the road wind | With twice the road wind | Sealed at 1,600 m: height above sea with twice the road wind | the same glass at sea level, 30 K colder, calm / twice the wind, MPa |
| --- | --- | --- | --- | --- | --- |
| garden | 4,950 (4,950) | 4,750 (4,250) | 1,800 (1,250) | 3,300 (2,800) | 9 / 54 |
| kitchen | 3,350 (2,750) | 3,100 (2,500) | 2,800 (2,200) | 4,550 (3,950) | 47 / 52 |
| bath | 4,950 (4,450) | 4,400 (3,800) | 3,650 (3,100) | 5,200 (4,700) | 25 / 43 |
| bed, sun | 3,600 (3,050) | 3,150 (2,600) | 2,650 (2,150) | 4,250 (3,700) | 31 / 43 |
| bed, door | 3,600 (3,050) | 3,150 (2,600) | 2,650 (2,150) | 4,250 (3,700) | 31 / 43 |
| rear door | 4,950 (4,950) | 4,950 (4,800) | 4,000 (3,500) | 5,500 (5,000) | 19 / 53 |

## Breathing tubes

With air in place of argon the triple glass goes from 0.69 to 0.92 W/m²K. Tubes in all six: 1.2 W/K, 38 W at -10 °C outside, average U 1.11. Only in kitchen: 0.1 W/K, 2 W, average 0.95.

## Sun cover for a hot drive

| Garden window and skylight | Sun let in at noon, W | Share | Weight, kg |
| --- | --- | --- | --- |
| nothing | 1,294 | 100% | 0.0 |
| reflecting mats inside | 669 | 52% | 1.3 |
| panels outside the garden, mat inside the skylight | 439 | 34% | 8.6 |
| our outside rollers down | 181 | 14% | 0.3 |
| rollers down and mats inside | 94 | 7% | 1.6 |

## Price, USD

No offer was asked for. garden 1,900 (1,300 to 2,800); kitchen 750 (500 to 1,100); bath 1,400 (900 to 2,200); bed, sun 1,400 (900 to 2,200); bed, door 1,400 (900 to 2,200); rear door 2,200 (1,400 to 3,500); freight 1,500 (500 to 2,500). Together **10,550** (6,400 to 16,500).
