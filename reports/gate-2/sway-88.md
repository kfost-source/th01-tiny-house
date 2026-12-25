# Sway, balance, braking and ride of the shorter gooseneck at 88 km/h (SYS-001, SAF-04, VT-01, VT-05, supports DEC-020)

2026-12-24. SIMULATED or CALCULATED from ASSUMED tyres, springs, brakes, trucks, drivers and places. Nothing is measured, and nothing here is a safety approval. The owner set 88 km/h (55 mph) as the limit and chose the gooseneck that is 1 m shorter. The 8.0 m bumper-pull with a 0.5 m longer tongue ran the same tests and is kept here only as the comparison behind that choice. Models, trucks, disturbances and the 5% limit are those of `../gate-1/gooseneck-sway.md`.

**Weights:** the interior's parts lists (aa778ef) with their chassis rows replaced by the parts of the trailer study (cbc1202), each at its own place (`make_lists.py`): 5,404 kg, filled to 5,670 kg (12,500 lb), 270 kg of belongings in it. **The battery box and what goes with it (361 kg) stand behind the wheels,** clear of the front door. The chassis is expected to gain about another 100 kg.

## Answers

1. **The gooseneck passes every sway case at 88 km/h.** The worst leaves 1.8% of the swing; the limit is 5%.
2. **Axles 5.66 to 5.67 m behind the pin.** Fix them only after weighing.
3. **The balance is tight.** The hitch must carry at least 18% and never more than 1,276 kg. With at most half the belongings at one end wall, the centre of mass may move 8 cm forward or 7 cm back.
4. **30 to 35 mph on a wet road is a rule people must follow, not something the trailer guarantees.** 35 mph on straights, 30 mph in bends.
5. **SAF-04 is not fully met, dry or wet.** At 88 km/h in the 0.18 g bend on a dry road the pair stays in its lane with all brakes working, and barely with one axle failed. It leaves the lane if one inner wheel's brake or all house brakes fail, and on a wet road even with all brakes.
6. **House brakes need anti-lock on every wheel.** Wheels that lock on a wet road swing the house out.
7. **A house wheel lifts at 0.57 g of side pull** in a tightening turn.
8. **Open clash:** the battery box behind the wheels stands where the parts list has the diesel heater. Moving the heater to the battery's old place shifts the centre of mass about 1 cm forward.

## Rules

**For the driver**

- At most 88 km/h (55 mph).
- **Dry bends:** where a yellow sign shows a speed, drive 10 mph under it, and never over 72 km/h (45 mph).
- **Wet roads:** 56 km/h (35 mph), and 48 km/h (30 mph) in every bend, or 10 mph under the yellow sign if that is less. Slower still in very tight bends: nothing under a 130 m radius was run.
- At most half the belongings (135 kg) at the front wall, and at most half at the rear wall. Travel with the planned water only.
- Weigh the hitch after every loading change: at least 18% of the house, never over 1,276 kg.
- If the house's anti-lock fails: house brakes set to 0.2 g, wet-road speeds, brake gently.

**For whoever takes weight out or moves it** (`balance_rule.py`, CALCULATED, axles at 5.67 m, 5,670 kg)

| Belongings | Centre of mass as planned may lie, behind the pin | Room forward / back |
| --- | --- | --- |
| Anywhere, also all at one end wall | 4.53 to 4.58 m | 2 / 4 cm |
| **At most half at one end wall** | **4.46 to 4.61 m** | **8 / 7 cm** |
| In their planned places | 4.39 to 4.65 m | 15 / 10 cm |

The plan has it at 4.545 m, with 1,125 kg (19.8%) on the hitch. For the middle row:

- **A part taken out ahead of 4.65 m** (2.21 m in room coordinates) uses room to the back: its kg times its distance to that point. All together at most 400 kg m.
- **A part taken out behind the axles** (5.67 m, 3.23 m in room coordinates) uses room to the front: its kg times its distance to the axles. All together at most 480 kg m.
- **Between the two** it harms neither. Adding a part does the opposite.
- Water: with the waste and greywater tanks forgotten full the share stays 20.0%. All fresh and garden water puts the house over 5,670 kg.

The 1,276 kg comes from the trailer study's sum of the frame's life and was not checked here.

## Sway

Swing left after three cycles, worst of lane change, gust and passing truck, and of three truck and spring pairs. Varied: tyres, truck, yaw inertia, wind place and hitch place together; the share of sets that passes with normal / soft trailer springs (2.0 / 1.5 Hz). These shares are not chances: they say how much of our own guessed ranges passes.

| Battery behind the wheels, 5,670 kg | **Gooseneck, axles 5.67 m** | Bumper-pull, 7.74 m, for comparison |
| --- | --- | --- |
| Hitch as planned | 1,125 kg, 19.8% | 714 kg, 12.6% |
| Hitch, all belongings at the front wall | 1,256 kg | 875 kg, 15.4% |
| Swing left, as planned | 0.6% | under 0.1% |
| Swing left, all belongings at the rear wall | 1.1% | 0.2% |
| Swing left, hitch share two points lower | 1.8% | 0.3% |
| Varied, flat model, 512 sets, two points lower | 98 / 89% | 100 / 100% |
| Varied, 3D model, 64 sets, belongings at the rear | 100 / 97% | 100 / 100% |
| Widest angle to the truck | 3.8 degrees | 3.6 degrees |
| Wheel lifts, tightening turn | 0.57 g | 0.61 g |

- **Both pass, the bumper-pull with more margin.** The battery's new place adds 1,600 kg m² of turning inertia to the gooseneck and brings no slow, wide swings.
- **Why 18%:** at 17.0% (axles 5.60 m) 3.2% of the swing is left and 94 / 80% of the sets pass. The 5% limit is reached near 16% (`weight_error.py`).
- **Weight over the truck:** each 50 kg more costs up to 6 points of the varied sets with soft springs.
- **What the failing sets share:** soft trailer tyres together with a high yaw inertia. Trailer springs under 2.0 Hz should be avoided.
- **100 kg more chassis** (CALCULATED): all of it in the neck adds about 47 kg to the hitch, all of it at the rear moves the centre of mass back 4 cm. Each fits the middle row above. The final hitch load must be checked again.

## Tyre data

- Our assumption: 0.0995 per degree (side stiffness over load), varied from 0.079 to 0.139.
- SOURCED: table 1.4 of Wong, *Theory of Ground Vehicles*, chapter 1, read at [this course page](https://isy.gitlab-pages.liu.se/fs/en/courses/TSFS02/Lectures/WongChapter1.pdf). Radial truck tyres at rated load: 0.112 to 0.186. Bias-ply, the rows that were read: 0.096 to 0.104. The same chapter shows the figure falling with load and with low pressure.
- Truck tyres are not trailer tyres, so this is a hint and not evidence. Nothing published was found for this size.

## Braking

`brake_turn.py`, 5,670 kg, short-bed truck with anti-lock whose rear axle is braked for its weaker side. Each house wheel is held short of locking by itself, unless the anti-lock has failed. A driver steers back to the line; three drivers were tried (slow, middle, quick, all ASSUMED) and the worst counts. Lane 3.66 m, house 2.55 m wide: hitch and rear of the house may each leave the line by 0.55 m. Grip of the house tyres 0.8 dry and 0.4 wet, of the truck's 0.9 and 0.5. All belongings at the rear wall. **Bold: out of the lane.**

**Dry, stop from 88 km/h, 0.5 g wanted.** Furthest from the line:

| House brakes | Bend of 0.18 g | Bend of 0.30 g |
| --- | --- | --- |
| All work | 0.39 m | **0.79 m** |
| One axle failed | 0.54 m | **1.11 m** |
| One outer wheel failed | 0.38 m | **0.82 m** |
| One inner wheel failed | **0.63 m** | **1.32 m** |
| All failed | **1.17 m** | **2.33 m** |

**Dry bends, slower** (`brake_turn.py dry`). Furthest from the line, m, with all brakes / one inner wheel failed / all house brakes failed:

| Speed | Side pull 0.10 g | 0.15 g | 0.20 g | 0.25 g |
| --- | --- | --- | --- | --- |
| 88 km/h (55 mph) | 0.20 / 0.51 / **0.61** | 0.31 / **0.58 / 0.96** | 0.44 / **0.69 / 1.32** | **0.60 / 0.96 / 1.76** |
| 80 km/h (50 mph) | 0.16 / 0.38 / 0.46 | 0.25 / 0.43 / **0.72** | 0.35 / 0.53 / **1.00** | 0.48 / **0.75 / 1.37** |
| 72 km/h (45 mph) | 0.13 / 0.28 / 0.34 | 0.20 / 0.32 / 0.52 | 0.28 / 0.41 / **0.73** | 0.39 / **0.58 / 1.07** |
| 56 km/h (35 mph) | 0.08 / 0.13 / 0.19 | 0.13 / 0.17 / 0.30 | 0.19 / 0.23 / 0.42 | 0.26 / 0.33 / **0.64** |

- **What the yellow signs mean:** the posted speed is set so that a ball-bank gauge shows at most 12 degrees at 35 mph and over, and 14 degrees at 25 and 30 mph (SOURCED, [Arizona's guide](https://azdot.gov/sites/default/files/2025-11/TGP-321-horizontal-alignment-warning-signs.pdf), read as a search summary; other states' guides agree). That is a side pull of about 0.21 and 0.25 g at the posted speed, or a little less because the car leans (CALCULATED).
- **10 mph under the sign** then gives at most about 0.14 g at up to 45 mph (CALCULATED), where the pair stays in its lane even with all house brakes failed.
- **Bends without a sign, at 55 mph:** in the lane with all brakes working up to 0.20 g. With one inner wheel failed only up to about 0.13 g. Slow down for any bend that pulls loose things sideways.

**Wet, 0.3 g wanted,** house grip 0.4 / 0.35:

| House brakes | 56 km/h, 340 m radius | 56 km/h, 180 m | 48 km/h, 180 m | 48 km/h, 130 m |
| --- | --- | --- | --- | --- |
| All work | 0.13 / 0.14 m | 0.26 / 0.28 m | 0.14 / 0.15 m | 0.20 / 0.22 m |
| One axle failed | 0.17 / 0.19 m | 0.35 / 0.40 m | 0.18 / 0.19 m | 0.26 / 0.30 m |
| One inner wheel failed | 0.32 / 0.36 m | 0.46 / **0.56 m** | 0.25 / 0.27 m | 0.31 / 0.37 m |
| All failed | 0.34 / 0.34 m | **0.68 / 0.71 m** | 0.35 / 0.35 m | 0.50 / 0.54 m |
| Anti-lock failed, 0.2 g, truck braking fully | 0.19 / 0.21 m | 0.31 / 0.32 m | 0.17 / 0.18 m | 0.21 / 0.22 m |

- **An inner wheel is the worst single failure:** the missing drag turns the house, and the house turns the truck further into the bend.
- **Why 30 mph in all wet bends:** the reviewer found 35 mph just out of the lane at 250 m (0.59 m) with all house brakes failed and the truck braking fully, and asked for 30 mph in bends tighter than about 300 m. A driver cannot measure that.
- **At 64 km/h (40 mph) with all brakes working** it stays in the lane down to 180 m, at 0.35 grip by a hair (0.54 m).
- **What would allow more than 35 mph:** knowing that all four house brakes work. A check of each wheel's braking before every trip and a warning in the cab would do that. The current to each brake shows a broken wire or coil, but not worn or oily linings; braking force or drum heat at each wheel would show those. No figure was found for how often a single brake fails unnoticed on light trailers. With three others still working it may well go unnoticed (our judgement).

**Without anti-lock** the lightest wheel locks, going straight, from about 0.34 g wet and 0.58 g dry with even wheel loads. With 40% of the load on one axle and one side 10% light it is about 0.25 and 0.42 g (reviewer's run and hand scaling). So 0.2 g is the highest safe setting we can support. In a 0.3 g wet bend wheels lock from 0.15 g.

**Stop from 20 mph on a dry road** (12.2 m allowed): 6.2 m with house brakes at 0.4 g, 9.9 m without house brakes. Both assume full force at once. That leaves 0.67 and 0.26 s for the brakes to build up, so the second is not shown to be met.

**Straight wet road, grip 0.2 under one side and 0.4 under the other** (older run: axles 5.50 m, battery in its old place): full braking takes the pair out of its lane even at 56 km/h with everything working (0.63 m). Gentle braking (0.15 g) keeps it in at 72 km/h and below, in 130 m or more from 72 km/h. How weak house brakes behave there depends on how the truck's anti-lock treats its front wheels, so no rule rests on it.

Not covered: brakes that fade or build up slowly, downhill, bumps, a truck with stability control, drivers outside the three tried. `brake_turn`, `brake_margins`, `brake_straight` and `brake_wet` are older runs with the axles at 5.50 m, the battery in its old place and, except `brake_wet_low`, slightly older lists.

## Tipping

Short-bed truck, dry road, 88 km/h, 5,404 kg, centre of mass at 1.57 m. A swerve is one sine of steering at 0.5 Hz.

| Steering | Side pull on the house | Lightest house wheel keeps |
| --- | --- | --- |
| 0.03 rad | 0.33 g | 32% of its load |
| 0.04 rad | 0.42 g | 17% |
| 0.05 rad | 0.49 g | 3% |
| 0.06 rad | 0.56 g | lifted; leans 12 degrees |
| 0.08 rad | over | the house rolls over in the model |

The model takes the roll centre at the road, which fits trailing-arm axles. Tyre side give and kerbs are left out, so the real figures are lower.

## Ride at the gooseneck's frame

The chassis study counts fatigue as stress at 1 g times a ride in g rms. The matching number is the changing bending moment over the moment at rest. It was worked out with the house as a bending beam behind a truck, on a mix of good, fair and poor roads (57, 35 and 8% of travel), and converted to the 2.5 waves per second that study assumes. 88 km/h, own weight / 5,670 kg:

| Place | 2.0 Hz springs | 2.5 Hz springs |
| --- | --- | --- |
| Neck corner | 0.14 / 0.14 g | 0.16 / 0.16 g |
| Overlap of neck and rail | 0.14 to 0.15 g | 0.17 to 0.18 g |
| Rail over the front axle | 0.44 / 0.42 g (4.5 / 4.9 kNm at rest) | 0.35 / 0.34 g (6.5 / 7.1 kNm at rest) |

The study's 0.20 g covers the neck and overlap. The rail over the front axle sees more, on a smaller moment at rest. The beam uses the stiffness of the long gooseneck's sections. Not covered: potholes, shocks, rough local roads, left and right wheels on different bumps. The road limits and travel shares come from search summaries of FHWA and BTS pages; the roughness inside each band is ASSUMED.

## Review and corrections

1. The first version called 105 km/h reachable. A separate reviewer found that the deck had been shortened twice and that the neck, deck shell and upper front wall sat too far back. 105 km/h is dropped.
2. A second reviewer found that the 3D model kept the tyres under the leaning body, which left out the weight that shifts. They also found spring bars switched on in rows without them, a front wall in the wrong place, and unread runs that hid failures. All fixed.
3. They found that braking had been measured from the truck's own path and called the lane. It was done again with a driver and a fixed line.
4. They then confirmed the lane measure and found the two grips swapped in one run, turning inertia left out of the weight error, a setting of 0.3 g too close to locking, and wet speeds that did not cover an inner wheel. All changed.
5. They checked the battery runs: weight moved once and with its inertia. They found the clash with the heater and widened the slow-bend rule. **Not reviewed: the balance rule's kg m figures, the dry-bend rule and this text.**

## Limits

- Weights are listed, not weighed, and the chassis will still change.
- Body roll, tyres, springs, brakes and drivers are simple models.
- Nothing published was found for the side stiffness of a trailer tyre of this size. It is the guess most likely to change the sway result.

Files: `sim/towing/make_lists.py`, `layout_short.csv`, `layout_ball.csv`, `layout_final.py`, `compare_cases.py`, `compare_cases.yaml`, `balance_rule.py`, `brake_turn.py`, `weight_error.py`, `ride.py`, `results/layout_short_*`, `results/compare_*`, `results/balance_rule.*`, `results/brake_*`, `results/weight_error.*`, `results/ride.*`, `tests/test_sway_88.py`.
