# What the first fire simulations may change

Written 2026-12-25, **before any result was seen,** so that nobody fits the judgment to the outcome. Cases: `bed-fire.md`, section on FDS. Forecast: `sim/fire/fds_forecast.py`, CALCULATED. Not reviewed.

**The yardstick:** two people need 28 s (quick), 42 (middle) or 58 (slow) after the alarm until both heads are out of the bed windows (`bed-fire.md`, line 8). At the window their heads are 0.6 to 0.8 m above the bed space's floor. "Lost" is the first of: sight under 3 m, 60 °C, 1,400 ppm of carbon monoxide.

**Forecast,** seconds after the alarm until lost, windows shut, in brackets with smoke 0.2 m lower:

| Case | 0.3 m, lying | 0.6 m | 0.8 m |
| --- | --- | --- | --- |
| 1. Door shuts 10 s after the alarm | 82 (54) | 43 (43) | 43 (43) |
| 2. Door stays open | never (never) | never (never) | never (43) |
| 4. Hard start, door shuts | 56 (39) | 32 (22) | 22 (22) |
| 4a. Hard start, door open | never (never) | never (189) | 189 (22) |

**What each result changes,** at 0.6 m unless named:

1. **Case 1 between 35 and 55 s:** the hand sum holds. Nothing changes, and SAF-10 (180 s) stays not met.
2. **Case 1 under 35 s:** the sum is too hopeful. The 80 and 90% are withdrawn and counted again with the simulated smoke.
3. **Case 1 under 28 s:** even quick people are too late by the window with the door shut. The card's bed line and the self-shutting door both go back to a decision.
4. **Case 1 over 70 s:** the sum is too gloomy. Nothing is loosened before the 2.5 cm run agrees within 10 s.
5. **Case 2 lost before 58 s:** the open door does not help as claimed. The "96%" is withdrawn, and the shut door stays with less doubt.
6. **Case 1 under 28 s and case 2 over 58 s:** the simple door loses to one that decides by itself as soon as more than about 1 in 20 fires start in the bed (CALCULATED from DEC-046: 89 against 85% elsewhere, and about 20 against 95% in the bed, the 20 ASSUMED). DEC-046 is reopened.
7. **Smoke at 0.3 m before 28 s in case 1:** lying low gives no clean air. "Stay low" comes off the card.
8. **One window lost 15 s or more before the other:** the card says "the window away from the fire", not "your own".
9. **Doorway at 0.8 m still clear at 58 s while both windows are lost before 42:** the way by the door is counted again. It is not put on the card from a simulation alone.
10. **The alarm would ring later than 35 s after ignition** (forecast 23, with 10 s of delay in it)**:** all times shrink by the difference, and the alarm's place is looked at first.

**No result makes anything safe.** The simulation has no people, no opened window and one guessed fire. If the 5 cm and 2.5 cm runs differ by more than 10 s, neither is used.
