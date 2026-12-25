# Which virtual tests can run today, and what six of them say

2026-12-25. **Six tests about people's safety were run for the first time. None passes its whole limit.** Pass limits and inputs were saved before the first run. They are hand sums from today's sizes, many ASSUMED; nothing was measured and nothing is bought.

## The six runs (IT-45 to IT-50)

| Test | Result | What the sum says | What would help |
| --- | --- | --- | --- |
| **IT-45** Rolling away on a 10% slope (SAF-27) | **Fails** on wet grass and ice, passes on a dry and a wet road | Chocks at both axles hold 3 times the pull on a wet road, at one axle 1.5 times, just enough. On wet grass a chock with a face of 40 degrees is pushed along; the face may be 33 degrees at most when wet. On ice no plain chock holds | Long flat chocks with spikes, always at both axles, or a brake that locks. No parking on ice on a slope |
| **IT-46** Safety chains, coupler open (SAF-32) | **Fails** | Slack breaks them. With 100 mm of slack and dead house brakes the jerk is 149 to 346 kN; both chains break at 111. The house also reaches the cab, 117 mm away. With house brakes at 0.5 g it is still 77 to 200 kN. It never reaches the tailgate | Nearly no slack, a part that gives way softly, or a second lock on the coupler that carries the load |
| **IT-47** Rolling over (SAF-30) | **Fails** in the side gust; 0.5 g steady is **not shown** | A 20 m/s gust at 88 km/h uses 1.1 times the resistance of the full house in the middle case (0.6 to 1.8), 1.4 times when it is light. Middle case, light: a wheel lifts from about 15 m/s, and with 1.5 in reserve the limit is about 11 m/s. Steady pull: 0.48 g by this sum, 0.57 g in the sway study's 3D model | A wind limit for towing well under 20 m/s, on the placard and in the departure check. The gust in the 3D model |
| **IT-48** Legs (SAF-16) | Never tips: **passes.** Ratings: **fail** | The balance point stays 290 mm or more inside the feet with any one leg gone. Front legs of 40 kN carry 1.9 times their load, rear jacks of 22 kN 1.6; 2.0 is asked | Front legs of 43 kN and rear jacks of 28 kN or more. More if the ground sinks: the trailer study has 26 kN on one leg, so 52 |
| **IT-49** Roof (SAF-29) | **Passes** away from the skylight; **just fails** beside it | One person or snow in the middle: more than ten times what is needed in glue and foam. Snow beside the skylight: sag 1/171 of the span, 1/180 asked. Hail is not shown by any sum | An edge beam round the skylight; PT-16 for hail |
| **IT-50** Room to turn (SAF-28) | **Fails** | Level: 150 mm or more at every angle. At 6 degrees up or down the raised part meets the truck's bed. 75 mm stay free only up to 2.5 degrees up or down, 3.5 rolled, 1.5 both together | Higher raised part, lower truck bed, or a tilt warning with a rule for ramps and ditches |

**What these sums leave out:** real tyre and spring data, the chains' anchors, the wind round the truck, sinking ground under the legs, holes in the roof other than the skylight, everything on the truck above its bed sides. The wind figures are the weakest: the result goes from 0.6 to 1.8 within our own guesses. After the first run five inputs were added, each marked in `checks.yaml`; no limit was changed.

## The brief's 25 tests

| Group | Tests |
| --- | --- |
| **Already run by their thread, waiting to be merged** | VT-05 sway (sway), VT-06 range (towing range), VT-10, 12 and 23 damp, water and headings (daily life), VT-16 faults (controls), VT-18 attack (network), VT-19 and VT-20 service and set-up (build plan) |
| **Can run today, belongs to a thread already on it** | VT-07 roof panels (storm-proof panels), VT-08 a year with less moisture storage (climate), VT-09 cold spots (shell), VT-11 dark days (climate, electrical), VT-14 fire (bed fire; real fire model on the owner's computer), VT-15 and VT-22 lamps and glare (layout, interior scheme), VT-17 wrong dosing (garden) |
| **Waits for a design** | VT-01 weight plan (weight, the owner), VT-02, 03 and 04 strength, life and vibration (trailer: heavier frame), VT-13 draining (plumbing: pipe routes), VT-21 food target (the owner), VT-24 glass on the road (shades and shell: window make) |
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
