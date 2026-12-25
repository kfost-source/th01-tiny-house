# Change-over switch of the room unit: rules for controls and electrical

**PROPOSAL, PROVISIONAL.** Tried in the digital twin only (`fixes.py`, `_change`, problems `halves`, `switch` and `heat`), corrected after a separate review. Nothing here is in the control code or in a drawing. Numbers are SIMULATED or ASSUMED; starting values may change on the bench.

**Aim:** the room unit runs from battery half A or B, whichever is fuller. The halves are **never** joined. **Only the room unit gets a switch.** What a second one for the garden machines would add stands in the report.

## Order of the rules. The first that applies wins

| No. | Rule | Value |
|---|---|---|
| 1 | **Hardware.** Three positions: A, off, B, and it passes through off. A and B together is impossible, whatever the software says | two contactors, locked mechanically |
| 2 | **Hardware.** On B, the hob has no power. The hob's lock reads its own contact on the switch, not the one the software uses | 2,200 W for each inverter |
| 3 | **By hand:** a knob A, off, B, automatic. By hand wins over rules 4 to 8, never over 1 and 2 | SYS-007 |
| 4 | **Alarm** for smoke, gas, refrigerant or carbon monoxide, or the controller is dead: the switch stays where it is. What stops the unit itself works in every position | |
| 5 | **A half without voltage at its inverter output is left at once and still to be chosen,** whatever its charge reading says and however short ago the last change was. Both without voltage: stay | not after 30 minutes, but at once |
| 6 | **Somebody wants to cook** (a button at the hob, or the meal hour) and the unit is on B: it goes to A at once, if A gives power and is above **25%**. The hob is released when the switch has left B. While someone cooks, nothing moves to B | |
| 7 | Going home: B at **40%** or less and A fuller: to A | 5 points under rule 8 |
| 8 | Fuller half: to the half that is at least **20 points** fuller **and** above **45%** | |

Rules 7 and 8 act at most once in **30 minutes**. Rules 5 and 6 do not wait.

**At every change** the control stops the unit first, moves the switch, and lets the unit rest **3 minutes** before it starts again (ASSUMED, the maker's own waiting time). This rest is planned: it does not count as "cooling late" (`cooling_late_s`, 200 s) unless it lasts longer than 5 minutes.

**If A is at 25% or less** at a meal, the hob stays refused as long as the unit is on B. The panel says so, with the way out: outside power, or the unit off by hand.

## What must follow the switch

These read a contact on the switch, not the command: staged shedding, "hours left", "not enough power to cool the house", the check of the voltage for the unit, and the rule that holds back the water heater while the unit works hard in heat. The present code reads half A for all of them. In the twin only the shedding and the water heater follow.

## When it sticks

| Fault | How it shows | What the control does |
|---|---|---|
| Does not move | Contact does not answer within 10 s, ASSUMED | No second try for an hour; three misses in a row: alarm "switch stuck, on half A or B". Every rule goes on with the half that the contact shows. Stuck on B: no hob, until someone turns the unit off by hand |
| Contact broken, or shows both or neither | Two contacts that disagree | Take the half whose measured load changes with the unit. Not clear: count the unit on the **emptier** half, so that shedding comes early. Rule 2 has its own contact and goes on working |
| Stuck between, no power | Unit asked for and not running | Same as a dead unit: "cooling lost" or "heating lost". In heat, people leave after 30 minutes or at 30 °C |

## To change in the control code

`hob_ok` in `logic.py` already refuses the hob while the unit is on B, so rule 6 only adds the move to A. New are: rules 5 to 8, the planned rest, and everything under "What must follow the switch".
