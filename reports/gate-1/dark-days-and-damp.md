# Three days on the strict power mode, and dry windows in winter

**Answer 1:** in the strict mode of the electrical design (no cooling, no dehumidifier, no lamps, no hot water) the house is livable for three days in a Minneapolis January, **dangerous in a Phoenix July and poor in an Atlanta July**. Opening windows does not fix Phoenix. Keeping the room unit on, set to 28 °C, does, for 5 to 10 kWh/day. **If cooling is lost at midday, rooms can pass 32 °C within 4 hours.**

**Answer 2:** let the garden's humidity limit follow the outdoor temperature in winter. That costs almost nothing with the winter crops and takes the skylight corner from wet half the time to 14%. Gutters are still needed.

SIMULATED from ASSUMED inputs with the house model of DEC-007. Nothing is measured. Nothing here calls any state safe.

## Three days

Every 72-hour stretch of three Julys or Januaries is run on its own from midnight, starting from a normal house: two people, one hot meal a day, 100 W of other equipment, plants at half their water by day. Real weather, sun included: only the electricity is missing.

| Rooms | Highest, middle stretch | Highest, worst stretch | Feels like, at the peak | Humidity, middle stretch |
| --- | --- | --- | --- | --- |
| Phoenix, shut, fresh-air fan only | 44 °C | **48 °C** | 63, 64 °C | 47% |
| Phoenix, windows open when cooler outside, 150 L/s | 41 °C | 45 °C | 52, 58 °C | 27% |
| the same, garden doors open | 41 °C | 45 °C | 58, 58 °C | 40% |
| the same, 300 L/s | 40 °C | 44 °C | 54, 59 °C | 44% |
| **Phoenix, room unit on above 28 °C** | 29 °C | **29 °C** | 29, 29 °C | 47% |
| Atlanta, shut, fresh-air fan only | 36 °C | **40 °C** | 44, 50 °C | 61% |
| Atlanta, windows open when cooler outside | 34 °C | 37 °C | 40, 42 °C | 69% |
| the same, garden doors open | 33 °C | 36 °C | 42, 44 °C | 79% |
| **Atlanta, room unit on above 28 °C** | 28 °C | **29 °C** | 32, 33 °C | 63% |

"Feels like" is the US weather service's heat index; above about 50 °C it is outside the range it was made for. "Danger" starts at 39 °C on that scale (from memory).

- **Phoenix:** rooms stay above 34 °C at night in the worst stretch. Outdoor air is itself above 39 °C by day, so windows cannot help enough.
- **Atlanta:** windows take off 2 to 3 °C and add damp: over 60% humidity 79% of the time. Garden doors shut is better here, because the garden wets the rooms.
- **Cooling to 28 °C:** 5.0 to 9.6 kWh/day in Phoenix, 2.6 to 5.9 in Atlanta over all stretches, fresh-air fan and coil fan included.
- **Three days without sun do not occur in these Julys:** the darkest stretch had 5.9 kWh/m² a day in Phoenix and 3.3 in Atlanta. For Phoenix the strict mode is a case for a fault, not for weather.

### How soon to leave

Everything shut, rooms at 25 °C when the cooling stops. Hours until the rooms pass a temperature, shortest and middle of all July days:

| Cooling lost at | Phoenix, 30 °C | Phoenix, 32 °C | Atlanta, 30 °C | Atlanta, 32 °C |
| --- | --- | --- | --- | --- |
| midnight | 8, 8 | 9, 10 | 8, 9 | 9, 13 |
| 6 in the morning | 3, 3 | 4, 4 | 3, 3 | 5, 8 |
| noon | 2, 2 | **4, 4** | 3, 4 | **4, 22** |
| 6 in the evening | 9, 13 | 14, 15 | 14, 15 | 15, 19 |

**Proposed rule:** if cooling is lost and cannot be restored, the alarm sounds at once, tells people and pets to be ready, and says "leave" when the rooms pass 30 °C, not 32. 32 °C as the limit is our own choice, not a medical one. Anyone old, ill, pregnant or very young should leave sooner. Nobody, and no pet, may be left inside unable to open the door.

### Real dark days, for sizing the battery

Room unit on above 28 °C, windows shut. Every stretch is in `sim/moisture/three_days_cooling.csv`.

| Three days in July | Sun on a flat surface, kWh/m² a day | Mean outdoors | Cooling and fans, kWh/day |
| --- | --- | --- | --- |
| Phoenix, darkest (2025-07-20) | 5.9 | 32 °C | 5.0 |
| Phoenix, most cooling for its sun (2023-07-16) | 7.7 | 38 °C | 9.2 |
| Phoenix, most cooling (2023-07-18) | 8.2 | 39 °C | 9.6 |
| Atlanta, darkest (2024-07-19) | 3.3 | 26 °C | 2.6 |
| Atlanta, most cooling for its sun (2024-07-05) | 5.1 | 29 °C | 5.0 |
| Atlanta, most cooling (2025-07-27) | 7.2 | 30 °C | 5.9 |

The darkest days are not the hardest ones. Check the "most cooling for its sun" rows too. Only three Julys were looked at.

**Minneapolis in January,** diesel heater holding 18 °C:

| | Middle stretch | Worst stretch |
| --- | --- | --- |
| Rooms, lowest | 18 °C | 18 °C |
| Garden, lowest | 16 °C | 15 °C |
| Humidity in the rooms | 43% | 38% |
| Diesel in 72 hours | 4.8 L | **9.2 L** |

- **The 5 L on board are not enough.** The 10 L can of DEC-017 is a must for three days.
- No window corner in the rooms gets wet. Garden doors open or shut makes no difference that matters. No extra air is needed.
- **The fresh-air fan must keep running.** With 15 L/s two people reach about 1,100 ppm of carbon dioxide; with leaks alone about 6,900 in the end (CALCULATED). It needs a few watts and belongs on the list of things that stay on.
- The other tanks and pipes are covered by the frost heaters, which need up to 1.4 kWh/day. **If the strict mode cuts them too, drain.**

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
| **Winter crops, follows the skylight corner, never under 53%** | 18.9 | 1.4 | 4% | 14% |
| Full crops, 70% | 31.4 | 15.6 | 50% | 79% |
| **Full crops, the same rule** | 33.4 | 15.9 | 13% | 26% |

- **Rule:** the garden's limit is what the skylight corner allows, 70% at most and never under 53%. A coil at 8 °C cannot dry air much further: with lower settings the model got wetter, not drier.
- **Denver** needs +0.0 kWh/day with winter crops and +1.0 with full ones; the skylight corner is then wet 2 to 3% of the time.
- **Still needed:** gutters under glass that lead the water back, air moving over the glass, and seals that stand water. A better skylight curb helps more than drier air: that corner sets the rule.
- The rooms' own three-way floor corners are wet 6 to 10% of January's hours at 47 to 49% room humidity in this simple check. That is for the shell joints study to look at.

## Checked and not checked

- `sim/moisture/three_days.py` and `garden_dry.py` read the unchanged house model and change single lines in memory.
- Hand check: 35 W/K at 41 K, plus air at about 8 W/K, is 1.8 kW, or 127 kWh in 72 hours. People, sun and equipment give back a good part; the model needs 75 kWh, 9.2 L.
- **Assumed:** 150 and 300 L/s through open windows, 100 W of equipment, how much plants breathe out in the dark, one factor per cold spot although it was computed for steady weather.
- **Unproven:** all of it, until a real house is measured. Heat stress of real people was not modelled.
- REVIEWLINE
