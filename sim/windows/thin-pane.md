# Garden window: thin middle pane, failed seal

Written by `python sim/windows/thin_pane.py`. CALCULATED; two numbers are the two plate methods, sums of shapes / grid of points. Glass sealed at 1,600 m, panes 3.9 | 1.1 | 3.2 + 3.2 mm.

## Middle pane, both halves of the gap closed

Worse of loose and stiffly glued inner sheets. Pull in MPa.

| Air | Wind | Largest pull | the same at twice the wind | Least room to its neighbours, mm |
| --- | --- | --- | --- | --- |
| sea level, -10 °C | no wind | 1 / 1 | 1 / 1 | 5.4 / 5.4 |
| sea level, -10 °C | road | 7 / 7 | 19 / 18 | 5.4 / 5.4 |
| sea level, -10 °C | truck a lane apart | 10 / 10 | 26 / 24 | 5.2 / 5.2 |
| sea level, -10 °C | truck very close | 13 / 13 | 33 / 29 | 5.1 / 5.1 |
| sea level, -10 °C | storm on the window | 8 / 7 | 19 / 18 | 5.2 / 5.2 |
| sea level, -10 °C | the same, a window open | 12 / 12 | 30 / 27 | 5.0 / 5.0 |
| sea level, -30 °C | no wind | 1 / 1 | 1 / 1 | 3.9 / 3.9 |
| sea level, -30 °C | road | 7 / 6 | 19 / 18 | 4.0 / 4.0 |
| sea level, -30 °C | truck a lane apart | 10 / 10 | 27 / 25 | 3.9 / 3.9 |
| sea level, -30 °C | truck very close | 13 / 12 | 35 / 30 | 3.9 / 3.9 |
| sea level, -30 °C | storm on the window | 7 / 7 | 20 / 19 | 4.1 / 4.1 |
| sea level, -30 °C | the same, a window open | 13 / 12 | 32 / 28 | 3.9 / 3.9 |
| sea level, mild | no wind | 1 / 1 | 1 / 1 | 7.6 / 7.6 |
| sea level, mild | road | 8 / 7 | 19 / 17 | 7.4 / 7.4 |
| sea level, mild | truck a lane apart | 11 / 10 | 25 / 23 | 7.2 / 7.2 |
| sea level, mild | truck very close | 13 / 13 | 32 / 28 | 7.0 / 7.0 |
| sea level, mild | storm on the window | 8 / 7 | 18 / 17 | 7.0 / 7.0 |
| sea level, mild | the same, a window open | 12 / 11 | 27 / 25 | 6.8 / 6.8 |
| 2,600 m, 10 °C, strong sun | no wind | 1 / 1 | 1 / 1 | 20.0 / 20.0 |
| 2,600 m, 10 °C, strong sun | road | 5 / 5 | 13 / 13 | 19.2 / 19.2 |
| 2,600 m, 10 °C, strong sun | truck a lane apart | 7 / 7 | 19 / 18 | 18.6 / 18.6 |
| 2,600 m, 10 °C, strong sun | truck very close | 9 / 9 | 23 / 22 | 18.2 / 18.2 |
| 2,600 m, 10 °C, strong sun | storm on the window | 3 / 3 | 9 / 8 | 19.4 / 19.4 |
| 2,600 m, 10 °C, strong sun | the same, a window open | 5 / 5 | 15 / 14 | 18.3 / 18.3 |

Plain glass takes about 23.3 MPa in a short gust (ASTM E1300, from memory).

## Seal failed, the wind on one pane alone, sea level

Outer pane alone: the leak goes to the room. Inner pair alone: the leak goes outdoors.

| Air | Wind | Outer pane: MPa | times until its limit | Inner pair, loose: MPa | times until its limit |
| --- | --- | --- | --- | --- | --- |
| 20 °C | road | 29 / 29 | 2.4 / 2.4 | 22 / 21 | 3.3 / 3.4 |
| 20 °C | truck a lane apart | 37 / 37 | 1.8 / 1.9 | 27 / 27 | 2.5 / 2.6 |
| 20 °C | truck very close | 44 / 43 | 1.5 / 1.6 | 32 / 31 | 2.1 / 2.2 |
| 20 °C | storm on the window | 26 / 25 | 2.8 / 2.8 | 19 / 19 | 3.8 / 3.9 |
| 20 °C | the same, a window open | 36 / 35 | 1.9 / 2.0 | 26 / 26 | 2.6 / 2.7 |
| -10 °C | road | 32 / 32 | 2.1 / 2.2 | 24 / 23 | 2.9 / 3.0 |
| -10 °C | truck a lane apart | 41 / 40 | 1.6 / 1.7 | 30 / 30 | 2.2 / 2.3 |
| -10 °C | truck very close | 48 / 47 | 1.4 / 1.4 | 35 / 35 | 1.9 / 2.0 |
| -10 °C | storm on the window | 28 / 28 | 2.5 / 2.5 | 21 / 21 | 3.4 / 3.5 |
| -10 °C | the same, a window open | 39 / 39 | 1.7 / 1.8 | 29 / 28 | 2.4 / 2.4 |
| -30 °C | road | 35 / 34 | 2.0 / 2.0 | 26 / 25 | 2.7 / 2.8 |
| -30 °C | truck a lane apart | 44 / 43 | 1.5 / 1.6 | 33 / 32 | 2.1 / 2.2 |
| -30 °C | truck very close | 52 / 50 | 1.3 / 1.3 | 38 / 37 | 1.8 / 1.8 |
| -30 °C | storm on the window | 30 / 30 | 2.3 / 2.3 | 22 / 22 | 3.1 / 3.2 |
| -30 °C | the same, a window open | 42 / 42 | 1.6 / 1.6 | 31 / 31 | 2.2 / 2.3 |
