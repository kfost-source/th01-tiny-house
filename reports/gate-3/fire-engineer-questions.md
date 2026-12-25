# What a fire engineer has to judge about the floor battery

2026-12-25. **Nobody has been contacted.** Asking needs the owner's yes. Written so that an engineer can start without reading the whole project.

**The house in five lines.** A towed house, 7.4 m long, 2.42 m wide. Two people sleep in a raised bed at the front, with one window on each side. The front door is on one long side. The owner wants about 27 kWh of lithium iron phosphate in the floor, always on board, as finished modules. Our hand sums do **not** show that two sleepers get out if a cell fails.

## Questions, most important first

1. **Can people sleep over such a battery at all,** and on what conditions?
2. **What failure must we design for:** one cell, several, or the whole module after a crash or water? Our cell study cannot rule out that a whole module fails, nor show that the second one stays whole (`battery-spread.md`, branch `gate3/battery-spread`).
3. **Which danger marks count** for people climbing out in about 53 to 99 seconds? We used 95 ppm of hydrogen fluoride, 1,400 ppm of carbon monoxide and a quarter of the burnable limit.
4. **Is a duct to a raised pipe a sound idea,** or does it add dangers (blast in duct or module, flame at the mouth, a pipe left down)?
5. **How should the spread of the gas round the house be shown:** by simulation, by a test, or both? Our sums rest on one assumed factor and do not cover calm air.
6. **May a filter count,** and what test would show it?
7. **What must the floor above the module withstand,** and for how long? We asked 30 minutes.
8. **How should the alarm wake and direct people,** and which way out?
9. **Which full test is needed before anybody sleeps aboard?**
10. **Which electrical parts inside the house need a rating for burnable gas at all,** if any: inverters, fans, switches, heat pumps, hob, lamps, refrigerator? Or is it enough that nothing gets in and everything stops at the alarm?

## Papers the engineer would need

| Paper | State |
| --- | --- |
| Fire test report of the chosen module, cell, module and unit level (UL 9540A or equal) | **Missing.** The makers must be asked |
| Gas in litres and seconds, hydrogen fluoride in grams | **Missing** |
| Module drawing: valves, opening pressure, back pressure allowed | **Missing** |
| Maker's word on towing, position and a piped outlet | **Missing** |
| Floor plan, openings, bed windows, ladders | Layout version 3, not final |
| Pack drawing and place | First version, pack thread |
| Escape times | Hand sums; trials not done |
| Our sums and their limits | [floor-battery-vent.md](floor-battery-vent.md), [battery-spec-fire.md](battery-spec-fire.md), [bed-fire.md](bed-fire.md), [floor-battery-filter.md](floor-battery-filter.md) |
| Duct, pipe and checks | [floor-battery-duct.md](floor-battery-duct.md) |

## What we already know is weak

- No independent person has reviewed the gas sums. An automatic filter stopped our separate reviewer.
- With a fast burst neither a 100 nor a 280 Ah cell passes our own mark.
- The place around the axles was not judged, and no flow simulation is prepared.

**Until the engineer has answered: nobody sleeps in the house with this battery aboard, and no module is chosen on the strength of these pages.**
