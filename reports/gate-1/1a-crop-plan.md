# Crop plan

**Question (SYS-013, SYS-014):** which mix gives the best nutrition with at least 15 crops, and what stops it from growing larger?
**Answer:** 15 crops fit, but **6 m² does not reach 800 g/day in any of the five cities** at expected yields. The largest expected harvest is about 660 g/day, and the best-nutrition mix about 560. Two more square meters of shelves would reach about 800 only in the best months, with 38 minutes of care a day. CALCULATED from ASSUMED yields. Rerun on floor plan B, with climate electricity from the [heat and moisture model](2-moisture-heat-water.md).

## Largest harvest at full growing, g/day, expected (low to high yields)

| City | Winter | Spring and fall | Summer | Months with at least 4.5 of the 6 m² planted |
| --- | --- | --- | --- | --- |
| Denver | 478 (332 to 662) | 641 (439 to 889) | 650 (445 to 901) | 10 |
| Phoenix | 639 (438 to 887) | 643 (441 to 892) | 550 (379 to 765) | 11 |
| Atlanta | 498 (345 to 691) | 553 (381 to 769) | 459 (319 to 638) | 5 |
| Minneapolis | 218 (155 to 304), February only | 573 (394 to 795), without November | 541 (373 to 754) | 6 |
| Seattle | not possible | 504 (349 to 699), without November | 615 (422 to 853) | 6 |

These use the garden's exhaust damper. With it shut and the water kept, the harvest is up to 44 g/day lower in the months that can run.

In the other months solar power cannot run the whole garden, so the planted area shrinks. Minneapolis in February yields less than winter mode would. Atlanta's summer is better than reported before (267 g/day), because the first version of this program charged too much electricity for drying in warm months.

Best nutrition gives about 100 g/day less on average. With light held at the planned levels, and no more, the harvest is up to about 70 g/day lower. For Denver in April the likely range is 590 to 750 g/day, with a 2% chance of reaching 800.

**Winter mode:** 298 g/day (213 to 413) from six crops, just under the 300 asked. It needs outside power in two cities. Minneapolis: about 8 to 9 kWh/day in December and January and under 1 in November and February. Seattle: 5 to 6 in December, 4 in January, 3 in November and 2 in February.

**Water is a second limit.** The Denver April mix gives off about 23 L/day. With the damper in use most of that leaves the house, and a 200 L fill lasts about 2.7 days. With the damper shut about three quarters of it comes back in Denver in April and a fill lasts 3.1 days, for 9 to 27 g/day less food over the year. It saves about 9 L of fresh water a day in Denver and Phoenix, but only about 2 L in Atlanta, Minneapolis and Seattle, so there the damper is the better choice when power is short:

| City | Damper in use | Damper shut, water kept | Cost of keeping the water |
| --- | --- | --- | --- |
| Denver | 603 | 583 | 20 |
| Phoenix | 619 | 592 | 27 |
| Atlanta | 516 | 495 | 21 |
| Minneapolis | 473 | 459 | 14 |
| Seattle | 463 | 454 | 9 |

Grams a day averaged over twelve months, expected yields. A month that cannot run at least at winter level counts as 298 g, partly on outside power.

## Best mix, Denver in April

| | Best nutrition | Largest harvest |
| --- | --- | --- |
| Main crops, 1.2 m² each | Spinach, pepper, sweet potato with leaves | Lettuce, cucumber, potato |
| Harvest with mushrooms | 551 g/day | 658 g/day |
| Nutrition score, average share of 14 needs met | 0.38 | 0.30 |
| Calories | 4% | 4% |
| Protein | 14% | 12% |
| Fiber | 18% | 17% |
| Vitamins A, C | 68%, more than 100% | 53%, 71% |
| Folate | 49% | 25% |
| Iron, calcium | 31%, 14% | 26%, 10% |

## What would reach 800 g/day

| More shelves | Harvest with the solar power there is | Care time | Harvest if power also grows | What that needs |
| --- | --- | --- | --- | --- |
| none | 658 g/day | 30 min | 661 | 28 L/day, 17 kWh/day |
| 1 m² | 745 | 34 | 764 | 31 L/day, 20 kWh/day |
| **2 m²** | **798** | 38 | 849 | 36 L/day, 23 kWh/day |
| 4 m² | 864 | 46 | 1,014 | 43 L/day, 29 kWh/day |

Denver in April, with about 16 kWh/day left for the garden and climate. Each square meter also weighs about 25 kg (ASSUMED), and mass is already short. This does not work in a humid summer: Atlanta in June stays near 495 g/day, because electricity runs out. With 2 m² more, only 2 of the 60 city-months reach 800, and none with the damper shut (best 771).

**What stops growth:** electricity comes first in most months and places. In sunny, dry ones, care time and shelf area bind as well.

## Method

`garden/crop_optimizer.py`, a mixed-integer program, month by month. Harvest follows light: edible dry matter per mole from NASA chamber trials quoted in the brief, cut for losses, divided by each food's dry share (`garden/crops.csv`, `garden/nutrients_usda.csv`). Light above the planned level counts half. Limits: zone areas, 36 L/day of drying (DEC-007), 30 minutes a day, no crop above 1.2 m², five crop groups plus mushrooms, and the electricity left after the household on 5.6 kW of solar. Heating, cooling and drying come from the heat and moisture model, run at four growing levels for each city and month and joined by straight lines (within 0.4 kWh/day of that model for 101 of 106 chosen mixes, 0.6 at worst; lamps can be 0.4 too low in December and January). Sun on the crops is from the daylight study of floor plan B, with furniture, garden glass and shades in use.

## Checks

- **The brief's lettuce yield looks too high.** 2 m² at 14 mol gives 234 g/day here (151 to 335). The brief says 330 to 575, though its own NASA figure gives about 235.
- Tomato at 20 mol gives 28 kg/m² a year, between the brief's published 22 and 30 to 45.
- Lamps for 2 m² at 14 mol: 3.1 kWh/day, as in the brief.
- **An error found by hand sum and fixed:** the program first reported twice the heating needed in winter mode, because nothing in it asked for the least heating. 
- A reviewer found that the first version used yields and light above their own sources, and claimed 900 g/day. That claim is withdrawn.
- A second review found that drying power in humid months left out the people's vapor and the damp outdoor air. That cut Atlanta's summer from 477 to 312 g/day, before the move to today's roof. It also asked for the water warning above.
- **The third review, on floor plan B, found the opposite fault in warm months:** the program's own simple climate sum needed 8 to 11 kWh/day where the house model needs 3 to 7. The simple sum is gone; the house model's figures are used instead. That cut the food cost of keeping the water from 33 to 120 g/day to 9 to 27.

## What this does not cover

Month averages hide dark weeks. No travel damage, pests or gaps between plantings. Lamp light and sunlight count the same for heating. Care times, daily nutrient needs, extra-light value and yields are ASSUMED. Sprouts from the dry store are left out of the harvest. The 0.1 m² patches are the smallest allowed, not a planting plan.

**Next:** crop scientist runs the grow trial on lettuce, spinach, pepper, potato and sweet potato first. The climate model then settles drying and heat, and the 52-week calendar follows.
