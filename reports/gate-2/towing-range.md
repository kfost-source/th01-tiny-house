# How far a truck gets with the house (VT-06)

> 2026-12-24, second version. Concept. Steady speed sums, no airflow simulation, nothing measured by us. A separate reviewer checked the first version; these corrections still need a second review. Files: `sim/range/`, `tests/test_towing_range.py`.

**Question:** what is the drag area of truck plus house, and how far does it go between charges or fill-ups at 88 km/h (55 mph), the owner's top speed? (VT-06, SYS-001)
**Answer:** drag area about **4.3 m² (3.2 to 5.8)**: a front of 7.2 m² (CALCULATED) times a cautious drag factor of 0.60 (ASSUMED). On an ordinary day, with 15% left on arrival, plan on about **130 km (80 mi) with a 170 kWh electric pickup, 100 km (65 mi) with a 131 kWh one, 520 km (320 mi) with a diesel and 400 km (250 mi) with a petrol pickup,** both with 182 L tanks. The trucks are examples.
**Between the two trailers, weight makes no difference (under 0.5%). The drag difference is unknown and could be 7% of the range or more.**

## Results

Shorter gooseneck, 88 km/h. CALCULATED from mostly ASSUMED inputs. In brackets: 10 to 90% of 20,000 random draws.

| | Electric, 170 kWh | Diesel, 182 L | Petrol, 182 L |
| --- | --- | --- | --- |
| Use, calm, flat, 20 °C | 81 kWh/100 km | 22.1 L/100 km (10.6 mpg) | 28.5 L/100 km (8.3 mpg) |
| Calm and flat | 178 km (156 to 193) | 699 (595 to 787) | 543 (462 to 600) |
| Headwind 20 km/h | 136 (118 to 148) | 530 (448 to 601) | 411 (347 to 458) |
| Hilly, 1,000 m up and down per 100 km | 164 (145 to 175) | 579 (506 to 641) | 452 (395 to 490) |
| Cold, -10 °C | 136 (119 to 146) | 624 (531 to 702) | 485 (412 to 536) |
| **Ordinary day:** wind ahead and from the side, hills, 0 to 30 °C; middle of the draws | **132** (112 to 153) | **519** (437 to 611) | **400** (339 to 467) |

- **131 kWh battery:** 138 km calm, 101 on an ordinary day (87 to 118). **129 L tank:** 29% less than the table.
- **10 km climb at 6%:** 26 kWh, 7.1 L of diesel or 9.1 L of petrol, and about 195 kW at the wheels to hold 88 km/h. Up and down together cost 5 km of range (electric) or 12 km (engine).

## What saves the most (electric, calm, CALCULATED)

72 km/h (45 mph) instead of 88: +25%. 80 km/h (50 mph): +12%. Roof 0.40 m lower, bumper-pull only: +9%. Tyres that roll 15% easier: +6%. No roof panels in the airflow: +3%. Nothing hanging below the floor: +3%. House 500 kg lighter: +2%. **A rounded nose would give +18% if it brings the drag factor from 0.60 to 0.45; that step is an assumption.**

**The gooseneck's short gap:** its nose is about 1.0 m behind the cab, the bumper-pull's front about 5 m. Highway tractors lose 8.5% of drag per metre less gap, tested from 0.6 to 1.2 m ([NRC Canada](https://www.comt.ca/english/programs/trucking/Environment/TCNRC%20Aerodynamic%20Efficiency%20Reports.pdf), SOURCED). We found no measurement for pickups. Both trailers have the same drag factor here **by assumption**; 10% less drag would give the gooseneck 7% more range.

## What a rounded nose costs

| Radius of front corners and roof edge | Drag factor, range (ASSUMED) | Floor lost inside | Cut into the bed's corner, gooseneck / bumper-pull | Height lost at the front edge of the ceiling |
| --- | --- | --- | --- | --- |
| 100 mm | 0.56, +5% | none | none | none |
| 200 mm | 0.51, +10% | 0.002 m² | 0 / 4 mm | 78 mm |
| 300 mm | 0.48, +14% | 0.011 m² | 5 / 41 mm | 178 mm |
| 484 mm | 0.45, +18% | 0.052 m² | 81 / 116 mm | 362 mm |

- **Almost no floor or bed is lost,** because the wall is 137 mm thick and takes up most of the curve. From 300 mm up one mattress corner is rounded, or the bed moves.
- **The roof is the real cost on the gooseneck.** Its six panels leave only 83 mm free, so a roof edge rounded by more than about 95 mm costs a panel. The bumper-pull has 683 mm free.
- **A cap added outside costs length instead: 0.1, 0.2 or 0.3 m.** The gooseneck grows from 7.6 to 7.9 m at 300 mm, and its tightest gap to the cab falls only from 117 to 102 mm, because the corners are round. On the bumper-pull the cap lies over the tongue and adds no overall length, but takes room from the outdoor units.
- **Advice: a 300 mm cap outside, on either trailer.** Its weight, perhaps 15 to 30 kg, is ASSUMED.
- **Evidence:** only the 484 mm row has a source. [NASA's box van](https://ntrs.nasa.gov/api/citations/19740026336/downloads/19740026336.pdf) had corners of 20% of its width: drag 54% lower with all corners round, and by NASA's estimate about half with only the front ones. It had no truck ahead, so we take a quarter. The smaller radii are judgement; the 1985 paper on them (SAE 850288) could not be opened.

## Against published tests

Plus: the model uses too much energy. Minus: too little.

| Test | Measured | At 0.40, average of the three campers | At 0.60, used for the house |
| --- | --- | --- | --- |
| [Tall camper](https://www.theautopian.com/the-2026-chevrolet-silverado-ev-tows-like-a-diesel-truck-but-america-isnt-ready-for-it-yet/), electric, 65 mph | 0.9 mi/kWh | +1% (fitted) | +35% |
| [24 ft camper](https://cleantechnica.com/2026/02/09/real-world-rv-towing-with-the-silverado-ev/), electric, 65 mph | 0.9 mi/kWh | -2% (fitted) | +29% |
| [33 ft camper](https://www.torquenews.com/17998/his-gmc-sierra-ev-towed-33-foot-camper-375-miles-and-arrived-48-trailer-friendly-charger), electric, 60 mph | 1.05 mi/kWh | +2% (fitted) | +34% |
| [Electrek box trailer](https://electrek.co/2022/10/19/ford-f-150-lightning-towing/), 55 to 60 / 65 to 70 mph | 1.0 / 0.8 mi/kWh | -7 / -11% | +19 / +18% |
| [Box trailer](https://tfltruck.com/2025/08/weight-vs-aerodynamics-which-towing-scenario-burns-more-fuel-video/), petrol, 75 mph | 10.2 mpg | -10% | +23% |
| Tall camper again, F-250 diesel | 10.2 mpg | -19% | +10% |
| [Fifth wheels](https://pickuptrucktalk.com/2026/12/6-7l-power-stroke-real-world-mpg-what-f-250-and-f-350-owners-get-empty-on-35s-and-towing-a-fifth-wheel/), diesel, 13,660 / 13,000 / 11,000 lb | 11.6 / 10.5 / 10.0 mpg | +4 / -7 / -13% | +36 / +22 / +15% |
| The first of these, petrol | 9.2 mpg | +6% | +39% |
| [24 ft camper](https://pickuptrucktalk.com/2026/02/which-full-size-truck-engine-tows-camper-the-best-diesel-hybrid-v8-turbocharged-v6/), small diesel, 55 mph, winter hills | 10 to 12 mpg | **-32%** | -14% |

- **Drag factor.** The first guess, 0.75, used 30 to 63% too much in 11 of 12 results. Campers and the two box trailers ask for about 0.4 to 0.5. We keep 0.60 on purpose, as a cautious value for sharp corners, a flat front and things on the outside. At 0.50 the calm electric range would be 199 km, at 0.40 225 km.
- **Diesel efficiency was lowered from 0.36 to 0.31 (0.26 to 0.37), because the first version left out three worse diesel results.** 0.31 is the average the five ask for at a drag factor of 0.50; at 0.40 it would be 0.27. The 11.6 mpg is a truck screen's 12.6 less 1.0, since another owner in that article finds the screen 1 to 1.1 high.
- **The last test still fails.** Climbs explain only a small part, so expect much higher fuel use on short, cold, hilly trips.
- These are owners' and journalists' drives. Speeds, truck weights and front areas that were not published are ASSUMED, listed in `sim/range/inputs.yaml`.

## Inputs, method, checks

- **Weights:** 5,420 kg (gooseneck) and 5,319 kg (bumper-pull, 8.0 m, longer tongue), from `sim/weight/finalists/table.txt` on branch `gate1/weight-gooseneck`. First version: 5,334 and 5,285 kg, from a file since replaced. The corrected parts lists alone: 5,270 and 5,134. Under 1% on range either way.
- **Front:** 2.42 m wide, 0.70 to 3.40 m high, 0.14 m of panels; below the floor 0.13 m² of outdoor units and at most 0.21 m² of power and chemical boxes.
- **Others, ASSUMED:** rolling 0.0095 (0.008 to 0.012; new light-truck tyres [measured](https://www.energy.ca.gov/sites/default/files/2026-06/Smithers%20-%20Summary%20of%20Tire%20Testing.pdf) 0.0083 to 0.0104); battery to wheels 0.86; petrol to wheels 0.27; trucks 4,000, 3,700 and 3,500 kg. Side wind adds 0 to 40% to the drag. The tall camper fell to 0.7 mi/kWh in side wind, heat and traffic: worse than that.
- **Hand sum (electric):** air 0.5 x 1.204 x 24.44² x 4.33 = 1,556 N; rolling 0.0095 x 9,630 x 9.81 = 897 N; 68.2 kWh/100 km at the wheels; / 0.86 + 1.7 for climate = 81.0; 170 x 0.85 / 81.0 = 178 km. The script agrees within 1%, and a planted pounds-for-kilograms error is caught.

## Not covered, and next

Rain, snow, stops, detours to chargers and worn batteries, which all shorten the range. Whether any truck may pull this house. 105 km/h.
**Next, vehicle engineer:** one airflow simulation of sharp against 300 mm corners and of the two gaps, before the nose is drawn. Then a coast-down with a real trailer.
