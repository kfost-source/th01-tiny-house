# Sway, balance, braking and ride of the shorter gooseneck at 88 km/h (SYS-001, SAF-04, SAF-30, SAF-31, VT-01, VT-05, supports DEC-020)

2026-12-24, tipping, wind, burst tyre and loose water added 2026-12-25. SIMULATED or CALCULATED from ASSUMED tyres, springs, brakes, trucks, drivers and places. Everything is still to be measured, and nothing here is a safety approval. The owner set 88 km/h (55 mph) as the limit and chose the gooseneck that is 1 m shorter. The 8.0 m bumper-pull with a 0.5 m longer tongue ran the same tests and is kept here only as the comparison behind that choice. Models, trucks, disturbances and the 5% limit are those of `../gate-1/gooseneck-sway.md`.

**Weights:** the interior's parts lists (aa778ef) with their chassis rows replaced by the parts of the trailer study (cbc1202), each at its own place (`make_lists.py`): 5,404 kg, filled to 5,670 kg (12,500 lb), 270 kg of belongings in it. **The battery box and what goes with it (361 kg) stand behind the wheels,** clear of the front door. The chassis is expected to gain about another 100 kg.

## Last check (2026-12-29): final frame, folding steps, solar on the roof only

`make_plan5.py` writes the list `layout_plan5.csv`, `plan5_check.py` runs it, results `plan5_*`. Frame with the final hangers and knees (gate2/hanger-reserve cb97d395), weights of the shared numbers' revision 34 (5,554 kg likely), folding steps lying inside, ground panels, crates' things and chairs out, outdoor units 60 mm toward the sun side, axles 5.61 m behind the pin. **Where this section and the older text below differ, this section counts.** CALCULATED (hitch) and SIMULATED (the rest) from ASSUMED tyres, springs, trucks and places.

**Do the tables still stand? Yes, every row, and the hitch scale range too; one wet braking case has no room left.** No row changes, nothing was raised. The last wind row keeps its 5 mph bends.

**Line for the loading page, unchanged: "The hitch scale must show 1,070 to 1,225 kg (2,360 to 2,700 lb), with the house level. Under or over: do not drive, move the load, weigh again. The whole house must weigh 5,670 kg (12,500 lb) or less."**

**Is moving load to the rear good? Yes, a little, for the hitch; for everything else it makes no difference that counts.** Two cases were run: as planned, and with 40 kg moved from room x 1,500 to 4,300. Interior's real list (gate2/plan-5-places 5fde5a52, 55 kg with two water canisters) takes 19.7 kg off the hitch and adds 208 kg m² of turning inertia; the case run here 20.0 and 203. So the case stands for the list (CALCULATED).

| Hitch, axles 5.61 m | As planned | 40 kg to the rear |
| --- | --- | --- |
| Heaviest house, 5,670 kg | **1,203 kg, 21.2%** (weight study 1,200; reader's own places 1,185) | **1,183 kg, 20.9%** |
| Likely house, 5,554 kg | 1,178 kg | 1,158 kg |
| Light house, 5,100 kg | 1,083 kg | 1,063 kg, **7 under the range** though its share of 20.8% is good |
| 25 kg of the belongings at the front wall by mistake / on the bed deck | 1,210 / 1,218 kg | 1,190 / 1,198 kg |
| All belongings at the front wall | 1,232 kg, **over** | 1,212 kg |
| Warning case, 5,951 kg, never a pass | 1,262 kg, **over**, and too heavy | 1,242 kg, **over** |

- **Read these as 20 kg either way.** The heaviest house has 22 kg to spare as planned, 42 with the load moved. A scale that shows 2% too much still turns a house built to plan away; the move cures that.
- **The older 1,222 kg was about 34 too high.** The nose wall was counted twice (22 kg) and the shell's middle was a rough one (12). The shell now stands in the list panel by panel.
- **Packing rule stays: nothing at the front wall or on the bed deck, belongings only in their marked places.** It is stricter than these sums need.

| Test, light 5,100 kg to heavy 5,670 kg | As planned | 40 kg to the rear |
| --- | --- | --- |
| Swing left at 55 mph, limit 5% | 0.5%; at 18% on the hitch, axles 20 mm either way, 2.2% | 0.6%; 2.2% |
| 1,024 sets of varied inputs, soft springs | planned house of 5,670 kg 100% pass; at 18% on the hitch 89% heavy, 86% light | 100%; 89%, 87% |
| Pull that lifts a wheel | 0.48 g as listed (56 mm off centre); bad case 0.45; several troubles 0.39 | the same |
| Water left over, 4 + 3 + 2 L, garden tanks open at 25 L | 4.6% at the lowest hitch the scale allows; at a true 18% the light house has 5.7%, which the 1,070 kg rules out | the same |
| The same tanks 2 degrees out of level (0.9 + 2 + 1.6 L) | 4.1% | the same |
| One wall in each garden tank | 1.4% at most, at any rate from 0.8 to 1.75 Hz | the same |
| Braking, wet: 30 mph in bends down to 130 m, 35 mph in a gentle one of 340 m; dry: 40 mph up to 0.15 g | in its lane in every case, also light and at 18%, **but one** (below) | the same |

**Wind, several troubles at once, light house, what the lightest wheel keeps** (gust 1.3 times the forecast, 2% slope, the worse of two places where the wind presses, side 22.0 m²). With the 40 kg moved every cell is within 1 point:

| Forecast gust | Straight | Bend | Street corner, 15 m |
| --- | --- | --- | --- |
| up to 6 m/s | 55 mph 30% | 40 mph 12% | 10 mph 41% |
| up to 8 | 50 mph 12% (7% at 18% on the hitch) | 30 mph 12% | 10 mph 26% |
| up to 9 | 45 mph 11% (8%) | 25 mph 9% | 10 mph 17%; at 12 m radius 7% |
| up to 10 | 40 mph 14% | 25 mph, 0.10 g 13% | 8 mph 22% |
| up to 12, only to shelter | 30 mph 15% | **10 mph, 0.10 g: 0%. So 5 mph** | 5 mph 19% |

At 5 mph a bend pulls no harder than the street corner in the same row.

**The one braking case on the edge:** wettest road (grip 0.35), 30 mph, bend of 130 m, all house brakes failed, 5,670 kg with only 18% on the hitch. It swings 0.56 m out of its line and the lane leaves just 0.56, so the program counts it as out; the last check had 0.55. As planned it is 0.51. The scale's least of 1,070 kg means 18.5% or more, which by the same slope is about 0.55 (CALCULATED). **So the 30 mph stands with no room at all in that case, and tighter wet bends need less.**

**Checked:** a separate reader summed the list again on their own and found no mistake that overturns it. Their open findings are in the list below. Nobody but the author has read the sway, wind, water and braking results of this run or this text. The towing tests pass; the full test suite was still running when this was pushed.

### Next tasks, for whoever picks this up

1. **House further off centre.** The bad cases stand 73 mm off, 17 more than the list. Run `tip` and `wind` with 90 mm (`BAD` and `MANY` in `plan5_check.py`); 40 kg carried across the house is enough for that. Until then nothing in the wind table may be raised.
2. **Drinking water on the road: in the house or in the truck?** Interior's list puts two canisters, 21.6 kg, in the rear corner; the shared numbers (revision 34) count that water in the truck. In the house it adds its weight and takes only 16 kg off the hitch instead of 20. **Settled with revision 35: it rides in the truck (SAF-43), the canisters are off interior's list; 11 kg of belongings moved to the rear stay on it.**
3. **Weights still to enter:** steps 7.5 kg, garden pipe 3.35, heat covers about 11. They change the hitch by a few kg; the limit of 5,670 kg is what they press on. Revision 35 carries the first two and brings the hitch to 1,166 kg likely, 1,185 at 5,670 (hand sum on the weight list). Then run `make_plan5.py` and `plan5_check.py hitch` again.
4. **Middle of the battery:** the shared numbers say room x 3,090, the plan's parts 3,233. That is 14 kg on the hitch. Electrical has to say which.
5. **Rough places:** bed door, deck parts and kitchen are spread over their budget lines. Partly they cancel; the reader's own places give 17 kg less on the hitch. Take them from the drawing.
6. **A light house may show less than 1,070 kg** with a good share. Then it is turned away for nothing, on the safe side. A rule by share needs the leftover-water runs again.
7. **Never run:** water swinging together with a wind gust; the trailer bouncing with walled tanks; burst tyre, sway help and long life with this house; the 5,951 kg house in wind.
8. **30 mph on a wet road in a 130 m bend** has no room with all house brakes failed. Run 25 mph and bends between 130 and 180 m, then decide whether the row gets stricter.
9. **Measure first of all:** side stiffness of the trailer's tyres, the most likely number to change the sway result, then the real weights and the hitch on a scale.

## Answers (older house, 5.67 m)

1. **The gooseneck passes every sway case at 88 km/h.** The worst leaves 1.8% of the swing; the limit is 5%.
2. **Axles 5.66 to 5.67 m behind the pin.** Fix them only after weighing.
3. **The balance is tight.** The hitch must show at least 18.8% of the house and at most 1,225 kg (2,700 lb) on the scale. **The upper figure is for planning and not proven:** the foot of the riser is being repaired. At most half the belongings at one end wall (withdrawn for the front wall, see the last check).
4. **30 to 35 mph on a wet road is a rule people must follow, not something the trailer guarantees.** 35 mph on straights, 30 mph in bends.
5. **SAF-04 is not fully met, dry or wet.** At 88 km/h in the 0.18 g bend on a dry road the pair stays in its lane with all brakes working, and barely with one axle failed. It leaves the lane if one inner wheel's brake or all house brakes fail, and on a wet road even with all brakes.
6. **House brakes need anti-lock on every wheel.** Wheels that lock on a wet road swing the house out.
7. **SAF-30 is unmet.** A house wheel lifts at 0.48 to 0.50 g of steady side pull, 0.43 g in the bad case, 0.37 g with several troubles at once, and then the house tips. In the bad case a 14 m/s side gust at 88 km/h leaves 4% on the lightest wheel and 16 m/s lifts it; the rule asks for 20 m/s. So there is a wind table for driving.
8. **SAF-31 is still to be shown to be met.** After a burst tyre the house stays in its lane only if the burst wheel keeps little of its load, or if the driver brakes.
9. **Open clash:** the battery box behind the wheels stands where the parts list has the diesel heater. Moving the heater to the battery's old place shifts the centre of mass about 1 cm forward.

## Rules

**For the driver**

- At most 88 km/h (55 mph).
- **Dry bends:** where a yellow sign shows a speed, drive 10 mph under it, and never over 64 km/h (40 mph). Braking alone would allow 72 km/h (45 mph); a light wind with a sloping road does not.
- **Wet roads:** 56 km/h (35 mph), and 48 km/h (30 mph) in every bend, or 10 mph under the yellow sign if that is less. Slower still in very tight bends: nothing under a 130 m radius was run.
- **Packing:** nothing at the front wall or on the bed deck, belongings only in their marked places. Waste and drinking tanks empty, garden storage tanks at 25 L.
- **Weigh the hitch after every loading change,** with the house level: 1,070 to 1,225 kg on the scale, and the whole house at most 5,670 kg. 1 degree of slope changes it by about 20 kg.
- **Wind:** the table under "Side wind".
- **Brake, do not swerve.** Wheels off the road edge: foot off, do not jerk back, return slowly where the edge is low.
- If the house's anti-lock fails: house brakes set to 0.2 g, wet-road speeds, brake gently.

**For whoever takes weight out or moves it** (`balance_rule.py`, CALCULATED, axles at 5.67 m, 5,670 kg)

| Belongings | Centre of mass as planned may lie, behind the pin | Room forward / back |
| --- | --- | --- |
| **At most half at one end wall** | **4.49 to 4.61 m** | **5 / 7 cm** |
| In their planned places | 4.42 to 4.65 m | 12 / 10 cm |

All belongings at one end wall no longer fits at 5,670 kg. The plan has it at 4.545 m, with 1,125 kg (19.8%) on the hitch. For the first row:

There are two budgets: **share** (never under 18%), 400 kg m, and **load** (never over 1,250 kg), 330 kg m. x is the part's place in metres behind the pin; in room coordinates take 2.44 m off.

| Part | Uses up share | Uses up load |
| --- | --- | --- |
| Taken out ahead of 4.65 m | kg × (4.65 - x) | nothing |
| Taken out between 4.65 and 5.67 m | nothing | nothing |
| Taken out behind the axles | nothing | kg × (x - 5.67) |
| **Added ahead of 4.65 m** | nothing | kg × (5.67 - x) |
| **Added between 4.65 and 5.67 m** | **kg × (x - 4.65)** | **kg × (5.67 - x)** |
| Added behind the axles | kg × (x - 4.65) | nothing |

- Add up all changes in each column. Moving a part is taking it out and adding it. An added part also counts toward the 5,670 kg.
- **The first version said that a part between 4.65 m and the axles never harms. That was wrong for adding:** 100 kg at 5.0 m put 12 kg more on the hitch and lower the share.
- **Do not spend these budgets yet.** The project's lists put the frame's weight in different places, and the plan's centre lies between 4.45 and 4.61 m depending on the list (second reading, `reports/gate-2/sway-second-reading.md`). No axle place is settled until there is one list.
- Water: with the waste and greywater tanks forgotten full the share stays 20.0%. All fresh and garden water puts the house over 5,670 kg.

The table uses 1,250 kg of true load, which a scale with 2% error may show as 1,225 kg. `weight_error.py`, `compare_cases.py` and `layout_final.py hitch` are older runs with 1,276 kg.

**Hitch, CALCULATED** (`hitch_window.py`, `packing.py`): with the owner's mild weight plan the house weighs about 5,373 kg and the hitch carries 1,081 kg (20.1%); with 135 kg moved to the rear or front wall 1,048 or 1,147 kg. At 5,670 kg it is 1,125 kg, 1,092 and 1,191 kg. **The axle place depends on the battery place.** For the packing rule at 4,950, 5,373 and 5,670 kg:

| Battery | Axles behind the pin | Swing left, worst | Wheel lifts, 4,950 / 5,670 kg, house exactly centred** |
| --- | --- | --- | --- |
| Behind the wheels, as listed | 5.64 to 5.71 m | 1.1% | 0.50 / 0.52 g |
| Two carts, 410 kg, 1.615 m behind the front wall | 5.41 to 5.47 m | 1.2% | 0.50 / 0.52 g |
| The same at 1.27 m | 5.37 to 5.44 m | 1.4% | 0.50 / 0.52 g |
| Lead batteries, 300 kg, behind the wheels | 5.63 to 5.71 m | 1.3% | 0.50 / 0.52 g |
| One flat pack, 412 kg, ahead of the axles | 5.43 to 5.50 m | 1.7%* | 0.50 / 0.52 g |
| Two trays of 210 kg, between the axles and behind them | 5.59 to 5.67 m | 1.5%* | 0.50 / 0.52 g |

\* With all belongings at the rear wall. **A battery low in the floor brings nothing against tipping over today's place,** which has its middle just as low, 0.50 m above the road (`tipping.py floor`).

\** **The real house is 24 mm off centre and lifts at 0.48 to 0.50 g.** These figures only compare the places.

All but the first are study cases (`tipping.py carts`, `floor`), not decisions.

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
| Wheel lifts, tightening turn, stiff tyres (too mild, see Tipping) | 0.57 g | 0.61 g |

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

**Stop from 20 mph on a dry road** (12.2 m allowed): 6.2 m with house brakes at 0.4 g, 9.9 m without house brakes. Both assume full force at once. That leaves 0.67 and 0.26 s for the brakes to build up, so the second is still to be shown to be met.

**Straight wet road, grip 0.2 under one side and 0.4 under the other** (older run: axles 5.50 m, battery in its old place): full braking takes the pair out of its lane even at 56 km/h with everything working (0.63 m). Gentle braking (0.15 g) keeps it in at 72 km/h and below, in 130 m or more from 72 km/h. How weak house brakes behave there depends on how the truck's anti-lock treats its front wheels, so no rule rests on it.

Not covered: brakes that fade or build up slowly, downhill, bumps, a truck with stability control, drivers outside the three tried. `brake_turn`, `brake_margins`, `brake_straight` and `brake_wet` are older runs with the axles at 5.50 m, the battery in its old place and, except `brake_wet_low`, slightly older lists.

**One dead brake in a bend, what the controller could do** (`brake_turn.py`, `dead_wheel`; stop from 88 km/h, 0.18 g, worst driver). With no answer the pair leaves its lane by a little (0.63 m, 65 m to stop).

| Dead inner brake | Furthest from the line | Stop |
| --- | --- | --- |
| Outer brake of that axle let go | 0.54 m | 77 m |
| **Outer brake of that axle halved, other inner wheel braked harder** | **0.54 m** | **69 m** |
| Other inner wheel braked harder, nothing let go | 0.60 m | 64 m |

- With a dead **outer** brake it is best to do nothing: letting go worsens both path and stop (reviewer's runs).
- An answer 0.5 s late hardly matters. If the controller cannot tell the sides apart: warn the driver only.
- At 0.20 g none of the answers keeps the lane at 88 km/h. The bend speeds do most of the work.

## Tipping (SAF-30)

`tipping.py`: 3D model with springs, tyres that give (600 kN/m upwards, 45 mm sideways, ASSUMED) and a ball that holds no roll. The older 0.57 g left out the tyres and is withdrawn.

| House | Wheel lifts, steady pull | Reviewer's own sum |
| --- | --- | --- |
| 4,950 kg | 0.48 g | 0.48 g |
| 5,373 kg | 0.49 g | 0.49 g |
| 5,670 kg | 0.50 g | 0.50 g |
| Bad case: 4,950 kg, 70 mm off centre, 50 mm higher | 0.43 g | 0.44 g without the 50 mm |

- **In a steady bend lifting and tipping are the same.** The model tips 0.03 g later, but that is delay and no reserve.
- **Swerve at 88 km/h:** 0.34 g leaves 15 to 19% on the lightest wheel, 0.42 g lifts it, a sharper one tips the house.
- **In a 0.15 g bend at 72 km/h** a swerve up to 0.30 g in all leaves 29 to 31%. At the posted speed (0.21 g) one up to 0.41 g leaves 3 to 7%.
- **Outer wheels off the road edge in that bend:** the inner wheels keep 48% with a 50 mm drop, 28% with 100 mm, 8% with 150 mm. Not in the model: scrubbing along the edge, climbing back, a soft shoulder. **A side slope of 1 in 4 adds enough to bring the house close to tipping** (about 0.45 g, reviewer's hand sum).

| Change, 5,373 kg | Lifting pull |
| --- | --- |
| Track 165 mm wider, the most within 2.42 m | + 0.06 g |
| Track 100 mm wider | + 0.04 g |
| Springs from 2.0 to about 2.6 Hz | + 0.03 g |
| Centred, or centre of mass 50 mm lower | + 0.02 g each |
| Springs at 1.4 Hz with the tyres | - 0.05 g |

## Side wind (SAF-30)

`side_wind.py`, `wind_steps.py`: side force and lift measured on a small lorry (SOURCED: Araya Reyes and others, 2026, J. Wind Eng. Ind. Aerodyn. 277, 106578, tables A.7 and A.8, scaled to 21.0 m² of side and 15.3 m² of roof; above 40 degrees carried on, ASSUMED). Gust up in 0.5 s, held 4 s, pushing outward in a bend of 0.15 g, steering held still, worst of four directions (20 degrees from ahead). Several troubles: the bad case with springs at 1.4 Hz and a quarter more wind force.

**Rule for driving, provisional.** These are the steps of a second person who checked the runs. The author's looser table left no room for a gust stronger than the forecast.

| Forecast gust | Straight, at most | Bends, at most* | Street corners | Lightest wheel keeps: straight / bend |
| --- | --- | --- | --- | --- |
| Up to 6 m/s (13 mph) | 55 mph | 40 mph | 10 mph | 26 / 8% |
| 6 to 8 m/s (18 mph) | 50 mph | 30 mph | 10 mph | 8 / 8% |
| 8 to 9 m/s (20 mph) | 45 mph | 25 mph | 10 mph | 8 / 8% |
| 9 to 10 m/s (22 mph) | 40 mph | 25 mph and 15 mph under the sign (0.10 g) | 8 mph | 12 / 14% |
| 10 to 12 m/s (27 mph), only to reach shelter | 30 mph | **5 mph** | **5 mph** | 13% / 17% (frozen house; at 10 mph and 0.10 g nothing is left) |
| Over 12 m/s | do not tow | | | |

The figures stack: several troubles at once, a gust 1.3 times the forecast, and a road that slopes 2% the wrong way, on straights too (`wind_steps.py slope`; `wind_rule` holds the older, looser bends). About 3% more slope would use up the rows with 8%. \* Also always 10 mph under the yellow sign; at a sign of 15 mph drive 5. The higher of forecast and measured gust counts. The factor 1.3 is ASSUMED and has no source yet.

- **Do not set off** when gusts over 10 m/s (22 mph) are forecast. **On bridges, high banks and passes** drive by the next stricter row.
- **A bend without a sign: at least 10 mph under the legal limit, and never over the row's bend speed.** That speed alone falls short in a tight bend: 40 mph at 0.21 g in the first row leaves nothing. 0.15 g is a radius of 217, 122 and 85 m at 40, 30 and 25 mph.
- **Street corners tip the house in the last row at 10 mph:** 15 m of radius is 0.136 g, and with several troubles the model rolls over; at 8 mph 6% is left. In the 10 m/s row it is 9% at 10 mph and 23% at 8 (reviewer's runs).
- **Not covered:** two full gusts in step, and a lorry passing at the same time.
- **What helps** (`side_wind_aids`): weight in the middle and a wider track. The track 165 mm wider with centred weight is worth about 2 m/s. 100 kg moved lower, 100 kg of ballast or a full low tank bring half a metre per second at most.
- **Lane:** a slow driver can leave the lane before a wheel lifts: 1.34 m off the line at 55 mph in 9 m/s, a middle one 0.49 m, with 0.55 m of room (reviewer's runs).
- **The hand sum in test IT-47** takes about 35% more side force in its middle case and a smaller factor for the sudden gust, and looks at a straight road only. It leads to nearly the same steps.

**Wider track and the proposed tyre** (`tipping.py tracks`, battery as two trays of 220 kg, axles 5.67 m). That the 215/75R17.5 gives 30 mm sideways instead of 45 is ASSUMED:

| Track, tyre | Wheel lifts, 5,373 kg / bad case | Gust that lifts it, bad case, 55 mph straight / 45 mph in 0.15 g |
| --- | --- | --- |
| 2.02 m, as today | 0.494 / 0.429 g | 15 / 13 m/s |
| 2.02 m, new tyre | 0.510 / 0.445 g | 15 / 14 m/s |
| 2.16 m, as today | 0.546 / 0.479 g | 16 / 15 m/s |
| 2.16 m, new tyre | 0.562 / 0.495 g | 17 / 15 m/s |
| 2.185 m, new tyre | 0.572 / 0.503 g | 17 / 15 m/s |

SAF-30 asks for 20 m/s and stays unmet with all of them.

## A tyre bursts (SAF-31)

`burst_tyre.py`, 5,670 kg, three drivers, room 0.55 m. How much load a burst wheel keeps depends on the axles: about 20% with separate torsion axles, up to all of it with leaf springs and an equalizer (reviewer's judgement, ASSUMED). Furthest from the line, m, dragging / wheel locked:

| No wind | Keeps 20% | 50% | 100% |
| --- | --- | --- | --- |
| 88 km/h straight, rolling on | 0.15 / 0.39 | 0.36 / **0.90** | **0.66 / 1.58** |
| 88 km/h straight, hard stop | 0.36 / 0.20 | 0.21 / 0.31 | 0.21 / **0.59** |
| 72 km/h, 0.15 g, rolling on | 0.34 / 0.53 | **0.56 / 1.19** | **1.05 / 2.14** |
| 72 km/h, 0.15 g, hard stop | 0.30 / 0.28 | 0.29 / 0.26 | 0.32 / 0.24 |

- **Braking helps, rolling on does not.** A gentle stop in a bend leaves the lane even with four good tyres, because the driver model keeps the steering of the bend while the speed falls. So nothing is claimed for it.
- **In side wind** the model leaves the lane in most runs from 8 m/s, with and without a burst.
- **The tyre beside it** then carries 1.88 times its load on a straight road and 2.41 times in a 0.15 g bend: 2,170 and 2,780 kg. That is 150 and 192% of range F (1,449 kg), 117 and 150% of range G (1,851 kg, from memory, to be checked in a maker's table). Range G is recommended, and it too is overloaded: slow down at once, stop, do not drive on.
- Not covered: the corner sinking, the neighbour bursting too, parts of the tyre hitting the house.

## When the house swings

`sway_help.py`: 5,373 kg, soft springs, a hard swerve (about 0.34 g at 88 km/h). The driver acts 2.5 s after the swerve begins, hands still or steering back to the line. Degrees still swinging 5 to 7 s later, hands still / middle / quick driver:

| Case | Foot off | Lever, middle | Lever, hard | Foot brake, hard |
| --- | --- | --- | --- | --- |
| Loaded right, 18% on the hitch | 0.30 / 0.40 / **1.78** | 0.11 / 0.10 / 0.15 | 0.01 / 0.10 / 0.06 | 0 / 0 / 0 |
| True 18%, 6% downhill, 88 km/h | 0.46 / 0.48 / **2.68** | 0.17 / 0.10 / 0.19 | 0.02 / 0.08 / 0.09 | 0 / 0 / 0 |
| Loaded wrong, 14% | 1.60 / 1.78 / **3.55** | 0.28 / 0.24 / 0.16 | 0.02 / 0.09 / 0.05 | 0 / 0 / 0, a wheel lifts |
| Loaded wrong, 14%, wet | 4.41 / 1.73 / 0.29 | 0.53 / 0.24 / 0.88 | 0.19 / **6.50 / 7.93** | 0.08 / **folds / folds** |
| Loaded wrong, 14%, 105 km/h downhill | **swings on or folds** | 2.1 / 4.9 / **22.8** | 2.8 / 2.4 / 2.6, wheels lift | 2.4 / 1.6 / 1.6, wheels lift |

- **Quick steering against the swing feeds it. The house brakes calm it.** In the wet, hard braking without anti-lock makes the house slide.
- **Text for the driver:** "Don't steer against the swing. Grip the wheel firmly and make only small, slow movements to stay on the road. Foot off the pedal. On a straight road, pull the trailer brake lever firmly until the swing stops. In the wet pull it only gently. No lever on ice, and let go of it if the house slides sideways."
- **The edge of what the scale still allows** (true 18%, shown 18.8%) is the second row: every driver's swing calms and the lightest wheel keeps at least 11% with foot off, 2% with hard braking. After a mild swerve it keeps 42% or more.

## Loose water

`garden_water.py`: one mass of water moves sideways in the 3D model at the rate and share of the first wave (CALCULATED), with 1% damping, which is probably harsh. Tank places from the plumbing design (af72790, in review there). 5,670 kg, 88 km/h, worst truck and loading:

| Water aboard | Swing left, limit 5% |
| --- | --- |
| Garden storage tanks at 25 L, roots wet, 33 kg in all | 2.6% |
| Front waste tank, two walls: full / half / a quarter / a sixth | 4.1 / 3.5 / **5.6** / 4.6% |
| Rear waste tank, two walls: full / half / a quarter / a sixth | 1.4 / 3.6 / **8.1** / 3.7% |
| Drinking tank, no inner walls: full / half / a quarter / a sixth | 1.3 / 1.2 / **6.4** / **5.1%** |
| Earlier waste tanks with one wall, half full: front / rear | **12.8 / 9.5%** |
| **Rear waste tank, blocked hole, believed empty: 18 / 40 L** | **8.6** / 1.8% |
| **Front waste tank, blocked hole, believed empty: 18 / 40 L** | 3.4 / **5.9%** |
| With four walls in each waste tank, 5 to 40 L | at most 3.3% |
| Drinking tank with its step, 50 L: no wall / a wall at the step | **7.0** / 1.1% |
| **30 L in the drinking tank** | **5.9%** |
| Garden tanks at 25 L and drinking + front + rear tank with 0 / 4 / 9 / 16 L, planned share 20% | 2.9 / 3.4 / 4.1 / 5.0% |
| The same at 18% true, the least a wrong scale lets through | 3.5 / 3.9 / 4.7 / **5.6%** |

- **"Dry" in numbers: at most 4 L in the drinking tank, 3 L in the front and 2 L in the rear waste tank; aim for 2, 1 and 1** (`garden_water.py dry`; all of it and the garden water swinging together at the worst rate, rear tank at its new place ahead of the axles). The 8, 5 and 3 L of an earlier version are withdrawn. Plumbing's leftovers of 7.7, 4.7 and 2.6 L are too much, so the drains need a lower point or the house must stand level.
- **The garden water alone uses 3.5 of the 5%.** One wall across the middle of each garden tank would lift its rate from 0.54 to about 1.0 per second (CALCULATED) and win back most of it. Proposal, still to be run.
- **More inner walls bring every forgotten case under 5%** (four in each waste tank, one at the step of the drinking tank; plumbing's proposal and rates).
- **Little water is worse than much:** at a quarter full it swings at the house's own rate of about 0.5 Hz. So "nearly empty" is not empty: drain the waste and drinking tanks fully before driving.
- **Four walls in each waste tank are recommended** for the day somebody forgets or a gauge lies. They do not replace emptying.
- **A forgotten half-full drinking tank in wind** (light house, 70 mm off centre, 88 km/h, 8 m/s gust from the worst direction, one evasive move): the lightest wheel keeps 53% with no move, 16% after a 0.17 g move and 6% after 0.24 g; at 0.34 g the house tips. **Without the water it is the same within 1%.** Wind and swerve decide here, not the water. The water moves at the height of the house's centre of mass (ASSUMED).
- The full drinking tank adds 200 kg: weigh again, it may break the 5,670 kg limit.
- **With the owner's weight plan (5,373 kg), half full:** swing left 1.3% instead of 0.5%, and a wheel lifts at the same 0.49 g.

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
5. They checked the battery runs: weight moved once and with its inertia. They found the clash with the heater and widened the slow-bend rule. 
6. A fifth reviewer checked the hitch figures. Belongings had been moved from the wrong place, drinking water was missing and people were counted twice in the truck. Fixed.
7. A sixth found that **the truck was blown the wrong way in all wind runs** (a missing sign), which made the wind look too strong. Fixed, and every wind run repeated. They worked out the tipping pull on their own and agreed, and showed that the figures for wheels off the road edge had been misread.
8. The same reviewer found the burst tyre's 20% too mild, the comparison of drivers in a sway unfair, and a better answer to a dead brake. All taken over.
9. A second person checked the corrected wind runs with their own model, written before reading the results. Force, signs and the worst direction hold. **The author's wind table was too loose:** no allowance for a gust above the forecast. Their stricter steps became the rule.
10. A third reading with hand sums (`reports/gate-2/sway-second-reading.md`) found the balance rule wrong for added parts, too little left in three wind rows once the road slopes, no reserve for leftover water, and lifting figures that held only for a centred house. All changed here.
11. A separate reader ran the corrected wind table (120 runs). It holds up to 10 m/s, straight and in bends, and the added 0.02 g is a fair stand-in for the slope, within 0.6 points. The shelter row, street corners and bends without a sign were too fast and are slower now.
12. **A separate reader checked the run of 2026-12-25** with their own sums and runs. The list, hitch and wind cells hold. They found the old front-wall packing rule over the limit, the side of the house 1 m² too small, the wind pressing too far forward for bends, a water sweep that stopped above the worst rate, and the light house further off centre. All taken over and run again. The second run and this text still need a second reading.
13. **Another reader checked the list of 2026-12-29** and summed the hitch on their own: 1,185 to 1,203 kg at 5,670 kg against 1,203. They asked for runs further off centre, a settled battery middle and better places for four budget lines: next tasks 1, 4 and 5 of the last check.

**Review still due:** the balance rule's kg m figures, the packing sum, the battery study cases, the runs on leftover water, track and tyre, and this text.

## Limits

- Weights are listed, still to be weighed, and the chassis will still change.
- Tyre give, load on a burst wheel and the driver models are ASSUMED.
- Body roll, tyres, springs, brakes and drivers are simple models.
- Nothing published was found for the side stiffness of a trailer tyre of this size. It is the guess most likely to change the sway result.

Files: `sim/towing/make_lists.py`, `layout_short.csv`, `layout_ball.csv`, `layout_final.py`, `compare_cases.py`, `compare_cases.yaml`, `balance_rule.py`, `brake_turn.py`, `weight_error.py`, `ride.py`, `hitch_window.py`, `packing.py`, `tipping.py`, `plan5_check.py`, `layout_plan5.csv`, `side_wind.py`, `wind_steps.py`, `burst_tyre.py`, `sway_help.py`, `garden_water.py`, `results/layout_short_*`, `results/compare_*`, `results/balance_rule.*`, `results/brake_*`, `results/weight_error.*`, `results/ride.*`, `results/hitch_*`, `results/packing.*`, `results/tipping*`, `results/side_wind*`, `results/wind_steps.*`, `results/burst_tyre.*`, `results/sway_help.*`, `results/water_*`, `tests/test_sway_88.py`.
