# Loose ground panels: results

Written by `cut_lead.py`. CALCULATED; body 500 ohm, bare feet, coldest morning. Nothing tested.

## One damaged plus lead, today's wiring, by ground

122 V. Time: ring sensor (longest of the maker), relay 10 ms, contactor 12 ms.

| Ground | ohm-metre | mA through the person | open after, set at 10 mA | set at 30 mA | allowed for that step |
|---|---|---|---|---|---|
| wet topsoil | 10 | 237 | 92 ms | 92 ms | 40 ms |
| moist soil | 100 | 187 | 92 ms | 92 ms | 40 ms |
| dry soil or dry grass | 1,000 | 61 | 92 ms | 202 ms | 150 ms |
| washed gravel wet | 5,000 | 15 | 252 ms | not seen | no limit |
| asphalt wet | 10,000 | 8 | not seen | not seen | no limit |

## Lead cut through: plus end touched, minus end in the soil, mA

| Panels, volts | wet topsoil (10) | moist soil (100) | dry soil (1,000) |
|---|---|---|---|
| today, two in a row, 122 | 189 | 62 | 8 |
| F, four folding panels in a row, 193 | 300 | 99 | 13 |
| G, one folding panel, 48 | 75 | 25 | 3 |

## Steps of the inverter rule against this sensor

| Step, mA | allowed, ms | set at 10 mA | set at 30 mA |
|---|---|---|---|
| 30 | 300 | 202 | 252 |
| 60 | 150 | 92 | 202 |
| 150 | 40 | 92 | 92 |

## How dry is dry (standing only, soil the only way back)

For 20 mA at most, two discs of 16 cm must read at least:

| Volts | kilo-ohm between the discs | same as soil of, ohm-metre |
|---|---|---|
| 122 (today, two in a row) | 23 | 3,729 |
| 97 (folding panel, two in a row) | 18 | 2,888 |
| 48 (folding panel alone) | 8 | 1,277 |

What those discs would read: wet topsoil 0.1 kilo-ohm, moist soil 0.6 kilo-ohm, dry soil or dry grass 6.2 kilo-ohm, washed gravel wet 31.0 kilo-ohm, asphalt wet 62.0 kilo-ohm.

## Panels

| Panel | W | cold volts, one / two in a row | kg each | eight, kg against today (low, middle, high) | price each |
|---|---|---|---|---|---|
| Today: Sunman 430 F on honeycomb backs | 430 | 61 / 122 | 13.75 | +0 / +0 / +0 | not read |
| Sunman 430 F tied on a glass-fibre tube frame | 430 | 61 / 122 | 11.9 | -20 / -15 / -6 | not read |
| Sunman 430 F on 6 mm honeycomb with glass-fibre skins | 430 | 61 / 122 | 13.6 | -5 / -1 / +6 | not read |
| Renogy 400 W folding, legs built in | 400 | 48 / 97 | 11.2 | -20 / -20 / -0 | $517 |
| EcoFlow 400 W folding, case as stand | 400 | not read | 16.0 | +18 / +18 / +18 | not read |

## Systems with each panel

| System | panel | volts across both cores | mA, both cores held | to earth after one failure | kg against today (low, middle, high) | parts, USD | lead loss, % |
|---|---|---|---|---|---|---|---|
| E. Today's wiring with a ring sensor on each half's leads, two double contactors, pilot wire | Today | 122 | 244 | 122 V until the contactors open | +2 / +3 / +5 | 700 to 1,500 | 1.7 |
| E. Today's wiring with a ring sensor on each half's leads, two double contactors, pilot wire | Renogy 400 W folding, legs built in | 97 | 193 | 97 V until the contactors open | -18 / -17 / +5 | 700 to 1,500 | 2.5 |
| F. Isolated solar controller, four in a row | Today | 244 | 487 | none | +5 / +6 / +8 | 1,700 to 2,600 | 0.9 |
| F. Isolated solar controller, four in a row | Renogy 400 W folding, legs built in | 193 | 387 | none | -15 / -14 / +7 | 1,700 to 2,600 | 1.3 |
| G. Isolated microinverters at the house, each panel alone | Renogy 400 W folding, legs built in | 48 | 97 | none | +14 / +17 / +42 | 1,800 to 3,800 | 5.2 |
