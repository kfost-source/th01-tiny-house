# VT-21: harvest over 52 weeks by crop, zone and season

**OVERTAKEN, 25 December 2026. Do not quote the totals on this page.** They come from the food study's older model, which gave the lamps the sun before the battery, counted panels on wet ground and no loss of leaves. **Newest, for floor plan 5 and 4.11 m² on the renewed household list (CALCULATED from ASSUMED yields, [plan-5-food.md](../gate-2/plan-5-food.md)): 343 g a day with the full garden and 202 with part of it if the post carries the whole house; 202 and 160 with only 12 or 4 kWh a day set aside for the garden; practically nothing without any.** Before that, for 2.28 m²: 412 g a day on a hookup, 208 with at most 4 kWh a day extra, 31 (roughly 30 to 50) with no extra power for the garden, because beds die after more than four dark days in a row; never plugged in 1 to 21. The weeks, crops and growing times on this page still stand.

**Question (SYS-013, SYS-014):** what does the garden give in each season, in five cities, with low, expected and high yields?
**Result: FAIL at expected yields. No city reaches 800 g/day from March to October.** Expected 566 to 773 g/day in spring and summer. Winter's 300 passes with mushrooms, and fails without them in Minneapolis and Seattle. **SYS-013 (15 crops, six groups) passes in Denver, Phoenix and Atlanta while parked and with mushrooms. It fails by one weekly count of 35, the last of October, in Minneapolis and Seattle,** and without mushrooms everywhere. CALCULATED from ASSUMED yields; nothing has been grown.

**What stops it:** electricity first, then care time (DEC-021). This study did not search again.

## Harvest by season, g/day, low / expected / high

| | Winter | Spring | Summer | Autumn |
| --- | --- | --- | --- | --- |
| Denver | 383 / 547 / 765 | 504 / 732 / 1,027 | 518 / 753 / 1,055 | 496 / 720 / 1,009 |
| Phoenix | 491 / 712 / 997 | 532 / 773 / 1,084 | 478 / 692 / 970 | 497 / 721 / 1,011 |
| Atlanta | 377 / 540 / 756 | 427 / 615 / 863 | 396 / 566 / 795 | 420 / 605 / 847 |
| Minneapolis | 293 / 408 / 573 | 454 / 656 / 918 | 443 / 639 / 896 | 371 / 529 / 742 |
| Seattle | 293 / 408 / 573 | 415 / 597 / 836 | 475 / 688 / 963 | 342 / 486 / 681 |

**Without mushrooms** each value is 160 / 220 / 320 lower:

| Expected | Winter | Spring | Summer | Autumn |
| --- | --- | --- | --- | --- |
| Denver | 327 | 512 | 533 | 500 |
| Phoenix | 492 | 553 | 472 | 501 |
| Atlanta | 320 | 395 | 346 | 385 |
| Minneapolis | 188 | 436 | 419 | 309 |
| Seattle | 188 | 377 | 468 | 266 |

Seasons are December to February and so on. Minneapolis and Seattle are in winter mode from November to February and lean partly on outside power.

## By zone, Denver, expected g/day (low to high)

| Zone | Winter | Spring | Summer | Autumn |
| --- | --- | --- | --- | --- |
| Shelves | 122 (78 to 175) | 237 (152 to 338) | 251 (162 to 358) | 236 (151 to 337) |
| Sun wall | 117 (78 to 163) | 149 (99 to 209) | 150 (100 to 211) | 146 (97 to 204) |
| Root trays | 5 (3 to 7) | 44 (28 to 58) | 46 (30 to 61) | 33 (21 to 44) |
| Shoots | 83 (64 to 101) | 83 (65 to 102) | 85 (66 to 104) | 86 (67 to 105) |
| Mushrooms | 220 (160 to 320) | 220 | 220 | 220 |

Every city, season and crop with low, expected and high: `garden/year/vt21_crops.csv`.

## By crop, mean of five cities over the year, g/day

| Crop | Expected (low to high) | | Crop | Expected (low to high) |
| --- | --- | --- | --- | --- |
| Oyster mushroom | 220 (160 to 320) | | Basil | 6.3 (4.0 to 9.0) |
| Lettuce | 120 (77 to 172) | | Green onion | 4.5 (2.9 to 6.4) |
| Cucumber | 82 (55 to 117) | | Pepper | 4.2 (2.8 to 5.4) |
| Pea shoots | 67 (52 to 83) | | Sweet potato and leaves | 3.3 (2.0 to 4.5) |
| Chard | 44 (28 to 63) | | Kale | 3.2 (2.1 to 4.6) |
| Tomato | 25 (16 to 32) | | Radish, beet, spinach, bean | 2.2 to 3.0 each |
| Radish shoots | 18 (14 to 22) | | Strawberry, parsley | under 0.5 each |
| Potato | 12 (8 to 16) | | | |

**Five things are 86% of the food:** mushrooms, lettuce, cucumber, pea shoots, chard. The last eleven of the 19 crops give 5% of it. They are there for variety and for the count of SYS-013.

## With real planting dates

`garden/garden_year.py` gives every plot its sowing, growing and picking weeks.

| | Denver | Phoenix | Atlanta | Minneapolis | Seattle |
| --- | --- | --- | --- | --- | --- |
| Settled year, g/day | 688 | 723 | 582 | 552 | 542 |
| March to October, 800 asked | 729 | 728 | 586 | 611 | 603 |
| November to February, 300 asked | 605 | 712 | 574 | 430 | 418 |
| The same without mushrooms | 385 | 492 | 354 | **210** | **198** |
| Leanest week, with / without mushrooms | 388 / 168 | 544 / 324 | 485 / 265 | 392 / 172 | 366 / 146 |
| Weekly counts with 15 crops and all six groups, of 35 | 35 | 35 | 35 | **34** | **34** |
| Fewest plant crops on a count day, March to October | 18 | 17 | 18 | 10 | 11 |

- **A year of real plants gives the same total as the crop model,** within 2%. Only its timing differs.
- **Moves cost more than DEC-021 planned.** New bags on straw alone give nothing for 40 days and their full harvest after 49, which is 6.4 lost weeks a move. With four moves a year the plan gives **about 513 g/day instead of 552.** By hand: 4 x 44.5 days x 220 g / 365 = 107 g/day less than 620.
- **Counting crops by the day is generous:** five of them are one or two plants.

## Proposals

1. **Use 6.4 weeks for a move,** 513 g/day, in DEC-021 and the target options (food study).
2. **SAF-19 should cover shoots too:** always cooked, no test lets them be eaten raw (changed 25 December, requirements).
3. **SYS-013 needs a wording without mushrooms** if the owner leaves them out: jar sprouts, once tested, could take the sixth group, or five groups are enough (requirements, after the owner's choice).

## Needed from the food study

1. The crop mix of each city and month from its newest run, as `garden/spare_weight_mix.csv`. The script reads it if it is there.
2. Its view on the loops in `garden/recipes.md`: one crop to one loop, 1.5 and 2.0 mS/cm.
3. A place and light for 0.2 m² of seedlings, and a third lamp channel or timer for the root trays (with layout and electrical).
4. How straw is heated, and where 8 L a week of wet straw is handled.
5. Whether the pea seed, 1.3 kg a month, is in the weight list. It is still to be found.
6. Whether to give a little harvest for vitamins: the menu misses vitamin A, vitamin C and calcium (`garden/menu.md`). Pea shoots are counted as pea pods; as sprouted peas the vitamin C of the plan falls by a third.
7. Germs in the 43 L of the loops: nothing treats them after the dosing machine (with water and dosing).

## Method and checks

Mixes from the unchanged `spare_weight.run()` on the climate tables stored in the repository, scaled to the food study's own hour-by-hour harvest (`spare_weight_days.csv`, `spare_weight_range.csv`, case "4 and a sixth roof panel", damper in use). Low and high scale each crop by its own range, then the whole to the study's low and high.

- **Mixes against the food study's month averages:** -2.9 to +2.3% in 60 city-months. Crop by crop over the full-garden months within 0.6 g/day, except chard and cucumber at 1.2 and 1.1.
- **Hand check:** lettuce in Denver in July is 156 g/day on 1.2 m², 130 g/m² a day, before dark spells. At 14 mol plus 3 mol that count half, times 8.37 g per mole, it is 130. After dark spells 147 are left over the summer.
- **Tests:** `tests/test_garden_year.py`, 8 checks: totals, zone areas, no crop picked early, no two crops in a plot, menu within the harvest, recipe and trial table by hand.
- **Still to be run:** the hourly house model. Its weather source is blocked in the cloud.

- **Separate reviewer:** 18 findings, 3 serious, all in the food-safety plan (fan at the mushroom box, slow lung disease, cooked rice). All corrected or stated as open. The corrections were tested, second review still due.

## What this does not cover

These are the harvests of `main`, before the new outside screens (provisionally 615 to 629 g/day, and 409 without mushrooms). Disease, a failed crop, holidays, taste. All yields and most growing times are ASSUMED; the [grow trial](../../tests/grow-trial/plan.md) tests the crops that carry 93% of the plant harvest.
