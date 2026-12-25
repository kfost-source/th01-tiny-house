# Food of floor plan 5: first count, on hold

**2026-12-25. NOT REVIEWED. Do not use these figures for a decision yet.** The work stopped here because the computer is needed for other things.

Plan: `gate2/interior-short` fffbbb7e. Six roof panels, no mushrooms, 15% loss of leaves, average of five cities over the year. CALCULATED from ASSUMED yields; sunlight SIMULATED.

| g a day | Older plan | Plan 5 |
| --- | --- | --- |
| A. Hookup, at most 12 kWh a day extra | 412 | **357** |
| B. At most 4 kWh a day extra | 208 | **205** |
| C. No extra power | 31 | **34** |

- **The hand sum of about 380 is too high.** The smaller beds alone bring A to 357. It assumed that the saved lamp power makes more food on the shelves that stay; the model's lamps use less power instead (6.5 kWh a day, 7.3 before), so the beds look full part of the time. Why is not traced.
- **Shorter window and narrower skylight cost about 1 g** in A. The longer window would give 358.
- C rising from 31 to 34 is within what this model can tell, so read it as no change.

## What would win food back without moving anything

| Change | A | B | Its price |
| --- | --- | --- | --- |
| 0.2 m² of leaves become shoots | +13 | +8 | more seed and care; not worked out |
| 0.4 m² of leaves become shoots | +26 | +16 | the same, more of it |
| 2 kWh a day more from the hookup | +19 | +43 | about 420 to 590 kWh a year |
| Better lamps, 3.05 instead of 2.8 | +4 | +6 | lamp price not looked up |

First idea, to be checked: more shoots, then more hookup power.

## Where it stopped, what comes next

1. A separate reviewer reads `garden/plan5_food.py`, the changed lines in `shore_power_food.py` and `dark_spells.py`, and these figures.
2. Check why ten more minutes of care change nothing at all, and what fills up first in A.
3. Seed, care and taste of more shoots; whether the hookup and wiring carry 14 kWh.
4. Run the tests; correct the food page (412 / 208 / 31) and STATUS only after the review.

**Limits:** the heat and air model is still the older house's, with only the garden's size, window and skylight changed. The screens' losses are those of the older window. The shade of the eye rinse is not in the light run. No crop over 20% of the smaller garden would cost about 5 g in A.

**Check:** the same script gives 412.1, 208.2 and 30.7 for the older plan, as before. Three times the rays change the light by 0.04% on average, 1.6% at the worst point.

Run: `python garden/plan5_food.py`. Figures: `garden/plan5_food.csv`, light: `garden/plan5_light.csv`.
