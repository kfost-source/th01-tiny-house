# At which battery level should the house wake people on a cold night on a post?

2026-12-29, climate, third version. All of it is paper and simulation. Nobody sleeps aboard today in any case, and at 3 °C or colder nobody stays until the outdoor trays have passed their cold test.

## Result

**The mark stays at 80%. Our own proposals of 60% and 70% are withdrawn,** because they take away time to leave. The false calls have another cause: **the hour.**

- **At 22:00, when the night watch begins, showers, lamps and the tool have just used the battery.** On a good post with the garden unit's help it stands under 80% and still falls on 67 of 152 nights between -5 and +10 °C in Minneapolis, and on 218 of 259 in Seattle. The siren then sounds, also under the control program's new rule that a filling half wakes nobody (round 8, `gate3/controls-8`).
- **From 23:00 on that rule leaves no false call on a good post in all five cities** on nights between -5 and +10 °C, the nights on which people may one day sleep aboard.
- **Once both halves show 90% at 22:00 or later, after the last hot water, the level stays at 84% or more until morning** in every case counted, also on a weak post and in a leaky house. A call after that means a real failure.
- **People wait long for those 90%:** in Minneapolis on a good post with help they are there by 22:00 on 4 of 152 nights, by 23:00 on 79, by midnight on 146. That is the real trouble, and the next thing to mend.

**Still to be decided with the control program: what the first hour of the night should do.** Our recommendation: until both halves have shown 90% at 22:00 or later, a lamp and a quiet sound say "wait, the battery still fills", and **from 23:00 the siren counts in any case.** So a forgotten test or people asleep too early are covered from 23:00. Until that is agreed and tried, everything stays as programmed.

## The count

SIMULATED, `sim/controls/post_night_mark.py`, on wiring's hourly house ([wiring-post-and-relays.md](wiring-post-and-relays.md)): three weather years, batteries worn to 80% of their size, full garden. "Leaky" = half as much heat lost again. Nights a year with a call in Minneapolis, the hardest city; each cell: all frost nights / nights between -5 and +10 °C.

| Post and house | Round 8, from 22:00 | 80% alone, from 23:00 | **Round 8, from 23:00** |
| --- | --- | --- | --- |
| Good post, garden unit helps | 95 / 67 | 23 / 8 | **0 / 0** |
| Good post, rooms' unit alone | 121 / 81 | 79 / 28 | **2 / 0** |
| Weak post (108 V), garden unit helps | 131 / 117 | 90 / 59 | **3 / 0** |
| Weak post, rooms' unit alone | 142 / 130 | 118 / 75 | **16 / 0** |
| Leaky, good post, garden unit helps | 134 / 116 | 98 / 66 | **2 / 0** |
| Leaky, good post, rooms' unit alone | 142 / 127 | 128 / 87 | **36 / 0** |
| Leaky, weak post, garden unit helps | 141 / 145 | 129 / 106 | **18 / 0** |
| Leaky, weak post, rooms' unit alone | 142 / 148 | 142 / 124 | **84 / 23** |

Rounded. Frost nights include those far below -5 °C, on which nobody is aboard. The last row is a post that is really too weak: there the call is right.

**What the filling rule costs.** The program looks every 15 minutes, so a half under 80% that loses its charger is called up to 30 minutes late. **It looks only at the lowest half:** while that one fills, the other can lose its charger unseen. The separate reader found up to 97 minutes there, in a leaky house on a weak post, before 90% was reached. After 90% the reader found no delay.

## Why a lower mark is the worse way

Hours of heat left at the call when half A's charging dies, least of 4,960 cases down to -10 °C. All rows but the first have a tenth of the charge lost to cold.

| Case | **80%** | 70% | 60% |
| --- | --- | --- | --- |
| Charging ends | **4.3** | 3.3 | 2.7 |
| The same, a tenth lost to cold | **3.7** | 3.2 | 2.3 |
| Leaky house | **2.7** | 2.5 | 2.0 |
| Leaky, program dead: nothing is let go | **2.7** | 2.3 | 1.8 |
| Leaky, meter reads 10 points too high | **2.5** | 2.0 | 1.7 |
| Leaky, meter set to the size of a new battery | **2.7** | 2.0 | 1.3 |
| Leaky, program dead and meter 10 too high | **2.3** | 1.8 | 1.3 |

The hours run to 12%, where the inverters end. A call at 5 points lost within 30 minutes was tried and set aside: a shower can set it off.

## For the others

- **Control program:** the mark stays. Two wishes: the first hour as above, and the filling rule judged for each half by itself. In whole percents a slow filling looks like standing still, up to 10 more frost nights a year; a finer meter is needed. The garden unit's help stays wanted for the heat and for an earlier bedtime.
- **Wiring, the alarm without software:** 80% stays, no 70%. **Its level watch stays on by default.** It has only a level relay and would ring in the evening; [ICD-13](../../interfaces/ICD-13-cold-night-alarm.md) already has an open point for that, a wired button WE ARE AWAKE for two hours. A watch that joins only after a passed test was thought of and dropped: a forgotten test would leave it silent all night.
- **Evening test:** 90% counts only when read at 22:00 or later, after the last hot water. A pass at 19:00 was followed by 80% or less on 67 of 152 nights (separate reader's count).
- **Next to try: heating the water before dinner,** so that bedtime comes earlier. A shower after the test is outside this count.

## Unproven, and the reader

- **Hourly means.** The program looks every quarter of an hour, and a unit that starts and stops can make a filling half fall for one look. **Trial:** a week of cold nights with nobody aboard, meters written down every minute, before the green lamps count.
- House losses are ASSUMED; no real meter was read.
- **Two separate readers (Claude), one for the first and one for this version, both said "not yet".** The second found our clock one hour off, which had hidden the calls at 22:00, and tried them in the real program. The findings are worked in; **these last mends are read by their author only.**
