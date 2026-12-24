# How far a truck gets with the house (VT-06)

> 2026-12-24. Concept. Steady speed sums, no airflow simulation, nothing measured by us, no separate review. Files: `sim/range/`, `tests/test_towing_range.py`.

**Question:** what is the drag area of truck plus house, and how far does it go between charges or fill-ups at 88 km/h (55 mph), the owner's top speed? (VT-06, SYS-001)
**Answer:** drag area about **4.2 m² (3.2 to 5.6)**, ASSUMED drag factor on a CALCULATED front of 7.0 m². On an ordinary day, with 15% left on arrival, plan on about **150 km (95 mi) with an electric pickup, 660 km (410 mi) with a diesel, 445 km (275 mi) with a petrol one.** The trucks are examples. The diesel and petrol figures are the weaker ones: one published test used far more fuel than this model says. **The two trailers differ by less than 0.5%, so range does not decide between them.**

## Results

Shorter gooseneck, 5,334 kg. The bumper-pull (8.0 m body, longer tongue, 5,285 kg) goes 1 to 2 km farther on fuel, under 1 km on a battery. CALCULATED from mostly ASSUMED inputs. In brackets: 10 to 90% of 20,000 random draws.

| At 88 km/h | Electric, 170 kWh | Diesel, 182 L | Petrol, 182 L |
| --- | --- | --- | --- |
| Use, calm and flat, 20 °C | 79 kWh/100 km | 18.6 L/100 km (12.6 mpg) | 27.9 L/100 km (8.4 mpg) |
| **Calm and flat** | **182 km** (159 to 197), 113 mi | **830 km** (704 to 901), 515 mi | **555 km** (472 to 613), 345 mi |
| Headwind 20 km/h | 139 km (120 to 152) | 630 (531 to 691) | 421 (356 to 469) |
| Hilly, 1,000 m up and down per 100 km | 168 km (148 to 178) | 684 (599 to 729) | 460 (403 to 499) |
| Cold, -10 °C | 138 km (122 to 148) | 741 (628 to 804) | 496 (421 to 547) |
| Cold and headwind | 107 km (93 to 116), 67 mi | 563 (474 to 618) | 376 (318 to 419) |
| **Ordinary day:** some wind and hills, 0 to 30 °C; middle of the draws | **152 km** (133 to 172), 95 mi | **659** (573 to 754), 410 mi | **445** (385 to 513), 276 mi |

- **Other stores:** range follows the battery or tank. 131 kWh gives 140 km calm, 205 kWh 220 km. A truck with a shorter bed and 129 L goes 29% less far. Charging only to 80% on the way leaves 139 km of the 182.
- **Climb of 10 km at 6%:** 26 kWh, 6.1 L of diesel or 9.0 L of petrol, as much as 32 to 33 km on the flat. Holding 88 km/h there takes about 190 kW at the wheels. Up and down together cost 5 km of range (electric) or 12 to 13 km (engine).

## What saves the most (electric, calm, CALCULATED)

| Change | Range |
| --- | --- |
| 72 km/h (45 mph) / 80 km/h (50 mph) instead of 88 | +25% / +12% |
| Rounded nose and corners, as good as tested campers (drag factor 0.60 to 0.45) | +18% |
| Roof 0.40 m lower, bumper-pull only | +9% |
| Tyres that roll 15% easier | +6% |
| No roof panels in the airflow / outdoor units not hanging below the floor (front area only) | +3% / +1% |
| House 500 kg lighter | +2% |

**Shape beats weight.** NASA found 40% less drag on a box van from rounding its upright corners and 54% from rounding all of them ([NASA](https://nasa.gov/wp-content/uploads/2021/09/fs-100-afrc.pdf), SOURCED; that van had no truck in front). An owner's test at 75 mph went from 0.71 to 1.09 mi/kWh when a plywood wall was taken off the same loaded trailer ([Autopian](https://www.theautopian.com/why-your-electric-truck-can-probably-tow-a-heavy-trailer-farther-than-you-think-as-long-as-the-trailer-isnt-a-huge-brick/), SOURCED).

**Does the gooseneck's short gap help? Not known.** Its nose is about 1.0 m behind the cab, the bumper-pull's front about 5 m (CALCULATED from the drawings). On highway tractors drag fell 8.5% per metre of gap, tested only from 0.6 to 1.2 m ([NRC Canada](https://www.comt.ca/english/programs/trucking/Environment/TCNRC%20Aerodynamic%20Efficiency%20Reports.pdf)), and rose 16% from 0.6 to 1.8 m ([OSTI](https://www.osti.gov/biblio/6197203)) (SOURCED). We found no measured comparison for pickups, and owners disagree. Both trailers get the same drag here. If the gap did save 10%, the gooseneck would go 7% farther.

## Against published tests

| Test | Measured | First guess, factor 0.75 | Factor 0.41, average of the three electric tests |
| --- | --- | --- | --- |
| [Tall camper, 65 mph](https://www.theautopian.com/the-2026-chevrolet-silverado-ev-tows-like-a-diesel-truck-but-america-isnt-ready-for-it-yet/) | 0.9 mi/kWh | uses 60% too much | 3% too much (fitted) |
| [24 ft camper, 65 mph, 4 °C](https://cleantechnica.com/2026/02/09/real-world-rv-towing-with-the-silverado-ev/) | 0.9 mi/kWh | 47% too much | 6% too little (fitted) |
| [33 ft camper, 60 mph](https://www.torquenews.com/17998/his-gmc-sierra-ev-towed-33-foot-camper-375-miles-and-arrived-48-trailer-friendly-charger) | 1.0 to 1.1 mi/kWh | 57% too much | 4% too much (fitted) |
| [Box trailer 8.5 ft wide, 9 ft 2 in tall, petrol, 75 mph](https://tfltruck.com/2025/08/weight-vs-aerodynamics-which-towing-scenario-burns-more-fuel-video/) | 10.2 mpg | 47% too much | 8% too little |
| [Fifth wheel, 13,660 lb](https://pickuptrucktalk.com/2026/12/6-7l-power-stroke-real-world-mpg-what-f-250-and-f-350-owners-get-empty-on-35s-and-towing-a-fifth-wheel/), diesel / petrol | 12.6 / 9.2 mpg | 49 / 63% too much | 1% too little / 8% too much |
| [24 ft camper, small diesel, 55 mph, winter, 3 to 4% hills](https://pickuptrucktalk.com/2026/02/which-full-size-truck-engine-tows-camper-the-best-diesel-hybrid-v8-turbocharged-v6/) | 10 to 12 mpg | 14% too little | **45% too little: fails** |

**What was changed because of this, openly:** the first guess of 0.75 was well off, so the house now uses 0.60 (0.45 to 0.80). That is above what the campers show, because the house has sharp corners, a flat front and things on the outside. It is a judgement, not a fit. If the house were as smooth as those campers the electric range would be 215 to 225 km.
**Weak spots of the comparison:** truck weights, some front areas, speeds and temperatures were not published and are ASSUMED (each listed in `inputs.yaml`). These are journalists' and owners' drives, not laboratory tests. The failed one is the only one at our speed; hills, cold and a lightly loaded engine are left out of the sum and may explain it. So fuel use on short, cold or hilly trips can be much higher than the table.

## Inputs and method

The rest, with sources, is in `sim/range/inputs.yaml`.

| Input | Low, expected, high | Label |
| --- | --- | --- |
| Front: 2.42 m wide, 0.70 to 3.40 m high, 0.14 m of panels, 0.13 m² of outdoor units | 7.0 m² | CALCULATED, panel height ASSUMED |
| Drag factor, truck and house together | 0.45, 0.60, 0.80 | ASSUMED |
| Rolling resistance | 0.008, 0.0095, 0.012 | ASSUMED; new light-truck tyres measured 0.0083 to 0.0104 ([Smithers](https://www.energy.ca.gov/sites/default/files/2026-06/Smithers%20-%20Summary%20of%20Tire%20Testing.pdf)) |
| Battery to wheels | 0.82, 0.86, 0.90 | ASSUMED; about 0.87 worked out from [AAA's test](https://colorado.aaa.com/sites/default/files/uploaded_files/E.1.%20Research%20Report_Range%20of%20Loaded%20Battery%20Electric%20Truck_FINAL.pdf) |
| Fuel to wheels, diesel / petrol | 0.31, 0.36, 0.40 / 0.23, 0.27, 0.31 | ASSUMED |
| Electric, diesel, petrol truck; people and hitch | 4,000, 3,700, 3,500 kg; 210 kg | ASSUMED |

**Hand sum, done first (electric, gooseneck):** air 0.5 x 1.204 x 24.44² x 4.20 = 1,511 N. Rolling 0.0095 x 9,544 kg x 9.81 = 889 N. Together 2,400 N, or 66.7 kWh per 100 km at the wheels, 63% of it air. Divided by 0.86, plus 1.7 for climate: 79.2 kWh. 170 x 0.85 / 79.2 = 182 km. The script agrees within 1%, and a planted mix-up of pounds and kilograms is caught. More draws do not move the range.

## Not covered, and next

- **Left out, and it makes the real range shorter:** side wind, rain and snow, stops and starts, detours to chargers with room for a trailer, worn batteries, screens left open. **Also not covered:** whether any truck may pull this house, power fade and heat on long climbs, 105 km/h.
- **What would change the answer:** the drag factor above all; the final weight hardly matters.
- **Next, vehicle engineer:** compare sharp and rounded corners, and the two gaps, in one airflow simulation before the nose is drawn. Then a coast-down with a real trailer.