# The 25 virtual tests: where each one stands

2026-12-25. Brief 6.3. Read from the files themselves on `main` (1b14543) and on the open branches; status texts were left aside. Tests marked † were rerun for this page: only the small automatic checks beside each study; the big runs are still to be repeated.

**Result: none of the 25 has passed in full.**

| State | Count | Tests |
| --- | --- | --- |
| Run, and misses its limit | 8 | VT-01, 08, 11, 14, 16, 19, 20, 21 |
| Run in part | 13 | VT-02, 03, 05, 06, 07, 09, 12, 13, 15, 17, 18, 22, 25 |
| Still to be started | 4 | VT-04, 10, 23, 24 |

**The trailer is the shorter gooseneck, chosen by the owner on 2026-12-25.** Results for the bumper-pull are taken out of this page.

**Two causes stand behind most gaps.** The chosen house has no final body, frame, floor plan or CAD yet. And many results were made for an older body. **Every run that counts must be repeated on the chosen house.**

Gate 4 asks that all of them pass or have an accepted plan. The plan is the column "Next"; nobody has accepted it yet.

| Test | State | What the files show | Evidence | Next | Who |
| --- | --- | --- | --- | --- | --- |
| **VT-01** Weight and balance | **Misses** | **Today the house is under the limit on paper in the middle estimate, far from its margin:** 5,669 kg, 0.0% under 12,500 lb, without the ground panels (DEC-093); likely 5,582 kg, 1.6% under. Chance of staying under it 50%, none for the 7% margin. The frame weight is still open and these sums still need a review. The hitch needs 18 to 21% by the sway study (SAF-05). Not from CAD | `gate1/weight-gooseneck` (4f3f758): `sim/weight/finalists/table.txt`, `packages.txt` for what could be saved | Commit them; repeat from CAD | Weight, then CAD |
| **VT-02** Strength | Part, already misses | Frame alone: 2.0 or more at 3 g and 1.59 or more sideways with braking, 1.5 asked. **A review has since found this frame too light; a heavier one is being worked out.** Body on the older long gooseneck: glue on the rail 1.6 in twist, 2.0 asked; with all glue gone eight bolts a side fail (0.68), back-up bolts hold | `gate1/neck-frame` (cbc1202): `sim/gooseneck/compare.txt`, `rail_both.txt`; `gate2/deck-shell` † | See below | Trailer, shell |
| **VT-03** 80,000 km | Part, already misses | Neck and rails use 79 to 90% of the allowed stress at a ride of 0.20 g rms; the towing model gives 0.17 to 0.23, and 0.29 to 0.32 at the rail over the front axle, so parts of it fail. **All of that counts on the shell's help against twist;** without it the overlap goes to about 1.7 times its limit. Axle hangers of the old frame are at the limit or up to a third over | `reports/gate-1/chassis.md`, `gate1/neck-frame`, `gate2/sway-105` | Repeat with the model's own ride; glued joints too | Trailer |
| **VT-04** Vibration | **Still to be started** | – | – | Body and frame modes, loaded and empty | Trailer, after the choice |
| **VT-05** Sway | Part | At 88 km/h committed runs meet the 5% limit, our own reading of the brief's "dies out within three cycles", for the goosenecks. Newer axle places are reported to pass, no file yet. The brief's 105 km/h was dropped by the owner (DEC-030); 105 fails the 5% limit. Braking in a wet bend is still to be shown | `gate2/sway-105`: `reports/gate-2/sway-88.md` † | Commit the newest runs; wet braking with anti-lock | Sway |
| **VT-06** Drag and range | Part | **Report only: the brief asks for a figure and sets no limit, so this proves no rule.** Drag area about 4.3 m² (3.2 to 5.8). On an ordinary day at 88 km/h about 130 km with a 170 kWh electric pickup, 520 with a diesel, 400 with a petrol one. By sums: the drag factor of 0.60 is ASSUMED, no airflow run. The test runs at 88 km/h (55 mph) only: the owner dropped 105 km/h on 2026-12-24 ("Let's keep the limit to 55 mph", DEC-030). Second review of the corrections still due | `gate2/towing-range`: `reports/gate-2/towing-range.md` | See below | Requirements |
| **VT-07** Panels in wind | Part | **No result for this test itself:** no fixing of any panel is worked out. What exists is the whole house tipping without anchors from 22 to 36 m/s; that belongs to our rule SAF-17, which asks for 45 with tie-downs | `gate2/deck-shell`: `reports/gate-2/deck-shell.md` | Fixings of roof and ground panels, screens; 45 m/s parked, 105 km/h + 20 m/s wind (SAF-08) | Shell |
| **VT-08** A year of climate | **Misses** | Old floor plan B: 96 to 99.9% of hours in the band in five cities, if walls and furniture soak up moisture as assumed. With a third of that only Seattle passes | `reports/gate-1/2-moisture-heat-water.md`, `sim/moisture/` † | Repeat on the chosen house; measure the soaking up (PT-05) | Climate |
| **VT-09** Cold spots | Part | All chosen joints pass for open room air, three corners with only 0.7 to 0.9 °C to spare. Behind tight furniture and in still air some fail. Deck floor over the neck beams still to be run | `sim/shell-joints/` † | The missing spots, then the chosen house | Shell |
| **VT-10** Shower, cooking, rain | **Still to be started** | – | – | 60 minutes to fall below 60%, all together | Digital twin |
| **VT-11** No sun | **Misses** | 72 hours always fails in ordinary Energy saver mode and sometimes fails in the strict one. The January figures are being rerun. 14 dark days: no run found | `reports/gate-1/electrical.md`; `gate1/dark-days` † | Rerun, 14 days, and heat and damp inside during both | Electrical, climate |
| **VT-12** Water, 14-day run | Part | **Report only: the brief asks for a figure and sets no limit, so this proves no rule.** Sums, with the day-by-day run still to come: one 200 L fill lasts 2.7 to 3.3 days. **The brief sets no number of days to reach.** It asks for a 14-day run without a refill that says on which day the water runs out, and for the quality limits, which are still to be followed | `sim/water/results.txt`, `sim/moisture/` † | See below | Digital twin, water |
| **VT-13** Frost | Part | A bare pipe freezes in about 9 minutes at -18 °C. That draining works is still to be shown; 10 minutes for it is our own goal | `reports/gate-1/water-system.md`, `backup-heat-extraction.md` | Time to freeze at each spot; the draining, step by step | Climate, water |
| **VT-14** Smoke and escape | **Misses** | Hand sum: sleepers have 30 to 55 s after the alarm for most fires, need 45 to 65. The brief asks that both ways out stay usable long enough to escape, in kitchen, battery-bay and wall fires. Both ways are still to be shown for all three, and a wall fire is still to be run. The 180 of SAF-10 is our own goal. A fire in the bed leaves no way out by our 1 m rule. Six measures, adopted provisionally, bring it to about 95 to 120 s, by a hand sum that no fire model has confirmed. **First bed fire in a fire model, 2026-12-25, bed door open, 10 cm grid: worse than the hand sums.** The windows are lost 54 to 58 s after the alarm at 0.6 to 0.8 m, the pillow on the sun side after 31 s (SIMULATED by the CAD thread, passed on by the fire thread). The grid is too coarse, so it decides nothing | `reports/gate-3/fire-and-escape.md` †, `fire-options.md` | Real fire model (FDS), measures included | CAD work, on the owner's computer |
| **VT-15** Light | Part | Proves a part of SYS-014 (light on the plants) and of SYS-010 (1 lux or less at the pillow). Sunlight on the crops is far under their need, lamps make up the rest. Lamps on the canopy, the desk, and 1 lux at the pillow: still to be run | `sim/daylight/` | The three lamp cases | Layout |
| **VT-16** Dead or lying controllers | **Misses** | The committed run breaks a rule in 567 of 23,928 cases, 547 of them a leaking tank while shore water fills it. **The good results of version 1 for a house plugged in during frost are void:** the program took shore power for sunshine. Version 2 corrects that and is still to be merged | `gate1/controls`: `sim/controls/matrix.csv` † | Commit the newer run; its report still has empty places | Controls |
| **VT-17** Wrong dosing | Part | Late deliveries and power cuts only. Overdose, empty or swapped bottle and stuck pump still to be run. A timer in the machine stops its main pumps after 160 to 217 s; its two fine pumps have no such limit, and nothing limits a whole day | `sim/interfaces/`, `interfaces/ICD-01-dosing-machine.md` | The four faults, with the added cut-off (110 L or 22 min) | Garden |
| **VT-18** Attack, no internet | Part | 30 days without internet pass in the model; 20,000 random messages, none wrongly accepted. Attack from the guest network still to be run | `gate1/controls` † | The attack | Network |
| **VT-19** Service access | **Misses** | On paper, times ASSUMED: of 20 jobs 3 fit in 10 minutes, 6 fail, 11 wait for a result because the part is still to be drawn. Calibrating the dosing machine takes about 4 hours whatever we draw | `reports/gate-4/service-and-setup.md` | See below | Build plan, layout |
| **VT-20** Set-up by one person | **Misses** | On paper, times ASSUMED: about 35 minutes before people may enter; 22 to 23 with six cheap fixes. **The brief gives 20 minutes to Home mode, and that is more than going in:** by the whole Arrival list it is about 3.6 hours, anchors about two of them. Pack-down, which the test also covers, about 3.4 hours | `reports/gate-4/service-and-setup.md` | See below | Build plan |
| **VT-21** Food for a year | **Misses** | Run over 52 weeks: 566 to 773 g/day in spring and summer against 800, in no city enough. Winter's 300 holds only with mushrooms. The 15 crops of SYS-013 fail by one week in Minneapolis and Seattle. Electricity stops it first, then care time | `reports/gate-3/vt-21-food-year.md` | The owner settles the target; repeat with measured yields | Garden |
| **VT-22** Daylight | Part | 50% asked, 91% found for the lower floor of the long gooseneck and 94 to 96% for the first house. Glare still to be judged | `sim/daylight/`, `interior/daylight.csv` † | Glare at table and work place; the chosen house | Layout |
| **VT-23** Eight headings | **Still to be started** | The house model only faces south | – | Turn the model; SYS-016, SYS-017 | Digital twin |
| **VT-24** Glass on the road | **Still to be started** | – | – | Shock, twist, stones, side wind | Shell |
| **VT-25** Rebuild from GitHub | Part | From the old README it failed. With the full package list all 25 rebuild steps and 343 further tests pass on GitHub's own clean Linux machine. On a clean Windows machine 22 of 25 steps pass, Blender crashes in three. No outsider, no release yet | [clean rebuild](clean-rebuild.md) † | Repeat on the release; then a person outside the team, for SYS-018 | This work, then an outsider |

## One next step for each test that misses or is partly done

The step that brings it closest to passing. "Alone enough?" says whether that step could be the last one. The four tests still to be started (VT-04, 10, 23, 24) are left out of this list.

| Test | The one next step | Alone enough? | Waits for | Owner, branch |
| --- | --- | --- | --- | --- |
| VT-01 | Settle the frame weight, then choose what comes out of the house and run it again | **No, today, before the weight plan.** The largest set worked out reaches 6.2% in the middle: 120 kg of belongings in the truck, less glass, four roof panels, four battery packs, a dry garden on the road and lighter legs. **No set yet reaches 7%** | The owner, for what is given up | Weight, `gate1/weight-gooseneck` |
| VT-02 | Raise the glue on the rail from 1.6 to 2.0 in twist, on the chosen frame | No: frame and shell have to be rerun with the heavier frame | The new frame | Shell, `gate2/deck-shell`, with trailer |
| VT-03 | Repeat the life sum with the ride of each place itself: 0.29 to 0.32 g at the rail over the front axle instead of 0.20 everywhere; hangers and holes included | Yes, if sizes are raised where it fails. Rails with holes are at 0.94 to 1.07 of the limit already at 0.20 g | The new frame | Trailer, `gate1/neck-frame` |
| VT-05 | Commit the runs at the new axle place, 5.50 m with 20% on the hitch, and repeat them if the battery moves behind the wheels, with the reserve of SAF-03, our own goal: 30% or less left at 105 km/h. | For sway yes; wet braking stays open under SAF-04 | – | Sway, `gate2/sway-105` |
| VT-06 | Merge the study, once its last corrections are reviewed. The 105 km/h figure of the brief is no longer asked (DEC-030) | Yes, the brief asks only for the figures, honestly reported. An airflow run in place of the assumed drag factor is our own wish | – | Requirements, `gate2/towing-range` |
| VT-07 | Sum for every roof-panel fixing at 45 m/s parked and at 105 km/h plus 20 m/s wind, factor 2.0 | No, ground panels and screens follow | – | Shell, `gate2/deck-shell` |
| VT-08 | Run the year with a third of the moisture storage and find the drying power that still holds 95% in all five cities | No: repeat on the chosen house; PT-05 then says which storage is true | – | Climate |
| VT-09 | Set a least air gap behind furniture and rerun the spots that fail: tight furniture, skylight corner | No, the deck floor over the neck beams is still to run | – | Shell |
| VT-11 | Rerun 72 hours in strict mode with the backup heater, battery aged to 80%, corrected hours, room temperature shown | No: the 14 dark days have to be run and reported, for which the brief sets no limit, and the summer heat remains, 44 to 48 °C in a Phoenix July in that mode | A decision on what SYS-003 counts as Energy saver | Electrical, `gate1/dark-days` |
| VT-12 | Follow all tanks hour by hour through 14 days with two people and report the day the drinking tank is empty and the day the waste tank is full | For the days yes, whatever the day is; the quality limits follow | – | Digital twin |
| VT-13 | Draw the single drain lever and show that every branch runs empty, with the time (10 minutes is our own goal) | Nearly; time to freeze at each spot is known only for a bare pipe | Pipe routes | Water |
| VT-14 | Fire model of the kitchen fire with all six measures, both plans. Report it as the brief has it: **time available against time needed, each with its spread, for both ways out** | No: battery-bay and wall fires follow, and both ways must stay open. The bed fire is our own addition (SAF-10); it leaves no way out, and the test counts as failed while that stands. 180 seconds stays our own goal | The owner's computer | CAD work |
| VT-15 | Light at the pillow with every night lamp and indicator on, 1 lux allowed | No, desk and canopy follow | – | Layout |
| VT-16 | Rerun with the present rules and commit it. Show that a leaking tank stops the shore filling and sounds the alarm: all 547 leak cases were that one, and no valve can shut off the tank itself | No: SYS-009 stays unmet for the tank, and other cases remain | – | Controls, `gate1/controls` |
| VT-17 | Put the cut-off (110 L or 22 minutes) in the dosing model and run overdose and stuck pump, **for each dose and for a whole day** | No: the brief wants a hardware limit for both, and nothing planned limits the day. Empty and swapped bottle follow | – | Garden |
| VT-18 | Attack from the guest network against the real firewall rules | Yes on paper | – | Network |
| VT-19 | Give the 11 undrawn parts a place in the chosen plan and time them again | No: calibrating the dosing machine (about 4 hours) and cleaning the roof panels (about 20 minutes) need an exception in the rule | The final plan | Layout, with build plan |
| VT-20 | Ask the owner what the 20 minutes cover: going in, or full Home mode as the brief says. Until then put the six fixes, about 21 kg, in the parts and weight lists | No: 22 to 23 minutes are left for going in, about 27 if the monthly alarm test has to keep its full length (SAF-41). Home mode in 20 minutes is far out of reach | The owner; weight, requirements | Build plan |
| VT-21 | Settle the food target: 800 g, or what the power and weight allow | Yes, if the target moves; otherwise more power, light and care time | The owner, after the trailer | Garden prepares, the owner decides |
| VT-22 | Glare at the table and the work place, plants fully grown | No: the daylight share has to be run on the chosen house too | – | Layout |
| VT-25 | The same clean rebuild on a Windows computer with a graphics driver | No, SYS-018 needs an outsider and a release | A clean Windows computer | This work, `gate4/test-campaign` |

**First, because they wait for nothing:** VT-05, 16, 17, 18, 07, 08, 09, 12, 15 and 22. **Only the owner can move** VT-20 (what the 20 minutes cover), VT-21, the exceptions in VT-19 and the last part of VT-01.

## Where our limits differ from the brief's

Checked against brief 4, 6.3 and the BASIS lines in `requirements/`. Our goals may be changed by a recorded decision; the brief's limits only by the owner.

**Softer than the brief. The owner still has to agree to these, so the brief's limit counts:**

| Test | The brief asks | What we use |
| --- | --- | --- |
| VT-16 | Any leak above 0.5 L/min shut off within 60 seconds (SYS-009) | With a tap open: before 5 L are lost, which can take 10 minutes, because so small a leak looks the same as use |
| VT-20 | From parked to Home mode in 20 minutes (SYS-002) | The clock stops when people may go in |
| VT-19 | The 20 most frequent tasks in 10 minutes each | Exceptions proposed for calibrating the dosing machine and cleaning the roof panels |

**Open, and meant to be:** 11 to 12% on the hitch. The brief itself calls it an assumed starting point that the sway simulation has to confirm. That gives 18 to 21% for the gooseneck. The truck's own hitch and payload limits stay.

**Changed by the owner:** weight 12,500 lb (DEC-019); 88 km/h instead of 105 (DEC-030), for VT-05 and VT-06. Outside panels keep 105.

**Added by us, stricter or more exact. Missing one of these misses our own goal; the brief's limit is separate:**

| Test | The brief asks | We added |
| --- | --- | --- |
| VT-02 | Its load cases, 1.5 on yield, 2.0 on glue | The body held with all glue gone (SAF-37) |
| VT-05 | Swing dies out within three cycles; lane change, gust, passing truck, 10% of cargo misplaced | "Dies out" read as 5% left; 30% left at 105 km/h as a reserve; braking in a wet bend (SAF-04) |
| VT-07 | 2.0 on every fixing at 45 m/s parked and at towing speed; two latches on roof panels | 20 m/s of head wind; two fixings on everything over 2 kg |
| VT-08 | 40 to 60% in 95% of occupied hours, four climates, hours outside reported | Each of five cities, living and sleeping zone each by itself |
| VT-11 | 72 hours without sun; 14 dark days reported | Battery aged to 80%, always at least 20% charge, 16 to 28 °C, every month |
| VT-13 | Time to freeze known at -15 °C; draining works, in one action | 10 minutes; -37 °C |
| VT-14 | Both ways out usable long enough to escape, in kitchen, battery-bay and wall fires | 180 seconds and three times the escape time; bed, entrance and diesel fires; 1 m from the flame counts as lost |
| VT-16 | Safe after any one failure, and every function worked by hand with the computer off | Light, air and heat figures, 60 seconds by hand |
| VT-17 | A hardware limit for each dose and each day; crop water isolated | 110 L or 22 minutes |
| VT-20 | One person, nothing left unlatched, set-up and pack-down | Three runs on three days |
| VT-21 | 800 and 300 g a day, 15 crops, six groups, low, expected and high yields, the limit named | Which months count; a weekly count of crops |
| VT-23 | Eight headings; 26 °C on a clear 15 °C day; comfortable in any direction | 18 to 27 °C as comfortable; wind, date and start temperature |
| VT-25 | A stranger rebuilds a tagged release; every file opens, every check passes | One working day |

VT-12: the brief names no number of days to reach, and neither do we. VT-03: the ride of 0.20 g is an unproven input rather than a goal, and the towing model already goes past it. VT-04, 09, 10, 15, 18, 22 and 24 use the brief's own limits. Night noise (SYS-010, 30 dBA) has no virtual test in the brief's list; it is IT-21 in `interfaces/test-plan.md`.

## The limits of a pass here

A virtual pass is SIMULATED. A pass leaves all three questions open: whether the house is safe, whether it can be certified, whether it is road legal. The real tests are in [physical tests](physical-tests.md) and the judgments that only professionals can give are in [the review packets](../../safety/reviews/README.md). Which test proves which safety rule: [safety coverage](../../interfaces/safety-coverage.md).
