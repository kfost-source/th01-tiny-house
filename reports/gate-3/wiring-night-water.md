# Wiring: a night on battery, water past the lamp, the hob's button

> **Newer: [wiring-warm-trays.md](wiring-warm-trays.md)** (trays outdoors, mats at the dirty tanks, hob after an alarm, 94.4% at bedtime) wins where the two differ.

2026-12-26, on revision 24 of the shared numbers, in main with revision 25. Answers the points of the fourth reader on [one 24 V supply](wiring-one-supply.md) and wins over that page where the two differ. Sheets E1, E4, E5, E7 and E9 in `electronics/power/wiring/`, made from `electronics/power/wiring.yaml`. **Design stage: logic SIMULATED on the plan as written, watts mostly ASSUMED, trial on real parts still to come.**

**Result:**

1. **A night on battery at +10 °C fits again on paper, with 95% at bedtime.** Water valves, city water inlet and water lamp now rest by wire, and **server and dish have to be off.** Needed are 94.1%, so **only 7 W are left to spare** for the converters' own draw at rest, still to be read. Before, 102.2% would have been needed by the same count. Everybody still waits for the build, a trial and all other rules: the sleeping ban stands.
2. **The house valve opens only when the lamp says "lit".** The lamp burns only while water is wanted.
3. **One shorted diode ahead of the 24 V bar is harmless now:** two in a row for each supply.
4. **The voltage watch has a delay of 30 minutes,** so the dosing machine comes and goes twice an hour at most.
5. **After a blackout on one supply the starts come one after the other:** 26 A at most, 30 allowed for 5 s. It was 38.
6. **Button and timers of the hob are drawn.** An alarm now ends the request too, so the heating comes back by itself.
7. **Weight: about 1.3 kg more** (ASSUMED). The likely sum of 5,663 kg becomes about 5,664, under 5,670.

Still true: 26 broken alarm wires each take the heating of both units, on purpose. SAF-21 and SAF-22 stay unmet.

## 1. Water: valves and lamp

| Part | Awake, or asleep on a post | Asleep on battery |
| --- | --- | --- |
| Lamp UV-101, 28 W (line 915) | only while water is wanted, and 60 s longer | the same |
| House valve XV-102 (906) | only while water is wanted **and the lamp is lit** | the same |
| Main valve XV-101 (905), pump P-101 (911) | open; pump by its own pressure switch, once XV-101 stands open and the lamp is lit | **off** |
| Hot valves XV-105, XV-106 (907, 908) | open; **since 2026-12-27 shut until cold water is there, see [wiring-hot-lock.md](wiring-hot-lock.md)** | **off** until a tap opens |
| Top-ups of flush cup and feed tank, XV-103, XV-104 (909, 910) | by their floats | **off** |
| Inlet for city water, XV-IN (914), 10 W | open while the tank is not full, also without a hose | **off** |

- **"Water is wanted"** (lines 917, 918): a pressure switch behind XV-102 sees that a tap has opened, or a flow switch sees water flow. Then the lamp lights, its own light sensor says so, and only then XV-102 opens. After the last draw it all holds for 60 s, so that the pump fills the pressure tank again. The valve shuts first, the lamp 5 s later (line 919).
- **At night on battery a tap still gives what the pressure tank holds, 0.4 to 2 L,** past the lit lamp. The amount hangs on the pressure at bedtime: 1.6 L from pump stop to pump start, then what is left down to empty (CALCULATED). After two minutes under the switch's pressure all rests, so an empty tank or a stuck switch keeps nothing lit till morning. (A stuck or welded relay KDT, KDW or KDL, or a stuck timer PHT, still would: up to 38 W, more than the 7 W the night has to spare. The program sees it at lines 480 and 483.) Then only a glass kept ready, or the night switch on "awake". Hot water waits for the morning, and the flush cup is filled again only then.
- **The pump waits for the end switch of XV-101,** which needs up to 25 s. Else each morning could begin with a latched "low pressure" and a person at the reset.
- **With supply A lost there is no tap water at all,** day or night, until it is mended or the post feeds it.
- **A hole closed on the way:** with supply A lost the lamp was dark and XV-102 stood open, so the rest of the pressure tank could have passed it untreated. Now the valve is shut then.
- **A broken wire anywhere here shuts the water.** Awake, a stuck "wanted" lets the lamp and the valve run on; the program sees it (line 480). With the water chain latched the lamp rests too. A hob alarm shuts valve and pump, the lamp may burn on until the reset.

**What it leaves open**

- **A few millilitres pass the lamp in the second before it is lit,** from the pressure held in the pipe between XV-102 and the lamp (ASSUMED). A valve behind the lamp instead of ahead of it would end that: for the plumbing thread.
- **A light sensor that says "lit" for ever** still lets untreated water through (FM-W17). It can be found now: the lamp is dark at rest, so "lit" without wanted water means a stuck sensor or lamp relay (line 483). The program then shuts the taps over its own contact TAPS (906, 911); until it has that rule nobody looks. **UV-101 is two LED units, and the sensor has to prove both.** A contact UVOK.2 welded in line 906 stays unseen: tried twice a year, lamp unplugged, tap open, nothing may flow.
- **A house valve XV-102 stuck open** reported itself nowhere; since 2026-12-27 end switch ZS-102 lights the lamp by itself and tells the program ([wiring-hot-lock.md](wiring-hot-lock.md)). Before: With a dark lamp as the second fault the tank's content would pass untreated. Tried together with UVOK.2.
- **The post fails while people sleep on "post":** the night switch keeps its position, so valves and top-ups (about 26 W) go on from the battery, more than the night has to spare. Both green lamps go out, no siren sounds. The program has to wake people or turn to "battery"; until it does, this costs reserve unseen.
- **A dripping tap slower than the flow switch sees** makes lamp and valve come and go about once a minute.
- **The pressure switch** has to be set under the pump's start pressure, else "wanted" holds for ever. Pump and pressures are still to be chosen. One second of waiting at each tap is ASSUMED.
- **With XV-102 shut the heater's water expands into its own vessel only,** as with every hob alarm. Plumbing checks the vessel for it.

**The night sum** (`three_days.py`), corrected by the fourth reader: 60 W of relays, 19 W of fans at the bed, 18 W of gas fans with their converters (11 before), 5 W of the second fresh-air fan (missing before), valves and lamp off: 7.80 kWh, so 94.1%. A cold, aged half at 95% holds 7.91. **0.11 kWh are left, 7 W over the night,** for the converters' own draw at rest, still to be read, and for the taps. **That is less than such a converter may well take: whether 95% holds is open until its sheet is read.** Server and dish are outside the sum: the server alone, about 9 W, breaks it.

## 2. The two 24 V supplies

- **Diodes:** lines 112 and 139 have two in a row for each of the three supplies. One shorted diode changes nothing. The price is about 0.5 V, 2 W at night (CALCULATED from ASSUMED 4 A). **A sign for the first shorted one is a test point between the two,** measured twice a year with a meter's diode setting: it is hidden until then.
- **Set A to 25.2 V and B to 24.4 V** ahead of the diodes, 0.4 more than before, because two diodes and the wire take about 1.2 V. So the bar has about 23.2 V on B alone. The trial asks for more than 22.5 V there.
- **KVA** (line 140) lets go at once under 23.6 V and pulls in after 30 minutes over 24.2 V. The dosing machine rests at least that long. The program reads both watches (478, 479) and reports it. **KVB** (141) waits one minute.
- **Starts:** a new timer KLB (142) lets garden pumps and doorway fan in 15 s after supply B is back. The drinking pump waits for its lamp anyway, the flush pump a minute, the dosing machine half an hour. **The garden's feed pump has no line on the sheets yet; it belongs behind KLB too.**

| Which supply | Runs, A | With the largest start | First moment after a blackout | Seconds later |
| --- | --- | --- | --- | --- |
| A gone, B alone | 18.6 | 21.7 | 26.1 | 24.8 |
| B gone, A alone | 15.2 | 19.9 | 24.4 | 19.9 |
| A gone and KVA stuck in, two faults | 28.4, **too much** | 31.5 | 26.1 | 34.6 |
| Both well, A | 20.2, **at the limit** | 27.6 | 24.4 | 24.8 |
| Both well, B's own | 19.5 | 22.6 | 8.4 | 25.7 |
| Post alone | 8.9 | 9.4 | 17.8 | 8.9 |

Limit for each converter: 20 A for good, 30 A for 5 s. **So the post's supply has to give 15 A, and 22 A for a second.** Contactors are counted with 12 W more while they pull in (ASSUMED). The table holds for starts of a few seconds; a refrigerator that takes longer is still to be read.

- **Cable:** new line W10F in the list, converter to its branch fuses, **10 AWG,** 1 m, with a fuse of 25 A at the converter (line 110). **A converter that holds its current at 21 to 27 A blows such a fuse slowly or hardly at all,** so this piece runs short, in a sleeve, clear of metal.
- **Still open: a short in a large branch while one supply is alone.** The bar sags until the fuse blows; the fuses' curves are to be read at 21 A.

## 3. The hob's button, request and pause

- **START** gives two requests, KHQ1 and KHQ2 (lines 532, 533), one stops the rooms unit, one the garden unit. The hob needs both. **One press, one start:** relay KHR (531) wants the button let go first. A held or jammed button ends with the hour and starts nothing further, also when it was jammed during an alarm, at night, under a held END or before an hour timer has closed again: KHR wants the button let go **while** KHD is in, END is free and both hours are closed. A jam costs both units the hour and the 20 minutes of pause after it.
- **The wish for the cooker (ASK.B) no longer moves the hob.** Before, dropping and renewing it would have switched a left hob on again.
- **A request ends** by END, after an hour, by smoke, hob alarm or any gas alarm, by the night switch, by a blink of the 24 V or of panel B. Then the units may return without anybody pressing END. Before, a left request kept both units off.
- **The pause of 20 minutes** is two timers, KPT1 and KPT2 (534, 535). They pull in with the hob's power and let go late, also without supply. So a blink without cooking costs no heating. The program reads whether both are in while the hob heats (481). **A broken wire there, or a welded contact of KPT1 in line 513, takes the pause from one unit,** which could then start beside a hot hob. The weld stays unseen at line 481: tried twice a year. Timers of this kind with 20 minutes are still to be found; many end at 10.
- **Contacts of KHOB:** 3 mirror contacts and 4 plain ones now, was 11 mirror contacts. Two repeaters, KHX1 for the rooms unit and KHX2 for the garden unit, share nothing but the contactor. A dead repeater costs one unit. KFB needs 4 mirror contacts.
- **Still a bought part to choose:** the 5 minutes of the rooms unit (T5).
- **KHR stuck in, or a welded contact in line 531, and a jammed button together** would start the hob anew after every hour, so both units could stay off without end: found only by hand (482): hold START while the hob is on, KHR has to go out.
- **END stuck shut** leaves the hob on until the hour is over; night switch, main switch and hob alarm still end it.
- **KHX1 stuck in** lets the exchanger's frost heater run beside the hob, about 2.8 kW on panel B, until its breaker or the inverter stops it. **KHX2 stuck in** does it with the cooker socket. Tried twice a year.
- **Still open: a loose wire in line 502 or 505** cuts the hob without ending the request; when it touches again the hob is back, for the rest of the hour.
- **Still open:** the cooker socket comes back by itself after a reset. **With relay KHD stuck in, an alarm no longer ends the request:** after the reset the hob is on again. The program reads KHD (477), tried twice a year. A welded contact in line 530 does the same for its own danger, **without any jam:** KHA1 or KHA2 for that hob alarm, KNB for a blink of panel B, NLday.6 for the night switch. After the reset the hob is on again within the hour. So each alarm device is tried alone twice a year: hob on, alarm, reset, the hob has to stay off. **A welded KHD contact in line 531** and a button jammed during an alarm start the hob afterwards, and the hand test at line 482 cannot see it.
- **A START contact that flickers** counts as new presses.

**Tried:** every single fault, at rest, while cooking, at the change and after an alarm. At least one unit has power in the cold with every weld, stuck relay and sensor stuck on "well". Hob and unit together only with a welded main contact whose mirror contact lies (KRU in 514, KHOB in 520): a buying requirement, as before.

## Weight and power

| | kg, ASSUMED |
| --- | --- |
| Thirteen more relays and timers, counted | 0.85 |
| Pressure switch, flow switch | 0.2 |
| Diodes, fuses, button END, wires, less two timers counted before | 0.25 |
| **Together** | **1.3** |

221 relays and contactors (208). Power equipment 162.7 kg (161.8; switches, diodes and wires are outside that count). 73 W off the grid (70), 60 W at night on half A (58). Aged battery without heating: 51 h (55): 54 with the relays alone, 3 less with the gas fans at 18 W, the second fresh-air fan and the city water inlet by day, which the older sum had left out.

## For the others

- **Shared numbers:** 1.3 kg; 51 h; a decision (DEC-069 is the next free number); W10F; SYS-006 can say that valves and lamp have their contacts on the sheets; `NIGHT_SWITCH` in `software/server/may_we.py` stays off until this is built and tried.
- **Plumbing:** pressure switch and flow switch behind XV-102, pump's start pressure, heater's vessel with XV-102 shut, valve behind the lamp. The wait for the lamp at each tap.
- **Control program:** 95% at bedtime; server and dish off for a night on battery; the city water inlet open only with a hose and wanted; lines 478 to 483; "water wanted without end"; "no pause timer"; "light sensor dead", then taps shut; with KVA out look at the batch.
- **Handbook:** at night on battery 0.4 to 2 L of cold water, a full flush cup, a glass kept ready; END; twice a year: each supply off in turn, test points of the diodes, pause timers, KHD.
- **Parts list:** thirteen relays and timers, two switches, six more diodes, END button.

## Checks

- 1,742 single faults tried. The start lock's lines are as walked before: same fingerprint, 8d0f484bf57d36ea.
- **Three fresh separate readers (Claude), one after the other.** The first found eight points, by weight: an empty pressure tank would have kept lamp and valve on till morning, and the cooker's wish would have switched a left hob on again. The second checked those mends and found six smaller ones. The third read those six and found one dangerous hole: START jammed during an alarm switched the hob on once the alarm was over. Mended in line 531 as that reader proposed and tried it, with a test; the wider list of what stays open comes from that reading too. **A fourth fresh reader read that mend** before it went into main, in 47 sequences, with random relay order and all single faults: it holds for alarms, night, blinks and blackout. One way was left: END held, START jammed, END let go lit the hob; the same with an hour timer still open. Closed in line 531 as that reader proposed and tried it, with a test. The same reader found the night sum about 20 W too low and W10F missing in the printed cable list. These last mends are read by the shared numbers' thread only. **A licensed electrician still has to read all of it.**
- **Tests:** all files but the wiring tests, just before the third reader's mend: 2,600 passed, 7 skipped, 1 failed. The one that fails, `test_release_never_clears_the_read_only_mark_itself`, needs a user without root rights, which this cloud lacks. After the mend: wiring tests 175 passed, and the other test files that read wiring, pages or decisions ran again: 102 passed.
