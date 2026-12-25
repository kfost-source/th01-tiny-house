# Winter food without mushrooms

**Question (SYS-014):** in winter mode the garden gives about 188 g/day without mushrooms, and 300 is asked. What can fill the gap of 112 g/day without spores?
**Answer: leave all 2.5 m² of the leaf shelves on in winter, not 1.0 m². That gives about 324 g/day (221 to 453), adds no weight and about 6 minutes of work a day, and needs about 2.9 kWh/day more outside power.** CALCULATED from ASSUMED yields with the crop program unchanged. Nothing has been grown.

It counts for Minneapolis and Seattle from November to February. Denver, Phoenix and Atlanta stay above 300 g/day on average without mushrooms (385, 492 and 354).

## What the crop program says

`python garden/spore_free_winter.py`, table in `spore_free_winter.csv`. Lamps of 2.9 µmol/J. Mean of the two cities and four months. Power is lamps and climate together; all that is added comes from outside.

| Beds | g/day (low to high) | Light, mol/day | Power, kWh/day | More than today | Work, min/day |
| --- | --- | --- | --- | --- | --- |
| Today's winter mode without mushrooms: 1.0 m² shelves, 0.5 m² shoots | 189 (133 to 253) | 19 | 6.4 | | 10 |
| Shelves 1.5 m² | 247 (171 to 337) | 26 | 7.4 | 1.0 | 12 |
| Shelves 2.0 m² | 287 (197 to 396) | 33 | 8.4 | 1.9 | 13 |
| **All shelves, 2.5 m²** | **324 (221 to 453)** | 40 | 9.3 | **2.9** | 15 |
| Today's shelves and 0.3 m² more shoots | 257 (185 to 338) | 22 | 6.9 | 0.4 | 14 |
| All shelves and 0.3 m² more shoots | 378 (263 to 519) | 43 | 9.8 | 3.3 | 19 |

In the fifth row 54 g comes from the shoots and 14 g from more lettuce in place of chard. At low yields every row misses 300. Up to 1.0 m² of one crop is allowed here; the brief's winter mode has 0.5.

## Crop by crop, to add 100 g/day

| Crop | Bed | Light, mol/day | Lamp power, kWh/day | Weight added | Work, min/day | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Lettuce | 0.85 m² | 12 | 1.3 | 0, the shelves rest in winter anyway | 3.4 | Best first step |
| Chard | 1.25 m² | 17 | 1.9 | 0 | 3.7 | Best for vitamin A |
| Spinach | 1.46 m² | 20 | 2.2 | 0 | 5.9 | |
| Basil | 1.35 m² | 19 | 2.0 | 0 | 5.4 | More than two people want |
| Kale | 1.76 m² | 25 | 2.6 | 0 | 5.3 | |
| Pea shoots | 0.56 m² | 5.6 | 0.6 | about 19 kg if new shelf is needed, less in the mushroom box's place; 1.7 kg of seed a month | 6.7 | Mostly stored food; clean tests first (SAF-19) |
| Jar sprouts, mung or lentil | jars, 0.1 m² | 0 | 0 | about 2 kg and 0.9 to 1.5 kg of seed a month | 5 | Riskiest food in the house: five clean batches first (about 660 USD), then always cooked |
| Forced chicory | 0.1 m², dark box | 0 | 0 | about 5 kg of roots a month, and a box | 3 | Roots must be bought or grown outdoors, and kept at 0 to 2 °C in damp air, which no design has |

**Labels.** Lettuce to pea shoots: CALCULATED from `crops.csv` at its planned light. Power is for the lamps alone; the climate machine adds about a third. Seed for shoots: 150 g gives about 266 g of shoots in the plan. Sprouts: 2 to 3.5 g from a gram of seed, 2 to 6 days, SOURCED from a [seed seller](https://sproutpeople.org/mung-bean-sprouts/). Chicory: 5.4 to 6.3 lb a square foot from 25 roots, 18 to 30 days in the dark at 18 °C, SOURCED [Connecticut trial](https://PORTAL.CT.GOV/-/media/caes/documents/publications/bulletins/b967pdf.pdf); 160 g a root ASSUMED. Weight and work of the last three: ASSUMED.

## Recommendation

1. **Shelves first.** It needs no new part, only a changed winter mode.
2. **If outside power is short,** put 0.3 m² of shoots where the mushroom box stood: 54 g/day more for 0.4 kWh/day. Alone it does not reach 300.
3. **Jar sprouts** only as a reserve, after the tests. They are the only choice that needs neither power nor a cold store.
4. **Leave chicory out** unless someone supplies the roots.

## What it does not solve

- **Outside power.** Winter mode already leans on it in these months. Without it none of the lamp rows work.
- **SYS-013** still asks for six groups with mushrooms, and for 15 crops only from March to October.
- **Early March:** the vines restart then, and the harvest stays low for weeks (`calendar.md`). Keep the shelves full until the vines bear.
- **Moisture:** 21 mol/day more light means about 3.6 L/day more water to catch. The crop program holds it inside the machine's limit; the house model has not been run on it.
- Only a hand check by the author: 1.0 x 14 x 8.37 + 1.0 x 14 x 5.72 + 0.5 x 14 x 5.29 + 0.5 x 10 x 18 = 324 g/day. No separate reviewer yet.
