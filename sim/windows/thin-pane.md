# Garden window: thin middle pane, failed seal

Written by `python sim/windows/thin_pane.py`. CALCULATED; two numbers are the two plate methods, sums of shapes / grid of points. Glass sealed at 1,600 m, panes 3.9 | 1.1 | 3.2 + 3.2 mm.

## Middle pane, both halves of the gap closed

Worse of loose and stiffly glued inner sheets. Pull in MPa.

| Air | Wind | Largest pull | the same at twice the wind | Least room to its neighbours, mm |
| --- | --- | --- | --- | --- |
| sea level, -10 °C | no wind | 1 / 1 | 1 / 1 | 5.3 / 5.3 |
| sea level, -10 °C | road | 11 / 11 | 29 / 25 | 4.9 / 4.9 |
| sea level, -10 °C | truck a lane apart | 16 / 15 | 40 / 34 | 4.7 / 4.7 |
| sea level, -10 °C | truck very close | 20 / 18 | 50 / 42 | 4.5 / 4.5 |
| sea level, -10 °C | storm on the window | 12 / 11 | 28 / 25 | 4.8 / 4.8 |
| sea level, -10 °C | the same, a window open | 19 / 17 | 44 / 37 | 4.5 / 4.5 |
| sea level, -30 °C | no wind | 1 / 1 | 1 / 1 | 3.8 / 3.8 |
| sea level, -30 °C | road | 11 / 11 | 30 / 26 | 3.6 / 3.6 |
| sea level, -30 °C | truck a lane apart | 17 / 15 | 42 / 36 | 3.4 / 3.4 |
| sea level, -30 °C | truck very close | 21 / 19 | 52 / 44 | 3.3 / 3.3 |
| sea level, -30 °C | storm on the window | 12 / 12 | 31 / 26 | 3.6 / 3.6 |
| sea level, -30 °C | the same, a window open | 20 / 18 | 48 / 40 | 3.3 / 3.3 |
| sea level, mild | no wind | 1 / 1 | 1 / 1 | 7.6 / 7.6 |
| sea level, mild | road | 11 / 11 | 27 / 24 | 6.8 / 6.8 |
| sea level, mild | truck a lane apart | 16 / 15 | 38 / 32 | 6.6 / 6.6 |
| sea level, mild | truck very close | 20 / 18 | 46 / 39 | 6.4 / 6.4 |
| sea level, mild | storm on the window | 11 / 11 | 26 / 22 | 6.7 / 6.7 |
| sea level, mild | the same, a window open | 17 / 16 | 40 / 34 | 6.3 / 6.3 |
| 2,600 m, 10 °C, strong sun | no wind | 1 / 1 | 1 / 1 | 20.1 / 20.1 |
| 2,600 m, 10 °C, strong sun | road | 8 / 8 | 20 / 18 | 18.0 / 18.0 |
| 2,600 m, 10 °C, strong sun | truck a lane apart | 12 / 11 | 29 / 25 | 17.5 / 17.5 |
| 2,600 m, 10 °C, strong sun | truck very close | 15 / 14 | 35 / 30 | 17.3 / 17.3 |
| 2,600 m, 10 °C, strong sun | storm on the window | 5 / 5 | 14 / 13 | 18.2 / 18.2 |
| 2,600 m, 10 °C, strong sun | the same, a window open | 9 / 8 | 23 / 20 | 17.1 / 17.1 |

Plain glass takes about 23.3 MPa in a short gust (ASTM E1300, from memory).

## Seal failed, the wind on one pane alone, sea level

Outer pane alone: the leak goes to the room. Inner pair alone: the leak goes outdoors.

| Air | Wind | Outer pane: MPa | times until its limit | Inner pair, loose: MPa | times until its limit |
| --- | --- | --- | --- | --- | --- |
| 20 °C | road | 37 / 36 | 1.8 / 1.9 | 27 / 26 | 2.5 / 2.7 |
| 20 °C | truck a lane apart | 47 / 45 | 1.4 / 1.5 | 34 / 33 | 1.9 / 2.0 |
| 20 °C | truck very close | 55 / 53 | 1.2 / 1.3 | 41 / 39 | 1.6 / 1.7 |
| 20 °C | storm on the window | 32 / 31 | 2.1 / 2.2 | 24 / 23 | 2.9 / 3.1 |
| 20 °C | the same, a window open | 45 / 43 | 1.5 / 1.6 | 33 / 32 | 2.0 / 2.1 |
| -10 °C | road | 40 / 39 | 1.6 / 1.7 | 30 / 29 | 2.3 / 2.4 |
| -10 °C | truck a lane apart | 52 / 50 | 1.3 / 1.3 | 38 / 37 | 1.7 / 1.8 |
| -10 °C | truck very close | 61 / 58 | 1.1 / 1.1 | 45 / 43 | 1.5 / 1.6 |
| -10 °C | storm on the window | 35 / 35 | 1.9 / 2.0 | 26 / 25 | 2.6 / 2.8 |
| -10 °C | the same, a window open | 49 / 48 | 1.3 / 1.4 | 37 / 35 | 1.8 / 1.9 |
| -30 °C | road | 43 / 42 | 1.5 / 1.6 | 32 / 31 | 2.1 / 2.2 |
| -30 °C | truck a lane apart | 56 / 54 | 1.2 / 1.2 | 41 / 40 | 1.6 / 1.7 |
| -30 °C | truck very close | 66 / 63 | 1.0 / 1.0 | 49 / 46 | 1.4 / 1.4 |
| -30 °C | storm on the window | 38 / 37 | 1.8 / 1.9 | 28 / 27 | 2.4 / 2.6 |
| -30 °C | the same, a window open | 53 / 51 | 1.2 / 1.3 | 39 / 38 | 1.7 / 1.8 |
