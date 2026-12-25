# Fresh air: quiet, light, thrifty, no heater over the stairs

2026-12-25. Follows [air-exchanger.md](air-exchanger.md) and corrects it; climate has accepted the RenewAire EV Premium S provisionally. Everything is still to be bought, measured or asked of a maker. Sums: [quiet.md](../../sim/air-exchanger/quiet.md).

## In short

- **The preheater stays, but leaves the stairs.** Another make may sit beside a bend at 0.3 m, so it can go into the shelf over the bath. It warms the outdoor air to **-7 °C instead of -10**: at -10 the used air can already freeze in the core (CALCULATED).
- **Two soft silencers of about 1 kg each** instead of steel ones of 9 and 4.3 kg. The exchanger then makes **23 to 28 dBA at the pillow** (CALCULATED, wall and duct skin ASSUMED); 28.3 are allowed for everything but the garden. No reserve in the careful case: a mock-up must be measured.
- **All fresh air goes into the rooms,** as SAF-14 says, and a small bed fan brings room air to the bed. My earlier 10 L/s straight to the bed was against that rule.
- **Weight:** the exchanger's way falls from 43 to about **33 kg** (26 to 41, mostly ASSUMED).
- **Off-grid setting: the same as on a hookup,** 15 L/s, 16 to 20 W, 0.4 to 0.5 kWh a day; the preheater locked off on battery.

## The preheater away from the stairs

**Is the 1.2 m a rule for this pair?** Yes, as written. The [manual of RenewAire's own duct heater](https://renewaire.com/wp-content/uploads/2025/06/RH_Duct-Heater_138307_005_OCT20.pdf) wants 4 feet to any other installed equipment, and the same manual names warming the air ahead of an exchanger as a use. It is a rule of that heater; the exchanger's manual says nothing about heaters.

| | Heat, weight | Place | Verdict |
| --- | --- | --- | --- |
| **A heater that may sit closer:** [S&P DH6](https://northstock.com/content/product-catalogs/soler-and-palau/soler-and-palau-dh6-120v-installers-guide.pdf), 1 kW, 120 V, from 30 CFM, [$651](https://www.sylvane.com/products/soler-palau-dh6-120v-inline-duct-heater) | 145 W at -15 °C, 235 at -20; about 4.5 kg, ASSUMED | 292 x 292 x 203 mm in the shelf; its guide, read as text, asks for 0.3 m to bends and 13 mm above | **choice** |
| RenewAire's heater at the intake wall | the same | the intake wall is the wall over the stairs | out |
| Mixing in room air until it is -10 °C | 14% room air at -15 °C, 25% at -20 | a damper and a duct | **out:** the mixture holds 98 and 115% of what it can carry, so it makes frost itself |
| No heater | 0 W, 0 kg | none | **only if the frost test shows it** |

**Why not simply without.** My draft said so; the reviewer showed it wrong. Mean used air behind the core, against the most it can hold over ice:

| Outdoors | Leaves at | Rooms at 40% humidity | at 50% |
| --- | --- | --- | --- |
| -7 °C | 0 °C | 91% | 107%, but not below freezing |
| -10 | -2 | 102% | 121% |
| -15 | -6 | 127% | 154% |
| -20 | -10 | 164% | 201% |

With the maker's 74% heat and 58% moisture brought back. If moisture came back as well as heat, 93% at -15 °C and 40%. The maker's guide text says no frost above -23 °C under 40%. Both cannot be fully right, and cold corners are worse than the mean, so only a test decides. **Until it has passed, the bare core counts as good to -7 °C.**

- **Electricity:** 126 kWh a year in Minneapolis, 23 in Denver, under 1 in the other three cities, instead of 78 and 8 at -10 °C.
- **Off the grid it hardly ever has to run,** because nobody may sleep here on battery in frost. It is locked off on battery; people who are awake below -7 °C watch the airflow warning.
- **On shore power** sleeping is allowed to -15 °C only with both climate units working, -5 with the room unit alone (card 4). The climate sequence still says -20: to be made the same.
- **Over the stairs only a flat duct stays,** about 220 x 55 mm, tight under the ceiling, 100 to 110 mm with insulation. Layout's hole of 100 x 100 mm is too small for it. **It carries air at outdoor cold: with thin insulation it drips on the stairs.** 25 mm all round, sealed against damp, ASSUMED enough, to be worked out.

**If the core freezes all the same,** the spare fan is the only air left. That is a reason to **get up and leave or open the vent, not to sleep on.** F2 alone needs 423 W to warm its air at -15 °C and about 690 at -37; whether one lost climate unit still leaves that much heat is climate's sum. The exchanger may start again only after it has thawed, by a person's reset.

## Silencers: soft ones are enough

Maker's sound power at 40 CFM ([catalog](https://assets-f02205d260.cdn.insitecloud.net/865a262d843a36c/LIT112-SLBRGREVPremiumCatalog.pdf)), measured behind 1.5 m of insulated flexible duct. **That piece is part of the plan:** with a hard duct in its place the pillow gets 32 dBA.

| Two silencers | Weight of both | Pillow, everything from the exchanger |
| --- | --- | --- |
| none | 0 | 37 dBA |
| steel, 600 long, 229 mm thick ([Lindab SLU](https://itsolution.lindab.com/LindabWebProductsDoc/PDF/Documentation/ADS/Lindab/Technical/slu.pdf)) | 8.6 kg | 25 |
| steel, 900 long, 322 mm thick | 18 | 23 |
| acoustic flexible duct, 1 m ([Sonodec 25](https://www.decinternational.com/specifications/uk/sonodec_25.pdf)) | about 1.2, ASSUMED | 24 |
| **soft, 1.0 m, 25 mm of wool ([Systemair SCD 125](https://shop.systemair.com/upload/assets/SCD_SCHALLDAEMPFER_EN_2021-02_20210219_133212513.PDF))** | about 2, ASSUMED | **23** |

- **These sums believe the sheets in full. Careful figure: 27 to 29 dBA,** if a silencer takes off no more than 15 or 10 dB in any band, because sound finds ways round it, and if the soft duct's own skin keeps back only 15 dB. So soft and steel are equal within what is known, and **neither is shown to keep 28.3.**
- **The loudest single way is the box itself through the bed wall,** 22 dBA. The second board with mineral wool, 3 kg, takes off 2. Moving the box away from the bed wall would do more and save the board.
- **The rooms' outlet must sit behind the silencer.**
- **How sure:** walls, curtain, softness of the bed space are ASSUMED; most of the 22 is one deep band, 63 Hz. Sound through frame and screws is left out of the count. We run at 32 CFM instead of 40, perhaps 5 dB less, not counted.
- **Next proof:** a mock-up with the real fan, one silencer and a piece of bed wall, measured.
- **Left for climate units, refrigerator, pump and bed fan: 27 dBA at best, nothing in the careful case.** Nobody has worked those out.
- European make, class B-s1. A US seller and a US fire listing are still to be found. The sheet gives no weight and no outer size; about 180 mm ASSUMED.

## Air for the bed

SAF-14: outdoor air enters the rooms first, is never blown straight at the bed, and a small fan of its own brings the bed 10 L/s or more, 20 if a door can shut it off. The bed has a door that shuts at every smoke alarm, so **20 L/s.**

| Two sleepers, 8 hours, 1,500 ppm allowed | Curtain | Door with a 100 cm² gap |
| --- | --- | --- |
| **15 L/s fresh, bed fan 20** | 1,110 ppm | 1,200 |
| 12 L/s fresh, bed fan 20 | 1,230 | 1,320 |
| 15 L/s fresh, bed fan stopped | 1,380 | **2,700: too much** |

- **Door shut, one stopped bed fan: SAF-14 is NOT met** (1,800 ppm allowed with any one fan stopped). An alarm does not cure that. So the bed door stays open while people sleep and shuts only when a smoke alarm sends everybody out, or a second way for air is built.
- **It must stop on smoke and battery gas, and provisionally on refrigerant, and that stop must win over every start.** Today nothing stops it (N-19). So it may not hang on the relay of the spare fan, as I first wrote: the two fans must do opposite things in a refrigerant leak.
- Its own sound and watts (about 3 to 6 W, ASSUMED) are still unknown, because no fan is chosen.

## Spare fan F2

**A way out for its air:** a second spring damper of 125 mm from the used-air duct past the exchanger into its outlet. Example: [24 V, 1.5 W while open, €205](https://intelmann.net/en/AKDLL125-TF24). Without it the air leaves through gaps: 7 Pa in an ordinary tight house, 35 in a very tight one.

- **It opens only when F2 runs AND the exchanger is off.** Climate's sequence starts both fans at 1,400 ppm; with the damper open then, used air would slip past the core.
- **It should not blow into the exchanger's own cold, damp outlet:** ice there would shut both ways at once. A hole of its own, or a test that shows the shared outlet stays open.
- **If it sticks shut,** the air leaves through gaps as today, and F2's airflow sensor must notice when that is too little.
- **10 L/s instead of 7.5:** with the bed fan dead too, the bed behind its curtain reaches 1,620 ppm at 10 L/s and 1,860 at 7.5 (1,800 allowed). Behind a shut door both fail, 2,900 and more.

**Where this differs from the climate sequence.** Climate and controls decide:

| | Sequence today | Here |
| --- | --- | --- |
| Fresh air to the bed | 10 of 15 L/s straight there, bed fan 30 | all into the rooms, bed fan 20 (SAF-14) |
| Carbon dioxide 1,400 ppm | exchanger and F2 both on | the same, way-out damper stays shut |
| Carbon monoxide | all fans full, everybody out | the same, way-out damper shut while the exchanger runs |
| Refrigerant | bed fan and F2 "not decided" (N-17) | bed fan off, fresh air on: SAF-14, provisional until a technician agrees |
| Smoke, battery gas | exchanger and F2 off; bed fan not wired (N-19) | every fan off, both dampers shut, until a person resets |
| Power short in deep cold | exchanger off, F2 at 7.5 L/s | exchanger on: F2's cold air costs more heat than the exchanger's 16 W |

## Off the grid

| | Setting | Electricity |
| --- | --- | --- |
| **Always, day and night** | 15 L/s | 16 W; 20 or more with long ducts or a dirty filter. 0.4 to 0.5 kWh a day |
| **While people sleep** | bed fan 20 L/s as well | about 0.05 kWh |
| **Preheater** | locked off on battery | 0 |

- **Not slower.** 12 L/s would still keep the air fresh, but saves perhaps 4 W, 0.1 kWh a day, and breaks SAF-14's 15. Half speed in an empty house would save 0.04 kWh and somebody would forget it. Neither is worth it.
- **It earns its power in winter:** without it 15 L/s take 360 W to warm at 0 °C, with it about 90 (CALCULATED at 75% brought back).

## Every part that moves air, by weight

One list, [air-parts.csv](../../sim/air-exchanger/air-parts.csv), with number, range, source and the line of the weight list each part sits in. Only the exchanger and a few others are SOURCED; most are ASSUMED, because everything is still to be chosen.

| | Likely, kg | Range | Counted in |
| --- | --- | --- | --- |
| Fresh air: exchanger 14.5, preheater 4.5, silencers 2, ducts 4, collars and grilles 3, caps 1.5, board 3 | 32.5 | 26 to 41 | the 80 kg line |
| Spare fan with two dampers 5.5, hand vent in the front door 1 | 6.5 | 4 to 10 | the 80 kg line; ladders and ducts |
| Bed fan | 2 | 1 to 3.5 | the 80 kg line |
| Garden: stirring fans 2, outdoor damper 3, doorway fan with sensor 1.5 | 6.5 | 4 to 13 | the 80 kg line |
| Bath: fan 3, duct 1.5 | 4.5 | 3 to 6.5 | bathroom; covers and small parts |
| Kitchen: hood 4, duct 1.5 | 5.5 | 3 to 9.5 | worktop and hood; covers and small parts |
| Wet pad fan for hot nights | 6 | 3 to 11 | its own line |
| Mushroom box fan | 0.5 | 0.3 to 1 | trays and shelves |
| **All moved air** | **64** | | |

**What the other 37 kg are: mostly not air.** The 80 is a remainder, layout's climate blocks less the climate units. In it sit two electric wall heaters (6), refrigerant sleeves, seals and drip troughs (13, SOURCED), mounts of the climate units (10), refrigerant lines and condensate pump (6): **about 35 kg.** With the air parts the line comes to **82 instead of 80** (62 to 109). A plausible split, not a check: most numbers are ASSUMED, and climate's 9 kg for "damper, lines, drain pump" were split by judgement. Keep 80.

**What could go:** 11 kg of silencer steel, out already. The second board, 3, if the box moves away from the bed wall. The old air duct to the bed, 3, still stands in "ladders, handrail, vent, duct" and is replaced by the bed fan. The preheater, 4.5, only after the frost test. The ceiling duct to shelves outside the garden, 5, stands in no weight line: not needed unless garden still wants those shelves. **Watch for double counting:** the weight list plans +6 kg of electric heaters when the diesel heater goes, and two of 3 kg each are in this line already. Not in the list: a fan for the battery's place, if it gets one.

## Place

Layout's plan `gate2/interior-short` af72790. The first sketch filled the shelf over the bath and left 30 mm for a bend; it is withdrawn. For layout:

- **Exchanger** 571 x 603 x 241 mm, lying, door down with room to swing 90°, at least 1 m of duct on each of the four openings. Not on the bed wall if it can be helped.
- **Two soft ducts** of 2.5 m each, about 180 mm thick, may bend gently: into the rooms, and from the bath.
- **Preheater** 292 x 292 x 203 mm in the intake duct, 0.3 m straight before and after.
- **F2** with intake and, better, a way out of its own, two dampers of 125 mm.
- **Outlet** not right over the opening bath window, and apart from the bath fan's hole.
- **Not shown that all this fits in the shelf.** A drawing must show it.

**Refrigerator:** the Dometic NRX 80E needs a niche of about 495 x 590 x 640 mm. Its [manual](https://manuals.plus/m/66e96144f49ae57d7736b2c3706d7fe19a769dcc781d57d8e41917fc699e41de) asks for 50 mm of air behind; in a row 560 deep the front stands about 30 mm proud.

## What a real frost test must show

For the test thread. One real exchanger with ducts, preheater, dampers and filters that are half loaded, in a cold room; no people breathe its air. Before it is built in.

| Part | How | Passes when |
| --- | --- | --- |
| A. With preheater | Outdoor air -10, -15 and -20 °C at 80% humidity or more; rooms 20 °C at 50%; 72 hours each. Twice a day an hour at 60%, and a shower's steam for 15 minutes | 15 L/s or more in both air streams, within 10% of each other; pressure across the core rises 20% at most and has stopped rising; no ice in the opened core, no water dripping |
| B. Without preheater | The same at -7, -10 and -15 °C, rooms at 40, then 50%, 72 hours each or until the flow falls | no pass mark: it finds how far the bare core may go, and whether the heater can be left out |
| C. Frozen on purpose | -20 °C, 60%, heater off, until the flow fails | F2 and the way-out damper take over within 60 seconds of too little air, 10 L/s or more; the alarm sounds; hours written down |
| D. One fan dead, each in turn; inverter off | -15 °C | the other fan stops too, preheater off by itself, F2 runs, 10 L/s or more; ten of ten |
| E. Way-out damper | 8 hours of air at 20 °C and 50% going out at -20 °C, stop, 1 hour, start; ten times. Then shut for three days beside the exchanger's cold, damp outlet, and start | opens every time; shuts within 60 seconds without power; overpressure 10 Pa or less |
| F. Alarms, during A and C, bed fan running | smoke; battery gas; refrigerant | smoke and battery gas: every fan off, both dampers shut, nothing starts until reset. Refrigerant: fresh-air fans run on, **bed fan stops** although F2 asks for air. Ten of ten each |
| G. Heat and moisture | thermometers and humidity in all four ducts during A | 74% of the heat and 50% of the moisture or more brought back; watts written down |
| H. Thaw | after C | 15 L/s again, no water in the ducts |

One miss in A or C to F fails the test. The heater needs 30 CFM (14.2 L/s), so it never runs at 12 L/s. **A pass speaks for this one unit under these conditions, not below -20 °C.** Ten of ten means only that a failure in more than about one of four tries is unlikely. A core that ice has cracked is not used in the house. **Needs:** cold room with a second, humid room or box, flow meters in four ducts, about 30 days of running, 6 weeks. **Cost:** exchanger and heater $1,757 (SOURCED), cold room and meters $4,000 to $10,000 (ASSUMED). Heating technician or test laboratory. It does not replace PT-19 and PT-22 in the finished house.

## Hot water valves XV-105 and XV-106

Plumbing's terms: leaves its seat from 0 bar and passes enough at about 0.1 bar; shut within 2.0 s of the trip, relay included; 100 °C; seal of EPDM for drinking water; two different makes.

| | Holds with | Verdict |
| --- | --- | --- |
| [Bürkert 6213 with kick and drop coil](https://www.burkert.com/en/Media/plm/DTS/DS/dsackd-coil-eu-en.pdf), G 1/2, 0 to 10 bar, Kv 3.6 | 20 W for half a second, then **2 W** | **Candidate for XV-105,** the low-power sister of today's choice. Listed with an FKM seal only; EPDM with this coil "on request", so **to be asked, with Kurt's yes.** 100 °C needs the epoxy coil. |
| [Danfoss EV250B](https://www.modernplant.ie/files/resources/Danfoss_EV250B_Data_Sheet_sm.pdf), 1/2 in, EPDM, from 0 bar, to 140 °C, Kv 4 | 18 W with direct current | **Fits XV-106 but is thirsty.** Drinking water approval still to be read |
| the same with a [power-saving plug](https://www.solenoid-valve.world/din2-pwm), £35 | about 6 W at its 35% step | not another maker's sealed coil, so plumbing wants the trip contact between plug and coil: not possible with this plug |
| [SMC VXEZ](https://www.smcpneumatics.com/pdfs/VXE.pdf), from 0 bar | 0.3 W | **out:** water up to 60 °C only |

**So the saving on valves shrinks.** The power report counted 2 W for each of the four, 0.56 kWh a day in all.

| | The four valves | Saved a day |
| --- | --- | --- |
| **Both hot valves ordinary, 8 W each: count this** | 19.3 W | **0.24 kWh** |
| XV-105 the 2 W Bürkert, if the maker confirms EPDM | 13.3 W | 0.40 |
| and XV-106 the 18 W Danfoss | 23.3 W | 0.13 |

The Bürkert coil has electronics inside, too: plumbing takes such a coil only if the trip contact cuts its supply and a test shows the closing time at 0.1 bar. Its 0.1 to 0.2 s are for 6 bar. **Next step: ask makers, once Kurt allows contact.**

## Open

1. Climate: one sleeping limit in frost everywhere; the table of differences above; heat left for F2 when a unit is lost.
2. Humidity: below -10 °C drier rooms help, but SYS-004 asks for 40 to 60%, and the dehumidifier starts at 53%. No number is asked for here; the heater is sized for 50%.
3. Layout: does it fit; larger hole; can the box leave the bed wall.
4. A mock-up for the sound; sound of climate units, refrigerator, pump and bed fan.
5. Weight, outer size and US fire listing of the soft silencer; preheater weight and listing; a bed fan and F2 by name.

**Checked:** two separate reviews, 10 and 12 findings, all worked in. The second turned the heater question round. The corrected version still needs a second review.

Files: `sim/air-exchanger/quiet.py`, `quiet.md`, `air-parts.csv`, `tests/test_quiet_air.py`.
