# Sleeping on battery in frost, with about 27 kWh

**Result: one night down to a forecast low of 0 °C can be reached. -5 °C only with a new, full battery, not promised. -10 °C not.** Until everything listed below is built and tested, the present rule stays: **on battery nobody sleeps when the forecast low is under +10 °C.**

CALCULATED (`sim/moisture/battery_nights.py`). Two halves, 14.3 kWh on the label each. Counted 5 K colder than the forecast, thick frost on the climate units, new air exchanger, lamps, dehumidifier and water heater locked off, 12 hours and 2 spare, the last 20% untouched. "Aged and cold" holds 72% of the label (ASSUMED). Checked by a separate reviewer; a second one checked the kWh table.

## The rule in kWh, not in percent

Percent says nothing while the battery ages. The meter must count against the measured capacity. Needed above empty at bedtime:

| Forecast low | Half with the rooms' unit | Other half | First half, new battery | aged and cold |
| --- | --- | --- | --- | --- |
| +16 to +24 °C, no heating needed | 6 kWh | 6 | 42% | 58% |
| +10 to +15 °C | 6.5 | 6 | 45% | 63% |
| +7 °C | 8 | 6 | 56% | 78% |
| +5 °C | 9 | 6 | 63% | 87% |
| +2 °C | 11 | 6 | 77% | does not fit |
| 0 °C | 12 | 6 | 84% | does not fit |
| -5 °C | does not fit | | | |
| hot, above +24 °C (hand sum) | 10 | 6 | 70% | 97% |

If a test shows that the garden unit's heat reaches the bed, 8.5 kWh in each half are enough at +2, 9 at 0, 11.5 at -5.

**The figures contain the untouched 20%** of what an aged, cold half holds, 2.1 kWh. They are compared with all it holds, 10.3 kWh. If the pack stops at 20% of its label, add 0.8.

**The limit for an aged battery is a forecast low of +7 °C.** At +5 only 1.3 kWh are left, 86 W through the night: one battery heater of 224 W or an exchanger without heat recovery breaks it. So +5 needs heat recovery proven in frost, and battery heaters off or in an insulated box.

**Checked by a second separate reviewer.** They confirmed the frost figures of the rooms' half and corrected the mild and hot rows and the hours after a failure. The 6 kWh of the other half were set after that check.

## What happens after one failure

| Failure | Heat after that | What people do |
| --- | --- | --- |
| **The rooms' unit itself dies** | The garden unit warms the garden and perhaps the rooms, not proven for the bed. Without it the bed drifts to 5 °C at 0 outdoors, 0 at -5 | **Get up and leave** |
| **The half that carries the rooms' unit dies** | With 6 kWh in the other half about 6 hours at +5, 5 at +2, 4 at 0; less if it happens later | Switch over by hand, then leave. Not a way to finish the night |
| The garden unit dies or ices up | 16 °C at the bed down to about -10 | Stay awake until the charge is checked |
| Battery empty | none | Cannot be allowed: alarm at 40%, 20% untouched |

**No fixed electric heater is left as a spare** (fire check, 2026-12-25). When both climate units are dead, people leave.

## The cheapest step for each

| Forecast low | What must be there |
| --- | --- |
| **+2 °C** | Night lock by wire; change-over for the rooms' unit; the air exchanger with heat recovery proven in frost; units allowed to run down to 20% |
| **0 °C** | The same, and a test that the garden unit's heat reaches the bed, or a battery that still holds 84% of its label |
| **-5 °C** | Also about 4 kWh more, or a new battery. **Not promised** |
| **-10 °C** | About 40 kWh. **Not with 27** |

**Batteries outdoors:** their own heaters, 224 W each, are not in these figures. Running all night they take 5.4 kWh and wipe out the 0 °C night. The box needs about 50 mm of insulation, then about 15 W each (hand sum), or heaters off at night if the maker allows discharge in frost.

## One cold night, not a winter

A night takes 8 to 11 kWh and the day needs its own share; a dark northern winter day brings about 9 with the big solar plan. How often the sun reaches the charge is for the energy model; if it is rare, 0 °C nights off-grid are rare. Nights a year with a low under 0 °C: 153 in Minneapolis, 154 in Denver, 49 in Atlanta, 22 in Seattle, 4 in Phoenix.

**Not counted:** pauses for defrosting, wind, a real night's course of temperature, whether two sleepers notice an alarm.
