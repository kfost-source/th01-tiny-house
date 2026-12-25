# Food: how much garden, and on whose power?

**Status, 2026-12-25:** a draft for the owner's decision. The figures were checked against the results by someone other than the author, and the corrections are in. Figures from other studies were taken over, not checked again.

**The question for the owner:** should the garden run on a hookup, on a little of it, or only on the house's own sun? The brief asks for 800 g of fresh food a day. No choice reaches that.

**Plain answer first: with six solar panels the garden needs a hookup.** Off the grid it gives next to nothing.

| Six roof panels, no mushrooms, average of five cities | A. Full garden on a hookup, at most 12 kWh a day extra | B. Part of it, at most 4 kWh a day extra | C. No extra power for the garden |
| --- | --- | --- | --- |
| **Food, g/day** | **412** | **208** | **31** |
| Share of the 800 g | 52% | 26% | 4% |
| If the yields are a third lower or 40% higher | 275 to 577 | 139 to 291 | 20 to 43 |
| Denver / Phoenix | 467 / 465 | 261 / 227 | 67 / 39 |
| Minneapolis / Seattle / Atlanta | 354 / 376 / 399 | 176 / 204 / 172 | 10 / 32 / 5 |
| Kinds of food at a time | 12 to 14 | 5 to 10 | 3 |
| Power from outside for house and garden, kWh a year | 4,670 to 4,880 | 1,680 to 2,710 | 540 to 1,710 |
| **The same choice with no hookup at all, g/day** (small garden, whole-house simulation) | not possible | not possible | **1 to 26** |

**C still takes power from a post, for the house.** Never plugged in, only the last row holds. The two are different gardens: the simulation's has 0.8 m² under lamps and gives at most 93 g a day; C plants about 1.5 of its 5.3 m² and could give about 160. The last row is the one to believe for a house that is never plugged in.

## Recommendation

**Choice A: plan stays with a hookup, and plug in for the garden.** It adds about 3,700 kWh a year to what the house draws anyway, about 670 USD at 0.18 USD per kWh (ASSUMED). B is the way to go where power is dear. You can change with the next sowing, with nothing to rebuild.

**This is not the self-sustaining garden of the brief.** With six panels the house does not make the power for its own food. Only more sun power would change that, and no place for more panels has been approved yet.

**What A asks of you** (garden study): about 59 minutes of work a day, about 3,580 USD a year with about 3,500 kWh of electricity in it, and a new bottle of acid every 16 days. At 150 kg a year that is about 24 USD a kg. Bought vegetables cost less; the garden is for freshness and for the joy of it. If the hookup fails for weeks, the garden has to be cut back to a few kinds.

## What would bring more

- **Mushrooms: 51 to 86 g a day** with one batch. They are not in the first build: the box is not ready, and no safe level of spores is known for a home.
- **Eight more solar panels on the ground, if allowed:** 495 g with a hookup, without extra power for the garden 265 here and 305 in the whole-house simulation, where other guesses about dark spells give 197 to 335. With the safer kind of ground panel now proposed, a third weaker, it is 215 here. **Food costs comfort:** if the lamps stop at a half-full battery, the simulation gives 307 g and 129 days of normal living a year; at 70%, 235 g and 219 days; with no garden 276 days. A small garden with no hookup at all gives 47 to 91 in the simulation. Best case: panels out every day, never shaded. For now they may not be connected. They weigh about 120 kg.
- **More growing area:** each 0.1 m² brings about 3 g a day in A and nothing in C; with the eight extra panels and a hookup about 7. Power limits the food, not the area.
- **Better lamps:** 3.05 instead of 2.8 µmol of light per joule bring 8 g in A, weaker ones (2.65) take 5 off.
- **The skylight** is no reason: 2.00 or 1.74 m² differ by less than 2 g a day in any city.

## Good to know

- **15% of leaves, herbs and shoots are counted as lost** (trimmed, wilted, spoiled; ASSUMED, the same in the garden study). Before that, A is 454 g, 278 of it leafy. The leaves of sweet potato escape this loss, 2 to 3 g a day.
- **Growing area:** 1.78 m² of leaf shelves and 0.50 of shoots, within reach; 2.00 of sun wall and 1.00 of root trays besides. Provisional.
- **An ordinary 15 A plug carries A,** with a working battery and inverters. The worst month averages up to 16 kWh a day; single days reached 30 in an earlier run with a slightly larger garden.
- **The electrical study needs 6,800 to 9,300 kWh a year.** That is a different garden, not a contradiction: there every lamp burns all year; here the garden stops at 12 kWh a day beyond the sun and gets 46 to 75% of that light.
- **Moves cost the plants little** (about 1.4 kg in two moves); they keep their water on the road.

## How sure is this?

CALCULATED from ASSUMED yields, hour by hour over three years of weather in five cities: `garden/shore_power_food.py`, results in `garden/shore_power_food.csv`. Nothing has been grown. The figures with no hookup at all are SIMULATED in the whole-house simulation, not here.

- **In C the battery comes first,** and the lamps get only what is left: 3 to 9% of full lamp light. The electrical study says 4 to 8%. An earlier version of this page gave the lamps all spare sun, which was too kind.
- **Plants die in long dark spells, and C counts that:** a bed is dead after more than four dark days in a row and starts again from seed (rule of the whole-house simulation, ASSUMED). It takes C from 49 g to 31 (`garden/dark_spells.py`). A and B lose nothing, because their lamps never stop as long as the hookup works. In C most of the food comes from February to July. With other rules for when a bed dies C gives 31 to 37; the cities differ far more, 5 to 67.
- The inverters' own use when idle, 100 to 170 kWh a year, is not counted.
- These sums count 34 minutes of garden work a day as the limit, not the garden study's 59.
- The lowest yields for leaves already hold 35% loss, so the low end of the range may count some of it twice.
- Each month is chosen by itself; the time plants need to grow in is not counted.
