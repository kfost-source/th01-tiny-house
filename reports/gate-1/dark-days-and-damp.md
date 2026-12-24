# Three days on the strict power mode, and dry windows in winter

**Answer 1:** without cooling, dehumidifier, lamps and hot water the house is **dangerous in a Phoenix July and in an Atlanta July**. Opening windows does not fix it. **With open shades, rooms can pass 32 °C within an hour after cooling is lost at noon.** Keeping the room unit on, set to 28 °C, fixes it for 5 to 10 kWh/day if the shades are closed. In a Minneapolis January the diesel heater keeps the house livable for three days, with up to 9 to 10 L of fuel.

**Answer 2:** let the garden's humidity limit follow the outdoor temperature in winter. That costs almost nothing with the winter crops and takes the skylight corner from wet half the time to 6%. Gutters are still needed.

SIMULATED from ASSUMED inputs with the house model of DEC-007, on **floor plan B of the old bumper-pull body**. It must be repeated on the gooseneck layout. Nothing is measured. Nothing here calls any state safe.

## Three days in July

Every 72-hour stretch of three Julys is run on its own from midnight, starting at 25 °C. Real weather, sun included: only the electricity is missing. 15 L/s of fresh air and 100 W of other equipment stay on. Two cases:

- **Expected:** shades let 25% of the sun through, plants give off half their water by day.
- **Hard, for safety:** shades open, plants wilted, sun heating roof and walls, 150 W of body heat, twice the sweat.

| Highest room temperature, middle / worst stretch | Expected | Hard |
| --- | --- | --- |
| Phoenix, everything shut | 43 / 47 °C | **54 / 57 °C** |
| Phoenix, windows open when cooler outside, 150 L/s | 41 / 44 °C | 46 / 50 °C |
| Phoenix, 300 L/s and garden doors open | 40 / 43 °C | 45 / 49 °C |
| **Phoenix, room unit on above 28 °C** | 29 / 29 °C | 30 / **32 °C** |
| Atlanta, everything shut | 36 / 39 °C | **45 / 49 °C** |
| Atlanta, windows open when cooler outside, 150 L/s | 34 / 36 °C | 37 / 41 °C |
| Atlanta, 300 L/s and garden doors open | 32 / 35 °C | 37 / 40 °C |
| **Atlanta, room unit on above 28 °C** | 28 / 29 °C | 29 / 29 °C |

- **Feels like,** by the US heat index: shut, 49 to 64 °C, partly beyond the range the index was made for. In Atlanta with windows open still 40 to 44 °C.
- **Nights do not help enough:** shut, the warmest night of the worst stretch stays above 40 °C in Phoenix and 32 °C in Atlanta, expected case.
- **Damp in Atlanta:** 67% humidity on average when shut, 72% with windows open, over 60% more than nine tenths of the time.
- **28 °C is an emergency setting.** The [WHO](https://www.who.int/news-room/q-a-detail/heatwaves-how-to-stay-cool) advises rooms below 32 °C by day and 24 °C at night, above all for small children, people over 60 and the ill (as read by the reviewer).

### How soon to leave

Everything shut. Hours until the rooms pass 30 / 32 °C, shortest of all July days, in standard time:

| Cooling lost at | Phoenix, expected, from 25 °C | Phoenix, hard, from 28 °C | Atlanta, expected, from 25 °C | Atlanta, hard, from 28 °C |
| --- | --- | --- | --- | --- |
| midnight | 7.3 / 8.4 | 2.2 / 6.8 | 7.9 / 9.6 | 6.4 / 7.5 |
| 6 in the morning | 2.3 / 3.3 | 0.8 / 1.7 | 2.4 / 5.2 | 0.9 / 1.8 |
| noon | 1.9 / 3.4 | **0.3 / 0.7** | 2.6 / 19.7 | **0.4 / 0.8** |
| 6 in the evening | 11.3 / 13.4 | 0.7 / 6.5 | 13.6 / 14.7 | 12.0 / 13.2 |

**Proposed rule**

1. Alarm at once when cooling is lost and it is above 28 °C outside. **Close the shades first.** They must close by hand without power.
2. Small children, older, ill or pregnant people and pets leave at the alarm, to a place or car that is cool.
3. Everybody leaves if cooling is not back within 30 minutes, or when the rooms pass 30 °C, whichever comes first.
4. Nobody, and no pet, may be left inside unable to open the door.

The 30 minutes and the 28 and 30 °C are our own choice, not a medical rule. A trigger for damp heat is still missing.

### Real days, for sizing the battery

Room unit on above 28 °C, windows shut, expected / hard case. Every stretch is in `sim/moisture/three_days_cooling.csv`.

| Three days in July | Sun on a flat surface, kWh/m² a day | Outdoors | Cooling and its fan, kWh/day | Whole house with 100 W and losses, kWh/day |
| --- | --- | --- | --- | --- |
| Phoenix, darkest (2025-07-20) | 5.9 | 32 °C | 5.3 / 8.2 | 8.4 / 11.6 |
| Phoenix, most need for its sun (2023-07-16) | 7.7 | 38 °C | 9.4 / 12.9 | 12.9 / 16.6 |
| Phoenix, most cooling (2023-07-18) | 8.2 | 39 °C | 9.8 / 13.0 | 13.3 / 16.8 |
| Atlanta, darkest, and most need for its sun (2024-07-19) | 3.3 | 26 °C | 2.3 / 4.3 | 5.1 / 7.3 |
| Atlanta, most cooling (2025-07-27) | 7.2 | 30 °C | 5.5 / 9.2 | 8.6 / 12.7 |

Three days with no sun at all did not occur. In Phoenix that is a fault, not weather. In the hard case the unit is at its limit in Phoenix.

## Three days in a Minneapolis January

Diesel heater holding 18 °C, winter crops without lamps:

| | Middle stretch | Worst stretch | Worst, shell loses 15% more |
| --- | --- | --- | --- |
| Rooms, lowest | 18 °C | 18 °C | 18 °C |
| Humidity in the rooms | 43% | 38% | 38% |
| Diesel in 72 hours | 6.2 L | **9.2 L** | **10.3 L** |
| Frost heaters for battery box and tanks | 2.1 kWh/day | **4.0 kWh/day** | 3.9 kWh/day |

- **The 5 L tank is not enough in most stretches.** The tank and the 10 L can of DEC-017 must both be full when frost is forecast.
- **The frost heaters** need 4.0 kWh/day in the coldest stretch, far more than the 1.4 of the monthly average named before. If the strict mode cuts them, tanks and pipes must be drained and the battery not charged.
- No window corner in the rooms gets wet, with garden doors open or shut.

## Fresh air

| Two people at rest, everything shut | Carbon dioxide |
| --- | --- |
| Fresh-air fan at 15 L/s | about 1,100 ppm |
| Fan stopped, leaks as assumed | 2,500 ppm after 1.4 h, 5,000 after 5.6 h, 6,900 in the end |
| Fan stopped, half the leaks (still weather) | 2,500 ppm after 1.2 h, 5,000 after 3.8 h, 13,300 in the end |

CALCULATED with 0.0052 L/s from each person. Awake and moving it is more. **So the fan is on the list of things that stay on, and the house needs a carbon dioxide alarm and a vent that opens by hand.** A closed bed space is smaller and is not covered here. The diesel heater must take its air from outside and send its exhaust outside, with a carbon monoxide alarm (DEC-017).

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

- `sim/moisture/three_days.py` and `garden_dry.py` read the unchanged house model and change single lines in memory.
- Hand check of the diesel: 35 W/K at 41 K, plus air at about 8 W/K, is 1.8 kW, or 127 kWh in 72 hours. People, sun and equipment give back a good part; the model needs 75 kWh, 9.2 L.
- Hand check of the air: 0.0104 L/s into 15 L/s is 693 ppm above outdoors.
- **Assumed:** 150 and 300 L/s through open windows, 100 W of equipment, how much plants breathe out in the dark, one factor per cold spot although it was computed for steady weather.
- **Unproven:** all of it, until a real house is measured. Heat stress of real people was not modelled.
- A separate reviewer found 11 points. The worst: the first version assumed closed shades without saying so, started from a cool house and gave too little electricity, diesel and frost heating. The runs were redone. They were not reviewed again.
- Not covered: half the heat capacity, which would warm the house faster still; the closed bed space; windows that let less air through than 150 L/s.
