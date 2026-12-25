# A second heat source for deep frost

**Question:** below about -25 °C the climate units stop and one diesel heater is the only heat. What happens when it fails, and may people sleep there?

**Answer:** set a limit instead of carrying a second burner. **Sleeping there ends at a forecast low -15 °C with both climate units on shore power, -10 on battery, -5 with one unit on shore power, 0 with one on battery, never in frost with none.** No exception for shore power. The older limit of -20 °C had no reserve once the diesel heater may not run while people sleep; where it still stands below it is history.

## Climate units as the only heat at night (2026-12-25, not reviewed yet)

16 °C at the pillow for 10 hours, curtain with the bed fan on, garden doors open, shell 15% leakier (CALCULATED, `sim/moisture/night_limit.py`):

| | Holds down to, normal frost on the coil | Thick frost | **Forecast low allowed, 5 K kept for a wrong forecast** |
| --- | --- | --- | --- |
| Both units, shore power | -20 °C | -20 °C | **-15 °C** |
| Both units, aged battery | -17 °C | -14 °C | **-10 °C** |
| One unit, shore power | -13 °C | -9 °C | **-5 °C** |
| One unit, aged battery | -6 °C | -4 °C | **0 °C** |

**One aged battery half through a 10 hour night at a steady temperature, kWh** (`night_battery.csv`; both halves hold 11.0 each when full, 7.7 between 90 and 20%):

| | Units draw together | Other night loads, half A / B | The fuller loaded half uses | Left in the morning | Reaches 20% after |
| --- | --- | --- | --- | --- | --- |
| Both units, -10 °C, normal / thick frost | 7.3 / 8.9 | 1.1 / 2.4 | 5.4 / 6.2 | 41 / 34% | 14 / 12 h |
| Both units, -15 °C (forecast 5 K wrong) | 9.8 / 11.9 | 1.1 / 2.8 | 6.9 / 7.9 | 28 / **18%** | 11 / **9.7 h** |
| Both units, -20 °C | 12.8 / 15.5 | 1.1 / 3.3 | 8.6 / 10.1 | **12 / -2%** | **9.0 / 7.6 h** |
| One unit, 0 °C | 3.4 / 4.1 | 1.4 on its half | 4.8 / 5.5 | 47 / 40% | 16 / 14 h |
| One unit, -5 °C (forecast 5 K wrong) | 5.2 / 6.3 | 1.9 on its half | 7.1 / 8.2 | 26 / **16%** | 11 / **9.4 h** |

**So -10 and 0 °C hold.** Only thick frost and a forecast 5 K wrong together miss by a quarter to half an hour. The 6 hours named elsewhere are another case: one unit alone at -20 °C on one aged half.

- Two electric heaters of 2.25 kW on shore power hold 16 °C at the pillow down to -21 °C by themselves; with them on board and tried that evening a failed unit does not lower the -15 °C.
- Nights a year with a low under 0 / -5 / -10 / -15 °C: Minneapolis 153 / 91 / 53 / 30, Denver 154 / 68 / 19 / 4, Atlanta 49 / 10 / 1 / 0, Seattle 22 / 2 / 1 / 0, Phoenix 4 / 0 / 0 / 0.
- ASSUMED: frost on the coil takes 15% of the heat, thick frost 30%; an aged battery keeps 80%; colder than -15 °C our own straight line through the maker's figures.

**The exception for shore power is withdrawn (2026-12-25).** No heater may stand in the bed space, because nothing there may start a fire. All a 30 A connection carries is 2.25 kW. On the old house that holds the rooms at 18 °C down to -30 °C, but the gooseneck house with its raised bed loses about a fifth to a quarter more. **At -25 °C it needs 2.2 to 2.4 kW, so there is no margin left,** and one dead heater or a lost connection leaves only the diesel heater. The table is our own sum; a reviewer's holds 18 °C in the rooms at -25 °C, just:

| Outside, 2.25 kW in the rooms, shell 15% leakier | Rooms | Bed, door open | Bed, curtain and bed fan | Bed, curtain, fan off | Bed, door shut, bed fan on | Bed, door shut, fan off |
| --- | --- | --- | --- | --- | --- | --- |
| -20 °C | 18 °C | 17 | 16 | 14 | 15 | 8 |
| -25 °C | 16 °C | 15 | 14 | 12 | 13 | 5 |
| -30 °C | 11 °C | 10 | 9 | 7 | 8 | 0 |

**The bed must stay at 16 °C or more at the pillow (SAF-14).** At -20 °C that needs the door open, or the curtain with the bed fan on. A curtain alone gives 14 °C, a shut door with the fan 15: **not met.** So below about -10 °C outside door and curtain stay open, fresh air goes into the rooms, and a stopped bed fan gives an alarm.

CALCULATED, steady state, one separate review (`sim/moisture/bed_far_heater.py`); fresh air enters in the rooms. Blown straight to the bed it makes the bed 3 to 13 K colder. To be repeated on the chosen house.

SIMULATED on the old bumper-pull body from ASSUMED inputs (`sim/moisture/second_heat.py`). One separate review; its points on the battery are written in. Nothing is measured, and nothing here calls any state safe.

## How fast the rooms cool

House at 18 °C, no sun, two people. Hours until the rooms pass 10 °C / 5 °C / 0 °C, for a shell that loses 15% more than planned:

| Outside | Both out, vent open a hand's width | Diesel out, 1 kW from the house battery | On shore, 1.5 kW |
| --- | --- | --- | --- |
| -20 °C | 4.8 / 11 / 19 | 18 / 60 / never | stays above 10 |
| -25 °C | 3.8 / 8.6 / 15 | 11 / 26 / 69 | 47 / never / never |
| -30 °C | 3.1 / 7.0 / 12 | 7.3 / 17 / 31 | 18 / 57 / never |
| -34 °C | 2.7 / 6.0 / 10 | 5.7 / 13 / 23 | 12 / 29 / never |

With 3 kW the rooms stay at 18 °C even at -34 °C. **With 2.25 kW** (all that a 30 A connection carries) they hold 18 °C down to -30 °C. At -34 °C they fall to 16 °C after a day and 15 after three. That is the old house; see the table above for the new one. "Never" means within three days.

## When to leave

| Case | Time |
| --- | --- |
| **Both out:** no diesel heater, no house power | **Leave now, out within 2 hours.** At -30 °C the rooms are at 10 °C after 3 hours |
| **Diesel heater out, house power on, under -20 °C outside** | 1 kW heater on in the open rooms, **out within 2 hours too.** The heater only gives spare time: at -30 °C the rooms are at 10 °C after 7 hours instead of 3 |
| **Shore power lost, diesel heater runs** | An alarm with its own battery wakes people at once, and again when a room passes 15 °C. One stays awake, all pack, and leave at first light or within 6 hours |
| Diesel heater out, house power on, -20 °C or warmer | Run one unit on one battery half. When that half reaches 20%, or a unit fails, leave or plug in; the other half with the other unit covers the packing. **That is after about 6 hours, so in the middle of the night** |

The 1 kW heater is not the second source, because it empties the battery. It is not used in the shut bed space: with the fans as designed the air there goes stale or too cold.

**Carbon monoxide comes first:** everybody out at once, the meter is read from outdoors, then the table applies.

**An empty house** is drained before people leave when frost is forecast and there is no shore power.

## Options

| | Weight | Power | Space | Fire and carbon monoxide | Works at -34 °C, alone |
| --- | --- | --- | --- | --- | --- |
| **1. Limit of -20 °C, shore heaters below it** | **about 4 kg** (ASSUMED) | 2.25 kW, 19 A of the 24 A a 30 A inlet carries for hours | two heaters, fixed | Hot surface, no fumes. Own circuits, 0.9 m from bedding, never loose | Yes, only where there is shore power |
| 2. Limit only | 0 | none | none | None added | Nobody is there |
| 3. Second small diesel heater, class [Autoterm Air 2D](https://www.caravanrvcamping.com.au/product/autoterm-12v-2kw-diesel-heater-with-rotary-controller), 0.8 to 2 kW | about 23 kg with its own tank, 12 V battery, housing and exhaust (ASSUMED from the first one's list) | 10 to 29 W | a second box under the floor | **A second burner and exhaust.** Snow or waxed fuel can stop both. The gas alarm must stop both | Rooms at about 8 °C after three days with 2 kW (between our 1.5 and 3 kW runs) |
| 4. Propane heater, vented | about 35 kg with a cylinder | a few W | a gas locker outdoors | Gas in a house without gas; the one read burns indoors | **Doubtful:** at -34 °C the cylinder gives about [8 psi](https://www.regoproducts.com/content/dam/pes/pdfs/L-545_Servicemans_Manual.pdf) against 28 at -18 °C |
| 5. Wood stove | 15 to 25 kg | none | clearances the plan does not have | Burns indoors, needs tending at night | Yes, while someone feeds it |

| Score, 1 to 5, ASSUMED | Safety of people 40% | Works when needed 30% | Weight and space 20% | Effort 10% | Sum |
| --- | --- | --- | --- | --- | --- |
| **1. Limit and shore heaters** | 5 | 4 | 4 | 4 | **4.4** |
| 2. Limit only | 5 | 3 | 5 | 5 | 4.4 |
| 3. Second diesel heater | 3 | 4 | 2 | 2 | 3.0 |
| 4. Propane | 2 | 2 | 1 | 2 | 1.8 |
| 5. Wood stove | 1 | 3 | 1 | 2 | 1.7 |

**Option 2 is taken since 2026-12-25.** Option 1 tied with it, but its heaters turned out too weak for the gooseneck house. Electric heaters on shore power may still help down to -20 °C. Leave room for option 3 if someone wants to live off-grid in such cold.

## Why -20 °C

- **One** climate unit gives about 1.65 kW at -20 °C and holds the rooms near 17 °C, on about 1.0 kW of electricity. **The battery is two halves that run apart, one unit on each** (DEC-024). One aged full half runs its unit for 8 hours, 12 when new; with frost heaters and other loads about 6 when aged (CALCULATED). **So a night at -20 °C takes one whole half and part of the other, and both units must work.** At -25 °C one unit leaves 9 °C after three days, and the maker's range ends there.
- The maker publishes 1.82 kW and a COP of 2.07 at -15 °C ([sheet](https://hvacdirect.com/media/pdf/Infinity-DIYC-STDSZ-Sub-09W-HP115B-09Z-HP115B-072325.pdf)). **Colder values are our own straight line** (ASSUMED).
- The 5 K between -20 and -25 °C are for a wrong forecast.

| Nights a year with a low under | -15 °C | -20 °C | -25 °C | -30 °C |
| --- | --- | --- | --- | --- |
| Minneapolis | 22.5 | 11.8 | 3.0 | 1.0 |
| Denver | 2.8 | 0.8 | 0 | 0 |

Weather of 2023 to 2025. Seattle and Atlanta had none under -15 °C.

**Rule for the evening:** both climate units tried in heating, each battery half at 90% or more, then read the limit in the table above. A unit that fails moves the limit at once.

**On shore power, two electric heaters as a help down to -20 °C, none in the bed space:** they take 19 A, box and pipe warmers 1.7, fans and controllers 1.8, together 22.5 A of the 24 A that a 30 A connection may carry for hours. The water heater's 6.3 A no longer fits. **So heat the water before the night; no hot water and no battery charging while both heaters run.** A lock must do this (sums by the electrical work).

**Unproven:** the units' heat below -15 °C and with iced coils, the heat loss of the real shell, the lock described under the evening rule, the bed space over the truck, which loses more than this body.
