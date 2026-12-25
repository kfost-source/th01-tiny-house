# The house's own refrigerant sensor, relay and mixing fan

**Recommendation: a mixing fan of 110 L/s at each climate unit that runs all the time, a gas sensor at the unit's drip tray, one more at the garden's floor, and a relay that stops the compressors.** The garden's fan now runs during a leak as well; before, it was to stop.

Needed because our unit probably has no sensor of its own ([seats-and-refrigerant.md](seats-and-refrigerant.md)). **Newer: [gas-leak-fix.md](../gate-3/gas-leak-fix.md) wins on the fans.** CALCULATED by hand, no product chosen, nothing tested. R-454B, 0.49 kg in each unit by the maker's sheet, burnable limit taken as 0.296 kg/m³. **Checked by a separate reviewer: 10 findings, worked in, second check still due. A first version let the fan start only at the alarm; that was too late.**

**Overtaken in part (2026-12-25): no unit hangs in the closed garden any more.** The garden unit is over the sink, so its sensor and its mixing fan are there. Gas now comes into the garden only from the rooms, through the floor gap: the sensor at the garden's floor stays, and the new fan between garden and rooms **stops** at the alarm and with a dead sensor. **Floor plan 5 shows no gas fans at the units yet;** the four fans under the ceiling are left out of the count. At the 3% warning everybody leaves too, because a slow leak of the whole charge stays under 10% for good. The table below shows why no unit may go back into the garden. See [plan-5-air-gas-heat.md](plan-5-air-gas-heat.md).

## Why the fan runs in the garden, and all the time

The whole charge comes out within one minute. Share of the burnable limit in the garden, 4.2 m³:

| | Garden air at the end | In the unit's air stream | Under the trays |
| --- | --- | --- | --- |
| Fan already running, 110 L/s | 29 to 33% (39 if nothing leaves) | about 57% | as the rest, **if the air really reaches there** |
| Fan already running, 64 L/s | the same | about 75% | the same |
| Fan starts 15 s after the leak | | | 38% on average before it starts |
| Fan starts 35 s after the leak | | | **88% on average, over 100% in places** |
| No fan | unmixed | | **74 to 147%** |

- These figures assume that all the gas enters the fan's air. A fan that only blows past under the unit leaves it open. **Smoke test first, then the gas test.**
- Up to 33% can leave through the slot toward the dosing machine, 57% if the stream points at it. So the stream points away, and the machine is closed and cut from outside.
- Rooms: 25% in the stream plus up to 7% in the room, so about 32%. That is over the 25% for people. **No seat in front or below.**

## What to order and wire

| | Rooms' unit | Garden unit |
| --- | --- | --- |
| Sensor | At the coil's lower edge or drip tray, where gas passes with the fan on or off. **Needs the maker's yes** | The same, **and a second one 50 to 100 mm above the floor under the trays** |
| Kind | Infrared, for R-454B, set by its maker; shown to be blind to hydrogen and carbon monoxide | The same |
| Warning | **3% of the burnable limit** for a minute: compressors, hob and dosing machine off, everybody out, call a technician | The same |
| Alarm | **10%.** The standard's ceiling is [25%](https://www.ul.com/news/understanding-ul-60335-2-40-refrigerant-detector-requirements) | 10% |
| How fast | Sensor 10 s wished, 30 s at most; compressor off 1 s later | The same |
| Mixing fan | 110 L/s, always on, intake high at the unit | The same, with a second outlet under the trays |
| Motors | No brushes, no switch or plug in the gas area. **The same for exchanger, spare fan and hood flap** | The same, damp-proof |

**Why 3% as well:** all the gas of one unit, mixed in the rooms, gives only 6 to 7%, and a leak slower than about 150 seconds stays under 10% even in the air stream. With 10% alone nobody would be warned.

**The running fans can be small.** Three quiet 200 mm fans side by side for the rooms' unit: [40.8 L/s, 0.96 W and 18 dBA each](https://www.noctua.at/en/products/nf-a20-pwm/specifications) in free air, so about 120 L/s, **3 W** and 23 dBA together. In the garden the fans that stir its air anyway (20 to 30 W, already in the energy sum) do it, if they are damp-proof and always on. With 1 W for each of three sensors (ASSUMED; no figure found for a finished one) that is **about 6 W, 0.14 kWh a day** instead of the 0.72 first assumed. Free air is the best case: with a grille or duct they move less. **A reviewer reckons 98 to 110 L/s after losses, against 110 needed: take four, or measure.** They run on 12 V. No damp rating or fire behaviour shown, and no place in the plan yet. That the garden's fans draw at the leak is still to be shown too.

**Fans only at a gas reading?** That is how the sister manual and the UL rule work, and with a leak over 4 minutes it would do. For our harder case, everything out in one minute, it is too late. At 3 W the risk far outweighs the saving.

- **Leave the unit's own fan out of the count after the alarm.** The indoor unit is fed from the outdoor one in the sister manual, so a relay that cuts the outdoor unit stops it. Ask the maker how to stop the compressor alone.
- **Supply:** 24 V that stays on in every power-saving step. Sensor, alarm **and mixing fans** also have a small battery of their own, 15 minutes at least.
- **At the alarm:** sparking machines off by relays outside the gas area (hob, water heater, dosing machine, the garden's lamps and pumps), exchanger and spare fan on, bed fan off, hood off. No light switch, no plug. **Everybody leaves by a way that stays clear of the space under and in front of each unit,** and leaves the door open. If there is only one way and it passes there, the unit hangs in the wrong place: a condition for the layout.
- **Sensor dead or cut off, or a mixing fan without airflow:** compressors off, mixing fans on, sparking machines off, warning. Nobody sleeps there until it is repaired, because the gas is still in the unit.

## Keep it strictly apart from battery gas

| Alarm | Fans |
| --- | --- |
| Refrigerant alone | Mixing fans and fresh air **on** |
| Battery gas, or both alarms, or unknown gas, or smoke | **All fans off,** everybody out, power cut from outside |

- **Battery gas wins by hard wire.** That is also its weak point: a battery sensor that answers to refrigerant would stop the mixing just when it is needed. So its sensor is **shown to be blind to R-454B.** The battery hangs in an open frame under the floor and its sensor sits outdoors there, where refrigerant from a leaking outdoor unit or an open door can reach it.
- A watched wire: a break or a dead sensor gives a fault warning instead of a gas alarm, and the mixing fans keep running.
- Two lines with different plugs, each labelled with its gas, tested one after the other every year.
- No mixing fan in the power bay or near the battery.

## Open

- **Which charge is right for the rooms:** the maker's sheet says 0.49 kg, `dark-days-and-damp.md` speaks of 0.53 for the older unit, which would add about 8%.
- Leaks faster than one minute. Weight and price of three sensors, two fans, relay box and battery.
- **The gas test decides,** this sheet only prepares it. SAF-25 stays unmet.
