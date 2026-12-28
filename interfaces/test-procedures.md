# Test procedures, part 1: the tests that protect people

**2026-12-28: read this page with the newer decisions.** Diesel heater, separate dryer, mushroom box, wet-pad fan and water zones are out of the design (DEC-058, DEC-061, DEC-076); a step or row that tries one of them falls away. Limits for cold, wind and battery come from the requirements and [ICD-13](ICD-13-cold-night-alarm.md), whatever a row here says. No test on this page has been run on hardware.

**DRAFT,** 2026-12-24. Written steps for the first five tests of the [test plan](test-plan.md), all by simulation or calculation. Nothing here is tested on real parts, and **a pass never means "safe"**. Some steps ran today and are marked **RAN**; no test is finished. [Part 2](test-procedures-2.md) has refrigerant, empty heater and hot water.

**Limits:** the safety review on branch `gate3/safety-review` makes several of them stricter and is still to be merged. Rows marked **in review** come from there; test against them already.

| | Test | Can start now | Must wait | First answer |
| --- | --- | --- | --- | --- |
| **A** | Loss of cooling | First look with the old house body, on the workstation | Cool sleeping place: no design has one (M-31) | **Fails** without a cooling machine |
| **B** | Stale air at night | Mass balance of two zones, RAN | CONTAM: body, ducts, fan curves | Carbon dioxide holds with one fan. **10 L/s to the bed is unmet:** no design has the bed fan. With no fan, the hand vent alone falls short (M-30) |
| **C** | Smoke | Table of logic, RAN | Fire model: rooms and materials | **As drawn, 6 of 13 single faults go wrong** |
| **D** | Carbon monoxide | Mass balance and logic, RAN | CONTAM: pressure and draw-back | **An ordinary alarm misses slow leaks** (M-29) |
| **E** | Drinking water | Barrier tables, RAN | Real drops and pipe lengths; laboratory | Diagram passes; the drops' edges are still to be drawn. **No automatic flush: fails today** |

## Rules for every run

1. Work on your own branch from a clean `main`. Write down the commit (`git rev-parse HEAD`) and the tool versions first.
2. Do the hand sum before the model. If they differ by more than 25%, find out why before going on. (25% is the brief's figure for the climate check; using it here is PROPOSED.)
3. Run the planted fault. **If the test does not catch it, the test is wrong** and its pass counts for nothing.
4. Save to `reports/gate-3/evidence/<test>/`: the input files, the printed result, the tables, and a `run.md` with date, commit, tool versions, who ran it, pass or fail against each limit, and what was ASSUMED.
5. Say "passes with assumed inputs" while any input is ASSUMED. A separate reviewer repeats at least one number by hand.
6. A fail is reported the same day to the owner named, and gets a line in `mismatches.yaml`.

**Where:** plain Python runs anywhere. The climate model, CONTAM, Fire Dynamics Simulator, EnergyPlus and WNTR run on the project's workstation, where they are installed.

---

## A. Loss of cooling (IT-25, SAF-21, M-31)

**Question.** The climate units stop on the hottest July day. When do the alarms sound, and does one place stay bearable?

**Set up**

1. Weather files: `python reports/gate-0/budget_check.py` fills `_scratch/weather/` (needs the internet).
2. Scripts: `sim/moisture/unit_lost.py` on `main` gives monthly highs and lows only. `three_days.py` gives the times to 28, 30 and 32 °C. Until its branch is merged, fetch it with `git checkout origin/gate1/dark-days -- sim/moisture/three_days.py sim/moisture/garden_dry.py` and do not commit those copies.
3. **Known gap:** `house.py` still describes the old bumper-pull house, has one zone for all rooms, and no outside screens. Until the new body is in, results are only a first look.
4. Phoenix must reach 50 °C: raise that day's whole temperature curve until its highest hour is 50 °C, sun unchanged. No script does this yet.

**Hand sum first,** RAN: `python sim/interfaces/safety_first.py`. At 50 °C outside and 53 °C in the rooms, a closed bed place at 35 °C needs about **560 W** of cooling: two people 150, shell 111, thin wall to the hot room 135, fresh air 166. **No sun counted, so it is a lower bound.** Air passing the present curtain's 0.5 m² of gap would add about 2,500 W. CALCULATED from ASSUMED walls.

**Run**

1. `python sim/moisture/unit_lost.py`, then `python sim/moisture/three_days.py`.
2. Read cooling lost at 0, 6, 12 and 18 h, starting from 25 °C and from 28 °C, in Phoenix and Atlanta, from `three_days_leave.csv`.
3. The same with one more fault each time: one screen left open; fresh-air fans stopped; mode knob wrong; first alarm dead; a false alarm that switches the units off; a broken wire. **No script yet.**
4. Add the bed place as a zone of its own, with the chosen cooling, once climate names one.
5. Cross-check the worst day in EnergyPlus.

**Check run:** with the room unit working, the rooms must stay at 28 to 29 °C, up to 32 in the hard case. **Planted fault:** switch the bed place's own cooling off without saying so. The test must then fail the 35 °C limit.

| Pass limit | From |
| --- | --- |
| Sleeping place 35 °C or less for 24 h, without the climate units | SAF-21 |
| Other rooms at most 3 °C above outdoors, hour by hour | SAF-21; dropped in review |
| First alarm when cooling is lost in the hot season (in review: with 25 °C or more forecast), or any room passes 28 °C | SAF-21 |
| If the second means of cooling fails, the house says so before the next hot day | SAF-21, in review |
| The same, as siren **and** message | SAF-21 |
| **Children, older or ill people, pregnant women and pets leave at the first alarm** | SAF-21 |
| Sleeping place also at a wet-bulb temperature of 26 °C or less | SAF-21, in review |
| Second alarm at 30 °C, separate, louder, own sensor and battery. Everybody leaves then, or when cooling is not back in 30 minutes, whichever is first | SAF-21 |
| Outside screens on all glass, closed by one person by hand, without power, in 5 minutes. Later, on real parts | SAF-21 |
| All of it after any one other fault, a false alarm, a broken wire or a wrong mode knob included | SAF-21 |

**Save also:** hourly temperatures outdoors, in each zone and at the bed; a table of minutes to 28, 30, 32 and 35 °C; the time left between the second alarm and 35 °C.

**Known already** (SIMULATED by the climate thread, old body, branch still to be merged): in Phoenix the hard case passes 30 °C about 20 minutes after noon and 32 °C after about 40, starting from 28 °C. Over its worst three days the rooms reach 47 °C, or 57 °C in the hard case. **So leaving is the only protection today; there is no cool place, no outside screen and no second alarm in any design.** Until there is, SAF-21 says that nobody who cannot leave alone, pets included, stays in the house when the forecast is above 30 °C.

---

## B. Loss of fresh air at night (IT-13, SAF-14, M-03, M-30)

**Question.** Two people sleep for eight hours with everything shut. Is the air at the pillow good enough, and what happens when fans stop?

**Set up now:** `sim/interfaces/safety_first.py`. Inputs are at its top: house 34 m³ (old body), bed place 7.2 m³, leaks 0.2 house volumes an hour, and 0.007 L/s of carbon dioxide from two sleepers or 0.0104 from two people awake at rest. Two reports use these two different figures; use both.

**Set up later:** a CONTAM model with bed place, room, bath and garden; ducts, fan curves, curtain gap, real leaks; still air and 5 m/s of wind.

**Run**

1. `python sim/interfaces/safety_first.py --write` renews `safety_first.csv`, then `python -m pytest tests/test_safety_first.py`.
2. Both fans; one stopped; all stopped. Bed closed by the curtain (0.5 m² of gap) and by a door with a fixed gap (100 cm²).
3. All stopped, then the vent opened 10 minutes after the alarm at 2,000 ppm: hand vent alone, hand vent with a bed window open a little, and one bed window wide open.
4. Repeat with half the leaks, with 25 and 45 m³ of house, and with the bed only 0.5 K warmer than the room (change `IN` and `curtain()`; no command yet). The reviewer did: still below 2,500 ppm with one fan, worst about 2,440.
5. In CONTAM, the same cases, then below -30 °C with the exchanger defrosting, and with the one shared intake blocked if there is only one.

**Planted fault,** RAN: all 15 L/s blown into the room, none to the bed, behind the door. It must fail, and does: about 8,800 ppm.

| Pass limit | From |
| --- | --- |
| 1,500 ppm or less at the pillow over 8 h | SAF-14 |
| With any one fan stopped **1,800 ppm or less, and 7.5 L/s or more of outdoor air into the house** without anyone's help | SAF-14 |
| Fans stop only on smoke, battery gas or refrigerant (then only bed fan and doorway fan), and an alarm then wakes people | SAF-14, in review |
| Alarm at 2,000 ppm without software and house power, 75 dBA at the pillow; a stopped fan and "house power is off" also wake people | SAF-14 |
| 10 L/s or more of room air to the bed place at all times, by its own supply fan; 20 with a door | SAF-14 |
| Vent open by hand in 60 s; 7.5 L/s with power lost | SAF-14, SYS-006 |
| Air at the pillow 16 °C or more. Vent and intakes 3 m or more from heater exhaust and battery vent, clear of 0.5 m of snow; intakes can be shut by hand against smoke outdoors | SAF-14, in review |

**Results of today,** ppm at the pillow, asleep / awake at rest. CALCULATED, inputs ASSUMED:

| Case | Curtain | Door, 100 cm² of gap |
| --- | --- | --- |
| Both fans, 10 of 15 L/s to the bed | 890 / 1,120 | 1,100 / 1,430 |
| One fan stopped, two thirds of 7.5 L/s to the bed | 1,240 / 1,630 | 1,730 / 2,360 |
| One fan stopped, bed fan brings 10 L/s from outdoors | 1,030 / 1,330 | 1,110 / 1,450 |
| All stopped, after 8 h | 3,600 / 5,200 | 10,400 / 15,200 |
| All stopped: 2,000 ppm is passed after | 1.9 h / 0.9 h | 17 / 7 minutes |
| Then the hand vent alone, 2 K warmer inside, after 8 h | 2,500 / 3,500 | |
| Hand vent, and a bed window open equally little | 1,600 / 2,200 | |
| **One bed window wide open,** 0.78 x 0.68 m | **700 / 900** | |

**Changed on 2026-12-25:** fresh air now enters the rooms first, because outdoor air blown to the bed is too cold there. The rows above are the old way; the new way is in [ICD-03](ICD-03-climate-water-garden.md), section 4.

**Reading it.** Behind a door there is little time once every fan has stopped, so the curtain is better. In still air at 2 K **the hand vent alone swaps only 1.7 L/s,** and 5 with a bed window open equally little: both below the 7.5 of SYS-006. **One bed window wide open swaps about 23 L/s, right at the bed.** Without wind and without a difference in temperature nothing moves. In the row "one fan stopped, two thirds to the bed" the bed gets 5 L/s: the 10 L/s limit fails, and so does the 7.5 L/s in review. Behind a door 1,730 / 2,360 ppm also fails the 1,800 in review for people awake; behind the curtain it passes.

**For the emergency card, PROPOSED:** no smoke, but bad air: open **a bed window wide**. Never the lounge window above the heater's exhaust or the rear escape window while the backup heater runs: fumes could come in. If the carbon monoxide or smoke alarm sounds: leave.

**Save also:** carbon dioxide at pillow and room every minute, all flows, and the minute at which each alarm sounds.

---

## C. Smoke (IT-22 in part, SAF-10, M-28)

**Question.** Do the right things happen on smoke, also with one part broken? And do people have time to get out?

**The rule tested, PROVISIONAL until a fire engineer decides:** smoke wins. Both fresh-air fans go off and stay off until a person resets them; smoke and carbon monoxide alarms both sound; everybody leaves. Carbon monoxide **without** smoke gives full fans.

**Also decided by the project coordinator, provisional:** the bed's own supply fan stops too, because it could carry smoke to the bed. Room cooling may come back by itself after 30 quiet minutes, only if both smoke alarms are silent **and neither has failed**; the fresh-air fans still wait for a person. All of it is for a fire engineer to confirm.

**Set up now:** `safety_first.py`, function `house()`: smoke yes or no, carbon monoxide yes or no, and 14 states (nothing broken, or one of 13 parts). Two designs:

- **As drawn** in [ICD-07](ICD-07-controls.md) and the load list: smoke reaches the fans through the controls, one alarm of each kind is counted, all alarms hang on one battery.
- **Proposed:** two linked alarms of each kind, each with its own battery and its own wired contacts; two relays in a row that stop **all** fans, behind the back-up starter of fan 2; a fuel valve shut by the second carbon monoxide alarm.

**Not in the table:** time and memory. "Off until reset", also after a power cut, needs the control system's simulated house. Hood, shower, mushroom and doorway fans are not in it either: they must hang on the same stop.

**Set up later:** one Fire Dynamics Simulator model per fire: kitchen, battery box, power bay, bed, entrance. It needs the final rooms, wall materials, window sizes and alarm places. **The size of each fire comes from a fire engineer,** not from us. The escape time is measured in a full-size mock-up; until then ASSUMED.

**Run**

1. The table: same command as in B. Later, the same cases on the control system's simulated house, once that is merged; the table is then the expected answer.
2. There, too: smoke, silence, a power cut, power back. No fresh-air or bed fan may start before a person resets it. Cooling comes back after 30 quiet minutes, and **not** when one alarm is dead, silent by fault or has a flat battery, nor after a power cut that wiped the 30 minutes.
3. Each fire with fans off as ruled, then with fans left on, to see what the rule is worth.
4. Each fire with the nearest alarm dead, and with the nearest exit blocked. People in the bathroom and asleep in the raised place are included.

**Planted fault,** RAN: let carbon monoxide win over smoke. The table must complain that the fans feed a fire, and does.

| Pass limit | From |
| --- | --- |
| An alarm of 75 dBA or more at the pillow, one alarm inside the raised place and one just outside, linked | SAF-10 |
| One way out below 60 °C and 1,400 ppm of carbon monoxide, 3 m of sight, for three times the escape time and at least 3 minutes | SAF-10 |
| Every fan that moves air off after smoke, also with any one part failed, within 60 s (PROPOSED) | M-28 |
| No single dead alarm or battery leaves smoke without a sound | SYS-006 |

**Results of today:**

| One part broken, with real smoke | As drawn | Proposed |
| --- | --- | --- |
| Nothing broken | right | right |
| Smoke alarm dead | **no smoke alarm, fans keep blowing** | right |
| Shared alarm battery flat | **every alarm silent, fans keep blowing** | right |
| Controls dead | **fans keep blowing** | right |
| Smoke signal to the fans lost | **fans keep blowing** | right |
| A fan relay stuck on | **fan keeps blowing** | right |
| Back-up starter turns fan 2 on again | **fan starts in the fire** | right |
| House power lost | fans off by themselves, alarms sound | the same |

"Right" means right for these 13 faults, on paper, and only if the proposal is built as described.

**A false smoke alarm** (or that output stuck on) stops the fresh air without a fire, in both designs. In July the room unit's stop matters even more: the [failure analysis](../reports/gate-3/failure-analysis.md) ranks a false alarm in an empty house as its seventh worst point and the rule that cooling returns after 30 quiet minutes answers a false alarm that stops by itself. **Left over:** a stuck or dead alarm keeps the cooling off for good, which still fails SAF-21. At the least it must send a message at once. A carbon dioxide alarm at the bed would guard against forgotten fans; it is still to be designed.

**Save also:** the table; for fires, temperature, carbon monoxide and sight at 1.5 m along both ways out and at the pillow, every second, and pictures at 30, 60, 120 and 180 s.

---

## D. Carbon monoxide (IT-02, SAF-23, M-01, M-29)

**Question.** Can fumes of the diesel heater reach the pillow, does the alarm notice, and does the heater stop?

**Set up now:** `safety_first.py`: a steady leak into a well-mixed house of 34 m³, the same leak right at the bed, and the table of C.

**Set up later:** CONTAM with the heater's intake and exhaust, hood 95 L/s, shower fan 25 L/s, mushroom fan, fresh-air fans, and wind on each side. The drawing of the lock between heater and fans.

**Run**

1. Same command as in B. Read from the table which leak ends at 9 ppm and at 70 ppm.
2. The logic of the lock (M-01): heater running or in its 240 s run-on, against hood, shower fan and mushroom fan; each supply lost, wire broken and relay stuck, one at a time. **Needs the drawing.**
3. CONTAM: pressure in the house with every allowed set of fans, then exhaust drawn back in with wind from eight sides.
4. The heater keeps burning although told to stop: does the second way, a fuel valve outside its electronics, stop it?

**Planted faults:** a bridged hood lock must show the house pulled down by more than 5 Pa (later, in CONTAM). RAN: one carbon monoxide alarm dead in the design as drawn must show "heater burns on", and does.

| Pass limit | From |
| --- | --- |
| 9 ppm or less at the pillow over 8 h | SAF-23 |
| A low-level sensor stops the heater within 60 s of 35 ppm, and the listed alarm stops it too. The burner then stays locked until a person resets it at the heater | SAF-23, in review |
| Heater off within 60 s of the alarm. A second way outside its electronics: a fuel valve **closed by the carbon monoxide alarm**, and a fuel tap in reach | SAF-23 |
| Hood, shower and mushroom fan never together with the heater, locked by hardware; hood only with a window open | SAF-23, M-01 |
| House pulled down by 5 Pa or less with every allowed set of fans | SAF-23 |
| Later, on real parts: smoke and gas tests in wind **and snow**; nothing that burns above 90 °C, no surface in reach above 60 °C | SAF-23 |

**Results of today,** CALCULATED:

| Fresh air | Leak that ends at 9 ppm, spread through the house | The same, leak at the bed: curtain / door | Leak that ends at 70 ppm, spread | From 400 down to 9 ppm once the leak has stopped |
| --- | --- | --- | --- | --- |
| Both fans | 0.15 mL/s | 0.13 / 0.09 mL/s | 1.2 mL/s | 2.1 h |
| One fan | 0.08 mL/s | 0.08 / 0.05 mL/s | 0.66 mL/s | 3.8 h |
| Fans stopped | 0.02 mL/s | 0.016 / 0.005 mL/s | 0.13 mL/s | 19 h |

Real air is mixed less evenly than this, so smaller leaks can already break the limit at the pillow.

With carbon monoxide and **no** smoke, one part broken:

| Part broken | As drawn | Proposed |
| --- | --- | --- |
| Carbon monoxide alarm dead, or shared battery flat | **no alarm, heater burns on** | right |
| Signal to the heater lost, or its board ignores the stop | **heater burns on** | right |
| Signal to the fans lost | fans stay on low | right |
| Smoke output stuck on, or house power lost | alarm sounds, heater stops, **fans are off: leave** | the same |

**Reading it.** An ordinary listed alarm (UL 2034) may wait 60 to 240 minutes at 70 ppm and must stay silent at 30 ppm for 30 days (SOURCED, M-29). **A leak that ends anywhere between 9 and 70 ppm can go on all night without a sound.** The house needs a low-level meter beside the ordinary alarm. The 35 ppm sensor now in review closes most of this gap; **between 9 and 35 ppm nothing sounds or stops yet.** And full fans take hours to clear the house, so the fans never replace leaving.

**Save also:** leak, flows and level each minute; pressure for each set of fans; the lock's table.

---

## E. Drinking water (IT-12, IT-24, SAF-11, SAF-12, M-27)

**Question.** Can nutrients, waste, grey or caught water reach a tap? Does any drinking water stand still or lukewarm?

**Set up now:** `water/system.yaml` (diagram), `interfaces/barriers.yaml` (each open drop and what guards it), `sim/water/inputs.yaml` (pipe lengths of the old plan).

**Run**

1. `python water/check_system.py`. **RAN: pass,** 48 parts, 54 links, 16 open drops. It rewrites `water/diagram.png` and `.svg`.
2. `python interfaces/first_tests.py --write`, then read "IT-12" in [first tests](first-tests.md): every vessel with one and with two faults. RAN.
3. `python -m pytest tests/test_water.py tests/test_interfaces.py`.
4. Measure on the drawing, once there is one: height and bore of every open drop; whether each vessel is open at the top; the length of every dead stub, for [dead pipes](dead-pipes.md).
5. `python sim/water/water.py` for pressures (needs WNTR), then draw hard at one tap with the main shut: does any other point fall below outdoor pressure?
6. Hot tank through a week: part 2, H.

**Planted fault,** RAN: join each open drop with a pipe, one at a time. 14 of 16 are caught. The two others join water of the same kind, so the diagram check **cannot** see them: the fill hose to the tank, which protects the *supplier's* water, and the loop shower to its own pan. Check the first by eye.

| Pass limit | From |
| --- | --- |
| Open drop of 25 mm or more **and** twice the bore wherever drinking water meets another system | SAF-11 |
| Dye at ten times working strength in each other system, pressure lost: none at any tap after 24 h. No coliforms in 100 mL. Later, on real parts | SAF-11 |
| No open path to drinking water with any one fault. With two faults: listed, with an owner (PROPOSED) | test plan, SYS-006 |
| No dead pipe longer than 1 m | SAF-12 |
| **Automatic** flush after 3 days without use. **Fails today:** hand taps cannot flush themselves | SAF-12 |
| Hot water: the full test is [part 2, H](test-procedures-2.md). Stored at 60 °C or more, with a thermometer that warns; after any time below 55 °C none is drawn before it was back at 60, saving modes included | SAF-12 |
| Cold water 25 °C or less; after 24 h above that, an alarm that needs no server | SAF-12 |
| Loop shower water is not kept from one shower to the next. Later: less than 1 colony of Legionella per mL after 14 idle days | SAF-12 |

**Known already:** no single fault opens a path in the scheme. Four pairs do, but **only if** the garden feed tank or the flush cup is closed at the top, or its inlet ends below the rim. The water design does not say (M-27).

**Save also:** the printed check, both tables, a marked drawing with every drop measured. **Dye test and laboratory test belong to the built house** and cannot be replaced by any of this.

---

## M-13: watts and hours still missing, by owner

Needed for the battery, supply and power-loss tests (IT-16, 18, 19, 20). Of 54 loads in [loads.yaml](loads.yaml), 44 have a gap. Send the value, its source and the half it hangs on.

| Owner | Watts missing | Half missing | Hours, start or choice missing |
| --- | --- | --- | --- |
| **Climate** | Two fresh-air fans at 15 and 7.5 L/s, **bed supply fan**, hood, shower fan, doorway fan, garden fans, refrigerant sensor, garden damper, coil pumps if needed | All of these but the two air fans and the hood | Hours and start of both mini-splits; start of dehumidifier and backup heater; hours of the frost heaters |
| **Water** | Zone valves, top-up valves, sensors, feed pump P-501, feed lamp UV-501 | Lamps UV-101 and UV-501, zone and top-up valves, sensors, shower loop | Drinking pump start, 24 V type; heater 750 or 1,440 W; flush pump still to be chosen |
| **Garden and food** | Loop pumps, level unit and sensors, nutrient cooling, mushroom fan and mist | Level unit and sensors, nutrient cooling, mushroom box | Dosing machine average for 6 m² and its screen computer; which pumps run on the road |
| **Electrical** | Backup heater's battery charger, power bay fan, gas detector, bay smoke sensor, shore contactor, solar ground-fault and shutdown devices, escape lights, jacks (after the trailer choice) | All of these but the escape lights | Hours of kitchen sockets and room lights; which battery feeds the escape lights |
| **Controls** | Alarms and their charger; real list of boards, screens and radio | none | Answered to electrical on 2026-12-24; not yet in this list |

The loads that do have watts and hours add up to 26.8 kWh a day if each ran at full power. That is a ceiling for those loads, not a forecast.

## Next procedures

[Part 2](test-procedures-2.md): refrigerant leak, empty water heater, hot water in every mode.
