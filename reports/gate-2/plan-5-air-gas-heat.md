# Air, gas, heat and damp in floor plan 5

**Newer: [gas-leak-fix.md](../gate-3/gas-leak-fix.md) wins on the gas fans (now a tray with fans under each unit), and the garden's slot. [garden-dryer.md](../gate-3/garden-dryer.md) wins on drying: climate units and fresh-air exchanger do it, start at 53%, garden fan 60 L/s.**

**Result: the places on the rear wall stay. Five things must change:** the hob has power only while **both** climate units are off; each climate unit gets its own always-running fan against leaked gas (drawn since the frozen plan, still to be tested); the closed garden gets a fan; the dryer leaves the entrance cupboard ([dryer-place.md](dryer-place.md)); the two outdoor units stand about 150 mm apart instead of 50. PROVISIONAL. SAF-25 stays unmet. Checked by a separate reviewer, 10 findings, all worked in; the corrections still need a second check.

Garden end counted at x 3,170, moved forward with the dosing machine (2026-12-25). Everything is CALCULATED or SIMULATED from mostly ASSUMED inputs; nothing is measured. SIMULATED: heat and damp only. Scripts in `sim/moisture/`: `rooms_unit_air.py`, `rear_stack.py`, `short_house.py`.

## 1. The rooms' unit in front of the garden's end

| | End at 3,620, as drawn | **End at 3,170, forward** |
| --- | --- | --- |
| Free air in front | 0.86 m | **1.31 m** |
| Air speed at the end wall, fan high / low | 1.9 / 1.1 m/s | 1.5 / 0.9 |
| Turned air passes the hood | along its edge | 0.45 m before it, 0.82 m before the pan |
| Speed there, high / low | 0.5 to 1.2 / 0.3 to 0.7 | 0.4 to 1.1 / 0.2 to 0.6 |

**It blows at the hob in both places.** A hood begins to spill in side drafts of about [0.2 m/s](https://pmc.ncbi.nlm.nih.gov/articles/PMC4551065/) (SOURCED, another kind of hood). **Smallest change: the relay that already cuts the hob while the garden's unit runs watches both units.** It also needs a healthy, quiet gas sensor and proven air at both units' gas fans, because the units' own fans are off just when the pan is hot. At -10 °C outdoors, with the hood drawing in cold air, the rooms lose about 3 °C in 15 minutes with the lid on and 7 in 30 with it off, heat of the pan left out. **So the rule of [hood-air.md](hood-air.md) holds: under -5 °C at most 15 minutes, lid on.** A smoke test may later allow the rooms' unit on low.

**The warmth still reaches the bed, as long as only a little warm air goes straight back in.** How much does is unknown. Lowest outdoor temperature on hookup, careful case, bed at 18 °C:

| Share of its own warm air drawn back | Both units | One unit | With the four mixing fans blowing forward, both / one |
| --- | --- | --- | --- |
| None | -12 | -4.5 | -16.5 / -5 |
| 35% | **-10** | **-3.5** | -14 / -4.5 |
| 50% | -5 | +0.5 | -8 / -1 |

- **-10 and -3 °C count only after a test shows that at most a third goes back. Until then: real outdoor temperature -5 °C with both units, 0 °C with one.** With 5 °C of margin that is a **forecast** low of 0 °C with both and +5 °C with one; after the test -5 and +2. The margin is thin: at a third the inlet reaches 30 °C, where the unit turns itself down. Test each unit alone, also the garden's one, which blows at the power bay 1.1 m ahead. Heating on high, three thermometers: at its outlet, at its inlet, and in the room 1.5 m to the side. **Inlet minus room is at most a third of outlet minus room.**
- **On such nights both units run on high all night, both on the thermometer at the bed.** On low the inlet would reach 33 °C. High is 35 dBA at the unit, so the night can be louder than the 30 dBA allowed at the pillow.
- **The four fans under the ceiling (x 2,100 to 2,900) blow straight toward the front and miss the bed's doorway.** They are for warmth and stop at the refrigerant alarm; the gas fans of section 3 are separate ones.
- The upright vanes, set by hand, point toward the aisle.

## 2. Both outdoor units at the rear

| | Result |
| --- | --- |
| Pipes, no gas added | Rooms' unit to the **lower** one 2.8 to 3.1 m; garden's unit to the **upper** one 1.4 to 1.7 m. 7.5 m come filled, so **0.49 kg each, nothing added** |
| Shortest pipe allowed | 3 m in the sister manual. **Garden's pipe is laid with a flat loop of about 1.7 m outdoors,** the rooms' one with a small bend |
| Air | 850 L/s each, away from the wall, 3 °C warmer in summer, 1 °C colder in winter. 100 mm behind, **1 m free behind the house, 2 m better**; no car, wall or closed cover there |
| Between the two | **50 mm is too tight: about 150 mm (ASSUMED),** with a sloped tray under the upper one. It drips about 0.4 L an hour in frost, which would freeze on the lower one. Upper one then ends at 1,140 |
| Fixing | Each on brackets of its own, soft mounts, nothing resting on the lower one. About 60 kg; shell checks it (SAF-08) |
| Noise at full power | Pillow 7 to 13 dBA by air, rear of the rooms 29 to 35, neighbour at 10 m 37. Humming through the wall is left out |
| Gas outdoors | Joints on the side away from the glass door, 40 mm beside it. The gas is heavy and sinks below the floor of the house. Both stop at battery gas and at smoke |

The maker's own manual is still to be read for distances and stacking. Another maker, Daikin, forbids stacking its 115 V unit. **So the maker's yes is needed before buying.** The long pipe to the front would have taken 10 to 52 g more gas; that question is closed.

## 3. A refrigerant leak, garden closed to the ceiling

No unit and no pipe is in the garden now, so a climate unit's gas gets in only through the floor gap. The dryer meant for the garden must hold a non-flammable gas. All fans off, all 0.49 kg of one unit:

| Share of the burnable limit | Out in 1 minute | Out in 4 minutes |
| --- | --- | --- |
| **Worktop under the garden's unit** | **71% on average, about 100% in the middle: it can burn** | 30%, about 42 in the middle |
| **Under the rooms' unit: pump and lamp on the water cabinet,** z 1,000 | **82% on average, about 115% in the middle: it can burn** | 35%, about 48 in the middle |
| Hands of a person at the dosing machine's screen, z 1,100 | **96%, about 135 in the middle: it can burn** | 41%, about 57 |
| Their face, z 1,600 | **about 280%, 390 in the middle** | 140%, about 195 |
| Room floor | **33 to 57%** | 13 to 31% |
| Garden's floor | at most as rich as the room floor outside it | the same |
| All mixed, rooms and garden | 5% | 5% |

- **SAF-25 is unmet,** as before; the limit is 25%. Counted with 0.303 kg/m³ as the burnable limit; with the 0.296 of the sensor page all figures rise by 2%. If the gas escapes in half a minute, the worktop is over 100% on average. The slot being the only high opening no longer matters: it was to let gas out of the garden, and the gas now starts outside.
- **Frozen plan 5 (fffbbb7e): the plant shelf that used to catch the gas under the rooms' unit has moved forward.** The gas now falls straight onto the person at the dosing machine's screen, the drinking pump P-101, the ultraviolet lamp UV-101 and the machine's rear end. **At the warning (3% of the burnable limit, about 0.35% by volume) pump, lamp and dosing machine lose power together, by wire, outside the gas area.** In a one-minute leak that is too late to rely on: the sensor needs seconds, the gas falls 1 m in about one. So the gas fans are the protection; the switch is only an extra.
- **The gas fans are drawn flat on the wall, 60 mm deep; the unit above is 200 deep.** Gas from its front edge falls 140 mm in front of them and may miss them. Needed: a tray or lip under the unit that leads gas back to the fans, and free air behind them. Only the test shows whether it works.
- **No climate unit is filled before the fans have passed.** The outdoor units come filled, so in practice: **their service valves stay shut and tagged until the gas fans at both units have passed the smoke test and the gas test** below.
- **New: the worktop.** Sink, refrigerator and hob are beside it. No plug, switch or open flame under either unit that stays live at 3%.
- **The gas fans:** [own-gas-sensor.md](own-gas-sensor.md) asks for 110 L/s at **each** unit, always on, drawing at the unit. If they catch everything, a one-minute leak gives 25% in their stream and about 30% with what is already in the room; with one of three fans dead 37 and 42. The four fans under the ceiling, 1.6 to 2.4 m away, are no replacement for them; with all the gas in their stream it would carry 27% toward the bed. Needed: three 200 mm fans at each unit, about 3 W each set. Until they are there and tested, there is no protection against a fast leak. Both sets together: about 4 kg with guards and mounts (ASSUMED), 6 W day and night or 0.14 kWh a day, about 26 dBA at 1 m and 19 at the pillow, which lifts the quiet night from 27 to about 28 dBA (CALCULATED from the maker's figures in free air; 30 allowed).
- **Smoke, battery gas, unknown gas and carbon monoxide stop all fans, the gas fans too, and both climate units.** With refrigerant alone the gas fans always keep running. **So each of those sensors must be shown to be blind to R-454B before filling,** or a leak switches off its own protection.
- **SAF-25 stays unmet even with working fans:** it asks for 25% with every fan off. To stay under 25% with fans, room counted in, takes 136 L/s at each unit, about 205 if two of three fans must be enough (CALCULATED). 110 is the decided figure; raise it if the tests fail.
- **Garden fan, bed fan, ceiling fans and hood flap stop at the refrigerant alarm and at a dead sensor; the gas fans at the units stay on.** If the garden fan kept running it would pull room gas in. Without it the garden can reach 33 °C. A third sensor stays at the garden's floor.
- **Side wall 1, between garden and dosing machine: all leaks together at most 5 cm².** Even with pure gas standing 0.3 m deep against it for a minute, the garden's mixed air then stays near 13% of the burnable limit (CALCULATED, hand sum; 5 cm² let through 1.2 L/s at 10 Pa). It has a joint, a notch, three hose holes and a floor opening of 60 x 150 mm for two pipes to seal (garden thread); none is shown to be tight. **The rubber block in the floor opening may take at most 2 of the 5 cm²:** pressed in, no gap over 0.3 mm on average along its roughly 0.7 m of edges. Left out, it is 90 cm² and the limit is broken.
- **With the unit's fan on,** its stream carries 24%, but 37% if a third of the air goes back in. That is over 25 too.

### The two tests before any valve opens

1. **Smoke test.** Both units off, then on. Smoke let out along the unit's whole underside and front edge: all of it must be seen going into the gas fans, none reaching z 1,600. Again with one fan of three stopped, with the glass door open, with the ceiling and garden fans on.
2. **Gas test, with a heavy, non-flammable gas.** 0.19 m³ of carbon dioxide (0.35 kg, the same volume as one unit's refrigerant) let out at the unit in one minute, nobody inside, meters read from outdoors. At face, hands, water cabinet, worktop and floor at most **2.9% by volume** (the test's limit; the alarm has its own), a quarter of the burnable limit of R-454B. **With 110 L/s about 2.9 to 3.5% is expected in the fans' stream, so the test may well fail.** Carbon dioxide falls at about three quarters of the speed and is easier to catch, so **run it again with the gas fans at 67% and the gas let out in 90 s** (rough scaling), again with one of three fans stopped, and again with the unit's fan on. A pass is evidence and falls short of proof.
   Meters that read to 10%, answer in a few seconds and keep the peak. Gas from a filled bag; straight from a bottle it is too cold. **Danger:** on the floor it can stand at about 7%, and 4% is taken as immediately dangerous. Bottle and valve outdoors, two people, no animals; nobody goes in before the meter shows under 0.1% at the floor, in the garden and in low cabinets.

Then the wired alarm 10 times out of 10, then the technician opens the valves. If a test fails: a deeper tray or stronger fans, and again.

## 4. Heat, damp and water in the shorter house

**It runs in the cloud, in 15 seconds.** Five cities, hourly weather of several years, full garden, its share before the new end. Loss of the house 36.5 W/K, glass 7.62 m² (garden window of the frozen plan, thinner floor under the raised bed). SYS-004 asks for 40 to 60% humidity in 95% of the hours.

| | Atlanta | Denver | Minneapolis | Phoenix | Seattle |
| --- | --- | --- | --- | --- | --- |
| **Chosen: dryer in the garden, held at 47%, garden fan 80 L/s:** % of hours in the band | 98.3 | 97.7 | 97.4 | **94.6** | 98.0 |
| Garden's hottest hour, °C | 29.6 | 29.0 | 29.2 | 29.2 | 29.5 |
| Whole house, kWh a day | 21.7 | 18.8 | 21.5 | 22.3 | 19.1 |
| Water caught, L a day | 11.9 | 5.2 | 9.0 | 7.9 | 8.4 |
| Before: 30 L/s, one dryer for garden and rooms, in the cupboard | 95.6 | 96.7 | 95.1 | 94.3 | 99.5 |
| Dryer in the garden with only 30 L/s, garden at 60% | **44.0** | 74.7 | 45.1 | 86.1 | **33.1** |
| Dryer only in the rooms, 30 L/s | 89.0 | 96.6 | 91.3 | 94.1 | 98.7 |
| No dryer, the climate units dry | **52.7** | 92.8 | 63.1 | 91.2 | 58.3 |
| No fan, 10 L/s through the openings: hottest hour, °C | **32.0** | 31.8 | 31.6 | 30.3 | **32.8** |
| the same: % of hours over 28 °C in the garden | **38** | 13 | 24 | 30 | 24 |
| Only the open shelves grow: % in the band | 99.3 | 89.4 | 93.9 | 88.8 | 99.8 |
| Nothing grows | 88.8 | 33.5 | 68.4 | 46.0 | 95.7 |

- **A closed garden without a climate unit gets too warm.** Warmth alone moves only 3 to 9 L/s through the slot and the floor gap. **A fan between garden and rooms cures it: 80 L/s** (about 20 W, ASSUMED), because the dryer now sits in the garden and all the rooms' damp must get there.
- **The outdoor damper adds half a point at most.** It stays in `machines.md`, but if its place is a problem it can go.
- **The dryer leaves the entrance cupboard:** [dryer-place.md](dryer-place.md). The garden needs 47% there; at 50% and 80 L/s Seattle falls to 85%.
- **Phoenix is just missed, too dry.** Every city gets drier when fewer plants grow; nothing in the house adds water then.
- **Storage of damp in walls and fabric decides.** With 3 instead of 4 times the air's own content: Atlanta 91.8, Minneapolis 93.0 (with damper). With 6: all pass. **So SYS-004 is within reach but still to be shown.**
- The rooms stay between 20 and 26 °C with two working units. Water: plants breathe out 12 L a day; people's use was left unchanged and outside the simulation.
- **Left out:** cold corners and frost on the new frames, the raised bed as a zone of its own (SYS-004 asks for it), a hot day with the units dead, still layers of warm air under the garden's ceiling, the off-grid balance. The garden fan is still missing from the plan, the weight list and the wiring.
- Checked against itself: half the time step changes nothing (0.1 points); water in and out agree within 0.01%. The 5-minute step of the older runs was too coarse for this garden; the older results themselves change by less than half a point.

## 5. Standing under the rooms' unit at the dosing machine

The unit's underside is at 1,998 mm, 34 less than our own rule for walkways. **A service place only; staying there is forbidden.** PROVISIONAL, no gas test.

| | Conditions |
| --- | --- |
| Daily minute, and emptying the can (about 5 minutes, machine stopped) | **Climate unit off**, gas sensor healthy and quiet. Once gas fans at the unit are built, tested and seen running, the unit may stay on |
| Scrubbing, hoses, any electronics' box open | **Machine unplugged** from outside the gas area. Both climate units off, gas fans seen running, sensor quiet, glass door open. No flame, no power tool |
| Calibration, safety test, weekly look at the probes, telling the machine that its water is new, pouring in the cleaner and pressing Start: **with power** | The same, but electronics' boxes shut and plugs left in. At the 3% warning the machine loses its power by itself |
| Cleaning cycle, about 35 minutes, **with power** | All doors of the machine shut. The person watches the tub from the aisle **toward the front door, at x 2,600 or less,** about 1.9 m from the units. **Both units stay off,** gas fans running, sensor quiet; the glass door may be shut. Forbidden when it is really colder than -5 °C outdoors: the rooms cool by about 3 °C |
| No gas fans, or one that stands still | No calibration and no cleaning there. Filling or using the climate units without them is forbidden |
| At the 3% warning | Out by the front door |
| Always | No seat. Padded lower edge. People over about 1.95 m stoop |

**In pieces** (garden thread, from the machine's manual and program 3.11.0, still to be tried): calibration can stop after each probe, for pH after both cups. All probes go back before "Finish"; after a hurried exit probes first, only then OK. The safety test has to run in one piece, about 5 minutes (ASSUMED). In frost at most 15 minutes at a time with the glass door open, in summer in the cool of the morning. Start a few days before a probe is due.

**Why calibration may have power:** a unit that is off still holds its 0.49 kg. With 110 L/s drawn past it, a one-minute leak gives 25% of the burnable limit in the stream and about 30% with what is already in the room, perhaps 45% in its middle: under the limit where it can burn, though over the 25% of SAF-25 (CALCULATED, still to be tested; leaks faster than half a minute are left out). Without the fans gas at 96% of the burnable limit, 135 in the middle, reaches the hands of a person at the screen, and one spark would do.

## 6. The raised bed's thinner floor

**Damp will collect under the mattress unless air moves there.** The floor over the truck is 65 mm of PVC foam instead of 135 mm of XPS (shell thread). It loses 0.48 instead of 0.25 W/m²K; the whole house loses about 1.3 W/K more, 4%. The cold limits stay. The two steel beams make the floor only 0.1 to 0.2 °C colder, because the foam lies between them and the room (CALCULATED, `sim/moisture/bed_floor.py`; corners and screws left out).

| Coldest spot of the floor under the bed, over a beam, room 20 °C and 50% | 0 °C outdoors | -5 °C | -10 °C |
| --- | --- | --- | --- |
| Mattress straight on the floor, or slats with still air | 7 °C, **wet** | 4 °C, **wet** | 1 °C, **wet** |
| Slats, 5 L/s led under them | 14.5 °C, 71% humidity | 13.2 °C, 77% | 11.8 °C, **84%** |
| **Slats, 10 L/s led under them** | 16.2 °C, 63% | **15.3 °C, 67%** | 14.4 °C, 71% |

- **Rule: a mattress on this floor or on a closed box is forbidden.** Slats, at least 40 mm free from end to end, and 10 L/s of the bed's air led in under them, day and night while the house is heated. Mould begins at about 80%. 40 mm more foam without moving air fails to cure it: still 96 to 99% at 0 °C.
- **This holds with 20 °C at the bed.** With 17 °C there and the same moisture, 10 L/s give 79% at -5 °C and 84% at -10; two sleepers add perhaps 4 points. Below about 18 °C: more air, or 25 mm of XPS as well. A humidity sensor belongs at the far end of the gap.
- **Room air at 60% lifts -5 °C to 81%:** then air the bed by day, mattress up.

## Words for the order of work, step C5 (still to go into `manufacturing/plan.yaml`)

"The outdoor units come filled. Their service valves stay shut and tagged until the gas fans at both units have passed the smoke test and the gas test of plan-5-air-gas-heat.md and the wired alarm has worked 10 times out of 10." Limit of the check: "All smoke goes into the gas fans. Test gas at most 2.9% by volume at face, hands, water cabinet, worktop and floor." The old words on garden openings of 1,000 cm² and leak troughs go out.

## Still open

Smoke test (hob, bed, share drawn back); gas test; the maker's yes to stacking, to 30 mm at the side and to the short pipe; a tray that leads the gas to the fans; the dryer's place and the bigger garden fan (layout, garden).
