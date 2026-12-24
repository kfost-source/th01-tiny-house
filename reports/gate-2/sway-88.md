# Sway, tipping and ride of the gooseneck house at 88 km/h (SYS-001, VT-01, VT-05, supports DEC-020)

2026-12-24. SIMULATED or CALCULATED from ASSUMED tyres, springs, trucks and places. Nothing is measured, and nothing here is a safety approval. The owner set 88 km/h (55 mph) as the limit on 2026-12-24. **The layout is not merged yet, so one last rerun follows.** Models, trucks, disturbances and the 5% limit are those of `../gate-1/gooseneck-sway.md`.

House: layout A of the interior study (`interior/masses.csv`, 2026-12-24) with the trailer study's heavier chassis of 1,330 kg: 5,324 kg, centre of mass 4.66 m behind the pin and 1.59 m above the road. How the extra 80 kg of chassis is split between neck and lower frame is our guess.

## Answers

1. **At 88 km/h the house passes, with 20% planned on the hitch and never less than 18%.** This raises the lowest share from 17%.
2. **Axles 5.85 m behind the pin** give 20.3% at 5,324 kg and 19.6% at 12,500 lb. The planned range of 5.70 to 6.03 m is enough.
3. **Loading rule:** at most 140 kg (300 lb) more than planned at the front of the lower floor, or 90 kg (200 lb) more over the truck, not both. Weigh the hitch after every loading change: 18 to 21%, never over 1,191 kg.
4. **A house wheel lifts at about 0.63 g of side pull in a tightening turn.** A height 40 mm lower changes that by only 0.02 g.
5. **0.20 g rms is a fair guess for the frame's life with springs of 2.0 Hz**, with little to spare. With 2.5 Hz the overlap of neck and rail is at its limit.
6. **The one number to get is the trailer tyre's side stiffness.** Nothing published was found for this size.

## Sway at 88 km/h

Swing left after three cycles, limit 5%, worst of lane change, gust and passing truck. Long-bed truck / short-bed truck / short-bed truck with softer trailer springs (1.5 instead of 2.0 Hz).

| Case | 5,324 kg | 12,500 lb, spare weight on the lower floor |
| --- | --- | --- |
| Axles at 5.85 m, loaded as planned | 0.2 / 0.2 / 0.4% | 0.2 / 0.2 / 0.4% |
| Same, all belongings (270 kg) at the rear wall | 0.6 / 0.7 / 1.3% | 0.6 / 0.7 / 1.3% |
| Planned 20%, load slid back to 18% | 0.8 / 0.9 / 1.6% | 0.6 / 0.6 / 1.2% |
| Planned 19%, load slid back to 17% | 1.6 / 1.8 / 3.2% | 1.2 / 1.4 / 2.5% |

Varied inputs: tyres, truck, yaw inertia, wind place and hitch place varied together. The share of sets that passes, normal / soft springs, 5,324 kg:

| Lowest share | Flat model, 1,024 sets | 3D model itself, 64 sets, lane change |
| --- | --- | --- |
| 17% | 92 / 84% | 91 / 78% |
| **18%** | **97 / 91%** | **94 / 92%** |
| 19% | 100 / 96% | 97 / 95% |

In the 3D column, one or two sets per row could not be read and count as failed. The 17% that the first report proposed rested on a body-roll loss taken at 105 km/h (0.034 to 0.050 of damping). At 88 it is 0.047 to 0.077.

These shares are not chances. They say how much of our own guessed ranges passes.

**What the failing sets share:** soft trailer tyres together with a high yaw inertia. Truck size and hitch place hardly matter. With 18% on the hitch and soft springs, 65% pass where the tyre is 10 to 21% softer than assumed, 86% up to 10% softer, 98% up to 13% stiffer and all above that. Trailer springs under 2.0 Hz should be avoided.

**Weight over the truck:** with the axles set again for 20% and the load slid to 18%, each 50 kg more over the truck costs 2 to 9 points of the varied sets.

## Tyre data

- Our assumption: 0.0995 per degree (side stiffness over load), varied from 0.079 to 0.139.
- SOURCED: table 1.4 of Wong, *Theory of Ground Vehicles*, chapter 1, read at [this course page](https://isy.gitlab-pages.liu.se/fs/en/courses/TSFS02/Lectures/WongChapter1.pdf). Radial truck tyres at rated load: 0.112 to 0.186. Bias-ply, the rows that were read: 0.096 to 0.104. The same chapter shows the figure falling with load and with low pressure.
- If our tyre behaved like the lowest of those radials, all sets would pass at 88 km/h. Truck tyres are not trailer tyres, so this is a hint and not evidence.

## Hitch load

The truck's limit is 1,191 kg. What may be added at the front of the lower floor, 0.4 m behind its front wall, or over the truck, before the hitch passes that:

| Axles behind the pin | 5,324 kg: planned, room at the front, room over the truck | 12,500 lb: the same |
| --- | --- | --- |
| 5.75 m | 1,012 kg, 337 kg, 215 kg | 1,041 kg, 283 kg, 181 kg |
| 5.85 m | 1,079 kg, 208 kg, 135 kg | 1,113 kg, 145 kg, 94 kg |
| 5.96 m | 1,150 kg, 76 kg, 49 kg | 1,190 kg, 3 kg, 2 kg |

At 12,500 lb this is weight put there instead of at the middle of the lower floor or elsewhere, so the table errs a little. Moving all the belongings to the front puts 1,213 kg on the hitch at 5.85 m: over the limit.

## Tipping

Short-bed truck, dry road, 88 km/h, centre of mass at 1.59 m. A swerve is one sine of steering at 0.5 Hz.

| Steering | Side pull on the house | Lightest house wheel keeps |
| --- | --- | --- |
| 0.03 rad | 0.33 g | 40% of its load |
| 0.05 rad | 0.48 g | 13% |
| 0.06 rad | 0.54 g | 2% |
| 0.08 rad | 0.68 g | lifted; leans 25 degrees |

In a slowly tightening turn a wheel lifts at 0.63 g, or 0.62 g with softer springs. With the power bay on the floor it is 0.65 g. The swerve gets no help from the hitch in roll. Tyre side give and kerbs are left out, so the real figure is lower.

## Ride at the frame

The chassis study counts fatigue as stress at 1 g times a ride in g rms. The matching number is the changing bending moment over the moment at rest. It was worked out with the house as a bending beam behind a truck, on a mix of good, fair and poor roads (57, 35 and 8% of travel), and converted to the 2.5 waves per second that study assumes. 88 km/h:

| Place | 2.0 Hz springs | 2.5 Hz springs |
| --- | --- | --- |
| Neck corner | 0.17 g | 0.21 g |
| Overlap of neck and rail | 0.17 to 0.19 g | 0.21 to 0.23 g |
| Rail over the front axle | 0.32 g (8.0 kNm at rest) | 0.29 g (10.3 kNm at rest) |

The overlap reaches its life limit at about 0.22 g. Not covered: potholes, shocks, rough local roads, and left and right wheels on different bumps. The road limits and travel shares come from search summaries of FHWA and BTS pages; the roughness inside each band is ASSUMED.

## The three trailers

`compare_cases.py`, 88 km/h, all at 5,670 kg, each with 270 kg of belongings. Weights, centres of mass and yaw inertia of the two new trailers come from the trailer study's item list.

That list and the layout's list disagree about the present gooseneck: the layout's has the centre of mass 9 cm higher and 11% more yaw inertia. The present gooseneck is run with the layout's list. The others are therefore run twice: with their own list, and with 9 cm and 11% added. **Only the second one compares like with like.**

Swing left is the worst of all trucks and of four loading cases: as planned, all belongings at the rear wall, all at the front wall, and the hitch share two points lower. Varied: 512 sets in the flat model, worst loading case, normal / soft springs. Lift: side pull at which a house wheel lifts in a tightening turn.

| Trailer | Axles, planned share | Swing left: own list, like for like | Varied sets that pass, like for like | Lift, like for like |
| --- | --- | --- | --- | --- |
| Gooseneck now | 5.85 m, 19.6% | 1.6% | 96 / 91% | 0.64 g |
| Gooseneck 1 m shorter | 5.35 m, 18.7% | 0.7%, 1.4% | 99 / 92% | 0.64 g |
| **Bumper-pull 8.0 m** | **6.66 m, 14%** | 1.6%, 3.7% | 74 / 79% | 0.67 g |
| Bumper-pull, 13% | 6.58 m | 4.1%, **9.8% (fails)** | 54 / 57% | 0.68 g |
| Bumper-pull, 15% | 6.75 m | 0.5%, 1.4% | 90 / 93% | 0.66 g |

| Trailer | Hitch as planned | All belongings at the front wall | Limit | May move from planned places to the front wall | Or may be added there |
| --- | --- | --- | --- | --- | --- |
| Gooseneck now, 5.85 m | 1,113 kg | 1,247 kg, over | 1,191 kg | 158 of 270 kg | 145 kg |
| Gooseneck 1 m shorter, 5.35 m | 1,060 kg | 1,178 kg | 1,191 kg | all | 265 kg |
| Bumper-pull 8.0 m, 6.66 m | 792 kg | 956 kg, over | 907 kg | 190 of 270 kg | 172 kg |

- All three pass on sway in every loading case at the chosen axle places. The bumper-pull has the least in hand: 13% on the hitch is not enough, and 14% leaves about a fifth to a quarter of the varied sets failing.
- The shorter gooseneck's 1,178 kg is only 13 kg under the limit. One centimetre in the place of its centre of mass is worth 11 kg, and the two lists differ by 8 cm for the present gooseneck, so this pass is not proven.
- The bumper-pull's 907 kg is a retailer's figure for a weight-distributing hitch, not the maker's.
- **Spring bars of the bumper-pull's hitch** are modelled as a steady couple, without friction. If they give back half of the load taken off the truck's front axle, the worst case (like for like) falls from 3.7% to 2.5%. If they give back all of it, the swing with all belongings at the rear dies too fast to read with the short-bed truck. The table leaves the bars out, so it is on the safe side as long as the bars are fitted correctly.
- An earlier comparison in `bumper_or_gooseneck.py` used DEC-020's weights. This one replaces it.

## 105 km/h

Dropped. With at least 19% on the hitch only 78 to 86% of the varied sets pass, and at 18% the worst case leaves 6.7%.

## Review and corrections

A separate reviewer checked the first version, which called 105 km/h reachable. They found that the deck had been shortened twice and that the neck, deck shell and upper front wall sat too far back, so too little weight was over the truck. All are corrected here, and the earlier scripts and results are removed. Their flat model matches ours. The corrected runs, the three trailers, the ride model, tipping and the hitch table came after that review.

## Limits

- Weights and places are those of an unmerged layout.
- Body roll, tyres and springs are simple models. Brakes in a turn were not rerun and still need their own study.

Files: `sim/towing/layout_final.py`, `layout_c.csv`, `ride.py`, `compare_cases.py`, `compare_cases.yaml`, `results/layout_final_*`, `results/ride.*`, `tests/test_sway_88.py`.
