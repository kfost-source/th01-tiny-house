# Air, gas, heat and damp in floor plan 5

**Result: the places on the rear wall stay. Five things must change:** the hob has power only while **both** climate units are off; each climate unit gets its own always-running fan against leaked gas, which plan 5 does not show; the closed garden gets a small fan; the dryer gets a place in the rooms; the two outdoor units stand about 150 mm apart, not 50. PROVISIONAL. SAF-25 stays not met. Checked by a separate reviewer, 10 findings, all worked in; the corrections were not checked again.

Garden end counted at x 3,170, moved forward with the dosing machine (2026-12-25). Everything is CALCULATED or SIMULATED from mostly ASSUMED inputs; nothing is measured. SIMULATED: heat and damp only. Scripts in `sim/moisture/`: `rooms_unit_air.py`, `rear_stack.py`, `short_house.py`.

## 1. The rooms' unit in front of the garden's end

| | End at 3,620, as drawn | **End at 3,170, forward** |
| --- | --- | --- |
| Free air in front | 0.86 m | **1.31 m** |
| Air speed at the end wall, fan high / low | 1.9 / 1.1 m/s | 1.5 / 0.9 |
| Turned air passes the hood | along its edge | 0.45 m before it, 0.82 m before the pan |
| Speed there, high / low | 0.5 to 1.2 / 0.3 to 0.7 | 0.4 to 1.1 / 0.2 to 0.6 |

**It blows at the hob in both places.** A hood begins to spill in side drafts of about [0.2 m/s](https://pmc.ncbi.nlm.nih.gov/articles/PMC4551065/) (SOURCED, another kind of hood). **Smallest change: the relay that already cuts the hob while the garden's unit runs watches both units.** It also needs a healthy, quiet gas sensor and proven air at both units' gas fans, because the units' own fans are off just when the pan is hot. At -10 °C outdoors, with the hood drawing in cold air, the rooms lose about 3 °C in 15 minutes with the lid on and 7 in 30 with it off, heat of the pan not counted. **So the rule of [hood-air.md](hood-air.md) holds: under -5 °C at most 15 minutes, lid on.** A smoke test may later allow the rooms' unit on low.

**The warmth still reaches the bed, if not too much warm air goes straight back in.** How much does is unknown. Lowest outdoor temperature on hookup, careful case, bed at 18 °C:

| Share of its own warm air drawn back | Both units | One unit | With the four mixing fans blowing forward, both / one |
| --- | --- | --- | --- |
| None | -12 | -4.5 | -16.5 / -5 |
| 35% | **-10** | **-3.5** | -14 / -4.5 |
| 50% | -5 | +0.5 | -8 / -1 |

- **-10 and -3 °C count only after a test shows that at most a third goes back. Until then: real outdoor temperature -5 °C with both units, 0 °C with one.** With 5 °C of margin that is a **forecast** low of 0 °C with both and +5 °C with one; after the test -5 and +2. The margin is thin: at a third the inlet reaches 30 °C, where the unit turns itself down. Test each unit alone, also the garden's one, which blows at the power bay 1.1 m ahead. Heating on high, three thermometers: at its outlet, at its inlet, and in the room 1.5 m to the side. **Inlet minus room is at most a third of outlet minus room.**
- **On such nights both units run on high all night, both on the thermometer at the bed.** On low the inlet would reach 33 °C. High is 35 dBA at the unit, so the night can be louder than the 30 dBA allowed at the pillow.
- **The four fans under the ceiling (x 2,100 to 2,900) blow straight toward the front, not at the bed's doorway.** They are for warmth and stop at the refrigerant alarm; they are not the gas fans of section 3.
- The upright vanes, set by hand, point toward the aisle.

## 2. Both outdoor units at the rear

| | Result |
| --- | --- |
| Pipes, no gas added | Rooms' unit to the **lower** one 2.8 to 3.1 m; garden's unit to the **upper** one 1.4 to 1.7 m. 7.5 m come filled, so **0.49 kg each, nothing added** |
| Shortest pipe allowed | 3 m in the sister manual. **Garden's pipe is laid with a flat loop of about 1.7 m outdoors,** the rooms' one with a small bend |
| Air | 850 L/s each, away from the wall, 3 °C warmer in summer, 1 °C colder in winter. 100 mm behind, **1 m free behind the house, 2 m better**; no car, wall or closed cover there |
| Between the two | **50 mm is too tight: about 150 mm (ASSUMED),** with a sloped tray under the upper one. It drips about 0.4 L an hour in frost, which would freeze on the lower one. Upper one then ends at 1,140 |
| Fixing | Each on brackets of its own, soft mounts, nothing resting on the lower one. About 60 kg; shell checks it (SAF-08) |
| Noise at full power | Pillow 7 to 13 dBA by air, rear of the rooms 29 to 35, neighbour at 10 m 37. Humming through the wall is not in it |
| Gas outdoors | Joints on the side away from the glass door, 40 mm beside it. The gas is heavy and sinks below the floor of the house. Both stop at battery gas and at smoke |

The maker's own manual was not read for distances and stacking. Another maker, Daikin, forbids stacking its 115 V unit. **So the maker's yes is needed before buying.** The long pipe to the front would have taken 10 to 52 g more gas; that question is closed.

## 3. A refrigerant leak, garden closed to the ceiling

No unit and no pipe is in the garden now, so gas gets in only through the floor gap. All fans off, all 0.49 kg of one unit:

| Share of the burnable limit | Out in 1 minute | Out in 4 minutes |
| --- | --- | --- |
| **Worktop under the garden's unit** | **71% on average, about 100% in the middle: it can burn** | 30%, about 42 in the middle |
| Shelf top under the rooms' unit | nearly pure gas | nearly pure gas |
| Room floor | **34 to 54%** (was 46) | 20 to 30% |
| Garden's floor | never richer than the room floor outside it | the same |
| All mixed, rooms and garden | 5% | 5% |

- **SAF-25 is not met,** as before; the limit is 25%. Counted with 0.303 kg/m³ as the burnable limit; with the 0.296 of the sensor page all figures rise by 2%. If the gas escapes in half a minute, the worktop is over 100% on average. The slot being the only high opening no longer matters: it was to let gas out of the garden, and the gas now starts outside.
- **New: the worktop.** Sink, refrigerator and hob are beside it. No plug, switch or open flame under the garden's unit, and none on the shelf under the rooms' unit.
- **The gas fans at the units are missing in plan 5.** [own-gas-sensor.md](own-gas-sensor.md) asks for 110 L/s at **each** unit, always on, drawing at the unit. The four fans under the ceiling, 1.6 to 2.4 m away, do not replace them; with all the gas in their stream it would carry 27% toward the bed. Needed: three 200 mm fans at each unit, about 3 W each set. Until they are there and tested, there is no protection against a fast leak. Both sets together: about 4 kg with guards and mounts (ASSUMED), 6 W day and night or 0.14 kWh a day, about 26 dBA at 1 m and 19 at the pillow, which lifts the quiet night from 27 to about 28 dBA (CALCULATED from the maker's figures in free air; 30 allowed).
- **Garden fan, bed fan, ceiling fans and hood flap stop at the refrigerant alarm and at a dead sensor; the gas fans at the units stay on.** If the garden fan kept running it would pull room gas in. Without it the garden can reach 33 °C. A third sensor stays at the garden's floor.
- **Side wall 1, between garden and dosing machine: all leaks together at most 5 cm².** Even with pure gas standing 0.3 m deep against it for a minute, the garden's mixed air then stays near 13% of the burnable limit (CALCULATED, hand sum; 5 cm² let through 1.2 L/s at 10 Pa). It has a joint, a notch, three hose holes and a floor opening of 60 x 150 mm for two pipes to seal (garden thread); none is shown to be tight. **The rubber block in the floor opening may take at most 2 of the 5 cm²:** pressed in, no gap over 0.3 mm on average along its roughly 0.7 m of edges. Left out, it is 90 cm² and the limit is broken.
- **With the unit's fan on,** its stream carries 24%, but 37% if a third of the air goes back in. That is over 25 too.

## 4. Heat, damp and water in the shorter house

**It runs in the cloud, in 15 seconds.** Five cities, hourly weather of several years, full garden, its share before the new end. Loss of the house 35.5 W/K, glass 8.24 m². SYS-004 asks for 40 to 60% humidity in 95% of the hours.

| | Atlanta | Denver | Minneapolis | Phoenix | Seattle |
| --- | --- | --- | --- | --- | --- |
| **Chosen: 30 L/s garden fan, drying for garden and rooms:** % of hours in the band | 95.7 | 96.7 | 95.2 | **94.3** | 99.5 |
| Garden's hottest hour, °C | 27.7 | 26.8 | 27.0 | 27.0 | 28.1 |
| Whole house, kWh a day | 21.0 | 18.4 | 21.0 | 21.5 | 19.2 |
| Water caught, L a day | 11.9 | 5.3 | 9.3 | 7.5 | 9.0 |
| The same and an outdoor damper: % in the band | 96.2 | 96.7 | 95.6 | 94.3 | 99.8 |
| Dryer only in the rooms: % in the band | 89.5 | 96.7 | 91.7 | 94.1 | 98.8 |
| Dryer only in the closed garden | **45.7** | 76.3 | 46.8 | 86.7 | **35.5** |
| No fan, 10 L/s through the openings: hottest hour, °C | **32.2** | 31.5 | 31.8 | 30.5 | **33.0** |
| the same: % of hours over 28 °C in the garden | **37** | 12 | 24 | 30 | 25 |
| Only the open shelves grow: % in the band | 99.3 | 89.3 | 94.0 | 88.6 | 99.8 |
| Nothing grows | 88.5 | 32.9 | 67.9 | 45.4 | 95.2 |

- **A closed garden without a climate unit gets too warm.** Warmth alone moves only 3 to 9 L/s through the slot and the floor gap. **A fan of 30 L/s between garden and rooms cures it** (about 3 W, ASSUMED). With 50 L/s and more, damp cities get worse. It needs an opening of its own, high up: about 150 cm² (ASSUMED).
- **The outdoor damper adds half a point at most.** It stays in `machines.md`, but if its place is a problem it can go.
- **The dryer has no place in plan 5.** It must dry the rooms, best with a second duct from the garden. A dryer inside the closed garden fails: the open shelves give 4 L a day straight to the rooms.
- **Phoenix is just missed, too dry.** Every city gets drier when fewer plants grow; nothing in the house adds water then.
- **Storage of damp in walls and fabric decides.** With 3 instead of 4 times the air's own content: Atlanta 91.8, Minneapolis 93.0 (with damper). With 6: all pass. **So SYS-004 is not shown, only within reach.**
- The rooms stay between 20 and 26 °C with two working units. Water: plants breathe out 12 L a day; people's use was not changed or simulated.
- **Not in it:** cold corners and frost on the new frames, the raised bed as a zone of its own (SYS-004 asks for it), a hot day with the units dead, still layers of warm air under the garden's ceiling, the off-grid balance. The garden fan is not in the plan, the weight list or the wiring.
- Checked against itself: half the time step changes nothing (0.1 points); water in and out agree within 0.01%. The 5-minute step of the older runs was too coarse for this garden; the older results themselves change by less than half a point.

## 5. Standing under the rooms' unit at the dosing machine

The unit's underside is at 1,998 mm, 34 less than our own rule for walkways. **A service place, not a place to stay.** PROVISIONAL, no gas test.

| | Conditions |
| --- | --- |
| Daily minute, and emptying the can (about 5 minutes, machine stopped) | **Climate unit off**, gas sensor healthy and quiet. Once gas fans at the unit are built, tested and seen running, the unit may stay on |
| Scrubbing, hoses, any electronics' box open | **Machine unplugged** from outside the gas area. Both climate units off, gas fans seen running, sensor quiet, glass door open. No flame, no power tool |
| Calibration, safety test, weekly look at the probes, telling the machine that its water is new, pouring in the cleaner and pressing Start: **with power** | The same, but electronics' boxes shut and plugs left in. At the 3% warning the machine loses its power by itself |
| Cleaning cycle, about 35 minutes, **with power** | All doors of the machine shut. The person watches the tub from the aisle **toward the front door, at x 2,600 or less,** about 1.9 m from the units. **Both units stay off,** gas fans running, sensor quiet; the glass door may be shut. Not when it is really colder than -5 °C outdoors: the rooms cool by about 3 °C |
| No gas fans, or one that stands still | No calibration and no cleaning there. The climate units are not filled or used without them |
| At the 3% warning | Out by the front door |
| Always | No seat. Padded lower edge. People over about 1.95 m stoop |

**In pieces** (garden thread, from the machine's manual and program 3.11.0, not tried): calibration can stop after each probe, for pH after both cups. All probes go back before "Finish"; after a hurried exit probes first, only then OK. The safety test cannot be split, about 5 minutes (ASSUMED). In frost at most 15 minutes at a time with the glass door open, in summer in the cool of the morning. Start a few days before a probe is due.

**Why calibration may have power:** a unit that is off still holds its 0.49 kg. With 110 L/s drawn past it, a one-minute leak gives 24% of the burnable limit in the stream and about 32% with what is already in the room, perhaps 45% in its middle: under the limit where it can burn, though over the 25% of SAF-25 (CALCULATED, not tested; leaks faster than half a minute are not covered). Without the fans nearly pure gas falls from the shelf top toward the machine, and one spark would do.

## Still open

Smoke test (hob, bed, share drawn back); gas test; the maker's yes to stacking, to 30 mm at the side and to the short pipe; a place for the gas fans at both units, the dryer and the garden fan (layout), and their weight.
