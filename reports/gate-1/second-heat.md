# A second heat source for deep frost

**Question:** below about -25 °C the climate units stop and one diesel heater is the only heat. What happens when it fails, and may people sleep there?

**Answer:** set a limit instead of carrying a second burner. **Sleeping there ends at a forecast low of -15 °C with both climate units on shore power, -5 with the room unit alone on shore power, +10 on battery until lamps, dehumidifier and water heater are locked off by wire, then +2 with both and +5 with the room unit alone, never in frost with only the garden unit or none.** No exception for shore power. The older limit of -20 °C had no reserve once the diesel heater may not run while people sleep; where it still stands below it is history.

## Climate units as the only heat at night (2026-12-25, after a separate review)

**Checked twice by separate reviewers. The second one found:**

- **The two battery rows count only once lamps, dehumidifier and water heater are locked off by wire for the night.** The load shedding as drawn lets them run down to 35%. With four hours of lamps half B lasts 9 hours at -3 °C instead of 13, with the dehumidifier as well only 3. **Until that lock exists, nobody sleeps on battery when the forecast low is under +10 °C** (ASSUMED: from there the bed stays near 15 °C without any heat).
- **Shore power needs the same kind of lock.** The inverters may take 12 A each, charging included. With one 1,250 W heater that is 34 A, with both heaters 43, on a post that carries 24 for hours. The lock must limit both inverters together to 13 A beside one heater and 5 A beside two. Whether they can be set that low is still unknown. **Until then no electric heater runs at night on a 30 A post.**
- **After the post fails the hours depend on the charge at that moment,** see below. So hold 90% on shore power and sound an alarm at 80%.

16 °C at the pillow for 12 hours at a steady temperature, curtain with the bed fan on, 15 L/s of fresh air, shell 15% leakier, aged battery at 90% in the evening (CALCULATED, `sim/moisture/night_limit.py`):

| | Holds down to, normal frost on the coil | Thick frost | **Forecast low allowed** |
| --- | --- | --- | --- |
| Both units, shore power | -20 °C | -20 °C | **-15 °C** |
| Room unit alone, shore power | -11 °C | -8 °C | **-5 °C** |
| Both units, battery, load shedding as drawn | -4 °C | -2 °C | **+2 °C** |
| Room unit alone, battery, as drawn | -1 °C | 0 °C | **+5 °C** |

**Plainly: nobody sleeps there on battery heat when frost is forecast.** That rules out about 150 nights a year in Minneapolis and Denver, 49 in Atlanta, 22 in Seattle, 4 in Phoenix. The battery rows count a pack that gives 10% less because it is cold (ASSUMED); with 20% less one more degree or two is lost. **The two rows on shore power count on no electric heater.** Both units take about 18 A of the 24.

- **The reserve:** 5 K for a wrong forecast with normal frost, or thick frost with a right forecast. Not both together; then the alarm must wake people in time.
- **Why the battery limits rose from -10 and 0 °C the same day:** the electrical design switches the garden unit off at 35% and the room unit at 25%, not at 20%, and a night is nearer 12 than 10 hours. With a forecast 5 K wrong the heat would have stopped while people slept.
- **Night mode, a wish to controls and electrical:** everything else off first, lamps and dehumidifier locked off, both units allowed down to 20%. It would hold about 4 K colder with both units, before the 10% for cold. Still to be built, so not counted.
- **Alarms at the bed:** a unit stops, a half is at 40%, the bed is at 15 °C for 20 minutes, shore power is lost. Without any heat at -10 °C the bed is under 16 °C after about half an hour, at 12 after 4 hours, at 10 after about 7 (reviewer, bed's heat store ASSUMED). There is time to leave if somebody is woken.
- **Shore power lost at night: wake people. The battery limits count at once.** Hours until heating is switched off, by the charge when the post fails (reviewer's sum, normal and thick frost):

| Charge | Both units, -15 °C | Room unit alone, -5 °C |
| --- | --- | --- |
| 90% | 6 to 7 | 8 to 9.5 |
| 60% | about 3 | 4.5 to 5 |
| 50% | about 1.7 | 3 to 3.7 |
| 35% | 0 | about 1.4 |

  With no heat at -15 °C the bed falls from 16 to 12 °C in 2 hours, 10 in 3, 5 in 7. **People get up at once and leave.**
- **The garden unit alone does not count:** its heat must pass the doorway, the garden would need to be about 6.5 K warmer than the rooms, and its own thermostat may stop it earlier. With both units running the table does count its heat; that is not shown until it follows a sensor in the rooms.

**One night on aged halves, kWh** (`night_battery.csv`; a full half holds 11.0):

| Both units, normal / thick frost | Units draw together | Half A uses | Half B uses | Left in the morning, A / B, thick frost | Garden unit off at 35% after |
| --- | --- | --- | --- | --- | --- |
| 0 °C | 4.6 / 5.5 | 3.6 / 4.1 | 4.0 / 4.4 | 53 / 50% | 18 / 16 h |
| -5 °C (forecast 5 K wrong) | 7.0 / 8.5 | 4.8 / 5.6 | 5.8 / 6.5 | 40 / 31% | 12.7 / **11.2 h** |
| -10 °C | 9.8 / 11.9 | 6.2 / 7.3 | 7.7 / 8.8 | 24 / 10% | **9.4 / 8.3 h** |

- **Electric heaters on shore power, as the reserve for a failed unit:** two fixed ones, 1,000 and 1,250 W, in the rooms, 0.9 m from bedding, one near the bed's opening, never in the bed space. Each on its own circuit ahead of the inverters, dead without shore power. **Both together leave no room for a climate unit** (about 30 A against 24); a lock allows one unit and one heater, 19 to 21 A if nothing charges, which hold 16.6 °C at the pillow at -15 °C and 16.1 at -20 (14 with thick frost and the 1,000 W one), or two heaters and no unit. About 4 kg. Wires and breakers are still to be drawn.
- **What could win nights back on battery** (`night_mode.csv`, aged and cold, still to be built, not counted; lowest temperature held with normal / thick frost):

| | Today, switch-off at 25 and 35% | Night mode, both units to 20% | Room unit alone to 15% |
| --- | --- | --- | --- |
| Both units, no heat recovery | -4 / -2 °C | -8 / -6 °C | |
| Both units, air exchanger that keeps 74% | -6 / -4 °C | **-10 / -8 °C** | |
| Room unit alone, no heat recovery | -1 / 0 °C | -2 / 0 °C | -3 / -1 °C |
| Room unit alone, with the exchanger | -4 / -2 °C | -5 / -3 °C | **-6 / -4 °C** |

  With the 5 K of reserve the best case would allow a forecast low of about -5 °C with both units and -1 with the room unit alone. The exchanger's own preheater does not matter here: it starts near -10 °C.
- **Alarms that do not cry wolf:** 16 °C at the pillow is normal near the limits, so the cold alarm sounds at 15 °C for 20 minutes or 13 °C at once (ASSUMED). A defrost pause lasts [15 minutes at most at one maker](https://assist.fujitsugeneral.com.au/support/solutions/articles/6000134807-wall-mounted-split-defrost-flow-sequence); ours is still unknown.
- Nights a year with a low under 0 / -5 / -10 / -15 °C: Minneapolis 153 / 91 / 53 / 30, Denver 154 / 68 / 19 / 4, Atlanta 49 / 10 / 1 / 0, Seattle 22 / 2 / 1 / 0, Phoenix 4 / 0 / 0 / 0.
- Not modelled: heating pauses while a unit defrosts, and both may defrost at once. ASSUMED: frost on the coil takes 15% of the heat, thick frost 30%; an aged battery keeps 80%; colder than -15 °C our own straight line through the maker's figures.

**The exception for shore power is withdrawn (2026-12-25).** No heater may stand in the bed space, because nothing there may start a fire. All a 30 A connection carries is 2.25 kW. On the old house that holds the rooms at 18 °C down to -30 °C, but the gooseneck house with its raised bed loses about a fifth to a quarter more. **At -25 °C it needs 2.2 to 2.4 kW, so there is no margin left,** and one dead heater or a lost connection leaves only the diesel heater. The table is our own sum; a reviewer's holds 18 °C in the rooms at -25 °C, just:

| Outside, 2.25 kW in the rooms, shell 15% leakier | Rooms | Bed, door open | Bed, curtain and bed fan | Bed, curtain, fan off | Bed, door shut, bed fan on | Bed, door shut, fan off |
| --- | --- | --- | --- | --- | --- | --- |
| -20 °C | 18 °C | 17 | 16 | 14 | 15 | 8 |
| -25 °C | 16 °C | 15 | 14 | 12 | 13 | 5 |
| -30 °C | 11 °C | 10 | 9 | 7 | 8 | 0 |

**The bed must stay at 16 °C or more at the pillow (SAF-14).** At -20 °C that needs the door open, or the curtain with the bed fan on. A curtain alone gives 14 °C, a shut door with the fan 15: **unmet.** So below about -10 °C outside door and curtain stay open, fresh air goes into the rooms, and a stopped bed fan gives an alarm.

CALCULATED, steady state, one separate review (`sim/moisture/bed_far_heater.py`); fresh air enters in the rooms. Blown straight to the bed it makes the bed 3 to 13 K colder. To be repeated on the chosen house.

SIMULATED on the old bumper-pull body from ASSUMED inputs (`sim/moisture/second_heat.py`). One separate review; its points on the battery are written in. Everything is still to be measured, and nothing here calls any state safe.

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
| Diesel heater out, house power on, -20 °C or warmer | Run one unit on one battery half. For people who are awake. When that half reaches 30%, or a unit fails, leave or plug in; the other half with the other unit covers the packing. **That is after about 6 hours, so in the middle of the night** |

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

## Why the older limit was -20 °C (history)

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

**Still to prove:** the units' heat below -15 °C and with iced coils, the heat loss of the real shell, the lock described under the evening rule, the bed space over the truck, which loses more than this body.
