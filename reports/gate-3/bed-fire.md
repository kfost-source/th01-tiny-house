# A fire that starts in the bed: how do two people get out?

**Result: probably through their own two windows, if the fire starts small and grows slowly. It is still to be proven, and SAF-10 is unmet.** The fire study called every way lost, by a blanket 1 m rule. With real distances, measured bedding fires and the heat along the way, the sum is less dark, but it leaves people behind.

- **With what is adopted today** both sleepers get out in time in 80% of our random mixes; with the cheap steps below in 90%. In about a third of the mixes the fire starts right against a sleeper. **If any touch of the flames counts as lost, only about 3 in 10 remain.**
- **Keep fast fires away from the bed.** No battery, charger, outlet, electric blanket, heater, candle or cigarette. A burning laptop burns skin half a metre away in 10 s, before anyone is awake.
- **New and important: the bed door that shuts itself harms in a bed fire.** It keeps the smoke in with the sleepers: 80% against 96% if it stayed open. In every other fire it is worth about 76 s. **The door was compared since, `bed-door.md` (DEC-046): it still shuts at every alarm,** because other fires are far more common.
- **In doubt since 2026-12-25: the 96% with an open door.** It rests on "with the door open the windows are never lost". A coarse simulation contradicts that: windows lost 54 to 58 s after the alarm, the sun-side pillow after 31 s when sitting up (`fire-simulation-yardstick.md`). No new share follows from it. It touches cases 1a and 8d and the last line of the table on door or window. **The run with the shut door has been read since: 48 to 52 s at a bed window, where this page has 114** ([fire model](../../sim/fire-model/README.md), SIMULATED, coarse, no second reader). The shorter time counts until somebody has checked.
- **All these shares hang on one smooth smoke layer.** If it hangs only 0.2 m lower, 80% falls to 53 and 90% to 76.
- **Unsolved:** the person on whom the fire starts, anybody who cannot move alone, and a fire that starts hard. A water spray over the bed may help them. It must be tested first.

This serves SAF-10, SAF-40 and SYS-011 for the shorter gooseneck, the trailer the owner chose on 2026-12-25. It is a hand sum: no fire program and no test was run. **Nothing here says that the bed is safe. A fire engineer must judge.** Times are CALCULATED by `sim/fire/bed_fire.py` from SOURCED and ASSUMED inputs in `sim/fire/bed_fire.yaml`, which lists every source by number (B1 to B20). Choice: DEC-038.

## Time left and time needed

Seconds after the alarm: middle, and in brackets the range that holds 8 of 10 mixes. "Left" ends at the first limit of SAF-10 (3 m of sight, 60 °C, 1,400 ppm) or a skin burn, for the first of the two. "Needed" is when the second person is out of the bed space; on the road about 8 s later. **Shares are shares of our guesses, not chances of survival.**

| Case | What | Left | Needed | Both out in time | If 1 m of sight is enough | Both out and never touched by flames, asleep included |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Foam mattress without barrier, as in the first study, no bed door | 54 (26 to 81) | 38 (28 to 55) | 86% | 86% | 18% |
| 1 | **As adopted today:** legal US mattress, ordinary bedding, bed door shuts itself, each by the own window | 114 (36 to 199) | 45 (32 to 62) | **80%** | 93% | 28% |
| 1a | 1, but the door stays open. **In doubt, see above** | 158 (83 to 230) | 45 (32 to 62) | **96%** | 96% | 35% |
| 1b | 1, but the fire starts hard | 61 (23 to 112) | 42 (30 to 60) | 63% | 76% | 16% |
| 2 | 1 with wool and cotton bedding | 146 (44 to 248) | 46 (32 to 63) | 87% | 95% | 34% |
| 3 | 1 with the alarm only in the next room | 75 (17 to 160) | 40 (28 to 60) | 65% | 79% | 15% |
| 3a | 1 with a light-scatter alarm alone over the bed | 68 (15 to 149) | 39 (28 to 59) | 66% | 76% | 16% |
| 4 | 1 with windows that open with one push | 116 (37 to 199) | 41 (28 to 58) | 85% | 94% | 30% |
| 4a | 1 with windows that swing open by themselves | 119 (39 to 199) | 38 (25 to 55) | 89% | 95% | 32% |
| 5 | 1, but both leave by the bed door | 51 (35 to 70) | 35 (22 to 52) | 91% | 97% | 29% |
| 7 | 1 with a water spray that reaches 7 fires in 10 | 266 (56 to 281) | 46 (32 to 63) | 94% | 95% | 38% |
| 8 | **2 and 4 together** | 148 (45 to 249) | 42 (28 to 58) | **90%** | 96% | 35% |
| 8d | 8, door stays open. **In doubt, see above** | 194 (101 to 265) | 42 (28 to 58) | **96%** | 96% | 38% |
| 8b | 8, but the fire starts hard | 66 (24 to 113) | 37 (26 to 56) | 71% | 82% | 19% |
| 9 | 8 with the spray | 262 (68 to 279) | 43 (29 to 59) | 97% | 97% | 41% |
| 9a | 9, but the fire starts hard | 275 (31 to 285) | 39 (26 to 58) | 82% | 86% | 28% |

- **SAF-10 is unmet.** It asks 180 s in every fire. The middle of case 8 is under that, and its slow tail far under. In 1 mix of 10 case 8 has only 1 s to spare or less.
- **What moves it most:** soot (much of it: 82% in case 8), a sleeper who needs more than 35 s to move (85%), a fire that grows twice as fast (82%), waking twice as slowly (74%).
- **The fire while people get out:** 1 to 4 kW at the alarm, 4 to 13 after 30 s, 7 to 20 after 45 s (case 1).

## Door or window?

**Still to be decided. The rule on the emergency card stays: out by your window.** My first version said "leave by the bed door". The separate reviewer showed that this hangs on one assumption.

| Share out in time | By the windows | By the bed door |
| --- | --- | --- |
| As counted (cases 1 and 5) | 80% | 91%, but with a middle of only 13 s to spare |
| Two people fill the doorway, so no smoke leaves past them | 80% | **72%** |
| The door takes 10 s longer to open | 80% | **75%** |
| Heads 0.2 m higher in the doorway | 80% | **73%** |
| The door never shuts in a bed fire. **In doubt, see above** | 96% | 97% |

- The door is the shorter way: 35 against 45 s. But it slides, must be found shut in the dark, and it is still to be shown that one hand opens it with 22 N.
- **The ladders are still to be settled.** The wall ends 0.7 m under the sill, so a stiff ladder on two hooks is proposed on `gate4/handbook-gooseneck` (`reports/gate-4/escape-ladders.md`, reviewed: 6.4 kg, about 8 kg a window with hooks and handles; both windows need one). We count 8 s for the climb down with a ladder already hanging. One that is thrown out first costs about 25 s.
- **If the window side burns, the door is the other way.** So it must open from the bed side in every state.

### What the bed windows must do

Conditions of this study for the window and latch design (`shades-and-shutters.md`, `latches-and-hinges.md`). Judgment, everything is still to be tried.

- **Not opened in sleep:** a flap that must be lifted before the bar can be pushed, both with one hand; it falls shut by itself and shows in the dark. 50 to 70 N at the bar, never above 89.
- **Not shaken open:** two latches or more, any one of which may fail, each with a second position about 8 mm further that holds the window if it slips, each reporting "fully shut" to the cab. No separate travel lock: a forgotten one would lock people in. An earlier wish of ours for a catch at 100 mm is dropped, because a window that flies so far at speed breaks it.
- **If bars stand before the glass** (proposed by the windows thread, against falling through broken glass; laminated toughened glass is still to be shown to hold a sleeper): somebody in smoke may push on a bar instead of the push bar. We count 3 to 10 s for that (ASSUMED). If it happens to one person in three, case 8 falls from 90 to 88% and a hard start from 71 to 67; if to everybody, to 86 and 59 (CALCULATED, same mixes, flap not counted). So the push bar must be the only thing that stands out, glows and feels different, with no bar over or beside it.
- **What it costs:** the flap about 2 s and the bar at the rear half of the window about 1 s more reach (both ASSUMED). Case 8 then falls from 90 to 88%, a hard start from 71 to 65%. Ten seconds would cost 9 and 24 points. **Heads stay at the front end:** the other way round is a longer way to the window.
- **The flap as drawn since** (`gate2/wind-on-glass` 425a2e2): the push bar is 326 x 60 mm and lies 38 mm deep behind it. We count about 2 s more for finding it, 5 in all: 86%, hard start 60%. **With a body lying on the flap it does not lift,** and the red loop needs 124 N against 89 allowed. Then the other person must pull the body away first, 5 to 15 s: 82 to 66%, in a hard start 47 to 11%, if it is possible at all. Seconds ASSUMED, shares CALCULATED with the same time added at both windows, nothing tried. **Alone in bed there is nobody to pull:** still to be solved.
- **The push bar as drawn since** (3633372) needs about 40 N in calm air, not our 50 to 70, so that it stays under 89 with a person leaning on it. Accepted: a sleeper's knee pushes harder than either, so the flap must keep it off, not the force. The red loop needs 72 N in the worst case, 102 with a worn liner: a yearly pull with a scale.
- **A grab handle inside at the hinge side:** the window swings away while somebody pushes over a 2.3 m drop.
- **No child sleeps in that bed for now.** No child is in our sums.
- **Still open:** one jammed latch keeps that window shut. Then both leave by the other one, 69 to 71 s after the alarm by the ladder study (`escape-ladder-design.md`, 54 with a window each, about 80 with a person who needs help). SYS-011 allows 60. Above about 18 m/s of wind on that side 89 N does not open it.

## The measures

Weight and price are extra to the six measures already adopted. "Not found": no price we trust.

| Measure | Gain, points of the mixes | Weight | Price | Water, power | Side effects and doubts |
| --- | --- | --- | --- | --- | --- |
| **A. No batteries, chargers, outlets, electric blankets or heaters at the bed** | Hard start against normal: 17 to 19 | 0 | 0 | 0 | People like a phone at the bed. Phones and laptops charge on a shelf at the entrance, beside the breaker panel, with an alarm over it |
| **B. Two alarms over the bed, one of each kind,** and the carbon monoxide alarm at the pillow | 14 to 15 against one late alarm | 0.4 kg | none found | own batteries | More false alarms from cooking are possible. Which sensor the adopted alarm has is still to be checked |
| **C. Wool and cotton bedding on a mattress that passes both US tests** | 7 | about 2 kg | about $1,780 as an example (B16, B17) | 0 | A wool mattress weighs 33 kg; compare with the bed line of the weight list. Wool smoulders too |
| **D. Windows that open with one push** | 5; by themselves at the alarm 9 | 1 kg | none found | 0 | Must stay shut on the road and in storms. Self-opening ones could draw smoke in when the fire is elsewhere. Still to be designed |
| **E. A bed door that stays open when the bed burns** | 16 | still unknown | none found | still unknown | A wrong guess leaves it open in a kitchen fire and costs about 76 s. Compared in `bed-door.md`: left unchosen |
| **F. Water spray over the whole bed** | 14 alone, 7 on top of C and D, 11 in a hard start; sight lost to the water itself is left out of the count | 7 kg | none found | 105 L always kept for 10 min at 2 mm/min; 204 W while it runs, about 2 W waiting | **Untested.** Wet bed, floor and wiring after a false alarm; frost; fires under the duvet or bed stay dry |
| G. Hand bottle, water mist, 2 L | Not counted | 3.9 kg | about $74 (B19) | 2 L | 15 s of water. Only for a very small fire, and only with the way out behind you |
| H. Automatic gas extinguisher | **Advise against** | about 11 kg | $1,850 to 2,050 (B20) | 0 | See below |

A to D weigh about 3.4 kg; with F 10.4 kg. **Order: A and B now, C when the bed is bought, D with the window design, E after a burn test, F only as a test project.**

### Bedding: what the tests say

- **The bedding, not the mattress, burns in the first minutes.** On mattresses with a barrier, ordinary bedclothes peaked at 145 kW after 180 s to 552 kW after 603 s (B1, B2). A mattress without one passed 2,000 kW after about 400 s (B1).
- **Thick synthetic comforters are the worst part.** On a twin bed: sheets and pillow 39 to 70 kW, with an acrylic blanket 95 to 97, with a comforter too 128 to 193, **all cotton 80 to 83, wool blanket under a heavy comforter 60 to 70** (B3). A latex pillow alone gave 101 to 126, a feather pillow 16.
- **Buy:** a mattress that passes 16 CFR 1633 (flame) and 1632 (cigarette), with a barrier of wool, or of silica rayon if wool is not possible. Cotton sheets, wool blanket or wool comforter, feather or fibre pillow. No latex or foam pillow, no foam topper, no acrylic.
- **Avoid:** halogenated, organophosphorus and nanoscale flame retardants. California limits them to 1,000 ppm in the foam of adult mattresses ([rule](https://www.bhgs.dca.ca.gov/forms_pubs/ab2998_faq.pdf)). Also antimony, found in some modacrylic barriers ([industry list](https://bhgs.dca.ca.gov/forms_pubs/2026_ispa_fr_fibers.pdf)), and loose glass fibre: it irritates eyes, skin and lungs, and labels do not always name it ([California health department](https://www.cdph.ca.gov/Programs/CCDPHP/DEODC/EHIB/Pages/EIS/Factsheet-on-Fiberglass-and-Mattresses.aspx)). Ask the maker in writing.
- How slowly wool bedding grows is still to be measured in any test we found; we took two thirds of ordinary (ASSUMED).

### Alarms: two kinds, for two fires

| Alarm in the burning bedroom of a full-size manufactured home (B5) | Light scatter | Ionization | Both in one unit |
| --- | --- | --- | --- |
| Flaming | 78 s | **37 s** | 104 s |
| Smouldering | **36 min** | 60 min | 57 min |

- **So two separate alarms, not one combined unit.** The combined ones of that test were slower. Newer ones may be better; no test read.
- **Smouldering kills sleepers without flames.** Turned to our 7.2 m³ and with no fresh air, three tests with cotton mattresses (B14) pass 1,400 ppm after 22, 37 and 53 minutes and the dose limit after 35, 51 and 64 (CALCULATED). **Even the light-scatter alarm can be too late.** With 10 L/s of fresh air: 33, 81 and 151 minutes to 1,400 ppm.
- **The carbon monoxide alarm at the pillow is therefore a condition, not an extra.** It would see 400 ppm after 12 to 50 minutes. Home alarms may wait 15 minutes more at that level (from memory of UL 2034, UNREAD), so one with a faster setting is needed.
- Place the smoke alarms on the ceiling over the middle of the bed, not in the air stream of the bed fan.

### Water: promising, still to be proven

- **For it:** in one Danish test a low-pressure spray (4 bar, 19.6 L/min) started 3 s after the smoke alarm and put a burning hospital bed out in 10 s with 3.3 L. The report names no damage to the dummy in it (B7).
- **Against it:** in four British tests the fire went out where the spray hit and burned on where it missed, 2 of 4 (B8). Sprinklers with less than 2 mm/min of water let 5 of 8 room fires grow again (B9).
- **Our house pump alone is too weak:** 1.1 mm/min over the bed space. A second pump of 20.8 L/min exists at 2.5 kg (B10). Ten minutes need 105 L of the 200 L tank, **which daily life could then no longer use.**
- High-pressure mist needs less water but takes the sight away at once ([CSTB](https://iwma.net/fileadmin/user_upload/IWMC_2011/CSTB_Lechene_IWMC_2011_paper.pdf)). Our sum counts no such loss for the coarse spray.

### Why no gas

- The clean agent FK-5-1-12 needs 4.6 kg here for 4.5% by volume; no effect on people was seen up to 10% (B11). **The gas itself is not the problem. What the flames make of it is:** hydrogen fluoride. 95 ppm for 10 minutes harms, 170 can kill (B13). Ours would be a 2 kW fire in 7.2 m³, twice the maker's own example of a fire found in time (B12).
- It leaves as soon as a door or window opens, and then the bed can light again. The units for sale wait for 79 °C (B20), long after sleepers must be gone.
- Powder and most aerosols are for places without people ([EPA list](https://19january2025snapshot.epa.gov/snap/substitutes-total-flooding-agents/index.html)).

## Conflicts with the other designs

- **A 1 kW shore heater inside the bed space** (planned for nights under -20 °C) starts fires where we want none, but keeps sleepers warm. Our advice: outside the bed door, warmth brought in as air. If that is too cold, nobody sleeps there on such nights. The coordinator has followed this; climate works it out.
- **SAF-14 and the self-closing bed door:** SAF-14 has been changed since and allows this one tight door. See `bed-door.md`.
- **SAF-40** asks for two ways that share nothing. For a bed fire all ways share the bed space.
- **The sliding door** lies on the bed side. A fire there presses it to its guides, which makes it harder to move.
- **The drinking tank** cannot both feed daily life and keep 105 L for a spray.

## Simulations first planned, now not coming

**The owner skipped the fine runs on 2026-12-25. The escape times at the bed stay hand calculations, still to be shown.** Two bed fires with 10 cm cells still run; they are too coarse to decide anything (`fire-simulation-yardstick.md`, which also describes the real test). The list stays for whoever takes it up:

1. **Base:** bed space 2.45 x 2.146 x 1.377 m joined to the lower room by the 0.508 m door. Fire on the mattress at the middle of the head half, 0.00293 kW/s² up to 525 kW, soot 0.038. Cells 5 cm, then 2.5 cm to check. Door shuts 10 s after the alarm.
2. **The same with the door open.** This tests the strongest claim: 80 against 96%.
3. The same with the door opened again for 10 s, once clear and once half blocked by a body.
4. Fire at the foot end; then growth 0.0117 (hard start).
5. Read at 0.3, 0.6 and 0.8 m above the deck, at both pillows, both windows and in the doorway: sight, °C, CO, kW/m². Also when a ceiling alarm would ring.
6. The sum fails if sight at a window drops under 3 m earlier than 36 s after the alarm.

**Then real trials without fire:** two people, dark, from lying down to the road, by window and by door; one-hand force on the shut door.

## Biggest weaknesses

- **People:** nobody has tried this way out. Waking is drawn from 8 to 50 s. Children, injured or drunk people are not in it.
- **The person beside the flames:** the sum lets pain wake a sleeper and gives 2 s to roll away. Burning nightclothes are left out of the count. "Out in time" can still mean burnt; the last column shows how much that hides.
- **Smoke:** one box with one smooth layer. Real smoke in so low a space is stirred by moving people.
- **Places** come from the draft of `gate2/interior-short`, commit b20e3fc.
- **Sources** were read through a page reader that summarises; the tables of B5 and B14 came out partly garbled. Check them against the originals before anyone buys or builds.
- **Checks:** the smoke layer agrees with the first study's program (66 and 66 s). In NIST's manufactured home, 84.7 m², flaming bedroom fires passed their limits 93 s after the alarm on average; our bare foam case has 54 s in a far smaller space.
- **Reviewed** by one separate reviewer, 10 findings, all acted on. The worst overturned the advice to leave by the bed door. A second review checked those corrections and cases 4a, 8d, 8e and 8f: they held, except that a spray that misses now stirs the smoke too. The layer height above was added because of it.
