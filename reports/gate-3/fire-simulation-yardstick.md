# What the first fire simulations may change

**Outcome, 2026-12-25, 03:51 UTC: almost nothing, because the runs that could count are not coming.** The owner said no to the six small runs at 2.5 cm, and the bed fires at 5 cm are left out too. Only two bed fires at 10 cm run, and by the rule below they decide nothing, whatever they show.

- **The escape times at the bed stay hand calculations.** Bed door, emergency card and the 60 seconds are **still to be shown**. SYS-011 and SAF-10 stay unmet.
- **What would show it, proposed for the list of real tests:**
  1. **Burn test of the bed space** at a fire laboratory: a full-size box of 2.45 x 2.146 x 1.377 m with our wall lining, bed door, fan openings and the bedding we buy, with 0.6 m or more of the lower room. Fire on the bedding. Once with the door shutting 10 s after the alarm, once open, better twice each. Measured at 0.3, 0.6 and 0.8 m at both windows: sight, °C, carbon monoxide, heat, and when each alarm rings. It passes if both windows stay usable for longer than the slowest person of the trials needs. Price still to be found, nobody asked.
  2. **Escape trials** in the dark, from lying down to the road (PT-06, PT-30), with somebody weak and with one window blocked. They give the seconds people need, the burn gives the seconds they have. Neither is enough alone.
  3. A fire engineer judges both.

## First result, 2026-12-25, 05:00 UTC: door open, 10 cm, no verdict

**By the rule below this run decides nothing, and no share is changed.** SIMULATED with FDS by the CAD thread on the owner's computer; I have only the figures it passed on, not the files. First floor plan, bed door open the whole time, windows shut, one guessed fire. Alarm over the bed at 29 s after ignition: smoke at 19 s, 10 s of delay ASSUMED. A sensor in the rooms would see smoke at 67 s.

**Seconds after the alarm until the first limit (sight under 3 m or 60 °C):**

| Place | 0.3 m | 0.6 m | 0.8 m |
| --- | --- | --- | --- |
| Pillow, sun side | 47 | **31** | **31** |
| Pillow, far side | 115 | 68 | 60 |
| Window, sun side | 93 | 58 | **54** |
| Window, far side | 103 | 58 | **54** |
| Bed doorway | 105 | 59 | 59 |

Carbon monoxide passes 1,400 ppm at the sun-side pillow after 214 s at 0.6 and 0.8 m, after 245 s at 0.3 m; no figure for the other places was passed on. **Beside it: people need 28, 42 or 58 s** (quick, middle, slow) until both heads are out of the windows.

**What the figures say, statement by statement. Verdict in every line: none, the grid is too coarse.** "Against" and "with" only name the side on which the figure lies.

| Statement | This run |
| --- | --- |
| "With the door open the windows are never lost" (forecast, smooth smoke layer) | **Against:** lost after 54 to 58 s at 0.6 and 0.8 m. At 0.8 m that lies between the two forecasts (never, and 43 with smoke 0.2 m lower); at 0.3 and 0.6 m it is worse than both |
| "96% get out if the door stays open" (case 1a) | **Against.** By the windows alone quick and middle people fit; slow ones have nothing to spare at 0.6 m and are 4 s late at 0.8 m. **At the sun-side pillow the limit comes after 31 s:** whoever still sits there then is in it, and even the quick have only 3 s |
| "The shut door costs time in a bed fire" | Open until the run with the shut door is out |
| Alarm over the bed, not only in the rooms | With: the rooms see smoke 48 s later than the ceiling over the bed |
| Stay low | With: 39 to 49 s more at 0.3 than at 0.8 m at both windows and in the doorway, 55 at the far pillow, only 16 at the sun-side pillow. So: low, **and out at once;** low is no place to wait |
| Each by the own window (line 8) | Both windows go within 5 s of each other at 0.6 and 0.8 m, within 10 at 0.3 m; line 8 asks for 15 |
| Out by the bed door (line 9) | Doorway 59 s, windows 54; line 9 asks for windows lost before 42 |
| SAF-10, 180 s | Unmet, here either |

A sleeper on the sun side who sits up has about half a minute after the alarm in this run, and our people take 8 to 50 s to get moving. A coarse grid may have it wrong either way.

**Reviewed** by a separate reader (another Claude, not a fire engineer): all figures of the first table agreed; the pillow's limit, the comparison with the forecasts and the missing "no verdict" were corrected after it.

Everything below is kept as it was written, for whoever takes the simulations up again.

Written 2026-12-25, **before any result was seen,** so that nobody fits the judgment to the outcome. Cases: `bed-fire.md`, section on FDS. Forecast: `sim/fire/fds_forecast.py`, CALCULATED. Review still due.

**The yardstick:** two people need 28 s (quick), 42 (middle) or 58 (slow) after the alarm until both heads are out of the bed windows (`bed-fire.md`, line 8). At the window their heads are 0.6 to 0.8 m above the bed space's floor. "Lost" is the first of: sight under 3 m, 60 °C, 1,400 ppm of carbon monoxide.

**Forecast,** seconds after the alarm until lost, windows shut, in brackets with smoke 0.2 m lower:

| Case | 0.3 m, lying | 0.6 m | 0.8 m |
| --- | --- | --- | --- |
| 1. Door shuts 10 s after the alarm | 82 (54) | 43 (43) | 43 (43) |
| 2. Door stays open | never (never) | never (never) | never (43) |
| 4. Hard start, door shuts | 56 (39) | 32 (22) | 22 (22) |
| 4a. Hard start, door open | never (never) | never (189) | 189 (22) |

**What each result changes,** at 0.6 m unless named:

1. **Case 1 between 35 and 55 s:** the hand sum holds. Nothing changes, and SAF-10 (180 s) stays unmet.
2. **Case 1 under 35 s:** the sum is too hopeful. The 80 and 90% are withdrawn and counted again with the simulated smoke.
3. **Case 1 under 28 s:** even quick people are too late by the window with the door shut. The card's bed line and the self-shutting door both go back to a decision.
4. **Case 1 over 70 s:** the sum is too gloomy. Nothing is loosened before the 2.5 cm run agrees within 10 s (small model below).
5. **Case 2 lost before 58 s:** the open door does not help as claimed. The "96%" is withdrawn, and the shut door stays with less doubt.
6. **Case 1 under 28 s and case 2 over 58 s:** the simple door loses to one that decides by itself as soon as more than about 1 in 20 fires start in the bed (CALCULATED from DEC-046: 89 against 85% elsewhere, and about 20 against 95% in the bed, the 20 ASSUMED). DEC-046 is reopened.
7. **Smoke at 0.3 m before 28 s in case 1:** lying low gives no clean air. "Stay low" comes off the card.
8. **One window lost 15 s or more before the other:** the card says "the window away from the fire", not "your own".
9. **Doorway at 0.8 m still clear at 58 s while both windows are lost before 42:** the way by the door is counted again. It is not put on the card from a simulation alone.
10. **The alarm would ring later than 35 s after ignition** (forecast 23, with 10 s of delay in it)**:** all times shrink by the difference, and the alarm's place is looked at first.

**No result makes anything safe.** The simulation has no people, no opened window and one guessed fire. How fine the cells must be: next section, which replaces the older sentence here about 5 against 2.5 cm.

## Second result, 2026-12-25, 06:00 UTC: door shuts, 10 cm, no verdict

**By the rule above this run decides nothing either, and no share is changed.** SIMULATED with FDS by the CAD thread on the owner's computer, 300 s, first floor plan, windows shut; I have the figures only. Alarm at 29 s after ignition, as in the open run. **The door shut at about 34 s, not the planned 39: the model's switch answered a single one-second peak of smoke.**

**Seconds after the alarm until the first limit (sight under 3 m or 60 °C), next to the same figures from the open run.** Yardstick: two people need 28 s (quick), 42 (middle) or 58 (slow).

| Place | 0.3 m shut / open | 0.6 m shut / open | 0.8 m shut / open |
| --- | --- | --- | --- |
| Pillow, sun side | 49 / 47 | **45** / **31** | **45** / **31** |
| Pillow, far side | 67 / 115 | 60 / 68 | 58 / 60 |
| Window, sun side | 63 / 93 | **48** / 58 | **43** / **54** |
| Window, far side | 56 / 103 | **52** / 58 | **50** / **54** |
| Bed doorway | 57 / 105 | 53 / 59 | 53 / 59 |

Carbon monoxide stays under 1,400 ppm at every place for the whole 300 s, but the figure counts only to 189 s: after that the shut room starves the fire, which burns 20% under its planned heat.

**Does the shut door help or hurt in a bed fire? It hurts, and this run lies on that side.**

- **At both windows and in the doorway the shut door is worse,** by 4 to 11 seconds at head height and by 30 to 47 seconds lying down. The smoke stays in the bed space, which is what the hand sums said.
- **Only the pillow on the fire's side is better** with the door shut, 45 against 31 seconds, because the fire draws less air.
- **Both runs agree on the thing that matters most:** at head height both bed windows are lost before the slow person's 58 seconds, with the door shut by 10 to 15 seconds. And at 0.3 m the shut door still leaves 56 to 67 seconds, so lying low buys time only until one has to stand up at the window.
- The forecast for this case, 43 seconds at 0.6 m, is met at 48 and 52. **By line 1 of the yardstick that is "between 35 and 55 seconds: the hand sum holds."** Nothing is loosened; SAF-10 (180 s) and SYS-011 stay unmet.
- Lines 3, 6, 7, 8, 9 and 10 are not triggered: the windows go within 7 seconds of each other, the doorway is no better than the windows, smoke is late at 0.3 m, the alarm came at 29 seconds.

**So the door's rule does not change.** DEC-046 keeps it: the door shuts at every smoke alarm, because a fire in the bed is the one case where that costs, and most fires start elsewhere. What this run sharpens is the message on the card: **out at once, low on the way, nobody waits by a shut door.**

- **One line for controls:** in the model the door shut at 34 s because the switch answered one short peak. A real switch should want the smoke for a second or two; shutting early is good in every other fire and bad only here, so this is a note, not a change.
- **One line for the windows:** with the door shut the sun-side window is lost first at head height (43 s). The window light must be able to send both people to the far side. No change to the window itself.

**Still still to be shown:** all of it. Ten centimetre cells blur the thin smoke layer, two coarse runs can agree and both be wrong, there are no people in the model, nobody opens a window and the fire is guessed. The burn test and the escape trials above stay the only things that would show it. Review still due.

## How fine is fine enough: added 2026-12-25, 03:50 UTC

**Known at that moment:** the first bed fire (door open, 10 cm) had been running since 03:37 UTC, no result was out and none was seen here. The prepared cases have cells of 10 and 5 cm only. Hand sum: `sim/fire/fds_cells.py`. Review still due.

**Bed fires at 10 cm decide nothing, not even as a hint.** In the seconds that matter the fire is small: 8 to 19 kW in cases 1 and 2. It is then only 1.4 to 2.0 cells of 10 cm wide, 2.7 to 4.0 of 5 cm, 5.5 to 7.9 of 2.5 cm (its characteristic width D*, CALCULATED). About 4 is counted as coarse and 16 as fine (from memory of a US regulator's study, NUREG-1824, UNREAD). A pan fire of 300 kW is 5.9 cells wide at 10 cm: usable there.

**What 10 against 5 cm may say in a bed fire:**

| Outcome | What follows |
| --- | --- |
| They differ by more than 10 s, or lie on two sides of a limit above | Neither is used |
| They agree within 10 s and on the same side | A hint, never a proof, and only towards caution: a hopeful share can be marked "in doubt" or withdrawn (lines 2, 5). The earlier time counts |
| They agree and look better than the hand sum | Nothing changes |
| They agree and ask for a change of the card or the door (lines 3, 6 to 9) | Waits for 2.5 cm |

Two coarse runs can agree and both be wrong, because both blur the same thin smoke layer. Agreement on 0.3 against 0.6 m, or on which of two doors is better, is worth more than any single second.

**The small model at 2.5 cm: yes, it would do for cases 1 and 2, up to 90 s after ignition.**

- **Space:** the bed space, 2.45 x 2.146 x 1.377 m, and 0.6 m of the lower room behind the door with the same width and height. 9.0 m³, about 577,000 cells of 2.5 cm.
- **Edges:** walls, floor and ceiling as in the prepared case. The far side of the 0.6 m piece is open to air at 20 °C, without smoke. **The same fans, leaks and pressure openings as in the prepared case**; if it has none, a leak of 0.002 m² in the outer wall (ASSUMED), or the shut room's pressure is nonsense.
- **Fire, soot, measuring points:** as in case 1. The door shuts at a fixed 33 s after ignition (23 for the alarm, 10 for the door), so that all cell sizes get the same event. The alarm's own time is still written out.
- **Runs:** case 1 (shuts) and case 2 (open), each at 10, 5 and 2.5 cm: six runs, 90 s of fire each. That covers the slow person, 58 s after the alarm.
- **Test of the edges first:** the small model at 5 cm against the whole house at 5 cm. More than 5 s apart at 0.6 m: the edges are wrong and the small model is dropped. The open edge takes away smoke that would really come back, so it flatters case 2; case 1 depends on it only until the door shuts.
- **When it counts:** 5 and 2.5 cm agree within 10 s and on the same side of the limit. Then the 2.5 cm time is the result, for lines 1 to 9. Otherwise "not shown", and the hand sum stays with its doubts.
- **Run time, a guess:** about 6 to 20 hours for each 2.5 cm run on one core, under 2 for each at 5 cm, minutes at 10. **Together about 15 to 45 hours.** Scaled from "more than 5 days for the whole house at 2.5 cm", itself an estimate. Let it run 5 s of fire first and scale from that; over 40 hours for one run: stop.

**Which cases are worth 8 hours at 5 cm:** four, in this order.

1. **Case 1,** door shuts, and 2. **case 2,** door open. Without both no line above can be used.
3. **Case 4,** hard start with the door shut: the worst case we have. 4. **The same with the door open.** Here the fire is 4.3 to 6.5 cells wide at 5 cm, better than in case 1.

**All other bed fires stay at 10 cm** (door opened again, half blocked door, foot end). They show which run is worth refining, never a number for a page. **Kitchen fires near 300 kW may stay at 10 cm,** but wait for the new floor plan: with the old one their result is out of use before it exists. Small fires in the kitchen fall under the bed fire rule. After the first four, stop and judge before the computer goes on.
