# Ground panels on wet grass, ways compared: results

Written by `wet.py`. CALCULATED; body 500 ohm, bare feet on wet topsoil, coldest morning. Nothing tested.

## Panels and the small converter

Hoymiles HMS-500-1WM-LV: at most 64 V, starts at 22 V, 16 A.

| One board | V, coldest | V open, cell at 65 C | fits | W taken in full sun | mA, both wires held | mA, plus end touched, minus end in wet soil |
| --- | --- | --- | --- | --- | --- | --- |
| today's 430 W panel | 61 | 44 | yes | 430 of 430 | 122 | 94 |
| Renogy 400 W folding | 48 | 36 | yes | 400 of 400 | 97 | 75 |
| two Renogy 200 W flexible, side by side | 29 | 21, under the start | yes | 334 of 400 | 58 | 45 |
| two Sunman 175 W, side by side | 29 | 21, under the start | yes | 320 of 350 | 58 | 45 |

## The 120 V lead

- Live wire touched, bare feet in wet soil: 233 mA of alternating current until the earth-fault device opens, at most 30 ms.
- Live wire and earth wire or house held: 240 mA, at most 29 ms.
- Live and neutral wire held, one in each hand: 240 mA, **no device sees it.**
- After the trip, when one core of a cut lead lies in wet soil: the other core still gives 186 mA until the converters stop, 1 to 2 s.
- Longest trip time by resistance in the way: 500 ohm 29 ms, 1,000 ohm 77 ms, 2,000 ohm 208 ms, 10,000 ohm 2,076 ms.
- Leak that trips it: 120 V over 20 kilo-ohm.

## Ways

| Converters | board | kW on the 120 V side | kW into the battery | W on each house inverter | lead loss | leads, kg | kg against today |
| --- | --- | --- | --- | --- | --- | --- | --- |
| today, for comparison | today's 430 W panel | 3.05 | 3.28 | | | 7 | 0 |
| at the board | today's 430 W panel | 3.23 | 3.00 | 1643 | 1.8% | 8 | +18 |
| at the board | Renogy 400 W folding | 3.01 | 2.80 | 1528 | 1.7% | 8 | -2 |
| at the board | two Renogy 200 W flexible, side by side | 2.52 | 2.34 | 1275 | 1.4% | 8 | +38 |
| at the board | two Sunman 175 W, side by side | 2.41 | 2.24 | 1221 | 1.3% | 8 | +2 |
| at the house | today's 430 W panel | 3.17 | 2.94 | 1643 | 3.6% | 13 | +24 |
| at the house | Renogy 400 W folding | 2.90 | 2.69 | 1528 | 5.2% | 13 | +3 |
| at the house | two Renogy 200 W flexible, side by side | 2.36 | 2.19 | 1275 | 7.6% | 20 | +52 |
| at the house | two Sunman 175 W, side by side | 2.25 | 2.09 | 1221 | 7.9% | 20 | +16 |

Converters for eight boards: $1,320. Box: $700 to 2,500 with 120 V leads, $900 to 3,000 with low-voltage leads (ASSUMED). Eight folding panels: $4,136; sixteen Renogy 200 W: $3,888.

Battery gone in full sun, four boards still feeding, 20 ms until they are cut off: the 48 V bus rises from 56.8 to about 76 V.
