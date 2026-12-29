# Digital twin, second version

> **Which controls:** every result here was made with version 1 of the control program. Version 2 is in the repository since 2026-12-25 and is not joined to the twin yet, so nothing here says how it behaves ([why](../../sim/twin/controls-1/README.md)).

**Status: PROVISIONAL. Everything here is SIMULATED from ASSUMED inputs. Everything is still to be measured, and nothing here says the house is safe.** Run 25 December 2026 for the shorter gooseneck (DEC-036), six fixed roof panels, two battery halves and weather of 2023 to 2025. `sim/twin/`. This replaces the first version of the same day.

## Question and answer

**Can two people live in this house, hour by hour, and how much of the year without a hookup?**

**As drawn, it does not hold in frost, in a heat wave or on wet days. With the changes below most of that is repaired, except frost without outside power.** Off the grid it runs about half of the year on the six roof panels, if it has no garden (44 to 65% of the days, battery new). More sun or moving with the season changes that. A bigger battery buys nights, hardly days. **The water ends after about three days** (VT-12).

## The off-grid table

**Its hookup days are replaced since 2026-12-28 by [the renewed household list](../gate-2/household-power.md): 187 to 272 days a year, because the relays draw 74 W where this count held 12.** This table replaced every earlier one. The battery of DEC-055: two MG RS230, 23.6 kWh in two halves that are never joined. Six roof panels, no garden, two people at home every day (`final_table.py`). Days a year normal / saving / hookup; then **nights with enough power without a hookup under the rule in force** (low of +10 °C or warmer, battery full enough), and in brackets the nights a draft rule would allow. The draft is not in force.

**Nobody sleeps aboard with this battery until a fire engineer has judged its gas (DEC-055).** The nights say only what the power would allow.

| | New, the plan | New, with five habits | Worn, the plan | Worn, with five habits |
|---|---|---|---|---|
| Denver | 173 / 64 / 129; **97** (152) | 196 / 52 / 117; **99** (163) | 110 / 103 / 152; **64** (73) | 157 / 74 / 135; **85** (97) |
| Minneapolis | 69 / 99 / 197; **78** (99) | 94 / 82 / 189; **83** (108) | 35 / 92 / 238; **30** (36) | 53 / 95 / 218; **36** (43) |
| Seattle | 109 / 53 / 203; **76** (118) | 122 / 49 / 194; **77** (127) | 84 / 54 / 228; **57** (68) | 97 / 49 / 220; **58** (76) |
| Phoenix | 103 / 89 / 174; **90** (122) | 129 / 110 / 127; **111** (149) | 66 / 76 / 223; **57** (62) | 94 / 91 / 181; **70** (81) |
| Atlanta | 53 / 126 / 187; **69** (87) | 75 / 125 / 166; **81** (103) | 24 / 102 / 240; **18** (22) | 38 / 105 / 223; **25** (29) |

A day counts by its worst hour. *Saving* starts when a half is under 50% and ends at 65%. *Hookup* means a half would go under 20%. Worn: 10% less sun, battery at 80%, higher resistance. The five habits (PR 92): half the warm water at the sinks and showers of 10 L, dish 5 hours a day, a shower every second day while saving, the empty garden corner between 15 and 30 °C, and the air dried as well while saving as in normal living (SYS-004).

**New since the last table:**

- **Standing loads** from `electronics/standing-loads/loads.yaml` (branch `gate2/standing-loads`, da74dde7): climate units waiting, door holder and earth-leak sensors added; solar controllers and drinking pump lower; the battery's own use 0.42 kWh a day in all; bed fan on the other half. Four savings the coordinator decided for now are in: sleeping controllers, weaker relay coils, the inverters' economy setting, a smaller home server. All together they cancel out (+0.03 kWh a day). Their warmth in the rooms is not changed.
- **Battery temperature,** hour by hour, from the air and its own current: 95 kg bare in an open frame, 3.76 W/K. No charging from 42 °C until 40, nor under 0 °C; no power from 55 °C or under -20 °C. Charging stops for some time on 55 / 85 / 3 / 86 / 6 days a year; the battery gives no power at all on 3 days a year, only in Minneapolis. Hottest 38.3 / 39.9 / 35.3 / 49.6 / 41.5 °C.
- **While charging is stopped, that half's sun is counted as lost.** It is open whether it may go on feeding the house (N-53).
- **No heaters for the battery.** The frame is bare, and its pads run on outside power only.
- **Bedtime charge corrected.** The climate study's table (25 December, 05:10) already holds 2.1 kWh that stay untouched. Earlier counts added 0.8 on top, which fits 28.6 kWh; this battery needs 0.26 new and nothing worn. This gives 2 to 16 more nights. The table asks for usable kWh, half with the rooms' unit: 6 at a low of +16 °C or warmer, 6.5 at +10 to +15, 8 at +7, 9 at +5, 11 at +2, 12 at 0, 10 above +24; other half 6. The low is the one that came, not a forecast.
- The provisional stay rule of the battery, no stay with a forecast high over 35 °C, leaves 89 / 77 / 76 / 53 / 62 nights instead of 97 / 78 / 76 / 90 / 69 (new, the plan; the evening's day and the next one must both be under it).

| City | What limits it (new, the plan) |
|---|---|
| Denver | Winter: 112 of its 129 hookup days fall in November to February, and 145 nights a year freeze. |
| Minneapolis | Too little winter sun: a hookup on all days from November to February. Frost also rules out 143 nights. |
| Seattle | Dark months, not cold: a hookup on all days from November to February. Only 19 nights freeze. |
| Phoenix | Summer cooling (95 hookup days in June to September; 79 in the other eight months), then the short winter days (68). **The battery rules it out from June to September anyway:** it gets too hot there without cooling of its own. |
| Atlanta | Winter (101 hookup days in November to February), then summer cooling (61 in June to September). |

**What would change it**

| More hookup days (new, the plan) | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| Climate units that need a fifth less power for heating and cooling | -1 | -2 | -2 | -14 | -19 |
| Cold tap water of 8 °C, or a hot water tank without its extra jacket | +12 | +22 | +12 | +30 | +31 |
| Without the four small savings decided for now | +8 | +11 | +7 | +16 | +15 |
| Air under the house 8 °C warmer than the weather report instead of 3 °C | 0 | +2 | 0 | +24 | +8 |
| Charging stops at 45 °C instead of 42 °C | 0 | 0 | 0 | -7 | 0 |
| Charging already stops under 4 °C instead of 0 °C | +26 | +16 | 0 | 0 | +7 |
| The sun still feeds the house while charging is stopped | 0 | 0 | 0 | -5 | 0 |
| Battery without any heat or frost limit | -5 | -6 | 0 | -11 | -1 |

- **The choice of climate machine is still open;** the table has today's two units. A fifth less power is an example, not a product. Their waiting power is in: 0.16 kWh a day, worth about 3 to 8 hookup days. A machine that heats below -25 °C changes the cold plan, not this count.
- **The air under the house decides Phoenix,** and it is still to be measured.
- Hot water stays hot all day: 1.6 kWh a day, with the habits 1.2 and 0.95. Heating it once a day is not allowed by the germ rule yet.

**Hours a full battery lasts without any sun in January,** saving mode, until the first half is at 20%: median, and in brackets the bad tenth.

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| New, the plan | 27 (21) | 18 (9) | 36 (30) | 43 (42) | 42 (30) |
| Worn, the plan | 23 (15) | 13 (7) | 29 (25) | 35 (34) | 33 (24) |

So 72 hours without sun (SYS-003) is unmet in any city in this mode. The deeper 72-hour mode is a run of its own, below.

**Too kind:** no snow, shade or dirt beyond the 78% counted; no guests; no frost heater for the fresh air (about 78 kWh a year in Minneapolis, reviewer's count); a cold battery holds as much as a warm one by day; steps of one hour in the battery's temperature (steps of 5 minutes: 3 more hookup days in Phoenix, at most 1 elsewhere, reviewer's count). The plan counts on things that are still to be built: small refrigerator, pressure cooker, low-power valves, quieter fresh-air unit, heater jacket. In the plan the rooms are above 60% humidity on saving days for longer than SYS-004 allows in Minneapolis, Seattle and Atlanta; the five habits cure that. **Too strict:** nobody is ever away.

**Other battery sizes** (28.6 kWh, and 14.3 kWh as one store) stay in `offgrid_table.csv` as a record, with the older loads and the older bedtime sum. Do not compare them with this table line by line.

## Side runs, one thing at a time

**Older assumptions: 27 kWh, and water heated once a day at noon when saving, which is not allowed yet. Use them to compare, not for the number of days.** 27 kWh in two halves, no garden, everyone living at home. A day counts by its worst hour. *Saving* starts when a half is under 50% and ends at 65%. *Hookup* means a half would go under 20%; only the missing energy is bought.

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| **Six roof panels:** normal / saving / hookup days | 183 / 66 / 117 | 80 / 111 / 175 | 117 / 65 / 183 | 114 / 134 / 117 | 65 / 150 / 150 |
| Hookup days when older (10% less sun, battery at 80%) | 134 | 205 | 209 | 181 | 205 |
| **And eight ground panels, new boards of 2.3 kW** | 278 / 50 / 37 | 220 / 42 / 103 | 216 / 52 / 98 | 359 / 7 / 0 | 309 / 43 / 13 |
| Hookup days when older | 52 | 117 | 113 | 1 | 26 |
| **Six and four ground boards,** hookup days, water hot all day (`boards.csv`) | 60 | 127 | 140 | 3 | 36 |
| 40 kWh instead of 27, six panels: hookup days | 111 | 160 | 177 | 105 | 135 |
| One battery of 15 kWh, six panels: hookup days | 119 | 185 | 188 | 128 | 169 |
| **Nights allowed without a hookup,** six panels | 165 | 116 | 134 | 153 | 124 |
| The same with the ground boards | 201 | 192 | 212 | 356 | 285 |
| Six panels, older | 81 | 39 | 73 | 70 | 26 |
| Six panels, 40 kWh | 194 | 164 | 164 | 209 | 187 |
| Six panels, two modules of 14.3 kWh; older | 172; 96 | 125; 49 | 140; 79 | 164; 79 | 136; 34 |
| Six panels, one pack of 24.6 kWh; older | 151; 61 | 98; 29 | 119; 59 | 130; 56 | 92; 17 |
| Six panels, one battery of 15 kWh | 0 | 0 | 0 | 0 | 0 |

- **The ground boards exist on paper only** (`gate2/ground-panels-wet`) and may not be used yet. Strong wind is left out of the count. Off under 0 °C costs four boards 0 to 5 days. With water hot all day (`boards.csv`): eight boards 38, 106, 104, 0, 15; six 47, 114, 120, 1, 22; two 88, 147, 158, 20, 71; none 126, 189, 198, 158, 180.
- **Nights use a draft rule** of the climate study, its table of 25 December, 05:10. Usable kWh above empty in the half with the rooms' unit: 6 at +16 °C or warmer, 6.5 at +10 to +15, 8 at +7, 9 at +5, 11 at +2, 12 at 0, 10 above +24; 6 in the other half; 0.8 more in each, because the battery stops at 20%. None in frost, and none under +7 °C with an aged battery, which also holds a tenth less in the cold. Near 0 °C the battery is full enough on 0 to 3% of nights with six panels. Today's rule, in force, allows only 10 °C and warmer; 98, 89, 83, 116 and 100 of those nights have enough on six panels.
- **Shoots only** (0.5 kWh a day): 2 to 21 g a day on six panels, 27 to 50 g with the boards, after 15% loss; 0 to 3 more hookup days.
- **Garden:** the smallest one with leaves (1.1 kWh of lamps, 1.4 with pumps, a day) gives 1 to 21 g a day on six panels and 39 to 79 g with the ground boards, after 15% loss. The plants keep starting over.
- **How long a full battery lasts without sun in January,** saving mode, until the first half is at 20%, median: 30, 20, 45, 55 and 51 hours. So 72 hours (SYS-003) is unmet.
- **All heating is on half A here.** Split evenly between the halves, the hookup days with the ground boards fall from 37 to 20 in Denver and 103 to 90 in Minneapolis; with six panels they change by 3 at most.

**What helps, one change at a time, six panels, range over the five cities** (`offgrid_levers.csv`):

| Change | Fewer hookup days | More normal days |
|---|---|---|
| Six winter months in Phoenix (not for a Phoenix home) | 55 to 122 | 18 to 39 |
| Four winter months in Phoenix | 49 to 81 | 10 to 11 |
| Home in Phoenix, four summer months in Seattle | 64 | 64 |
| Shower every second day | 11 to 34 | 11 to 20 |
| Hot water once a day at noon, warm until about 17:30; germs not cleared | 0 to 6 | 12 to 24 |
| Rooms 18 °C in winter | 0 to 1 | 1 to 7 |
| One hot meal a day | 0 | 3 to 5 |
| The last four together | 17 to 36 | 26 to 57 |

With the ground boards the order changes from city to city; turning them by hand wins 0 to 7 normal days.

**A pack of 24.6 kWh instead of two modules of 14.3 kWh,** six panels, Denver, Minneapolis, Seattle, Phoenix, Atlanta: 3, 5, 2, 5 and 7 more hookup days a year and 21, 27, 21, 34 and 44 fewer nights. Aged: 5, 8, 3, 4 and 7 days, 35, 20, 20, 23 and 17 nights.

**What a small load costs** (`small_loads.py`). Each extra 0.1 kWh a day, all day and in both modes, new battery. Adding up holds to about 1.5 kWh a day, off by 8 at most.

| Per 0.1 kWh a day | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| 28.6 kWh: normal days | -4.8 | -3.0 | -1.9 | -2.7 | -2.5 |
| 28.6 kWh: hookup days | +1.8 | +3.2 | +1.9 | +4.8 | +4.3 |
| 28.6 kWh: nights, rule in force; draft | -0.4; -1.7 | -2.0; -2.7 | -0.9; -2.0 | -2.2; -3.4 | -2.9; -3.8 |
| 23.6 kWh: normal days | -4.8 | -2.6 | -2.0 | -2.8 | -2.1 |
| 23.6 kWh: hookup days | +1.9 | +3.3 | +2.0 | +4.7 | +4.3 |
| 23.6 kWh: nights, rule in force; draft | -1.4; -2.9 | -1.9; -2.4 | -0.9; -1.8 | -1.0; -2.0 | -1.9; -2.6 |

## Why the food study counts 335 g and this one at most 79

Fourteen panels, no extra power for the garden (`garden_gap.py`; food's own 454 g for Phoenix came out again). **They are two different gardens.** This one is a leaf shelf and a shoots shelf, 0.8 m² and 1.1 kWh of lamps, never more than 84 g a day. Food's has 5.3 m² and 10.1 kWh planned in Phoenix. Leaf shelves give about 50 g for each kWh of lamps in both.

- **Smaller cause:** food counts 3.44 kW of ground panels at 50°, this study boards of 2.3 kW.
- **Left out in food's sums:** plants that die in dark spells and start again. With the guesses of this study 335 g become about 305; with other guesses 197 to 335. By city: Denver 434 (no loss), Minneapolis 220, Seattle 164, Phoenix 453, Atlanta 257.
- **Food against comfort,** food's garden with the boards, 27 kWh, five-city mean. Without a garden 276 normal and 50 hookup days.

| Lamps stop when a half is down to | Food, g a day | Normal days | Hookup days |
|---|---|---|---|
| 50% | 307 | 129 | 62 |
| 65% | 258 | 198 | 57 |
| 70% | 235 | 219 | 55 |
| 80% | 199 | 250 | 53 |

- **The lamps must stop and start with the battery during the day. They need not dim:** fully on or off gives 304 g at 50%.
- The yields are ASSUMED, months are chosen one by one, and ground panels are not allowed. Without them such a garden needs a hookup.

## Nights with too much wind

New provisional limits of the anchor study, forecast gust: without straps 3 m/s on wet or unknown ground and 6 on dry, with six straps 11 and 13. `night_gusts.py`, typical-year airport wind, 20 to 9 h. **The files hold no gusts and no forecast.** Gusts are the hourly wind times 1.5 or 1.86, the forecast error is a guess (3.5 m/s), dry nights are worked out from humidity.

| Nights a year (factor 1.86 to 1.5) | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| Inside the limits with six straps | 214 to 274 | 191 to 255 | 228 to 281 | 309 to 337 | 238 to 289 |
| of these, a real gust of 15 or more all the same | 6 to 1 | 6 to 2 | 2 to 1 | 1 to 0 | 3 to 1 |
| Inside the limits without straps | 37 to 66 | 26 to 49 | 33 to 59 | 110 to 155 | 47 to 78 |
| of these, a real gust of 8 or more | 12 to 15 | 10 to 12 | 9 to 6 | 17 to 9 | 14 to 12 |

The nights in the off-grid table do not contain this. By hand, as if wind and cold had nothing to do with each other, 28.6 kWh, rule in force, six straps: about 57 to 74, 46 to 61, 51 to 62, 93 to 102 and 58 to 70 nights a year.

## A year with a post, everybody served

Energy from outside, kWh a year. Plugged in when a half reaches 50%, out at 65%. From ten-day windows of every month in the full twin, so about 5% uncertain, 10% in Minneapolis. The savings here still count 0.50 kWh a day for the water valves; 0.24 is right, which adds up to 100 kWh a year.

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| Full crops, nothing saved | 6,630 | 8,420 | 7,680 | 6,700 | 7,660 |
| Full crops, with the savings | 5,750 | 7,630 | 6,860 | 5,640 | 6,740 |
| Small garden (2.8 kWh), with the savings | 1,600 | 3,010 | 2,150 | 1,250 | 1,910 |
| No garden, with the savings | 1,010 | 2,160 | 1,220 | 430 | 860 |

Eight ground panels on dry days take off 250 to 4,400 kWh. Never plugged in, a small garden gets 36 to 60% of its light.

## The six stories and the three tests

"As it is" is the house as drawn. "Repaired" has the changes of the next section that fit the case.

| Story or test | As it is | Repaired |
|---|---|---|
| Plain weekday, Atlanta in April | Humidity in its band 28% of the time, 95% asked | 60% at a post |
| Everything dead at 3 a.m., -19 °C | 18.0 °C at 7 a.m. from a filled battery, 10.8 °C from a low one | Rule on bedtime charge |
| Coldest week, snow on the panels | No power after 42 h, rooms to -1.3 °C | At a post 1.0 °C at lowest: the room unit stops in deep cold. 17 °C with shore heaters, a case for comparison: the plan has no heater besides the two climate units |
| Six at dinner, wet evening | 1,395 ppm, humidity to 80% | |
| Heat wave, nobody home | 33.0 °C | 27.4 °C with a switch between the halves |
| Heat wave, two at home | 35.7 °C | 31.9 °C, at a post 27.6 °C |
| 300 km and set-up in the dark | 16.3 °C on arrival, 71 minutes to 18 °C | |
| VT-10, damp in warm rain, 60 minutes allowed | 61 minutes from a full battery; not that evening from the battery the day left | 15.5 with the hood off when it is damp outside, 0.5 to 5 with lids or at a post |
| VT-12, 14 days of water | **Fails:** 2.8 days in normal use, 11.3 on 12 L a day for both | 3.3 to 4.8 days with water savings, 13.9 at the very best. The plumbing study finds 2.8 and 3.0 to 3.5 by hand, with the toilet's side as the limit |
| VT-23, SYS-016, clear 15 °C day | 24.9 °C against 26 °C, every heading | |
| VT-23, SYS-017, cooling lost at noon, Phoenix | **Fails:** 39.2 °C, 41.6 on a 50 °C day, wet bulb 22.8 °C | |

Wet bulb without any power reaches 29.8 °C in Phoenix and 27.7 to 30.0 °C in Atlanta.

![Battery halves and rooms in three stories](../../sim/twin/twin.svg)

## What repairs what, and what it asks of the people

| Change | Before | After | Price |
|---|---|---|---|
| Room unit can run from either battery half ([rules](../../sim/twin/switch-rules.md)) | 33.0 °C | 27.4 °C | No cooking for a moment after a change; two contactors |
| The same when half A is dead | 35.6 °C | 27.4 °C | |
| The same when half B is dead | 38.7 °C | 38.2 °C | Does not help: B holds the dryer and garden unit |
| Third roof pair that moves between the halves, at a post | 11.4 kWh a day (April), 21.4 (July), Atlanta | 9.9 and 20.4 | One switch. In Phoenix with the room switch, three fixed panels on each half are better: 29.1 against 32.1 °C |
| Hood off when outdoor air is wetter than the rooms | 61 minutes | 15.5 | Lids on pots |
| Plug in at 50%, not at 20% | Lamps, heat and showers were already cut | Full service | More hours on the cord |

**Fault found in the control code:** with a post connected and the battery very low, the rooms' heating stays off until half A is over 30%. It has been handed to controls as a proposal.

## Alone in the cold

Proposal for the panel and the owner's cards, not in any code. No heater but the two climate units.

1. **Under 45% in frost:** garden lamps off, saving mode.
2. **At 35%:** message "plug in today". In Denver's January the house as it is reaches this within the first hours, in Minneapolis at once.
3. **At 25%:** plug in or leave before night.
4. **Leave** when the rooms are under 16 °C, or a half is under 20% with frost forecast. In Denver that came after 25 h (54 h with early saving), the rooms under 12 °C after 78 h. In Minneapolis the rooms passed 16 °C within an hour and 12 °C after three.

Today's code first warns of cold at 9 °C, which is too late.

## A false smoke alarm in Minneapolis's frost

Nobody home, plugged in at 1,500 W, no diesel heater. After smoke both climate units and all fans stay off until a person at the house resets them. The alarm comes at 20 h. Every one of the 81 days in 2023 to 2025 with an outdoor low under -18 °C ahead was run (`smoke_cold.py`).

| | Shortest time to 5 °C | Nights under 5 °C within 12 h, in three years | Within 24 h | Under 0 °C within 24 h |
|---|---|---|---|---|
| Alarm, garden lamps stay on | 6.9 h | 6 | 6 | 0 |
| Alarm, no garden | 3.6 h | 47 | at least 50 | 4 |
| **No alarm at all** | **5.0 h** | 6 | 6 | 4 |

- The 9 hours of the controls study are of the right size, but not the shortest: 7 to 9.5 h with a garden, under 4 h without one when the rooms are already cold.
- With a garden it matters on about two nights a year, none in 2024 and four in 2025. Without one, on about 17 nights a year; days with a low above -18 °C were not run for this, so it can be more.
- **The deep frost itself is as bad as the alarm.** Under -25 °C the climate units stop by themselves, and the fans go on blowing cold air in. All six nights had a low of -28.6 °C or colder. A quicker reset does not cure that. An empty house needs a heat source that works below -25 °C, or its water drained, or to be elsewhere.

## Phoenix with the cooling lost

Both climate units dead, garden lamps off at once, two people still inside (`cooling_lost.py`). Range over the hottest day and a middle July day of 2023 to 2025, lost at 9, 12 or 15 h; at 22 h also the warmest night. Sun on walls and roof is left out, so the times are a little kind.

| Lost | Glass and windows | From 28 °C to 30 °C | From 28 °C to 32 °C | As the working house has it (25 to 27 °C) to 30 °C | Highest in 24 h |
|---|---|---|---|---|---|
| By day | Really bare glass, windows shut | **16 to 23 min** | 34 to 56 min | 0.6 to 1.3 h | 43 to 50 °C |
| By day | Outside screens, windows shut | 31 to 47 min | 1.2 to 2.1 h | 1.3 to 3.5 h | 37 to 42 °C |
| By day | Outside screens, windows wide open | 11 to 20 min | 25 to 50 min | 0.4 to 0.9 h | 39 to 43 °C |
| 18 h, dinner being cooked | Outside screens, windows shut | 34 min | 46 to 50 min | 0.8 to 8 h | 40 to 41 °C, next day |
| 22 h | Outside screens, windows shut | **1.8 to 3.7 h** | 8 to 10 h | 6 to 10 h | 39 to 43 °C, next day |

- **Leave:** 30 minutes after the first alarm, or at 30 °C, whichever is first. From a warm house with bare glass the 30 °C comes first. Children, older, ill or pregnant people and pets leave at the first alarm. When the house is at 28 °C or more as the cooling fails, leave now.
- **Sleepers must be woken when the cooling stops,** not at 30 °C. Nobody shelters at the bed in the heat: it is as hot as the rooms.
- **The newest control rules fit** (`gate3/controls-2`, f1f3ec2, read, not run here): the first alarm sounds at once when the unit reports a fault, and 200 seconds late when it is silent; the second one sounds without any wait when both room thermometers are over 30 °C. If only one of them is, people leave after the 30 minutes.
- **Windows:** shut while it is hotter outside, wide open once it is cooler. When the fans are off and the air is stale, open one anyway. On the hottest nights it stays at 30 to 32 °C outside, so open windows do not make the house bearable.
- **The bedtime charge covers a hot night with working units, not a dead unit.** From 10.8 and 6.8 kWh the rooms stay at or under 27.3 °C until 7 h and the halves end at 38 to 57% (`hot_night.csv`).

## 72 hours without sun (SYS-003)

Aged battery, five cities, every month. Both halves stay over 20% in 9 of 60 months as it is, in 19 with the strict saver at once, in 17 with all measures and a warmer house. The strict saver lets the rooms fall to 15 °C, so it misses the 16 °C limit in winter. In January the first half passes 20% after 30 h (Minneapolis) to 65 h (Phoenix). **Unmet.**

## Where the battery stands

These runs have it in outdoor air. **The owner has since chosen a flat pack in the floor. That is not simulated here.** What carries over:

- Phoenix in July takes the cells to 51.3 °C, over the 45 °C of SAF-02. The twin sits at the edge of the 50 °C stop: air 3 K warmer around the battery stops the charging, and the rooms reach 40 instead of 32 °C.
- A charging stop at 41 °C would let the rooms reach 45 °C.
- In Minneapolis the cells fall to -32 °C without an insulated jacket and nothing charges all week; with one still to -23 °C once the power is gone.

## Method and checks

Half-minute steps, 5 to 10 seconds around events: the real control code (`software/control`, `sim/controls`) runs a house with the heat and moisture model of `sim/moisture` and the loads of `electronics/power`. The year off the grid (`offgrid.py`) goes hour by hour on the electrical study's daily loads, without the control code. Weather: NASA POWER, measured airport wind for gusts. The twin's runs used the electrical load list before its last change. The new one adds 15 W of loads that are always on, 0.4 kWh a day; the twin was not run again with it. The off-grid year used 27 kWh; two modules of 14.3 kWh save at most 2 hookup days a year.

| Check | Result |
|---|---|
| Hand sums | 13, all within 15% (`hand.csv`). Several use the twin's own settings, so they prove less than that sounds |
| Against the older house model | `compare.csv`: electricity within 2.5% in Atlanta, Denver and Seattle, 10% lower in Phoenix, where cooling is split over two machines |
| Energy balance | Within 1% where no half was cut off. Up to 25% off in runs where a half stands flat for weeks, because each start by hand gives the model energy. Do not use those runs for energy |
| A measured case | **Not done** |
| Separate reviews | Eleven: first version, year table, water and switch rules, lead battery, off-grid table, levers with garden, night count with the last inputs, lost cooling, the off-grid table (its own code matched all 25 cells tried; wording and the 14.3 kWh comparison corrected, second reading still due), garden gap (two conclusions withdrawn), the last table for the chosen battery (its own loop matched all five cities; nights were 5 to 16 too few and a battery heater was counted that no longer exists, both corrected, second reading still due). The one on lost cooling found the row "glass bare" too kind: the inside blinds were still down. The one on nights matched days and nights exactly with its own code. Findings worked in or stated. **Review still due:** the corrections after it, the count with fewer boards, and the sections of this text outside "A year off the grid" |

## Left out, and which way it errs

| Left out | Makes the result look |
|---|---|
| Snow, dirt and shade on the panels in the yearly tables | **too good** |
| Wind stops of the ground boards | **too good** |
| Bed over the truck as a room of its own; rooms are one zone | **too good** for the sleeper |
| Defrosting and wear of the climate units, sensor noise, mistakes of people | **too good** |
| Forecast errors: the night count uses the low that came | **too good** |
| Travel days when moving with the season | **too good** |
| "Normal" already counts savings that are still to be built, such as the foam jacket on the water heater | **too good** |
| People would leave, plug in or start the truck | too bad |
| Germs, smoke, gas, food quality | not judged |

## Next

| What | Who |
|---|---|
| Room unit's switch, heating with a post at low battery, earlier cold warning, "plug in today" at 35%, hood in damp weather | controls |
| Which way the third pair goes, and the switch in the drawings | electrical |
| May the need at night use the last 20%? | climate |
| What 14 days of water shall mean, since no run reaches them | water, requirements |
| Rerun with the floor pack, its cooling and its real capacity | twin |
