# Crop plan

**Question (SYS-013, SYS-014):** which mix gives the best nutrition with at least 15 crops, and what stops it from growing larger?
**Answer:** 15 crops fit, but **6 m² does not reach 800 g/day in any of the five cities** at expected yields. The largest expected harvest is about 660 g/day, and the best-nutrition mix about 560. Two more square meters of shelves would reach about 820 in good, dry months, with 38 minutes of care a day. CALCULATED from ASSUMED yields.

## Largest harvest at full growing, g/day, expected (low to high yields)

| City | Winter | Spring and fall | Summer | Months with at least 4.5 of the 6 m² planted |
| --- | --- | --- | --- | --- |
| Denver | 509 (352 to 706) | 649 (444 to 900) | 651 (446 to 903) | 10 |
| Phoenix | 657 (450 to 911) | 651 (445 to 902) | 598 (411 to 831) | 12 |
| Atlanta | 591 (406 to 821) | 550 (379 to 762) | 312 (222 to 430) | 7 |
| Minneapolis | 359, February only | 544 (375 to 754) | 470 (326 to 654) | 4 |
| Seattle | not possible | 575 (395 to 798), without November | 620 (425 to 860) | 7 |

In the other months solar power cannot run the whole garden, so the planted area shrinks, to 1.7 m² in Atlanta in July and in Minneapolis in November. Those two months yield less than winter mode would.

Best nutrition gives about 100 g/day less on average. With light held at the planned levels, and no more, the harvest is up to about 70 g/day lower. For Denver in April the likely range is 590 to 755 g/day, with a 2% chance of reaching 800.

**Winter mode:** 298 g/day (213 to 413) from six crops, just under the 300 asked. It needs outside power in two cities. Minneapolis: about 7 kWh/day in December and 5 in January. Seattle: 5 in December, 3 in January, 2 in November and 1 in February.

**Water is a second limit.** The Denver April mix gives off about 24 L/day, and in dry air all of it leaves with the ventilation. The shared budget assumes 14 L/day is recovered. Without that, the house uses about 76 L/day and a 200 L fill lasts about 2.6 days. "On the sun" here means electricity only. Job 2 must solve this.

## Best mix, Denver in April

| | Best nutrition | Largest harvest |
| --- | --- | --- |
| Main crops, 1.2 m² each | Spinach, pepper, sweet potato with leaves | Lettuce, cucumber, potato |
| Harvest with mushrooms | 562 g/day | 661 g/day |
| Nutrition score, average share of 14 needs met | 0.38 | 0.30 |
| Calories | 4% | 5% |
| Protein | 14% | 13% |
| Fiber | 18% | 18% |
| Vitamins A, C | 68%, more than 100% | 56%, 71% |
| Folate | 49% | 25% |
| Iron, calcium | 31%, 14% | 27%, 10% |

## What would reach 800 g/day

| More shelves | Harvest within 28 L/day of drying and the solar power there is | Care time | Harvest if drying and power also grow | What that needs |
| --- | --- | --- | --- | --- |
| none | 661 g/day | 30 min | 661 | 28 L/day, 17 kWh/day |
| 1 m² | 752 | 34 | 764 | 31 L/day, 20 kWh/day |
| **2 m²** | **817** | 38 | 849 | 36 L/day, 24 kWh/day |
| 4 m² | 900 | 46 | 1,014 | 43 L/day, 29 kWh/day |

Denver in April, with about 18 kWh/day left for the garden and climate. Each square meter also weighs about 25 kg (ASSUMED), and mass is already short. This does not work in a humid summer: Atlanta in July stays near 250 g/day, because cooling and drying use up the electricity.

**What stops growth:** in sunny, dry places care time and shelf area. In cloudy or humid ones, electricity.

## Method

`garden/crop_optimizer.py`, a mixed-integer program, month by month. Harvest follows light: edible dry matter per mole from NASA chamber trials quoted in the brief, cut for losses, divided by each food's dry share (`garden/crops.csv`, `garden/nutrients_usda.csv`). Light above the planned level counts half. Limits: zone areas, 28 L/day of drying, 30 minutes a day, no crop above 1.2 m², five crop groups plus mushrooms, and the electricity left after the household on 6.0 kW of solar. Heating, cooling and drying respond to the lamps and the plants' water. The dryer also takes its share of the people's vapor and the damp that humid outdoor air brings in. Above a month average of 14 °C, surplus heat must be pumped out (ASSUMED); below it, opening windows is taken as enough. Sun on the crops is from the daylight study, shades in use, roof strip skylight.

## Checks

- **The brief's lettuce yield looks too high.** 2 m² at 14 mol gives 234 g/day here (151 to 335). The brief says 330 to 575, though its own NASA figure gives about 235.
- Tomato at 20 mol gives 28 kg/m² a year, between the brief's published 22 and 30 to 45.
- Lamps for 2 m² at 14 mol: 3.1 kWh/day, as in the brief.
- **An error found by hand sum and fixed:** the program first reported twice the heating needed in winter mode, because nothing in it asked for the least heating. Minneapolis in January is now 9.7 kWh/day for garden and climate, against 9.8 by hand.
- A reviewer found that the first version used yields and light above their own sources, and claimed 900 g/day. That claim is withdrawn.
- A second review found that drying power in humid months left out the people's vapor and the damp outdoor air. That cut Atlanta's summer from 477 to 312 g/day. It also asked for the water warning above.

## What this does not cover

Month averages hide dark weeks. No travel damage, pests or gaps between plantings. No heat recovery on air that dries the garden, which makes winters look worse than they may be. Care times, daily nutrient needs, extra-light value and yields are ASSUMED. Sprouts from the dry store are left out of the harvest. The 0.1 m² patches are the smallest allowed, not a planting plan.

**Next:** crop scientist runs the grow trial on lettuce, spinach, pepper, potato and sweet potato first. The climate model then settles drying and heat, and the 52-week calendar follows.
