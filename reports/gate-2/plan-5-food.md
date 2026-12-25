# Food of floor plan 5, with and without the garden's dryer

**2026-12-25.** Plan `gate2/interior-short` fffbbb7e. Six roof panels, no mushrooms, 15% loss of leaves, herbs and shoots, average of five cities over the year. CALCULATED from ASSUMED yields; sunlight, heat and damp SIMULATED. Nothing has been grown.

**Result: without the dryer, and with the lamps held down to 60% so that the house stays drier, a garden on a hookup loses about 80 g of food a day (357 to 277). With little power it loses 10 to 30, with none next to nothing.**

| g a day | Older plan | Plan 5, dryer | No dryer, lamps 60%, climate power on top | No dryer, lamps 60%, same power limit | Loss |
| --- | --- | --- | --- | --- | --- |
| A. Hookup, at most 12 kWh a day extra | 412 | **357** | **277** | **232** | **80 to 125** |
| B. At most 4 kWh a day extra | 208 | **205** | **196** | **176** | **10 to 30** |
| C. No extra power for the garden | 31 | **34** | impossible | **32** | **about 3, within the model's noise** |

- **"Climate power on top":** without a dryer one climate unit cools and dries while the other heats. That takes 0.7 (Denver) to 10.7 (Seattle) kWh a day more with the garden at 60% lamps. In the first of the two columns the hookup gives that beyond the 12 or 4 kWh; in the second the lamps have to go without. So the first column has a different power limit than with a dryer.
- **"Lamps at 60%"** means the lamp light of the climate study's 60% case, month by month (about 34 mol a day instead of 56), used where it brings most food. If every lamp is simply dimmed to 60%, A is 236 and B 131.
- **B's 176 and part of A's 232 are the small winter garden** (leaves and shoots, 160 g after losses). It is counted even where the house alone already passes the limit, as in the older study.
- By city, A, dryer / 277 case / 232 case: Denver 385 / 284 / 264, Minneapolis 318 / 257 / 209, Seattle 336 / 267 / 201, Phoenix 390 / 296 / 274, Atlanta 359 / 282 / 214.

**The setting of the drying matters as much as the dryer.** The climate study starts drying at 44% humidity everywhere. Here it starts at 50% in the months in which that is cheaper and leaves the house as dry (at least 95% of the hours in the band, or at most 1 point fewer than with 44%), otherwise at 44%. With 44% all year C would fall to about 15 g and its house would draw two to three times the power. The climate thread has to agree to the setting; no real unit has shown that it can hold it.

## With a dryer or without

| | With a dryer | Without, lamps 60% | Without, lamps full |
| --- | --- | --- | --- |
| Food in A, g a day | 357 | 277 | 343 |
| Hours with 40 to 60% humidity, by city (95% asked) | 94 to 100% | 78 to 94% | 56 to 93% |
| Power from outside in A, kWh a year | 4,490 (3,980 to 4,900) | 5,160 (2,630 in Denver to 7,320 in Seattle) | 6,550 |
| Weight | 24 kg | 0 | 0 |
| Fire | no safe place found for it | no dryer that can burn. **The climate units' burnable gas stays, and SAF-25 is unmet** (`reports/gate-3/gas-leak-fix.md`) | the same |
| Coldest hour in the rooms | 20 °C | 15.5 °C in Minneapolis, because one unit has to dry | the same |

**The loss comes mostly from damp and only a little from light:** with full lamps only 15 g are lost, but Seattle, Atlanta and Minneapolis get wet (56 to 63% of the hours in the band). Mould and plant disease are still to be studied. Without a dryer the garden also needs both climate units working.

**My advice: stay without a dryer until a safe place or a safe kind is found.** It takes one fire risk and 24 kg off the house. It leaves the refrigerant question open. Use the ways below.

## What wins some back without a dryer

| Change | A, g a day (from 277) | B (from 196) | Weight | Power a year | Catch |
| --- | --- | --- | --- | --- | --- |
| **0.4 m² of leaves become shoots** | **+33** | +45 | about 1.2 kg of pea seed more for a month | none in A, +180 kWh in B | **About 14 kg more bought pea seed a year.** Pea shoots are mostly stored food from the seed; radish shoots need only about a tenth of the seed. 3 minutes more work a day |
| 0.2 m² of leaves become shoots | +17 | +25 | about 0.6 kg | none in A, +150 kWh in B | the same, half of it |
| **Lamps by season:** full in every month in which 90% of the hours still stay in the band, otherwise 60% | **+20** | +5 | 0 | +550 kWh in A, +120 in B | 90 is less than the 95 asked. Helps Denver (+51) and Phoenix (+42), nothing in Seattle and Atlanta |
| Both, season and 0.4 m² | **+52, 329 in all** | +50 | 1.2 kg | +550 kWh in A, +300 in B | both catches |
| 2 kWh a day more for the garden | +3 | +29 | 0 | +20 kWh in A, +790 in B | In A the lamps' 60% is the limit; power is ample |

**A small fan that blows damp garden air outdoors is worth a closer look** (`garden/no_dryer_vent.py`, 30 L/s, drying from 44%, SIMULATED, first look). With full lamps the house then holds the band in 96% of the hours in Denver and just under 95 in Phoenix, so it could bring dry places to about the humidity limit with the food of full lamps (about 358 and 369 g). It saves none of the climate units' extra power. It helps too little in Seattle (80%), Minneapolis (74%) or Atlanta (65%). About 2 kg and 20 W (ASSUMED). It needs a hole in the wall that plan 5 lacks, and the garden can fall to 14 °C, too cold for cucumbers. The refrigerant and carbon monoxide threads would have to agree.

## Why plan 5 gives 357 instead of the hand sum's 380

| Change, A | Run | Hand sum |
| --- | --- | --- |
| Leaf shelves 1.78 to 1.29 m² | -27 | -14 |
| Vines and roots 23% shorter | -22 | -20 |
| Both together | -55 | -34 |

- The hand sum used 3 g for 0.1 m², which holds when shelf is *added*. Taking it away costs about 5.5. The older garden was short of power in 55 of 60 months, plan 5 only in about 37: in the others its beds already get all the light they can use well.
- **The shorter window costs about 1 g, the narrower skylight nothing** that this model can show.
- C hides any loss of beds: with so little power it falls back on a small winter garden of fixed size. 31 to 34 is no change.

With a dryer, 0.4 m² more shoots bring +27 in A and +45 in B; 2 kWh a day more +18 and +42; lamps of 3.05 instead of 2.8 +4 and +6; 11 kinds instead of 14 +15 and +6.

## Limits

- The food model still uses the older house for heat and air; only the garden's beds, size, window and skylight are plan 5's. The dryer's absence comes from the climate study's house for plan 5, as extra power for each amount of plant light. Its vine area is smaller (1.09 m² against 1.55), its shelf larger; in all they are alike (4.1 m²).
- The screens' losses are those of the older window. The eye rinse's shade is left out of the count. No crop over 20% of the smaller garden would cost about 5 g in A.
- The work limit of 34 minutes a day is always slack here (22 to 24 are used). The garden study's 59 minutes is another figure.
- Whether the wiring carries the extra climate power was still to be checked. The worst month averages up to 29 kWh a day from outside in Seattle.

## Number changes for the shared list (still to be made)

| | From | To |
| --- | --- | --- |
| Food, A / B / C | 412 / 208 / 31 | 357 / 205 / 34 with a dryer; 277 / 196 / 32 without, provisional |
| Growing area | 5.28 m² | 4.11: leaves 1.29, shoots 0.50, vines 1.55, root trays 0.77 |
| Humidity at which drying starts, no dryer | 44% | 50 or 44% by place and month, for the climate thread to judge |
| Garden's lamps, choice A | 7.3 kWh a day | 6.8 with a dryer, 4.0 without |
| Power from outside, A | about 4,740 kWh a year | about 4,490 with a dryer, 5,160 without |
| The same, no garden power (C) | about 1,020 | about 980 with a dryer, 1,190 without |

**Read twice by a separate reader.** The first count held; the hand sum was wrong. In the count without a dryer 277 held; the reader found the drying setting, the plants' missing light in C and 9% of electrical loss, all worked in and run again. That last run and this wording still need a second reading.

Files: `garden/plan5_food.py` and `.csv`, `garden/plan5_light.py` and `.csv`, `garden/no_dryer_climate.py` and `.csv`, `garden/no_dryer_vent.py` and `.csv`. The light script is still to be run from its place in `garden/`, only as a copy beside the plan. Three times the rays change the light by 0.04% on average, 1.6% at the worst point.
