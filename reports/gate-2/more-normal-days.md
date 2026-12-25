# More normal days off the grid: what helps most

2026-12-25. For the owner's wish that the house works off the grid much as it does on a hookup. SIMULATED on paper loads, nothing built, bought or measured. Six fixed roof panels, no garden, 27 kWh.

**Answer: more sun power on the same six roof places is by far the strongest lever, but no panel is shown that both gives it and holds on the roof.** What can be done now are four habits and settings: 25 more normal days a year, 21 fewer that need a hookup. With stronger panels, if a way to hold them is found, and battery halves that share evenly, normal days would double.

| Days a year, normal / saving / hookup | Denver | Minneapolis | Seattle | Phoenix | Atlanta | mean, normal / hookup |
|---|---|---|---|---|---|---|
| Today's plan | 183/66/117 | 80/111/175 | 117/65/183 | 114/134/117 | 65/150/150 | 112 / 148 |
| **Package now: four habits** | 203/58/105 | 111/94/161 | 136/63/166 | 143/144/79 | 92/148/125 | **137 / 127** |
| And halves that share evenly (to be designed) | 212/55/99 | 122/91/153 | 139/63/163 | 151/139/75 | 101/153/111 | 145 / 120 |
| **And 540 W panels (no way to hold them yet)** | 245/51/70 | 182/54/129 | 181/42/143 | 309/55/2 | 209/120/36 | **225 / 76** |

**Read with it:**

- **The habits do not meet the wish by themselves.** Winter in the north needs a hookup in every case.
- **A normal day is not yet a night people may sleep without a hookup.** Nights allowed by the twin's draft rule, same order of cities: today 174/146/153/199/178, habits 185/158/162/227/195, everything 197/181/187/334/258.
- **"Today's plan" counts savings that are not built:** small refrigerator, pressure cooker, low-power water valves, quieter fresh-air unit, heater jacket.
- **Saving days count on hot water heated once a day, which the germ rule does not allow yet** ([six conditions](hot-water-power.md)). With water kept hot all day, today's plan has 91 normal and 170 hookup days; the four habits then win 28 and save 32.
- **Damp:** on saving days the air is dried only to 65%. The house is then over the 60% limit of SYS-004 for longer than allowed in Minneapolis, Seattle and Atlanta, already in today's plan (reviewer's count).

## Ranking, one change at a time

Days are means of the five cities, each change alone.

| Change | Normal days won | Hookup days saved | Extra $ | Extra kg | Comfort lost |
|---|---|---|---|---|---|
| 1. Panels of 540 W instead of 430, same places | 75 | 58 | about 0 to 1,600 (ASSUMED) | +54, mounts not counted | none; **fails our wind rule as sold** |
| 2. Hot water only from about 13:00 to 17:30 | 21 | 2 | two probes, a timer | 0 | large; **not allowed until six germ conditions are met** |
| 3. Cooling to 27 °C with a fan instead of 25 | 13 | 2 | 50 (ASSUMED) | 1.5 | clear |
| **4. Half the warm water at the sinks, showers of 10 L at 39 °C** | **12** | **1** | 0 | 0 | small |
| **5. Satellite dish 5 hours a day, phone network for the rest** | **9** | **2** | phone plan | 0 | small, but only where the phone works |
| 6. Saving mode from 35% instead of 50% | 9 | 16 worse | 0 | 0 | none, but more plugging in |
| 7. Sun and load shared evenly by the battery halves | 8 | 10 | not known | not known | none; upper bound, no design |
| 8. Cooling to 26 °C with a fan | 7 | 1 | 50 (ASSUMED) | 1.5 | 26.4 to 26.9 °C for 650 to 4,900 hours a year |
| 9. Saving mode looks at tomorrow's sun | 5 | 3 worse | 0 | 0 | none |
| 10. Air dried to 58% instead of 53 | 5 | 0 | 0 | 0 | **breaks SYS-004 (60%)**, out |
| 11. One hot meal a day | 4 | 0 | 0 | 0 | large for little |
| **12. In saving mode a shower every second day** | **3** | **19** | 0 | 0 | only on saving days |
| 13. Rooms heated to 19 °C instead of 20.5 | 3 | 0 | 0 | 0 | clear; less heat stored for a cold night |
| 14. In saving mode dish off and only soup | 2 | 12 | 0 | 0 | large |
| 15. Main meal and charging at noon | 2 | 0 | 0 | 0 | small, not worth a rule |
| **16. Empty garden corner between 12 and 30 °C** | **1** | **0** | 0 | 0 | none |

Bold: the package now. Number 8 is the owners' own choice: on top of everything it wins 7 more normal days.

**For comparison:** four ground boards win 129 normal days and save 82 hookup days (the twin's newest run, `sim/twin/boards.csv`). They weigh 98 kg, are set out by hand and are not allowed.

**Why so much from a quarter more sun:** for much of the year sun and use are nearly equal, so a little more tips many days. Energy bought falls less, from about 650 to 470 kWh a year. Phoenix and Atlanta gain most and are the least certain.

**Why shifting work to noon brings little:** the battery carries a day's sun into the evening. Mostly sun is missing, not timing.

**Left alone:** fresh air, alarms, the rules for cold nights. Controllers, contactors and inverters gave no further saving with a product behind it. Heat from the shower drain and heat pump tanks do not pay here ([hot water](hot-water-power.md)).

## Step by step

Each line on top of the ones before, so nothing is counted twice.

| Step | Normal days won | Hookup days saved |
|---|---|---|
| Sinks and showers | 12 | 1 |
| Dish 5 hours a day | 9 | 3 |
| Saving mode: a shower every second day | 4 | 18 |
| Garden corner | 0 | 0 |
| Halves that share evenly | 8 | 7 |
| 540 W panels | 80 | 44 |
| **All together** | **113** | **72** |

Old house (10% less sun, battery at 80%): 72 normal days today, 99 with the habits, 180 with everything. If the new panels give a tenth less than hoped, everything together still wins 82.

## The panels

The candidate is a light glass panel with contacts on the back, [LONGi LR7-60HVHL](https://static.longi.com/LR_7_60_HVHL_535_560_W_EN_8582051c27.pdf): 535 to 560 W, 1,990 x 1,134 x 30 mm, 16.3 kg, loses 0.26% for each degree. Today's Sunman: 430 W, 2,054 x 1,093 mm, 7.3 kg, 0.38%. 540 W is counted, the class [one Danish shop lists](https://www.lemu.dk/en/product/longi-hi-mo-x10-guardian-light-lr7-60hvhl-535-540wp-id-7800451014).

- **Fit, by hand:** the far row and the crosswise panel need 7,134 mm of length instead of 7,283. Each panel is 41 mm wider, so the skylight or the edges lose about that much, and the edges are already short on two sides. Layout must draw it.
- **Hold: fails as sold.** The maker gives 2,400 Pa from behind. Our rule SAF-08 (105 km/h and 20 m/s of head wind) pulls with 2,520 Pa and asks for twice that, so the factor is 0.95 instead of 2.0, and 0.65 in the upper wind case. Today's panel has the same figure and is saved on paper by 15 glued strips. LONGi [describes clamps](https://eu.longi.com/press/longi-launches-light-weight-back-contact-module-for-c-i-rooftops-with-load-limits) and a design that avoids glue, so that way may be closed. The [mounts study](roof-panel-mounts.md) has already turned down heavier framed glass on clamps for its weight.
- **Thin glass:** 1.6 mm, hail test 25 mm. Nothing is known about years on the road.
- **Weight:** +54 kg for the panels, before stronger mounts. The 10% weight reserve is not met even now. Leaving the old 140 kg ground set at home would more than pay for it, which is the owner's choice.
- **Electrics:** 15.3 A instead of 10.7, 45 V instead of 50 a panel. Fuses, wires and the set limits of the solar controllers must be checked; such limits are not in the sums.
- **Price:** the maker names Europe as the market; no US price or seller for this light version was found. $0 to 1,600 more is a guess, freight for six included.

**Other ways to more watts:** common heavy glass of 485 W wins 41 normal days for about 100 kg more, not worth it. Flexible panels with the same modern cells ([325 W, 1,034 x 1,499 mm, 6.2 kg](https://www.custommarineproducts.com/flexible-panel-specifications.html)) give about 10% more for each square metre than today's. No size found fits our six places, and they cost many times more.

## How it was done

- `electronics/normal-days/levers.py`, results in `levers.csv` and `levers.md`. It uses the whole-house twin's loads, house model and day rules (`sim/twin/offgrid.py`, 5190ae1) and stops if its own count for today's plan differs from the twin's.
- A day counts by its worst hour: *saving* starts under 50% in one battery half and ends at 65%; *hookup* means a half would go under 20%. With tomorrow's sun in view, saving starts at 35% when the next day should bring as much sun as normal living uses; forecast wrong by 25% (ASSUMED). Most of that gain comes from the lower limit, not from the forecast.
- Dish: 25 W for 5 hours and 0.07 kWh for the server (ASSUMED from the [daily power](daily-power.md) study). Fan: 10 W while the rooms are over 25 °C (ASSUMED).
- **Too good:** no snow, shade or dirt beyond the 78%; people keep the habits every day. **Not in it:** loads as they change by the hour; the twin spreads most of them evenly.

- Sinks and showers at 1.2 kWh a day need the heater's jacket and 18 °C water; with freshly filled 8 °C water it is 1.6.
- **Checked:** one separate review, 12 findings. It took the drier-air setting out, moved the panels from "choose" to "find a way", corrected the noon runs and added the halves. This version was not reviewed again.

## Next

1. **Roof mounts and wind:** can any panel of 500 W or more be held on these six places, with a second hold? This decides most of the gain.
2. **Electrical:** a way for the two battery halves to share sun and load evenly.
3. **Controls:** dish hours, and a shower every second day in the saving mode.
4. **Plumbing and climate:** the six germ conditions; damp on saving days.
5. **Twin:** rerun the package as the counting run.
