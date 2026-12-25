# Weight savings

> 2026-12-24, after this report: the backup heater and kitchen duct (DEC-017) added 29 kg and the new axle mount and tyres (DEC-018) 59 kg. The likely weight is now 4,368 kg, 286 kg short, with 1,041 lb on the hitch. The tables below are from before.

**Question:** where can about 350 kg come from, so that the house keeps 10% under its 4,536 kg cap (SYS-001)?
**Answer: only about 238 kg was found, and the need grew.** The sized chassis (DEC-015) is 86 kg heavier than its budget, so the house stood at 4,518 kg. With the savings it is **4,280 kg (9,436 lb), a margin of 5.6%, 198 kg short**. The likely weight stays under the 10,000 lb cap, but the odds of keeping 10% are only 0 to 11%. The one big step left is to let the truck carry the ground panels, and that needs the owner's yes. CALCULATED from mostly ASSUMED weights; everything is still to be weighed. The numbers are in `params/th01.yaml`, revision 6.

## Where the weight comes from

| Change | Now, kg | Then, likely (low to high) | Saves | What it costs |
| --- | --- | --- | --- | --- |
| **Different parts or methods** | | | **96** | |
| Root trays on a thin film of nutrient water, with 3 cm of fired clay for potatoes, instead of 10 to 15 cm of wet mix | 85 | 35 (20 to 55) | 50 | No water in reserve: a stopped pump harms plants soon, also on the road. Lamps need a dark night. Harvest unproven |
| Floor: 20 mm of firmer foam under a 3.0 mm skin, instead of a 4.2 mm skin | | -26 (-39 to 0) | 26 | One more glue line |
| Lighter backing on the eight ground panels | 130 | 110 (100 to 130) | 20 | Must be checked for wind |
| **Parts counted instead of guessed** | | | **97** | |
| Interior, with honeycomb board | 380 | 326 (255 to 430) | 54 | Board edges and fixings need care |
| Water system, greywater treatment left out for now | 190 | 156 (125 to 200) | 34 | No reuse of greywater, about 5 L/day. DEC-007 already assumed none |
| Power electronics and wiring | 140 | 116 (95 to 150) | 24 | None known |
| Climate machines | 150 | 132 (115 to 170) | 18 | None known |
| Bathroom | 110 | 92 (78 to 112) | 18 | None known |
| Automation | 45 | 35 (25 to 50) | 10 | None known |
| **Windows and door** | 280 | **341** (270 to 400) | **-61** | The budget was too low, see below |
| **Used differently on the road** | | | **45** | |
| Travel with 30 L of drinking and 25 L of garden water instead of 100 L | 100 | 55 | 45 | The 200 L tank is filled on arrival. 30 L is nearly four days of drinking and cooking, but not of showers |
| **Sum** | | | **238** | |

Every parts list is in `sim/weight/savings.yaml`. SOURCED: inverter 24 kg ([EG4](https://eg4electronics.com/categories/inverters/eg4-6000xp-all-in-one-off-grid-inverter/)), fridge 27 kg ([Dometic](https://www.dometic.com/en/product/dometic-nrx-130c-9620017097)), dehumidifier 25 kg (DEC-007), panels 7.3 kg each (roof plan). All other weights are ASSUMED. "Counted" does not make anything lighter: it replaces a first guess with a list.

## What it adds up to

| | Likely weight | Margin | Average expected | 10 to 90% range |
| --- | --- | --- | --- | --- |
| Before this study, with the sized chassis | 4,518 kg | 0.4% | 4,590 | 4,369 to 4,815 |
| Different parts | 4,422 | 2.5% | 4,505 | 4,293 to 4,726 |
| And parts counted | 4,325 | 4.7% | 4,435 | 4,120 to 4,758 |
| **And less travel water** | **4,280** | **5.6%** | **4,390** | **4,075 to 4,716** |

The average is higher because surprises are mostly upward. Odds of keeping 10%: **0 to 11%**. Odds of staying under the cap: **73 to 94%**. In each pair, one assumes the errors are independent and the other that they half lean the same way. They cover only the ranges listed in the files, themselves ASSUMED, so real odds may be worse. The chassis range is 613 to 895 kg (DEC-015).

**Water can break the cap and the hitch limit.** Axles at 5.62 m:

| Tanks on the road | Weight | On the hitch (limit 1,100 lb) |
| --- | --- | --- |
| As planned: 30 L drinking, 25 L garden | 4,280 kg | 1,060 lb |
| Garden tanks full, 155 L | 4,410 kg, under the cap | **1,123 lb** |
| Drinking tank full | 4,450 kg | 1,071 lb |
| Both full | **4,580 kg** | **1,140 lb** |
| Every tank full | **4,805 kg, 269 over** | **1,133 lb** |

The hitch limit is reached with 110 L in the garden tanks while the weight still looks fine. Garden water on the road stays at 25 L. The departure check must read the tank levels and the hitch load, not only the weight.

## What would close the gap

Starting from 4,280 kg, 198 kg short:

| Step | Saves | Likely then | Odds of 10% | Cost |
| --- | --- | --- | --- | --- |
| **The truck carries the ground panels, anchors and rack** | **133 kg** | 4,147 kg, 8.6% | 3 to 26% | Puts 293 lb on the truck, about 1,350 lb with the tongue, before people. A 2,054 mm panel is longer than some truck beds. **It bends the rule "10,000 lb with everything aboard"** |
| That, a dry separating toilet, and 1 m² less glass on the far side and rear | 182 kg | 4,098 kg, 9.7% | 10 to 33% | Also a daily habit, some light and view. NFPA 1192 is UNREAD |
| Six ground panels, dry toilet, 1 m² less glass, walls 100 mm lower | 99 kg | 4,181 kg, 7.8% | 1 to 21% | 15% of the solar power, so less food; light; headroom |

**The owner's settled choices were not touched.** For the record, the small dosing machine that is still to be chosen in DEC-002 would save about 128 kg.

**Recommendation:** let the truck carry the ground panels, if the owner agrees: it is the only big step that costs no food, light or safety equipment. The last 65 kg would then still be missing. An earlier version hoped for 50 kg from the chassis. That is not there: its spare wheel is already in the truck, and no lighter axle or jack was found. The 10% is owed at the preliminary design gate, not today.

## What was looked at and dropped

- **Two large battery packs.** They would save about 51 kg: 110 kg each for 14.3 kWh ([Epever](https://www.epever.com/wp-content/uploads/2025/04/LFP14.33KWH51.2V-P65F1-EN.pdf)). But two hold 28.7 kWh, under the 30 asked, and the sheet lists no battery safety test beyond transport.
- **Root mist, the lightest garden.** NASA's potato report found that steady mist stops tubers from forming.
- **One set of anchors for house and panels.** Dropped after the review. If the panels pull an anchor out, the house loses its hold too. The house tie-downs stay at 20 kg and may need more.
- **Fire barrier, alarms, tie-downs, window ladder.** Not cut. They are there for people.
- **Cargo of 270 kg, 6 m² garden, dosing machine, skylight, width, length.** Not touched.

## Windows are heavier than budgeted

The brief asks for 0.9 W/m²K or better. [One vacuum glass](https://www.agc-yourglass.com/sites/default/files/technical_documents/original/Datasheet_Fineo_0920_EN.pdf) reaches 0.7 at 6.7 mm, with 0.62 solar gain (SOURCED). Its sheet offers laminated safety glass but no weight. With one laminated pane about 24.5 kg/m² is ASSUMED, against about 17 plain. Common triple glass is about 30 kg/m² (from a search listing, not opened). Whether plain vacuum glass is acceptable on the road is open. If it is, this line falls by about 53 kg.

## The garden trays

[NASA report CR-177646](https://ntrs.nasa.gov/api/citations/19950005536/downloads/19950005536.pdf), pages 13 to 17 (SOURCED), compared three ways to grow potatoes, three plants each. The two light periods were separate trials, harvested after 66 and 54 days:

| Tuber dry weight, g per plant | 12 hours of light | 24 hours of light |
| --- | --- | --- |
| Deep pot of peat mix | 165 | 165 |
| Film with 1 cm of fired clay | 213 | 30 |
| Film alone | 83 | 29 |

So a clay layer is needed and so is a dark night. The report's usual layer is 2 to 4 cm, so 3 cm is counted here. Some shoot tips died and some tubers cracked even with clay. Sweet potatoes have grown on film alone, up to 1,790 g a plant ([NASA](https://ntrs.nasa.gov/citations/19910022468)). The trays need a 5 degree slope, which is 70 mm over their 0.8 m depth. The grow trial must show this before the weight is counted as won.

## The floor

CalculiX, the wall study's foot test: 1,000 N on 50 x 50 mm, limits with a factor of 1.5 (SIMULATED, `sim/weight/floor_fe.py`).

| Inside skin and top foam | Share of the foam limit used | Weight |
| --- | --- | --- |
| 4.2 mm, no firm foam (today) | 0.97 | 0 |
| 2.0 mm, no firm foam | 2.07, fails | -68 kg |
| 2.0 mm, 20 mm firm | 1.12, fails | -57 kg |
| 2.6 mm, 20 mm firm | 0.99, no reserve | -39 kg |
| **3.0 mm, 20 mm firm** | **0.90** | **-26 kg** |

Hand check: 1.2 mm less skin at 1,900 kg/m³ over 16.2 m² is 37 kg; the firmer foam adds 5 and the glue 6. Today's case gives 0.155 MPa, the same as the wall study. A coarser mesh changes the pressure by under 3%. By the wall study's strip formula (CALCULATED) the 3 g road load uses only 0.38 of the limit with 1.7 m between cross members, which matters because the boxes under the floor leave no room for some of them.

**The dosing machine needs spreader plates or a base frame with either floor.** At 3 g each of its four feet presses with about 1,195 N. On a 50 x 50 mm patch that is 1.16 of the limit today and 1.08 with the new floor. The glue line between the two foams and fatigue are untested.

## Towing

Same models and limits as the layout study: 5% of the swing left at most, worst of a sudden turn, a gust and a passing truck (SIMULATED). The house keeps the ground panels aboard.

| At 4,280 kg | Tongue load | Swing left at 105 km/h | At 88 km/h |
| --- | --- | --- | --- |
| **As planned, 1,060 lb, axles 5.62 m behind the ball** | 1,060 lb, 11.2% | 3.6% | 0.8% |
| 10% of cargo at the front wall | 1,099 lb, 11.7% | 2.8% | 0.6% |
| 10% of cargo at the rear wall | 1,037 lb, 11.0% | 4.7% | 1.0% |
| Waste tank full | 1,021 lb, 10.6% | **5.7%, fails** | 1.2% |
| Cargo moved to the rear until the tongue reads 10% | 944 lb, 10.0% | **14%, fails** | 2.6% |
| Planned at 1,090 lb instead, axles 5.65 m | 1,090 lb, 11.6% | 2.7% | 0.6% |
| The same, 10% of cargo at the front wall | **1,129 lb, over the limit** | 2.1% | 0.5% |
| The same, waste tank full | 1,052 lb, 10.9% | 4.3% | 0.9% |
| At the full 4,536 kg, as planned, axles 5.58 m | 1,060 lb, 10.6% | **6.7%, fails** | 1.3% |
| At 4,536 kg, cargo to the rear until 10% | 1,000 lb, 10.0% | **13%, fails** | 3.0% |

**Tongue load: 1,060 lb.** The old rule of 11.8% would give 1,113 lb at this weight, over the 1,100 lb limit. Planning for 1,090 lb is steadier at 105 km/h, but a little cargo at the front breaks the hitch limit. With 1,060 lb that case lands right at the limit, with no reserve, so the hitch must be weighed before each trip. The design speed stays 88 km/h, where every case above passes. 105 km/h is not secure. With truck, tyre and wind values varied, 99% of the planned cases pass at 88 km/h and 71% at 105.

**Axles: 5.62 m behind the ball.** If the balance point is 50 mm further forward than thought, the hitch carries about 78 lb more. So the axles must be set after weighing: left at 5.62 m, a house at the cap would put 1,112 lb on the hitch. The sized frame sits further forward than the first guess and brought the axles close to the front end of the mount. The battery box, the whole mount range and one outrigger therefore moved 50 mm forward. The mount now reaches from 5.53 to 5.83 m, which is 90 mm forward of the planned place. That covers the cap (5.58 m) and the panels in the truck (5.65 m), but an error of 0.15 m in the balance point would not fit.

**Corrected on the way:** windows, skylight and door are now weighed where they are drawn. Before, all their weight was taken at 4.90 m, but the rear window alone sits at 8.36 m. This moved the axles 34 mm back and made the ride steadier. The yaw inertia of the side windows is taken about 1% too low (hand estimate).

## In the shared numbers

`params/th01.yaml` revision 6 carries every "then" figure of the first table, the planned tongue load, and a new line of 272 kg for the 21 small items of `layout/uncounted.csv`. `layout/layouts.yaml` gives each mass its place and splits the travel water. The checks stop if the files and this study disagree.

The frame was checked again with the moved axles: no clash at the front, planned and rear place of the mount; lowest safety factor in the beam model 1.72 against 1.5. In the shell model the web plate, away from joints, carries 125 N/mm² with even axles and 143 with 60% on the front axle, against 160 allowed. With an axle tube half as stiff it **fails** at 177. At joint edges it reaches 159 to 193 and is still to be shown to pass. That is the same picture as in `reports/gate-1/chassis.md`.

## Checks

- Parts lists must add up to their line, and the "then" figures must equal the shared files, or the script stops. `tests/test_weight.py` also checks that the stored results belong to the present inputs.
- **A separate reviewer** made 12 findings on the first draft, which claimed 386 kg. The largest: the glass was counted without its safety pane (+56 kg), tie-downs were cut while the text said they were not, thin trays need water on the road, and the outdoor cooling unit was too small. All are corrected or stated here.
- **A second review**, of the numbers as applied, made 10 findings. It confirmed the sum and the balance arithmetic. It found the misplaced window weight, the full garden tank that overloads the hitch, an unsupported claim about the frame, and tests that did not check the hitch limits. All are corrected or stated here. Its own estimate of the axle place, 5.62 m, matches the corrected file. The corrections were tested, second review still due.

## What this does not cover

The parts lists are one engineer's count. Still to be studied: 155 kg of garden hardware, the 45 kg battery box, roof mounts, alarms. Greywater treatment can be added later but weighs about 25 kg. The 30 L in a 200 L tank must not slosh freely: 3 kg is counted for a baffle, still to be designed. The grow trial must show the thin trays before their 50 kg counts as won.

To repeat: load the toolset, then `python sim/weight/floor_fe.py` and `python sim/weight/weigh.py`.
