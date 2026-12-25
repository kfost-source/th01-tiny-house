# Winter food without mushrooms

**Overtaken in part, 25 December 2026:** yearly food totals on this page (such as 629, 620, 409 or 324 g a day) come from the food study's older model, with no loss of leaves. Newest figures: [garden care](garden-care.md).

**Question (SYS-014):** in winter mode the garden gives about 188 g/day without mushrooms, and 300 is asked. What can fill the gap of 112 g/day without spores?
**Answer: keep all 2.5 m² of leaf shelves on in winter instead of 1.0 m². That gives about 324 g/day (221 to 453) for about 2.9 kWh/day more outside power and 6 minutes more work.** CALCULATED from ASSUMED yields with the crop program unchanged. Nothing has been grown. **It only just works, and on two conditions:**

1. **Up to 1.0 m² of one crop.** The brief's winter mode allows 0.5; with that limit the same shelves give 297 g/day, a miss.
2. **The 2.5 m² of shelves exist only in the plan of DEC-021,** which turns 0.5 m² of root trays into leaf trays. `params/th01.yaml` still has 2.0 m²: 287 g/day, a miss. Beyond that plan nothing is added in weight.

It counts for Minneapolis and Seattle from November to February. Denver, Phoenix and Atlanta stay above 300 g/day on average without mushrooms (385, 492 and 354).

## What the crop program says

`python garden/spore_free_winter.py`, table in `spore_free_winter.csv`. Lamps of 2.9 µmol/J. Mean of the two cities and four months. Power is lamps and climate together; all that is added comes from outside.

| Beds | g/day (low to high) | Light, mol/day | Power, kWh/day | More than today | Work, min/day |
| --- | --- | --- | --- | --- | --- |
| Today's winter mode without mushrooms: 1.0 m² shelves, 0.5 m² shoots | 189 (133 to 253) | 19 | 6.4 | | 10 |
| Shelves 1.5 m² | 247 (171 to 337) | 26 | 7.4 | 1.0 | 12 |
| Shelves 2.0 m² | 287 (197 to 396) | 33 | 8.4 | 1.9 | 13 |
| All shelves, 0.5 m² of one crop at most | 297 (201 to 412) | 40 | 9.3 | 2.9 | 16 |
| **All shelves, 2.5 m²** | **324 (221 to 453)** | 40 | 9.3 | **2.9** | 15 |
| Today's shelves and 0.3 m² more shoots | 243 (175 to 319) | 22 | 6.9 | 0.4 | 13 |
| All shelves and 0.3 m² more shoots | 378 (263 to 519) | 43 | 9.8 | 3.3 | 19 |

At low yields every row misses 300. Unless a row says otherwise, larger shelves may hold 1.0 m² of one crop.

**Outside power in all,** before 9% of losses: 3.8 kWh/day today, **6.7 with all shelves lit;** in the worst month, December in Minneapolis, 8.3 and 11.0.

The 324 has 37 g of basil a day, more than two people want. With 0.4 m² of spinach and 0.1 of basil it is about 322.

## Crop by crop, to add 100 g/day

| Crop | Bed | Light, mol/day | Lamp power, kWh/day | Weight added | Work, min/day | Note |
| --- | --- | --- | --- | --- | --- | --- |
| Lettuce | 0.85 m² | 12 | 1.3 | 0, the shelves rest in winter anyway | 3.4 | Best first step |
| Chard | 1.25 m² | 17 | 1.9 | 0 | 3.7 | Best for vitamin A |
| Spinach | 1.46 m² | 20 | 2.2 | 0 | 5.9 | |
| Basil | 1.35 m² | 19 | 2.0 | 0 | 5.4 | More than two people want |
| Kale | 1.76 m² | 25 | 2.6 | 0 | 5.3 | |
| Pea shoots | 0.56 m² | 5.6 | 0.6 | about 19 kg if new shelf is needed, less in the mushroom box's place; 1.7 kg of seed a month | 6.7 | Mostly stored food; clean tests first (SAF-19) |
| Jar sprouts, mung or lentil | jars, 0.1 m² | 0 | 0 | about 2 kg and 0.9 to 1.5 kg of seed a month | 5 | **Counts for nothing in SYS-014,** which leaves jar sprouts out. Riskiest food in the house: five clean batches first (about 660 USD), a new test for each new seed lot, always cooked |
| Forced chicory | 0.1 m², dark box | 0 | 0 | about 5 kg of roots a month, and a box | 3 | Roots must be bought or grown outdoors, and kept at 0 to 2 °C in damp air, which no design has |

**Labels.** Lettuce to pea shoots: CALCULATED from `crops.csv` at its planned light. Power is for the lamps alone; the climate machine adds about a third. Seed for shoots: 150 g gives about 266 g of shoots in the plan. Sprouts: 2 to 3.5 g from a gram of seed, 2 to 6 days, SOURCED from a [seed seller](https://sproutpeople.org/mung-bean-sprouts/). Chicory: 5.4 to 6.3 lb a square foot from 25 roots, 18 to 30 days in the dark at 18 °C, SOURCED [Connecticut trial](https://PORTAL.CT.GOV/-/media/caes/documents/publications/bulletins/b967pdf.pdf); 160 g a root ASSUMED. Weight and work of the last three: ASSUMED.

## Recommendation

1. **Shelves first,** with DEC-021's leaf trays and 1.0 m² of one crop allowed. More raw leaves then come from the nutrient loops, so the rules of [loop hygiene](loop-hygiene.md) come first.
2. **If outside power is short,** put 0.3 m² of shoots where the mushroom box stood: 54 g/day more for 0.4 kWh/day. It needs trays and a lamp there, and they are always cooked before anyone eats them raw. Alone it does not reach 300.
3. **Jar sprouts** only as a reserve for bad days, after the tests. They need neither power nor a cold store, but they do not close this gap on paper.
4. **Leave chicory out** unless someone supplies the roots.

## What it does not solve

- **Outside power.** Winter mode already leans on it in these months. Without it none of the lamp rows work.
- **SYS-013** still asks for six groups with mushrooms, and for 15 crops only from March to October.
- **Early March:** the vines restart then, and the harvest stays low for weeks (`calendar.md`). Keep the shelves full until the vines bear.
- **Moisture:** 21 mol/day more light means about 3.6 L/day more water to catch. The crop program holds it inside the machine's limit; the house model is still to be run on it.
- **Checked** by a separate reviewer together with the small trial: 8 findings, 3 serious, corrected here. Hand check: 1.0 x 14 x 8.37 + 1.0 x 14 x 5.72 + 0.5 x 14 x 5.29 + 0.5 x 10 x 18 = 324 g/day.
