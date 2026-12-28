# Which test proves which safety rule

Made by `python interfaces/coverage.py --write` from [safety-coverage.yaml](safety-coverage.yaml); do not edit. 2026-12-24. Judged by hand from the [safety rules](../requirements/safety-and-legal.sdoc), the [hazard list](../safety/hazard-list.md), the [test plan](test-plan.md) and the [parts list](../bom/README.md).

**In short:** of 56 safety rules, **25 have no test of their limits:** 11 have none at all, and 14 are only read, in the walk through the handbook (IT-26), which proves no number. 19 of those 25 guard against harm that can kill several people. 15 have neither such a test nor any part. The plan checks the main limits of 16 rules and a piece of 15 more. **No rule has both a full test and all its parts.**

**No rule is proven.** Every test here is a model, a table or a reading. A real test, and often a professional's acceptance, comes later for all of them.

**Why so many holes:** the plan was written for the connections between systems. Trailer, body, fire and electrical safety were left out on purpose. Several of those rules have models in other threads; they are named below, but no page says which run counts as the proof and what makes it fail.

**Corrected on the way:** IT-06, IT-13 and IT-25 had softer or fewer limits than the rules (SAF-14, 21, 22, 34), because the rules were tightened later. The plan follows the rules now; nothing was run against the new limits.

**Counted here:** all rules SAF-01 to SAF-47 and the house rules on single failure, hand control, no internet, leaks and escape (SYS-006 to 009, 011). Not counted: the legal rules LEG, though LEG-01 and LEG-03 (ratings of truck, axles, tyres and lights) also protect people.

## What to do first

1. **Protections that can be dead unnoticed (SAF-41).** The [list](../safety/protections.md) is made. For more than half of it no part is chosen. Draw first what feeds the hard-wired relays and where they fall without power.
2. **Electric shock (SAF-09):** a table of single earth faults with the voltage a person can touch. No device that fits has been found.
3. **Battery (SAF-01, SAF-02):** read the fire test of the example pack. The [fault table](../reports/gate-3/charge-faults.md) for charging in frost is made: both drafts fail.
4. **Heat without cooling (SAF-21):** known to fail, 41 to 49 °C in the model. Find a second means or change the rule.
5. **Fire and ways out (SAF-10, SAF-40, SYS-011):** the [first sum](../reports/gate-3/fire-and-escape.md) is made: neither house gives enough time. [Light steps](../reports/gate-3/fire-options.md) would buy much of it.
6. **Wind when parked (SAF-17):** make the tipping sum the written test; without anchors it is likely to fail.
7. **Trailer rules (SAF-03, 04, 06, 07, 08, 27, 28, 30, 31, 32, 37, 38):** after the choice, name the runs that count. Chains have no sum at all, and by a first sum the brakes may lock a wheel before the house stops short enough.
8. **Scalding (SAF-18):** the [sum](../reports/gate-3/tap-temperature.md) is made: not met, and no change is shown to pass yet.

## Hazards that had no full rule

HZ-24 (stack of ground panels), HZ-30 (rear end not seen), HZ-56 (no water at the taps) and HZ-58 (sewage or sewer gas) were covered only in part. The rules now name them in full: SAF-08, SAF-07, SYS-006 and the new SAF-46. That closes the gap in the rules, not in the design or the tests.

**Checked** by one separate reviewer, 18 findings, acted on; corrections not reviewed again.

## Rules without a test, or tested in words only

Sorted by harm (5 can kill several people), then by our judgment of urgency.

| Rule | Harm | Test | Part | What is missing | First step | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| **SAF-41** Protections are tested | 5 | words only (IT-26) | **none** | The list exists now, but for more than half of it no part is chosen, so nothing can be tested; no trial with dead protections, no paper copy, no reminder. The monthly round would take more than an hour | Drawing of the supply and rest position of every hard-wired relay | Safety |
| **SAF-09** No electric shock | 5 | words only (IT-26) | incomplete | No earth-fault device, no 55 °C rating and no arc listing found; bonding, surge protection and wrong shore wiring are in no test | Table of single earth faults with the voltage a person can touch in each | Electrical power |
| **SAF-02** Battery protects itself | 5 | **none** | incomplete | **Fails on paper in both drafts:** one stuck part lets a frozen battery charge down to -5 °C unnoticed, nothing holds the first voltage peak, and a stuck warmer brings the box to 69 °C. No thermostat, relay, clamp or warmer is chosen | Electrical decides on a second frost loop; bench test of the inverter's stop input | Electrical power |
| **SAF-40** Two ways out of every sleeping area | 5 | words only (IT-26) | incomplete | **A fire in the bed:** no way is left by the 1 m rule; with slow bedding both might get out in time, still to be shown. Windows in frost and snow, a ladder at each window; whether the one found hooks to the sill is still unknown | Fire engineer: is half a metre from a small bed fire enough? | Safety |
| **SYS-011** Escape | 5 | **none** | incomplete | Second person on the ground after about 70 s, 60 allowed (guessed times). Force and 10 seconds to open; no window or door chosen | Time a real window | Safety |
| **SAF-17** Wind when parked | 5 | words only (IT-26) | **none** | **Unmet:** six straps hold a real gust of about 15 m/s at the worst (empty house, wet ground, one anchor gone; still to be reviewed), so nobody sleeps above a forecast of 8. Strength of anchors, straps and ground is in no test | Make the shell thread's tipping sum the written test | Structures |
| **SAF-44** Alarms are told apart | 5 | words only (IT-26) | **none** | IT-22 loses and bends signals; it does not look at sounds or their meaning. No list of sounds; no sounder chosen; understanding from sleep needs a trial | Write the list: at most four sounds, words and first action | Software and controls |
| **SAF-45** Going back in | 5 | words only (IT-26) | **none** | Trial with people who have never seen the house. Meters, values and waiting times are still to be chosen | One line for each alarm: who decides, with which meter, at what value | Safety |
| **SAF-04** Brakes | 5 | **none** | **none** | Stopping distance from 32 km/h and breakaway for 15 minutes. By a sum still to be reviewed, a wheel locks at 0.27 g on a dry road and 0.17 on a wet one in a bend with uneven load, while the 12.2 m stop needs about 0.33. Brakes and anti-lock are still to be chosen | Stopping distance, then anti-lock brakes in the sway model | Chassis and towing |
| **SAF-38** Hitch load measured before every trip | 5 | words only (IT-26) | **none** | Loading sums and the way of measuring the hitch load are in no test; no scale or load cell chosen | Table of loads by place for the chosen trailer | Chassis and towing |
| **SAF-06** Everything is rated for the load | 5 | **none** | incomplete | Axle hangers, neck corner, bolts, brakes; no written test | List the load cases that count as the test, after the trailer choice | Chassis and towing |
| **SAF-03** Stable on the road | 5 | words only (IT-26) | **none** | No written test in the plan; no label, cab warning or road test | Name the model runs that count as the test, once the trailer is chosen | Chassis and towing |
| **SAF-37** House stays on its frame | 5 | words only (IT-26) | **none** | House held without glue; mark and yearly look | Make the run without glue the written test | Chassis and towing |
| **SAF-43** Somewhere to go | 5 | words only (IT-26) | needs none | A trial with vehicle or shelter. Water a person: 3 or 4 L a day is still to be settled | One figure for reserve water | Safety |
| **SAF-47** Network and updates | 5 | **none** | incomplete | Port scan, false requests and update tests ran in simulation (VT-18) with the proposed gateway, not with the controls draft. Radios and PINs of bought machines are not looked at | Repeat the scan on the real router, server and one controller | Software and controls |
| **SAF-48** Dirty tanks are proven empty | 5 | **none** | **none** | No strips, no parts of the tank drawn, no tilt reading at draining. The controls know one level for each tank | Draw the tanks with their parts, then add a test with 10 L in each part | Water |
| **SAF-49** Fire outside wakes sleepers | 5 | **none** | **none** | No heat sensor, siren or lit window is drawn; the bed door and the battery only listen to alarms indoors | Add the sensors to ICD-07 with their own wire to the siren and the door magnet, then a test with one sensor pulled off | Safety |
| **SAF-50** READY stays dark in danger | 5 | **none** | **none** | The departure list knows no wind, strap, step, fire board or cell temperature; no contact for straps and steps is drawn | Add the lines to the departure list in the control program, then plant each fault alone and in pairs | Controls |
| **SAF-51** A blow from below stays out of the battery | 5 | **none** | incomplete | Guard and frame are drawn and simulated by themselves. PT-71 lifts the real guard and frame with a jack, a dummy in place of the battery; a hit at speed, points under 30 mm and a push from the side are in no run; nothing tells the driver of a blow | Press test PT-54 on real pieces of the sheet, then PT-71 | Structures |
| **SAF-18** No scalding | 4 | **none** | incomplete | **Unmet on paper:** a 49 °C setting can give 51, a stuck mixer or thermostat gives 60 to 88 °C, and after a leak alarm hot water runs on for 15 s. No change is shown to pass yet; no shower valve for this low pressure found | Bench test: one tank, one pump, two mixers, shut the cold, fast thermometer | Water |
| **SAF-36** No falls from the raised bed | 4 | **none** | **none** | **Already fails on the drawing:** treads 240 mm, the rule asks 250. Load on the guard, handrail and light without power are in no test | Treads of 250 mm or more on the chosen plan | Industrial design |
| **SAF-33** Loop shower is clean | 4 | words only (IT-26) | **none** | Loop shower germs. Locked off by the rule, but no hardware lock is drawn | Draw the lock, or leave the loop out | Water |
| **SAF-26** Work on the roof | 4 | words only (IT-26) | **none** | No list of roof tasks, no anchor point | List the roof tasks and strike out those that can be done from a ladder | Service |
| **SAF-20** No mold or spores | 3 | words only (IT-26) | **none** | Suction of the mushroom chamber, spores, wet frames | Add the chamber and its fan to IT-13 | Climate |
| **SAF-19** Food is safe to eat | 3 | words only (IT-26) | needs none | Hygiene plan and sprout batches | Write the hygiene plan | Food science |

## Rules with a test, but with a hole or a missing part

| Rule | Harm | Test | Part | What is missing | First step | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| **SAF-01** Battery fire stays in its box | 5 | a piece (IT-26, IT-55) | incomplete | **By hand sum the gas of one pack fails** on a way out, behind a skirt and indoors, with the fans off too in light or no wind. Only the tester's summary of the pack's fire test is public. Barrier compared on paper (reports/gate-3/fire-barrier.md), no closed box gets its blast out (reports/gate-3/blast-vent.md), no place in open air shown either (reports/gate-3/open-unit.md); no gas detector chosen; no model of gas or flame | Choose a place and a unit whose whole fire test is published, then a fire engineer's look at both | Electrical power |
| **SAF-32** Stays attached if the coupler fails | 5 | **main limits** (IT-26, IT-46) | **none** | **Fails by hand sum unless the chains are short or give way softly:** with 100 mm of slack the jerk is 43 to 206 kN, both chains break at 111. Their fixings are in no test. No chain chosen | Chains with 80 mm of slack or less, or a soft link | Chassis and towing |
| **SAF-08** Nothing comes loose | 5 | a piece (IT-51) | **none** | **Still to be shown:** by hand sum four heavy things hold only with good inserts, and 14 tall or wall-hung ones tip when held only at the floor. No fixing, no latch drawn; things under the floor and latches are in no test | Draw two fixings for the dosing machine, kitchen, power bay and plant racks, bolted to the frame | Structures |
| **SAF-31** Tyre, hub and wheel failure | 5 | a piece (IT-26, IT-52) | **none** | **Fails by hand sum in a curve or in 12 m/s side wind;** stays in its lane on a straight road in calm air. Truck, warning, hub heat and wheel nuts are in no test; no sensor chosen | One burst-tyre run in the 3D towing model; choose a sensor set | Chassis and towing |
| **SAF-27** Does not roll away | 5 | a piece (IT-26, IT-45) | **none** | **Fails by hand sum on wet grass and ice;** holds on a dry and a wet road only while the wheels keep their weight. Pull test of the coupler is in no test | Flat chocks with spikes for both axles, or a brake that locks; legs snug, not lifting | Chassis and towing |
| **SAF-30** Does not roll over | 5 | **main limits** (IT-26, IT-47) | **none** | **Fails by hand sum:** 0.5 g steady is at the limit, and a 20 m/s gust uses 0.5 to 1.7 times the resistance of the full house, more when it is light | Gust of 20 m/s in the 3D model; the handbook's wind steps are provisional | Chassis and towing |
| **SAF-42** No fuel aboard | 5 | **main limits** (IT-26, IT-42) | incomplete | IT-42 is written, still to be run: no agreed place. By a first sum a burning tray is still too hot on a way out at the rule's 1 m; the least would be 1.2 to 2.3 m in still air. Now proposed: 3 m, never upwind | Draw a stand and tray for two cans 3 m or more from every way out, then ask the fire engineer | Climate |
| **SAF-28** Gooseneck: room to turn and a way out | 5 | a piece (IT-26, IT-50) | **none** | **Fails:** at 6 degrees up or down the raised part meets the truck's bed; 75 mm stay free only to 1.5 degrees up or down and rolled together. Second latch and way out are not in this test | Raise the front or limit the tilt, then a motion check in CAD | Chassis and towing |
| **SAF-07** Rear end seen and safe to hit | 5 | **main limits** (IT-41) | **none** | IT-41 is written, still to be run: bar, posts and tape are still to be drawn. By a first sum the bar alone takes 23 of the 35 kg, and the frame must carry 175 kN at each post plus the bending from it | Draw the bar with the rear end of the frame | Chassis and towing |
| **SAF-21** Heat with nobody there | 5 | **main limits** (IT-25, IT-26) | **none** | **Known to fail: 41 to 49 °C in the model, and no second means of cooling is found.** Screens and second alarm still to be chosen; closing all screens in 5 minutes needs a trial | Choose the second means, or change the rule | Building physics |
| **SAF-10** Time to get out of a fire | 5 | a piece (IT-22, IT-26) | incomplete | **Fails by the first sum in both houses:** 30 to 55 s left after the alarm for most fires, 45 to 65 needed, 180 or more asked. No measured escape time, no 75 dBA at the pillow | Ladder at each bed window, linked alarms, slow bedding, hob cut-off: under 9 kg. Then the bed door that shuts itself, in a real fire model (reports/gate-3/fire-options.md) | Safety |
| **SAF-14** Air to breathe at night | 5 | **main limits** (IT-13, IT-16, IT-22, IT-26, IT-56) | incomplete | **Fails by sum when the bed duct is blocked** and the other fan stays low, or behind a door; a blocked fan still runs, so it needs an air flow switch. Bed fan, hand vent and the sounder for 'house power is off' still to be chosen; the monitor found does not state its loudness. Fresh air while the exchanger defrosts is a step of procedure B, not run yet | Choose a carbon dioxide alarm with 75 dBA at the pillow and its own battery | Climate |
| **SAF-23** No burner in the house, no exhaust from outside | 5 | **main limits** (IT-02, IT-26) | incomplete | Hot surfaces, 90 °C at anything that burns, 5 Pa with every set of fans: in no test. No lock for hood and shower fan and no low-level sensor with a relay chosen; the control draft still runs the fans at full on this alarm | Stop all fans on carbon monoxide in the control program | Climate |
| **SAF-34** Water heater cannot burst or burn dry | 5 | a piece (IT-06, IT-26, IT-54) | incomplete | **Still to be shown:** on paper an empty heater is covered with any one guard dead; a half-full one is still to be shown. Stuck thermostat stops at 80 °C, passes. 3.1 bar, but above 3.5 with a warm or uncharged vessel. Temperature valve not chosen | Where the element sits, so that a half-full heater is seen; vessel away from the heat | Water |
| **SYS-006** Single failure | 5 | **main limits** (IT-16, IT-23, IT-25, IT-26) | incomplete | 77 of 144 single failures still hurt somebody or stop something needed. Escape lights still to be chosen; light in lux is in no run. Trailer and shell are not among the 144 | Finish the load list | Safety |
| **SAF-22** Cold with the power lost | 5 | **main limits** (IT-25, IT-26) | incomplete | **Unmet:** no diesel heater any more (DEC-058), so no heat with all power lost. Draining in 10 minutes and ice need tests. No alarm that wakes people is chosen | The owner's yes or no to the weaker promise in DEC-058 | Climate |
| **SAF-05** Departure check | 5 | a piece (IT-22, IT-26) | **none** | Twenty planted errors and the scale's 2% are in no test; no load cell, latch or anchor sensor chosen | Planted-error table for the departure check | Chassis and towing |
| **SYS-007** Manual control | 5 | **main limits** (IT-16, IT-23) | incomplete | No switches for water heater and warmers, no hand control of the small fans | Choose the missing hand controls | Software and controls |
| **SAF-39** No chemicals at the power bay | 5 | a piece (IT-01) | needs none | IT-01 looks only at the dosing machine, its spills, the bay and the battery box. Cleaning products, fuel, the heater exhaust, labels and a written acceptance are in no test; places are still to be drawn | Widen IT-01 to every chemical and fuel, then run it on the chosen plan | Electrical power |
| **SAF-35** Cracked tank | 5 | a piece (IT-17, IT-53) | **none** | **Still to be shown:** on paper the new tray, as high as the tank, holds a cracked tank, also with its drain blocked. Where the drain comes out is still to be drawn; a pipe that bursts outside the tray is not caught | Draw the drain's end, away from any battery; then a trial with water | Water |
| **SAF-16** Stands safely when parked | 4 | a piece (IT-26, IT-48) | **none** | **Front legs fail by hand sum:** 1.5 times the load with one leg 20 mm low, 2.0 asked. It never tips, also with one leg gone. Frame when parked, tilt alarm and lock on the way up are in no test | Front legs of 52 kN or more | Structures |
| **SAF-29** Snow and people on the roof | 4 | a piece (IT-26, IT-49) | **none** | Snow and one person hold away from the skylight; beside it the sag is 1/116 to 1/177 of the span, 1/180 asked. Hail is in no sum | Plate model with the opening, then an edge beam round the skylight | Structures |
| **SYS-008** No internet | 4 | a piece (IT-23) | needs none | The run waits for the control design. Clock within 1 minute and 'never asks for a login' are not in IT-23 | Run IT-23 | Software and controls |
| **SAF-25** Refrigerant leak | 4 | **main limits** (IT-03, IT-26) | incomplete | **Unmet:** after a leak in 1 minute 34 to 54% on the room floor and about 71% on average, 100% in the middle, on the worktop under the garden's unit, as a share of the burnable limit (climate, 2026-12-25), 25% allowed. The sensor found covers R-32 and R-454B (maker's sheet) | Work the sum again with the chosen gas and the ducted unit outside the garden | Climate |
| **SAF-15** Acid stays put | 4 | a piece (IT-01, IT-04, IT-26) | incomplete | Hardware limit for each dose and day, lock, vent and the road shake are in no test, and no limiter exists | Ask the dosing machine's own project papers for a hardware limit | Garden and dosing |
| **SAF-12** No Legionella | 4 | **main limits** (IT-05, IT-24, IT-26) | incomplete | Laboratory and 14-day trial are later. Automatic flush, thermometer and hot valve not chosen | Choose how unused pipes flush without a person | Water |
| **SAF-11** Drinking water stays clean | 4 | **main limits** (IT-12, IT-26) | incomplete | Dye and laboratory tests are later. Fittings with their sizes not chosen | Overflow sizes, then the pairs of faults | Water |
| **SYS-009** Leaks | 4 | **main limits** (IT-17) | incomplete | A leak at the tank or before the main valve. The spring valve takes up to 25 s, accepted for now, where 8 were counted; the 1.6 L in the pressure tank can feed a leak for about 190 s | Leak times again with the chosen valves | Water |
| **SAF-24** No ultraviolet light on people | 3 | **main limits** (IT-43) | **none** | IT-43 is written, still to be run. The rule's limit is for 254 nm; the lamps named so far use LEDs, where the limit is about half, 0.1 microwatt/cm² | Ask in the parts search for a lamp with its own cover switch, and for its wavelength | Water |
| **SAF-13** Caught water is not drinking water | 3 | a piece (IT-11) | incomplete | Age of the water only; lead, copper and germs need a laboratory | Choose filter and lamp | Water |
| **SAF-46** Sewage stays out of the rooms | 3 | **main limits** (IT-44) | **none** | IT-44 is written, still to be run. **Fails as specified:** a stop at 90% leaves 12 L in the 120 L tank, the acid rinse needs 25. The controls still stop at 95% | Give the rinse its own container. A lower stop would come before the warning at 80%. Then draw vent and stop | Water |

## Every safety rule and its test

| Rule | Hazards | Tests of the plan | How much | Other work in the repository | Part |
| --- | --- | --- | --- | --- | --- |
| SAF-01 | HZ-01, HZ-23, HZ-72, HZ-73 | IT-26, IT-55 | a piece | Electrical report: the packs' UL 9540 listing is with another inverter | incomplete |
| SAF-02 | HZ-01, HZ-51, HZ-52, HZ-57 | none | **none** | Fault table, reports/gate-3/charge-faults.md: every single fault and every pair behind a hidden one | incomplete |
| SAF-03 | HZ-02 | IT-26 | words only | Sway models of the trailer thread, reports/gate-1/gooseneck-sway.md, and branch gate2/sway-105 | **none** |
| SAF-04 | HZ-02, HZ-37, HZ-69 | none | **none** | Wheel-lock sum of the trailer thread, sim/gooseneck/brakes.txt on branch gate1/neck-frame; locked wheels swing the house out 17 to 37 degrees | **none** |
| SAF-05 | HZ-15, HZ-25, HZ-29, HZ-64 | IT-22, IT-26 | a piece | READY logic in the control thread's simulated house, not merged | **none** |
| SAF-06 | HZ-02, HZ-29 | none | **none** | Frame models, reports/gate-1/gooseneck.md and chassis.md | incomplete |
| SAF-07 | HZ-30 | IT-41 | **main limits** | First sum, sim/safety/first_limits.txt | **none** |
| SAF-08 | HZ-03, HZ-24 | IT-51 | a piece | Loose CAD parts exist, reports/gate-2/equipment-cad.md | **none** |
| SAF-09 | HZ-04, HZ-20, HZ-38, HZ-47, HZ-50, HZ-59, HZ-71 | IT-26 | words only | Fault sums of the electrical thread, DEC-024, in review | incomplete |
| SAF-10 | HZ-05, HZ-23 | IT-22, IT-26 | a piece | Fire sum, reports/gate-3/fire-and-escape.md | incomplete |
| SAF-11 | HZ-06 | IT-12, IT-26 | **main limits** | none found | incomplete |
| SAF-12 | HZ-07 | IT-05, IT-24, IT-26 | **main limits** | none found | incomplete |
| SAF-13 | HZ-21 | IT-11 | a piece | none found | incomplete |
| SAF-14 | HZ-08, HZ-53, HZ-62, HZ-66, HZ-74 | IT-13, IT-16, IT-22, IT-26, IT-56 | **main limits** | Procedure B in test-procedures.md holds the newer limits | incomplete |
| SAF-15 | HZ-09 | IT-01, IT-04, IT-26 | a piece | none found | incomplete |
| SAF-16 | HZ-10 | IT-26, IT-48 | a piece | Does not tip forward with 400 kg over the pin (hand sum); branch gate1/neck-frame: one leg 20 mm low puts 26 kN on the worst leg; reports/gate-4/which-tests-can-run.md | **none** |
| SAF-17 | HZ-16, HZ-31 | IT-26 | words only | Tipping sums, branch gate2/deck-shell; new anchor rules in review | **none** |
| SAF-18 | HZ-11, HZ-40 | none | **none** | Tap temperature study, reports/gate-3/tap-temperature.md | incomplete |
| SAF-19 | HZ-12 | IT-26 | words only | Grow trial plan, tests/grow-trial/plan.md | needs none |
| SAF-20 | HZ-13 | IT-26 | words only | Moisture model covers room humidity | **none** |
| SAF-21 | HZ-14, HZ-53, HZ-54, HZ-60, HZ-61 | IT-25, IT-26 | **main limits** | House model; procedure A in test-procedures.md holds the newer limits | **none** |
| SAF-22 | HZ-22, HZ-26, HZ-44, HZ-54, HZ-60 | IT-25, IT-26 | **main limits** | reports/gate-2/without-diesel-heater.md, branch gate2/cold-nights | incomplete |
| SAF-23 | HZ-27, HZ-28, HZ-62, HZ-66 | IT-02, IT-26 | **main limits** | none found | incomplete |
| SAF-24 | HZ-17 | IT-43 | **main limits** | First sum, sim/safety/first_limits.txt | **none** |
| SAF-25 | HZ-18 | IT-03, IT-26 | **main limits** | none found | incomplete |
| SAF-26 | HZ-19 | IT-26 | words only | none found | **none** |
| SAF-27 | HZ-32 | IT-26, IT-45 | a piece | reports/gate-4/which-tests-can-run.md | **none** |
| SAF-28 | HZ-33 | IT-26, IT-50 | a piece | Tilt sums, reports/gate-1/legal-three-trailers.md and gooseneck.md; reports/gate-4/which-tests-can-run.md | **none** |
| SAF-29 | HZ-34 | IT-26, IT-49 | a piece | Snow in the panel model of the shell thread; reports/gate-4/which-tests-can-run.md | **none** |
| SAF-30 | HZ-35 | IT-26, IT-47 | **main limits** | Tipping sums of the trailer thread; branch gate2/sway-105 has a wheel lifting at 0.63 g on springs; reports/gate-4/which-tests-can-run.md | **none** |
| SAF-31 | HZ-36 | IT-26, IT-52 | a piece | none found | **none** |
| SAF-32 | HZ-37 | IT-26, IT-46 | **main limits** | Chains are a weight line; reports/gate-4/which-tests-can-run.md | **none** |
| SAF-33 | HZ-39 | IT-26 | words only | none found | **none** |
| SAF-34 | HZ-41, HZ-42 | IT-06, IT-26, IT-54 | a piece | test-procedures-2.md, G | incomplete |
| SAF-35 | HZ-43, HZ-23 | IT-17, IT-53 | a piece | First flow sums in sim/road-and-leaks | **none** |
| SAF-36 | HZ-45 | none | **none** | Drawn in reports/gate-2/interior.md; the guard stands 730 mm above the mattress, enough | **none** |
| SAF-37 | HZ-46 | IT-26 | words only | Joint models of the shell thread, reports/gate-1/shell-joints.md | **none** |
| SAF-38 | HZ-25, HZ-48 | IT-26 | words only | Hitch sums of trailer and weight threads | **none** |
| SAF-39 | HZ-49 | IT-01 | a piece | none found | needs none |
| SAF-40 | HZ-05, HZ-33, HZ-66, HZ-75 | IT-26 | words only | reports/gate-3/fire-and-escape.md and fire-options.md | incomplete |
| SAF-41 | HZ-55, HZ-58, HZ-72 | IT-26 | words only | safety/protections.md; safety/missing-parts.md | **none** |
| SAF-42 | HZ-63 | IT-26, IT-42 | **main limits** | First sum, sim/safety/first_limits.txt | incomplete |
| SAF-43 | HZ-26, HZ-65 | IT-26 | words only | none found | needs none |
| SAF-44 | HZ-67 | IT-26 | words only | At least eight kinds of alarm are asked for | **none** |
| SAF-45 | HZ-68 | IT-26 | words only | Owner's handbook, cards 1, 2, 6 and 9 | **none** |
| SAF-46 | HZ-58 | IT-44 | **main limits** | First sum, sim/safety/first_limits.txt | **none** |
| SAF-47 | HZ-70 | none | **none** | reports/gate-3/network-security.md on its own branch | incomplete |
| SAF-48 | HZ-29 | none | **none** | none found | **none** |
| SAF-49 | HZ-73 | none | **none** | none found | **none** |
| SAF-50 | HZ-01, HZ-31, HZ-35, HZ-64 | none | **none** | none found | **none** |
| SAF-51 | HZ-76 | none | **none** | reports/gate-3/battery-guard.md, runs in sim/floor-pack-road/rerun | incomplete |
| SYS-006 | HZ-26, HZ-27, HZ-56, HZ-60, HZ-61 | IT-16, IT-23, IT-25, IT-26 | **main limits** | safety/fmea.csv | incomplete |
| SYS-007 | whole house | IT-16, IT-23 | **main limits** | First list in reports/gate-3/failure-analysis.md | incomplete |
| SYS-008 | whole house | IT-23 | a piece | Control thread's simulated house, not merged | needs none |
| SYS-009 | whole house | IT-17 | **main limits** | Leak runs of the control thread, not merged | incomplete |
| SYS-011 | whole house | none | **none** | Fire sum, reports/gate-3/fire-and-escape.md; interior/check.py tests opening and sill height | incomplete |

## Every test and the safety rules it touches

| Test | Safety rules |
| --- | --- |
| IT-01 | SAF-15, SAF-39 |
| IT-02 | SAF-23 |
| IT-03 | SAF-25 |
| IT-04 | SAF-15 |
| IT-05 | SAF-12 |
| IT-06 | SAF-34 |
| IT-07 | none: it proves that two systems fit together |
| IT-08 | none: it proves that two systems fit together |
| IT-09 | none: it proves that two systems fit together |
| IT-10 | none: it proves that two systems fit together |
| IT-11 | SAF-13 |
| IT-12 | SAF-11 |
| IT-13 | SAF-14 |
| IT-14 | none: it proves that two systems fit together |
| IT-15 | none: it proves that two systems fit together |
| IT-16 | SAF-14, SYS-006, SYS-007 |
| IT-17 | SAF-35, SYS-009 |
| IT-18 | none: it proves that two systems fit together |
| IT-19 | none: it proves that two systems fit together |
| IT-20 | none: it proves that two systems fit together |
| IT-21 | none: it proves that two systems fit together |
| IT-22 | SAF-05, SAF-10, SAF-14 |
| IT-23 | SYS-006, SYS-007, SYS-008 |
| IT-24 | SAF-12 |
| IT-25 | SAF-21, SAF-22, SYS-006 |
| IT-26 | SAF-01, SAF-03, SAF-05, SAF-09, SAF-10, SAF-11, SAF-12, SAF-14, SAF-15, SAF-16, SAF-17, SAF-19, SAF-20, SAF-21, SAF-22, SAF-23, SAF-25, SAF-26, SAF-27, SAF-28, SAF-29, SAF-30, SAF-31, SAF-32, SAF-33, SAF-34, SAF-37, SAF-38, SAF-40, SAF-41, SAF-42, SAF-43, SAF-44, SAF-45, SYS-006 |
| IT-41 | SAF-07 |
| IT-42 | SAF-42 |
| IT-43 | SAF-24 |
| IT-44 | SAF-46 |
| IT-45 | SAF-27 |
| IT-46 | SAF-32 |
| IT-47 | SAF-30 |
| IT-48 | SAF-16 |
| IT-49 | SAF-29 |
| IT-50 | SAF-28 |
| IT-51 | SAF-08 |
| IT-52 | SAF-31 |
| IT-53 | SAF-35 |
| IT-54 | SAF-34 |
| IT-55 | SAF-01 |
| IT-56 | SAF-14 |
