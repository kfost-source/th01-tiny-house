# Where the disagreements between designs stand

2026-12-25, checked against the newest commit of every branch at 03:05 UTC, and again after the first batch of branches was merged (main 58d275c); N-27, M-61 and the smoke section at 03:41 UTC. N-43 and the new N-47 to N-49 at 03:48 UTC. **Read again at 04:45 UTC** against main 811f240, the waiting batch baa7bd8 and the newest branches for air (ad74573), electrics (a943976), batteries (df263a9, 304446c) and drivers' cards (985e7b3). It covers the 54 points N-01 to N-54 of [disagreements-2.md](disagreements-2.md) and the older M-points of [status.md](status.md).

**Sorted for closing, with one ready sentence for each owner:** [disagreements-to-close.md](disagreements-to-close.md).

**Result: 1 of the 54 is closed on paper, 19 are decided but at least one design still says the old thing, 34 are open.** Controls lead 20 of the 53 that are left. Those that wait for the project lead stand in the next section. **First to fix:** on battery gas the program keeps a fan on and lets the diesel heater burn (N-42). Nothing here is built, programmed or tested. "Closed" means only that the texts now agree; several of those texts are not merged yet.

| No. | Point | What settles it, or what is missing | Next step by |
| --- | --- | --- | --- |
| | **Closed on paper (1)** | | |
| N-35 | Garden vent shuts at 3 or 2 °C | No conflict: 3 °C comes before 2. That it shuts without power is not drawn, and stays open under SAF-22 | |
| | **Decided, not carried through (19)** | | |
| N-43 | Shore power lost at night | Electrical has drawn two sirens with their own batteries. **Taken back from "closed": they arm only with a shore heater on (N-47).** The whole alarm is in [ICD-13](ICD-13-cold-night-alarm.md) | Electrical |
| N-42 | Battery gas and refrigerant | Two separate signals, drawn by electrical. **Today the program keeps fan 1 running on battery gas and does not stop the diesel heater;** the controls' plan has no rule for it either | Controls |
| N-17 | Fan on a refrigerant leak | Doorway fan stays off. **The controls' README and signal list still start a garden fan on a leak.** The controls' plan and electrical keep the bed fan on, the newer table in ICD-07 stops it; climate has to confirm the table | Controls, electrical, climate |
| N-18 | "Open the garden doors, start the fan" | Only when no gas alarm sounds. The controls' text and screen still say it without that | Controls |
| N-25 | Bed alarm for stale air | 2,000 ppm. Setting is still 2,500 | Controls |
| N-26 | Slow carbon monoxide | 10 ppm for an hour, or 30 at once. Planned, not programmed | Controls |
| N-27 | How long without heat | 2 hours. **New, stricter, from climate's repeat review (provisional): on battery nobody sleeps there with a forecast low under 10 °C until lamps, dehumidifier and water heater are locked off by wire; on shore power -15 or -5 °C only with 90% in both halves.** Card 4 and SYS-006 are older; not programmed | Controls, climate, electrical |
| N-31 | Heater does not light | One new try after 10 minutes, then locked. Program still tries again after 6 hours **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** | Controls |
| N-41 | Waste tank stop | 90%. Setting is still 95% | Controls |
| N-46 | Pets on hot days | Nobody who cannot leave alone stays above a 30 °C forecast. The Away mode still says "for pets" | Controls |
| N-29 | Leaving point on battery | New SAF-22: first half at 20%, or the other half under 50%. Controls' plan and card 4 say 50% for the whole battery | Controls, handbook |
| N-44 | Bed window for stale air | Open until under 1,500 ppm. Climate's report still says 5 minutes | Climate |
| N-45 | Who leaves first in heat | Children, older, ill and pregnant people and pets, before the screens. Climate's list still has screens first | Climate |
| N-22 | Mushroom fan and heater | **Falls away: no diesel and no spare heater (project lead); struck when the design has it out.** What comes instead: the hood runs only while the mushroom box proves 5 Pa under the room, or is switched to "empty" (climate, by the garden, waiting) | Controls, electrical |
| N-12 | Roof panels in the wind | Strips and a wire net (DEC-044). **Not shown to hold** until pull tests | Roof mounts |
| N-13 | Roof anchor | New SAF-26: platform with a rail; the anchor is only a leash, tested to 22 kN. The build plan tests it to a load nobody has named yet, and no platform is in the plan | Requirements, shell |
| N-11 | Number of roof panels | Six (DEC-040). Shared file still five | Requirements |
| N-14 | Water on the road | No drinking water, 25 L in the garden. Shared file still 55 L; the READY lamp accepts 70 | Requirements, controls |
| N-16 | Load on the hitch | At least 18.8%, at most 1,225 kg on the scale (project lead). Shared file, SAF-05 and program have older figures | Requirements, controls |
| | **Open (34)** | | |
| N-19 | Fans in smoke | Fresh-air and bed fans and room unit are planned. Garden unit, dehumidifier, shower, mushroom, doorway and wet-pad fans have no smoke stop | Controls |
| N-20 | Heater after smoke | Program lets it start by itself after 30 minutes. SAF-22 wants two clear sensors out of three, or a person **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** | Controls |
| N-23 | Heat in Emergency | Text says 12 °C, table and setting 17; heater "off" in the table, allowed in the setting | Controls |
| N-24 | Strict saver cools above | Screen says 28 °C, setting is 27 | Controls |
| N-30 | Heater starts at | 12 °C in the program, SAF-22 wants 18 °C held **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** | Controls |
| N-36 | Smoke outdoors | No button, no list of what to shut | Controls |
| N-38 | Damp and charging heat | Lamps run on when the dryer stops. Charging: electrical stops it by wire at 40 to 42 °C, switches not chosen; the program still says 50 | Controls |
| N-39 | Garden unit helps the rooms | No output to that unit | Controls |
| N-40 | Second fan on the road | No road contact; a fire in the house is not heard in the truck | Controls |
| N-33 | Screens at the ways out | Solved on paper for the bed windows (DEC-042). Open: wind over 10 m/s keeps the garden's screen up on a hot day | Controls |
| N-21 | Which machines exist | Climate's list of machines for the controls is missing | Climate |
| N-28 | Diesel left when leaving | 8 L in all, or one unopened 10 L can. **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** | Climate |
| N-37 | Cool sleeping place | 20 of 24 hours; bed window shut for cooling, open for air | Climate |
| N-47 | The cold night alarm does not arm with the climate units | Electrical's second night switch arms it in both sleeping positions (a943976, waiting, not reviewed) | Electrical |
| N-48 | How full the battery must be, and when it wakes people | Climate: 90% in both halves at bedtime on shore power, wake at 80%. Taken into ICD-13; my 50 or 60 and 40% are withdrawn. Not yet in SYS-006 and SAF-22 | Requirements, climate |
| N-49 | 16 or 15 °C at the bed | Climate: 15 °C for 20 minutes or 13 °C at once; taken over by the project lead, provisional. Card 4 still says 16 | Guides, electrical |
| N-02 | Air at the pillow | Fresh air into the rooms first is now in ICD-03. The newest air page (ad74573, waiting) follows it: all fresh air into the rooms, bed fan 20 L/s. **Climate's sequence still blows 10 of 15 L/s straight at the bed.** What plants breathe out at night is in no sum | Project lead, climate |
| N-32 | When the 30 minutes count | SAF-21: from the alarm. Climate and controls: only above 26 °C or when warmer outside | Requirements |
| N-34 | Windows near the exhaust | The heater's place moved again, so the list of windows is out of date **Falls away: no diesel heater (project lead, 04:15 UTC); struck when the design has it out** | Layout |
| N-09 | Heater, battery, tank in one bay | **Decided by the owner: about 27 kWh of lithium, on board, flat under the floor like in an electric car** (passed on 04:39 UTC). The heater is out. Now pack, waste tank and grey tank want the same bays, and no outlet for its gas is shown to leave a clear way out | Pack, gas, plumbing, layout |
| N-01 | Bed door or curtain | Door chosen (DEC-046). It stands open for sleeping and shuts on smoke only (SAF-14 in the waiting batch). The air page agrees: shut, with the bed fan stopped, 2,700 ppm | Layout, climate |
| N-03 | Mushroom box without its fan | The heater that stopped it falls away. After a minute without suction: "mushroom box: do not open". **Open: a hatch opened for picking does not keep the 5 Pa of SAF-20;** a rule is missing. The box is optional and not ready to build (f0ceceb, waiting) | Garden, requirements |
| N-04 | Light at the pillow | Blind chosen (DEC-043). A stuck lamp clock and a hand switch are open | Garden, electrical |
| N-05 | Noise at the pillow | Exchanger with two soft silencers: 23 to 28 dBA (ad74573, CALCULATED). **28.3 are allowed for everything but the garden, so in the careful case nothing is left** for climate units, refrigerator, pump and bed fan. No figure for those | Garden, climate |
| N-10 | Rating of the front legs | Project lead and build plan: 44 kN, from a newest sum that is not reviewed. The trailer study on file has 26 kN on the worst leg, so SAF-16 asks 52. **Until that sum is reviewed, plan with 52** | Trailer |
| N-06 | Bolts without glue | Waits for the new neck joint. Life, 3 g and the mark are not worked out | Shell |
| N-08 | House on its frame in a storm | Rear bolts and glue ends too weak in the last sum | Shell |
| N-07 | Frame and shell lean on each other | Waits for the new neck joint | Trailer |
| N-50 | Frost lock against the pack's own heater | Lock frees charging at 6 °C, the heaters looked at stop at 5. Holds for the floor pack too: hold about 8 °C ([ICD-14](ICD-14-floor-battery.md), section 3) | Pack, electrical |
| N-51 | Heat of the pack in Phoenix | SAF-02: no cell over 45 °C. The old box under the floor reached 41 to 42.5 even with a loop to the rooms (its other figures are withdrawn), wall units outside 46 to 53. The floor pack has no sum yet | Pack |
| N-52 | One half switches itself off | Half the house dark, a voltage peak, no clamp chosen, and nobody is woken | Project lead, electrical, controls |
| N-53 | The battery tells no fault by wire | Wall units: only by data. **In a pack of our own the wired sensors can be built in;** they are asked for in ICD-14, section 4 | Pack, electrical |
| N-54 | Energy and weight of the battery | Shared file 30.7 kWh, 412 kg. The owner wants about 27 kWh; the floor pack has no weight yet | Pack, then requirements, weight |
| N-15 | Moving water in the tanks | Both dirty tanks now have two lengthwise walls, cells under 0.5 m. The drinking tank is still about 0.7 m wide. Sway runs with the walls are not reviewed; drivers have no instruction for a swaying house | Sway, plumbing |

## What waits for the project lead

Everything else has an owner who can settle it alone, or a rule that already holds until a test. Proposals, not decisions.

| Point | The question | Proposal |
| --- | --- | --- |
| **SAF-22** (N-28, N-29, M-52) | It asks a heater that holds 18 °C for 24 and 72 hours without people. The diesel heater is out, and nothing else does that | New promise: people leave within 2 hours, the house drains itself or is drained. It is weaker, so it is for Kurt |
| **N-52** | One battery half switches itself off at night | Wakes everybody, all go out, nobody sleeps there until the cause is known |
| **N-51** | Does the 45 °C of SAF-02 hold for a pack under the floor? | Yes. Where it is not held, no charging above 40 to 42 °C |
| **N-19** | The hood on smoke: stop or run | Stop, until a fire engineer has answered |
| **N-02, N-05, M-03** | Air page or climate's sequence | The air page: nothing blown at the bed, bed fan 20 L/s, exchanger keeps running when power is short, preheater never on battery. Then climate makes one sum of all night noise |
| **N-54** | Which figures every sum uses until the floor pack has its own | 27 kWh on the label, 412 kg as listed, marked "waits for the floor pack" |
| **N-37, M-31** | SAF-21 asks a cool bed for 24 hours without climate units; 20 are reached on paper | Keep the aim as "not met"; the rule for people is: leave at the alarm |
| **N-33, M-44** | Garden screen on a hot, windy day | It stays up, and the house counts as without shade |
| **M-39** | Words on the red switch | "Only for smoke or fire you see, or when somebody can't let go of a live part. Never for a smell, hissing or a gas alarm" |
| **N-40** | A fire in the house on the road | One radio alarm in the cab with a lamp for the link; until then a look at every stop |
| **M-43** | Where the eight loose panels wait out a storm | Layout draws one place in the house and one outdoors for SAF-17; until then nobody sleeps with the stack in the aisle |
| **M-60** | How warm the garden may get on the road | The garden's 25, 30 and 35 °C; climate sums what holds them |

**Announced by the project lead at 03:13 UTC, no commit seen yet, so no row changed:** from controls a quiet button, a relay for the hob and three smoke sensors in the rooms (N-19, N-20). A row changes only when its commit is there.

## Smoke, hood and hob: the newest proposal

The kitchen fire page (`gate3/false-alarms`, 822efbc, not merged) answers controls: any one sensor rings everywhere, cuts the hob and shuts the bed door; the hob has power only while the hood moves air. **No clash with the sheets on that.** Four points to settle, all for a fire engineer in the end:

- **Heating after smoke (N-20).** "Back after 30 quiet minutes if the heat sensor by the hob is cold" may hold for the two climate units. **Never for the diesel heater:** that needs a person, also because the sensor slept through a third of the small fires.
- **An air-flow switch in the duct does not prove an open window.** SAF-23 wants the hood only with a window open, so the hob's permission needs both signals, and the diesel heater off.
- **The hood on smoke (N-19).** It stops today, so the smoke of a false alarm stays in. Keep it stopped until the fire engineer has answered: with one open window it may feed a fire.
- **The bed door shuts while the bed fan stops.** That is right only because everybody gets up and leaves. The quiet button must not leave sleepers behind a shut door without a fan.

**Days a year on which nobody could cook** (three years of weather, evening from 18:00 to 20:00, days a year colder than):

| | 0 °C | -10 °C | -15 °C | -20 °C | -25 °C |
| --- | --- | --- | --- | --- | --- |
| Minneapolis | 103 | 30 | 12 | 3 | 1 |
| Denver | 88 | 5 | 1 | 0.3 | 0 |
| Atlanta | 10 | 0 | 0 | 0 | 0 |
| Seattle | 8 | 0.3 | 0 | 0 | 0 |
| Phoenix | 0 | 0 | 0 | 0 | 0 |

CALCULATED from `data/weather/` by `sim/interfaces/cooking_days.py`. **The diesel heater itself blocks almost no day:** the climate units are rated to -25 °C, and by the newest rules the heater does not start by itself with people inside. It blocks cooking when a unit has failed, and in the strict power saver, which warms with diesel: then up to every frost day. **The window decides:** if people keep it shut below -10 °C, that is about 30 evenings a year in Minneapolis, 5 in Denver and almost none elsewhere. Days of wildfire smoke outside come on top and are not counted.

## The older list

61 points: 31 open, 20 answered, 10 decided. New since the garden's work is in main: the points on water hardness, warm nutrient water and days away from home are answered (DEC-032). Of the 31 open ones:

- **Seven are the same as an N-point,** and one decision closes both: M-29 (N-26), M-31 (N-37), M-35 (N-32), M-44 (N-33), M-47 (N-16), M-59 (N-01), and M-38 in part (N-28, the place of the cans is extra).
- **Seven have an answer on a branch that is not merged.** They can be looked at when it is: M-32 (heater's valve: end switch and own small vessel, electrical and plumbing), M-52 (draining by hand: 6 to 12 minutes for the drinking side, plumbing, wants a new wording of SAF-22), M-55 (eye rinse into its own 25 L container; the water supply for 15 minutes is still to be shown), M-53 (ladder type proposed, but it would block the new escape window; extinguishers and blanket are placed in words), M-17 (coil water: a timer drains it), M-48 (green lamp: 60 minutes at 60 °C, planned by controls), M-26 (the relay also drops the lesser 120 V loads, never the room unit).
- **One has lost its ground:** M-58, the battery box between the rails, is given up. It stays open until a battery place is chosen.
- **Sixteen have no answer yet:**
  - Safety: M-27 (water), M-30 (climate, layout), M-39 (electrical, layout), M-43 and M-57 (electrical; both fall away if no loose panel is ever connected), M-51 (layout), M-56 (trailer), **M-61, new: nobody owns what holds the garden's glass front** (the interior thread has now proposed a frame of its own, 45 kg, 68c621d, not merged. **Still open:** its floor bolts take 2.5 to 2.7 kN in the newest version (cae3096); that the inserts hold 3.0 is assumed, so shell must test them or draw a plate under the floor, and the floor plan must make room).
  - Others: M-03 (climate), M-09, M-12, M-21 (water), M-13 (water, climate, electrical; the garden's part is answered), M-46 (controls, layout), M-49 (controls, water), M-60 (garden, climate, electrical).

**What this rests on:** the branches as they stood, read by search and in parts, not every page of each. Several threads were working at that moment. The heater's place comes from the project lead's notes. The hitch figures are in the owner's handbook (`handbook/routines/2-before-driving-off.md`). A separate reviewer checked the page: 12 findings, worked in, the corrections not checked again. The reviewer could not verify N-03 to N-06, N-21 and N-34, and saw only one side of eleven others.
