# From parked to Home mode in 20 minutes

> **On paper only. DO NOT BUILD FROM THIS.** Every minute here is ASSUMED. Nobody has done any step, and nothing is drawn. SYS-002 needs three timed trials by a real person. For the shorter gooseneck, which the owner chose on 2026-12-25.

**Question:** the brief wants one person to go from parked to Home mode in 20 minutes or less. Can the design be changed so that it works?

**Answer: no, with none of the changes found, and two people do not make it either.** Dry daylight, firm level ground, forecast gust below 15 m/s, no anchors needed before going in:

| Minutes, middle (8 out of 10) | **Today** | With F2, F4, F6, F7 (not adopted) | All changes (not adopted) |
| --- | --- | --- | --- |
| **One person, people may go in** | **42 (35 to 51)** | 37 (31 to 44) | 31 (26 to 36) |
| **One person, Home mode** | **76 (62 to 92)** | 61 (50 to 74) | 55 (45 to 67) |
| Two people, people may go in | **41 (34 to 49)** | 36 (30 to 43) | 30 (25 to 35) |
| Two people, Home mode | **64 (52 to 77)** | 52 (42 to 62) | 45 (38 to 55) |

- **The weight plan the owner chose on 2026-12-25** (belongings ride in the truck, house water is filled on arrival, the garden's storage tanks travel at 25 L with the roots wet) adds nothing before people may go in, and about 7 minutes before Home mode:

| From the weight plan | When | Minutes, one person (ASSUMED) |
| --- | --- | --- |
| Table, benches and cords out of the truck | before Home mode | 6 (3 to 11) |
| House water by hose, 200 L at 10 L a minute | hose off later the same day | 20, somebody there |
| Garden refill, 96 L at 5 L a minute | later the same day | 2 (1 to 4), then 19 with somebody in the house |
| 120 kg of belongings out of the truck, about eight trips | later the same day | 16 (9 to 28) |

- **The garden refill can wait until after Home mode.** The pumps feed the roots from the 25 L aboard, about a day's supply (garden study). If the pumps turn out not to work with tanks that low, the refill comes first: Home mode after about 81 minutes alone and 71 for two (one extra run, not in the tables). The top-up is plain water into 25 L of plant food, so the dosing machine must run before it starts.
- **Why not 20: a safety rule was missing from every earlier list.** After the truck engine has run at the house, it must be aired for 10 minutes and the carbon monoxide meter read before anyone goes in (SAF-23). With all changes the truck is away after about 11 minutes, so nobody sets foot inside before about 22. A second person cannot shorten that wait. **The older figures of 35 minutes today and 23 with fixes were too low.**
- **No safety step was dropped or moved later.** Every alarm and breaker is still tested after every move.

[Every step, who does what, every change with its source](../../sim/service/fast.md). Rebuild: `python sim/service/fast.py`.

## With wind and rain: anchors first

New anchor figures of the shell study (2026-12-25, CALCULATED there, **not reviewed yet, and SAF-17 is not changed to them yet**): no anchors as long as no thunderstorm is forecast and the forecast gust stays below 15 m/s on dry level or sloping ground, 12 on wet level ground, 10 on a wet slope, 7 to 9 on ice. Up to 22 m/s four anchors on dry ground, six on wet ground, slopes and ice. Above that: leave. An anchor takes about 20 minutes alone and 10 for two (ASSUMED there). Added here, ASSUMED: about 8 minutes alone for each pull test (14 kN for a minute, two opposite anchors against each other) and 6 minutes to fetch and stow the tools.

| Minutes, middle (8 out of 10), today's steps | People may go in | Home mode | Ready for the night |
| --- | --- | --- | --- |
| **Calm and dry, no anchors:** one person | 42 (35 to 51) | 76 (62 to 92) | 108 (92 to 130) |
| two people | 41 (34 to 49) | 64 (52 to 77) | 89 (80 to 103) |
| **Windy and dry, four anchors:** one person | 162 (125 to 211) | 195 (152 to 251) | 226 (184 to 285) |
| two people | 101 (80 to 129) | 123 (98 to 156) | 149 (125 to 181) |
| **Windy, wet ground, no rain, six anchors:** one person | 220 (169 to 290) | 253 (196 to 328) | 285 (229 to 364) |
| two people | 130 (102 to 168) | 153 (120 to 195) | 178 (148 to 220) |
| **Windy, rain after dark, six anchors** (the brief's own scenario): one person | 330 (254 to 434) | 380 (294 to 492) | 427 (334 to 546) |
| two people | 195 (152 to 251) | 229 (180 to 292) | 256 (205 to 323) |

The older plan, ten anchors every night, took 5.2 hours alone and 3.1 for two on a calm day. **That gain counts only once SAF-17 itself says that a calm night needs none.** A forecast can be wrong after dark: whoever goes to bed without anchors needs a warning that wakes them, and nobody has designed it. In wind and rain it is still hours, and people arriving late will be tempted to skip the anchors. **Until something faster is found: with wind in the forecast, arrive by day or sleep elsewhere.**

## What "Home mode" means

The brief: Arrival is "level, stabilize, deploy, check for leaks, connect, warm up"; Home is "full comfort and growing". Our SYS-002 stops the clock earlier, when people may go in, with power on, fresh air running and alarms tested. It puts tanks, leak check, hot water and ground panels on a second list. Both clocks are shown here, because the brief says Home mode.

| Before people may go in | Before Home mode | Before the night | Not needed for Home |
| --- | --- | --- | --- |
| Forecast gust, level on ramps, chocks, front legs locked, truck 10 m clear, fans on and **10 minutes of airing**, rear jacks, steps, meter below 9 ppm, every way out with its ladder, vents clear, alarms and breakers tested. **Anchors too, when ground or gust asks for them** | Table, benches and cords from the truck, hose on, leak test with somebody at the sinks, shore power if there is any, cupboards, drinking water in, dosing machine running | Neck prop if somebody sleeps over the pin, tank full, garden refilled, hose off, belongings from the truck, phone check, plan for heat or cold, emergency cards | Eight ground panels, outside screens |

- **No water source near by, no Home mode:** the house arrives without house water, except for the 12 L of sealed drinking water.
- **The clock counts people's work, not the machines' own time.** Hot water comes about 60 to 90 minutes after the heater starts. A cold house takes longer to warm; not studied here.
- **Leaving the ground panels for the next day needs a full battery on arrival.** The electrical study must confirm that for winter.
- The newest frame study leaves the house at road height with most of its weight on the tyres. So levelling is done with ramps or pads under the wheels, and the light rear jacks only steady it (SIMULATED there, not yet reviewed).

## The changes

Minutes saved for one person, until people may go in / until Home.

| Change | Saves | Weight, kg | Price, $ | Take it? |
| --- | --- | --- | --- | --- |
| F2 Arrival screen shows gust, slope and which wheel to raise | 2.4 / 2.4 | 6 | 150 | Yes |
| F4 Ladders that live at their windows | 3.3 / 3.2 | 4 | 300 | Yes |
| F6 Hose that clicks on, two separate shut-offs | 0 / 1.0 | 2 | 300 | Yes, for the second shut-off |
| F7 Shore lead on a reel, one bar per cupboard, garden valve | 0 / 7.6 | 8 | 850 | Yes |
| F5 One test panel for alarms, breakers beside it | 3.7 / 3.7 | 2 | 400 | **If a listed alarm is found that shows a dead one.** None found yet |
| F1 Front legs that lift by a button | 2.5 / 2.4 | 35 | 3,300 | No, too heavy for what it saves |
| F3 Cordless driver for the rear jacks | 0 / 0 | 4 | 400 | No, it only shortens work done while waiting for the airing |

**Together: about 20 kg and $1,600** (12 to 36 kg, $880 to $3,100). Nearly all ASSUMED.

**Not adopted (coordinator, 2026-12-25):** five minutes until people may go in do not justify 20 kg while the house is over its weight limit. They stay an option for later. Kept is only what weighs nothing: the breakers together in one panel, every alarm button within reach. **So the times that hold are those in the first column: 42 and 76 minutes alone.**

**Dropped:** automatic levelling with six legs (saves the ramps, about 3 minutes, but it lifts the wheels, which the frame does not allow, and the kit found is too weak); wide feet instead of anchors; testing alarms less often; going in before the airing is over.

**An electric truck would need no airing,** about 7 minutes less for one person. That is a fact about the rule, not a proposal.

## What to do with SYS-002

It stays **not met**, by our own wording and by the brief's. The 20 minutes come from the owner's brief, so only the owner can change them. Proposed to the requirements role, not applied: add the 10 minutes of airing and the meter reading to its list, and always report both clocks. A limit that three runs out of three would likely keep lies near the slow end: about 50 minutes until people may go in and 90 until Home.

## Checked, and what this does not cover

- **By hand:** the likely hands-on minutes before going in add up to 27.3 with the recommended changes. One person can use only part of the 10 minutes of airing and waits 7 to 8, which gives 33 to 35 against 37 from the draws. The draws are higher because a slow step loses more than a quick one wins.
- **Against camping owners' own reports:** most say 10 to 30 minutes for the basics ([one thread](https://community.goodsam.com/t5/travel-trailer-group/how-long-is-your-tear-down-setup-time/m-p/2323248), [another](https://www.forestriverforums.com/threads/set-up-time.145552/)). They are self-reported and do not mention our airing, tests or escape ladders.
- **A separate reviewer had 12 findings,** all acted on. The worst: the missing airing. Others: somebody was sent inside before the anchors were set in bad weather, the truck moved while someone worked at the house, a self-starting leak test with nobody watching, and changes counted that were not recommended. The corrected version, the weight plan's steps and the new anchor numbers were tested, not reviewed again.
- `tests/test_fast_setup.py` checks the order: airing, meter, legs, steps and (when needed) anchors before the first foot inside.
- **The handbook's arrival page has no line for the airing or the meter.** That must be added there.
- The raised bed has no second way out yet, so its ladder time is a placeholder.
- Not looked at: snow, children, pets, a person with less strength, a first-time user.

**Next:** the review of the shell study's anchor figures, then SAF-17. A timed trial of the outside steps on a rented trailer would replace the largest guesses (costs money, needs the owner's yes).
