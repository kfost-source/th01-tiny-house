# Faster filling at the start, and the last contacts

> 2026-12-29. Carries sections 3 and 4 of [quick-to-move-wiring.md](../gate-3/quick-to-move-wiring.md) into the sheets. **On paper; an electrician still has to judge it. Starting a battery half stays forbidden until the battery box's own proof (RUNS) is there and tried.** Data: `electronics/power/wiring.yaml`, lines 108, 113, 114, 118, 124, 125, 127, 128 and 948 to 957; places in `bay.yaml`.

## In short

1. **Both battery halves fill their capacitors together in about 3 minutes,** with a converter of 8 A each in place of 5.
2. **A filling that is still short of FULL after 4½ minutes ends by itself and locks the half** ([DEC-101](../../decisions/DEC-101.md)), by a clock in each of the two stop ways. Only the professional's key frees it. That finds faults that a longer filling would hide.
3. **Ten new lines** bring in the folded steps' latches, "step down and locked", the alarm boxes' word on heat, and a tilt alarm.
4. **Both converters have a place in the power bay,** room side, beside the solar controllers.
5. **Weight: 1.9 kg** (ASSUMED), 1.5 of them already named in the quick-to-move page. The relays take 0.7 W more, 11 Wh a night on battery; 48 of 77 Wh stay to spare, so the 95% at bedtime holds.
6. **A separate reader found eight weak points in the first version.** Seven are mended in the lines, one stays as a written rule (section 1).

## 1. The start, sheet E1

| | Before | Now |
| --- | --- | --- |
| Converter, line 108 | 5 A, fuse 10 A | 8 A, fuse 15 A (it draws about 10 from the battery), set to 58 V |
| Time to FULL from an empty row, 52 to 60 V | 4.3 to 5 minutes | **2.7 to 3.1 minutes,** 3.75 at most with a fifth more farad (CALCULATED) |
| No FULL | dark after 10 minutes (TF) | **dark and LOCKED after 4½ minutes (TQ)** |
| FULL in time | up to 10 minutes to press BOX | the same |

- **How the clock works:** TQ starts with the press, one clock for each stop way. It ends the filling unless our own cut-off has closed (KR1), and that closes only at FULL. It takes the permit in the same moment, so a second press finds nothing. One clock that sticks leaves the other to end the filling.
- **A low battery:** the converter goes to 58 V, the battery's highest. A second output of the voltage relay (VHI) switches it off as soon as the row stands half a volt over its own battery. Before, a battery at 48 V would have met a row at 57 and taken up to 350 A for a moment (reader's sum).
- **A cut-off or its repeater that sticks** would blind the clock. START now needs KR1 out, so either one is found at the next start: the button stays dead.
- **BOX needs both stop relays,** and so does the FULL lamp. If one way ends early, BOX is dead and the permit stays.
- **What it finds:** a dead short, and a fault that acts like a resistor surely from about 300 W (CALCULATED, first try, empty row, clock 5% exact, 8 A measured). Smaller ones stay hidden, as before.
- **The gap that stays, a written rule:** somebody switches off by hand halfway, then starts again. The row is part full, reaches FULL sooner and can hide a larger fault. **So after a filling stopped halfway, and after every OFF with a fault in mind: wait 45 minutes.** The row then stands under 10 V (CALCULATED). A contact "row empty" in the START line would force that wait after every OFF, also when the house needs its warmth and air back; so it is left out. **Later, as a second look:** the charge meter shows what a freshly started half draws before its loads come on.
- **The time is set on the bench.** If the converter gives under about 7.5 A, a good row can need more than the clock allows; then the time goes up and the limit with it.

**The start lock was searched again,** because its lines changed: every order of buttons, key, box, dangers and power, with all parts well and with every single fault, 12 dangers and places of the buttons. **Result: no way past the lock, 1.25 to 1.38 million states with all parts well, 290 single faults with 209 million states for each of the two full rows (SIMULATED, [the table](../../electronics/power/wiring/lock-walk.md)).** It takes for granted that the clocks of both ways end together; the reader let them end apart for nine faults and found no way past either.

## 2. New lines

| Line | What | Cut wire, shorted wire |
| --- | --- | --- |
| 948, 949 | `box_cool_1`, `box_cool_2`: the alarm box remembers no heat, gas, water or fire at the batteries. A relay in each box, kept on its own battery | both read "broken": no "all clear" |
| 950 | `tilt_ok`, to travel controller and panel | both read "broken": not ready |
| 951 | the four latches of the folded steps in a row, their part of the READY loop | cut: lamp in the cab dark. Shorted: the lamp could lie, and lines 952, 955 to 957 disagree with it |
| 952, 955, 956, 957 | one latch each, to travel controller and panel: home, out, cut or shorted, by two resistors at the switch. `yes` and `no` come from this one pair | both read "broken": not ready |
| 953, 954 | front and rear step fully down and locked | both read "loose": not ready for the night |

- **Still open:** the READY loop of the 12 other latches is drawn on no sheet; the contacts at the straps' travel places; humidity outdoors. The tilt alarm's type is still to be found, and so is a step switch at a fair price that takes salt spray at -30 °C.
- **The alarm box has to offer the relay for 948.** That is one more demand on the board that is bought or built.

## 3. Places

The larger converter is 186 x 130 x 70 mm (SOURCED, maker's sheet), too large for the old place. Two now stand at x 2,652 to 3,044, z 2,020 to 2,150, terminals downward, 40 mm free above and below; a test holds it. They work for about 3 minutes a start, so their warmth is small. CAD takes the new places from `bay.yaml`.

## 4. Asked of others

- **Guides:** START both halves together; wait for both FULL lamps, about 3 minutes; dark after 4½ minutes: locked, everybody away from the bay, professional. After a filling stopped halfway wait 45 minutes.
- **Control program:** names of section 2; a latch's `yes` and `no` come from one input that knows four states.
- **CAD:** converters' places. **Steps:** magnets on the bolts, switches on the house.

## 5. Unproven

The converter is made to hold a voltage; an empty row looks like a short to it at first. On a bench: does it push 8 A through the whole filling, how long does FULL take cold and warm, and do both clocks end a filling with a heater of 350 W at 57 V (or more) across the row.

## 6. For the failure table

Written by the wiring thread for the owner of the table; hazard and rule numbers are a proposal (HZ and SYS columns to be checked there).

```csv
FM-P40,power,"Filling of a battery half's capacitors after a filling that somebody stopped halfway (E1, lines 113, 114, clock TQ)",Finds a fault that eats several hundred watts: such a row is late and locks,"The second filling starts from a part full row, reaches FULL in time and hides the fault",START pressed again within 45 minutes of an OFF in the middle of a filling,"The half closes onto a hidden fault of several hundred watts, which goes on heating in the power bay or on the bus",4,2,4,"Nobody at the start; later the half's charge meter, if somebody reads it",The half's main fuse and the battery box's own limit against a short; heat switches of the power bay at 75 °C; smoke alarm,Other half,HZ-01,SYS-007,"Written rule: wait 45 minutes. Yearly on the bench or by the professional: a heater of 350 W at 57 V (or more) across the row, both clocks have to end the filling",ASSUMED; CALCULATED,yes,DEC-101; reports/gate-4/wiring-start-and-contacts.md
FM-P41,power,"Contacts of folded steps, latches, step down and tilt alarm (E4, lines 950 to 957)","Tell driver and people whether a step is home, down and locked, and whether the house stands level","A switch hangs on 'home', 'down' or 'level'","Dirt, ice, salt, bent magnet; a cut or shorted wire reads 'broken' instead","A step hangs loose on the road, or folds under a person; a slow tilt stays unnamed",4,2,2,The two latches of one step disagree; the eye on the walk round the house,Two bolts a step; a hand on every step on the walk round; the step's own lock,The rest of the READY row,HZ-75,SYS-019,"P-83, monthly",ASSUMED,yes,"reports/gate-4/wiring-start-and-contacts.md, section 2"
```

- **FM-P40 has no monthly test:** trying it means stopping a filling. The yearly try stands in its row.
- **FM-P41 takes P-83, monthly, 3 minutes:** house parked, step by step: open one latch at a time, the panel has to name that latch as "out"; lift the step a hand's width, "down and locked" has to go; then lean the tilt alarm on its bracket by hand, `tilt_ok` has to go.

**Weight in one figure: 0.4 kg on top of quick-to-move's list.** Of the 1.9 kg, 0.7 (filling) and 0.8 (step contacts) stand there already; new are tilt alarm, relays and rounding. The interrupter's 1.5 in that list is a third thing and stands in no sum of this branch.
