# Sway, tipping and ride of the gooseneck house at 88 km/h (SYS-001, VT-01, VT-05, supports DEC-020)

2026-12-24. SIMULATED or CALCULATED from ASSUMED tyres, springs, trucks and places. Nothing is measured, and nothing here is a safety approval. The owner set 88 km/h (55 mph) as the limit on 2026-12-24. Models, trucks, disturbances and the 5% limit are those of `../gate-1/gooseneck-sway.md`.

House: the merged layout ("A Rear window" of `interior/masses.csv`) with the trailer study's heavier chassis of 1,330 kg: 5,340 kg, centre of mass 4.66 m behind the pin and 1.59 m above the road. How the extra 80 kg of chassis is split between neck and lower frame is our guess.

## Answers

1. **At 88 km/h the house passes, with 20% planned on the hitch and 18% as the lowest share.** This raises the lowest share from 17%.
2. **Axles 5.85 m behind the pin** give 20.3% at 5,340 kg and 19.7% at 12,500 lb. The planned range of 5.70 to 6.03 m is enough. If the centre of mass lies 8 cm further back, as in the trailer study's list, the same place gives only 18.3%: weigh the house before the axles are fixed.
3. **Loading rule:** at most 100 kg (220 lb) more than planned at the front of the lower floor, or 60 kg (130 lb) more over the truck, not both. At 12,500 lb at most 250 of the 270 kg of belongings at the rear wall. Weigh the hitch after every loading change: at least 18%, never over 1,191 kg.
4. **A house wheel lifts at about 0.56 g of side pull in a tightening turn,** 0.51 g with softer springs. A height 40 mm lower changes that by only 0.02 g.
5. **0.20 g rms is a fair guess for the frame's life with springs of 2.0 Hz**, with little to spare, at the neck and the overlap. The rail over the front axle sees 0.32 g, but on a smaller moment at rest. With 2.5 Hz the overlap of neck and rail is at its limit.
6. **The one number to get is the trailer tyre's side stiffness.** Nothing published was found for this size.

## Sway at 88 km/h

Swing left after three cycles, limit 5%, worst of lane change, gust and passing truck. Long-bed truck / short-bed truck / short-bed truck with softer trailer springs (1.5 instead of 2.0 Hz).

| Case | 5,340 kg | 12,500 lb, spare weight on the lower floor |
| --- | --- | --- |
| Axles at 5.85 m, loaded as planned | 0.2 / 0.2 / 0.6% | 0.2 / 0.2 / 0.6% |
| Same, all belongings (270 kg) at the rear wall | 0.7 / 0.8 / 1.7% | 0.7 / 0.8 / 1.7% |
| Planned 20%, load slid back to 18% | 0.9 / 1.0 / 2.2% | 0.7 / 0.7 / 1.6% |
| Planned 19%, load slid back to 17% | 1.8 / 2.1 / 4.1% | 1.4 / 1.6 / 3.2% |

Varied inputs: tyres, truck, yaw inertia, wind place and hitch place varied together. The share of sets that passes, normal / soft springs, 5,340 kg:

| Lowest share | Flat model, 1,024 sets | 3D model itself, 64 sets, lane change |
| --- | --- | --- |
| 17% | 91 / 76% | 91 / 67% |
| **18%** | **96 / 87%** | **95 / 88%** |
| 19% | 100 / 93% | 100 / 97% |

The 17% that the first report proposed rested on a body-roll loss taken at 105 km/h and on a 3D model that left out the weight that shifts when the house leans. At 88 km/h the loss is 0.05 to 0.09 of damping.

These shares are not chances. They say how much of our own guessed ranges passes.

**What the failing sets share:** soft trailer tyres together with a high yaw inertia. Truck size and hitch place hardly matter. With 18% on the hitch and soft springs, 52% pass where the tyre is 10 to 21% softer than assumed, 76% up to 10% softer, 96% up to 13% stiffer and all above that. Trailer springs under 2.0 Hz should be avoided.

**Weight over the truck:** with the axles set again for 20% and the load slid to 18%, each 50 kg more over the truck costs 2 to 8 points of the varied sets.

## Tyre data

- Our assumption: 0.0995 per degree (side stiffness over load), varied from 0.079 to 0.139.
- SOURCED: table 1.4 of Wong, *Theory of Ground Vehicles*, chapter 1, read at [this course page](https://isy.gitlab-pages.liu.se/fs/en/courses/TSFS02/Lectures/WongChapter1.pdf). Radial truck tyres at rated load: 0.112 to 0.186. Bias-ply, the rows that were read: 0.096 to 0.104. The same chapter shows the figure falling with load and with low pressure.
- If our tyre behaved like the lowest of those radials, all sets would pass at 88 km/h. Truck tyres are not trailer tyres, so this is a hint and not evidence.

## Hitch load

The truck's limit is 1,191 kg. What may be added at the front of the lower floor, 0.4 m behind its front wall, or over the truck, before the hitch passes that:

| Axles behind the pin | 5,340 kg: planned, room at the front, room over the truck | 12,500 lb: the same |
| --- | --- | --- |
| 5.75 m | 1,018 kg, 326 kg, 208 kg | 1,045 kg, 274 kg, 176 kg |
| 5.85 m | 1,085 kg, 197 kg, 128 kg | 1,117 kg, 137 kg, 88 kg |
| 5.96 m | 1,156 kg, 65 kg, 42 kg | 1,194 kg, over, over |

At 12,500 lb this is weight put there instead of at the middle of the lower floor or elsewhere, so the table errs a little. One centimetre in the place of the centre of mass is worth 10 kg, so the loading rule allows less than the table. Moving all the belongings to the front puts 1,218 to 1,251 kg on the hitch at 5.85 m: over the limit.

## Tipping

Short-bed truck, dry road, 88 km/h, centre of mass at 1.59 m. A swerve is one sine of steering at 0.5 Hz.

| Steering | Side pull on the house | Lightest house wheel keeps |
| --- | --- | --- |
| 0.03 rad | 0.33 g | 33% of its load |
| 0.04 rad | 0.41 g | 18% |
| 0.05 rad | 0.48 g | 5% |
| 0.06 rad | 0.55 g | lifted; leans 8 degrees |
| 0.08 rad | over | the house rolls over in the model |

In a slowly tightening turn a wheel lifts at 0.56 g, 0.51 g with softer and 0.59 g with stiffer springs. With the power bay on the floor it is 0.58 g. The reviewer's hand sum for a stiff house gives 0.587 g, and their model without side air 0.53 g. The model takes the roll centre at the road, which fits trailing-arm axles. Tyre side give and kerbs are left out, so the real figure is lower.

## Ride at the frame

The chassis study counts fatigue as stress at 1 g times a ride in g rms. The matching number is the changing bending moment over the moment at rest. It was worked out with the house as a bending beam behind a truck, on a mix of good, fair and poor roads (57, 35 and 8% of travel), and converted to the 2.5 waves per second that study assumes. 88 km/h:

| Place | 2.0 Hz springs | 2.5 Hz springs |
| --- | --- | --- |
| Neck corner | 0.17 g | 0.20 g |
| Overlap of neck and rail | 0.17 to 0.19 g | 0.21 to 0.23 g |
| Rail over the front axle | 0.32 g (8.0 kNm at rest) | 0.30 g (10.3 kNm at rest) |

The overlap reaches its life limit at about 0.22 g. Not covered: potholes, shocks, rough local roads, and left and right wheels on different bumps. The road limits and travel shares come from search summaries of FHWA and BTS pages; the roughness inside each band is ASSUMED.

## The three trailers

`compare_cases.py`, 88 km/h, all at 5,670 kg, each with 270 kg of belongings. The two new trailers use the trailer study's item list. That list and the layout's list disagree about the present gooseneck: the layout's has the centre of mass 9 cm higher and 11% more yaw inertia, a third of it from the upper front wall. The present gooseneck runs with the layout's list, so the table gives the others with 9 cm and a matching inertia added. With their own lists they do better; see `results/compare_cases.txt`. The reviewer finds that this favours no type clearly, but the 9 cm is a guess for the bumper-pull.

Swing left is the worst of all trucks and four loading cases: as planned, all belongings at the rear wall, all at the front wall, and the hitch share two points lower. Varied, flat: 512 sets, worst loading case. Varied, 3D: 64 sets, belongings at the rear wall, lane change. Both with normal / soft springs.

| | Gooseneck now | 1 m shorter | Bumper-pull 8.0 m | Bumper-pull, tongue 0.5 m longer |
| --- | --- | --- | --- | --- |
| Axles, planned share | 5.85 m, 19.7% | 5.35 m, 19.1% | 6.66 m, 14% | 7.24 m, 14% |
| Swing left | 2.0% | 1.6% | 3.0% | 0.4% |
| Varied, flat model | 96 / 86% | 99 / 90% | 79 / 84% | 99 / 99% |
| Varied, 3D model | 95 / 88% | 100 / 94% | 72 / 67% | 97 / 97% |
| Wheel lifts, tightening turn | 0.57 g | 0.58 g | 0.60 g | 0.59 g |
| Hitch as planned, limit | 1,118, 1,191 kg | 1,083, 1,191 kg | 792, 907 kg | 791, 907 kg |
| Hitch, all belongings at the front wall | 1,251 kg | 1,202 kg | 973 kg | 957 kg |
| Belongings that may move there | 148 kg | 246 kg | 172 kg | 188 kg |

- All pass on sway. None may carry all its belongings at the front wall.
- The bumper-pull as drawn is the least forgiving. At 13% on the hitch it fails (7.8% left). At 15% it leaves 1.1%, and 93 / 96% of the flat model's sets pass.
- **A 0.5 m longer tongue makes the bumper-pull as steady as the goosenecks** (`bumper_ways.py`). It makes the trailer 10.4 m long overall. Its strength, weight and turning are not worked out; with a guessed 30 kg more the reviewer got 0.7% left and 97% passing. Axles 0.3 m further apart do little.
- **Spring bars** of a weight-distributing hitch are modelled as a steady couple without friction. If they give back half of the load taken off the truck's front axle, 14% leaves 1.9% instead of 2.9% with the belongings at the rear wall, and 85 / 92% pass. The table leaves them out.
- The 907 kg is a retailer's figure for such a hitch, not the maker's. The trailer study's list has the shorter gooseneck's upper front wall 2.45 m too far back; corrected here, it adds 23 kg to the hitch.
- An earlier comparison in `bumper_or_gooseneck.py` used DEC-020's weights. This one replaces it.

## 105 km/h

Dropped. With at least 19% on the hitch only 73 to 84% of the varied sets pass, and at 18% the worst case leaves 8.2%.

## Review and corrections

1. The first version called 105 km/h reachable. A separate reviewer found that the deck had been shortened twice and that the neck, deck shell and upper front wall sat too far back, so too little weight was over the truck.
2. A second reviewer checked the 88 km/h version. They found that the 3D model kept the tyres under the leaning body, which left out the weight that shifts: wheels lift at 0.56 g, not 0.63. They also found spring bars switched on in rows without them, the shorter gooseneck's front wall in the wrong place, and unread runs of the bumper-pull that hid failures.

Everything above is corrected and rerun. The reruns after the second review have not been reviewed again. They match the figures the reviewer got with their own correction where both exist (2.1 to 2.2% at 18%, 4.1% at 17%, 0.56 g).

## Limits

- Weights are listed, not weighed.
- Body roll, tyres and springs are simple models. Brakes in a turn were not rerun and still need their own study.

Files: `sim/towing/layout_final.py`, `layout_c.csv`, `ride.py`, `compare_cases.py`, `compare_cases.yaml`, `bumper_ways.py`, `results/layout_final_*`, `results/ride.*`, `tests/test_sway_88.py`.
