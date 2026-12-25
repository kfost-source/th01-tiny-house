# The house's own refrigerant sensor, relay and mixing fan

**Recommendation: a mixing fan of 110 L/s at each climate unit that runs all the time, a gas sensor at the unit's drip tray, one more at the garden's floor, and a relay that stops the compressors.** The garden's fan now runs during a leak as well; before, it was to stop.

Needed because our unit probably has no sensor of its own ([seats-and-refrigerant.md](seats-and-refrigerant.md)). CALCULATED by hand, no product chosen, nothing tested. R-454B, 0.49 kg in each unit by the maker's sheet, burnable limit taken as 0.296 kg/m³. **Checked by a separate reviewer: 10 findings, worked in, not checked again. A first version let the fan start only at the alarm; that was too late.**

## Why the fan runs in the garden, and all the time

The whole charge comes out within one minute. Share of the burnable limit in the garden, 4.2 m³:

| | Garden air at the end | In the unit's air stream | Under the trays |
| --- | --- | --- | --- |
| Fan already running, 110 L/s | 29 to 33% (39 if nothing leaves) | about 57% | as the rest, **if the air really reaches there** |
| Fan already running, 64 L/s | the same | about 75% | the same |
| Fan starts 15 s after the leak | | | 38% on average before it starts |
| Fan starts 35 s after the leak | | | **88% on average, over 100% in places** |
| No fan | not mixed | | **74 to 147%** |

- These figures assume that all the gas enters the fan's air. A fan that only blows past under the unit does not ensure it. **Smoke test first, then the gas test.**
- Up to 33% can leave through the slot toward the dosing machine, 57% if the stream points at it. So the stream points away, and the machine is closed and cut from outside.
- Rooms: 25% in the stream plus up to 7% in the room, so about 32%. That is over the 25% for people. **No seat in front or below.**

## What to order and wire

| | Rooms' unit | Garden unit |
| --- | --- | --- |
| Sensor | At the coil's lower edge or drip tray, where gas passes with the fan on or off. **Needs the maker's yes** | The same, **and a second one 50 to 100 mm above the floor under the trays** |
| Kind | Infrared, for R-454B, set by its maker; shown to be blind to hydrogen and carbon monoxide | The same |
| Warning | **3% of the burnable limit** for a minute: compressors off, air the house, call a technician | The same |
| Alarm | **10%.** The standard's ceiling is [25%](https://www.ul.com/news/understanding-ul-60335-2-40-refrigerant-detector-requirements) | 10% |
| How fast | Sensor 10 s wished, 30 s at most; compressor off 1 s later | The same |
| Mixing fan | 110 L/s, always on, intake high at the unit | The same, with a second outlet under the trays |
| Motors | No brushes, no switch or plug in the gas area. **The same for exchanger, spare fan and hood flap** | The same, damp-proof |

**Why 3% as well:** all the gas of one unit, mixed in the rooms, gives only 6 to 7%, and a leak slower than about 150 seconds stays under 10% even in the air stream. With 10% alone nobody would be warned.

**Price of the running fans:** 15 W each (ASSUMED), **0.72 kWh a day for both,** and noise in the rooms at night that is not in [night-noise.md](night-noise.md). The units' own fans can do it if the maker allows them to run all the time; second speed gives 111 L/s, but 35 dBA.

- **Do not count on the unit's own fan after the alarm.** The indoor unit is fed from the outdoor one in the sister manual, so a relay that cuts the outdoor unit stops it. Ask the maker how to stop the compressor alone.
- **Supply:** 24 V that saving power never cuts. Sensor, alarm **and mixing fans** also have a small battery of their own, 15 minutes at least.
- **At the alarm:** sparking machines off by relays outside the gas area (hob, water heater, dosing machine), exchanger and spare fan on, bed fan off, hood off. No light switch, no plug. **Everybody leaves by a way that does not pass under or in front of a unit,** and leaves the door open. If there is only one way and it passes there, the unit hangs in the wrong place: a condition for the layout.
- **Sensor dead or cut off, or a mixing fan without airflow:** compressors off, mixing fans on, sparking machines off, warning. Nobody sleeps there until it is repaired, because the gas is still in the unit.

## Never mix it up with battery gas

| Alarm | Fans |
| --- | --- |
| Refrigerant alone | Mixing fans and fresh air **on** |
| Battery gas, or both alarms, or unknown gas, or smoke | **All fans off,** everybody out, power cut from outside |

- **Battery gas wins by hard wire.** That is also its weak point: a battery sensor that answers to refrigerant would stop the mixing just when it is needed. So its sensor sits **inside the sealed battery space** and is shown to be blind to R-454B.
- A watched wire: a break or a dead sensor gives a fault warning, not a gas alarm, and does not stop the mixing fans.
- Two lines with different plugs, each labelled with its gas, tested one after the other every year.
- No mixing fan in the power bay or near the battery.

## Open

- **Which charge is right for the rooms:** the maker's sheet says 0.49 kg, `dark-days-and-damp.md` speaks of 0.53 for the older unit, which would add about 8%.
- Leaks faster than one minute. Weight and price of three sensors, two fans, relay box and battery.
- **The gas test decides,** not this sheet. SAF-25 stays not met.
