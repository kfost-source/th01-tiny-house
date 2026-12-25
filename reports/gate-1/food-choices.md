# Food: what more solar panels, shore power and mushrooms bring

**Draft of 2026-12-25, not ready for a decision:** the check by someone other than the author and the comparison with the whole-house simulation are open.

**The question for the owner:** how much should the house feed two people, and from what? The brief asks for 800 g of fresh food a day and many crops. No choice here reaches that.

**Plain answer first: six roof panels on their own do not feed a garden.** They give about 213 g a day, half of it mushrooms, the rest salad leaves and shoots. A real garden needs a hookup, or more panels, which nobody has yet shown a safe place for.

| One batch of mushrooms | A. Six panels, all on the roof | B. Ten panels | C. Fourteen panels |
| --- | --- | --- | --- |
| **On its own power, g/day, average** | **213** | **375** | **512** |
| share of the 800 g in the brief | 27% | 47% | 64% |
| range from lamps and skylight / from yields | 212 to 214 / 178 to 254 | 370 to 385 / 287 to 482 | 506 to 518 / 378 to 672 |
| of it plants / mushrooms | 103 / 110 | 265 / 110 | 402 / 110 |
| Denver / Phoenix | 240 / 226 | 470 / 481 | 597 / 643 |
| Minneapolis / Seattle / Atlanta | 196 / 202 / 199 | 300 / 314 / 311 | 430 / 409 / 479 |
| Kinds of food at a time | 4 | 9 to 14 | 11 to 15 |
| Power from outside, kWh a year, dry / damp cities | 840 to 910 / 1,240 to 1,990 | 140 to 280 / 280 to 1,130 | 140 to 240 / 440 to 850 |
| **With shore power for the garden, g/day, average** | **577** | **657** | **689** |
| share of the 800 g in the brief | 72% | 82% | 86% |
| range from lamps and skylight / from yields | 570 to 587 / 421 to 764 | 653 to 663 / 475 to 876 | 687 to 691 / 496 to 921 |
| of it plants / mushrooms | 467 / 110 | 547 / 110 | 579 / 110 |
| Denver / Phoenix | 643 / 642 | 697 / 702 | 708 / 709 |
| Minneapolis / Seattle / Atlanta | 508 / 534 / 558 | 603 / 620 / 663 | 660 / 660 / 708 |
| Kinds of food at a time | 13 to 15 | 13 to 15 | 15 |
| Power from outside, kWh a year, dry / damp cities | 4,760 to 4,770 / 4,680 to 4,900 | 3,320 to 3,360 / 4,670 to 4,730 | 1,210 to 1,620 / 3,680 to 4,240 |

"On its own power" means that the garden gets no extra power. It does **not** mean "no hookup": in damp cities the house itself needs one in winter, for heat, drying and cooking.

**Ten and fourteen panels are the best case.** Four or eight more are counted as tilted to the south and never shaded or folded in. Loose panels on the ground may not be used until a safe way is shown. Panels hinged to the house are being studied; real figures will be lower. Their weight counts too: about 60 kg for four, 120 for eight (weight study).

## Recommendation

**Build A with one batch of mushrooms, and plan stays with a hookup where the garden should give much.** That is 577 g a day on average, four fifths of it plants, for about 3,500 kWh a year more than without. At 0.18 USD per kWh (ASSUMED) that is about 630 USD a year. If the study finds a safe place for four more panels, add them then: they help most in dry places.

**What it costs:** the food then depends on the hookup. If it fails for weeks, the garden has to be cut back to a few kinds.

## Mushrooms

Average of the five cities in g/day, mushrooms in brackets, six panels:

| | None | One batch | Two batches | Three batches |
| --- | --- | --- | --- | --- |
| On its own power | 105 (0) | 213 (110) | 321 (220) | 429 (330) |
| With at most 4 kWh a day more from outside | 239 (0) | 346 (110) | 452 (220) | 558 (330) |
| With at most 12 kWh a day more | 472 (0) | 577 (110) | 672 (220) | 749 (330) |

- **Each batch brings 110 g a day and hardly needs power.** It weighs about 10 kg (ASSUMED) and costs 54 g a day over the year with four moves, because the mushrooms start anew after each.
- **Two batches are more than most people want to eat:** 110 g each, every day. Three have no place in the plan yet.
- **Spores:** no safe level is known for a home. Leaving the mushrooms out is always possible.

## Lamps and skylight

They change little. The lamps give 2.8 µmol of light per joule from the battery (garden lamp study, on paper). Weaker ones (2.65) with the smaller skylight take 7 g a day off with six panels and shore power; better ones (3.05) add 10. The skylight of 2.00 m² you chose, against 1.74 as drawn, makes less than 2 g a day of difference in any city. Its smaller heat loss is not counted.

## Good to know

- **Four moves a year** take 54 g a day off each figure with one batch. The plants keep their water on the road.
- **A yearly average of 450, four moves included:** with shore power it holds in every city, in all three cases (tightest: 454, Minneapolis, six panels). On its own power, six panels reach it nowhere, ten nowhere, fourteen only in Denver and Phoenix.
- **An ordinary 15 A plug carries it,** with a working battery and inverters. The worst month averages up to 17 kWh a day, single days up to 30.
- **The electrical study needs more from outside** for the full garden, 6,800 to 9,300 kWh a year with six panels. It keeps every lamp on. This page stops at 12 kWh a day beyond the sun and gives the garden 46 to 75% of that light. The missing lamp light explains about half of the gap; the two are still being compared.
- Garden work is 34 minutes a day in every case.

## How sure is this?

CALCULATED from ASSUMED yields, hour by hour over three years of weather in five cities: `garden/shore_power_food.py`, results in `garden/shore_power_food.csv`. Nothing has been grown.

- **Yields may be a third lower or 40% higher** for the plants.
- **On its own power the plant part may be too high.** The lamps here give 8 to 12% of full growing light; the electrical study says 4 to 8%, and the whole-house simulation finds less still. Its corrected figures are not in yet. At worst it is almost only mushrooms.
- Leaf area 2.79 m² (paper layout, may change), root trays and sun wall besides.
- "On its own power" still holds a little outside power for lamps in damp cities, about 150 kWh a year, because lamps drain the battery and the house then draws more.
- Each month is chosen by itself; the time plants need to grow in is not counted.
- "Kinds of food" counts what grows at the same time, on average over the year.
