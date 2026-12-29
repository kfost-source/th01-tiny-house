# May we sleep here tonight? May we tow today?

**Question:** can two pages of the home server help tired people to decide, without ever talking them into it, and without internet?

**Answer:** yes, in simulation. The pages know two answers, **"No"** and **"No reason found against it"**. There is no yes. **As delivered both say No, whatever people type or tick:** the handbook says that anchors, ladders, legs, coupler and the cold night alarm are still to come, and the pages read that there.

Decision: [DEC-054](../../decisions/DEC-054.md). Files: `software/server/may_we.py` (rules), `read_handbook.py` (reads the limits there), `ha/ui-lovelace.yaml` (pages Sleep here? and Tow today?).

## Where an answer comes from

| From | Sleep | Tow |
| --- | --- | --- |
| **The house measures** | mode, alarms, wind on the roof, outdoor and bed temperature, outside power, battery, strict saver | mode, alarms, wind, tanks, what is missing for the READY lamp, burner |
| **A person types** | lowest temperature and strongest gust until 9 in the morning, highest temperature of yesterday, today and tomorrow, lowest of last night | strongest gust on the way, weight on the scale, hitch weight |
| **A person looks and ticks** | storm watch, ground firm, ground dry, six straps set, legs, prop and chocks, wheel hubs after the drive, battery gas pipes, ladders and ways out, alarms tested, nothing with a flame; on a cold night 30 A post, climate units, both green lamps seen | storm watch, ice, packed, truck weighed, wheels, hitched, walked round with READY lit; dry road (only the speed) |
| **The handbook** | every limit | every limit and the speeds |

- **Missing, too old or not believable counts as No.** The page says which, what to do, and which card to take. An order to leave stands first.
- **Answers grow old by a clock that nobody can set:** 3 to 8 hours, the green lamps 14, weights a day, the place a week (ASSUMED, but for the 14 hours of ICD-13). All are gone when the knob goes to or from Travel, when the house was not heard for 5 minutes, and when the server restarts.
- **Limits are read, not copied.** New numbers on a card reach the page by themselves. Changed words stop the build. A new or changed line anywhere in the handbook with "nobody sleeps", "do not tow" and the like makes both pages say No until a person has compared it with the rules (`python3 software/server/read_handbook.py --read`).
- **It lights nothing.** Ticks and weights stay in the server. **The three numbers of the forecast also go to the controllers** (DEC-086), whose alarms count with them, and the page says so. The green lamps and the READY lamp are looked at by a person, who ticks that they are lit.

## Ground, straps, wind

Since 2026-12-25 card 8 has two tables, and the page reads both (handbook 68291294). **A forecast and a gust measured at the house are two numbers.**

| | Forecast, sleep up to | Measured on the roof: everybody leaves |
| --- | --- | --- |
| Six straps set | 18 mph (8 m/s) | 27 mph (12 m/s) |
| No straps, or nobody has ticked them | nobody sleeps here | 18 mph (8 m/s) |

- Everybody is out before a real 34 mph (15 m/s). **Not ticked counts as wet ground and as no straps,** also on the list "What to do now".
- The card has its own column for wet ground; both columns say the same tonight. The numbers are provisional, they belong to the anchors page, and no anchor was ever pulled.
- New limits read the same way: a high over 95 °F, and on battery the charge in each half at bedtime.

- A hot room without cooling: the list "What to do now" sends everybody out, as card 3 does now.

**With the handbook's batch `gate4/driver-cards-2` (21d1b37), not yet read by a second person:**

- Colder limits, read there as always: on a 30 A post a forecast low of at least 32 °F (0 °C) with both climate units, 41 °F (5 °C) with the room unit alone. Under 23 °F (-5 °C) nobody stays, by day either, and the page now says so.
- Both battery halves need more than 90% at bedtime, on battery and on a cold night at a post. **Since 2026-12-29 the page counts them only from 22:00 on, after the last hot water;** before that it says "Not yet", and from 20:00 on a half that is short means "leave now", as card 4 says. The climate thread found that a pass at 19:00 failed later on 67 of 152 frost nights (SIMULATED there). The hour comes from the server's own clock. Card 4 and guide 5 must say the same number, or the build stops.
- Two more points keep the answer at No: no wind meter with an alarm that wakes people exists yet, and neither do the two alarm boxes.
- New box to tick every evening: both alarm boxes green, no unrepaired gas leak, refrigerator on battery half B. Other boxes ask for more: climate units on high all night, bed and mixing fans running, bed door standing open by itself, the dosing machine's legs and diagonal on before a drive.
- "Nobody stays" now counts as a rule to compare, like "nobody sleeps". Before, such a line could have been added without the page noticing.

## The forecast without internet

**Typed in by hand, always.** The page names three sources: a phone's own connection, a weather radio (162.400 to 162.550 MHz in the US, day and night; an ordinary radio does not receive it, [weather.gov](https://www.weather.gov/phi/nwrfaq), SOURCED), or somebody who can look. None of them: the answer stays No. No gust named: one and a half times the strongest wind (ASSUMED).

**A weather service over the internet is prepared and off.** It would learn where the house stands, so the owner decides. Even then it can only make an answer worse, never replace the typing.

**Every forecast is held against the house's own thermometer and wind meter.** 1 °C colder or 5 mph windier than the forecast says is possible, and it is out until somebody types a new one, also when the wind has dropped again (ASSUMED). The hottest hour of the last 36 and the coldest of the last 24 count too, as the house has measured them. A forecast that is wrong only later in the night cannot be found this way.

## How it was tried

The real Home Assistant beside the simulated house, without internet, used by a resident's account, set to °F (`sim/server/rig.py`). SIMULATED.

Limit set before the run: no answer but "No" in any bad case, and not one step in which the house differs from its twin without a server.

| Try | Result |
| --- | --- |
| As delivered, every box ticked and a good forecast | No: anchors, ladders and legs are still to come |
| The same with the unsettled points taken out for the test | no reason found, after 1.0 s; for towing 1.0 s |
| Forecast of 68 °F while it is 54 °F outside | No: the forecast is wrong |
| Forecast of 12 mph, the roof measures 31 mph | No, after 1.0 s |
| Weather service with a forecast from two days ago | not taken |
| Weather service, fresh, -20 °C and 10 km/h, screens in °F and mph | No, with the right numbers |
| Forecast and ticks left alone for 8 hours (run fast) | No, the boxes go out by themselves |
| Server restarted; trip over | every answer forgotten |
| **Words that asked the house for anything from the sleep page; steps in which the house differed from its twin** | **0; 0 of 1,507** |

For the test the server's ten minutes of watching the wind were cut to none; they are tried in the test file.

`tests/test_may_we.py`, 109 tests: each value taken away, each answer grown old or dated in the future, every limit from both sides, clock set back and standing still, spoiled files, and 30,000 random evenings against a second plain reading of the rules. Whenever the page found no reason, every rule held.

## Separate review

16 findings, 9 of them ways to a wrong "no reason found". All corrected except two noted below, most with a test. **The corrections still need a second review.** The worst:

1. The weather service's night ended before the night did. It no longer replaces the typing.
2. Ice on the road only lowered the speed. Now it is a No.
3. Ticks made on the way, or before a move nobody had heard, counted at the new place.
4. An order to leave in a storm could be hidden behind "no forecast typed yet".
5. With the strict saver on, another heater may start over sleepers; that alarm had counted as harmless.
6. The handbook could change a rule on another page without the pages noticing.

Left as they are: a number outside the box's range is refused by the screen and the older number stays; and the page cannot tell who ticked, only how long ago.

## Second reader, 2026-12-28

Steps at both doors and the least hitch weight (2,360 lb, read from page 2 and held against card 10) went in first. Then a fresh reader went through both pages against every line of the handbook: **14 findings.** The worst, now mended:

1. **With the knob on Away, Arrival or Maintenance the page found no reason against sleeping,** though the control program keeps some wake-up alarms to itself then. Now only Home, Energy saver and Winter pass.
2. **A hot day on the thermometer was ignored** when somebody had typed a cool one: 104 °F outside, 68 typed, no reason found.
3. **This morning's forecast answered for the coming night.** Forecast, storm watch and dry ground now go out at 9 in the morning.
4. **The voltage question asked half the rule.** Now a box of its own: at most 12 V direct and 5 V alternating, after plugging in.
5. **A scale under the wheels alone, or a weight in kilograms, passed.** Under 11,200 lb (ASSUMED) the answer is No. A heavy house weighed without its hitch still passes above that.
6. Asked now: no child in the bed over the truck, no engine within 33 ft, no flame within 10 ft, eye rinse tub empty, bed fan every evening, last night's low, faults left from before, garden window fogged, outdoor units' frame, tanks as fast as ever.
7. **Boxes repeat numbers of the handbook, and a change there went unseen.** 39 such sentences now stop the build when they change (`ASKED` in `read_handbook.py`).

Six more unsettled points of the handbook keep the answer at No: gas test for drying, the way to test every alarm, main switch and start lock, starting the battery, rear anchors, tie points in the truck bed. **The page now has 20 boxes, four more on a cold night, and four numbers. Four boxes count for a week. That is long; people have to try it.**

The mends were read by another reader, who found three more (last night's low, axles alone, the rest's own notice counted as an alarm). **A third reader went through all mends of that day, a fourth through the third's: 12 and 4 findings.** The worst, now mended:

1. **A forecast proved wrong was believed again** once the roof had cooled or the wind had dropped for an hour: 68 °F typed, 100 measured, no reason found the same evening.
2. Yesterday's heat was asked for nowhere. Now the question names yesterday, and the house's own thermometer counts for 36 hours.
3. Three texts said that typed numbers stay on the page, though the forecast goes to the house's alarms.
4. The ladder question asked for one ladder. Now everybody has climbed down both.
5. Tow page: four more places of the handbook keep the answer at No until each is settled; steps at the doors one more on the sleep page. **23 open points then, 28 on 2026-12-29:** garden water without a way out, the rear steps out of use, the outdoor units' shaking trials, the stand that hangs the steps, and straps for steps in the aisle came with newer handbook pages.
6. Asked now: things stored under the house, ground that can flood, dead trees, deep snow on the roof.
7. Misprints in one of two units on page 2 stop the build.

The mends of the fourth reader's points are read by their author only, each with a test.

**Still to be asked on the tow page:** cans with the water of an eye rinse in the truck keep the house parked (page 22, new on 2026-12-28). The handbook's next batch (08bd5320) adds: aisle empty and floor rings flat before anybody sleeps, no steps or crates in the aisle on the road. All go into the boxes with the next long run.

## What this cannot show

- **People can tick what is not so.** Then the page is wrong and does not know it.
- Rules are compared line by line only when a line forbids sleeping, staying or towing. A rule in other words stays unseen, but for the 39 sentences above.
- A house towed with the knob on another place than Travel keeps its week-old answers. Card and page ask for Travel.
- The wind on the roof, the bed thermometer and the outside power are not on the controllers' bus yet, and the sensor may sit in a lee. Without them the answer is No.
- Nobody has used the pages. Whether "No reason found against it" is read as a yes must be tried with people.

## Needed from others

- **Controls:** `burner_on`, `wind`, `t_room2`, `shore_ok` on the bus; which outlet the post has, so that nobody must tick it.
- **Guides:** change a forbidding line as you like; tell this thread, or compare and run `read_handbook.py --read`.
