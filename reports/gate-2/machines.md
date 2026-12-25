# Climate and water machines, for the controls (N-21)

What each machine does, who switches it, and what it does when something goes wrong. **Proposal, provisional; nothing is wired or tested.** Watts are SOURCED where a product is chosen, otherwise ASSUMED. Half A and B are the two battery halves. "Out" means left out of the plan on 2026-12-25.

## What the words mean

- **Wired:** works without the server and without any program.
- **Smoke, battery gas or an unknown gas:** everything in this list off, dampers and flaps shut, locked until a person resets it. People go out.
- **Smoke, battery gas:** the climate units outdoors stop as well, so that no fan pulls battery gas along the wall to a door.
- **Carbon monoxide: everybody out, and all fans off.** Changed: with the diesel heater gone nothing burns indoors, so it comes from an engine outside or from a battery fire, and fresh-air fans would pull in more. **Needs a yes from requirements and fire;** the older rule is all fans full.
- **Refrigerant:** as in the column. Prepared, but **not switched on until the maker or a technician has confirmed it.**

## Air and heat

| Machine | Half, supply | Watts | Switched by | Refrigerant leak | Power lost | Must never happen |
| --- | --- | --- | --- | --- | --- | --- |
| Rooms' climate unit | A, 120 V; change-over to B, by itself or from the bed, once a night | up to 1,100, start 1,700 | thermostat, wired stop | compressor off, **its own fan on** | off, alarm wakes sleepers | both halves joined; change-over after its own breaker tripped |
| Garden climate unit | B, 120 V | up to 1,100, start 1,500 | garden controller, wired stop | compressor off; fan off if it leaks itself | off, alarm | its fan running with a leak in the garden |
| Dehumidifier | B, 120 V | 580 | humidity, never at night on battery | off | off; must start by itself again, still to be tested | start together with a compressor |
| Air exchanger F1, 15 L/s into the rooms | A, 120 V | 16, perhaps 20 | always on, also when power is short | on | off, F2 starts | only one of its two fans running |
| Its preheater | A, 120 V, **locked off on battery** | up to 1,000 | duct sensor under -7 °C | off | off | heat without moving air |
| Spare fresh-air fan F2, 10 L/s | B, 24 V | 15 | wired relay: no air from F1 for 60 s; also at 1,400 ppm of CO2 | on | off; hand vent, alarm | start after a stop for smoke or gas |
| Way-out damper for F2 | B, 24 V | no data | open only while F2 runs **and** the exchanger is off | as F2 | shuts | open beside the running exchanger |
| Bed fan, 20 L/s of room air | B: the other half than the exchanger | 5 | always on while people sleep, **bed door open** | off | off; alarm wakes, bed window open | silent stop while people sleep |
| Doorway fan | B, 24 V | 30 | only when one climate unit is dead | off | off | running with a refrigerant leak |
| Garden air fans | B, 24 V | 10 | garden controller | off | off | |
| Mushroom box fan | not set | no data | always on while the box is in use | off | off, flap shuts, do not open the box | room air pressure below the box |
| Shower fan | B, 24 V | 20 | light and humidity | off | off | with a shut house: needs an opening too |
| Hood, 75 L/s, 47 with the lid on | B, 120 V | 100 | hand; only after the flap reports open and the mushroom box proves its suction | off | off | hob on without moving air |
| Hood air flap | B, 24 V, spring shuts it | 10 while open | the hood's switch | shut | shuts by itself | open at night |
| Garden outdoor damper | B, 24 V, spring shuts it | 5 while open | garden controller, shut under 2 °C outdoors | shut | shuts by itself | open in frost |
| Frost heaters: tanks, pipes | A and B, 48 V | 190 in all | own thermostats, never shed | on; not allowed to be a way to light gas | off; drain the water | shed before the climate units |
| Battery heaters, batteries outdoors | each half its own | 224 each | the battery's own electronics | as the battery's maker says | off | counted as part of the 190 W: they are not |
| Diesel heater, electric room heaters | | | | | | Out. When both climate units are dead, people leave |

## Differences to the newer air plan (`quiet-air.md`), line by line

| Point | Climate says |
| --- | --- |
| All fresh air into the rooms, bed fan 20 L/s | **Yes** |
| 1,400 ppm of CO2: exchanger and F2 both on, way-out damper shut | **Yes** |
| Carbon monoxide: all fans full | **No, see above** |
| Refrigerant: bed fan off, fresh air on | **Yes,** until a technician has looked at it |
| Smoke, battery gas: every fan off, dampers shut, reset by a person | **Yes** |
| Power short in deep cold: exchanger stays on | **Yes:** 16 W against about 100 W for warming F2's cold air |
| Exchanger frozen, only F2 left | **Get up and leave,** or open the vent |

## Water

| Machine | Half, supply | Watts | Switched by | Refrigerant leak | Power lost | Must never happen |
| --- | --- | --- | --- | --- | --- | --- |
| Main valve XV-101 | A, 24 V | 10 | leak sensor, wired | stays | shuts by itself; 4 L by hand from the tank | open with a leak alarm |
| Drinking pump P-101 | B, 24 V | 57 | pressure | off | off | dry running |
| Lamps UV-101 | with the pump, B | 28 | flow | off | off, valve behind it shuts | water past a dead lamp |
| Water heater E-101 | A, 120 V | 750 | thermostat; not at night on battery | off | off | heating while empty |
| Top-up valves XV-103, 104 | B, 24 V | 10 each while open | level | shut | shut | open longer than the filling time |
| Flush pump P-402 | B, 24 V | 157 | hand | off | off | |
| Garden feed pump P-501 and lamp UV-501 | B, 24 V | 30 and 28 | level | off, switch outside the garden | off | running dry; a siphon back to drinking water |
| Shower loop P-201, E-201, UV-201 | | 70, 1,700, 28 | **locked off,** not used at first | off | off | use before its water test |

## Sensors that must work by wire

| Sensor | Where | What it does |
| --- | --- | --- |
| Refrigerant, two | garden near the floor under the trays; rooms under the unit | the refrigerant column above, siren, both compressors off |
| Air flow, one in each stream | F1 supply, F1 return, F2, hood | starts F2, stops F1 as a whole, stops the hob |
| CO2 | at the pillow | wakes people |
| Temperature | at the pillow; tanks; pipes | 15 °C for 20 minutes or 13 at once; 4 °C |
| Water leak | under every tank and the bath | shuts XV-101 |

**Priority, highest first:** hand stop, smoke, battery gas, carbon monoxide, refrigerant, missing air, cold, everything else. A lower one can never undo a higher one.

**Open, and who:** watts of the mushroom fan (garden); halves and fuses (electrical); whether the frost heaters can light gas (product data); real sound of all night machines (climate, N-05).
