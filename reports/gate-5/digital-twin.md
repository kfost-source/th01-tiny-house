# Digital twin, second version

**Status: PROVISIONAL. Everything here is SIMULATED from ASSUMED inputs. Nothing is measured, and nothing here says the house is safe.** Run 25 December 2026 for the shorter gooseneck (DEC-036), six fixed roof panels, two battery halves and weather of 2023 to 2025. `sim/twin/`. This replaces the first version of the same day.

## Question and answer

**Can two people live in this house, hour by hour, and how much of the year without a hookup?**

**As drawn, it does not hold in frost, in a heat wave or on wet days. With the changes below most of that is repaired, except frost without outside power.** Off the grid it runs for half to two thirds of the year on the six roof panels, if it has no garden. More sun or moving with the season changes that. A bigger battery buys nights, hardly days. **The water ends after about three days** (VT-12).

## A year off the grid

27 kWh in two halves, no garden, everyone living at home. A day counts by its worst hour. *Saving* starts when a half is under 50% and ends at 65%. *Hookup* means a half would go under 20%; only the missing energy is bought.

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| **Six roof panels:** normal / saving / hookup days | 183 / 66 / 117 | 80 / 111 / 175 | 117 / 65 / 183 | 114 / 134 / 117 | 65 / 150 / 150 |
| Hookup days when older (10% less sun, battery at 80%) | 134 | 205 | 209 | 181 | 205 |
| **And eight ground panels, new boards of 2.3 kW** | 278 / 50 / 37 | 220 / 42 / 103 | 216 / 52 / 98 | 359 / 7 / 0 | 309 / 43 / 13 |
| Hookup days when older | 52 | 117 | 113 | 1 | 26 |
| **Six and four ground boards,** hookup days (`boards.csv`) | 54 | 122 | 129 | 3 | 27 |
| 40 kWh instead of 27, six panels: hookup days | 111 | 160 | 177 | 105 | 135 |
| One battery of 15 kWh, six panels: hookup days | 119 | 185 | 188 | 128 | 169 |
| **Nights allowed without a hookup,** six panels | 174 | 146 | 153 | 199 | 178 |
| The same with the ground boards | 213 | 200 | 223 | 360 | 304 |
| Six panels, older | 122 | 99 | 111 | 132 | 103 |
| Six panels, 40 kWh | 197 | 172 | 171 | 238 | 210 |
| Six panels, one battery of 15 kWh | 133 | 85 | 107 | 123 | 72 |

- **The ground boards exist on paper only** (`gate2/ground-panels-wet`) and may not be used yet. Strong wind is not counted. Off under 0 °C costs four boards 0 to 3 days. Six boards: 44, 111, 109, 1, 17; two: 75, 140, 151, 21, 53.
- **Nights use a draft rule** of the climate study that is still being checked: in the half with the rooms' unit 4.5 kWh at 10 °C or warmer, 8 at 7 °C, 9.1 at 5 °C, 10.8 at 2 °C, 12 at 0 °C and 7 above 24 °C; 4.5 to 5 in the other; none in frost. The last 20% is inside these numbers. An aged half holds a tenth less in the cold and has no promise under 7 °C. Near 0 °C the battery is full enough on 0 to 11% of nights with six panels, 12 to 73% with eight boards (Phoenix 97%). Today's rule, in force, allows only 10 °C and warmer: 99, 115, 94, 155 and 147 of those nights have enough on six panels.
- **Garden:** the smallest one (1.1 kWh of lamps, 1.4 with pumps, a day) gives 0 to 23 g a day on six panels and 38 to 88 g with the ground boards. The plants keep starting over.
- **How long a full battery lasts without sun in January,** saving mode, until the first half is at 20%, median: 30, 20, 45, 55 and 51 hours. So 72 hours (SYS-003) is not met.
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

**A pack of 24.6 kWh instead of two modules of 14.3 kWh,** six panels, Denver, Minneapolis, Seattle, Phoenix, Atlanta: 3, 5, 2, 5 and 7 more hookup days a year and 14, 12, 9, 20 and 20 fewer nights. Aged: 5, 8, 3, 4 and 7 days, 7, 13, 15, 19 and 20 nights.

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

## Phoenix with the cooling lost

Both climate units dead, battery full, garden lamps off at once, two people at home (`cooling_lost.py`). Rooms start at 24.8 to 27.3 °C. Range over the hottest day, the warmest night and a middle July day of 2023 to 2025.

| Lost at | What people do | 30 °C after | 32 °C after | Highest in 24 h |
|---|---|---|---|---|
| Noon | Shades down, windows shut | 1.3 to 1.8 h | 2.8 to 3.9 h | 38 to 42 °C |
| Noon | Glass bare, windows shut | 0.8 to 1.2 h | 1.8 to 2.7 h | 42 to 45 °C |
| Noon | Shades down, windows wide open | 0.4 to 0.5 h | 0.6 to 0.9 h | 39 to 43 °C |
| 22 h | Shades down, windows shut | 6 to 10 h | 10 to 12 h | 39 to 42 °C, next evening |
| 22 h | Shades down, windows wide open | 1.4 to 9 h | 7 to 10 h | 41 to 45 °C |

- **Open windows make it worse until it is cooler outside than inside.** On the hottest nights it never falls under 30 to 32 °C outside. Opened only when it helps, with a fan of 300 L/s, the first night still has 29 to 36 °C inside.
- **Bed:** as hot as the rooms. Outdoor air from a fan alone brings it to 44 to 49 °C by day. Through a wet pad it stays at 28 to 32 °C and a wet bulb under 24 °C. The pad is a study, not a part of the house.
- **Leave** after 30 minutes without cooling, or at 30 °C, whichever is first: today's rule holds. A house that is already warm at noon passed 30 °C after 6 minutes. At 22 h there is time, but sleepers must be woken, and the day after is not bearable.
- **The bedtime charge above 24 °C (7 and 4.5 kWh) covers a hot night with working units, not a dead unit.** From that charge the rooms stay at or under 27.3 °C until 7 h and the half with the rooms' unit ends at 21 to 28%. There is no margin.

## 72 hours without sun (SYS-003)

Aged battery, five cities, every month. Both halves stay over 20% in 9 of 60 months as it is, in 19 with the strict saver at once, in 17 with all measures and a warmer house. The strict saver lets the rooms fall to 15 °C, so it misses the 16 °C limit in winter. In January the first half passes 20% after 30 h (Minneapolis) to 65 h (Phoenix). **Not met.**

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
| Separate reviews | Seven: first version, year table, water and switch rules, lead battery, off-grid table, levers with garden, night count with the last inputs. The last one matched days and nights exactly with its own code. Findings worked in or stated. **Not reviewed:** the corrections after it, the count with fewer boards, and the sections of this text outside "A year off the grid" |

## Left out, and which way it errs

| Left out | Makes the result look |
|---|---|
| Snow, dirt and shade on the panels in the yearly tables | **too good** |
| Wind stops of the ground boards | **too good** |
| Bed over the truck as a room of its own; rooms are one zone | **too good** for the sleeper |
| Defrosting and wear of the climate units, sensor noise, mistakes of people | **too good** |
| Forecast errors: the night count uses the low that came | **too good** |
| Travel days when moving with the season | **too good** |
| "Normal" already counts savings that are not built, such as the foam jacket on the water heater | **too good** |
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
