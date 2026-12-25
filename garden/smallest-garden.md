# The smallest garden that still gives food

2026-12-25. For a house that lives off the grid. `python garden/smallest_garden.py`. CALCULATED from ASSUMED yields (`crops.csv`); nothing has been grown. Checked by a separate reviewer; the corrections still need a second review.

**Result: 1.1 kWh a day for lamps gives about 84 g of fresh food on a fully lit day for two people** (72 to 110), from one high shelf of lettuce and chard and one low shelf of pea shoots. With pumps and the climate machine's extra work about 1.4 kWh. Everything else in the garden is dark.

**Lit days are rare off the grid.** With six roof panels and normal living the house twin gives this garden 1 to 21 g a day over the year (Atlanta 1, Minneapolis 2, Seattle and Phoenix 12, Denver 21; the twin's figures less the loss of shoots; SIMULATED, `sim/twin/offgrid.csv`, branch `gate5/digital-twin`). 84 g every day needs a hookup. **For long stays off the grid shoots alone are the better choice:** 2 to 21 g a day living normally, 18 to 32 with the lamps on until the battery is nearly empty, without loops, acid or dosing machine.

**It is a bowl of salad, not a meal.** About 51 g of it are pea shoots, which live mostly on their seed: stored food made fresh. Only about 33 g are won from light.

| Step | Lit | Lamps, kWh/day | Pumps | Climate machine, more | **All that is extra, kWh/day** | Draw with all lit | Hours, leaves / shoots | Food on a lit day, g (low to high) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alive, hardly any food | 1 high shelf, dim | 0.22 | 0.02 | 0.06 | **0.3** | 54 W | 4.1 / – | 0 |
| Shoots only | 1 low shelf | 0.40 | 0.02 | 0.10 | **0.5** | 54 W | – / 7.4 | 51 (47 to 62) |
| Smallest with food | 1 high of leaves, 1 low of shoots | 1.07 | 0.06 | 0.28 | **1.4** | 109 W | 12.3 / 7.4 | 84 (72 to 110) |
| Small | 2 high, 2 low | 2.14 | 0.10 | 0.56 | **2.8** | 217 W | 12.3 / 7.4 | 169 (144 to 220) |
| Winter garden | 2 high, 2 low | 2.36 | 0.22 | 0.62 | **3.2** | 217 W | 14.4 / 7.4 | 180 (152 to 236) |

The high shelves are counted here as one large mat, 0.46 m². The loose trays now planned have 0.44, so 5% fewer leaves, about 2 g a shelf. A loss of 15% of leaves, herbs and shoots is in all likely and high figures, since 25 December 2026 for shoots too.

**For the simulation of the days:** one lit shelf draws 54 W, no more is built in. Any time between 6:00 and 22:00 will do. **The leaves need 12 hours and more, so on a short winter day about 3 of them come from the battery.** Count a state for the shelves (growing, alive, resting, days until the next food), not grams for each lit day.

## More than salad: which crop pays

Lamps only; with the climate machine's extra work every figure falls by a tenth to a third, and cucumber drops just behind lettuce.

| Crop | g for each lamp kWh | g for each m² a day |
| --- | --- | --- |
| Pea shoots, radish shoots (mostly from seed) | 127 | 153 |
| Cucumber, with the window's sun | 63 | 88 |
| Lettuce | 59 | 85 |
| Tomato, with the sun | 55 | 77 |
| Radish | 44 | 74 |
| Chard | 41 | 58 |
| Pepper, with the sun | 38 | 54 |
| Basil | 37 | 54 |
| Spinach | 35 | 50 |
| Green onion, kale | 29 | 42 |
| Small carrots, beet | 28 | 48 |
| Parsley | 24 | 35 |
| Strawberry, climbing bean, with the sun | 24 | 33 |
| Sweet potato | 17 | 47 |
| Potato | 14 | 40 |
| Bush pea | 12 | 20 |

**No crop makes this a meal.** Lettuce, carrots and potatoes all give about 10 kcal for each kWh of lamp light, because light becomes about the same amount of dry matter in all of them; potatoes only carry less water. Calories come from the store cupboard. **So the lamps should buy taste, vitamins and variety.**

- **One mushroom box gives much for little power:** about 51 to 86 g a day with a spore-free strain, for 0.18 kWh, in frost about 0.5 more. With four moves a year about half. **Not ready:** its place, outlet and strain are open, see [mushroom-box.md](mushroom-box.md).
- **Vines are the best way to more than leaves,** because the garden window gives them a good third of their light for nothing. Cucumber then equals lettuce. They need two months before the first fruit and cannot rest through a dark month.
- **Potatoes and sweet potatoes last:** four times less food for each kWh than lettuce, no more calories.

| Garden with many crops | Lit | Extra, kWh/day | Crops | Food on a lit day, g |
| --- | --- | --- | --- | --- |
| **1.4 kWh** | high shelf: lettuce, chard, basil, green onion; low shelf: pea and radish shoots | 1.4 | 6 | 79 (68 to 102) |
| with one mushroom box | | 1.6, in frost 2.1 | 7 | 130 to 165 |
| **2.8 kWh** | the same, a low shelf of radish, small carrots and beet, 0.35 m² of cucumber and tomato | 2.9 | 11 | 127 (99 to 169) |
| with one mushroom box | | 3.1, in frost 3.6 | 12 | 178 to 213 |

**Recommendation: the garden with many crops, and later one mushroom box where the house stands for more than two months, once its open points are closed.** **Variety costs almost no food won from light:** about 28 g against 33 at 1.4 kWh, and 75 against 67 at 2.8. The simple 2.8 kWh garden shows 169 g only because it has a second shelf of shoots, that is, stored seed.

**The 2.8 kWh garden may need 3.3.** The lamp bars hang over the middle of the trays; if only half of their light reaches the narrow row of vines instead of 85%, it takes 0.35 kWh more, in summer a further 0.2. Radish and carrots have no loss taken off yet; they may give 15% less.

The sun on the vines, 7.5 mol/m² a day, is the spring and autumn mean of an older floor plan in Denver, Minneapolis and Seattle; Phoenix has about 4, Atlanta 5 to 6. In summer behind the shades it is 3.5 to 4.7, and the smaller window of today gives less. Vines take water from a second loop, so its pump runs too (counted).

## Dark days (all ASSUMED)

- **One:** lamps off, pumps in pulses. Costs about that day's growth.
- **Two to four:** the "alive" step for the leaves, shoots off. Leaves get thin.
- **Longer:** cut and eat what stands, let the shelf rest. New shoots take about 10 days, lettuce about seven weeks from seed.
- **So the average is lower than the table.** If a quarter of the days are dark, it is at most about 63 g a day, before what a restart costs. Six roof panels alone give far fewer lit days, see the top.
- One shelf of shoots takes 34 g of dry peas a day, about 1 kg a month. **Simply cooking the peas gives more calories,** shoots give the greens. Cooked until the clean tests are passed.

## What rests

- **Potatoes and sweet potatoes always, vines except in the 2.8 kWh garden with many crops.** They need 15 to 18 mol/m² at least, and the window gives 3 to 13. Empty beds stay empty; resting plants cannot be woken every sunny week.
- The mushroom boxes need no lamp and are not in the first table.

## What to know before using it

- Lamps 2.7 µmol per joule from the battery, 85% of the light lands on the pan: 8.3 mol for each kWh.
- Leaves in the middle case lose 15% of what a test chamber harvests, as tomatoes do in the food study. The food study itself takes no loss for leaves; that is to be settled there.
- Shoots may need less than the 10 mol/m² counted here. **Trying them at 3 to 5 is the cheapest saving left:** up to 0.3 kWh a day.
- **The climate machine's column is only the extra work for the light,** a winter average of two cities in the simulated house model, not a single cold day. Its own use for house and garden comes first and is several times larger. In summer it costs more, in frost the lamps save heating.
- Losses of charging come on top.
- SYS-014 asks 300 g a day in winter mode. **None of these steps meets it.**
