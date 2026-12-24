# Three days on the strict power mode, and dry windows in winter

**Answer 1, summer:** without cooling the house is **dangerous in a Phoenix July and in an Atlanta July**. Rooms reach 48 to 57 °C in Phoenix and 40 to 49 °C in Atlanta. Opening windows does not fix it. **With bare glass, rooms at 28 °C can pass 32 °C 40 minutes after cooling is lost at noon.** Outside screens on all glass double that in Phoenix and more than triple it in Atlanta. Only cooling that keeps running solves it.

**Answer 2, winter:** in a Minneapolis January the diesel heater holds 18 °C for three days with 8 to 14 L of fuel. Fresh air can come from a 5 W fan.

**Answer 3, damp:** the garden's humidity limit follows the outdoor temperature in winter. That costs almost nothing with winter crops and takes the skylight corner from wet half the time to 6%. Gutters are still needed.

SIMULATED from ASSUMED inputs with the house model of DEC-007, on **floor plan B of the old bumper-pull body**. It must be repeated on the chosen trailer. Nothing is measured. Nothing here calls any state safe.

## Three days in July without cooling

Every 72-hour stretch of three Julys runs on its own from midnight, starting at 25 °C, with real weather and sun. 15 L/s of fresh air and 100 W of equipment stay on. Two cases:

- **Automatic:** inside shades close by themselves and let 25% of the sun through; plants give off half their water by day.
- **Hard, for safety:** all glass bare, plants wilted, sun heating roof and walls, 150 W of body heat, twice the sweat.

| Highest room temperature, middle / worst stretch | Automatic | Hard |
| --- | --- | --- |
| Phoenix, everything shut | 48 / 52 °C | **54 / 57 °C** |
| Phoenix, windows open when cooler outside, 150 L/s | 44 / 48 °C | 46 / 50 °C |
| Phoenix, the same with 300 L/s | 43 / 47 °C | 45 / 49 °C |
| Atlanta, everything shut | 40 / 44 °C | **45 / 49 °C** |
| Atlanta, windows open when cooler outside, 150 L/s | 35 / 39 °C | 37 / 41 °C |
| Atlanta, the same with 300 L/s | 35 / 38 °C | 37 / 40 °C |

- **Feels like,** by the US heat index: shut, 50 to 65 °C, partly beyond the range the index was made for.
- **Nights do not help enough:** shut, the warmest night of the worst stretch stays above 43 °C in Phoenix and 35 °C in Atlanta, automatic case.
- **Even darkest days are hot:** shut, 43 °C in Phoenix and 35 °C in Atlanta, automatic case.
- The [WHO](https://www.who.int/news-room/q-a-detail/heatwaves-how-to-stay-cool) advises rooms below 32 °C by day and 24 °C at night, above all for small children, people over 60 and the ill (as read by the reviewer).

### How soon to leave

Everything shut. Hours until the rooms pass 30 / 32 °C, shortest of all July days, standard time. The full table is `sim/moisture/three_days_leave.csv`.

| Cooling lost at | Phoenix, automatic, from 25 °C | Phoenix, hard, from 28 °C | Atlanta, automatic, from 25 °C | Atlanta, hard, from 28 °C |
| --- | --- | --- | --- | --- |
| midnight | 7.0 / 8.0 | 2.3 / 6.8 | 7.5 / 8.6 | 6.3 / 7.5 |
| 6 in the morning | 2.0 / 2.9 | 0.8 / 1.7 | 2.1 / 3.0 | 0.8 / 1.8 |
| noon | 1.4 / 2.6 | **0.3 / 0.7** | 2.1 / 3.4 | **0.3 / 0.8** |
| 6 in the evening | 7.0 / 12.7 | 0.7 / 6.5 | 13.1 / 14.1 | 12.1 / 13.2 |

A house that is already at 30 °C passes 32 °C in 0.3 h (Phoenix) or 0.4 h (Atlanta) at noon. With only half the heat stored in walls and furniture, the hard case from 28 °C takes 0.23 h to 30 °C and 0.47 h to 32 °C.

### The rule for leaving

1. **Alarm** whenever cooling is lost in the hot season, or any room passes 28 °C. Hot season: any outdoor reading above 25 °C in the last 7 days.
2. **Close the outside screens first,** by hand if there is no power.
3. Small children, older, ill or pregnant people and pets leave at the alarm, to a cool place or car.
4. Everybody leaves if cooling is not back within 30 minutes, or when a room passes 30 °C, whichever comes first. The 30 minutes count only while a room is above 26 °C or it is warmer outside than inside.
5. Nobody, and no pet, may be left inside unable to open the door or relying on the cooling.

Tested on April to October in four cities, bare glass (`leave_rule.py`). Shortest time left between being told to go and 32 °C:

| House was at | 20 °C | 23 °C | 25 °C | 27 °C |
| --- | --- | --- | --- | --- |
| Minutes left | 110 | 65 | 35 | 20 |

The 30 minutes, 28 and 30 °C are our own choice, not a medical rule. A trigger for damp heat is still missing.

### What slows the heating

Cooling lost at noon at 28 °C, hard case. Hours to 32 °C, shortest / middle July day (`slow_heat.py`):

| Closed at the alarm | Phoenix | Atlanta |
| --- | --- | --- |
| Nothing | 0.7 / 0.7 | 0.8 / 0.9 |
| Skylight screen only | 0.9 / 1.0 | 1.1 / 1.5 |
| Inside blinds on all glass | 0.9 / 1.0 | 1.3 / 1.7 |
| **Outside screens on all glass, about 8 kg** | **1.5 / 1.8** | **2.8 / 23** |
| The same and a white outer skin | 1.7 / 2.1 | 3.7 / 24 |

To 35 °C, Phoenix, shortest day: 1.4 h with bare glass, 4.9 h with outside screens. More foam or wax that melts did not help. Fabric used: Soltis 92 class, 0.42 kg/m², 5% of the sun's heat through (SOURCED weight, ASSUMED factor).

**Screens and food.** The garden window stays open while the cooling works and its screen closes on the alarm. All other glass, skylight included, is screened when it is above 22 °C outside. Light reaching the garden over the year, mol/day:

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Plan until now | 22.4 | 19.2 | 18.8 | 15.4 | 17.3 |
| **Proposed** | **28.5** | **24.2** | **22.5** | **27.3** | **23.7** |
| All glass screened above 22 °C | 23.2 | 19.3 | 20.7 | 14.9 | 16.9 |

Screens come in above 10 m/s of wind and for the road. **On a hot windy day the glass is bare, so the shortest times above apply.** That gap is open.

## Power for cooling

The unit has to keep the rooms at 27 °C, because at 28 °C the alarm already sounds. Three days in July, cooling with its fan / whole house with 100 W of equipment and losses, kWh/day (`frozen_loads.py`; every hour in `frozen_cooling_phoenix.csv` and `frozen_cooling_atlanta.csv`):

| | Phoenix, most cooling | Phoenix, August average | Phoenix, most need for its sun (2.6 kWh/m²) | Atlanta, most cooling |
| --- | --- | --- | --- | --- |
| Inside shades | 11.9 / 15.6 | 8.7 / 12.1 | 6.3 / 9.4 | 7.8 / 11.1 |
| Bare glass, hard case | **14.2 / 18.1** | 11.8 / 15.4 | 7.2 / 10.5 | 10.3 / 13.8 |
| **Screens, garden window open, hard case** | 10.6 / 14.1 | 8.4 / 11.7 | 5.6 / 8.8 | 6.9 / 10.1 |
| All glass screened | 9.6 / 13.0 | 7.3 / 10.6 | 5.0 / 8.1 | 5.9 / 9.0 |

Holding 27 instead of 28 °C costs 0.9 kWh/day or more. With bare glass in Phoenix the unit is at its limit and the rooms still reach 31.5 °C. **Phoenix needs the outside screens.** In Phoenix three days without any sun is a fault, not weather.

## The bed space on its own

7.8 m³ behind an insulated panel or a curtain. CALCULATED and SIMULATED, ASSUMED sizes; it applies to a layout with a bed space that closes.

**Cooling only the bed space.** Behind an insulated panel it takes 41 to 52% of the power for the whole house, 450 to 570 W on average and 600 to 810 at the peak. Behind a curtain 75 to 86%, so a curtain is hardly worth it. The rest of the house then reaches 41 °C on average and 47 at most, and nobody may be there.

**Keeping it warm at -30 °C, all other heat lost.** 1 kW holds 19 to 24 °C behind the panel. 500 W does not: 8 °C after 6 hours, 2 after 15, -1 after 27. The battery feeds 1 kW for about 8 hours from one aged half, 15 from both (CALCULATED by the electrical work). A house without such a space needs 1.5 to 2.2 kW just for 10 °C.

**Air.** Two people asleep for 8 hours, carbon dioxide in the bed space (`co2_bed.py`):

| Between bed space and rooms | 15 L/s into the rooms | 10 of the 15 L/s into the bed space | All fans stopped |
| --- | --- | --- | --- |
| Curtain | 1,300 ppm | 960 ppm | 4,400 to 5,800 ppm |
| Door with a gap of 100 cm² | 2,300 to 2,500 ppm | 1,050 ppm | 5,200 to 6,700 ppm |
| Tight door | **7,000 to 9,700 ppm** | 1,100 ppm | 10,800 ppm and more |

**So fresh air is always blown into the bed space, or a fan moves room air into it.** For the whole house with the fan stopped, 5,000 ppm is reached after 3.8 to 5.6 hours.

### A small second supply fan

If the air exchanger stops, or is switched off to save the battery, a small fan takes over:

- **5 W on its own 24 V supply from battery half B,** about 2 kg (all ASSUMED). It blows 7.5 L/s while two people sleep, 10 L/s when they are awake.
- It blows into the rooms at the heater's warm outlet, so that no freezing air falls on the bed. A 6 W fan then moves 30 L/s of room air to the bed.
- **Carbon dioxide after a night:** 1,340 ppm with 7.5 L/s, 1,180 with 10, 1,620 with 5. The limit asked for is 1,500. Awake, two people head for about 1,800 with 7.5 L/s, 1,460 with 10.
- A damper that springs shut, closed for travel and for smoke outside. Its own intake, at least 1 m from the first one.
- **If it fails too:** 2,500 ppm after 2.8 hours. The alarm at the bed sounds. A vent opened by hand, two openings of 100 cm², gives about 8 L/s at -25 °C but only 2 on a mild night. Then the bed window on the side away from the heater's exhaust.

**In the strict winter mode the exchanger is off** and only this fan runs. That saves at least 0.6 kWh/day and costs diesel, counted below.

## Three days in a Minneapolis January

Diesel heater holding 18 °C, winter crops without lamps (`three_days.py`):

| Fresh air | Diesel in 72 hours, middle / worst stretch | Worst, shell loses 15% more |
| --- | --- | --- |
| 15 L/s, exchanger works | 5.5 / 8.3 L | 9.4 L |
| Exchanger half iced | 7.0 / 10.5 L | not run |
| 15 L/s, no recovery at all | 8.5 / 12.9 L | **14.0 L** |
| 10 L/s, no recovery (the small fan) | 7.1 / 10.8 L | 11.9 L |

- **Plan 14 L, carry 25:** 5 in the tank and two cans of 10. The exchanger we looked at shuts its fresh-air damper below -25 °C.
- **Frost heaters** for battery box and tanks: 1.4 kWh/day in the middle stretch, **5.2 in the worst**. If they are cut, tanks and pipes must be drained and the battery not charged.
- **The heater's own battery** holds 0.64 kWh; three days need 1.4 to 2.9. The house has to charge it with up to 60 W.
- **Heating by electricity instead** needs, on a January average, 620 to 650 W of heat with the exchanger, 940 to 1,010 without, and 75 to 105 W for the frost heaters. The worst three days: 1,060, 1,520 and 200 W. This is heat; a heat pump needs less power, but stops at -25 °C.

### When to leave in deep frost

| Case | What to do |
| --- | --- |
| Heater runs, and the house charges its battery | Stay. Leave while 8 L of diesel are left |
| Heater out, house power there, bed space can be closed | Start leaving at once, gone within 8 hours. 1 kW in the closed bed space bridges that |
| Heater out, house power there, no closed bed space | As the next line |
| Both out | Leave now. At -30 °C the rooms fall from 18 to about 10 °C in 3 hours |

Diesel heater and exhaust: `backup-heat-extraction.md`.

## Refrigerant

Both indoor units hold a gas that burns and is heavier than air. The example unit has 0.49 kg of R-454B; it starts to burn at 0.303 kg/m³. The aim is at most 25% of that anywhere.

- **Neither unit hangs in the garden or in a closed bed space.** Both hang in boxes on the room side, at least 1.5 m above the floor, with short ducts. When the fan stops, a flap in the box floor springs open and the gas falls into the rooms.
- **The garden gets two openings of 1,000 cm² that nobody can shut.** The return air is taken high up, not at the garden's floor.

| All the gas leaks out, fan running | In 4 minutes | In 1 minute |
| --- | --- | --- |
| Garden, mixed by the fan | 19% | **30%** |
| The same, garden 5 K warmer than the rooms | 25% | **33%** |
| Rooms, mixed / on the floor under the box, fan stopped | 6 / 19% | on the floor **46%** |

- **A leak faster than about 2 minutes is over the aim unless a sensor in the box stops the fan.** If it stops within 15 seconds, 10% gets into the garden; within 30 seconds, 19%.
- **In a closed bed space** it would be 21 to 26% mixed and over 100% in the layer on the floor. That is why no unit hangs there.
- Never more than 0.55 kg in one unit. **On a leak the doorway fan must not start,** and the alarm means "gas, get out".
- `garden_leak.py`, `leak_places.py`. A layer model of our own, no standard. **A refrigeration technician must judge it.**

## Openings in the outer wall

- **Heater exhaust:** on the side away from the entrance door, at the end of the house away from the bed, past the skirt, pointing down. No window within 3 m of it may be open while the heater runs. **If an escape window lies there, people may have to climb out beside a hot pipe and fumes.** On the shorter gooseneck that is the rear window; open question with the layout work.
- **Fresh air:** the other long side, at least 2 m above the ground, 3 m from the exhaust, tank vents, mushroom box outlet and damper outlet. Never on the front wall or under the raised floor.
- **Tow truck:** engine off whenever anyone is inside. If it has to charge the heater's battery, everybody sits in the truck, its tailpipe free of snow, with the house windows shut.
- **Mushroom box:** its own intake and outlet, always slightly sucked, with a filter against spores. Each 1 L/s costs 0.7 kWh/day of heat in an average Minneapolis January and 54 W at -30 °C. At 2 L/s that is 1.4 kWh/day and 110 W, so no heat exchanger is needed. Flap shut and fan off below 5 °C in the box. Outlet on the exhaust side, 3 m from every intake and window that opens.

## Dry windows in winter

The shell joints study (DEC-027) gives the coldest temperature of each place at -10 °C. Turned into one factor per place, the garden's air at 22 °C may hold at most:

| Outside | Window edge | Window corner | Skylight corner | Door sill | Wheel cover | Floor corner |
| --- | --- | --- | --- | --- | --- | --- |
| 0 °C | 75% | 71% | 66% | 70% | 73% | 65% |
| -10 °C | 66% | 61% | 55% | 60% | 64% | 54% |
| -20 °C | 58% | 52% | 46% | 51% | 56% | 45% |
| -30 °C | 52% | 45% | 38% | 44% | 49% | 37% |

Half a degree is kept to spare. What it costs in January:

| Minneapolis | Whole house, kWh/day | Water caught, L/day | Window corner wet | Skylight corner wet |
| --- | --- | --- | --- | --- |
| Winter crops, 70% (now) | 18.8 | 0.9 | 30% | 51% |
| Winter crops, always 55% | 19.0 | 1.8 | 2% | 17% |
| **Winter crops, follows the skylight corner** | 18.9 | 1.4 | 5% | 6% |
| the same, never under 53% | 18.9 | 1.4 | 4% | 14% |
| Full crops, 70% | 31.4 | 15.6 | 50% | 79% |
| **Full crops, follows the skylight corner** | 33.6 | 15.1 | 17% | 22% |

- **Rule:** the garden's limit is what the skylight corner allows, 70% at most. Do not set it low all the time: always 45% or less left the garden wetter in the model, because the coil at 8 °C cannot reach it and stops.
- In the coldest hours the drying cannot follow, so the corner still gets wet.
- **Denver** needs under +0.1 kWh/day with winter crops and +1.0 with full ones; the skylight corner is then wet 1 to 3% of the time.
- **Still needed:** gutters under glass that lead the water back, air moving over the glass, and seals that stand water. A better skylight curb helps more than drier air: that corner sets the rule.
- The rooms' own three-way floor corners are wet 6 to 10% of January's hours at 47 to 49% room humidity in this simple check. That is for the shell joints study to look at.

## Checked and not checked

- The scripts in `sim/moisture/` read the unchanged house model and change single lines in memory.
- **Hand checks:** diesel, 35 W/K at 41 K plus air at about 8 W/K is 1.8 kW, or 127 kWh in 72 hours; people, sun and equipment give back a good part, the model needs 68 kWh, 8.3 L. Air, 0.0104 L/s from two people awake into 15 L/s is 693 ppm above outdoors.
- **Reviewed:** the first version by a separate reviewer, 11 findings; the redone runs by a second one, 7 findings. That one rebuilt the house in a model of their own and got the same peak of 57.4 °C. All were acted on.
- **Not yet reviewed:** the last rerun, loads at 27 °C, the rule's test, screens, bed space, small fan, refrigerant, diesel cases, openings.
- **Assumed:** 150 and 300 L/s through open windows, 100 W of equipment, how much plants breathe out in the dark, one factor per cold spot although it was computed for steady weather.
- **Unproven:** all of it, until a real house is measured. Heat stress of real people was not modelled.
