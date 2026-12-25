# The 25 virtual tests: where each one stands

2026-12-25. Brief 6.3. Read from the files on `main` (1b14543) and on the open branches, not from status texts. Tests marked † were rerun for this page: only the small automatic checks beside each study, not the big runs.

**Result: none of the 25 has passed in full.**

| State | Count | Tests |
| --- | --- | --- |
| Run, and misses its limit | 6 | VT-01, 08, 11, 14, 16, 21 |
| Run in part | 12 | VT-02, 03, 05, 07, 09, 12, 13, 15, 17, 18, 22, 25 |
| Reported by its thread, no file seen | 1 | VT-06 |
| Not started | 6 | VT-04, 10, 19, 20, 23, 24 |

**Two causes stand behind most gaps.** The trailer is not chosen, so there is no final body, frame, floor plan or CAD. And many results were made for an older body. **Every run that counts must be repeated on the chosen house.**

Gate 4 asks that all of them pass or have an accepted plan. The plan is the column "Next"; nobody has accepted it yet.

| Test | State | What the files show | Evidence | Next | Who |
| --- | --- | --- | --- | --- | --- |
| **VT-01** Weight and balance | **Misses** | Both finalists stay under 12,500 lb in the likely case, but neither has the 7% margin at the middle estimate: 4.2% (bumper-pull) and 2.3% (shorter gooseneck). Chance of staying under the limit 90 and 74%. The brief's 11 to 12% on the hitch no longer applies: the gooseneck needs 18 to 21% (SAF-05). Not from CAD | `gate1/weight-gooseneck`: `sim/weight/finalists/table.txt`. Newer figures with the heavier frames and the fire measures are in review, about one point lower | Commit them; repeat from CAD | Weight, then CAD |
| **VT-02** Strength | Part | Long gooseneck: steel neck alone 1.71 at 3 g, but 0.72 at 0.5 g sideways. Glued body carries its loads; with all glue gone and eight bolts a side only, 0.68, with back-up bolts it holds. Glue on the rail 1.6 in twist, 2.0 asked | `gate1/neck-frame`: `sim/gooseneck/neck.txt`; `gate2/deck-shell` † | Both finalists' frames are uncommitted. Repeat for the chosen one, with the new hitch beam | Trailer, shell |
| **VT-03** 80,000 km | Part | Neck and rails use 79 to 90% of the allowed stress at a ride of 0.20 g rms; the towing model gives 0.17 to 0.23, so the top of that range fails. **All of that counts on the shell's help against twist;** without it the overlap goes to about 1.7 times its limit. Axle hangers of the old frame are at the limit or up to a third over | `reports/gate-1/chassis.md`, `gate1/neck-frame`, `gate2/sway-105` | Repeat with the model's own ride; glued joints too | Trailer |
| **VT-04** Vibration | **Not started** | – | – | Body and frame modes, loaded and empty | Trailer, after the choice |
| **VT-05** Sway | Part | At 88 km/h committed runs meet the 5% limit for the goosenecks; the bumper-pull fails with 13% on the hitch (9.8% left, like for like) and passes with 14% (3.7%), but only 74 to 79% of its varied sets pass. Newer axle places are reported to pass, no file yet. The brief's 105 km/h was dropped by the owner (DEC-030); 105 fails the 5% limit. Braking in a wet bend is not shown | `gate2/sway-105`: `reports/gate-2/sway-88.md` † | Commit the newest runs; wet braking with anti-lock | Sway |
| **VT-06** Drag and range | Said to be run | Its thread reports a run. No file was found on GitHub, so it is not counted | none | Push it, state range at 88 km/h | Requirements |
| **VT-07** Panels in wind | Part | Only the whole house tipping: from 22 to 36 m/s without anchors, where 45 is asked. No fixing of any panel is worked out | `gate2/deck-shell`: `reports/gate-2/deck-shell.md` | Fixings of roof and ground panels, screens; 45 m/s parked, 105 km/h + 20 m/s wind (SAF-08) | Shell |
| **VT-08** A year of climate | **Misses** | Old floor plan B: 96 to 99.9% of hours in the band in five cities, if walls and furniture soak up moisture as assumed. With a third of that only Seattle passes | `reports/gate-1/2-moisture-heat-water.md`, `sim/moisture/` † | Repeat on the chosen house; measure the soaking up (PT-05) | Climate |
| **VT-09** Cold spots | Part | All chosen joints pass for open room air, three corners with only 0.7 to 0.9 °C to spare. Behind tight furniture and in still air some fail. Deck floor over the neck beams not run | `sim/shell-joints/` † | The missing spots, then the chosen house | Shell |
| **VT-10** Shower, cooking, rain | **Not started** | – | – | 60 minutes to fall below 60%, all together | Digital twin |
| **VT-11** No sun | **Misses** | 72 hours never works in ordinary Energy saver mode and not always in the strict one. The January figures are being rerun. 14 dark days: no run found | `reports/gate-1/electrical.md`; `gate1/dark-days` † | Rerun, 14 days, and heat and damp inside during both | Electrical, climate |
| **VT-12** Water for 14 days | Part | Sums, not a day-by-day run: one 200 L fill lasts 2.7 to 3.3 days. Water quality not followed | `sim/water/results.txt`, `sim/moisture/` † | 14 days with every tank and its germs, salt and age | Digital twin, water |
| **VT-13** Frost | Part | A bare pipe freezes in about 9 minutes at -18 °C. Draining within 10 minutes is not shown | `reports/gate-1/water-system.md`, `backup-heat-extraction.md` | Time to freeze at each spot; the draining, step by step | Climate, water |
| **VT-14** Smoke and escape | **Misses** | Hand sum: sleepers have 30 to 55 s after the alarm for most fires, need 45 to 65, and SAF-10 asks for 180 or more. A fire in the bed leaves no way out by our 1 m rule. Six measures, adopted provisionally, bring it to about 95 to 120 s (gooseneck) or 110 to 140 (bumper-pull), still too little | `reports/gate-3/fire-and-escape.md` †, `fire-options.md` | Real fire model (FDS), measures included | CAD work, on the owner's computer |
| **VT-15** Light | Part | Sunlight on the crops is far under their need, lamps make up the rest. Lamps on the canopy, the desk, and 1 lux at the pillow: not run | `sim/daylight/` | The three lamp cases | Layout |
| **VT-16** Dead or lying controllers | **Misses** | The committed run breaks a rule in 567 of 23,928 cases, 547 of them leaks stopped too late. A newer run is being made | `gate1/controls`: `sim/controls/matrix.csv` † | Commit the newer run; its report still has empty places | Controls |
| **VT-17** Wrong dosing | Part | Late deliveries and power cuts only. Overdose, empty or swapped bottle and stuck pump not run. A timer in the machine stops its main pumps after 160 to 217 s; its two fine pumps have no such limit, and nothing limits a whole day | `sim/interfaces/`, `interfaces/ICD-01-dosing-machine.md` | The four faults, with the added cut-off (110 L or 22 min) | Garden |
| **VT-18** Attack, no internet | Part | 30 days without internet pass in the model; 20,000 random messages, none wrongly accepted. Attack from the guest network not run | `gate1/controls` † | The attack | Network |
| **VT-19** Service access | **Not started** | – | – | The 20 most frequent tasks, needs the drawn house | Build plan |
| **VT-20** Set-up by one person | **Not started** | First guesses already go past 20 minutes when anchors are needed | – | Step list with times, on paper | Build plan |
| **VT-21** Food for a year | **Misses** | Run over 52 weeks: 566 to 773 g/day in spring and summer against 800, in no city enough. Winter's 300 holds only with mushrooms. The 15 crops of SYS-013 fail by one week in Minneapolis and Seattle. Electricity stops it first, then care time | `reports/gate-3/vt-21-food-year.md` | The owner settles the target; repeat with measured yields | Garden |
| **VT-22** Daylight | Part | 50% asked, 91% found for the lower floor of the long gooseneck and 94 to 96% for the first house. Glare not judged | `sim/daylight/`, `interior/daylight.csv` † | Glare at table and work place; the chosen house | Layout |
| **VT-23** Eight headings | **Not started** | The house model only faces south | – | Turn the model; SYS-016, SYS-017 | Digital twin |
| **VT-24** Glass on the road | **Not started** | – | – | Shock, twist, stones, side wind | Shell |
| **VT-25** Rebuild from GitHub | Part | From the old README it failed. With the full package list all 22 rebuild steps and 240 further tests pass on GitHub's own clean Linux machine. No Windows, no outsider, no release yet | [clean rebuild](clean-rebuild.md) † | Repeat on the release; then a person outside the team, for SYS-018 | This work, then an outsider |

## Order that saves the most work

1. **Now, needs no trailer:** VT-06 (push), VT-10, VT-17, VT-18, VT-20 on paper, VT-16 (commit).
2. **After the trailer choice, first the ones that can still change it:** VT-01, 02, 05, 14, 11.
3. **After the frame is fixed:** VT-03, 04, 07, 24, then 08, 09, 12, 13, 15, 22, 23.
4. **After the house is drawn:** VT-19, VT-20 again, VT-21 with the final shelves, VT-25 on the release itself.

## What a pass here will never mean

A virtual pass is SIMULATED. It does not make anything safe, certified or road legal. The real tests are in [physical tests](physical-tests.md) and the judgments that only professionals can give are in [the review packets](../../safety/reviews/README.md). Which test proves which safety rule: [safety coverage](../../interfaces/safety-coverage.md).
