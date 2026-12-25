# Climate and water machines, for the controls (N-21)

What each machine does, who switches it, and what it does when something goes wrong. **Proposal, provisional; nothing is wired or tested.** Watts are SOURCED where a product is chosen, otherwise ASSUMED. Half A and B are the two battery halves. "Out" means left out of the plan on 2026-12-25.

## What the words mean

- **Wired:** works without the server and without any program.
- **Smoke, battery gas or an unknown gas:** everything in this list off, dampers and flaps shut, locked until a person resets it. People go out.
- **Smoke, battery gas:** the climate units outdoors stop as well, so that no fan pulls battery gas along the wall to a door.
- **Carbon monoxide: everybody out, and all fans off.** Changed: with the diesel heater gone nothing burns indoors, so it comes from an engine outside or from a battery fire, and fresh-air fans would pull in more. Fire agrees on three conditions: the alarm sits at the pillow and works without the home server; carbon monoxide alone leaves the bed door open; only a person resets the fans. The climate units stop too: nobody stays, and still air keeps the gas from the bed.
- **Refrigerant:** as in the column. Prepared, but **kept switched off until the maker or a technician has confirmed it.**

## Air and heat

| Machine | Half, supply | Watts | Switched by | Refrigerant leak | Power lost | Forbidden in every case |
| --- | --- | --- | --- | --- | --- | --- |
| Rooms' climate unit | A, 120 V; change-over to B, by itself or from the bed, once a night | up to 1,100, start 1,700 | thermostat, wired stop | compressor off, **its own fan on** | off, alarm wakes sleepers | both halves joined; change-over after its own breaker tripped |
| Garden climate unit, over the sink | B, 120 V | up to 1,100, start 1,500 | thermostat at the bed while it is cold, otherwise garden controller; wired stop | compressor off, **its own fan on** | off, alarm | running while the hob has power; the same for the rooms' unit |
| Dehumidifier: **dropped as a machine, climate units and fresh-air exchanger dry, garden fan 60 L/s ([garden-dryer.md](../gate-3/garden-dryer.md)).** This line is history | B, 120 V | 470 | humidity, forbidden at night on battery | off | off; must start by itself again, still to be tested | start together with a compressor |
| Air exchanger F1, 15 L/s into the rooms | A, 120 V | 16, perhaps 20 | always on, also when power is short | on | off, F2 starts | only one of its two fans running |
| Its preheater | A, 120 V, **locked off on battery** | up to 1,000 | duct sensor under -7 °C | off | off | heat without moving air |
| Spare fresh-air fan F2, 10 L/s | B, 24 V | 15 | wired relay: no air from F1 for 60 s; also at 1,400 ppm of CO2 | on | off; hand vent, alarm | start after a stop for smoke or gas |
| Way-out damper for F2 | B, 24 V | no data | open only while F2 runs **and** the exchanger is off | as F2 | shuts | open beside the running exchanger |
| Bed fan, 20 L/s of room air | B: the other half than the exchanger | 5 | always on while people sleep, **bed door open** | off | off; alarm wakes, bed window open | silent stop while people sleep |
| Doorway fan | B, 24 V | 30 | only when one climate unit is dead | off | off | running with a refrigerant leak |
| Garden air fans | B, 24 V | 10 | garden controller | off | off | |
| **New: fan between garden and rooms, 30 L/s** | B, 24 V | 3, ASSUMED | always on while plants grow **and the gas sensor is healthy and quiet** | off, **also with a dead sensor** | off; open the leaves; garden up to 33 °C | running with a refrigerant leak or smoke |
| **Gas fans, 110 L/s at each climate unit;** still missing in floor plan 5 | 24 V that stays on in every power-saving step, own battery | 3 each set | always on | **on** | on for 15 minutes at least | stopped, or hob on without them |
| Four ceiling fans, warmth to the front | B, 24 V | 4, ASSUMED | on while heating | off | off | blowing at the bed's doorway |
| Mushroom box fan | unset | no data | always on while the box is in use | off | off, flap shuts, keep the box closed | room air pressure below the box |
| Shower fan | B, 24 V | 20 | light and humidity | off | off | with a shut house: needs an opening too |
| Hood, 75 L/s, 47 with the lid on | B, 120 V | 100 | hand; only after the flap reports open and the mushroom box proves its suction | off | off | hob on without moving air |
| Hood air flap | B, 24 V, spring shuts it | 10 while open | the hood's switch | shut | shuts by itself | open at night |
| Garden outdoor damper | B, 24 V, spring shuts it | 5 while open | garden controller, shut under 2 °C outdoors | shut | shuts by itself | open in frost |
| Frost heaters: tanks, pipes | A and B, 48 V | 190 in all | own thermostats, always kept on | on; has to be ruled out as a way to light gas | off; drain the water | shed before the climate units |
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

## Bed window with a locked gap of 100 mm

**Too little for two sleepers in still, mild air.** CALCULATED, one opening, no wind (0.6 x area / 3 x root of 9.81 x height x difference / temperature); 7.5 L/s are the least, 10 wanted.

| Colder outdoors by | Slot 600 wide, 100 high | Slot 100 wide, 600 high |
| --- | --- | --- |
| 5 K | 1.6 L/s | 3.9 |
| 10 K | 2.2 | 5.5 |
| 20 K | 3.1 | 7.7 |

So a dead bed fan means nobody sleeps there. The gap is good for people who are awake. An earlier figure of 10 L/s took the slot as 500 mm high and was wrong.

## Both bed fans stopped at night: when must the alarm wake the sleepers

**After 2 minutes without air, judged by the airflow contact instead of carbon dioxide; 10 minutes at the very latest.** The reason why the fans stopped is still unknown, and it may be smoke. Carbon dioxide and cold are slower. CALCULATED, two sleepers, 7.8 m³, start at 1,380 ppm, 18 °C inside, -15 °C outside, no heat and no power; heat stored in the bed space ASSUMED:

| | Curtain | Door with 100 cm² gap | Tight door |
| --- | --- | --- | --- |
| 2,500 ppm after | 76 min | 33 min | 22 min |
| 5,000 ppm after | 6 h | 4.5 h | 84 min |
| Bed after 10 min | 17 °C | | 17 °C |
| after 30 min | 16 | | 15 |
| after 1 hour | 14.5 | | 13 |
| after 2 hours | 12.5 | | 10 |

If the air is already at 2,000 ppm, the tight door reaches 2,500 after 10 minutes. The alarm needs its own battery.

## Flap in the wall over the bed instead of the window

**As a mere hole, no: in calm, mild weather nothing drives the air.** CALCULATED, no wind:

| Colder outdoors by | One flap 300 x 300 | Two flaps, 450 cm² each, one 0.8 m above the other |
| --- | --- | --- |
| 0 K | 0 L/s | 0 |
| 5 K | 4.0 | 9.9 |
| 20 K | 8.1 | 19.8 |

**With a small fan of its own and its own battery, perhaps:** 10 L/s in any weather, about 3 W, 30 Wh a night (ASSUMED). That is a third bed fan. Until it is chosen, tested and has an airflow alarm, a dead bed fan still means nobody sleeps there. Forbidden with smoke outdoors, 3 m from every outlet.

## Garden on the road in summer

**25 °C is held for about two hours only, far short of a day.** Units off, garden shut, start at 22 °C, Phoenix heat (`sim/moisture/garden_on_road.csv`, old body). The middle row is a hand estimate between the two simulated ones.

| | 2 h | 5 h | 10 h |
| --- | --- | --- | --- |
| Bare glass | 23 to 26 °C | 28 to 32 | 36 |
| **Reflecting mats inside, 51% of the sun, blind shut** | about 24 to 25 | about 26 to 28 | about 31 to 32 |
| Screens outside, 5% of the sun; impossible on the road | 22 to 23 | 24 to 25 | 26 to 27 |

- **Rule: mats in, blind shut, garden cooled to 18 to 20 °C before leaving, at most 5 hours on a hot day,** in the morning. Then park, screens out, unit on.
- **No outdoor air through the garden:** it gets hotter, 33 to 39 °C after 5 hours. A small fan inside only moves the air and helps the leaves; it gives no cooling.
- Holding 25 °C would take the climate unit and 2.1 to 2.4 kWh in 10 hours. Units stay off on the road.

## Water

| Machine | Half, supply | Watts | Switched by | Refrigerant leak | Power lost | Forbidden in every case |
| --- | --- | --- | --- | --- | --- | --- |
| Main valve XV-101 | A, 24 V | 10 | leak sensor, wired | stays | shuts by itself; 4 L by hand from the 15 L canister | open with a leak alarm |
| Drinking pump P-101 | B, 24 V | 57 | pressure | off | off | dry running |
| Lamps UV-101 | with the pump, B | 28 | flow | off | off, valve behind it shuts | water past a dead lamp |
| Water heater E-101 | A, 120 V | 750 | thermostat; forbidden at night on battery | off | off | heating while empty |
| Top-up valves XV-103, 104 | B, 24 V | 10 each while open | level | shut | shut | open longer than the filling time |
| Flush pump P-402 | B, 24 V | 157 | hand | off | off | |
| Garden feed pump P-501 and lamp UV-501 | B, 24 V | 30 and 28 | level | off, switch outside the garden | off | running dry; a siphon back to drinking water |
| Shower loop P-201, E-201, UV-201 | | 70, 1,700, 28 | **locked off,** unused at first | off | off | use before its water test |

## Sensors that must work by wire

| Sensor | Where | What it does |
| --- | --- | --- |
| Refrigerant, three | garden near the floor under the trays; at the drip tray of each unit | the refrigerant column above, siren, both compressors off |
| Air flow, one in each stream | F1 supply, F1 return, F2, hood, **bed fan** | starts F2, stops F1 as a whole, stops the hob, **wakes sleepers after 2 minutes** |
| CO2 | at the pillow | wakes people |
| Temperature | at the pillow; tanks; pipes | 15 °C for 20 minutes or 13 at once; 4 °C |
| Water leak | under every tank and the bath | shuts XV-101 |

**Priority, highest first:** hand stop, smoke, battery gas, carbon monoxide, refrigerant, missing air, cold, everything else. A lower one is always overruled by a higher one.

**Open, and who:** watts of the mushroom fan (garden); halves and fuses (electrical); whether the frost heaters can light gas (product data); real sound of all night machines (climate, N-05).
