# Sleeping on battery in frost, with about 24 to 27 kWh

**Result: one night down to a forecast low of 0 °C can be reached. -5 °C only with a new, full battery, not promised. -10 °C not.** Until everything listed below is built and tested, the present rule stays: **on battery nobody sleeps when the forecast low is under +10 °C.**

CALCULATED (`sim/moisture/battery_nights.py`). Two halves, 14.3 kWh on the label each. Counted 5 K colder than the forecast, thick frost on the climate units, new air exchanger, lamps, dehumidifier and water heater locked off, 12 hours and 2 spare, the last 20% untouched. "Aged and cold" holds 72% of the label (ASSUMED). Checked by a separate reviewer; a second one checked the kWh table.

## With the battery that was chosen: 11.8 kWh in each half (DEC-055)

**This table replaces the one below, which was made for 14.3 kWh in each half.** Needed above empty at bedtime in the half with the rooms' unit. The other half needs 5.7 kWh in every row, 6.4 if new.

| Forecast low | Aged and cold, holds 8.5 kWh | New, holds 11.8 kWh |
| --- | --- | --- |
| +16 to +24 °C, no heating needed | 5.7 kWh, 67% | 6.4 kWh, 54% |
| +10 to +15 °C | 6.3 kWh, 74% | 7.0 kWh, 59% |
| +7 °C | 7.8 kWh, 92% | 8.5 kWh, 72% |
| +5 °C | 8.8, **does not fit** | 9.5 kWh, 81% |
| +2 °C | 10.8, **does not fit** | 11.5 kWh, 97% |
| 0 °C | 11.8, **does not fit** | 12.5, **does not fit** |
| hot, above +24 °C (hand sum) | 9.7, **does not fit** | 10.4 kWh, 88% |

- **Aged battery: +7 °C is not a promise. The limit is +10 °C,** the rule in force. On paper 0.7 kWh are left at +7, but that rests on rounded inputs and an assumed 72%; the garden's stirring fans (0.3 to 0.4 kWh) and the cooler bed may not be in it.
- **Nights above +24 °C do not fit an aged battery.** Then hookup, or sleep elsewhere. That row is only a hand sum; a proper one could change it.
- **New battery: +5 °C.** +2 fits only on paper, with 0.3 kWh left. 0 °C is out.
- How it was made: the net need of the checked table, plus 0.1 kWh for the gas sensors, fans and waiting units and 0.1 for heating from the far end of the house, plus 20% of what the battery holds that stays untouched. Whether this maker's battery holds 72% when old and cold is ASSUMED. **Checked by a separate reviewer:** the sums agree with the older table; +7 °C was struck as a promise. The 0.1 kWh for sensors, fans and waiting units should be 0.2.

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

**The limit for an aged battery was a forecast low of +7 °C, before the smaller battery was chosen; now +10.** At +5 only 1.3 kWh are left, 86 W through the night: one battery heater of 224 W or an exchanger without heat recovery breaks it. So +5 needs heat recovery proven in frost, and battery heaters off or in an insulated box.

**Checked by a second separate reviewer.** They confirmed the frost figures of the rooms' half and corrected the mild and hot rows and the hours after a failure. The 6 kWh of the other half were set after that check.

## What happens after one failure

| Failure | Heat after that | What people do |
| --- | --- | --- |
| **The rooms' unit itself dies** | The garden unit warms the garden and perhaps the rooms, still to be proven for the bed. Without it the bed drifts to 5 °C at 0 outdoors, 0 at -5 | **Get up and leave** |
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
