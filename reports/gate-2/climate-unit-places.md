# Where the two climate units hang, floor plan version 5

**Recommendation: both on the rear wall. The garden's unit over the sink, the rooms' unit over the plant shelves. No unit hangs in the closed garden.** Least bad of the places looked at; neither meets every distance. PROVISIONAL.

**A separate reviewer overturned the first version,** which put the garden's unit inside the garden. They accepted the rooms' unit provisionally and called the place over the sink next best, "not good". A second reviewer checked the 90 mm move, the pipes and the cold limits.

mm: x from the front of the body, y from the sun side, z above the floor. Read from the box list of `gate2/interior-short` 0f121d72, not from CAD. Unit 729 x 200 x 292, 0.49 kg of R-454B each.

| | Garden's unit | Rooms' unit |
| --- | --- | --- |
| Box | x 4,476 to 4,676, y 1,387 to 2,116, z 1,998 to 2,290 | x 4,476 to 4,676, y 30 to 759, z 1,998 to 2,290 |
| Blows | -x, level | -x, level, above the shelves |
| Pipes | Short, to the rear outdoor unit | To the front outdoor unit, at least 8.2 m by the reviewer's count, no route yet; 7.5 come filled |

## Why not in the closed garden

SAF-25 asks for 25% or less of the burnable limit in the closed garden **with every fan off**. All the gas of one unit, evenly mixed in 4.2 m3, gives **39%**, and 74 to 147% under the trays if it is not mixed. A fan cannot cure a rule that counts without fans.

A doorway fan started by the alarm would also blow the gas toward people: its stream alone carries 18% at 150 L/s in a one-minute leak, 37% in half a minute. A fan straight outdoors would be better, but still fails SAF-25. **So the doorway fan stays off at a refrigerant alarm, and ICD-08 stays as it is.** SAF-25 itself is still not met: 46% on the room floor in a one-minute leak.

## What misses

1. **Garden's unit blows over the hob.** The hob has power only while that unit is off, and the unit starts again only when the hob has cooled. The hood's capture has to be tested.
2. It hangs 73 mm over the glass door's hole, the rooms' unit 59 mm, both above it. The manual says not near a doorway.
3. **The garden is closed up to the ceiling, rear end too (decided 2026-12-25).** That end stands about 0.82 m in front of the rooms' unit and turns its air toward the hob. To be checked when layout has the exact place.
4. Dosing machine 0.74 m below the rooms' unit, shelf lamps nearer; 1 m asked. Machine closed to the room and cut from outside.
5. Side clearance 30 mm each instead of 120: the maker's yes.
6. Pipes over 7.5 m need gas added, which also raises the 39%. The reviewer would stack both outdoor units at the rear door side; the project keeps one at each end for now. The pipe of the rooms' unit passes near the battery's gas pipes: no joint and no wiring connection there.
7. Mixing fans: layout reserves x 2,100 to 2,900, y 1,135 to 1,335 under the ceiling. Whether they stir gas at the units fast enough is not shown.
8. Seats wait for the gas test.

**Way out in a leak:** both units hang at the rear, so by the front door.

## Needed from the layout

Shelf tops at x 3,656 to 4,653 closed at 1,850. Pipe tails that reach through the wall, because no detachable joint may sit indoors. A drip tray under each unit.

## Places looked at and left

| Place | Why not |
| --- | --- |
| Inside the closed garden | 39% of the burnable limit; pipe hole hits the window |
| Over the entrance cupboard, blowing +x (version 4) | Garden's end wall 150 to 200 mm in front of it; main switch below; beside the front door |
| Over the bath door, blowing down the aisle | Warms the bed best, but over the seats and the way from the bath, beside the front door |
| Sun wall over the shelves, blowing +y | Across the way to the glass door and at the hob |
| Over the garden's glass front | Air hits the window 0.6 m away; pipes cross the garden |
| Over the stairs | The way out of the bed |
| One unit for all | A single fault means leave. Saves about 36 kg |

## The bed with both units at the far end

**Limits on hookup: -10 °C outdoors with both units, -3 °C with one, and only with the bed's door open and the bed fan running.** Real outdoor temperature, not the forecast; count 5 K for a forecast. PROVISIONAL, CALCULATED (`sim/moisture/bed_three_zones.py`), nothing measured. They replace -10 and 0.

A separate reviewer found the first run wrong in four places (fresh air blown at the bed, loss of the old longer body, too little frost, too strong an exchange). Corrected here; these are the reviewer's limits, with a margin on this careful case:

| Lowest °C outdoors, two units / one | Bed 18 °C | Bed 16 °C |
| --- | --- | --- |
| Door open, bed fan on | -12 / -5 | -18.5 / -6.5 |
| Door shut, 20 L/s through a passage of its own | -8 / -5 | -14 / -6.5 |

- **Door shut, no fan: nobody sleeps there, at any temperature.** The door's leaks pass 0.2 to 0.3 L/s for two people. The air passes 2,500 ppm of carbon dioxide after half an hour, 5,000 after an hour and a half, and over 10,000 by morning.
- **DEC-056 shuts the fan's slot together with the door.** So today there is no way to sleep with the door shut. A passage of its own needs a supply and a return opening, both shutting on smoke. Built and tried, it could have -5 °C with both units and -3 with one.
- **So every night needs the door open, and nobody sleeps in the raised bed until the self-closing door is fitted and tried.**
- The thermometer sits at the bed. The rear part then gets up to 27 °C, so nobody can sleep there.
- **The limits need the mixing fans.** Neither unit blows down the aisle: the garden's unit faces the power bay 1.11 m ahead, the rooms' unit the end of the garden. Smoke test before the first cold night.

On battery the rule in force, +10 °C, stays.

## Weight and power for the plan

| | kg | How sure |
| --- | --- | --- |
| Two units, indoor 10.8 and outdoor 24.8 each | **71.2** | SOURCED, maker's sheet |
| Mounts of the units and pipes | 10 | ASSUMED |
| Refrigerant pipes, condensate pump | 6 | ASSUMED |
| Sensors, fans, relays, small battery | 5 to 8 | ASSUMED; three or four room fans are most of it |
| **Sum** | **92 to 95** | 71 certain, 21 to 24 assumed |

**Power day and night, about 16 W, 0.38 kWh a day:** units waiting 10 W (ASSUMED), sensors and fans 6 W. Before any heating or cooling; the garden's stirring fans are counted elsewhere.
