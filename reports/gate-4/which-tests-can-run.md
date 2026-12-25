# Which virtual tests can run today, and what six of them say

2026-12-25. **Six tests about people's safety were run for the first time. None passes its whole limit.** Pass limits and inputs were saved before the first run. They are hand sums from today's sizes, many ASSUMED; nothing was measured and nothing is bought.

## The six runs (IT-45 to IT-50)

| Test | Result | What the sum says | What would help |
| --- | --- | --- | --- |
| **IT-45** Rolling away on a 10% slope (SAF-27) | **Fails** on wet grass and ice, passes on a dry and a wet road **if the wheels keep their weight** | Chocks at both axles hold 3 times the pull on a wet road, at one axle 1.5 times, just enough. With all legs screwed down hard only 5% of the weight stays on the wheels, and the chocks hold a quarter of the pull. On wet grass a wet chock with a face of 40 degrees is pushed along; 33 degrees at most. On ice no plain chock holds | Long flat chocks with spikes at both axles, or a brake that locks. Legs snug, not lifting. No parking on ice on a slope |
| **IT-46** Safety chains, coupler open (SAF-32) | **Fails unless the chains are short or give way softly;** the room to the cab passes | The jerk decides. With 100 mm of slack and dead house brakes it is 79 to 206 kN; both chains break at 111. With house brakes at 0.5 g it is 43 to 122. The house runs at most about 420 mm; 827 mm or more are free to the cab on the road | Slack of 80 mm or less at the middle stiffness, 24 at the stiffest; or a link that gives way softly |
| **IT-47** Rolling over (SAF-30) | **Not shown** | 0.5 g steady: 0.51 to 0.55 g by this sum. The sway study's 3D model gives 0.57 in one turn, but in a swerve a wheel has only 3% of its load left at 0.49. A 20 m/s gust at 88 km/h uses all the resistance of the full house in the middle case (0.5 to 1.7) and 1.3 times that of the light one (0.6 to 2.1) | The gust in the 3D model. Until then a provisional wind limit for towing of about 12 m/s, which keeps 1.5 in reserve in the middle case |
| **IT-48** Legs (SAF-16) | Never tips: **passes.** Front legs: **fail.** Rear: pass with the legs already in the weight list | With one front leg 20 mm low, front legs of 40 kN carry 1.5 times their load (load from the trailer study); on level feet 1.9; 2.0 is asked. Rear jacks as drawn 1.6, the 40 kN legs now planned 2.8. With any one leg gone the balance point stays 290 mm or more inside the feet | Front legs of 52 kN or more |
| **IT-49** Roof (SAF-29) | **Passes** away from the skylight; **fails** beside it, size uncertain | One person or snow in the middle: more than ten times what is needed in glue, foam and skin. Snow beside the skylight: strong enough, but the sag is 1/116 to 1/177 of the span, by how much roof helps; 1/180 asked. Hail is not shown by any sum | A plate model with the opening in it, then an edge beam; PT-16 for hail |
| **IT-50** Room to turn (SAF-28) | **Fails** | Level: 150 mm or more at every angle. At 6 degrees up or down the raised part meets the truck's bed. 75 mm stay free only up to 2.5 degrees up or down, 3.5 rolled, 1.5 both together. For the body of 2,420 mm; the 117 mm to the cab in SAF-28 belong to one of about 2,500 | Higher raised part, lower truck bed, or a tilt warning with a rule for ramps and ditches |

**Parts of these rules that no sum here touches:** strength of the frame when parked, tilt alarm, lock on the way up, slipping off a leg (SAF-16); 24 hours, pull test of the coupler (SAF-27); way out, second latch, label (SAF-28); hail (SAF-29); the placard and the departure check (SAF-30); fixings of the chains, the cable of the breakaway brake (SAF-32).

**Also left out:** real tyre and spring data, wind round the truck, sinking ground, everything on the truck above its bed sides. The wind figures are the weakest.

**Checked** by a separate reviewer, who recomputed all six: 12 findings, acted on. The largest was ours: the house does **not** reach the cab when the coupler opens, and the jerk is smaller, because the truck is dragged along. No pass limit was changed after the first run; inputs that were added or corrected are marked in `checks.yaml`. The corrections were tested, not reviewed again.

## The brief's 25 tests

| Group | Tests |
| --- | --- |
| **Already run by their thread, waiting to be merged** | VT-05 sway (sway), VT-10, 12 and 23 damp, water and headings (daily life), VT-16 faults (controls), VT-18 attack (network) |
| **Run and missed, newest work not merged** | VT-19 and VT-20 service and set-up (build plan) |
| **Can run today, belongs to a thread already on it** | VT-07 roof panels (storm-proof panels), VT-08 a year with less moisture storage (climate), VT-09 cold spots (shell), VT-11 dark days (climate, electrical), VT-14 fire (bed fire; real fire model on the owner's computer), VT-15 and VT-22 lamps and glare (layout, interior scheme), VT-17 wrong dosing (garden) |
| **Waits for a design** | VT-01 weight plan (weight, the owner), VT-02, 03 and 04 strength, life and vibration (trailer: heavier frame), VT-13 draining (plumbing: pipe routes), VT-24 glass on the road (shades and shell: window make) |
| **Run and missed, waits for the owner's target** | VT-21 food |
| **Run and merged** | VT-06 range: by sums, no airflow run |
| **Done as far as we can** | VT-25 rebuild: passes on GitHub's Linux machine; then a release and an outsider |

By their threads' own reports, **VT-18 passes as a simulation, half of VT-23 passes** (no heat pump needed on a clear 15 °C day), and VT-10, 12, 16, 19 and 20 fail. Those branches are not merged, so the [list of 25](virtual-tests.md) still shows the older state.

## The connection tests (IT)

| Group | Tests |
| --- | --- |
| **Run, at least in part** | IT-07, 12, 16, 24; first sums of IT-41, 42 and 44; IT-45 to 50 |
| **Waits for an answer or a part** | Climate: IT-02, 03, 13, 14, 25. Plumbing: IT-05, 06, 08, 09, 43, 44. Garden: IT-04, 10, 11, 15, 20. Electrical: IT-18, 19. Controls: IT-17, 22, 23. Trailer: IT-41. Layout: IT-01, 21, 42. Handbook: IT-26 |

Five more, about bed air, glue, roof panels, moving water and the climate sequences, are in part 2 of the plan on branch `gate3/more-interfaces`. They wait for owners' answers too.

## Only the real house or a laboratory can show

Germs in water, sprouts and loop shower (SAF-19, SAF-33, LEG-04); whether sleeping people wake and understand the alarm (SAF-44); getting out and away in heat and frost (SAF-43); dead protections found at their next check (SAF-41); going back in after an alarm (SAF-45); hail; earth resistance and trip times (SAF-09). Their real tests are in the [plan](physical-tests.md).

## Rules for these runs

Limits, inputs and sources: `sim/road-and-parking/checks.yaml`. Program: `road_parking.py`. Every figure: `results.txt`. Checks against sums done another way, and planted faults: `tests/test_road_parking.py`.
