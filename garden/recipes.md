# Light and nutrient recipes

**Question (brief 4.7, 4.8):** what light and what plant food does each zone get, using the dosing machine as it is?
**Answer:** three nutrient loops at three strengths, plain water for shoots, and four light programs. Proposal, untested. The food study owns the dosing interface and may change the loops.

## Nutrient loops

| Loop, 43 L each | Crops | Salt strength, mS/cm | pH | mL of each stock A, B, C in a litre |
| --- | --- | --- | --- | --- |
| 1 Leaves | Lettuce, chard, kale, spinach, basil, parsley, green onion, radish, beet | 1.6 | 6.0 | 4.6 |
| 2 Fruit | Cucumber, tomato, pepper, climbing bean, strawberry | 2.0 | 5.8 | 5.7 |
| 3 Roots | Potato, sweet potato | 1.8 | 5.8 | 5.2 |
| None | Pea and radish shoots | Plain drinking water | as it is | 0 |
| By hand | Seedlings, once the first true leaf shows | 1.0 | 5.8 | 2.9 |

| mg/L in the loop | N | P | K | Ca | Mg | S | Fe |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Loop 1 | 157 | 32 | 221 | 111 | 27 | 36 | 1.0 |
| Loop 3 | 177 | 36 | 248 | 124 | 30 | 40 | 1.2 |
| Loop 2 | 196 | 41 | 276 | 138 | 34 | 45 | 1.3 |

- **Where the values come from:** the machine's own crop settings, version 3.11.0: greens and herbs 1.5, cucumber 2.0, tomato 2.4, pepper 1.8, strawberry 1.6 mS/cm, pH 5.5 to 6.0. The mg/L are CALCULATED from its stock list (`year/nutrients.csv`). Its micronutrient mix has no published composition here.
- **Cross-check:** [Oklahoma State](https://extension.okstate.edu/fact-sheets/electrical-conductivity-and-ph-guide-for-hydroponics) gives lettuce 1.2 to 1.8, basil 1.0 to 1.6, cucumber 1.7 to 2.0, tomato 2.0 to 4.0, peppers 0.8 to 1.8, strawberry 1.8 to 2.2 (SOURCED). [Kentucky](https://ccd.uky.edu/sites/default/files/2026-02/ccd-cp-63_hydrolettuce-updated_accessible.pdf) gives seedlings 1.0.
- **Loop 2 is a compromise.** It is a little strong for peppers and at the weak end for tomatoes, and its pH is above the 5.0 to 5.5 that Oklahoma gives for cucumber. Cucumber gives most of its food, so 2.0 follows the cucumber. With an old, thirsty crop in July go down to 1.7.
- **Strengths of loops 1 and 3** follow the food study, section 7, which owns them.
- **Potatoes:** 1.8 is ASSUMED. In NASA's film trial many tubers had damaged skin, perhaps from salt drying on them, so keep the clay moist.
- **Water:** 18 to 22 °C (brief). Oklahoma calls 22 to 24 °C best, but warm water carries more root disease. Nothing in the house cools it yet (M-18).
- **Change:** proposed, one whole loop every two weeks, changed just before its refill, so each 43 L loop is new every six weeks and about 17 L a week goes to waste, rinsing included, in place of 20 ([loop hygiene](loop-hygiene.md)). Oklahoma advises every two weeks. The small change relies on measuring; a laboratory test of the solution now and then would show which salt runs short.
- **Never:** stock A and B together undiluted, acid near chlorine, or a pH meter reading trusted without its monthly check.

## Light

| Zone | Light a day, mol/m² | Hours | Brightness at the leaves, µmol/m²/s | Notes |
| --- | --- | --- | --- | --- |
| Leaves | 14 | 16 | 243, all lamp | Spinach bolts in long days: 14 hours, or shade its corner |
| Sun wall | 20 | 16 | 347, sun first | Fan or finger on the flowers; cucumber sets fruit without |
| Root trays | 25 | 12 | 579, sun first | A dark night is a must: on film with clay NASA got 213 g of dry tubers a plant at 12 hours and 30 at 24 (SOURCED, `reports/gate-1/weight-savings.md`) |
| Shoots | 11 | 16 | 191 | Dark and covered for the first 3 days |
| Seedlings | 10 | 16 | 174 | ASSUMED |

**What the sun gives through the glass is little,** so lamps carry most of it. Average of the season, mol/m²/day (older floor plan B, managed shades, before the new outside screens):

| | Denver | Phoenix | Atlanta | Minneapolis | Seattle |
| --- | --- | --- | --- | --- | --- |
| Sun wall, winter / summer | 12.6 / 3.5 | 8.6 / 3.6 | 10.4 / 3.4 | 9.1 / 3.5 | 6.7 / 4.7 |
| Root trays, winter / summer | 5.5 / 3.3 | 4.0 / 4.1 | 4.8 / 3.2 | 3.7 / 2.8 | 2.6 / 3.8 |

- **The brief's "sun first" root trays are lamp trays.** The sun brings a tenth to a quarter of their 25 mol.
- **Lamp hours: 6:00 to 22:00,** root trays 8:00 to 20:00. No grow light while people sleep; the pillow stays at 1 lux or less (VT-15). Cooking may dim or stop the lamps; make the light up later the same day.
- **Three lamp channels are needed, the electrical design has two** (40 and 60%): the root trays have their own hours and twice the brightness. A timer on that one lamp would do.
- **Winter mode:** leaves on 1.0 m² and shoots only. Same recipe, other beds dark and drained.
- **Low battery:** first the root trays, then the sun wall, then the leaves. Shoots last. Light missed is not made up the next day beyond 17 mol for leaves.

## Air

18 to 26 °C by day, 16 to 20 at night, 50 to 70% humidity in the garden, a gentle draught over all leaves. ASSUMED growing practice, within the climate study's limits.
