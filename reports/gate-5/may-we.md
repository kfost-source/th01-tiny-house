# May we sleep here tonight? May we tow today?

**Question:** can two pages of the home server help tired people to decide, without ever talking them into it, and without internet?

**Answer:** yes, in simulation. The pages know two answers, **"No"** and **"No reason found against it"**. There is no yes. **As delivered both say No, whatever people type or tick:** the handbook says that anchors, ladders, legs, coupler and the cold night alarm do not exist yet, and the pages read that there.

Decision: [DEC-054](../../decisions/DEC-054.md). Files: `software/server/may_we.py` (rules), `read_handbook.py` (reads the limits there), `ha/ui-lovelace.yaml` (pages Sleep here? and Tow today?).

## Where an answer comes from

| From | Sleep | Tow |
| --- | --- | --- |
| **The house measures** | mode, alarms, wind on the roof, outdoor and bed temperature, outside power, battery, strict saver | mode, alarms, wind, tanks, what is missing for the READY lamp, burner |
| **A person types** | lowest temperature and strongest gust until 9 in the morning, highest temperature of today and tomorrow | strongest gust on the way, weight on the scale, hitch weight |
| **A person looks and ticks** | storm watch, ground firm, ground dry, six straps set, legs, prop and chocks, wheel hubs after the drive, battery gas pipes, ladders and ways out, alarms tested, nothing with a flame; on a cold night 30 A post, climate units, both green lamps seen | storm watch, ice, packed, truck weighed, wheels, hitched, walked round with READY lit; dry road (only the speed) |
| **The handbook** | every limit | every limit and the speeds |

- **Missing, too old or not believable counts as No.** The page says which, what to do, and which card to take. An order to leave stands first.
- **Answers grow old by a clock that nobody can set:** 3 to 8 hours, the green lamps 14, weights a day, the place a week (ASSUMED, but for the 14 hours of ICD-13). All are gone when the knob goes to or from Travel, when the house was not heard for 5 minutes, and when the server restarts.
- **Limits are read, not copied.** New numbers on a card reach the page by themselves. Changed words stop the build. A new or changed line anywhere in the handbook with "nobody sleeps", "do not tow" and the like makes both pages say No until a person has compared it with the rules (`python3 software/server/read_handbook.py --read`).
- **It lights nothing.** What people type stays in the server. The green lamps and the READY lamp are looked at by a person, who ticks that they are lit.

## Ground, straps, wind

Since 2026-12-25 card 8 has two tables, and the page reads both (handbook 68291294). **A forecast and a gust measured at the house are two numbers.**

| | Forecast, sleep up to | Measured on the roof: everybody leaves |
| --- | --- | --- |
| Six straps set | 18 mph (8 m/s) | 27 mph (12 m/s) |
| No straps, or nobody has ticked them | nobody sleeps here | 18 mph (8 m/s) |

- Everybody is out before a real 34 mph (15 m/s). **Not ticked counts as wet ground and as no straps,** also on the list "What to do now".
- The card has its own column for wet ground; both columns say the same tonight. The numbers are provisional, they belong to the anchors page, and no anchor was ever pulled.
- New limits read the same way: a high over 95 °F, and on battery the charge in each half at bedtime. The guide gives one figure for the rooms' half and one for the other. The page does not know which half is which and asks the larger figure of both, and counts 5% as empty (ASSUMED).

**With the handbook's batch `gate4/driver-cards-2` (63a1dbd7):**

- Colder limits, read there as always: on a 30 A post a forecast low of at least 32 °F (0 °C) with both climate units, 41 °F (5 °C) with the room unit alone. Under 23 °F (-5 °C) nobody stays, by day either, and the page now says so.
- On battery both halves need more than 95% at bedtime (card 4). Guide 5 asks for less; the page takes the larger figure. **The two pages of the handbook should be brought together.**
- Two more points keep the answer at No: no wind meter with an alarm that wakes people exists yet, and neither do the two alarm boxes.
- New box to tick every evening: both alarm boxes green, no unrepaired gas leak. Other boxes ask for more: climate units on high all night, bed door standing open by itself, the dosing machine's legs and diagonal on before a drive.
- "Nobody stays" now counts as a rule to compare, like "nobody sleeps". Before, such a line could have been added without the page noticing.

## The forecast without internet

**Typed in by hand, always.** The page names three sources: a phone's own connection, a weather radio (162.400 to 162.550 MHz in the US, day and night; an ordinary radio does not receive it, [weather.gov](https://www.weather.gov/phi/nwrfaq), SOURCED), or somebody who can look. None of them: the answer stays No. No gust named: one and a half times the strongest wind (ASSUMED).

**A weather service over the internet is prepared and off.** It would learn where the house stands, so the owner decides. Even then it can only make an answer worse, never replace the typing.

**Every forecast is held against the house's own thermometer and wind meter.** 1 °C colder or 5 mph windier than the forecast says is possible, and it is not believed (ASSUMED). A forecast that is wrong only later in the night cannot be found this way.

## How it was tried

The real Home Assistant beside the simulated house, without internet, used by a resident's account, set to °F (`sim/server/rig.py`). SIMULATED.

Limit set before the run: no answer but "No" in any bad case, and not one step in which the house differs from its twin without a server.

| Try | Result |
| --- | --- |
| As delivered, every box ticked and a good forecast | No: anchors, ladders and legs do not exist yet |
| The same with the unsettled points taken out for the test | no reason found, after 0.5 s; for towing within seconds |
| Forecast of 68 °F while it is 54 °F outside | No: the forecast is wrong |
| Forecast of 12 mph, the roof measures 31 mph | No, after 1.0 s |
| Weather service with a forecast from two days ago | not taken |
| Weather service, fresh, -20 °C and 10 km/h, screens in °F and mph | No, with the right numbers |
| Forecast and ticks left alone for 8 hours (run fast) | No, the boxes go out by themselves |
| Server restarted; trip over | every answer forgotten |
| **Words that reached the house from the sleep page; steps in which the house differed from its twin** | **0; 0 of 1,472** |

For the test the server's ten minutes of watching the wind were cut to none; they are tried in the test file.

`tests/test_may_we.py`, 67 tests: each value taken away, each answer grown old or dated in the future, every limit from both sides, clock set back and standing still, spoiled files, and 30,000 random evenings against a second plain reading of the rules. Whenever the page found no reason, every rule held.

## Separate review

16 findings, 9 of them ways to a wrong "no reason found". All corrected except two noted below, most with a test. **The corrections were not reviewed again.** The worst:

1. The weather service's night ended before the night did. It no longer replaces the typing.
2. Ice on the road only lowered the speed. Now it is a No.
3. Ticks made on the way, or before a move nobody had heard, counted at the new place.
4. An order to leave in a storm could be hidden behind "no forecast typed yet".
5. With the strict saver on, another heater may start over sleepers; that alarm had counted as harmless.
6. The handbook could change a rule on another page without the pages noticing.

Left as they are: a number outside the box's range is refused by the screen and the older number stays; and the page cannot tell who ticked, only how long ago.

## What this cannot show

- **People can tick what is not so.** Then the page is wrong and does not know it.
- Rules are compared line by line only when a line forbids sleeping, staying or towing. A rule in other words is not noticed.
- Heat has no question of its own: the cooling alarms speak, and the box for storms asks for vehicle, water and phone.
- The wind on the roof, the bed thermometer and the outside power are not on the controllers' bus yet, and the sensor may sit in a lee. Without them the answer is No.
- Nobody has used the pages. Whether "No reason found against it" is read as a yes must be tried with people.

## Needed from others

- **Controls:** `burner_on`, `wind`, `t_room2`, `shore_ok` on the bus; which outlet the post has, so that nobody must tick it.
- **Guides:** change a forbidding line as you like; tell this thread, or compare and run `read_handbook.py --read`.
