# Where the disagreements between designs stand

2026-12-28, main c2ab1f71 (decisions up to DEC-078). Only what is in main counts; work on other branches is left out. It covers N-01 to N-55 of [disagreements-2.md](disagreements-2.md) and the older M-points of [status.md](status.md).

**Result: of 55 N-points, 26 are closed on paper, 14 are decided and wait for a drawing, a part or a trial, 15 are open. Of the 61 older points 12 are open.** Who answers what: [owed.md](owed.md). "Closed" means that the texts agree. Everything is on paper: nothing is built, and no alarm has been tried on hardware.

**Most dangerous first among the open ones:** N-09 (battery's gas path, nobody sleeps aboard), N-07 (frame and hangers), N-12 (roof panels), N-48 (battery on a cold night), N-32 and N-46 (heat), N-55 (water on the road), N-40 (fire on the road).

| No. | Point | What settles it, or what is missing | Next step by |
| --- | --- | --- | --- |
| | **Open (15)** | | |
| N-05 | Noise at the pillow | 30.4 to 33.1 dBA on damp nights, 36 to 37 in the careful case, against 30 (SYS-010). The garden pump is out of that sum | Climate, garden |
| N-06 | Bolts without glue | SAF-37 is unmet: strength and life with all glue gone, and a mark that shows movement | Shell |
| N-07 | Frame and shell lean on each other | One joint run, frame alone first. The hangers wait for a redesign (life 1.02 of the limit at the rail bolts, 1.37 with the code's extra) | Trailer, shell |
| N-08 | House on its frame in a storm | Holds about 15 m/s empty with six straps at the worst; SAF-17 asks 45 for the empty house. The storm set is still to be shown | Shell, trailer |
| N-09 | The battery's gas path | No outlet is shown to leave a clear way out. **Nobody sleeps aboard until it is.** The drinking tank stands above the battery | Battery, plumbing |
| N-12 | Roof panels in the wind | Strips and wires on paper (DEC-044): 1.39 at the upper wind factor, 0.70 with one inner glue line open as well; 2.0 is asked. Pull tests come first | Shell |
| N-29 | Leaving point for people awake on battery | Asleep on a cold night: up and leave at once (SYS-006, card 4). SAF-22 also keeps marks of 20 and 50% for people awake, set for an older battery | Numbers |
| N-32 | When people leave the heat | Card 3: a room at 28 °C without cooling, everybody leaves at once. SAF-21 and the program: 30 minutes after the first alarm. **Card 3 counts until settled** | Numbers, controls |
| N-37 | Cool sleeping place | SAF-21 asks 24 hours without the climate units and is unmet; until then everybody leaves at the alarm | Climate |
| N-40 | Fire on the road | Nothing in the cab tells the driver of a fire in the house, so a look at every stop. By wire or by radio is still to be chosen | Controls, network |
| N-46 | Children, helpless people and pets on hot days | SAF-21's limit and card 3 say 25 °C forecast; the program and SAF-21's comment 30. **25 counts until settled** | Controls, numbers |
| N-48 | How full the battery must be | SYS-006, card 4 and ICD-13: 90% on shore power, wakes at 80; 95 and 40% on battery. The program asks the 90 only under a forecast of 0 °C and wakes at 40 above it; the drawn green lamps prove only 80 | Controls, electrical |
| N-50 | Frost lock against the pack's own heater | Charging comes back at 6 °C, so the pads must hold 8 to 10. The bare battery's cold run is still missing | Electrical, battery |
| N-51 | Heat of the battery | No cell over 45 °C (SAF-02). No sum with the bare battery in Phoenix; until then no stay over a forecast high of 35 °C | Battery |
| N-55 | How empty is empty on the road | The sway study asks for at most 4 L in the drinking tank, 3 in the front and 2 in the rear dirty tank. SAF-05 and SAF-48 allow 8, 5 and 3, the program's READY 8 and 3, the owner's routine 2 already 4, 3 and 2. **Until settled, the smaller numbers count** | Numbers, controls, plumbing |
| | **Decided, still to be built, chosen or tried (14)** | | |
| N-01 | Bed door or curtain | Tight door, open while somebody sleeps, shuts on smoke (DEC-056). **Nobody sleeps in the raised bed before it is fitted and tried.** Next: door, flap and sounder built, cracks measured | Climate, layout |
| N-02 | Air at the pillow | All fresh air into the rooms, 20 L/s from there to the bed. Next: a trial with one fan stopped, and one of the way from outlet to intake | Climate |
| N-04 | Light at the pillow | Two clocks and a hand switch at the bed are drawn. Next: a stuck clock tried | Electrical |
| N-13 | Roof anchor | Platform with a rail; the anchor is a leash, tested to 22 kN (SAF-26). Next: roof and plate calculated for 22 kN, a platform in the plan | Shell |
| N-17 | Fan on a refrigerant leak | Every fan that moves room air stops, the gas fans run on. Next: a technician says whether the units' own fans may run | Climate |
| N-21 | Which machines exist | `reports/gate-2/machines.md`; the program knows them. Next: real products | Climate |
| N-27 | How long without heat | At once, all gone within 2 hours. Night on battery waits for the night switch (DEC-069) and the trays' cold test (DEC-071) | Electrical |
| N-33 | Screens at the ways out | Over 10 m/s they stay up, and the house counts as without shade. Next: tried on the garden's window | Controls |
| N-38 | Damp and charging heat | Lamps rest while the rooms are damp. Charging stops by wire at 42 °C, by program at 45. Next: the two switches chosen | Electrical |
| N-42 | Battery gas and refrigerant | Two signals, two answers, by wire and by program. Next: sensors chosen, placed and tried; SAF-14 written anew | Electrical |
| N-43 | Shore power lost at night | Two sirens with their own batteries, watches at both halves. Next: built and tried | Electrical |
| N-47 | Arming of the cold night alarm | By the evening test, the cold thermostats or the night switch. Next: built and tried | Electrical |
| N-52 | One half switches itself off | Alarm at the bed, everybody out, a lock against starting it again (DEC-063). Next: the proof that the maker's contactor is open; a clamp for the voltage peak | Electrical |
| N-53 | The battery tells no fault by wire | Own sensors, heat and water contacts are drawn. Next: chosen, placed and tried | Electrical |
| | **Closed on paper (26)** | | |
| N-03 | Mushroom box without its fan | No mushroom box in the first build | |
| N-10 | Rating of the front legs | 52 kN each in build plan, order sheet and inspection. A real part is M-56 | |
| N-11 | Number of roof panels | Six, everywhere (DEC-040) | |
| N-14 | Water on the road | The house drives empty, 25 L in the garden (DEC-040, SAF-05). How empty is empty goes on as N-55 | |
| N-15 | Moving water in the tanks | Four lengthwise walls drawn in each dirty tank, 3.3% swing at most, one at the drinking tank's step; drinking tank empty; card 10 tells a driver what to do. What is left is N-55 | |
| N-16 | Load on the hitch | 18.8% to 1,225 kg on the scale, in shared numbers, SAF-05, SAF-50 and program | |
| N-18 | "Open the garden doors, start the fan" | The program says it only while every gas sensor is healthy and quiet | |
| N-19 | Fans in smoke | Every fan, the hood and both climate units stop, by wire and by program | |
| N-20 | Heating after smoke | Only a person at the house starts it again, in an empty house too | |
| N-22 | Mushroom fan and heater | Neither is aboard (DEC-058) | |
| N-23 | Heat in Emergency | 17 / 27 °C, off after smoke, gas or carbon monoxide; text and program agree | |
| N-24 | Strict saver cools above | 27 °C in screen and program | |
| N-25 | Bed alarm for stale air | 2,000 ppm in SAF-14, program and wires | |
| N-26 | Slow carbon monoxide | 10 ppm for an hour, 9 over 8 hours or 35 within 60 seconds, in SAF-23 and program. The part that reads it is M-29 | |
| N-28 | Diesel left when leaving | No diesel aboard (DEC-058) | |
| N-30 | Heater starts at | No diesel heater (DEC-058) | |
| N-31 | Heater does not light | No diesel heater (DEC-058) | |
| N-34 | Windows near the exhaust | No exhaust (DEC-058) | |
| N-35 | Garden vent shuts at 3 or 2 °C | 3 °C comes before 2, so both hold | |
| N-36 | Smoke outdoors | A button with a relay of its own stops every fan; the panel says what to do | |
| N-39 | Garden unit helps the rooms | Signal and relay are drawn and programmed | |
| N-41 | Dirty tank's stop | 90% in SAF-46 and program. SAF-46's standing still says 95 (see the shared numbers' line in [owed.md](owed.md)) | |
| N-44 | Bed window for stale air | Open until under 1,500 ppm: card 9, sequences | |
| N-45 | Who leaves first in heat | Children, older, ill and pregnant people and pets: card 3, sequences | |
| N-49 | 16 or 15 °C at the bed | Card 4, wires, program and ICD-13 all say 15 °C for 20 minutes or 13 °C at once | |
| N-54 | Energy and weight of the battery | 23.6 kWh and 533 kg in shared numbers and weight. Electrical's `system.yaml` still holds the older packs, in [owed.md](owed.md) | |

## Hood and cold evenings

The hob runs only while the hood moves air and, by SAF-23, a window is open. If people keep it shut below -10 °C, they cannot cook on about 30 evenings a year in Minneapolis, 5 in Denver and almost none elsewhere.

**Days a year on which nobody could cook** (three years of weather, evening from 18:00 to 20:00, days a year colder than):

| | 0 °C | -10 °C | -15 °C | -20 °C | -25 °C |
| --- | --- | --- | --- | --- | --- |
| Minneapolis | 103 | 30 | 12 | 3 | 1 |
| Denver | 88 | 5 | 1 | 0.3 | 0 |
| Atlanta | 10 | 0 | 0 | 0 | 0 |
| Seattle | 8 | 0.3 | 0 | 0 | 0 |
| Phoenix | 0 | 0 | 0 | 0 | 0 |

CALCULATED from `data/weather/` by `sim/interfaces/cooking_days.py`. Days of wildfire smoke outside come on top and are left out of the count.

## The older list

61 points: 12 open, 30 answered, 15 decided, 4 closed (no diesel heater, no mushroom box).

| No. | Point | What is missing | Next step by |
| --- | --- | --- | --- |
| M-13 | Load list | 30 of 59 loads still have a gap; 8 without watts ([loads.yaml](loads.yaml)) | Electrical |
| M-43 | Loose panels in a storm | The place under the raised nose misses SAF-08 and SAF-17 (DEC-048) | Layout, shell |
| M-48 | Green lamp for hot water | SAF-12: 60 minutes at 60 °C. The program counts fivefold germ cuts, about 10 minutes at 60 | Controls, plumbing |
| M-49 | How often to test and flush | SAF-12 asks a flush by itself after 3 days; hand taps cannot | Plumbing, controls |
| M-51 | Snow on the roof | How deep 1.9 kPa is, and what people do before that | Shell, guides |
| M-52 | Draining by hand | All water takes about 38 minutes, the drinking water 11.9 to 14.5; SAF-22 asks 10 | Plumbing, numbers |
| M-53 | Ladders at the ways out | 71 s with one window jammed, 60 allowed (SAF-40). Extinguisher and blanket are drawn | Layout |
| M-55 | Acid rinse | Bag of 22.5 L is drawn. Its 25 L catch has no place, 15 minutes are untried. **Until then acid aboard is forbidden** | Garden, plumbing |
| M-56 | Hitch parts | Latch, chains, breakaway switch and legs: sizes on order sheet 2, real parts still to be chosen | Trailer |
| M-58 | Battery between the rails | The same open question as N-09 | Battery |
| M-60 | Garden on a sunny drive | Goal 25 °C, 30 for a driving day, 35 for 3 hours. Nothing cools or airs it on the road | Climate, garden |
| M-61 | Garden's glass front on the road | 3.5 kN on a floor bolt. A pull test of the plates is asked for | Shell |

**What this rests on:** main c2ab1f71, read by search and in parts. A separate Claude reader checked it on 2026-12-28: 20 findings, all worked in, the corrections still to be read again. The battery's gas pages were left out of that reading.
