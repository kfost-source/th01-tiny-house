# Leaving in about an hour and a half: the four answers from wiring

> 2026-12-29. For [quick-to-move-30.md](../gate-4/quick-to-move-30.md) and its [briefs](../gate-4/quick-to-move-briefs.md). **On paper, design stage. Sums CALCULATED on ASSUMED resistances** (`electronics/power/quick_live.py`, results in `quick_live.md`). Every rule in force stays in force; what an electrician has to judge is marked OPEN. Nobody was contacted.

| Question | Answer | House, kg | Minutes |
| --- | --- | --- | --- |
| **1. Power with six straps on** | **Two states. On its own power, cord unplugged: a design is ready to be put to an electrician. On a post: only with a device in the inlet that also opens the post's earth wire. OPEN, both forbidden until the electrician has said yes** | +1.5 | arriving about 10 on own power, 13 on a post |
| **2. Front step** | **Glass fibre, the same kind as the rear step.** A metal step standing on the ground puts whoever is on it at the soil's voltage, whatever its mounts do | about -15 against the metal one | 0 |
| **3. Filling the capacitors** | **Yes: both halves together in about 3 minutes** with a converter of 8 A each. A dead short is still found; smaller faults as today, with one more timer | +0.7 | about 5 with both starts and the readings, in place of about 11 |
| **4. Latch contacts** | Four latches, one switch each; one contact in the READY loop, two for the program. **One more switch a step says "down and locked"** | +0.8 | 0 |

## 1. Live house, straps on

**Why it is forbidden today.** Six anchors join the frame to the soil, a wet person on the grass is the second way, and the first start has to be measured with an electrician there (build step R11). One reason has gone since: R11 still waits for a main switch and start buttons inside. **They are drawn, sheet E1** ([wiring-plans.md](wiring-plans.md)). A second one went with the ground panels (DEC-093): no solar lead lies in the grass any more.

**What the sums say.** Frame against soil, and a wet person (500 ohm) on the grass with a hand on the house. A torn wire's end is taken with 5 ohm to the soil (on a metal post or a water pipe) to 100 (in grass):

| State and fault | Frame, straps on, V | Person, mA | Without straps, on steel legs, V / mA | What ends it today |
| --- | --- | --- | --- | --- |
| Own power, all sound | 0 | 0 | 0 / 0 | |
| Own power, a live wire rubs on the frame | 0 | 0 | 0 / 0 | fuse, or the 0.3 A device |
| **Own power, a torn roof lead touches soil** | **18 to 94** | **34 to 187** | 61 to 116 / 111 to 230 | only the 30 mA sensor, product still open |
| **Own power, a torn 120 V wire touches soil** | **17 to 93** | **34 to 184** | 60 to 114 / 109 to 226 | only the 5 mA switch of that circuit |
| **Post, its earth wire broken, a live wire on the frame** | **89** | **176** | 113 / 224 | earth-fault switch in the inlet, then the frame watch |
| **Post, its earth wire itself live** | **113** | **226** | 119 / 237 | **nothing** |
| Post with a separating transformer, earth wire live | 0 | 0 | 0 / 0 | |

- **On its own power the frame stays at the soil's voltage as long as no live part touches the soil or anything standing in it.** Then it can come close to the post's danger. Roof leads run in closed metal pipe with a shutdown unit at each panel; circuits outside have 5 mA switches.
- **The bared wire itself is deadly to touch, on own power too:** 236 mA with straps, 203 on legs. So the 30 mA sensor and the 5 mA switches are conditions.
- **The worst hole is the post's live earth wire.** Our frame watch opens live and neutral (sheet E2), the earth-fault switch in the inlet is blind to this fault, and the earth wire stays connected.
- **On own power the frame watch cuts nothing today:** it opens shore only (sheet E8). There the house's own sources are the cause, so cutting them ends it. **Proposed, OPEN:** on own power the frame alarm opens the solar contactors and both halves after a short delay. The alarms run on batteries of their own.

### State A: own power, cord unplugged

**Allowed only when all of these hold. The electrician judges the list; until then the ban stays.**

1. **Once in the house's life, and after every repair to its wiring:** a first start with an electrician, straps on. Step R11 as written tries post, sun and battery together on a dry day. **Asked, OPEN: split it.** R11-A: battery and sun, cord unplugged, and the inlet's pins measured dead while the inverters run. R11-B: the post, once state B is allowed. First on dry ground; whether and how wet ground is tried is the electrician's to say.
2. Cord out of the inlet and stowed, truck's 12 V plug out.
3. Both earth links measured within half a year (0.15 ohm or less for the loop), watch relay in, 30 mA sensor on each half's solar leads answering its test button, 5 mA switches for everything outside pressed.
4. Rod 2 m away, its wire proven with the test button. **Everything off, frame to rod read before the first line or strap** (faster-anchors.md, step 2), then before the start, after each half and with the sun on: 12 V direct and 5 V alternating at most. A low reading allows the next step only; it proves nothing about the frame.
5. **After dark the sun waits.** The solar contactors stay off by hand until somebody has read the frame with the sun on, everybody inside or clear.
6. **Straps on and all work outside done before the start. One person inside, one outside, 3 m clear until "clear".** Start only from inside. Alone with straps on: the house stays off.
7. Insulating steps at both doors that passed the wet test (section 2).
8. No thunderstorm, no roof work, no damaged lead. Over a limit, or the frame alarm: "stay inside" as today; fire and gas still mean out.

### State B: on a post

**Conditions 1 and 3 to 8, R11-B passed, and:**

9. **A listed grounding monitor interrupter of Type II in the inlet box, ahead of everything.** It checks the earth path, opens live and neutral when it is lost, and **can open the earth wire too when that wire carries voltage** ([UL 2299, scope](https://www.shopulstandards.com/ProductDetail.aspx?UniqueKey=50167), SOURCED, read as a summary). A draft for the 2026 US electrical code asks for one in RVs with a 30 or 50 A cord ([draft of 551.40(D)](https://docinfofiles.nfpa.org/files/AboutTheCodes/70/70_A2025_NEC_P07_SD_PrelimSR.pdf)). An own contactor in the earth wire is left out: only a listed device may open that wire (from memory, electrician to confirm).
10. Every new post tested with a tester before the cord goes in.
11. **The order.** Post breaker off. Red switch released and reset, main switch inside off. Cord into the house, lid of the low power box shut and caught. **One person inside at the meter, the other clear of house and truck. Only then the cord into the post, last.** From here its earth lies on the frame: the person inside reads it before anything else. Then the post breaker on, read; then halves and sun as in state A.
12. **Whether the interrupter opens the earth wire while the post breaker is off, so without supply, is a question for its maker.** Until answered it counts as no help before the breaker is on.

### Before a hand touches a strap again

As [faster-anchors.md](../gate-4/faster-anchors.md), step 9: the other person stands clear. Inside, both halves, sun and post off. Post breaker off. One minute. Frame read. Under both limits: step out. **Cord out of the post first, then out of the house.** Red switch, lock, read again. Then the first strap.

**Straps are handled at a dead house only.** Handling them while the house runs on its own power was looked at, because it would save the power's place in the line of steps. **We advise against it:** one torn lead gives the person at the strap 34 to 230 mA, and that person is the likeliest to touch the lead itself.

**What stands in the way of state B:** the RV industry has [postponed its date](https://www.rvia.org/gmi) until enough listed devices from several makers can be bought. **We found no model, weight or price.** One patent text names a cut within [250 ms at 250 ohm](https://www.patents-review.com/a/20260251726-ground-monitoring-device.html); the voltage at which the earth wire opens is unread. 226 mA for 250 ms can still kill, so **it stands beside the insulating steps and replaces nothing.**

| Way to a safe post | House, kg | For | Against |
| --- | --- | --- | --- |
| Today's drawing: post tested, frame watch, "stay inside" | 0 | drawn | a live earth goes on until the operator cuts it |
| **Type II interrupter** | +1.5, ASSUMED | follows the coming RV code, small, by itself | listed devices are rare or missing today |
| Separating transformer 3.6 kVA | **+22** ([maker's sheet](https://www.victronenergy.com.au/upload/documents/Datasheet-Isolation-Transformers-EN-.pdf), 22.2, SOURCED) | the post's earth never reaches the frame; bought today, known from boats | half of the 45 kg still free; no place; RV code joins frame and post earth (from memory), so an inspector can refuse it |

**Recommended: Type II interrupter; the transformer is the reserve** if no device can be bought when the house is wired. Money, ASSUMED: 300 to 600 dollars.

**So which nights have an allowed form?** Today none. After an electrician's yes to state A: nights on own power, with straps, as far as the battery rules allow them (95% at bedtime, night switch tried). **Cold nights need the post and wait for state B.** The sleeping ban over the battery gas stays in any case.

**Minutes, two people, ASSUMED:**

| Arriving | Own power | Post |
| --- | --- | --- |
| Before the straps: rod in, wire tested, everything off, first reading | 2 | 2 |
| Straps on | in the time table | in the time table |
| Red switch reset, one goes in | 1 | 1 |
| Post tested, cord in, lid shut, cord into the post, readings | 0 | 3 |
| Both halves filled and started, each read (section 3) | 5 | 5 |
| Sun on, reading, test buttons, "clear" | 2 | 2 |
| **Together** | **10** | **13** |

Leaving: about 4, one of them the waiting minute, 6 with a post. The electrician's visit is in neither table.

**The three questions to put to the electrician:** Are conditions 1 to 8 enough for state A? Is the Type II interrupter with 9 to 12 enough for state B, and is the frame, joined to six anchors, then in order with the code? Should the frame alarm cut the house's own sources?

## 2. The front step

**Answer: glass fibre. A bought metal step on insulating mounts misses our limit in two ways.**

1. **The mounts fail when wet and salted.** Asked: 24,000 ohm from the house to anything a person on the ground can reach, so that 122 V drives 5 mA at most.

| Mounts, wet film of 0.1 mm as in the ladder study | In all, ohm | mA at 122 V |
| --- | --- | --- |
| Four bought post insulators, 60 high, 50 thick | 950 | 62 |
| Four glass-fibre blocks, 100 long | 780 | 69 |
| Metal step on a glass-fibre plate, 300 to the next metal | 4,200 | 24 |
| Two glass-fibre side pieces, 500 long | 12,500 | 9 |
| The same with a rail on both sides: four ways side by side | 7,800 | 14 |

   Post insulators would each need 1.5 m of length. Only a ring that stays dry under a rubber skirt could give the rest.
2. **Perfect mounts leave the worse case.** The [MORryde step](https://www.etrailer.com/RV-and-Camper-Steps/MORryde/MR85RR.html) is steel and aluminium and stands on the ground with its feet (SOURCED). Whoever stands on it stands on the soil, electrically. **A hand on the live door frame then closes the circuit through the body, as if on wet grass: up to 226 mA.** It would need a second break in each leg, with the same length of glass fibre.

**The design to draw, for interior:**

- **Front and rear alike: glass-fibre side pieces, treads and rails, folding.** Metal only in single pins and latches, each with 24,000 ohm to the next metal and to the ground.
- **At least 500 mm of glass fibre between the house's metal and the first place a person on the ground can reach, with two rubber skirts 40 wide on each side piece and rail,** so that a dry ring stays under each. **Every way side by side counts:** side pieces, rails, any cord or latch part. Without rings four ways would have to be 1.5 m long each. So the skirts carry the whole result.
- **The step hangs from the house and ends 100 or more over the ground.** Then a sinking house stays off it, and the person on it has no way to the soil. If a foot is needed for strength, it is glass fibre with a skirt too.
- Hinges bolt to the glass-fibre floor panel; door edge, handle and threshold covered as in [night-and-touch.md](night-and-touch.md), section 6.
- **Wet test decides,** as for the ladders: 6 g of salt a litre and road dirt, all metal at the door joined, wet cloths on rail and lowest tread, **24,000 ohm or more for the whole,** new, after one winter, **and with any one skirt torn off.**

**Weight:** the rear step aims at 14 kg for two treads. Three or four treads with rails, about 19 (ASSUMED) in place of 34: **15 kg less.** Cost about 1,000 dollars, as the bought one (ASSUMED). It is our own part then, so its strength has to be shown: 2 kN on a tread.

**For a prepared place** there are [one-piece fiberglass steps for manufactured homes](https://www.mobilehomerepair.com/?p=7594) (SOURCED that they exist, sizes and metal inside unread). They may stand there as a convenience. The house still needs its own step for every other stop.

### The tip-in flight (form E of [quick-steps.md](../gate-2/quick-steps.md), gate2/plan-5-places 7e4846ff)

Interior chose one stiff flight a door: glass-fibre beams and treads, hanging 162 clear of the ground, on metal pivots with two metal plates and a cross bar. **Hanging clear is right. The plates lie 0.5 to 0.6 m over the ground, within a hand's reach.**

**The 500 count to the first place a hand reaches from the ground,** here the plates themselves, so there is no length left to count. To the lowest tread length would fail as well:

| Bare, wet and salted | Ohm in both beams | mA at 122 V |
| --- | --- | --- |
| Front, 357 | 7,400 | 14 |
| Rear, 257 | 5,400 | 19 |
| Needed for 24,000 | 1,152 mm on each beam | 5 |

**Answer: take the metal out of the moving part. Neither A, B nor C is the best.**

| Way | Judgement |
| --- | --- |
| A. Covers over metal plates | holds until grit, ice or a shovel cuts one; then house metal lies in the hand. Covers rub at every turn, and the rear has 5 mm of clearance and no side play |
| B. Insulating layers at pivots and pads | bridged by the first wet film; the landing pads are open to rain and grit |
| C. Both | right in principle; takes up to 16 mm of clearance, sealed skins on parts that turn 220 degrees, 7 to 8 kN on each bush |
| **D. Plates and cross bar of solid glass-fibre laminate** (G10 or FR4), about 22 thick in place of 8 of steel | **recommended.** Nothing on the flight can be live but sealed bolts. Fits the slot of 30; a cut or a scratch changes nothing |

**A first look at D's strength,** for interior to calculate: 22 of laminate carry 2.75 times the thickness of 8, so the stress falls to 0.36 of the steel's. With steel at 1.5 to 2.5 under yield, about 60 MPa stay, against 250 or so to breaking (laminate's figure from memory, ASSUMED): a factor near 4, 2.5 asked. **Its weight is about two thirds of the steel's.** To watch: holes, long loading, heat, bearing at the pivot, 14 more in width for each plate against the side play of 0. **If D fails its sums or the clearance, C is the fallback,** redrawn with the thickness of covers and pads.

**To draw with D:**

1. **On the flight:** metal only as single bolts, heads capped and sealed, none joined to another by metal. Pivot pins sit in the pedestals; whatever metal can be reached there gets a fixed cap.
2. **Skirts, two on every way:** on each plate one inside of the place where it lands on arm or bar and one outside of it, or both on the beam just past the plate, wherever they pass slot and door. Rubber, 40 wide, drip edge down. They may fold.
3. **House metal beside the step stays metal, so it gets fixed covers:** both front arms from wall to tip, guard bar over the step's width and 300 to each side, frame rail over the same width, door edge, handle, threshold and slot lips, the side of the outdoor unit that faces the rear steps, as far as its air allows (climate judges). Bonded plastic or glass fibre, 3 thick at least, **two drip collars at each end,** or the wet film creeps in from the bare part. These covers are a single protection: **looked at before every stay, a cut one counts as bare.** What stays bare within reach is written down as a remaining danger.
4. **Handrail: glass fibre from end to end, feet, sockets and end piece too.** At the front door frame its pin sits in a plastic sleeve under a cap, with two skirts on the first 150 behind it. At the rear it touches the flight alone. No metal core, no metal in glowing or grip strips. Beams, tubes and rail closed at every end.
5. **The hand lever for tipping the front flight from outside: glass fibre, no metal core,** its socket in the flight's laminate, away from pivot and pedestal, with a cap. **Tipped from outside only while the house is dead and unplugged.** Whoever tips it has both feet on the ground.
6. **Gas springs, catches, contacts:** indoors. Each joins the flight through a glass-fibre part of its own that carries its load.

**Where the hand counts:** everything that can be reached with one foot on the ground or on the lowest tread, **so the 500 stand for the way from house metal to any such place,** and two dry rings replace them where the length is missing.

**Test, house dead, unplugged, everything fitted:** springs, catches, contacts, rail, lever. All house metal at the door joined by one wire. Water with 6 g of salt a litre and road dirt over everything, then once more with 30 g, as road brine. Wet cloths, 100 x 200, on every place that the hand reaches: both plates and beams, rail at both ends and in the middle, lowest tread, lever's grip, arms, bar, frame rail, unit's side, door edge and handle.

- **Measured as current,** from a separated supply of 122 V direct, then 120 V alternating, limited to 10 mA, through 1,000 ohm that stand for the body: **5 mA or less with all cloths joined, read while wet.** An insulation tester falls short here: it gives about 1 mA and its voltage breaks down at 24,000 ohm. Done by an electrician.
- **New: 2.5 mA or less,** so that wear has room. Then after 1,000 turns with grit, and every autumn.
- **Once more with any one skirt or collar torn off:** still 5 mA or less.
- **Any metal on the flight against house metal, dry, at 500 V: 1,000,000 ohm or more.** Yearly.
- **Ice or slush over a skirt bridges it.** With frost: steps swept and skirts free before the house goes on a post.
- A step that fails counts as house metal: no plug and no main switch with straps on.

**Weight, ASSUMED:** laminate plates save about a third of the steel plates; fixed covers, collars and skirts add 2 to 2.5 kg for both doors. **OPEN until an electrician has read it.**

One separate reader refused the first version (C with thin covers): the lever was missing, covers without collars, a test that could only fail. The change to D is the answer; **it is read by its author only.**

## 3. Filling the capacitors

Each half has 26 cells, 25 F. Today's converter gives 5 A: 4.3 minutes for a half at 52 V, 4.8 at 57.

| Way | Minutes, both halves | Dead short | More weight, kg | Judgement |
| --- | --- | --- | --- | --- |
| Today, one after the other | about 10 | found | 0 | |
| **Today's parts, both halves together** | **4.5 to 5** | found | **0** | **two STARTs together are allowed by sheet E1 already:** own buttons, converter, battery and timers |
| **A converter of 8 A each, together** | **2.7 to 3.0** | found | **+0.7** | **recommended** |
| Two of them side by side, 16 A | 1.4 to 1.5 | found | +3.8 | 1.5 minutes for 3 kg: left out |
| Resistor from the battery | 3 | **makes 1,350 W in it without end** | about +2 | dropped |

- **Part:** Victron Orion-Tr 48/48-8, separated, 8 A at 40 °C, 40 to 60 V, 1.6 kg, short-circuit proof, own on/off input ([maker's sheet](https://static.rapidonline.com/pdf/10-8921_v1.pdf), SOURCED). Its 6 A sister weighs 1.3 kg, taken as today's part. About 200 dollars each (ASSUMED). **To try on a bench before buying:** it is made to hold a voltage; an empty row looks like a short to it for the first seconds, and the sheet names 25 A for that case and no time limit. If it rests or overheats, the filling takes longer. The Mean Well SD-500L-48 is out: it shuts down after [about 5 s](https://dtsheet.com/doc/1286585/sd-500-series) at its current limit.
- **A dead short is found as today:** 8 A cannot lift the voltage, FULL stays dark, our cut-off stays open.
- **A smaller fault can hide, today as well.** One that acts like a resistor passes today up to about 230 W (5 A, 10 minutes). With 8 A it is about the same **if FULL has to come within 4 minutes,** 210 to 240 W, and 350 to 370 W with 6 minutes. **So a timer of its own, "FULL within 4 minutes", ends the filling** for each half. The start as a whole may still take 10 (timer TF), so nobody has to hurry between the lamps. At 57 V a row fills in 3.0 minutes, one with a fifth more farad in 3.6; the bench sets the final figure.
- **Finer, if wanted later:** converter off for 10 s at FULL and the voltage watched. A leak of 1 A lowers the row by 0.4 V.
- **Fuse of line 108: 15 A in place of 10,** because 8 A at 57 V draw about 10 from the battery.
- **Hands, in this order:** both START buttons one second; both FULL lamps; half A: tap BOX, then hold it two seconds (after our own OFF the box flashes 8, sheet E1), read the frame; half B the same. **About 5 minutes in all.**
- **Everybody clear while it fills:** 41 kJ in each row, as today. After OFF the row still takes about 35 minutes to empty; a new start in that time is shorter.
- **The start ban of DEC-063 stays** until the battery box's own proof (RUNS) is there and the two gaps of SAF-45 in [wiring-plans.md](wiring-plans.md) are closed or accepted.

**Since 2026-12-29 this is drawn, with 4½ minutes, a lock behind it and more: [the start and the last contacts](../gate-4/wiring-start-and-contacts.md). That page wins.** Before: **for sheet E1, with the next change to the lock lines:** line 108 (15 A, 8 A), one timer more for each half, the texts "5 A" and "about 5 min". They change the lock's fingerprint, so its long walk (45 minutes) runs once for both.

## 4. Contacts for the folded steps

Two latches on each step, four in all; each has to hold the folded step alone.

- **One magnetic switch on each latch,** body on the house, magnet **on the bolt itself,** so nothing flexes and the glass fibre stays free of wires. The bolt can reach its end only through the folded step; bolt shut with the step out stays "open".
- **Three contacts in each switch:** one closes when the bolt is home and sits **in the READY loop, all four in a row.** The other two, one closing and one opening, go to the program as `yes` and `no`. Both alike: contact broken, READY stays dark. A cut wire opens the loop.
- **A short across the loop's wires would hide an open bolt from the lamp.** The program's pair then disagrees with the loop and says so. Each loop pair therefore runs in a cable of its own.
- **While driving:** any of the four opens, the lamp in the cab goes dark and the warning sounds.
- **"Ready for the night" needs a proof of its own.** An open bolt only says that the step is loose; it can still be folded, frozen or half down, over a drop of 0.85 m. **So one more switch on each step closes only when the step is fully down and locked for use.** Both have to say so before the house says "ready for the night".
- **Part:** three contacts, 24 V, 200 mA, IP67, closes at 10 mm, opens at 12 ([Zander ZCode](https://uk.rs-online.com/web/p/non-contact-safety-switches/0475679), SOURCED). 400 pounds each is too much; simpler ones with the same three contacts at about 100 dollars are to be looked for (ASSUMED). The two at the rear sit in salt spray, at -30 °C: to be shown by the maker's sheet.
- **They replace** the contacts on the front step's arm sleeves and on the packet with the rear steps. Six switches and about 25 m of cable, less those: **+0.8 kg** (ASSUMED).
- **In the wear test:** each latch opened alone, READY has to go dark every time; each step half down, "ready for the night" has to stay away; then ice on the bolt.

| Step | Latch | READY loop | Program |
| --- | --- | --- | --- |
| Front | 1, 2 | `step_front_1`, `step_front_2` | `step_front_1_yes/_no`, `step_front_2_yes/_no` |
| Rear | 1, 2 | `step_rear_1`, `step_rear_2` | `step_rear_1_yes/_no`, `step_rear_2_yes/_no` |
| Both | down and locked | none | `step_front_down_yes/_no`, `step_rear_down_yes/_no` |

## What it changes for others

- **Time table:** power about 10 minutes arriving on own power, 13 on a post, 4 to 6 leaving; the target had 4 and 4. Filling and starting are 5 of them.
- **Weight:** interrupter +1.5, filling +0.7, contacts +0.8, front step -15 against the metal one of the target. **Together about 12 kg less than the target design.**
- **Interior:** front step in glass fibre, hanging, with skirts; magnets on the bolts.
- **Controls:** six pairs of contacts in place of the sleeves and the packet; "ready for the night" from the two "down and locked" ones.
- **Build guide, step R11:** its stop "drawing is missing" is out of date: sheet E1 shows main switch and buttons inside. **The step still waits for the electrician, the insulating steps and the 30 mA sensor.** Asked: split into R11-A and R11-B.
- **Rule owner:** wording OPEN for SAF-09 and the anchors page: state A and state B in place of one ban, after the electrician's yes.

## Separate reader

One reader (Claude, a separate one): **accept after mends,** 10 findings, all worked in. The worst: the page called it harmless to handle straps while the house runs on its own power, although its own table showed up to 111 mA; an open latch counted as "step out"; state B asked for the cord unplugged and left the post out of the order for leaving; the torn wire was counted with one friendly figure. The reader could open neither the maker's sheet of the converter nor the UL page. **The mends are read by their author only.**
