# Sleeping on battery in frost, with about 27 kWh

**Result: one night down to a forecast low of 0 °C can be reached. -5 °C only with a new, full battery, not promised. -10 °C not.** Until everything listed below is built and tested, the present rule stays: **on battery nobody sleeps when the forecast low is under +10 °C.**

CALCULATED (`sim/moisture/battery_nights.py`). Two halves, 14.3 kWh on the label each. Counted 5 K colder than the forecast, thick frost on the climate units, new air exchanger, lamps, dehumidifier and water heater locked off, 12 hours and 2 spare, the last 20% untouched. "Aged and cold" holds 72% of the label (ASSUMED). Checked by a separate reviewer; the kWh table was made after that check from the same sums and is not checked again.

## The rule in kWh, not in percent

Percent says nothing while the battery ages. The meter must count against the measured capacity. Needed above empty at bedtime:

| Forecast low | Each half, if both units warm the bed | Rooms' unit alone warms the bed: its half / the other | That half, new battery | aged and cold |
| --- | --- | --- | --- | --- |
| **+10 to +24 °C** | **4.5 kWh** | 4.5 / 4.5 | 32% | 45% |
| above +24 °C (cooling, hand sum) | 7 / 4.5 | 7 / 4.5 | 50% | 70% |
| +5 °C | 7 | 9 / 4.5 | 63% | 87% |
| +2 °C | 8.5 | 11 / 5 | 77% | does not fit |
| 0 °C | 9 | 12 / 5 | 84% | does not fit |
| -5 °C | 11.5 | does not fit | | |

**The figures already contain the untouched 20%** (2.1 kWh of an aged, cold half), so they are compared with all that a half holds: 10.3 kWh aged and cold. If the battery's own electronics stop at 20% of the **label**, add 0.8 kWh.

**The honest limit for an aged battery with today's proof is therefore a forecast low of +5 °C:** 9.1 kWh of 10.3, or 9.9 with the stop at 20% of the label. That is almost full, so +7 °C, 8 kWh, is the one that leaves room. +2 and 0 °C need a fairly new battery or the garden unit's proof.

**Until a test shows that the garden unit's heat reaches the bed, the third column counts.** The percentages belong to it. The switch that lets the rooms' unit run from either half lets it use the other half's rest, once a night.

**Why 4.5 kWh in mild nights:** no heat is needed; at +10 °C outdoors the bed stays at about 15. What must live is fresh air, alarms, controllers and the refrigerator, 0.25 kW together. One half then carries all of it for 14 hours if the other dies.

## What happens after one failure

| Failure | Heat after that | What people do |
| --- | --- | --- |
| **The rooms' unit itself dies** | The garden unit warms the garden and perhaps the rooms, not proven for the bed. Without it the bed drifts to 5 °C at 0 outdoors, 0 at -5 | **Get up and leave** |
| **The half that carries the rooms' unit dies** | After the change-over about 8 hours if it happens at bedtime, 6 if four hours later | Switch over, then leave. Not a way to finish the night |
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
