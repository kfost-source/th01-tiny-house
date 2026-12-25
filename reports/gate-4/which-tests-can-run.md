# Which virtual tests can run today, and what twelve of them say

2026-12-25. **Twelve tests about people's safety were run for the first time. None passes its whole limit.** Pass limits and inputs were saved before the first run. They are hand sums from today's sizes, many ASSUMED; nothing was measured and everything is still to be bought.

## The six runs (IT-45 to IT-50)

| Test | Result | What the sum says | What would help |
| --- | --- | --- | --- |
| **IT-45** Rolling away on a 10% slope (SAF-27) | **Fails** on wet grass and ice, passes on a dry and a wet road **if the wheels keep their weight** | Chocks at both axles hold 3 times the pull on a wet road, at one axle 1.5 times, just enough. With all legs screwed down hard only 5% of the weight stays on the wheels, and the chocks hold a quarter of the pull. On wet grass a wet chock with a face of 40 degrees is pushed along; 33 degrees at most. On ice no plain chock holds | Long flat chocks with spikes at both axles, or a brake that locks. Legs snug, not lifting. No parking on ice on a slope |
| **IT-46** Safety chains, coupler open (SAF-32) | **Fails unless the chains are short or give way softly;** the room to the cab passes | The jerk decides. With 100 mm of slack and dead house brakes it is 79 to 206 kN; both chains break at 111. With house brakes at 0.5 g it is 43 to 122. The house runs at most about 420 mm; 827 mm or more are free to the cab on the road | Slack of 80 mm or less at the middle stiffness, 24 at the stiffest; or a link that gives way softly |
| **IT-47** Rolling over (SAF-30), second run | **Fails** for the rule's gust of 20 m/s at full speed | 0.5 g steady: 0.51 to 0.55 g by this sum with the balance point at 1.57 m, but 0.47 to 0.50 at 1.70. The sway study's newest 3D model gives 0.48 to 0.50 for the real house and 0.43 in the bad case; this sum still uses a share taken from its older 0.57 and has to be run again; in a swerve a wheel has only 3% of its load left at 0.49. A 20 m/s gust at 88 km/h uses 0.5 to 1.7 times the resistance of the full house, 0.6 to 2.1 of the light one. **The handbook's wind steps** (8 m/s at 88 km/h, 10 at 88, 12 at 72, 14 at 48), straight road: 0.43 to 0.60 in the middle case. In the severe case 0.78 for the first step, but **1.01 to 1.09 for the other three: a wheel can lift.** Bends and swerves are not in this sum | The gust in the 3D model. Until then stricter steps: see the sum below the table |
| **IT-48** Legs (SAF-16) | Never tips: **passes.** Front legs: **fail.** Rear: pass with the legs already in the weight list | With one front leg 20 mm low, front legs of 40 kN carry 1.5 times their load (load from the trailer study); on level feet 1.9; 2.0 is asked. Rear jacks as drawn 1.6, the 40 kN legs now planned 2.8. With any one leg gone the balance point stays 290 mm or more inside the feet | Front legs of 52 kN or more |
| **IT-49** Roof (SAF-29) | **Passes** away from the skylight; **fails** beside it, size uncertain | One person or snow in the middle: more than ten times what is needed in glue, foam and skin. Snow beside the skylight: strong enough, but the sag is 1/116 to 1/177 of the span, by how much roof helps; 1/180 asked. Hail is still to be shown by any sum | A plate model with the opening in it, then an edge beam; PT-16 for hail |
| **IT-50** Room to turn (SAF-28) | **Fails** | Level: 150 mm or more at every angle. At 6 degrees up or down the raised part meets the truck's bed. 75 mm stay free only up to 2.5 degrees up or down, 3.5 rolled, 1.5 both together. For the body of 2,420 mm; the 117 mm to the cab in SAF-28 belong to one of about 2,500 | Higher raised part, lower truck bed, or a tilt warning with a rule for ramps and ditches |

**Wind steps that hold in the severe case too,** by this sum, straight road, nothing kept back: gusts up to 9.5 m/s (21 mph) at 88 km/h, 11 (24 mph) at 72, 13 (29 mph) at 48. With a tenth kept back: 9, 10 and 12 m/s (20, 22 and 26 mph). CALCULATED from ASSUMED wind figures; a proposal for the sway study, it is still to be decided.

**Parts of these rules that no sum here touches:** strength of the frame when parked, tilt alarm, lock on the way up, slipping off a leg (SAF-16); 24 hours, pull test of the coupler (SAF-27); way out, second latch, label (SAF-28); hail (SAF-29); the placard and the departure check (SAF-30); fixings of the chains, the cable of the breakaway brake (SAF-32).

**Also left out:** real tyre and spring data, wind round the truck, sinking ground, everything on the truck above its bed sides. The wind figures are the weakest.

**Checked** by a separate reviewer, who recomputed all six: 12 findings, acted on. The largest was ours: the house does **not** reach the cab when the coupler opens, and the jerk is smaller, because the truck is dragged along. No pass limit was changed after the first run; inputs that were added or corrected are marked in `checks.yaml`. The corrections were tested, second review still due.

## Four more runs (IT-51 to IT-54)

| Test | Result | What the sum says | What would help |
| --- | --- | --- | --- |
| **IT-51** Things coming loose inside (SAF-08) | **Still to be shown:** passes only with good inserts | 30 things over 2 kg, one of two fixings open. With inserts that hold 2,000 N each, 1 to 4 bolts to a fixing are enough; with weak ones of 1,000 N the dosing machine, kitchen, power bay and plant racks need 5 to 8. If up, forward and sideways come at once, dosing machine and kitchen need 5 good ones. 14 tall or wall-hung things tip when held only at the floor. No fixing is drawn | Frame bolts for the four heavy things; both fixings of tall things high up; power bay bolts 370 mm or more apart; never tow with the drinking tank full on this fixing |
| **IT-52** One burst tyre at 88 km/h (SAF-31) | Straight road: **passes** in calm air and at 8 m/s side wind. Curve, or 12 m/s with a locked wheel: **fails** | The rear wall swings out 24 to 196 mm by the tyre alone, 440 are free. A side wind of 12 m/s adds 340, a brisk curve 410. The driver must hold the truck in its lane. The other tyre on that side then carries 1.3 to 1.6 times its rating | A burst-tyre run in the 3D towing model with truck, wind and curve; tyre pressure alarm; load range G tyres |
| **IT-53** Cracked drinking tank (SAF-35), second run | On paper the new tray **holds it.** The whole test: **still to be shown** | The plumbing's tray now has the tank's stepped shape and sides as high as the tank (345 mm). A 25 mm hole: water stands 55 mm high or more with the 40 mm drain, 291 with the drain blocked, 308 in the tank. The tray's side stands in the way of the jet; splash and pipe openings are still to be worked out. 3% off level still passes. The gap of 10 mm round the tank is our guess. A sensor gets wet at once; the alarm behind it is not timed. The first battery place, now withdrawn, was partly under the tank and would not stay dry. A pipe that bursts outside the tray still puts 26 mm on the floor, up to 100 in a corner | Where the drain comes out under the house, away from any battery; pipes outside the tray; a trial with water |
| **IT-54** Water heater that sticks on (SAF-34), second run | Stuck thermostat: **passes.** Empty heater: **passes** on paper with any one part dead, if the guards share no contact and no supply. Half full, pressure, last valve: **still to be shown** | A second guard on the metal of the heater closes the gap found in the first run, but only for an empty heater; half full, the element may still be under water. Its own cut-out stops the heat after 11 minutes at 80 °C, 90 allowed. 3.1 bar with the 5 L vessel, 3.5 allowed; 3.7 if its charge is lost, 3.5 if its air warms to 35 °C, 3.9 at 65. Not touched: heater off whenever a shut valve parts it from its vessel, ten trials with the home server off, the 4 bar valve | Where the element sits; vessel well away from the heat, charge checked twice a year; the two guards tried one by one; a valve for temperature and pressure |

**Where 200 L would run.** Straight down is the battery box as first drawn, partly under the tank; its place is open now. On the floor the water reaches the undersides of water treatment, kitchen and garden tanks (0 mm) and in the worst corner the water heater (100 mm). How high their pumps and sockets sit is still to be drawn. The dosing machine (175 mm), power bay (1,340) and breaker panel (1,350) stay above it. So: no socket or pump motor under about 150 mm, and no battery under or beside this tank.

**Not in these four:** things that hang under or outside the house (battery box, outdoor units, waste tanks), panels and glass (their own threads), the latch cycle test, cab warning, wheel nuts, stability control, any bench test. The insert strengths come from no product.

**Checked** by a separate reviewer: 12 findings, acted on. Four verdicts became worse, and one false failure of the battery box was taken out, because it hangs from steel. No pass limit was changed. The corrections were tested, second review still due. That was the first run. **The second runs of IT-47, IT-53 and IT-54** had their own reviewer: 12 findings, acted on; one state and several wordings became worse. The corrections still need a second review.

## Two more runs (IT-55 and IT-56)

| Test | Result | What the sum says | What would help |
| --- | --- | --- | --- |
| **IT-55** Gas of one failing battery pack, under or beside the house (SAF-01) | **Fails** on a way out nearby, indoors also with the fans off, and behind a skirt | Hydrogen fluoride decides, not carbon monoxide. Burned single cells gave 12 to 200 g for each kWh; we take 200 as the careful end, and whole packs with a few failed cells gave far less. Indoors after 30 minutes with the fans on up to 18 ppm in light wind and 60 when nearly calm, 3 allowed; with the fans off up to 3 and 11, more if air comes up through the floor. At the low end only nearly calm air with the fans on fails. While one cell bursts no distance on a normal pitch is shown safe downwind, about 80 m by this sum. Open under the house one cell at a time stays under a quarter of the burnable limit, two at once do not. Larger packs were still to be run | Everybody leaves at once, upwind, on the side away from the battery; nobody shelters inside. A gas sensor at the box stops all fans by wire. No skirt round a battery, a tight floor, two ways out on opposite sides. The maker's test report for the real figure |
| **IT-56** Fresh air at the bed blocked at night (SAF-14) | Free ducts: **passes.** Blocked: **fails** in most cases | Bed duct blocked, curtain, other fan turned up to 15 L/s: 1,340 ppm, 1,800 allowed. With a door and its 100 cm² gap 2,590; if the other fan stays at 5 L/s 2,110 to 3,310. Snow or leaves on a common intake: up to 6,700, over 5,000 after 4 to 6 hours. The carbon dioxide alarm at 2,000 ppm comes in time, and a bed window opened wide then is enough | An air flow switch in each duct, because a blocked fan still runs; two intakes in different places; the other fan goes up to 15 by itself; curtain, not door |

**Checked** by a separate reviewer: the first version left out the burst of one cell's hydrogen fluoride and air drawn from under the floor; both are in now and made two verdicts worse. After that the bed fire thread found that our high figure for this gas was really the middle; with the careful figure indoors fails with the fans off too. No limit was changed. Our 30 ppm for a way out is milder than SAF-01, which wants no gas there at all. The corrections were tested, second review still due.

**Left out:** fire and flame, more than one pack, wind that turns, the gas's own heat and weight, hydrogen fluoride that sticks to wet surfaces. The close-by figures are the weakest. The climate thread's own model of the bed (`gate1/dark-days`) gives 1,310 and 5,840 ppm where this one gives 1,340 and 5,840.

**Not repeated, because another thread has run it:**

- **A wrong word from the home server:** network thread, 3 days of the server's worst requests in frost and heat, rooms stay between 15 and 28 °C with the proposed gateway, not with the controls draft as it is (`gate3/network-security`).
- **A summer day without power or cooling:** climate and electrical threads (`gate1/dark-days`, `gate1/solar-safety`). Known to fail: 41 to 49 °C with all cooling lost, so people must leave.

## The brief's 25 tests

| Group | Tests |
| --- | --- |
| **Already run by their thread, waiting to be merged** | VT-05 sway (sway), VT-10, 12 and 23 damp, water and headings (daily life), VT-16 faults (controls), VT-18 attack (network) |
| **Run and missed, newest work still to be merged** | VT-19 and VT-20 service and set-up (build plan) |
| **Can run today, belongs to a thread already on it** | VT-07 roof panels (storm-proof panels), VT-08 a year with less moisture storage (climate), VT-09 cold spots (shell), VT-11 dark days (climate, electrical), VT-14 fire (hand sums only: the owner decided against the fire simulations that could count, the burn test PT-40 takes their place), VT-15 and VT-22 lamps and glare (layout, interior scheme), VT-17 wrong dosing (garden) |
| **Waits for a design** | VT-01 weight plan (weight, the owner), VT-02, 03 and 04 strength, life and vibration (trailer: heavier frame), VT-13 draining (plumbing: pipe routes), VT-24 glass on the road (shades and shell: window make) |
| **Run and missed, waits for the owner's target** | VT-21 food |
| **Run and merged** | VT-06 range: by sums, no airflow run |
| **Done as far as we can** | VT-25 rebuild: passes on GitHub's Linux machine; then a release and an outsider |

By their threads' own reports, **VT-18 passes as a simulation, half of VT-23 passes** (no heat pump needed on a clear 15 °C day), and VT-10, 12, 16, 19 and 20 fail. Those branches are still to be merged, so the [list of 25](virtual-tests.md) still shows the older state.

## The connection tests (IT)

| Group | Tests |
| --- | --- |
| **Run, at least in part** | IT-07, 12, 16, 24; first sums of IT-41, 42 and 44; IT-45 to 56 |
| **Waits for an answer or a part** | Climate: IT-02, 03, 13, 14, 25. Plumbing: IT-05, 06, 08, 09, 43, 44. Garden: IT-04, 10, 11, 15, 20. Electrical: IT-18, 19. Controls: IT-17, 22, 23. Trailer: IT-41. Layout: IT-01, 21, 42. Handbook: IT-26 |

Five more, about bed air, glue, roof panels, moving water and the climate sequences, are in part 2 of the plan on branch `gate3/more-interfaces`. They wait for owners' answers too.

## Only the real house or a laboratory can show

Germs in water, sprouts and loop shower (SAF-19, SAF-33, LEG-04); whether sleeping people wake and understand the alarm (SAF-44); getting out and away in heat and frost (SAF-43); dead protections found at their next check (SAF-41); going back in after an alarm (SAF-45); hail; earth resistance and trip times (SAF-09). Their real tests are in the [plan](physical-tests.md).

## Rules for these runs

Limits, inputs and sources: `sim/road-and-parking/checks.yaml`. Program: `road_parking.py`. Every figure: `results.txt`. Checks against sums done another way, and planted faults: `tests/test_road_parking.py`. For IT-51 to IT-54 the same files are in `sim/road-and-leaks/`, with `tests/test_road_leaks.py`; for IT-55 and IT-56 in `sim/air-and-gas/`, with `tests/test_air_gas.py`.
