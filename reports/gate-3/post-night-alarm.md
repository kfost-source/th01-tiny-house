# At which battery level should the house wake people on a frost night on a post?

2026-12-29, climate. **PROPOSAL, second version: the 80% mark stays in force everywhere until the control program and wiring both agree.** All of it is paper and simulation. Nobody sleeps aboard today in any case, and at 3 °C or colder nobody stays until the outdoor trays have passed their cold test.

## Result

**Proposed on shore power, in frost, at night: wake people at 70% in either half of the battery, in the program and in the alarm without software alike, once the garden unit helps with the heating.**

- **False calls in Minneapolis on a good post fall from 83 to 12 frost nights a year, and from 23 to none on nights down to -5 °C,** the line for people aboard after the trays' test. Without that help 60 and 10 remain, so **the help is a condition.**
- **The price: less time after a real failure.** At least 2.0 h of heat are left at the call with one further fault in a leaky house, where 80% leaves 2.5. In a sound house 3.3 in place of 4.3. The call itself comes up to 3.2 h later than today when a charger dies.
- **Two hours are missed when three things meet:** leaky house, dead program and a meter 10 points too high leave 1.8 h; 80% leaves 2.3. So 70% is less safe than 80% on paper. It is recommended because an alarm that rings on most frost nights gets ignored.
- **These stay as they are:** everybody out at 20%; the wired call when shore power is gone for 2 minutes, at both halves; 40% on battery; the thermometer at the bed; 90% in both halves at bedtime.
- **On a weak post (108 V) it still rings:** 69 frost nights a year, 16 of them on nights down to -5 °C. Then the post is really too weak, and the text already says so: look for another one.

## The marks compared

SIMULATED, `sim/controls/post_night_mark.py`, on wiring's hourly house ([wiring-post-and-relays.md](wiring-post-and-relays.md)): three weather years, batteries worn to 80% of their size, full garden. **False call** = a night, 21 to 7 h, with a call in an hour of frost although nothing has failed.

Minneapolis, false calls a year: all frost nights / nights down to -10 °C / nights down to -5 °C.

| Post and house | **80%, in force** | **70%** | 65% | 60% |
| --- | --- | --- | --- | --- |
| Good post, garden unit helps | 83 / 43 / 23 | **12 / 1 / 0** | 2 / 0 / 0 | 1 / 0 / 0 |
| Good post, rooms' unit alone | 106 / 62 / 30 | **60 / 24 / 10** | 27 / 2 / 0 | 13 / 0 / 0 |
| Weak post, garden unit helps | 116 / 71 / 37 | **69 / 32 / 16** | 35 / 7 / 2 | 17 / 2 / 0 |
| Weak post, rooms' unit alone | 120 / 75 / 40 | **93 / 49 / 25** | 79 / 39 / 19 | 51 / 15 / 4 |
| Good post, garden unit helps, house loses half as much heat again | 117 / 72 / 37 | **83 / 42 / 22** | 51 / 19 / 8 | 19 / 2 / 1 |

With the help on a good post Denver goes from 39 to 1. **The last row counts: in a leaky house 70% stays noisy.** How tight the house is only its own trial can tell.

Hours of heat left at the call when half A's charging dies, half A being the weaker one: least / middle of 4,960 cases, every third night hour of frost down to -10 °C in five cities, from the level of that hour and from 95%. "Leaky" = half as much heat lost again. All rows but the first have a tenth of the charge lost to cold.

| Case | **80%, in force** | **70%** | 65% | 60% |
| --- | --- | --- | --- | --- |
| Charging ends | 4.3 / 7.0 | **3.3 / 5.7** | 3.0 / 5.0 | 2.7 / 4.5 |
| Leaky house | 2.7 / 5.3 | **2.5 / 4.3** | 2.3 / 3.8 | 2.0 / 3.3 |
| Leaky, program dead: nothing is let go | 2.7 / 4.8 | **2.3 / 3.8** | 2.0 / 3.3 | 1.8 / 2.8 |
| Leaky, meter reads 10 points too high | 2.5 / 4.3 | **2.0 / 3.3** | 1.8 / 2.8 | 1.7 / 2.3 |
| Leaky, meter set to the size of a new battery | 2.7 / 4.5 | **2.0 / 3.2** | 1.7 / 2.5 | 1.3 / 2.0 |
| Leaky, program dead and meter 10 too high | 2.3 / 3.8 | **1.8 / 2.8** | 1.7 / 2.5 | 1.3 / 2.0 |

The hours run to 12%, where the inverters end. Until 20%, "everybody out", at least 1.5 h remain at 70% in each of these rows. Half B has at least 3.3 h. When half A is empty the garden unit on half B can still heat; this sum leaves that out.

**By hand:** half A at 70%, a tenth lost to cold: 11.8 kWh x 0.8 worn x 0.9 x (0.70 - 0.12) x 0.93 = 4.6 kWh. At 1.31 kW flat out ([wiring-plans.md](wiring-plans.md)) that is 3.5 h; with an evening's shower and lamps on top, the 3.2 h of the run fit.

## Why 70

- **60%, our first proposal, fell through with the separate reader:** with a dead program or a meter set wrong it goes under 2 h, down to 1.3.
- **65% is the next step down,** worth it once real nights have shown how tight the house is and how far the meters stray.
- **A second condition, "5 points lost within 30 minutes", was tried** in the program beside the mark. It finds a dead charger while the half is still well filled: the middle case gains up to 1.4 h, the worst 0.3 h at most. **It waits for a trial:** the biggest normal fall is 6.4 points on a good post without the help and 3.2 with it, in hourly means, so short draws could set it off. It would also need a latch that holds the call until the half is seen charging or somebody presses "seen"; today's program would drop a call from 88% as soon as the fall slows.

## What each owner would do after a yes

- **Control program:** the garden unit's help first; then `night_wake_shore` to 0.70, lower of both meters as now. Its fault cases again: none may turn silent. It also keeps comparing the charge meter with the battery's own reading, because on a weak post a half may miss "full", where the meter sets itself, for days (wiring's condition).
- **Wiring:** the relay to 70%, clearing at 75%. The green lamp would then light from 75% on a post, so the 90% at bedtime stays read by eye. **The size typed into each meter is the measured size of the worn, cold battery,** and is checked again each autumn.
- **Shared numbers, guides:** SYS-006, card 4 and [ICD-13](../../interfaces/ICD-13-cold-night-alarm.md) name 80% and change in the same step. ICD-13 also says a half on shore falls to 80% only when its charging has failed; wiring's count shows it also happens in plain frost.

## Unproven, and the reader

- Hourly means, ASSUMED house losses, no real meter read. **Trial before the change counts:** a week of frost nights with nobody aboard, both meters written down every minute.
- A separate reader (Claude) said "not yet" to the first version: eight findings, among them the dead program, the meter's wrong size and a price stated too small. All are worked in here. **This second version is read by its author only.**
