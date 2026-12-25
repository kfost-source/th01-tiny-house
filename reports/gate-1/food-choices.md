# Food: how much garden, and on whose power?

**Status, 2026-12-25:** a draft for the owner's decision, now for floor plan 5. A separate reader checked the count with a dryer and the first count without one; their corrections are in, the last run without a dryer still needs a second reading. Figures from other studies were taken over, second check still due.

**The question for the owner:** should the garden run on a hookup, on a little of it, or only on the house's own sun? The brief asks for 800 g of fresh food a day. No choice reaches that.

**Plain answer first: with six solar panels the garden needs a hookup.** Off the grid it gives next to nothing.

| Six roof panels, no mushrooms, average of five cities | A. Full garden on a hookup, at most 12 kWh a day extra | B. Part of it, at most 4 kWh a day extra | C. No extra power for the garden |
| --- | --- | --- | --- |
| **Food with a dryer in the garden, g/day** | **357** | **205** | **34** |
| **Food without a dryer, lamps at 60%, g/day** (the first build, provisional; climate units draw more on top of the limit) | **277** | **196** | **32** |
| The same, if the climate units' extra power must come out of the same limit | 232 | 176 | 32 |
| Share of the 800 g, with / without a dryer | 45% / 35% | 26% / 24% | 4% / 4% |
| With a dryer, if the yields are a third lower or 40% higher | 238 to 500 | 137 to 288 | 23 to 48 |
| Denver / Phoenix, with a dryer | 385 / 390 | 255 / 224 | 72 / 43 |
| Minneapolis / Seattle / Atlanta, with a dryer | 318 / 336 / 359 | 177 / 201 / 170 | 15 / 36 / 6 |
| Kinds of food at a time | 12 to 14 | 6 to 10 | 3 |
| Power from outside for house and garden, kWh a year, with a dryer | 3,980 to 4,900 | 1,670 to 2,690 | 450 to 1,700 |
| The same without a dryer | 2,630 to 7,320 | 1,910 to 3,910 | 500 to 2,100 |
| **The same choice with no hookup at all, g/day** (small garden, whole-house simulation, older plan) | not possible | not possible | **1 to 26** |

**The dryer:** no safe place was found for it, so the first build has none for now. That costs about 80 g a day in A (125 if the climate units get no extra power), 10 to 30 in B and next to nothing in C. In damp places the house draws much more power, up to 2,600 kWh a year in Seattle; in Denver it draws less, because the lamps burn less. Our humidity rule is missed. More shoots, from bought seed, and lamps by season could bring A back to about 329. All of it: [plan-5-food.md](../gate-2/plan-5-food.md).

**C still takes power from a post, for the house.** Never plugged in, only the last row holds. The two are different gardens: the simulation's has 0.8 m² under lamps and gives at most 93 g a day; C plants about 1.5 of its 4.1 m² and could give about 160. The last row is the one to believe for a house that is never plugged in.

## Recommendation

**Choice A: plan stays with a hookup, and plug in for the garden.** With a dryer it adds about 3,500 kWh a year to what the house draws anyway, about 630 USD at 0.18 USD per kWh (ASSUMED). B is the way to go where power is dear. You can change with the next sowing, with nothing to rebuild.

**This is not the self-sustaining garden of the brief.** With six panels the house does not make the power for its own food. Only more sun power would change that, and no place for more panels has been approved yet.

**What A asks of you** (garden study): about 59 minutes of work a day, about 3,580 USD a year with about 3,500 kWh of electricity in it, and a new bottle of acid every 16 days. That was counted for the older plan. At 130 kg a year it is about 27 USD a kg, without a dryer (101 kg) about 37. Bought vegetables cost less; the garden is for freshness and for the joy of it. If the hookup fails for weeks, the garden has to be cut back to a few kinds.

## What would bring more

**All figures in this part are for the older, larger garden (412 g), not counted again for plan 5.**

- **Mushrooms: 51 to 86 g a day** with one batch. They are not in the first build: the box is not ready, and no safe level of spores is known for a home.
- **Eight more solar panels on the ground, if allowed:** 495 g with a hookup, without extra power for the garden 265 here and 305 in the whole-house simulation, where other guesses about dark spells give 197 to 335. With the safer kind of ground panel now proposed, a third weaker, it is 215 here. **Food costs comfort:** if the lamps stop at a half-full battery, the simulation gives 307 g and 129 days of normal living a year; at 70%, 235 g and 219 days; with no garden 276 days. A small garden with no hookup at all gives 47 to 91 in the simulation. Best case: panels out every day, never shaded. For now they may not be connected. They weigh about 120 kg.
- **More growing area:** each 0.1 m² brings about 3 g a day in A and nothing in C; with the eight extra panels and a hookup about 7. Power limits the food, not the area.
- **Better lamps:** 3.05 instead of 2.8 µmol of light per joule bring 8 g in A, weaker ones (2.65) take 5 off.
- **The skylight** is no reason: 2.00 or 1.74 m² differ by less than 2 g a day in any city.

## Good to know

- **15% of leaves, herbs and shoots are counted as lost** (trimmed, wilted, spoiled; ASSUMED, the same in the garden study). Before that, A is 392 g with a dryer, 229 of it leafy. The leaves of sweet potato escape this loss, 2 to 3 g a day.
- **Growing area:** 1.29 m² of leaf shelves and 0.50 of shoots, within reach; 1.55 of sun wall and 0.77 of root trays besides. The older plan had 5.28 m² and gave 412, 208 and 31 g.
- **An ordinary 15 A plug carries A,** with a dryer and a working battery and inverters. The worst month averages up to 16 kWh a day; without a dryer up to 29, which was still to be checked; single days reached 30 in an earlier run with a slightly larger garden.
- **The electrical study needs 6,800 to 9,300 kWh a year.** That is a different garden, not a contradiction: there every lamp burns all year; here the garden stops at 12 kWh a day beyond the sun (older plan: 46 to 75% of that light).
- **Moves cost the plants little** (about 1.4 kg in two moves); they keep their water on the road.

## How sure is this?

CALCULATED from ASSUMED yields, hour by hour over three years of weather in five cities: `garden/plan5_food.py`, results in `garden/plan5_food.csv`. Nothing has been grown. The figures with no hookup at all are SIMULATED in the whole-house simulation, not here.

- **In C the battery comes first,** and the lamps get only what is left: 3 to 9% of full lamp light in the older plan. The electrical study says 4 to 8%. An earlier version of this page gave the lamps all spare sun, which was too kind.
- **Plants die in long dark spells, and C counts that:** a bed is dead after more than four dark days in a row and starts again from seed (rule of the whole-house simulation, ASSUMED). It takes C from 53 g to 34 (`garden/dark_spells.py`). A and B lose nothing, because their lamps never stop as long as the hookup works. In C most of the food comes from February to July. With other rules for when a bed dies C gave 31 to 37 in the older plan; the cities differ far more, 6 to 72 now.
- The inverters' own use when idle, 100 to 170 kWh a year, is left out of the count.
- These sums count 34 minutes of garden work a day as the limit, not the garden study's 59.
- The lowest yields for leaves already hold 35% loss, so the low end of the range may count some of it twice.
- Each month is chosen by itself; the time plants need to grow in is left out of the count.
