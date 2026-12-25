# Change-over switch of the room unit: rules for controls and electrical

**PROPOSAL, PROVISIONAL.** Tried in the digital twin only (`fixes.py`, `_change`, problems `halves` and `switch`). Nothing here is in the control code or in a drawing. Numbers are SIMULATED or ASSUMED; starting values may change on the bench.

**Aim:** the room unit runs from battery half A or B, whichever is fuller. The halves are **never** joined. **Only the room unit gets a switch.** A second one for the garden machines was tried: it adds 4 points of time in the humidity band in Atlanta's spring and nothing in Phoenix or Denver.

| No. | Rule | Value |
|---|---|---|
| 1 | Three positions: A, off, B. It passes through off, and hardware, not software, makes A and B together impossible | two contactors, locked mechanically |
| 2 | It moves only while the unit is stopped. The unit's own waiting time before a restart applies | about 3 minutes, ASSUMED. Not in the runs, which switch without a stop |
| 3 | The unit goes to the other half when that half is at least **20 points** fuller **and** above **45%** | tried 8 and 20 points, 35 to 55% |
| 4 | On B it goes home to A when B falls to **40%**, however low A is | 5 points under rule 3 |
| 5 | At least **30 minutes** between two changes | tried 10, 30, 120 |
| 6 | **Inverter lock, in hardware as well:** on B, the unit pauses while the hob runs | 2,200 W for each inverter |
| 7 | Shedding, warnings and "hours left" follow the half that **really** feeds the unit. They read a contact on the switch, not the command | |
| 8 | Both halves flat, a controller dead, or an alarm for smoke, gas, refrigerant or carbon monoxide: the switch stays where it is. The stops of the unit itself work in both positions | |
| 9 | By hand: a knob A, off, B. By hand wins over rules 3 to 5, never over 1 and 6 | SYS-007 |

**When it sticks**

| Fault | How it shows | What the control does |
|---|---|---|
| Does not move | Contact does not answer the command within 10 s, ASSUMED | No second try for an hour; three misses in a row: alarm "switch stuck, on half A or B". Every rule goes on with the half that the contact shows |
| Contact broken, or shows both or neither | Two contacts that disagree | Take the half whose measured load changes with the unit. Not clear: count the unit on the **emptier** half, so that shedding comes early, and pause it with the hob |
| Stuck between, no power | Unit asked for and not running | Same as a dead unit: "cooling lost" or "heating lost". In heat, people leave after 30 minutes or at 30 °C |
