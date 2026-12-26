# Drying the garden's air: with machines that are already aboard

**Newer, 2026-12-26: [drying-duct.md](drying-duct.md) wins on everything about the duct, the garden fan's place, night noise and the gas fans.** The duct is out: the exchanger takes its extra air from the rooms through the bath, with nearly the same hours in the band while both units work and 1 to 7 points fewer with one dead. Where this page says duct, flap at the exchanger or air "out of the garden", read it as history. **Minneapolis fails SYS-004 at the light the plants really get: 92.5 to 93.4% of the hours, 93.1 with the night limits, 95 asked;** the 96.2 below is for even light all year.

**2026-12-25. Choice, PROVISIONAL: no separate dryer. The two climate units and the house's fresh-air exchanger share the work, with a better control.** With every garden lamp on full, the rooms then stay between 40 and 60% humidity in **95.2 to 99.9% of the hours in five cities** (95 asked). The older control gave 53 to 93%.

- **Adds:** one flap and 0.4 m of duct, about 3 kg and $300 (ASSUMED). No new gas, compressor or heater.
- **Costs:** against a dryer 1 kWh a day more in Denver, 3 in Atlanta, 4 in Minneapolis, 6 in Seattle, 1 less in Phoenix. Warm rooms: over 23 °C in 42 to 82% of the night hours.
- **Wins back:** 66 to 80 of the 80 g of food a day, because the lamps can run full. The food thread counts it exactly.
- **Weakest point: noise on damp nights.** A climate unit has to dry in 6 to 60% of the night hours, and the pillow then gets about 31 to 33 dBA where 30 are allowed. With silent nights Atlanta falls to 78% and Minneapolis to 87.5.
- **SAF-25 stays open, and the gas question gets bigger:** the units' fans now run for many more hours while people are at home. A leak then leaves in front of the tray, at 58% of the burnable limit in the middle of the stream on "high" (41 with the fan off).

Heat and damp SIMULATED with `sim/moisture/air_dryer.py` (table `air_dryer.csv`), inputs mostly ASSUMED. Design stage: every number waits for the tests at the end.

**A separate reader** found nine mistakes in the first version, which let the climate units do it alone. They were booked for heating in frost, one unit did two jobs at once in the model, and the noise figure belonged to the outdoor units. All are worked in and everything was run again; this second version was read by a separate reader on 2026-12-26: its tables match the simulation; the failure in Minneapolis was missing and now stands at the top.

## How it works

1. **Rooms over 50%: the fresh-air exchanger speeds up** from 15 to 45 L/s, 6 to 22 h. The extra 30 L/s come out of the closed garden, where the air is dampest. Outdoor air comes in warmed. It runs only while outdoor air holds less water than room air.
2. **Rooms over 53%: one climate unit dries, the other warms** the rooms up to 24 °C. Warmer air with the same water is drier: 60% at 22 °C is 53% at 24.
3. **Under 0 °C outdoors both climate units only heat,** as the cold-night rules ask, and the exchanger dries alone.
4. **A garden fan of 60 L/s** carries the damp from the garden to the rooms.

**Hand check, Atlanta in May:** plants and people give about 0.8 kg of water an hour with the lamps on. One unit catches 1.06 L an hour in air of 26.7 °C and 50% by its sheet, and about 0.9 at 24 °C and 53% (CALCULATED). So there is little to spare, and the exchanger's help is welcome.

## The options side by side

Full lamps, quiet nights left out, climate units resting in frost. "Hours in the band" is the lowest and the highest city.

| | Units alone | **Units and the house's exchanger, +30 L/s** | Units and a second exchanger | Units and two plain fans | Drying wheel with heater | Compressor dryer, non-flammable gas |
| --- | --- | --- | --- | --- | --- | --- |
| Hours in the band | 83.5 to 99.3 | **95.2 to 99.9** | 95.1 to 99.9 | 95.1 to 99.9 | too small for Atlanta alone | 94.6 to 98.3 |
| Won back of 80 g | part | **66 to 80** | 66 to 80 | 66 to 80 | part | 80, less about 40 for its place |
| New fire source | none | fans run faster, preheater runs more | two motors | two motors | **heater in a dusty air stream** | **compressor and wiring; dryers like it have burned** |
| Burnable gas added | none | none | none | none | none | none (R-410A, R-134a) |
| Weight | 0 | **about 3 kg**, ASSUMED | [17.7 kg](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/Fantech-FLEX100H-Submittal-Sheet.pdf) and ducts | about 2 kg, ASSUMED | [6.4 kg](https://www.webstaurantstore.com/ecor-pro-epd50-pro-dryfan-25-pint-stainless-steel-desiccant-dehumidifier-120v/563EPD50PRO.html) and a duct | 20 to 23 kg |
| Whole house, kWh a day | 20.6 to 26.2 | **19.9 to 25.7** | 18.8 to 23.5 | 19.0 to 24.0 | 13 for 10 L of water, by hand | 18.8 to 22.3 |
| Price | 0 | about $300, ASSUMED | [$857, in stock](https://www.supplyhouse.com/Fantech-FLEX100H-FLEX-100H-Heat-Recovery-Ventilator-w-TurboTouch-104-CFM) | about $150, ASSUMED | [$1,599](https://www.webstaurantstore.com/ecor-pro-epd50-pro-dryfan-25-pint-stainless-steel-desiccant-dehumidifier-120v/563EPD50PRO.html) | [from $1,199](https://www.sylvane.com/collections/greenhouse-growing-dehumidifiers/products/ebac-cd30se) |
| Drain and frost | drain indoors | the same; core kept free of ice by the preheater at 0 °C; **water in the core is open** | has a drain; thaws itself below -5 °C | coldest garden hour 12 °C | wet warm air needs its own hole | drain |
| Place on floor plan 5 | there | over the entrance, beside the garden fan | none found | two new holes | none found with free space all round | **none found,** so it went out |
| One climate unit dead | 31 to 84 | **50 to 96** | 57 to 97 | 56 to 97 | helps | holds |

**Noise on a damp night** is the same for the first four, because a climate unit runs in all of them.

**Also looked at and dropped:** a Peltier dryer (about half a litre a day by our estimate, up to 13 are needed); a cold plate cooled by outdoor air (the exchanger does the same job with parts already aboard); a box under the floor (hits frame 1.1, its drain can freeze); outdoors at the rear wall (door leaf, steps, gas pipes and both outdoor units take the room); a split dryer (a climate unit is one).

**Why this one:** it needs no new place and no new kind of fire source, 3 kg, and it keeps the goal in all five cities on paper. The second exchanger does as well with less power and has a drain, but costs 18 kg and has no place. It is the next step if the core gets wet.

## The pick carried through

| | |
| --- | --- |
| Exchanger | [RenewAire EV Premium S](https://renewaire.com/wp-content/uploads/2025/12/EV-Premium-Cutsheet-1.pdf), as chosen: 30 to 130 CFM; 45 L/s are 95. Power at 45 L/s about 60 W more, ASSUMED |
| Duct | from the garden fan's corner (x 1,500, y 630 to 790, z 2,240 to 2,400) 0.4 m over the entrance to the exchanger (x 565 to 1,136, y 250 to 853, z 2,150 to 2,391), 150 mm wide, metal, tight. **CAD has to draw it; the silencer for used air lies close by** |
| Flap | tight, closes by spring. Shut: used air comes from the bath as before |
| Preheater | holds the incoming air at 0 °C while garden air is drawn, instead of -7. Its 1 kW is enough for 45 L/s down to -10 °C outdoors and 30 L/s down to -25, so the extra flow halves under -10 |
| Unit that dries | set to **cooling, 17 °C, fan on "high" (111 L/s).** Its own "dry" step is out, because it may choose the slow fan, which the gas sums forbid |
| "Medium" fan step | dries as well (95.2 to 99.8% of the hours), 4 dB quieter. But a leak in that slower stream would reach about 78% of the burnable limit in the middle (CALCULATED by ratio), so it waits for the gas test |
| Unit that heats | up to 24 °C while the rooms are over 50 to 52%; dry rooms 20.5 °C as before. **One job per unit:** the second one dries only above 24 °C. They swap every day |
| On and off | dry on at 55%, off at 52%. Compressor off means fan off for 10 minutes, or the water on the coil goes back into the air. The unit's least cooling is 1.3 kW, so it will switch on and off a lot |
| Hob | it has power only while both units are off, so drying stops while cooking. Hood on |
| Water | the units give 2 to 11 L a day on average, 23 at most. **The drain runs indoors to the rear dirty tank,** through a waterless trap that keeps sewer gas out. The tank of 63 L then fills in about 2 days in a damp summer instead of 3. Giving this water to the plants would save it; plumbing judges copper and germs |
| Power | up to 2.5 kW for the whole house at the worst hour (hourly mean) |
| Weight, hitch | 3 kg on, at the front half of the house; the dryer's 24 kg stay off. Hitch about 1 kg (ASSUMED), where 3 are left |
| Refrigerant alarm | garden flap shut, garden fan off, compressors off, gas fans run on, exchanger on bath air |
| Smoke, battery gas, unknown gas, carbon monoxide | every fan and both units off, flap shut |
| Ways out | free: the duct hangs above head height over the entrance |
| **One unit dead** | garden lamps down to the winter step the same day, until it is repaired. Otherwise mould follows |

## Noise on damp nights (CALCULATED by hand)

The indoor unit is 35 dBA on "high", 31 on "medium" and 22 on "low" ([sheet](https://hvacdirect.com/media/pdf/Infinity-DIYC-STDSZ-Sub-09W-HP115B-09Z-HP115B-072325.pdf)). By the rule in [night-noise.md](../gate-2/night-noise.md) 5 to 7 dB are lost on the way to the pillow, which leaves 28 to 30, and 24 to 26. The quiet night is already at 29.5 with the leak trays. **Together: 32 to 33 dBA on "high", about 31 on "medium".** So damp nights break the 30 dBA of SYS-010 until something gets quieter. Longer drying before 22 h helps little: starting at 50 or 44% brings silent nights in Atlanta from 78 to 79%.

## Does it hold if we are wrong?

| Change, the pick | Atlanta | Denver | Minneapolis | Phoenix | Seattle |
| --- | --- | --- | --- | --- | --- |
| As chosen | 96.3 | 98.9 | 96.2 | 95.2 | 99.9 |
| Coil at 11.3 °C instead of 10, the worst reading of the sheet | **94.6** | 98.9 | 95.7 | 95.2 | 99.8 |
| **Plants give a quarter more water** | **77.8** | 99.4 | **86.8** | 96.1 | 96.7 |
| The same with garden lamps at 80% | **94.3** | 99.2 | 95.0 | 95.6 | 99.8 |
| Walls and cloth store less (2.5 instead of 4) | 95.9 | 96.7 | **94.6** | **93.9** | 99.8 |
| Core hands back 60% of the moisture instead of 50 | 96.3 | 98.8 | 95.6 | 95.2 | 99.9 |
| Extra flow only 15 L/s | 96.2 | 98.4 | **93.5** | 95.3 | 99.8 |
| No unit dries under 5 °C outdoors | 96.3 | 98.9 | 96.1 | 95.2 | 99.4 |
| Warming only to 23 °C | **92.5** | 98.7 | **94.5** | 95.2 | 99.7 |
| **No unit dries from 22 to 6 h** | **77.7** | 98.5 | **87.5** | **94.9** | 95.3 |
| Garden lamps at 80%, nothing else changed | 99.7 | 98.3 | 98.0 | **94.2** | 100 |

- **Atlanta and Minneapolis have little to spare.** The lever is the lamps: 80% in the damp months of those two.
- **Phoenix is a coin toss at the dry end.** The model stores water in the walls by amount instead of by humidity, which flatters the warming; the reader's corrected run of the first version cost Phoenix half a point and Minneapolis one.
- Half the time step gives the same result.
- **Power may be higher:** the sheet's own figure is 1.3 L a kilowatt-hour at full load; the model reaches 2.5 and more, because it is cooler outdoors.
- **Windows sweat more:** air of 24 °C and 55% wets glass below 14.4 °C; SYS-005 was set up for 11.6. In the reader's run of the first version wet hours at the weakest edge rose from 4.5 to 9.7% in Denver and 13.7 to 19.6% in Minneapolis.
- **Left out of the model:** the bed as a room of its own (SYS-004 asks for it), the units switching on and off, warm air of one unit drawn in by the other.
- **Cooling in frost:** the pick does without it. The sheet's -25 °C stands beside swapped units of measure, so it needs the manual.

## At what humidity should drying start? (the food page's question)

**One setting, 53% for the climate units, all year, and a firm start: flat out about 5 points later.** The older model ran on a gentle ramp that reached full power only near 60%, so "44%" there was a much higher setting in truth.

| Climate units start at | Hours in the band, lowest city | Whole house, kWh a day |
| --- | --- | --- |
| 44% | 96.6 | 26.9 to 35.3 |
| 50% | 95.5 | 22.5 to 31.8 |
| **53%** | **95.2** | **19.9 to 25.7** |
| 55% | 91.2 | 19.8 to 24.9 |

So I agree with the food page that 44% wastes power, and disagree with going back to it in some months: 44% costs 7 to 10 kWh a day more than 53. If a damp month misses the band, 50% is the next step: 2 to 6 kWh more.

## Number changes for the shared list (entered on 2026-12-25, revision 17)

| | From | To |
| --- | --- | --- |
| Dryer, 24 kg | none, provisional | none; climate units and exchanger dry |
| Garden duct and flap | – | 3 kg, about $300, ASSUMED |
| Exchanger | 15 L/s | 15, and 45 from 6 to 22 h while the rooms are over 50% |
| Preheater | -7 °C | 0 °C while garden air is drawn |
| Climate units start drying | 44% | 53% (on 55, off 52); resting under 0 °C outdoors |
| Rooms' heating while damp | 20.5 °C | 24 °C |
| Garden fan | 30 L/s | 60 L/s |
| Garden lamps | 60% | full while both units work; 80% in damp months if the band is missed |
| Water from the units | unbooked | 2 to 11 L a day, 23 at most |
| SYS-004 | missed | reached on paper in the rooms with drying at night; bed open |
| SYS-010 | 29.5 dBA | 31 to 33 on damp nights: **missed** |
| HZ-18, SAF-25 | leak with the unit's fan on as a side case | this is now everyday running; SAF-25 stays open |

## Next steps

1. **Gas test with the unit's fan running,** on "high" and "medium". It decides whether anybody may be aboard while it dries, and whether the quieter step is allowed.
2. **Water weighed at the real unit** at 24 °C and 53%, one day. **The exchanger with garden air at 0 °C for a day,** core looked at for water. Both cost money, so the owner decides.
3. Noise at the pillow, measured. Food: count again with full lamps. CAD: duct and flap. Controls and electrical: the rules above. Plumbing: the indoor drain.
