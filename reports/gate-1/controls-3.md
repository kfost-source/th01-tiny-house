# Control system: what the next step needs

> **Done on 2026-12-25,** see [controls.md, version 3](controls.md#version-3), with what is left. Items 7, 10 and 11 below carry older figures. Kept as a record.

Handover for the work in the cloud, 2026-12-24. Version 2 is described in [controls.md](controls.md#version-2). Everything here is on paper or half built; nothing is approved for people. All figures are provisional and belong in `software/control/settings.yaml`, so that tests are not tied to them.

## Where to start

- Branch `gate3/controls-3` holds a first draft, one commit on top of 0281c6a, **tried for a few minutes of simulated time and otherwise untested**: `software/control/under_house.py` (siren board for heat under the house), battery heat steps, the air contact at the bed, wind steps, nine new demands for the fault run. Its wind values and its wet and dry sets are out of date. Join main first: version 2 has nine corrections the draft does not have.
- Three test files of the controls must pass: `tests/test_controls.py`, `tests/test_controls_second_reader.py`, `tests/test_controls_third_reading.py`. The last two belong to the second reader: object, do not change them.
- Another thread is changing `departure` in the program, `truth_ready` in the simulated house and `trip` in the fault run. Leave these alone until it is done.

## People's safety, in this order

| # | What | Rule | From |
| --- | --- | --- | --- |
| 1 | Maintenance | Water in a battery case, a hot cell or a lost half shows on the panel and buzzes (built in version 2). Check that Maintenance silences no other alarm that protects people. Found so far: it also switches off the check that the drinking tank loses water | second reader |
| 2 | Eight smaller faults | Compare the reader's report on pull request 98 with the third reading; what is not closed there comes next | second reader |
| 3 | Fire under the house | One closed loop of switches for each battery half, one air sensor at each wheel (60 °C, ASSUMED), one sensor in each hub (110 °C, or 30 over the others). Own battery, no controller, no server, a fifth alarm sound. The light at the bed shows the side away from the burning wheel; side unknown: no light, and it says so | road, electrical |
| 4 | The bed's smoke door | The same siren drives a 12 V relay by the door over its own pair of wires, so a broken or shorted wire shuts the door too. No software. The panel only reads the door and reports one that does not shut (bed door decision, PR 99). The draft still shuts it from the board | electrical |
| 5 | Battery heat | Hottest cell, never the average: 42 °C alarm, 45 leave today, 53 everybody out. A battery that does not tell its hottest cell counts as unknown, not as fine. The wired charging stop on the case stays at 42; 45 counts at the hottest cell by the maker's own contact | battery, electrical |
| 6 | Air at the bed | No air for 2 minutes wakes the sleepers, 10 at the very latest, by the bed fan's own airflow contact and battery | climate |
| 6b | Raised bed behind its smoke door | With the door shut the bed gets no fresh air: 2,500 ppm of carbon dioxide in half an hour. So a carbon dioxide alarm at the bed, and "door shut without an alarm while somebody sleeps" is a fault that wakes them | climate |
| 6c | Smoke in the garden | The garden is now closed up to the ceiling, so it needs a smoke alarm of its own, linked to the others | project lead |
| 7 | Wind while parked | One set for every ground: sleep only up to a forecast gust of 8 m/s; alarm at a measured 12, "leave now"; everybody out before 15; without straps 8. Not told counts as without straps. Shell is counting again | shell, anchors |
| 8 | Frame live against the soil | The board opens shore power by itself. The panel says: stay inside, do not pull the plug, call the site's operator | electrical |
| 9 | Hob and garden climate unit | The unit blows over the hob. The hob gets power only while that unit is off, and the unit starts again only once the hob has cooled | climate |
| 10 | Cold limits for sleeping on shore power | -10 °C with both climate units, -3 °C with one, measured at the bed, with the bed fan running and the bed's door open | climate |
| 11 | Dosing machine | The 33 L check moves from the dirty tank to the 50 L can. A float at 15 L stops the feed pump, a float at 46 L cuts the machine's 24 V, and the can's valve switch keeps the machine dead while the valve is open | garden, dosing can decision, PR 99 |
| 12 | Parts whose failure shows only in the monthly test | List each with how long it may stay hidden and what happens if it is dead on the day it is needed. The two worst get a daily self-check. First guess: a gas detector dead inside, and the air alarm at the bed | project lead |

## Found by the fault run

Stopped at about 17,500 of 60,784 cases, because it tested 0281c6a, before the nine corrections. SIMULATED, not a result.

- **Four cold cases counted as silent are not silent.** The house was empty and the separate cold alarm had sent its message 2.5 to 38 hours before the rooms fell under 5 °C. The run listens only for a siren or buzzer at the end. Count the message too.
- **Real:** with the panel unplugged on the hottest day in Phoenix, saving power stops the cooling for 35 minutes. An alarm sounds, but nobody is told to leave.
- **Real:** when the drinking tank leaks while shore water fills it and the water controller is dead, 20 L are lost and nobody is told.
- **Real:** the air alarm at the bed is a single part. When it is dead, carbon dioxide passes 2,250 ppm and nothing sounds there.

Then a shorter fault run on the final version, on GitHub or in the cloud, and the 56 failed cases of version 1 with it.

## Later, not safety

- Travel and garden controllers may sleep off the grid. The panel must tell asleep from dead, and the road contact wakes the travel one. Panel, water, climate and power never sleep. Relay coils may be held with less current (pull request 95).
- Taps shut from 22 to 6 h, off by default, only on battery (pull request 95). Left out so far: it needs a new order for opening the valves and new faults to test.
- Off the grid the house should feel nearly the same with about 27 kWh.
- Garden pumps while driving: short pulses, also at stops.
- A panel broken for good after an alarm: no press brings the heat back, and nobody is told why.
