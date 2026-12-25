# Three days on the strict power mode, and dry windows in winter

**Answer 1, summer:** without cooling the house is **dangerous in a Phoenix July and in an Atlanta July**. Rooms reach 48 to 57 °C in Phoenix and 40 to 49 °C in Atlanta. Opening windows does not fix it. **With bare glass, rooms at 28 °C can pass 32 °C 40 minutes after cooling is lost at noon.** Outside screens on all glass double that in Phoenix and more than triple it in Atlanta. Leaving is the first answer. A fan with a wet pad can hold the bed space for a day.

**Answer 2, winter:** in a Minneapolis January the diesel heater holds 18 °C for three days. **Sleeping there ends at a forecast low of -15 °C with both climate units on shore power, -5 with the room unit alone on shore power, +10 on battery until lamps, dehumidifier and water heater are locked off by wire, then +2 with both and +5 with the room unit alone, never in frost with only the garden unit or none** ([second-heat.md](second-heat.md)). Down to -20 °C, 25 L of diesel is 1.5 times the need with real weather; for three days without any sun it is still to be shown.

**Answer 3, damp:** the garden's humidity limit follows the outdoor temperature in winter. That costs almost nothing with winter crops and takes the skylight corner from wet half the time to 6%. Gutters are still needed.

SIMULATED from ASSUMED inputs with the house model of DEC-007, on **floor plan B of the old bumper-pull body**. It must be repeated on the chosen trailer. Everything is still to be measured. Nothing here calls any state safe.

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

1. **Alarm** whenever cooling is lost in the hot season, or any room passes 28 °C. Hot season: more than 25 °C outdoors in the last 7 days, **or 25 °C or more forecast** (SAF-21).
2. **Close the outside screens first,** by hand if there is no power.
3. Small children, older, ill or pregnant people and pets leave at the alarm, to a cool place or car.
4. Everybody leaves if cooling is not back within 30 minutes, or when a room passes 30 °C, whichever comes first. The 30 minutes count only while a room is above 26 °C or it is warmer outside than inside.
5. Nobody, and no pet, may be left inside unable to open the door or relying on the cooling.

Tested on March to November in four cities, bare glass (`leave_rule.py`). Shortest time left between being told to go and 32 °C:

| House was at | 20 °C | 23 °C | 25 °C | 27 °C | 28 °C | 30 °C |
| --- | --- | --- | --- | --- | --- | --- |
| Minutes left | 110 | 65 | 35 | 20 | 20 | 20 |

The last two are the July noons of the table above: told at 30 °C, 20 minutes later 32 °C. With bare glass in Phoenix the rooms are above 28 °C for about 410 hours and above 30 °C for 21 hours a year **with the cooling running**, so that start is real.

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

### A second way to keep cool

Leaving is not enough for people who sleep, are ill or have no car. SAF-21 asks for a sleeping place at 35 °C or less and a wet bulb of 26 °C or less for 24 hours without the climate units. Three Julys, hour by hour, outside screens shut (`second_cooling.py`, CALCULATED; stored coolness left out):

| Worst hour, room temperature / wet bulb | Phoenix | Atlanta |
| --- | --- | --- |
| **Bed space behind a curtain, fan and wet pad, 100 L/s** | **33.0 / 24.9 °C** | **31.1 / 26.8 °C**, both limits kept 99.4% of the hours |
| Behind a shut panel, 100 L/s | 32.6 / 24.8 °C | 30.9 / 26.8 °C |
| Behind a curtain, 60 L/s | 34.9 / 25.6 °C | 32.5 / 27.2 °C |
| Behind a curtain, fan without water, 60 L/s | 49.5 / 25.1 °C | 41.0 / 27.2 °C |
| Whole house, fan and wet pad, 300 L/s | 33.0 / 24.8 °C, 195 L of water a day | 31.4 / 26.4 °C, 107 L |

A curtain is enough, because the fan pushes air out through its gaps, so none of the hot room air comes in. At 50 °C outside and a wet bulb of 24 °C it is about 34.5 °C behind the curtain **only if all goes well.** The reviewer's sums: 36 °C if 15 L/s of room air leak in, 37 °C with a pad that reaches 65% instead of 75%. **So SAF-21 at 50 °C is still to be shown.**

- **Chosen, provisional, for 20 hours and not proven at 50 °C: a fan that blows 100 L/s of outdoor air through a wet pad to the bed,** the window at the bed **shut**, and a window open in the living room. So the air can leave only through the curtain, and no hot room air gets in. About 6 kg, 25 W (ASSUMED). The diesel heater's own 0.64 kWh battery is idle in summer and runs it for about 20 hours, **not the 24 that SAF-21 asks for.** Slower at night, or a charge from the house, must cover the rest.
- **Water:** up to 65 L a day in Phoenix, 36 in Atlanta. Without house power the pump stands still, so somebody carries it from the tank's hand valve, 2 to 3 L an hour. Fresh drinking water, once through, never stored, because of germs.
- **Other ways:** sitting in the truck with its cooling on, outside the house's air, if the truck is there. Ice for one day would weigh about 65 kg. The second climate unit helps only while there is power.
- **Limits:** it stops in outdoor smoke. In damp Atlanta heat the wet bulb is over 26 °C in a few hours. **Leaving stays the first answer** until this is tested; heat harms ill people below 35 °C too.

## Power for cooling

The unit has to keep the rooms at 27 °C, because at 28 °C the alarm already sounds. Three days, cooling with its fan / whole house with 100 W of equipment and losses, kWh/day (`frozen_loads.py`; every hour in `frozen_cooling_phoenix.csv` and `frozen_cooling_atlanta.csv`):

| | Phoenix, most cooling, July or August | Phoenix, August average | Phoenix, most need for its sun, from 21 August (2.6 kWh/m²) | Atlanta, most cooling |
| --- | --- | --- | --- | --- |
| Inside shades | 11.9 / 15.6 | 8.7 / 12.1 | 6.3 / 9.4 | 7.8 / 11.1 |
| Bare glass, hard case | **14.2 / 18.1** | 11.8 / 15.4 | 7.2 / 10.5 | 10.3 / 13.8 |
| **Screens, garden window open, hard case** | 10.6 / 14.1 | 8.4 / 11.7 | 5.6 / 8.8 | 6.9 / 10.1 |
| All glass screened | 9.6 / 13.0 | 7.3 / 10.6 | 5.0 / 8.1 | 5.9 / 9.0 |

Holding 27 instead of 28 °C costs 0.9 kWh/day or more. The rows with screens also have a light outer skin, the bare one a dark one; that is about 0.3 of the 3.6 kWh/day between them. With bare glass in Phoenix the unit is at its limit and the rooms still reach 31.5 °C. **Phoenix needs the outside screens.** In Phoenix three days without any sun is a fault, not weather.

## The bed space on its own

7.8 m³ behind an insulated panel or a curtain. CALCULATED and SIMULATED, ASSUMED sizes; it applies to a layout with a bed space that closes.

**Cooling only the bed space.** Behind an insulated panel it takes 41 to 52% of the heat that has to be removed from the whole house, 450 to 570 W on average and 600 to 810 at the peak. In electricity that is 217 to 262 W against 438. Behind a curtain 75 to 86%, so a curtain is hardly worth it. With the panel shut, fresh air must be ducted straight in. The rest of the house then reaches 41 °C on average and 47 at most, and nobody may be there.

**Keeping only the bed space warm at -30 °C does not work** with one 1 kW heater. With the panel shut and the fans as designed, the air reaches 2,680 ppm; with air moving from the rooms it gets about 11 °C. An earlier version of this report called it a bridge for 8 hours; the third review showed that wrong. The 1 kW heater now stands in the open rooms and only gives spare time while people leave.

**Air.** Two people asleep for 8 hours, carbon dioxide in the bed space (`co2_bed.py`):

| Between bed space and rooms | 15 L/s into the rooms | 10 of the 15 L/s into the bed space | All fans stopped |
| --- | --- | --- | --- |
| Curtain | 1,300 ppm | 960 ppm | 4,400 to 5,800 ppm |
| Door with a gap of 100 cm² | 2,300 to 2,500 ppm | 1,050 ppm | 5,200 to 6,700 ppm |
| Tight door | **7,000 to 9,700 ppm** | 1,100 ppm | 10,800 ppm and more |

So a curtain, or a door with a fixed gap; never a tight door (SAF-14).

**So fresh air is always blown into the bed space, or a fan moves room air into it.** For the whole house with the fan stopped, 5,000 ppm is reached after 3.8 to 5.6 hours, sooner when people are awake.

### A small second supply fan

If the air exchanger stops, or is switched off to save the battery, a small fan takes over:

- **5 W on its own 24 V supply from battery half B,** about 2 kg (all ASSUMED). It blows 7.5 L/s while two people sleep, 10 L/s when they are awake.
- It blows into the rooms at the heater's warm outlet, so that no freezing air falls on the bed. A 6 W fan then moves 30 L/s of room air to the bed.
- **Carbon dioxide after a night behind a curtain:** 1,340 ppm with 7.5 L/s, 1,430 if the house leaks only half as much, 1,540 if it does not leak at all; the limit asked for is 1,500. With 10 L/s 1,180. Awake, two people head for about 1,800 with 7.5 L/s, 1,460 with 10.
- **If the transfer fan stops:** 1,620 to 1,730 ppm behind a curtain, inside the 1,800 allowed after one failure. Behind a door with a 100 cm² gap 2,680, not allowed. **So only a curtain, unless the air is ducted straight to the bed.**
- A damper that springs shut, closed for travel and for smoke outside. Its own intake, at least 1 m from the first one.
- **If this fan stops, the exchanger starts by itself,** also in the strict mode. The alarm at the bed sounds at 2,000 ppm.
- **If both stop:** 2,500 ppm after 2.8 hours asleep, 1.0 to 1.5 awake. A vent opened by hand, two openings of 100 cm², gives about 8 L/s at -25 °C but only 2 on a mild night. **It slows the rise and cannot clear stale air;** the bed window wide open for 5 minutes does, on the side away from the heater's exhaust.

**In the strict winter mode the exchanger is off** and only this fan runs. That saves at least 0.6 kWh/day and costs diesel, counted below.

## Three days in a Minneapolis January

Diesel heater holding 18 °C, winter crops without lamps (`three_days.py`):

| Fresh air | Diesel in 72 hours, middle / worst stretch | Worst, shell loses 15% more |
| --- | --- | --- |
| 15 L/s, exchanger works | 5.5 / 8.3 L | 9.4 L |
| Exchanger half iced | 7.0 / 10.5 L | still to be run |
| 15 L/s, no recovery at all | 8.5 / 12.9 L | **14.0 L** |
| 10 L/s, no recovery (the small fan) | 7.1 / 10.8 L | 11.9 L |

- **Fuel needed while people may be inside** (low not under -20 °C, no recovery, 15% leakier shell, warm air for the water tanks included; `fuel_need.py`):

| Worst 72 hours | Litres | times 1.5 (SAF-22) |
| --- | --- | --- |
| 10 L/s, real sun | 12.1 | 18.2 |
| 15 L/s, real sun | 13.7 | 20.6 |
| 15 L/s, no sun at all | 16.6 | 24.9 |
| Low down to -25 °C, for a forecast 5 K wrong, 15 L/s, no sun | 18.3 | 27.5 |
| Any cold, 15 L/s, no sun at all | 20.7 | 31.1 |

- **25 L are carried: met with real weather, still to be shown for three days without sun.** Two reviewers' own sums read 7 to 16% higher, which makes the third row 27 to 29. At a steady -37 °C it is about 27 L before the reserve: unmet.
- The exchanger we looked at shuts its fresh-air damper below -25 °C.
- **Frost heaters** for battery box and tanks: 1.4 kWh/day in the middle stretch, **5.2 in the worst**. If they are cut, tanks and pipes must be drained and the battery not charged.
- **The heater's own battery** holds 0.64 kWh; three days need 1.4 to 2.9. The house has to charge it with up to 60 W.
- **Heating by electricity instead** needs, on a January average, 620 to 650 W of heat with the exchanger, 940 to 1,010 without, and 75 to 105 W for the frost heaters. The worst three days: 1,060, 1,520 and 200 W. This is heat; a heat pump needs less power, but stops at -25 °C.

### When to leave in deep frost

| Case | Out within |
| --- | --- |
| Diesel heater runs, forecast low -20 °C or warmer | Stay. Leave while one unopened 10 L can is left |
| Diesel heater out, -20 °C or warmer | Awake people stay on one climate unit while the first battery half lasts (about 6 to 8 hours aged). Leave when it reaches 20% or a unit fails |
| Diesel heater out, colder | 2 hours |
| Diesel heater and house power out | 2 hours. At -30 °C the rooms are at 10 °C after 3 hours |
| Carbon monoxide alarm | At once |

The heater counts as out when its one retry after 10 minutes has failed. All cases: [second-heat.md](second-heat.md).

Diesel heater and exhaust: `backup-heat-extraction.md`.

## Refrigerant

Both indoor units hold a gas that burns and is heavier than air. The example unit has 0.49 kg of R-454B; it starts to burn at 0.303 kg/m³. The aim is at most 25% of that anywhere.

- **Neither unit hangs in the garden or in a closed bed space.** Both hang in boxes on the room side, at least 1.5 m above the floor, with short ducts.
- **The garden gets two openings of 1,000 cm² that nobody can shut.** The return air is taken high up, not at the garden's floor.

**All of the gas leaks out within one minute, fans off.** Highest value where it lands on the room floor (`gas_fixes.py`). Averages across the falling gas; its middle is richer. All rows but the trough leave out that gas already on the floor is drawn in again; with it the first row is 54 to 60%:

| | Floor | Weak point |
| --- | --- | --- |
| One flap under the box | **44%** | 18% if the leak takes 4 minutes |
| Less gas per unit | 25% only at 0.20 kg | no such unit found |
| Valve in the liquid line, shut after 15 s | 44% until then | changes a finished unit |
| Fan that always runs, 110 L/s | 25% | 44% when the fan stops |
| No gas indoors, water loop | 0% | 30 kg or more; the smallest found weighs 79 kg |
| **Level trough 3 m long under the box** | **22 to 26%** | 33% or so if half of it spills, 45 to 50% if a quarter does |
| All mixed in the rooms | 6% | |

- **Chosen, provisional: the trough. It is the best simple way found, but it does not reach the aim of 25% with any margin.** An earlier version of this report said 15%; that holds only for the first second, before gas lies on the floor. 150 mm deep, evenly spaced holes, about 2 kg each (ASSUMED).
- **Where:** level under the whole box, whose floor opens into it, at least 1.5 m above the floor. The 3 m run along the wall and are longer than the unit (0.73 m), so the trough sticks out on both sides. Open at the top, holes all along the bottom, nothing under it down to the floor. The gas falls into the room as a curtain; it is not led outdoors. All numbers are for 0.49 kg out within one minute.
- **The holes are still to be solved.** The gas may arrive pure or mixed with the air in the box. 55 cm² of holes spread pure gas well, with 9 cm of it standing in the trough, but a one-to-one mix would need 52 cm and runs over the rim. 200 cm² pass the mix at 4 cm, but pure gas is then only 7 mm deep, so a slight tilt sends it to one end. The gas falls as a wide curtain and takes in more air. The published entrainment of a free line plume is [0.11 ± 15%](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/what-is-the-entrainment-coefficient-of-a-pure-turbulent-line-plume/C67202107351BAD3AB502216A2A5531B); we used 0.10, and 0.07 along a wall. Measurements with a falling heavy gas are still to be found.
- **No pipe joint indoors outside the box,** or it is 44% again. Joints and coil sit above the trough; the pipe leaves through a sleeve open to the outside.
- **Water** from a blocked condensate drain drips through the holes: a drain at one end and a drip sensor. Whether the maker allows a box and ducts is still unknown.
- **Test:** the same volume of carbon dioxide in an empty, aired house, nobody inside, with a meter read from outdoors.

**What runs after a leak** (`leak_fans.py`, reviewed; provisional, not to be switched on before the maker or a refrigeration technician has confirmed it and that no motor can light the gas):

| | Rooms unit leaks | Garden unit leaks |
| --- | --- | --- |
| Both compressors | Off | Off |
| The leaking unit's own fan | **On:** 25% of the limit at its outlet with 110 L/s, then about 5% in the rooms | **Off:** it blows into only 4.2 m³ |
| The other unit's fan | Off | On, if it blows into the rooms |
| Fans 1 and 2, outdoor air | On | On |
| Bed fan, doorway fan | Off | Off |
| Hob, electric heaters, water heater, diesel heater | Off, by relays outside the gas area | The same |

- **The trough is the fallback when the fan has no power.** With the fan on, the floor is at 21% after a minute and 5% after five, against 34 to 38 in still air. This replaces the earlier rule that a leak sensor stops every fan.
- **People go out at once and leave the entrance door open.** The heavy gas runs out over the sill: about 11% on the floor after 5 minutes and 2 after 20 (reviewer's sum). Fan 1 alone does little for the floor.
- **At the bed** 8% in the cases run, up to 13 with other assumptions, and 21 if all of the gas ended there.
- No duct of the rooms unit may lead to the bed. Each sensor sits in its own unit's box and has its own battery. Exchanger intake, sockets and relays at least 0.5 m to the side of the trough, never below it.
- Alarm of unknown kind, or battery gas: all fans off.

**Garden, the unit's fan running and the sensor dead:** 18%, or 23% with the garden 5 K warmer, if the leak takes 4 minutes. **29 to 32% if it takes one.** A sensor that stops the fan within 15 or 30 seconds keeps it at 10 or 19%.

- **In a closed bed space** it would be 21% mixed and 100% in the layer on the floor. That is why no unit hangs there.
- **A slot in the garden front from 612 to 674 mm, about 1,120 cm², instead of the opening at the floor** (`garden_leak.py`, formula of two openings): 19% of the limit, 23 with a warm garden, 30 if all leaks within a minute, the same as before, **for gas that mixes above the trays.** It does not help gas that gets under them: about 1.1 m³ lies below the slot, and half of the charge there would be 74% of the limit, all of it 147%. So: the smaller gap at the floor stays open too; no joint, valve or refrigerant pipe below the slot; pumps, switches and plugs there that cannot light gas; a second sensor at the floor under the trays. Unmet as SAF-25, a test decides.
- **Gas falling from a trough thins out slowly** (`leak_plume.py`, textbook formula, coefficient from memory; along a wall [newer measurements](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/comparison-of-entrainment-in-turbulent-line-plumes-adjacent-to-and-distant-from-a-vertical-wall/E6AB1C72E8E9C42A76DD9F317B1F6E3C) make it up to a fifth worse). One metre below, as share of the burnable limit:

| The whole charge comes down over | in 4 minutes, free | in 4 minutes, along a wall | in 1 minute, free | in 1 minute, along a wall |
| --- | --- | --- | --- | --- |
| 100 mm | 60% | 114% | 141% | 252% |
| 300 mm | 30% | 58% | 72% | 136% |
| 3 m, evenly | 7% | 13% | 16% | 32% |

  Spread through the whole house it is 5%. The [limit for people is 25%](https://codes.ohio.gov/assets/laws/administrative-code/rules/4101/2/4101$2-11-01_eff_10_15_25.pdf). So:
  - **Garden trough: ends at x 3,600, not before the dosing machine.** It must slope or have a closed end so that nothing runs on. A gas sensor near the floor under the trays; the machine's power is cut from outside, at the lowest level the sensor gives, by a relay that is not in the machine. Cutting can itself spark, so the switch sits outside the garden and away from both troughs.
  - **From the slot to the machine:** the 19 to 30% in the garden is an average of well mixed gas. A richer layer can lie on the trays and leave through the slot, and gas from under the trays leaves the gap at the floor at up to 147% and runs along the floor in seconds. **So distance does not protect the machine.** What does: its side wall gas-tight and closed to the glass front, air for its fan from the kitchen side, and its power cut from outside. The gap at the floor lies at the front door's end.
  - **Folding table and people under the troughs: no,** until a test has passed. If the charge comes down within a minute over 3 m, it is 40% of the burnable limit at 0.8 m below and over 100% at 0.3 m; from one end of the trough 136 to 252%. That is above the 25% for people, and phones, laptops and chargers would lie in it. Nobody sits and nothing stands under a trough.
  - **A table 36 mm above the slot** would not collect gas under it, but it stands under the trough, so it goes.
  - **The wall heater at x 2,080 is out** (2026-12-25).
  - **The slot stays at 612 to 674 mm.** SAF-25 stays unmet.
- **The room unit holds 0.53 kg instead of 0.49** (maker's data found on 2026-12-25). Its figures above rise by about 8%: trough 24 to 28% instead of 22 to 26, own fan 27% at the outlet instead of 25.
- Never more than 0.55 kg in one unit. **On a leak the doorway fan must not start,** and the alarm means "gas, get out".
- **SAF-25 is unmet until the trough is tested and a refrigeration technician has judged it.**

## Mushroom box and the backup heater

The box fan must run while its door is open, but no exhaust fan may run with the diesel heater, because it can pull fumes into the house.

- **Rule:** opening the box needs a button. It stops the diesel heater the normal way. The box unlocks and its fan starts only after the heater has run down, about 4 minutes. The heater may start 5 minutes after the door is shut and the fan is off. A relay does this, not software.
- **Limits:** 15 minutes open at most, and not when the rooms are below 17 °C. The normal small supply fan keeps running, so fresh air comes in on purpose and not through leaks. In deep frost a pause of 25 minutes costs about 1 to 2 K (ASSUMED, from the 3 hours to 10 °C at -30 °C).
- **When the box is shut,** its own small exhaust must stop as well while the heater runs, or take its air from outdoors in a closed box. The second is better, because mushrooms need the air all day.
- Compared: more make-up air keeps the fan and the heater running together, but one stopped supply fan then makes the danger, and nobody notices.

## The garden on the road in summer (2026-12-25, review still due)

Units and lamps off, bare glass, 22 °C at the start, Phoenix day of 40 °C (CALCULATED on the old body, `sim/moisture/garden_on_road.py`):

| | After 2 h | After 5 h | After 10 h |
| --- | --- | --- | --- |
| Closed, start at 5 | 23 °C | 28 | 36 |
| Closed, start at 9 | 26 | 32 | 36 |
| Glass covered, 5% of the sun, start at 9 | 23 | 25 | 27 |
| 100 L/s of outdoor air, start at 9 | 33 | 39 | 38 |
| The same through a wet pad | 27 | 31 | 29 |

**Drive in the morning with the garden's glass covered from outside.** Holding 25 °C with a unit would take 2 to 2.5 kWh in 10 hours, but the units are off on the road.

## Openings in the outer wall

- **Heater exhaust:** on the side away from the entrance door, at the end of the house away from the bed, past the skirt, pointing down. At least 3 m from every way out, and no window within 3 m open while the heater runs. **Conflict:** on the shorter gooseneck this end has the rear window, the diners' way out in a fire. The layout must find another place.
- **Fresh air:** the other long side, at least 2 m above the ground, 3 m from the exhaust, tank vents, mushroom box outlet and damper outlet. Never on the front wall or under the raised floor.
- **Tow truck:** engine off whenever anyone is inside. If it has to charge the heater's battery, everybody sits in the truck, its tailpipe free of snow, with the house windows shut.
- **Mushroom box:** its own intake and outlet, always slightly sucked, with a filter against spores. Each 1 L/s costs 0.7 kWh/day of heat in an average Minneapolis January and 54 W at -30 °C. At 2 L/s that is 1.4 kWh/day and 110 W, so no heat exchanger is needed. Flap shut and fan off below 5 °C in the box. The spores are a known cause of lung disease. Outlet on the exhaust side, 3 m from every intake and window that opens.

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
- **Third reviewer, own models:** 12 findings on everything added since: bed space in deep frost, gas on the floor, one fan too few, fuel at the low end, restart rule, untested starts of the leaving rule, wrong labels. All acted on.
- **Still to be reviewed:** what was added because of it.
- **Assumed:** 150 and 300 L/s through open windows, 100 W of equipment, how much plants breathe out in the dark, one factor per cold spot although it was computed for steady weather.
- **Still to prove:** all of it, until a real house is measured. Heat stress of real people was not modelled.
