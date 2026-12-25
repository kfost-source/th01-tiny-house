# More normal days off the grid: what helps most

2026-12-25. For the owner's wish that the house works off the grid much as it does on a hookup. SIMULATED on paper loads, nothing built, bought or measured. Six fixed roof panels, no garden, 27 kWh.

**Answer: about 23 more normal days and 22 fewer hookup days a year from five habits and settings. Stronger panels would bring about twice as much again, but none is shown to hold on the roof yet.** All numbers keep the germ rule: water stays hot all day, also in the saving mode.

| Days a year, normal / saving / hookup | Denver | Minneapolis | Seattle | Phoenix | Atlanta | mean, normal / hookup |
|---|---|---|---|---|---|---|
| **Today's plan** | 180/59/126 | 75/101/189 | 114/53/198 | 109/99/158 | 56/130/180 | **107 / 170** |
| **With the five habits** | 202/51/113 | 101/85/179 | 127/47/191 | 138/125/103 | 82/126/158 | **130 / 149** |
| And the climate unit on the fuller battery half | 207/49/110 | 104/87/175 | 128/47/191 | 141/122/102 | 82/126/158 | 132 / 147 |
| And 505 W panels ([still to be shown to hold](stronger-roof-panels.md)) | 230/50/85 | 154/61/151 | 156/50/160 | 219/130/16 | 158/115/92 | 183 / 101 |

**Read with it:**

- **Corrected on 2026-12-25:** the first version counted water heated once a day on saving days, which the germ rule does not allow, and so showed 112 / 148 for today. It also gave a wrong mean of 91 normal days for the case with the rule; the right one is 107.
- **If the [six germ conditions](hot-water-power.md) are met one day:** 112 / 148 today, 133 / 138 with the habits.
- **The habits do not meet the wish by themselves.** Winter in the north needs a hookup in every case.
- **A normal day is not yet a night people may sleep without a hookup.** Nights allowed by the twin's draft rule, same order of cities: today 175/139/149/178/160, habits 185/147/152/212/172.
- **"Today's plan" counts savings that are still to be built:** small refrigerator, pressure cooker, low-power water valves, quieter fresh-air unit, heater jacket.
- **Damp costs days, and is worth it:** drying to 53% on saving days too costs 5 normal days and 10 hookup days. Without it the rooms are over 60% for 1,250 hours a year in Minneapolis, 2,500 in Seattle and 2,700 in Atlanta if the house saved all year; with it about 50 to 120. SYS-004 asks for 60% or less. The dehumidifier runs 1 to 2 hours at noon (climate). In dry winter weather in the north the spare fan can do it for a little less; not counted.
- **Garden corner at 15 °C instead of 12:** at 12 it drips there and mold starts (climate). It wins almost nothing; it stays because it costs nothing.

## Ranking, one change at a time

Days are means of the five cities, each change alone.

| Change | Normal days won | Hookup days saved | Extra $ | Extra kg | Comfort lost |
|---|---|---|---|---|---|
| 1. Panels of 540 W instead of 430, same places | 77 | 69 | still unknown | +36 with mounts | none; **fails our wind rule** |
| 2. Panels of 505 W, thin glass on strips | 52 | 51 | still unknown | +35 with mounts | none; [still to be shown to hold](stronger-roof-panels.md) |
| 3. Hot water only from about 13:00 to 17:30 | 26 | 23 | two probes, a timer | 0 | large; **not allowed until six germ conditions are met** |
| **4. Half the warm water at the sinks, showers of 10 L at 39 °C** | **16** | **17** | 0 | 0 | small |
| 5. Saving mode from 35% instead of 50% | 11 | 15 worse | 0 | 0 | none, but more plugging in |
| 6. Cooling to 27 °C with a fan instead of 25 | 11 | 2 | 50 (ASSUMED) | 1.5 | clear |
| **7. Satellite dish 5 hours a day, phone network for the rest** | **9** | **2** | phone plan | 0 | small, but only where the phone works |
| 8. Saving mode looks at tomorrow's sun | 7 | 3 worse | 0 | 0 | none |
| 9. Cooling to 26 °C with a fan | 6 | 1 | 50 (ASSUMED) | 1.5 | 26.4 to 26.9 °C for 650 to 4,900 hours a year |
| 10. Air dried to 58% instead of 53 | 4 | 1 | 0 | 0 | **breaks SYS-004 (60%)**, out |
| 11. Climate unit, dish and valves on the fuller battery half | 3 | 5 | still unknown | still unknown | none; relays, to be designed |
| 12. One hot meal a day | 3 | 1 | 0 | 0 | large for little |
| 13. In saving mode dish off and only soup | 3 | 11 | 0 | 0 | large |
| 14. Main meal and charging at noon | 3 | 0 | 0 | 0 | small, not worth a rule |
| **15. In saving mode a shower every second day** | **2** | **11** | 0 | 0 | only on saving days |
| 16. Rooms heated to 19 °C instead of 20.5 | 2 | 0 | 0 | 0 | clear; less heat stored for a cold night |
| **17. Empty garden corner between 15 and 30 °C** | **0** | **0** | 0 | 0 | none |
| **18. On saving days air dried to 53% too** | **3 worse** | **8 worse** | 0 | 0 | none: healthier, against mold |

Bold: the package now. Number 9 is the owners' own choice: on top of everything it wins 10 more normal days.

**For comparison:** four ground boards win 129 normal days and save 82 hookup days in the twin's run (`sim/twin/boards.csv`). That run heats water once a day on saving days, so it does not compare exactly with this table. They weigh 98 kg, are set out by hand and are not allowed.

**Why so much from a quarter more sun:** for much of the year sun and use are nearly equal, so a little more tips many days. Energy bought falls less, from about 740 to 520 kWh a year with 540 W. Phoenix and Atlanta gain most and are the least certain.

**Why shifting work to noon brings little:** the battery carries a day's sun into the evening. Mostly sun is missing, not timing.

**Left alone:** fresh air, alarms, the rules for cold nights. Controllers, contactors and inverters gave no further saving with a product behind it. Heat from the shower drain and heat pump tanks do not pay here ([hot water](hot-water-power.md)).

## Step by step

Each line on top of the ones before, so nothing is counted twice.

| Step | Normal days won | Hookup days saved |
|---|---|---|
| Sinks and showers | 16 | 17 |
| Dish 5 hours a day | 9 | 4 |
| Saving mode: a shower every second day | 3 | 11 |
| Garden corner | 1 | 0 |
| Saving mode: air dried to 53% | 5 worse | 10 worse |
| Climate unit on the fuller half | 2 | 1 |
| 505 W panels | 51 | 46 |
| **All together** | **76** | **69** |

Old house (10% less sun, battery at 80%): 69 normal days today, 94 with the habits, 140 with everything. If the new panels give a tenth less than hoped, everything together still wins 46.

**The two battery halves:** electrical plans no converter between them. The third pair of panels goes to the emptier half by relay, which today's plan already counts. New is only that the rooms' climate unit, dish and valves can change over, chosen twice a day. That brings little.

## The panels

Now a study of its own: [can a stronger panel be held?](stronger-roof-panels.md) In short: framed glass panels of 500 to 540 W fail the wind rule, thin glass of 505 W glued on strips reaches 2.05 on paper for 35 kg more but leaves no room for a second hold, and nothing on sale does it without new kilos. **Today's 430 W panel stays in the plan.**

## How it was done

- `electronics/normal-days/levers.py`, results in `levers.csv` and `levers.md`. It uses the whole-house twin's loads, house model and day rules (`sim/twin/offgrid.py`, 5190ae1) and stops if its own count for today's plan differs from the twin's, for the case with water heated once a day that the twin runs. A shower every second day counts 0.25 kWh a day, two showers of 10 L (CALCULATED); the twin takes 0.4.
- A day counts by its worst hour: *saving* starts under 50% in one battery half and ends at 65%; *hookup* means a half would go under 20%. With tomorrow's sun in view, saving starts at 35% when the next day should bring as much sun as normal living uses; forecast wrong by 25% (ASSUMED). Most of that gain comes from the lower limit, not from the forecast.
- Dish: 25 W for 5 hours and 0.07 kWh for the server (ASSUMED from the [daily power](daily-power.md) study). Fan: 10 W while the rooms are over 25 °C (ASSUMED).
- **Too good:** no snow, shade or dirt beyond the 78%; people keep the habits every day. **Not in it:** loads as they change by the hour; the twin spreads most of them evenly.

- Sinks and showers at 1.2 kWh a day need the heater's jacket and 18 °C water; with freshly filled 8 °C water it is 1.6.
- **Checked:** two separate reviews, 24 findings in all, the second together with the panel study. Worked in; this version still needs a second review.

## Next

1. **Electrical:** the changeover of the climate unit.
2. **Controls:** dish hours, a shower every second day and an hour or two of drying at noon in the saving mode.
3. **Plumbing and climate:** the six germ conditions.
4. **Twin:** rerun the package as the counting run.
