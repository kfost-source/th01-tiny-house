# Service jobs in 10 minutes (VT-19), set-up and pack-down by one person (VT-20)

> **On paper only.** Every minute here is ASSUMED. Nobody has done any of it, and neither trailer has a drawing. This is a walk-through of a list, not a test. SYS-002 needs three timed trials by a real person.

**Questions:** can the 20 commonest service jobs each be done within 10 minutes with common tools? Can one person set the house up in 20 minutes (SYS-002)?

**Answers**

- **Service: unmet.** Three of the 20 fit on paper, 11 cannot be shown because the part or its place is still to be drawn, and **six fail.**
- **Set-up: unmet, on either trailer.** Until people may enter: **35 minutes** gooseneck (31 to 39), **36** bumper-pull (32 to 40). Six cheap fixes bring it to 23 and 22, still over. **The whole Arrival list, as SYS-002 is written now, takes about 3.6 hours alone;** the six ground anchors are two of them.
- **Pack-down: about 3.4 hours,** 1.5 the day before and 1.9 on the day. No rule limits it.
- **The two trailers are equal** within what paper can tell: the gooseneck loses time on ladders, the bumper-pull on four corner jacks.

[Every job, step and minute](../../sim/service/results.md). Rebuild: `python sim/service/service.py`.

## VT-19: the six that fail

> **Newer, for the shorter gooseneck:** [service-access.md](service-access.md). The 11 minutes for the frost drain below leave out most of the water; about 38 is nearer. The ideas in the last column are replaced there.

| Job | Minutes | Why | What would help |
| --- | --- | --- | --- |
| Clean and calibrate the dosing machine | 240 | Its own routine takes half a day, and its design stays unchanged | Nothing here. **The 10 minutes cannot hold for this job** |
| Clean the roof panels | 25 | About 4 m up. Done from a platform beside the house, which must be fetched | All panels in one go, once or twice a year |
| Empty both dirty-water tanks | 13 | Two valves and a rinse | One shared connection, about 9 |
| Air filter of the garden unit | 12 | Behind and above the vines | Filter that slides out at the front or end |
| Fill plant food and acid | 11 | Goggles, tray, and the table in the way (gooseneck). The rinse water for the eyes is still to be built in | Bottles that change whole |
| Drain all water before frost | 11 | The single lever is planned, still to be drawn | One lever and a larger drain |

**What CAD should take from this:** the list in [service-access.md](service-access.md). The older list here put drinking water and garden filters behind one hatch and took the gas trough for the water drain; both were wrong.

**Rarer but worse:** a blown fuse in the power bay needs two people, an electrician, and a platform that does not travel with the house. Half the house is then out for hours or days. A battery pack or an inverter is never a job for the owner.

## VT-20: what is truly needed first

> **Newer:** [fast-setup.md](fast-setup.md). It adds the 10 minutes of airing after the truck engine (SAF-23), which this list missed, and keeps every alarm and breaker test. **The set-up minutes below are too low.**

| Before people may enter | Before sleeping | Next day, or when wanted |
| --- | --- | --- |
| **Wind and forecast looked at,** chocks, level, legs and jacks, steps, every way out open with its ladder, vents clear, alarms tried | Water in, leak test, **anchors**, shore power, latches off, plan for heat or cold | Eight ground panels, garden water, dosing machine, outside screens |

| Minutes, one person | Gooseneck today | Gooseneck with the fixes | Bumper-pull today | Bumper-pull with the fixes |
| --- | --- | --- | --- | --- |
| Until people may enter, calm day | 35 | 23 | 36 | 22 |
| Then, before sleeping | 146 | 66 | 144 | 64 |
| Next day | 38 | 29 | 38 | 29 |
| Enter within 20 minutes, share of draws | 0% | 6% | 0% | 16% |
| Until people may enter in rain, dark or wind: anchors first | 232 | 95 | 234 | 93 |

**The fixes, about 21 kg together (ASSUMED, not in any weight list):** levelling ramps, one cordless driver for jacks and anchors, ladders that stay fixed, linked alarms with one test button, hinged pairs of ground panels.

- **People may enter without anchors only by day, on dry level ground, under 15 m/s of wind, with somebody near** (the handbook's rule, provisional). In every other case the anchors come first, and entering takes hours.
- **Anchors decide the evening.** Two people take about an hour for six, so one person takes about two, if one can do it at all. A strong driver might cut that to 35 minutes. It must be tried in real ground, and the anchors are still to be designed. Arriving late and tired, people will skip them. That is a safety finding, not a comfort one.
- **Travelling with the battery full makes the ground panels a job for the next day.** The electrical work must confirm it for winter.
- **Fewer alarm tests change a rule** (SAF-41 and the monthly page of the handbook). The requirements role decides.

## Proposed wording for SYS-002 (not applied)

*One adult, alone, in 20 minutes or less from the truck stopped until people may enter: wind and forecast looked at, chocks, level, legs locked, steps, every way out open, vents clear, alarms tried. By day, dry, level, under 15 m/s; otherwise anchors come first and the time does not count. The rest of the Arrival list is done before anyone sleeps, anchors included, in 60 minutes or less.* Neither half is met today.

## Checked, and what this does not cover

- `tests/test_build_plan.py` checks that there are 20 jobs, that every failure has a reason, and that the tables are up to date.
- A separate reviewer found that entering before the anchors had no wind condition; it has one now.
- The ranges draw each step apart. If all guesses are too short together, the true time lies outside them.
- The jobs whose parts are still to be drawn may become failures once CAD exists.
- The layout work is writing its own set-up steps; they were not in the repository when this was made. Compare them when they arrive.
- Nothing left unlatched, the second half of VT-20: today only a paper list, with no lamp for a forgotten window or hatch.
- Still to be looked at: a person with less strength, wind while handling panels, snow, children or pets.

**Next:** put the access list into the CAD work; decide SYS-002; design the anchors and try one with a driver in real ground (needs the owner's yes, it costs money).
