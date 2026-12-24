# Weight savings

**Question:** where can about 350 kg come from, so that the house keeps 10% under its 4,536 kg cap (SYS-001)?
**Answer: only about 238 kg was found.** That takes the likely weight from 4,432 to 4,194 kg, a margin of 7.5%, 112 kg short of the rule. The first chassis sums, which arrived during this study, are 70 kg heavier than the budget. With them the house comes to **4,264 kg (9,400 lb), 6.0%, 182 kg short**. It stays under the 10,000 lb cap on the likely weight, but the odds of keeping 10% are only 0 to 14%. The one big step left is to let the truck carry the ground panels, and that needs the owner's yes. CALCULATED from mostly ASSUMED weights; nothing has been weighed.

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

| Likely weight | Old chassis figure, 630 kg | Margin | First chassis sums, 700 kg | Margin |
| --- | --- | --- | --- | --- |
| Today | 4,432 kg | 2.3% | 4,502 kg | 0.7% |
| Different parts | 4,336 | 4.4% | 4,406 | 2.9% |
| And parts counted | 4,239 | 6.5% | 4,309 | 5.0% |
| **And less travel water** | **4,194** | **7.5%** | **4,264** | **6.0%** |
| Average expected, because surprises are mostly upward | 4,279 | 5.7% | 4,349 | 4.1% |
| 10 to 90% range | 4,018 to 4,546 | | 4,036 to 4,668 | |
| Odds of keeping 10% | 0 to 18% | | **0 to 14%** | |
| Odds of staying under the cap | 89 to 100% | | **78 to 98%** | |

In each pair of odds, one assumes the errors are independent and the other that they half lean the same way. They cover only the ranges listed in the files, themselves ASSUMED, so real odds may be worse. The chassis sums come from the thread "Size and draw the chassis" and are first hand sums for an aluminium frame (569 to 831 kg), not checked. Light steel would add about 148 kg.

**Water can break the cap.** With the drinking tank full the house weighs 4,434 kg, and with every tank full 4,789 kg, **253 kg over**. The departure check must block towing on tank level as well as on weight.

## What would close the gap

Starting from 4,264 kg, 182 kg short:

| Step | Saves | Likely then | Odds of 10% | Cost |
| --- | --- | --- | --- | --- |
| **The truck carries the ground panels, anchors and rack** | **133 kg** | 4,131 kg, 8.9% | 8 to 31% | Puts 293 lb on the truck, about 1,350 lb with the tongue, before people. A 2,054 mm panel is longer than some truck beds. **It bends the rule "10,000 lb with everything aboard"** |
| That, a dry separating toilet, and 1 m² less glass on the far side and rear | 182 kg | 4,082 kg, 10.0% | 20 to 39% | Also a daily habit, some light and view. NFPA 1192 is UNREAD |
| Six ground panels, dry toilet, 1 m² less glass, walls 100 mm lower | 99 kg | 4,165 kg, 8.2% | 3 to 26% | 15% of the solar power, so less food; light; headroom |

**The owner's settled choices were not touched.** For the record, the small dosing machine that was not chosen in DEC-002 would save about 128 kg.

**Recommendation:** use the numbers above as weight targets now. Then let the truck carry the ground panels, if the owner agrees: it is the only big step that costs no food, light or safety equipment. The last 50 kg or so should come from the chassis, whose thread is looking at the spare wheel, axles and jacks. The 10% is owed at the preliminary design gate, not today.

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

Same models and limits as the layout study: 5% of the swing left at most, worst of a sudden turn, a gust and a passing truck (SIMULATED). The first check case repeats the layout study's results. Axles are set for a planned tongue load of 1,060 lb instead of 1,090, so that cargo at the front no longer breaks the 1,100 lb limit.

| After all changes, first chassis sums | Tongue load | Swing left at 105 km/h | At 88 km/h |
| --- | --- | --- | --- |
| As planned, axles 5.67 m behind the ball | 1,060 lb, 11.3% | 4.5% | 0.9% |
| 10% of cargo at the front wall | 1,099 lb, 11.7% | 3.6% | 0.8% |
| 10% of cargo at the rear wall | 1,037 lb, 11.0% | **6.4%, fails** | 1.2% |
| Waste tank full | 1,023 lb, 10.7% | **7.3%, fails** | 1.4% |
| Panels in the truck, as planned, axles 5.70 m | 1,060 lb, 11.6% | 4.1% | 0.9% |
| Panels in the truck, cargo at the rear / waste tank full | 1,037 / 1,024 lb | **5.9 / 6.8%, fail** | 1.1 / 1.3% |

So the savings do not make 105 km/h secure, and the design speed stays 88 km/h, where every case passes. The panels were taken off the house but not added to the truck in the model. The uncertain truck, tyre and wind values were not varied again. The axle places are inside the mount's range.

## Proposed changes to the shared numbers

Not made. `params/th01.yaml` stays as it is until the chassis thread is done, to avoid two threads editing it. Proposed: interior 326, water system 156, power wiring 116, climate 132, bathroom 92, automation 35, windows and door 341, shell 930, solar 180, travel water 55 kg; and a new line of 272 kg for `layout/uncounted.csv` with root media at 35. `layout/layouts.yaml` must change with it, because its masses are checked against the shared file.

## Checks

- Parts lists must add up to their line, and "now" figures must equal the shared files, or the script stops. `tests/test_weight.py` also checks that the stored results belong to the present inputs.
- **A separate reviewer** made 12 findings on the first draft, which claimed 386 kg. The largest: the glass was counted without its safety pane (+56 kg), tie-downs were cut while the text said they were not, thin trays need water on the road, and the outdoor cooling unit was too small. All are corrected or stated here. The corrected version was not reviewed again.

## What this does not cover

The parts lists are one engineer's count. Not studied: 155 kg of garden hardware, the 45 kg battery box, roof mounts, alarms. Greywater treatment can be added later but weighs about 25 kg. The 30 L in a 200 L tank must not slosh freely: it needs a baffle or a small travel tank. The grow trial must show the thin trays before their 50 kg counts as won.

To repeat: load the toolset, then `python sim/weight/floor_fe.py` and `python sim/weight/weigh.py`.
