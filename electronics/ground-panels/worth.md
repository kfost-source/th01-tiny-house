# Are the ground panels worth it: results

Written by `worth.py`. SIMULATED with a small balance fitted to the whole-house twin; typical miss 11 days, largest 24 hookup days, before the misses are taken off. No garden, 27 kWh, no snow, no wind. The twin's own rerun (twin_boards.csv) counts.

Days a year: normal / saving mode / hookup needed. Boards propped at 30 degrees unless told.

| Case | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| no ground panels | 192/65/108 | 90/108/168 | 122/67/177 | 121/143/102 | 75/151/140 |
| today's eight, dry days only | 283/45/37 | 130/87/149 | 130/64/172 | 348/16/1 | 116/142/107 |
| today's eight, every day | 295/42/29 | 229/40/96 | 231/53/81 | 361/4/0 | 322/36/7 |
| wet grass way, 8 boards | 283/53/30 | 222/44/99 | 222/57/87 | 359/6/0 | 311/45/8 |
| wet grass way, 6 boards | 260/70/36 | 207/46/112 | 208/52/106 | 351/12/1 | 282/64/19 |
| wet grass way, 4 boards | 241/80/45 | 183/58/124 | 186/52/128 | 329/33/3 | 247/83/36 |
| wet grass way, 2 boards | 219/72/74 | 151/72/142 | 161/56/149 | 266/85/14 | 193/95/78 |
| 8 boards, lighter panels | 274/58/33 | 215/45/105 | 214/53/98 | 356/9/0 | 301/52/12 |
| 4 boards, lighter panels | 239/76/51 | 176/61/128 | 183/48/134 | 315/46/4 | 239/88/39 |
| 8 boards, propped at 50 degrees | 286/50/29 | 223/46/96 | 225/59/81 | 358/6/0 | 312/45/8 |
| 4 boards, propped at 50 degrees | 244/78/43 | 182/60/124 | 186/56/123 | 332/30/3 | 247/84/35 |
| 8 boards, off under 0 C | 273/49/43 | 212/38/115 | 221/56/88 | 359/6/0 | 307/48/10 |
| 4 boards, off under 0 C | 240/71/55 | 180/55/131 | 186/52/128 | 329/33/3 | 246/81/38 |
| 8 boards, a fifth less sun (wind, late set-out, dirt) | 266/65/35 | 210/47/109 | 210/53/103 | 354/10/1 | 288/60/17 |
| 4 boards, a fifth less sun | 231/79/55 | 171/62/132 | 178/50/138 | 300/59/7 | 228/94/44 |
| 8 boards, a fifth less sun and off under 0 C | 261/59/46 | 203/42/120 | 210/52/104 | 354/10/1 | 284/63/18 |
| 4 boards, a fifth less sun and off under 0 C | 231/74/61 | 170/59/137 | 178/49/138 | 300/59/7 | 227/91/47 |

Days with a need for a hookup that each case saves, against none:

| Case | Denver | Minneapolis | Seattle | Phoenix | Atlanta | mean |
|---|---|---|---|---|---|---|
| today's eight, dry days only | 71 | 19 | 5 | 101 | 33 | 46 |
| today's eight, every day | 79 | 72 | 96 | 102 | 133 | 96 |
| wet grass way, 8 boards | 78 | 69 | 90 | 102 | 132 | 94 |
| wet grass way, 6 boards | 72 | 56 | 71 | 101 | 121 | 84 |
| wet grass way, 4 boards | 63 | 44 | 49 | 99 | 104 | 72 |
| wet grass way, 2 boards | 34 | 26 | 28 | 88 | 62 | 47 |
| 8 boards, lighter panels | 75 | 63 | 79 | 102 | 128 | 89 |
| 4 boards, lighter panels | 57 | 40 | 43 | 98 | 101 | 68 |
| 8 boards, propped at 50 degrees | 79 | 72 | 96 | 102 | 132 | 96 |
| 4 boards, propped at 50 degrees | 65 | 44 | 54 | 99 | 105 | 74 |
| 8 boards, off under 0 C | 65 | 53 | 89 | 102 | 130 | 88 |
| 4 boards, off under 0 C | 53 | 37 | 49 | 99 | 102 | 68 |
| 8 boards, a fifth less sun (wind, late set-out, dirt) | 73 | 59 | 74 | 101 | 123 | 86 |
| 4 boards, a fifth less sun | 53 | 36 | 39 | 95 | 96 | 64 |
| 8 boards, a fifth less sun and off under 0 C | 62 | 48 | 73 | 101 | 122 | 81 |
| 4 boards, a fifth less sun and off under 0 C | 47 | 31 | 39 | 95 | 93 | 61 |

Hookup days left in November to February (of 120), as the balance gives them:

| Case | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| no ground panels | 108 | 120 | 120 | 84 | 111 |
| today's eight, dry days only | 15 | 117 | 118 | 8 | 91 |
| today's eight, every day | 5 | 75 | 70 | 0 | 10 |
| wet grass way, 8 boards | 6 | 80 | 77 | 0 | 10 |
| wet grass way, 4 boards | 27 | 105 | 110 | 3 | 33 |

Energy into the battery, kWh a day over the year, before any is thrown away:

| Case | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| today's eight, dry days only | 12.9 | 1.9 | 0.4 | 16.5 | 1.7 |
| today's eight, every day | 15.1 | 11.8 | 10.9 | 17.4 | 13.4 |
| wet grass way, 8 boards | 11.8 | 9.4 | 8.7 | 13.4 | 10.6 |
| wet grass way, 6 boards | 8.8 | 7.1 | 6.5 | 10.1 | 8.0 |
| wet grass way, 4 boards | 5.9 | 4.7 | 4.4 | 6.7 | 5.3 |
| wet grass way, 2 boards | 2.9 | 2.4 | 2.2 | 3.4 | 2.7 |
| 8 boards, lighter panels | 10.6 | 8.4 | 7.7 | 10.4 | 9.5 |
| 4 boards, lighter panels | 5.3 | 4.2 | 3.9 | 5.2 | 4.7 |

Weight aboard with leads, box and gear, and price of the parts (ASSUMED in part, nothing bought):

| Boards | kg | $ |
|---|---|---|
| today's eight | 140 | 3,500 |
| 8, panels on sale (155 kg with the lighter ones) | 191 | 7,100 to 9,200 |
| 6, panels on sale (118 kg with the lighter ones) | 145 | 5,400 to 7,300 |
| 4, panels on sale (80 kg with the lighter ones) | 98 | 3,800 to 5,300 |
| 2, panels on sale (42 kg with the lighter ones) | 51 | 2,100 to 3,400 |

Fit: base use Denver 8.3, Minneapolis 11.0, Seattle 8.9, Phoenix 11.8, Atlanta 11.3 kWh a day; 0.38 for each kelvin under 15 C, 0.29 over 22 C; saving mode leaves 68%; 94% of the battery counts.
