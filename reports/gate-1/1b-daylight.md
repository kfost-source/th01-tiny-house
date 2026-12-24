# Daylight with grown plants

**Question (SYS-015):** with the lights off, does the house reach 300 lux on 75% of the living floor for half of all daytime hours, once the plants are grown? And how much light do the plants get?
**Answer:** the room passes easily, 93 to 96% of daytime hours against the 50% asked. The plants do not: they get far less sun than Gate 0 assumed. SIMULATED from ASSUMED geometry.

| Case, plants grown | Share of daytime hours that pass, worst to best city |
| --- | --- |
| A. Vines in one block, 2 m² skylight | 94 to 96% |
| B. Low hedge under a clear band, 2 m² skylight | 94 to 96% |
| C. Vines in one block, narrow roof strip (DEC-006) | 93 to 96% |
| A without any skylight | 90 to 94% |
| A with only the front and far-side windows clear | 30 to 46%, fails |

Turning the house 90 or 180 degrees changes the result by about one point (Denver and Seattle). At floor height instead of table height, Seattle still reaches 91%.

## Light on the crops, mol/m²/day

| | Target | Gate 0 guess, summer | Summer, shades open | Summer, shades used | Winter, shades used |
| --- | --- | --- | --- | --- | --- |
| Vines behind the glass | 20 | 11 to 15 | 6 to 9 | 3 to 5 | 8 to 17 |
| Trays, 2 m² skylight | 25 | 17 to 23 | 8 to 13 | 4 to 5 | 3 to 7 |
| Trays, roof strip | 25 | | 4 to 7 | 3 to 5 | 2 to 5 |

High summer sun strikes the upright glass at a steep angle, and only about a quarter of the skylight's light lands on the trays. Lamps must make up the rest.

## Method

Radiance daylight coefficients (`sim/daylight/daylight.py`), one run per window group, 2,305 sky patches, times hourly skies from three years of NASA POWER weather. Inside 6.5 x 2.35 x 2.45 m with a closed bathroom at one end. Glass passes 65% of light, less 8% for dirt. Leaves reflect 10%, pass 4%, and leave 12% gaps. Shades cut 75% when it is above 18 °C and the sun on the glass is above 200 W/m². Sensors at 0.75 m.

## Checks

| Check | Result |
| --- | --- |
| Outdoor light from an even sky | 3.1416, must be pi |
| Average daylight factor, empty room, against a hand sum of window patches | 0.196 against 0.219, 11% apart. The first textbook formula was 24% off, because it suits deeper rooms, and was replaced |
| Three times more rays | Pass share 94.2 against 94.3% |
| Light on the vines, worked out separately by the reviewer without bounced light | 75 to 94% of ours, as expected |
| Body 2,420 mm wide instead of 2,550 | Pass share within one point |

## What this does not cover

No kitchen, table, bed, people, curtains or window frames, and no trees or buildings outside. These all darken the room, so the pass share is optimistic, though the margin is large. Walls are 100 mm thick here; the wall study now proposes 135 mm. Glare is not judged, and shades will be needed for comfort. The Radiance version is from 2016.

**Next:** building physics engineer repeats this with the chosen layout, furniture and glare.
