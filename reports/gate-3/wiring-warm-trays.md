# Wiring: warm trays outdoors, mats at the dirty tanks, the hob after an alarm

**Newer: [wiring-hot-lock.md](wiring-hot-lock.md)** has the boxes' place over the rear door, two lockable switches, the cables' way, 92 W for each tray and an alarm for a tripped cut-out.

2026-12-26, on `gate3/meltwater-2`. Draws what [meltwater.md](meltwater.md) asks for and closes points left from [wiring-night-water.md](wiring-night-water.md); wins over both on the wiring where they differ. Sheets E2 to E5 and E8 in `electronics/power/wiring/`, made from `electronics/power/wiring.yaml`. **Design stage: logic SIMULATED on the plan as written, watts CALCULATED or ASSUMED, trial on real parts still to come.**

**Read by a third fresh reader (Claude) before it joined the main design, 2026-12-27: it may join as provisional, building waits.** With all relays, 5 mA switches, breakers and wet cables the reader found no single fault that takes both units, with one exception: **the box at the rear wall itself.** The post and an inverter never meet; 492 and 914 are sound; the hob stays off after five more kinds of alarm. The mends below are made by the person who collected it and read by nobody else yet.

**Result:**

1. **Both warm trays are drawn.** The lower one is live whenever either climate unit runs, from battery A, battery B or the post. A wet cable costs its tray and leaves the heating.
2. **The dirty tanks had no warmer on the sheets, front and rear.** Now each has two mats, one a battery half.
3. **The hob stays off after an alarm, with any single stuck contact or relay in its request.** One buying requirement stays: a welded main contact has to show itself.
4. **26 alarm wires still take both climate units, on purpose.** Sharing them out would cost about 3 kg, and there is no room.
5. **The converters' draw at rest is still open:** the maker's sheet leaves it out. The night on battery fits as long as converter and battery box together lose 32 W or less.
6. **All five wires the control program asks for are drawn.**
7. **Weight: 3.0 kg more** (ASSUMED), 1.0 of it from the third reader: metal round both feeds, four switches and a wet-proof box. The sum stands in [the weight report](../gate-1/gooseneck-weight.md).

SAF-21, SAF-22 and SYS-006 stay unmet. The bans on sleeping aboard and on starting a battery half stay, and so does climate's rule: nobody stays aboard when 3 °C or colder is measured or forecast before the next morning, until the trays have passed a cold test.

## 1. Warm trays

| Line | What | Watts |
| --- | --- | --- |
| 546 | Upper tray with its boot, live with the garden unit | 102 |
| 542 to 545 | Lower tray with the spout through the wall: from the garden unit's line, else from the rooms unit's line | 84 |

- **All of it sits in one place at the rear wall, in two closed boxes or one with a full wall between its halves, each half with its own cable glands.** Both units' feeds end there ahead of their 5 mA switches, so **one box burnt or full of water would take both units and both trays;** the single faults of `wiring.py` try wires and parts, the box is missing among them. KYR sits in the garden unit's half, and one short cable leads across to the rooms unit's. **Until that is drawn, this is one single part both units hang on (SAF-21, SAF-22).** The two units' own lines come there anyway. So no new cable runs through the house, and gas, smoke, road and hob stop the trays with the units.
- **The units' 5 mA switches move into that box** (540, 541). Both trays are tapped ahead of them, each behind a 5 A fuse, and each has a 5 mA switch of its own. That holds on the post direct as well.
- **Danger for whoever works there: a tray stays live with its unit's service switch off,** and the lower one can be fed by the other unit's line. So the place gets a switch that opens both feeds with all poles and can be locked, and a label: "Trays and units have two feeds. Open the rear switch, lock it, then test." Both still to be drawn.
- **One relay, KYR, picks the source.** It has two change-over poles, live and neutral, so the two batteries stay apart. **Buying requirement: a true change-over whose poles are linked mechanically,** or one welded contact could join both inverters. The garden unit's line comes first, because half A is the short one at night.
- **What parts have to do:** 5 mA switches that stay in when their power goes away, for they sit behind contactors; a feed to the box in earthed metal (**an inverter gives about 46 A into a short, reader's sum, which may trip a 20 A breaker slowly: ask the electrician about a delayed earth-fault switch at the panel**); all of it for -35 °C if the box hangs outdoors. An electrician still has to judge the move. The box's place is for CAD.
- **While the hob cooks and for 20 minutes after, both trays rest.** The units melt nothing then. A film of water may freeze and thaws again, ASSUMED harmless.
- **With half A dead, turning the knob to B is a hand's work:** the garden unit has to be off first. Until then the garden unit keeps the lower tray warm.

**Alarm, by board 1 without the program** (814 to 817): each tray has its own loop, and it counts only while its unit's contactors are in and the panel behind them has voltage. Cold for 45 minutes, or water at the notch: a chirp and "look at the rear steps, grit them; mend it, or leave the same day while the way is dry". That is climate's rule, unchanged. The program reads the same (484, 485). A stuck KYR or a dead line 544 shows only once the garden unit rests, and then this alarm calls. **A broken wire 816 or 817 makes board 1 silent about a cold tray;** the program still sees it over 484 and 485. Try all of it twice a year.

**Load:** half B in frost runs 2,396 W of 2,400, with frost heater, garden unit and both trays. A cold start adds up to 370 W for some minutes. The frost heater runs on the 30 A post only, where the post carries part of it. **On battery alone the frost heater is off and B runs about 1,400 W.**

## 2. Mats at the dirty tanks

- **Checked:** the sheets warmed the battery only. The cable list named "frost heaters", and no line led to a tank.
- **Now** (316 to 319): rear tank 2 x 60 W, front tank 2 x 80 W, on the 48 V of each half. The rear tank loses 1.8 W for each degree, the front one 2.4 (CALCULATED, `water/plumbing/freeze.py`). **One mat alone holds 5 °C down to -28 °C in still air.** Wind, hangers and valve are left out, so a trial decides.
- **Half B's mats hold 5 to 8 °C, half A's step in under 3,** because half A has nothing to spare at night. So a tank between 2 and 5 °C says that the first mat is dead. The second is tried by hand before winter.
- Each mat has a thermostat, a cut-out at 60 °C reset by hand (45 before: a hot summer could have tripped it unseen) and a heat fuse of its own of about 80 °C, both ASSUMED. Battery gas cuts them. **With a flat battery that the post may charge they run; without a post they rest.** Two gaps: cells too cold to charge and flat as well leave the mats off beside a live post; and a post contactor that is in while the charger is dead lets 140 W run on from the flat half until its box opens. The tank alarm calls in the first case.
- **Both batteries off:** at -5 °C a full rear tank reaches 0 °C after 13 hours, a third full after 4, starting at 2 °C. A contact at 2 °C in each tank calls over board 1: "empty the dirty tanks" (818). A press quiets it.

## 3. The hob after an alarm

- **Before:** a stuck contact in line 530, or relay KHD stuck, kept the request alive, and the reset brought the hob back.
- **Now** requests 1 and 2 (532, 533) read alarm, hob alarm and night switch by contacts of their own, and they hold each other: one gone, both gone. Tried with all 1,846 single faults, five kinds of alarm, before and during cooking.
- **Left:** a welded main contact in 520 whose mirror contact lies (the buying requirement as before), and a dead sensor, which gives no alarm at all.
- **A stuck START contact** keeps one climate unit off; the other heats on. Lines 490 and 491 show it to the program.
- **A stuck contactor of the garden unit** (KG1 or KG2) holds the hob back, as it should. The press on START then rests both units until END or until the hour is over. The program sees both requests without a hob and says "press END".
- Still open from before: a loose wire in 502 or 505 brings the hob back within its hour; the cooker socket comes back after a reset.

## 4. The 26 alarm wires

**Newer, 2026-12-28:** they become twin wires, [wiring-last-points.md](wiring-last-points.md), section 1.

Each belongs to the watch for smoke, gas, fire outside, parking or air at the gas fans. A broken wire counts as the alarm, so both units stop.

| Way | What it gives | Costs | Verdict |
| --- | --- | --- | --- |
| **A. Leave it** | Danger always wins | Heating of both units, until mended | **chosen for now** |
| B. Rooms unit on way 1, garden unit on way 2 | One wire costs one unit | One stuck relay or blind detector lets a unit run on in smoke or gas | out |
| C. Three ways, two of three decide | One wire costs nothing, one stuck part hides nothing | A third set of detectors and about 15 relays, about 3 kg | the real cure; **there is no weight for it** |
| D. Bridge a broken wire by hand | Heat at once | Nobody can tell a broken wire from a true alarm | forbidden |

**How long the house stays above 5 °C then,** from 18 °C: about 6 hours at -5 outdoors, 3 at -20 (CALCULATED, heat loss and store ASSUMED as in `freeze.py`, the garden's water left out). The boards sound at once. Both units dead means leave, as the rules say already. The frost valves empty the pipes without power.

## 5. The converters' draw at rest

**Newer, 2026-12-28:** 28 W of 32 with the battery box, [wiring-last-points.md](wiring-last-points.md), section 2.

- **The maker's public sheet for the DDR-480C-24 gives no value for it.** It gives 91% at full load. A test report of the maker exists on its Indian site; that site could not be opened from here.
- For comparison: Victron states under 80 mA, about 4 W, for its 48/24 V converters of up to 380 W (S, [sheet](https://ussolarsupplier.com/cdn/shop/files/SPEC_ORI124838120_USSS.pdf)).
- **What the night can bear** (CALCULATED): the sum already holds 14 W of loss at 158 W of load, 13 W at rest on half A (the 15 W of the standby line, less about 1.3 for the battery itself), and 5 W are left over. **So converter and battery box together may lose 32 W.** A converter of 90% at a third of its load takes 17, which leaves 15 for the box. **Two readings settle it: the converter at 160 W, and the battery's box at rest.**

**The night sum with this round:** relays on half A 62 W instead of 60, so 7.83 kWh and **94.4% of the 95% asked,** 5 W to spare (7 before). At +10 °C trays and mats are off.

## 6. Power in frost

| Average January day | Trays and tanks, kWh a day | Aged battery with heating lasts |
| --- | --- | --- |
| Denver, -1 °C | 2.1 | 24 h, was 29 |
| Minneapolis, -9 °C | 4.8 | 16 h, was 21 |

CALCULATED in `three_days.py`. The older heating sum may already hold a part of the tanks' share. Trays held at 3 to 6 °C need more than the +2 °C that climate's page counts: 2.3 kWh a day at -5 instead of 1.7.

**24 V:** the heating cable of line 458 is off the bar, which gives 1 A back.

| Which supply | Runs, A | Largest start | First moment after a blackout | Seconds later |
| --- | --- | --- | --- | --- |
| A gone, B alone | 17.6 | 20.7 | 25.1 | 23.8 |
| B gone, A alone | 14.2 | 18.9 | 23.4 | 18.9 |
| A gone and KVA stuck in, two faults | 27.4, **too much** | 30.5 | 25.1 | 33.6 |
| Both well, A | 19.2 | 26.6 | 23.4 | 23.8 |
| Both well, B's own | 19.5 | 22.6 | 8.4 | 25.7 |
| Post alone | 7.9 | 8.3 | 16.8 | 7.9 |

## 7. Five wires for the control program (its sixth round, `gate3/controls-6`)

| Line | Signal | Closed means |
| --- | --- | --- |
| 486 | `garden_unit_cools`, own thermometer on the garden unit's indoor coil | it cools; a broken wire reads "heats" |
| 487 | `garden_fan_turns`, speed signal of all three garden fans | all three turn; a broken wire reads "stands" |
| 488, 492 | `btn_seen`, contact blocks of the SEEN button, to climate and garden controller | pressed now |
| 914 | `fill`, the program's contact at the city water inlet | let water in; a dead program leaves the valve shut |
| 493 | `gu_c`, the garden unit's set temperature with its mode, by a sender as its remote does | a message, no contact; dead, the unit keeps its last setting |

**For the control program:** two places in `logic.py` of its sixth round still read `btn_seen` as a lasting contact (`waking`, climate and panel), so a stuck button ended the waking at once. **Mended in its seventh round:** the press counts, and a stuck or dead button is named.

## Weight and power

| | kg, ASSUMED |
| --- | --- |
| Eight more small relays | 0.55 |
| Box at the rear wall, two 5 mA switches, fuses, short wires: 0.95, less the 0.35 climate has booked | 0.6 |
| Tank wires 0.5, thermostats, cut-outs, fuses, contacts 0.2 | 0.7 |
| Signal and alarm wires | 0.15 |
| Third reader: earthed metal round both feeds 0.5, the four switches and a wet-proof box 0.5 | 1.0 |
| **Together** | **3.0** |

The mats themselves belong to the 12 kg of "heated covers of both dirty tanks" that the weight list holds already (`water/plumbing/tank_sizes.py`).

**Shared numbers books 3.0 here and 3.5 for climate (revision 27, [DEC-072](../../decisions/DEC-072.md)).** The leads of the loose ground panels bring almost nothing: cord 7.5 and leads about 6 stand in the list, and the owner's plan already takes 5 off by shorter runs and 8 into the truck.

229 relays and contactors (221). Power equipment 163.2 kg (162.7). Relays off the grid 73 W; the third reader's count of all coils finds 2.7 W more than before, about 0.07 kWh a day.

## For the others

- **Shared numbers:** done, revision 27; bedtime 94.4%; [DEC-071](../../decisions/DEC-071.md); FM-W22 has its mats now, FM-C36 its two trays.
- **Climate:** the tray supply as drawn here; energy with the thermostat's 3 to 6 °C; **a backwater valve that leaks or sticks open is missing in the failure table:** with the drain blocked, sink water could then reach the notch at 285 and spill at the rear door.
- **CAD:** box at the rear wall; mats and thermostats at both tanks.
- **Control program:** lines 484 to 493; a cold tray counts only after 45 minutes of its unit's power; `btn_seen` by the press; both hob requests in without a hob: "press END"; line 458 and ASK.THAW are gone.
- **Handbook:** twice a year the garden unit off in frost, lower tray still warm; before winter the second mats; the words of board 1.
- **Parts list:** relay KYR, six small relays, box, four 5 mA switches, four mats with thermostats.

## Checks

- 1,846 single faults tried. The start lock's lines are as walked before: same fingerprint, 8d0f484bf57d36ea.
- **A fresh separate reader (Claude)** confirmed the lower tray's supply as drawn and found nine points. The heaviest: one alarm loop for both trays chirped all night beside a resting unit and hid a dead lower tray. **A second fresh reader** read those mends and found seven more, by weight: words milder than climate's rule, mats that lean on the tight half A, an alarm that followed coils instead of voltage. All are worked in or named; these last mends are read by their author only. **A licensed electrician still has to read all of it.**
- **Tests,** whole suite in four parts on this state: 2,918 passed (185 of them wiring), 7 skipped, 1 failed. The one that fails, `test_release_never_clears_the_read_only_mark_itself`, needs a user without root rights, which this cloud lacks.
