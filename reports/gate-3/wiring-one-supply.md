# Wiring: one 24 V supply, the welded hob contactor, the alarm batteries

2026-12-26, on revision 23 of the shared numbers, in main as [DEC-068](../../decisions/DEC-068.md) with revision 24. Answers the open points of [the page on full drains](wiring-frost-flap.md) and wins over it where the two differ. **[The page on the night and the water](wiring-night-water.md) is newer and wins over this one.** Sheets E1, E2, E4, E5 and E9 in `electronics/power/wiring/`, made from `electronics/power/wiring.yaml`. **Design stage: logic SIMULATED on the plan as written, loads CALCULATED from mostly ASSUMED watts, trial on real parts still to come.**

**Result:**

1. **One 24 V supply can now carry the house alone, on paper.** Larger converters of 20 A instead of 15.7. While supply A is gone the dosing machine rests by wire, while B is gone the flush pump does. Heating, garden pumps and refrigerator run on. **The moment when everything starts at once, after a blackout, is still open.**
2. **A welded hob contactor leaves the heating.** Hob and cooker socket are dead then, both climate units run. New too: after an alarm or a blink the hob stays off until somebody asks for it anew.
3. **The drain relays and cold relays are off the alarm batteries.** The 12 Ah battery is back at its about 20 hours.
4. **A hob alarm now shuts the water heater too,** over both its contactors. The alarm is two devices with one contact each; either one stops hob, cooker socket, water heater, drinking pump and house valve.
5. **Weight: about 0.6 kg more** (ASSUMED). The likely sum of 5,662 kg becomes about 5,663, under 5,670.

Still true: 26 broken wires in the gas, smoke, fire, parking and air alarms each take the heating of both units, on purpose. A dead gas, smoke, fire or parking contact and a dead air switch at one gas fan do the same, on purpose too. SAF-21 and SAF-22 stay unmet.

**Corrected by a fourth reader: a bedtime charge of 90% on battery is too low, also with the water valves shut.** With the fans that have to run at the bed it is 92.3%, so the rule asks **95%, with water valves and water lamp off for the night. As these sheets are drawn neither can be put off: then 100.4% would be needed. No night on battery passes until both have a contact.**

## 1. One 24 V supply

**The sum** (`one_supply()` in `wiring.py`, watts in the list `load24` of `wiring.yaml`): every machine runs at the same time in the coldest hour, and the largest single start comes on top. **Limit: 20 A for good, 30 A for 5 s.**

| Which supply | Runs, A | With the largest start, A | Every start in one moment, A | 20 A for good, 30 A for 5 s |
| --- | --- | --- | --- | --- |
| A gone, B alone, dosing machine rests | 18.5 | 21.6 | 38.1 | holds; every start at once: **too much** |
| B gone, A alone, flush pump rests | 15.1 | 19.7 | 31.3 | holds; every start at once: **too much** |
| Both well: A feeds the bar and its own machines | 20.0 | 27.5 | 43.7 | **at the limit,** nothing to spare |
| Both well: B's own machines, dosing at its peak | 19.5 | 22.6 | 30.3 | holds |
| Both batteries off, the post's own supply | 8.8 | 9.2 | 17.6 | needs its own size: 15 A, 360 W |

The old converter of 15.7 A was too small in four of these five lines or in their starts.

**Found on the way: supply A alone was too small as well,** because of the flush pump (5 A) and the drinking pump. The points handed over named only B.

**Still open: everything starts in one moment,** when a battery half or the post comes back after a blackout and the other supply is gone. The converter then holds its current at 21 to 27 A and the voltage sags until the starts are over; the contactors may let go and pull in again. **Next: starts one after the other,** by the program for pumps and dosing machine, by the refrigerator's own delay, and a trial.

**Also open: a short in a large branch while one supply is alone.** The converter gives 21 to 27 A, and a 7 or 10 A fuse needs a while to blow at that. Until then the bar sags and both units stand. The fuses' curves have to be read at 21 A before buying, else electronic fuses for those branches.

**At the limit in good times:** A reaches 20 A only while flush pump and drinking pump run together. If it sags then, B takes a share, but B itself stands at 19.5 A while the dosing machine is at its peak. All in one minute asks 39.5 of 40 A. The program therefore keeps the dosing machine from starting while the flush pump runs.

**Three ways compared:**

| Way | For | Against |
| --- | --- | --- |
| Keep 15.7 A, let machines rest by wire | No purchase changes | Dosing machine alone is too little. Garden pumps, refrigerator and flush pump would have to rest too |
| Two old converters side by side on each half | Same make, allowed by the maker | 3.2 kg more |
| **Converters of 20 A, and only dosing machine or flush pump rest** | **About the same weight;** 30 A for 5 s carries the starts | About $193 more for both |

**The converter:** [Mean Well DDR-480C-24](https://cdn.shopify.com/s/files/1/0562/7228/9881/files/DDR-480-spec.pdf): 33.6 to 67.2 V in, 20 A, 30 A for 5 s, then it holds the current at 105 to 135%, isolated, set from 24 to 28 V, 1.375 kg packed (SOURCED, read in a machine summary). [$277.52](https://www.trcelectronics.com/products/mean-well-ddr-480c-24) each; the old one costs $181.06. **Still to be read:** what it takes at rest, and how much it gives in the hottest power bay ([full load up to 55 °C](https://manuals.plus/m/cab2913ec916740cf880994818df09752a5e5db8e2ea317c2ccd94f40ca09645)).

**How the wire does it:**

- **Line 110:** fuse 20 A ahead of each converter, was 15.
- **Line 140:** a voltage watch KVA on supply A, in over 24.2 V, out under 23.6 V. Its contact sits in the dosing machine's line 425. Broken wire or dead relay: the dosing machine rests, all else runs. **The machine stops in the middle of a batch then** (M-05, M-08): the program reports it and a person looks before it goes on.
- **Line 141:** the same watch KVB on supply B, in over 23.4 V, out under 22.8. Its contact rests the flush pump (916). The toilet is then flushed by bucket.
- **Setting: A at 24.8 V, B at 24.0 V,** measured at the bar's diodes. Diodes share badly: the higher supply carries the whole bar. So A takes the bar in good times, and B has room for the dosing machine. Everything on the bar has to stay under 26 V.
- **A shorted diode ahead of the bar is still outside the plan** (fourth reader). It joins the two supplies: with B gone, A then feeds B's machines too, about 39 A on 20, and KVB sees 24.3 V and stays in. The bar sags and both units may stop. A hidden fault plus a lost supply; the trial twice a year finds it on that side. **Next: a sign for a shorted diode.** With A gone, KVA sees about 23.5 to 23.6 V against its 23.6: nothing to spare.
- **KVA may switch back and forth:** with both supplies overloaded it rests the dosing machine, the voltage recovers, the machine starts again. **Next: a delay of minutes, or a stop until a person looks.**
- **The wire from each converter to its branch fuses** has no line in the cable list. It carries 20 A for good and up to 27 A at the converter's limit: 12 AWG is too thin there, 10 AWG proposed.
- **Two faults together** (A gone and KVA stuck in) ask 28.3 A of B: too much while the dosing machine is at its peak. So both watches are tried twice a year: switch supply A off, the dosing machine has to stop; switch B off, the flush pump has to.
- **The post's own supply** (line 212) is 360 W now, fuse 5 A. It feeds the bar alone, without pumps and refrigerator.

## 2. The welded hob contactor

The hob always sat behind two contactors, its own (KHOB) and a shared one with the cooker socket (KFB). The climate units only looked at the first. Now:

- **The units ask that one of the two is proven open** (lines 507, 508, 510, 513). The hob has power only with both in.
- **KFB stays out while KHOB is in though nobody asked for the hob** (line 502). So a welded KHOB leaves the hob and the cooker socket dead and the units free.
- **A new relay, KHD (line 530), says whether the hob may be asked for at all.** It pulls in only while nobody asks and KHOB is open. An alarm, a hob alarm, a sleep position of the night switch, a blink of the 24 V bar or of the hob's own panel B, or a welded KHOB takes it out. It is a voltage watch that lets go under 21 V, so that a sag counts as a blink. **It has to let go faster than the contactors, also in a blink of milliseconds:** values ASSUMED, a trial has to show it. So:
  - **After a pan fire the reset alone leaves the hob dead.** The request has to be ended and made anew. Before, resetting the alarm would have switched the hob on again by itself.
  - **A welded KHOB keeps the hob dead until repair,** also when somebody asks for it; while the request lasts, both units stand (an hour at most).
  - **Any request stops both units, also one that cannot start the hob:** pressed at night, during an alarm, or left standing after one. Heating waits until END or up to an hour (A). Next: let KHD end the request.
  - **If KHD itself is stuck in, this protection is gone:** hob and alarm then behave as before, the hob alarm still cuts the hob. The program reads KHD (line 477), and it is tried twice a year: hob on, test the hob alarm, reset, the hob has to stay off.
- **It shows:** green lamps, cooker socket and the exchanger's frost heater stay off, and the program reads KHOB and KFB (lines 475, 476). **A welded KFB shows only there,** and only while neither hob nor cooker is wanted. So once a day the program takes back that wish and looks whether KFB opens. Welded, it has to be mended before cooking, because the second contactor is gone.
- **Request and 20-minute pause are two timers each now,** one for each climate unit; the hob needs both. One dead timer costs one unit, before it cost both. **Their common button is still one part: if a jammed button could hold both timers, both units would stand, heating too.** So it has to be one start for each press, a held button starts nothing further, and an END button sits beside it. Buying requirements, tried twice a year; button, END and timers are still to be drawn.
- **The 20 minutes after cooking** count from the moment the hob lost its power, by either contactor. After a power loss the timer has to say "over" at once unless the hob had run; else a blink in frost would cost 20 minutes of heating. **The pause timers, and the 5 minutes of the rooms unit (T5), are bought parts that are still to be chosen and drawn.** A pause timer that says "over" for ever lets one unit start beside a hob that is still hot.
- **Still open:**
  - **The cooker socket comes back by itself** after a reset, a blink or the night. Whoever resets after a fire pulls its plug first.
  - **Contacts of KHOB:** the plan asks 11 break contacts and 1 make of it, before 8 and 1. One contactor carries fewer. So a contact plan is needed, with separate repeaters for the two units; one shared repeater would bring the common fault back.
  - **Relay KNB stuck in** hides a blink of panel B: then the hob comes back by itself. Tried twice a year with panel B switched off.

**Tried:** with every welded contact, every stuck relay and every sensor that says "well" for ever, one at a time, at least one climate unit has power in the cold. Hob and units together: only if a main contact welds and its mirror contact lies, which the contactor's build has to exclude (mirror contacts by IEC 60947-4-1: a buying requirement for KHOB, KFB, KG1, KG2 and KRU).

## 3. Relays off the alarm batteries, hob alarm

- **Lines 524 to 527** hang on the shared 24 V bar now, where the units' contactors hang too, each with its own 1 A fuse. A crushed cable outdoors costs its own fuse only: the bar has 15 A ahead of it, and no smoke or gas way hangs on it. With both batteries off and the post on, they stay alive too, which the halves' own 12 V would have missed.
- **Flush pump:** it now looks at both ways of the water chain (916). With one of the two stuck it would have run on into a leak.
- **The price:** after a real failure of the whole bar in warm weather the units rest up to 30 minutes, because the slow relays start anew. In the cold they come back at once, the rooms unit after its own 5 minutes.
- **Hob alarm:** two devices of different make, one contact each, each in alarm until reset by hand. Relays KHA1 (line 528) and KHA2 (529) each cut hob, cooker socket, water heater, drinking pump and house valve. One dead device leaves the other, **if both stand where they see the pan.** No product is chosen.

## Weight and power

| | kg, ASSUMED |
| --- | --- |
| Six relays, counted | 0.4 |
| Two converters, one gives 1.4 instead of 1.6 | -0.4 |
| Second hob alarm | 0.3 |
| Contact blocks, wires, second timers, larger supply at the post | 0.3 |
| **Together** | **0.6** |

208 relays and contactors (201). Held in off the grid 70 W (66): the 74 W of `faults.md` less 4 W of the battery's own two cut-offs. At night 58 W can hang on half A (56): the 72 W there less what only half B feeds, cold relays added. Power equipment 161.8 kg (161.7; the hob alarm, blocks and wires are outside that count). Aged battery without heating: 55 h (56), **and 49 h as drawn, because the water lamp burns on without a contact.** The tie W03 is drawn nowhere and stays in the list for the fault sums only; its fuse there went from 100 to 110 A with the larger converter. Supply A carries the whole bar now, so half A empties faster than the even split in `three_days.py` says; the night sum already puts all of it on A.

**Bedtime on battery, corrected again** (`three_days.py`; the fourth reader found that bed fan, mixing fans and transfer fan, 19 W, and the water lamp, 28 W, were missing):

| 14 hours, forecast low +10 °C, half A cold and aged | Needs, kWh | Bedtime charge |
| --- | --- | --- |
| Water valves and water lamp off | 7.59 | 92.3% |
| Lamp on | 8.01 | 95.9% |
| Valves open | 8.12 | 96.8% |
| **Both on, as drawn today** | **8.54** | **100.4%: more than a full battery** |

A half at 90% holds 7.32, at 95% 7.91. **So the rule (SYS-006) now asks 95% on battery, and valves and lamp off.** The new converters' own draw at rest comes on top and is still to be read; 0.32 kWh are left for it, 23 W over the night.

**Neither can be put off on these sheets:** lines 905 to 908 and 915 have no contact for the program or the night switch. Next: a contact in each of the four valve lines, and for the lamp one that follows the water flow or the pump's own pressure switch, as its interface sheet asks. The drinking pump waits for the lamp to be lit, so the lamp has to come first.

## For the others

- **Shared numbers:** 0.6 kg; aged battery without heating 55 h; the bedtime mark (above, SYS-006); a decision number for "one 24 V supply carries the house, the dosing machine or the flush pump rests"; FM-P30 (sagging bar) and FM-W30 (heater off by wire) can say what is drawn now; the welded hob contactor comes off the list of what takes both units; W10 (fuse 20 A) and W11F carry the new amps.
- **Control program:** 95% at bedtime on battery instead of 90; shut the water valves and the water lamp for the night on battery once their contacts are drawn; starts one after the other after a blackout; report "supply A or B is gone", "dosing machine rests: look at the batch", "hob contactor welded", "shared hob contactor welded", "hob alarm" and which device, "flush pump rests". Ask for the hob only after the units are seen standing, and only on a new press: a request that is dropped and renewed by the program would switch the hob on again.
- **Parts list and cost:** E-05 becomes the new converter, about $193 more; KVA, KVB, KHD; second hob alarm; second timers.
- **Trial before use:** each 24 V supply switched off in turn while everything runs at night load: units, valves and fans have to run on, bar over 23 V, dosing machine off. Then a blackout with one supply only: which contactors chatter, for how long?
- **Owner's handbook:** after a hob alarm press END, then pull the cooker's plug, then reset (the socket is live again with the reset); bedtime mark. Both are in.

## Checks

- `tests/test_wiring.py`: 166 passed. Power, interfaces, requirements, links, shared numbers, handbook: 110 passed, 4 skipped. `requirements/trace.py`: "every link leads somewhere and every gap is listed".
- 1,652 single faults tried. The start lock's lines are as walked before: same fingerprint, 8d0f484bf57d36ea.
- **Three fresh separate readers (Claude), one after the other,** 26 points. The first brought down the load sum, the hob that came back with the reset and the bedtime sum; the second the ways around the new press; the third found no way for hob and units to run together beyond a welded main contact with a lying mirror contact. Its points were mended or named by the author only.
- **A fourth fresh reader read those mends** before they went into main: 166 wiring tests passed there, every single fault tried again. Found nothing new that takes both units, no way for the hob to come back without a new press beyond the ones named, and the bedtime sum too low. That sum, the wrong rule number, the cable list and the points above were mended by the shared numbers' thread and read by its author only. **A licensed electrician still has to read all of it.**
