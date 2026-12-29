# Electrical safety: frost charging, earth faults, lamp and heater locks

2026-12-25, reviewed once by someone other than the author: 10 findings, acted on; the corrections still need a second review. Written by the electrical side in answer to the fault study of charging (`charge-faults.md`, safety coverage branch) and to two reviews of [DEC-024](../../decisions/DEC-024.md). **Paper only: logic, hand sums and makers' sheets. So far nothing is bought, built or tested, and no electrical code was read.** A licensed electrician must review all of it.

**Result**

- **SAF-02 (no charging of a frozen battery) can be met on paper by a simpler arrangement than the 17 extra parts.** It is unmet until three bench tests are done.
- **SAF-09 (no electric shock):** every circuit now has an answer or is marked open. **Six are open.**
- **Garden lamps on 120 V and the emergency heater fit the inverters only with the locks below.**

## 1. Charging in frost

### What the battery's maker says

Troubleshooting guide of the LifePower4, SOURCED: charge 0 to 50 °C, discharge -20 to 55 °C. The pack stops charging below -5 °C and allows it again above 0 °C. It stops charging above 70 °C. Its sensors are good to 3%. The spec sheet gives 0 to 45 °C for charging. The guide's English text says charging stops at 0 °C, its French text and its table say -5 °C. **We use the worse figure.** No curve for the capacity lost in cold was found.

### Our judgement of the fault study

| Finding | Judgement |
| --- | --- |
| One stuck part lets a frozen battery charge down to -5 °C, unnoticed | **Right.** One thermostat with one loop is not enough |
| The inverter may start again and charge with its stop input open | **Unproven, but treat it as true.** The maker's manual says the input turns the inverter/charger on or off. It does not say what happens afterwards with the contacts open. **So we no longer use that input against frost** |
| Nothing limits the first voltage peak, 79 to 99 V against 66 | **Right that nothing is shown to. The 79 to 99 V are scaled from one owner's 12 V unit**, so they are a warning, not a forecast. The peak needs all three packs of a half to leave the bus at once |
| A stuck warmer reaches 69 °C | **Right for 90 W and no second cut-out.** A hand-reset cut-out removes it |
| 17 more parts | **More than needed.** Its weak point is that it can take power in frost. Changed below |

### The arrangement we choose

**The idea: the battery box never gets cold, so the locks stay asleep in normal life. If they act, heat still comes straight from the campsite post, ahead of everything they switch off.**

1. **The box is held at 10 °C all winter**, measured at the coldest pack of each half. Charging never waits for warming, so no sun is lost. Holding it at 1 °C and warming it first would save a little energy but could cost a short winter day of sun.
2. **Two frost switches per half, of different kinds:** T1 electronic with a probe on every pack, the lowest one counts; T2 sealed bimetal switches, **one on every pack, all in a row**. Both open at 4 °C and close at 6 °C. The box stays 4 °C above that, so the switches' own spread does not stop charging by accident. Real bimetal switches may spread by a few degrees, so each must be picked and tested one by one. A cut wire opens the loop.
3. **Each charger has two different stops, one on each loop:**

| Charger | Loop 1 | Loop 2 |
| --- | --- | --- |
| Solar controller | Solar contactors, plus and minus (already in the design) | The controller's own stop input, the one that rests when its wire is cut |
| Inverter/charger, from shore, generator or truck outlet | First two-pole contactor in its 120 V feed | Second two-pole contactor in the same feed |
| 12 V truck charger, half A | Relay in the 12 V lead | Its stop input |
| Start supply, 48 V, 3 A | It feeds only contactor coils and loops, through a diode, never the bus | A fuse of 2 A and the guarded button |

4. **Ahead of the frost contactors: a small direct shore panel.** It sits behind the inlet's miswiring guard and main breaker and behind **a contactor of its own, held in by shore power itself and opened by its own contact on the red switch.** So it works with a flat battery, and the red switch still kills it. Each circuit has a 5 mA ground-fault breaker. It feeds a 120 V warmer for the battery box, 150 W, with its own thermostat and cut-out, and one of the two fixed room heaters (section 4). **So a false alarm costs charging, never heat, while the house is on shore power.**
5. **Every warmer** has its thermostat, a **hand-reset cut-out at 43 °C, narrow type, on the pack side** (was 40, which the box itself reaches in a hot summer; both warmers would then stay dead until somebody noticed in autumn). A lamp shows a tripped one and a heat fuse on itself.
6. **After a long cold spell the case is warm before the core.** If the lowest probe has been under 4 °C, charging waits **four hours** after it is back at 6 °C (ASSUMED; needs a cold-chamber test). The wait sits in both loops, **and starts anew whenever the timer has lost its power,** because a flat, frozen house is just where that happens.
7. **The key switch of each half has two contacts,** one per loop. A half that is locked off has dead chargers, also with the tie closed.

**Does any single stuck part still charge a frozen pack?** Checked by hand, one part at a time. The study's script was not run on this version.

| Stuck part | Result |
| --- | --- |
| T1 or T2 stuck closed, or its probe in the wrong place | The other loop stops every charger |
| A solar contactor, shore contactor or truck relay welded | The second stop of that charger acts |
| Stop input ignored, or its wire cut | The contactor or relay acts |
| Time delay fails in one loop | The other loop still waits: **each loop has a timer of its own**, fed by that loop |
| T1 or T2 stuck open | That half does not charge. The other half does, heat stays, a lamp shows it |
| Warmer thermostat stuck on | The cut-out opens at 43 °C |
| Warmer dead | The box cools, both loops open, the "box cold" lamp lights at 5 °C |
| Neighbour packs charging each other in a frozen box | **Not covered.** Rule: in frost nobody switches a pack back on |

**Still open without shore power:** a battery that is both flat and cold blocks its own solar charging and has no power for its warmer. Then only shore, or the truck's outlet with its warmer, helps.

**Two hidden faults together can still fail.** So each loop is tested before every winter: probe in ice water, that loop's lamp must go out and all chargers must stop.

### Charging a battery that is too hot

**Open, added 2026-12-25:** the battery locker was later found to reach 43.6 °C instead of 36.9 to 40.0. The hot switches at 40 to 42 °C would then stop the battery on such a day.

Added 2026-12-25, reviewed once; the corrections still need a review. Until now **nothing without software stopped charging at 45 °C.** The pack stops itself only above **70 °C** (again below 60) and stops discharging above 75 °C (troubleshooting guide, protection table, SOURCED). The controls' program allowed 50 °C.

- **Two hot switches per half, of different kinds:** H1 electronic, with a probe on every pack, the hottest counts; H2 a bimetal switch **on every pack, all in a row**. **H1 sits in loop 1, H2 in loop 2,** in line with the frost switches. So each opens a different stop at every charger: solar, inverter/charger, truck. The two loops run in separate cables with separate plugs, so one crushed cable cannot bridge both.
- **Nothing opens above 42 °C:** 45, less 2 for a cell's core and 1 for the place of the probe. **And nothing should open below 38.7 °C,** which the cooled box reaches in the hard case with 45 mm of foam at the sides and 30 below; 36.9 in a heat-wave week, 40.0 if the rooms stand at 30 °C (battery cooling study, third review, CALCULATED). We did not read the makers' sheets again:

| | Part | Setting | Opens between |
| --- | --- | --- | --- |
| H1 | JUMO safetyM with platinum probes, about 1 °C | 41.0 °C | 40.0 and 42.0 °C |
| H2 | Bimetal type Sensata Klixon M2, sealed, one on every pack, **each measured and picked** | only those kept that open in the band | 40.0 and 42.0 °C |

- **An M2 off the shelf does not fit:** its sheet lets it open anywhere from 37.9 to 43.0 °C, too early and too late. About one in five to one in two may pass, a guess, so buy a batch and measure each three times. Repeat each year: how far they drift is unknown. **If too few pass, H2 becomes a second electronic device of another make;** then the two are no longer of different kinds, and that needs a new look.
- **H2 is rated 2 A at 30 V DC, and the loops run at 48 V.** So its row works a small relay KH2 on 24 V, fused on its own, whose contact sits in loop 2. **No 24 V, a cut wire or a dead coil: the loop is open and charging stops.** The start supply feeds this row too, or a flat house could never be started. If the contact of KH2 welds, loop 1 still stops everything through H1; the summer test finds it. T2, the frost switch, hangs in the same 24 V row, because such switches carry the same limit.
- **Room left: 1.3 °C in the hard case, 3.1 in a heat-wave week, none with rooms at 30 °C.** Then charging may stop although nothing is broken. That is the safe side, and people leave at 30 °C anyway. Each switch is tested before use. A cut wire opens the loop.
- **H2 must also close again early enough, and that decides the choice.** Bimetal switches often close many degrees lower (from memory). One that opens at 41 and closes at 35 would block all charging for days in a heat-wave week, when the box stands at 36.9 °C. **So a picked switch must close above 38.7 °C too. Few will; we expect to end with a second electronic device of another make, with its own probes and supply.** Then a common fault of both kinds must be looked for again.
- **H1 may share its device with T1.** If that device fails, loop 2 still has both its own switches.
- **Discharging goes on,** so the house keeps its power. The warmer's hand-reset cut-out stays.
- **The price:** with solar cut off, the sun cannot feed the house directly either. The daily-life simulation has the box above 45 °C for most of a Phoenix heat wave. **Without cooling, the box would block charging just when the room unit needs it. Our summer hours have no hot stop in them, so they hold only if the box stays under 40 °C.** The cooling is a separate task.
- **On shore power the hot stop would also take shore from both inverters, and the room unit would drain the battery with the plug in.** So the direct shore panel gets a third circuit: panel A's room unit can be turned to it by a switch that locks out the other source. The two shore heaters are off then; all three together do not fit 30 A.
- **The box's own heat:** under 25 mA for each pack, about 8 W for all six (SOURCED). Loss from charging and discharging comes on top; no maker's figure was found. 30 W in the simulation is an assumption.
- **Test before each summer:** probe and switch in 45 °C water, that loop's lamp must go out and all chargers must stop.

### The voltage peak

- **Remove the causes.** The voltage relay stops all chargers at 58.5 V, before the packs' own 60.0 V. The two frost loops stop charging at 4 °C, long before the packs' -5 °C.
- **Right order in hardware.** The red switch and the half's key switch drop the solar and shore contactors first. The battery contactor follows about half a second later through a delay relay that switches its coil off sharply. **No capacitor or extra diode on the coil:** the maker of the solar contactor warns that this slows the opening. If the coil supply itself dies, the order is not kept; that case belongs to the bench test.
- **The voltage relay must measure on the bus,** behind the battery contactor. Measured at the packs, it reads normal while an open main path lets the bus climb.
- **What is left:** a main path that opens in full sun, or all packs switching off together. Fix proposed in section 8.
- **Bench tests that must come first:** (1) open the battery contactor with solar and shore charging at full current, and record the bus voltage; (2) open the inverter's stop input for an hour on shore and see if it charges; (3) cold-chamber test of the four-hour wait.

### Gaps found by the safety side, and what closes them

Added 2026-12-25 from the check of the frost stops (`frost-check.md`, pull request 49). On paper only.

| Gap | Now |
| --- | --- |
| One shorted diode in the gas detector's feed lets the fuller half charge the other past every lock | **Two small isolated converters, one on each half,** joined on their output side through a diode each. A shorted diode then joins two 12 V outputs, never the batteries. A converter whose insulation fails as well is a second fault |
| One four-hour timer for both loops | Two, one per loop, each fed by its own loop |
| Both loops in one cable | Two cables by two ways, no shared plug, terminal or relay base |
| Own/other switch may join both inverters if a pole sticks | It must be a pair of contactors or a switch **with a mechanical lock: while one side is closed, or stuck closed, the other cannot close.** Not chosen by name |
| Key switch with the tie closed: a broken cam leaves both contacts closed | Two separate linked relays behind the key, one per loop; and a test each time the tie is used |
| T2 on one pack only | One on every pack |
| Batteries of alarms and diesel heater, 12 V: type and frost stop | Lithium iron phosphate, inside the rooms, **each charger behind two frost switches in a row, 5 °C** |
| One box warmer only | **One per half, fed from its own half, 120 W:** at -30 °C outside the box loses 2.3 W/K x 40 = 92 W, so one alone holds it. Together they use no more than one, because the thermostats share the work |
| "Box cold" lamp at 5 °C comes too late | A sound at 8 °C on the alarm battery. The box is held at 10 °C |
| **A false gas alarm blows the box cold while charging is stopped** | **OPEN.** Gas must win. Our proposal: a second detector of another kind; if only one of the two alarms, the fan runs at its lowest speed and people are called. A fire engineer must agree |

**Extra parts per half against DEC-024:** one more frost switch, two shore contactors, one voltage-relay contact, two timers, one cut-out. For the house also one truck relay and one shore warmer. About **3.5 kg in all**, ASSUMED.

**New wording proposed for SAF-02:** "No single failed part lets any source charge a cell below 0 °C, or heats a pack above 45 °C. Each source has two different stops, worked by two temperature switches of different kinds, without software. The same holds above 45 °C. Each warmer has a thermostat, a hand-reset cut-out and a heat fuse. A false trip of either frost switch leaves lights, alarms, fresh air and one source of heat working. Both stops are tested before each winter."

## 2. Earth faults, circuit by circuit

How the house is earthed: one bar on the frame; battery minus joined to it once; each 24 V minus joined to it; neutral joined to earth in the inverter off shore, and at the campsite post on shore. **"Touch voltage" is between the frame and wet ground.** On our own supplies it is the fault current times the resistance of the bond, taken as 0.05 ohm (ASSUMED). **On shore the shore cable's earth wire counts too, so speed protects people there, not a low voltage.** All CALCULATED.

| Circuit | One earth fault | Touch voltage, bond good | What detects it | How fast | Which part cuts | Answer? |
| --- | --- | --- | --- | --- | --- | --- |
| **Solar plus**, roof or ground, up to 116 V | Current runs through the frame to battery minus | 43 A at most: 2 V | Difference of the two solar wires, trips at 0.3 A (SOURCED) | Time not read in the maker's paper | GFPD-150V cuts plus and minus of that half | Yes; the time is **open** |
| **Solar minus** to frame | A second path for the current | under 2 V | The same, only while the sun shines | the same | the same | Yes, by day |
| **History (DEC-093): ground lead or plug damaged on wet grass** (the panels have no metal frame) | The person or the grass becomes the way to earth | **up to 116 V** | The 0.3 A device only, **far too much to protect a person** | too slow | Nothing | **OPEN.** Section 7. Until then: no ground panels on wet ground |
| **48 V plus**, hard short | Battery short through the bond | up to tens of volts for a moment | Overcurrent | within the fuse's time; packs also cut at over 300 A in under 0.1 ms (SOURCED) | Branch fuse, or the packs | Yes |
| **48 V plus**, weak leak through damp | Slow heating and corrosion, no shock at 57 V in dry conditions | under 1 V | **Nothing: a fuse does not see it** | never | none | **OPEN.** Proposed: a current sensor on the one earth link, alarm at 0.5 A |
| **48 V minus** touching the frame elsewhere | Frame carries working current | under 1 V | Same sensor, if fitted; else a yearly clamp-meter test | alarm only | nobody is shocked; a person repairs | Yes, with the sensor |
| **24 V plus**, both feeds | Short to the earthed minus | under 2 V | Overcurrent; the supply gives up to 40 A | fuse time | Branch fuse, 5 to 15 A | Yes |
| **120 V from the inverters**: sockets, hob, machines, lamps | Live wire to a metal case | On battery a few volts. **On shore about 60 V until the breaker trips,** because the current returns through the shore cable's earth wire and the post | Difference of live and neutral, 5 mA type on every circuit | The US type must trip within about 25 ms on a hard fault (from memory, UNREAD) | Ground-fault breaker of that circuit | Yes. **OPEN: does the inverter give enough current to trip an ordinary breaker on a live-to-neutral short?** It may simply shut down |
| **Garden lamps on 120 V, wet room** | As above | As above | As above, one breaker per bank | As above | As above; lamp frames joined to the earth bar | Yes |
| **Shore, from the post to our main breaker** | Damaged cable on wet grass | Up to 120 V on the damaged spot | Only the campsite's own breaker. A 30 A post often has no ground-fault protection (to be checked) | not ours | not ours | **OPEN.** Rule: look at the cable, use the leakage tester built into the inlet guard if the chosen one has it |
| **Shore, miswired post or no earth** | The whole frame can sit at 120 V: "hot skin" | **up to 120 V** | Miswiring guard at the inlet, before the contactor closes | before connection; and while running if the chosen guard checks all the time | Shore contactor | Yes if the guard's sheet says it also sees an earth lost later. **No guard chosen: OPEN** |
| **Direct shore panel**: heater 2, battery-box warmer | Live wire to a metal case | About 60 V until the breaker trips | Difference of live and neutral, 5 mA type on each | as above | Ground-fault breaker of that circuit | Yes |
| **Shore, from our main breaker to the inverters** | Live to frame | **About 60 V, half of 120,** until it trips | Overcurrent; proposed: a 30 mA type as main breaker | within 0.1 s, to be read | Main breaker | Yes, once it is chosen |
| **Generator or the truck's 120 V outlet**, same inlet | As shore. Some have a floating neutral, and the guard may refuse them | As shore | As shore | As shore | As shore | As shore. Never back into a socket |
| **12 V truck lead** | Short to the truck frame | under 1 V | Overcurrent | fuse time | 60 A fuses at both ends | Yes |
| **Alarm battery, diesel heater's battery, 12 V** | Short | under 1 V | Overcurrent | fuse time | Own fuse at each battery | Yes |

- **The bond is the most important part.** If it breaks, nothing on 120 V trips until somebody touches the metal; then the 5 mA breakers are the only guard, and on the solar side there is none. **Test before each season: under 0.1 ohm from every metal case to the bar.**
- **Still to be worked out:** two faults at once, lightning, and corrosion of the frame through the shore earth.

## 3. Garden lamps on 120 V

335 W on half A and 503 W on half B, 10% stronger than the 48 V lamps. Limits: an inverter gives 2,200 W at 40 °C, 1,940 W in the hottest bay and about 1,840 W with one bay fan dead.

- **A relay in each panel's feed measures the other loads, without the lamps,** and drops that half's lamps above **1,450 W on A and 1,280 W on B.** Most possible with the lamps on: 1,785 and 1,783 W. That fits even with one fan dead.
- It waits 10 seconds before it drops them and 10 minutes before it brings them back, so that it does not flicker.
- **Garden unit and dehumidifier together take 1,480 W, so B's lamps go off whenever both run.** That is normal life, not a rare peak. The crop light lost is **not in our food figures.** Controls should run the two machines one after the other while the lamps are on.
- **If the lamp relay sticks:** B while cooking reaches 2,403 W and inverter B shuts itself off. So the hob's own relay, which already pauses the garden machines, also drops B's lamps by a second contact. B without cooking reaches 2,083 W, over the 1,940 W of the hottest bay: a lamp on the panel shows the stuck relay, and the bay's 57 °C warning comes first.
- The own/other switch locks out all lamps while one inverter feeds both panels.
- The refrigerant-leak cut and the 49.6 V relay move to the new 120 V lamp circuits.
- **New weak point:** each bank now dies with its inverter. The lamps also need about 7% more battery energy.

## 4. Two fixed heaters and shore power below -20 °C

**Simplest arrangement: two fixed heaters do both jobs. There is no third one and no plug-in heater.**

- **Heater 1, 1,000 W, in front of the bed space, on panel A.** On shore the power passes through inverter A. If the diesel heater fails and there is no shore, it runs from the battery. Turning panel A's own/other switch brings it to inverter B; that switch already breaks before it makes and switches the neutral.
- **Heater 2, 1,250 W, in the rooms, on the direct shore panel** of section 1. It cannot run on battery, and no frost lock can take it.
- **Not twice 1,250 W, as climate asked:** the real 1,250 W unit takes 10.7 A, and two of them put the inlet over its 24 A. **2,250 W together; the climate study must say if that is enough.**

**Lock:** heater 1's contactor can pull in only while the room unit, the water heater **and the socket for the strict-mode cooker** are off. When panel A is turned to inverter B, its contacts also cut the hob, garden unit, dehumidifier and all lamps.

| Heater 1 on | W | 2,200 / 1,940 W |
| --- | --- | --- |
| Panel A: heater 1,000, sockets 300, exchanger 30 | 1,330 | pass / pass |
| Both panels on one inverter: the same and kitchen 100 | 1,430 | pass / pass |
| Without the lock: heater, cooker, exchanger and sockets | 2,330 | over |
| Without the lock: heater, room unit, sockets, exchanger | 2,430 | over |

**Night on a 30 A post, both heaters on**

| | A at 120 V |
| --- | --- |
| Heater 1 / heater 2 | 8.3 + 10.7 |
| Battery box and tank warmers, all electric at -26 °C, 205 W | 1.7 |
| Fans, controllers, refrigerator, alarms, about 200 W through the chargers | 1.8 |
| **Sum** | **22.5** |
| Long-running limit, 80% of 30 A | 24 |

- **It fits by 1.5 A, with nothing else.** No cooking, no hot water, no room unit on such a night.
- **The present setting of 12 A for each inverter would break it:** charging a low battery would take the inlet to about 35 A. So "winter night" is a setting of its own: **inverter A 11 A, inverter B 0.** Half B then lives on its battery until morning.
- **A relay on the inlet without software:** above 24 A it opens **inverter B's shore contactor and keeps heater 2.** With A at its 11 A, heater 2 and the warmers that is at most 23.4 A. It must never drop a heater.
- Heater circuits: 10.7 A, 13.4 with a quarter added, on 12 AWG wire and a 20 A breaker. The 10 AWG shore wire and the 30 A main stay.
- **A 20 A or 15 A outlet is not enough for this night.** The house should say so when it is plugged in.
- **Power failure:** a relay held in by shore power itself sounds an alarm at the bed when it drops, from the alarm battery. A "sleeping on shore" switch arms it. The same alarm sounds if heater 2's breaker trips. About 0.3 kg.
- **What then:** the diesel heater if it lights, else heater 1 from the battery, for the hours in [electrical power](../gate-1/electrical.md). It buys time to leave, not a night's sleep.

### Heater types and places, from the makers' manuals

| | Cadet Com-Pak, wall (SOURCED, [manual](https://InspectAPedia.com/heat/Cadet-Com-Paq-Heater-Manual.pdf)) | Broan 157, ceiling (SOURCED, [sheet](https://images.camperid.com/broan-nutone/items/pdf/157-installation-instructions.pdf)) |
| --- | --- | --- |
| Place | In a wall; one version also in a ceiling | **Level ceiling only,** never a wall or a slope |
| Free in front: bedding, curtains, furniture | 0.9 m | 0.9 m, so straight down |
| To the ceiling | A clearance of 254 mm is stated | Mounted on it, 70 mm deep |
| To a wall | "Away from the sides", no figure | 305 mm |
| Power | 1,000 W at 120 V still to be confirmed in the manual read | 1,250 W, 10.7 A at 120 V, own circuit of 15 A or more |
| Weight | unstated | 1.7 kg |
| Bedrooms, trailers | unstated | unstated. **"Supplemental heat", not a main heat source** |

- **Under the ceiling at 2.17 m with 40 mm above, blowing forward into the bed space: not allowed for either.** The wall type needs more room above it. The ceiling type must sit on the ceiling and blows down.
- **What works there: the ceiling type, screwed to a level ceiling in front of the bed space,** 305 mm from any wall or panel, with nothing that burns within 0.9 m below it and the curtain well to the side. It does not blow at the bed. **The climate study must say if that still warms the sleepers.**
- **On the rear wall over the window: the wall type, only with its top 254 mm under the ceiling** and no blind, curtain or cable near its sides or within 0.9 m in front. **A blind in the window just below is still to be shown to be allowed: use a shade outside or between the panes there.**
- **Both makers' texts leave sleeping next to it, and trailers, unanswered.** An electrician must accept it.

**Weight:** heaters about 5 kg, wiring, breakers, contactor, relays and alarm about 4 kg, ASSUMED. The 1.5 kg plug-in heater goes. **Net about 7.5 kg.**

## 5. Inspection list, before each winter

1. Frost loops 1 and 2, one after the other: ice water, lamp out, all chargers stop.
2. **The room unit's 48.8 V relay:** a test button feeds it a low test voltage; the second contactor must open. A stuck wall thermostat gives no sign, so this is the last guard.
3. Warmer cut-outs: sleeve probe in 46 °C water, must trip, reset by hand. **Both lamps of the cut-outs dark before the first frost.**
4. Bond: under 0.1 ohm from each metal case **and both ends of the solar pipe** to the earth bar. Both earth links with the loop meter. **Lift the watch relay's wire: it must fall and solar must stop.** Look that this wire touches nothing on its way.
5. Ground-fault breakers: test button, monthly.
6. Shore-loss alarm: heaters on, open the house's main shore breaker, both sirens sound; then the same with one alarm battery's fuse out.

**The room unit's two contactors:** the wall thermostat works the first one, the 48.8 V relay the second in the same line. A lamp lights when the unit draws current without being called, so one welded contactor shows and cannot empty the battery.

## 6. Battery fire test

The full report is not public. The tester's two-page [summary](https://eg4electronics.com/wp-content/uploads/2024/08/EG4-LifePower4-48V-v2-UL9540A-Test-Verification-of-Conformity.pdf) is (SOURCED, Intertek, 2024, model SR-48-100-LP4-IN-02, 470 x 442 x 154 mm, 44 kg, tests of one module):

- One cell was heated until it ran away. **A second cell followed. A third vented.** It stayed inside the pack.
- Peak heat 11.8 kW, 53.5 L of burnable gas counted as methane, 0.6 kg lost. **The gas can burn.**
- The tester says a test of the complete unit is still needed. **So SAF-01 stays open:** our sealed box with six packs is such a unit.

## 7. Ground panels on wet grass

**History since 2026-12-29: solar panels are on the roof only ([DEC-093](../../decisions/DEC-093.md)).**

Added 2026-12-25, reviewed once, corrected since. The lead and mount are now worked on as a task of their own; this is what we have. 116 V direct current through a wet body can kill. **What our panel's sheet says (SOURCED, [Sunman SMF430F](https://www.vvsg.be/system/files/2025-02/SMF430F-12X12UW.pdf)):** frameless, 2 mm thick, application class A, junction box IP68. Class A in the panel standard goes with double insulation (class II; found by search, the standard is unread). **So there is no frame to earth. The weak spots are the lead, the plugs, a cut panel, and a metal backing if we give it one.** The earlier wording "116 V on the panel's frame" was wrong for this panel.

**Which voltage is safe when wet?** A [summary of the international limits](https://www.ieee802.org/3/ad_hoc/PDCC/public/2021/ES1_LPS_SELV_1_0821.pdf) gives 60 V direct current in dry places without large contact and **15 V everywhere else.** For US rules 30 V when wet is quoted. **Still to be settled: neither was read in the original.** We use 15 V until then.

| Fix | Does it work? | Cost |
| --- | --- | --- |
| 1. Low voltage: single panels, none in a row | **No.** One panel alone reaches 61 V on the coldest morning, four times the limit, and at 42 V it cannot charge a 48 V battery | Thicker leads, another kind of controller |
| **2. A lead with an earthed metal screen round its wires, and a check current through the screen** | **Reduces the danger, does not solve it.** Whatever cuts the lead meets the screen first, about 2 V at 21 A and 0.1 ohm, and trips the 0.3 A device. A broken screen or open plug stops the check current. **But the panel side stays live until the shutdown units act, up to 30 s, and with plus on the screen the minus wire stands about 116 V from earth.** The screen also carries a shore fault onto the grass: about 60 V until the trip, up to 120 V from a miswired post | about 3 kg, ASSUMED |
| 3. Fast leakage switch at the panel end | **Not alone.** The shutdown unit takes up to 30 s and leaves up to 30 V ([Tigo sheet](https://cdn.prod.website-files.com/5fad551d7419c7a0e9e4aba4/688276b9f911953631c3be72_002-00222-00%201.1%20Datasheet%20TS4-A-F%20(725W)%2020250710%20-%20EN.pdf), SOURCED). A faster switch cannot turn off the panel behind it: 61 V stay. No product found | about 1 kg |
| 5. A dry, insulating stand or mat | **Useful beside another fix, not alone.** It keeps panel and plugs off the grass. It does nothing for a hand on a cut lead, and a wet mat conducts on its surface. Not studied further | ASSUMED 5 to 10 kg |
| 4. Ground panels cut off from earth by an isolated controller that tests the insulation | **Not as found.** A first fault does no harm then, but the [one found](https://www.victronenergy.com/media/pg/SmartSolar_MPPT_RS/en/technical-specifications.html) starts at 120 V, so it needs about 240 V on the grass, goes on charging after it finds a fault, and names no arc detection | 7.9 kg each |

**Best found so far, not enough yet: fix 2, with the frameless panels on a backing that is not metal,** a shutdown unit for each two panels, plugs that cannot be touched live, and "switch off, then plug". The panel itself then has only its own insulation: **a panel that is cut, cracked or lies in a puddle is not used.**

**The earth-fault trip must also stop the signal of the shutdown units,** or the panels stay live behind the open contactors. **And no ground panels are connected while the house is on shore power,** until the guard against a miswired post is chosen.

**Parts found by search, sheets not read in full:** a [two-wire 6 mm² cable, 600/1000 V, with an aluminium foil screen and a drain wire](https://www.hugheselectronics.co.uk/images/gallery/Power/21-DC-2x06MM-S-LSZH%20rev5.pdf); sunlight and burial are unstated, and foil is weaker than a braid. Plugs whose check contact opens first exist in [industrial ranges](https://bals.com/en/news-and-knowledge/lexicon/pilot-contact); that maker says the common 16 and 32 A type may not have one. No complete set was found.

**Before the rule can be lifted:** the maker's word that the panel may lie on wet ground and is class II; a screened lead of the right type found; a trial in which a wet, cut lead never shows more than 15 V to earth; an electrician's acceptance.

**Rule until then: no ground panels on wet ground, and that includes dew.** They come out when the grass is dry and are switched off before it rains. The ground panels are 8 of 13. **In Minneapolis, Seattle and Atlanta they are then lost on 81 to 96% of days** (ASSUMED limit: 85% humidity overnight), and the garden gets 4 to 6% of its full light instead of 26 to 30 ([table](../gate-1/electrical.md#ground-panels-only-on-dry-ground)).

## 8. The voltage peak

Added 2026-12-25. A review rejected the first fix; **the new one below still needs a review.** CALCULATED; the bus capacitance of 5 to 50 mF and the controllers' speed are ASSUMED.

**When:** a half's main fuse, contactor or a main joint opens while solar gives 60 A and shore 30 A, 90 A in all, and little is switched on. A fuse that blows on a short is the milder case, because the short holds the bus down.

| How fast the chargers notice | Peak |
| --- | --- |
| 0.5 ms | 58 to 66 V |
| 1 ms | 59 to 75 V |
| Scaled from one owner's 12 V unit | 79 to 99 V |
| **Never: the worst** | **122 V, the panels' own voltage on the coldest morning.** What the shore charger does is unknown |

**What it breaks**

| Part | Can take |
| --- | --- |
| Contactor coil, 48 V: plain type / type with electronics | **64 V** / 95 V (SOURCED, Gigavac sheet) |
| Inverter/charger, both functions | 66 V (SOURCED) |
| 48 to 24 V converter | 70 V (from the fault study) |
| Truck charger | Set at 60 V at most; what its output may see is unstated |
| Solar controller, battery side | **Still to be found** in its manual |
| Lamps, warmers, gas detector, relays | Still to be chosen |

**So one peak can take a half's inverter, 24 V supply and lamps together.** The other half is not joined and lives on.

**Limit for the trials: 66 V at the inverter,** with contactor coils of the 95 V type. We want at least 3 V of margin, so **63 V at most.** It becomes lower if the makers of solar controller and truck charger name less.

**Two cases, and the second is the likelier:** the main path opens; or **all three packs of a half switch themselves off together,** because they are equally cold or equally full. In both the bus is left with only the inverter's capacitors.

**Fixes compared**

| Fix | Main path opens | All packs switch off | Judgement |
| --- | --- | --- | --- |
| One-way diode path from bus to packs | about 63 to 64 V | **no help, up to 122 V** | **Dropped.** Drawn as before it also charged a locked-off half through the tie, even a burning one, and gave a stuck charger a way past the red switch |
| Three separate cables, fuses and contactors | helps | no help | about 7 kg more, ASSUMED |
| Ordinary surge diodes | no | no | A type that rests at 60 V lets well over 66 V through |
| **Clamp on the bus: a fast switch that puts a resistor across it** | **about 63 V** | **about 63 V** | **Recommended.** Needs no battery and is no way into one. About 1.5 kg per half, ASSUMED |

**The clamp, CALCULATED on ASSUMED values, reviewed once; the corrections below still need a review.** It closes at 60.5 V ± 0.5, above the 58.5 V relay and the packs' own 60.0. 0.5 ohm takes 121 A at that voltage, more than the 90 A that can come. With 0.05 ms to act and 5 mF on the bus the voltage climbs 0.9 V more, and 1 V is allowed for the wiring: **62.9 V at most, 3.1 V under the limit.** At 0.2 ms it would be 65.6 V, too much, so **the speed must be proven.** It works for about a tenth of a second, until the chargers have stopped.

- **Its first closing latches all chargers off** until a person resets it, with a relay that falls without power and stays fallen, so a collapsing bus cannot clear it. Without that, the clamp pulls the bus down, the 58.5 V relay sees "normal" and lets the chargers back.
- **It opens again at 57 V,** and the second clamp closes 0.5 V above the first. Else they chatter thousands of times a second, or pull the bus to 22 V together. With the higher one alone the peak is 63.4 V, 2.6 under the limit, **a little less than the 3 V we want.**
- **A diode across the resistor and a resistor with little inductance.** Opening 121 A otherwise makes a peak of its own, about 120 V across the switch.
- **Two clamps per half, side by side.** One that is dead is not noticed in daily life. Yearly test: a small bench supply raises the bus to 61 V, each clamp's lamp must light.
- **If one sticks closed** it draws about 100 A, the same as in its work, so **a fuse cannot tell the two apart** and may take 10 s, about 50 kJ. So a timer that **adds up all closings** opens a small contactor in the clamp's own lead after 2 s in all, with a fuse behind it. The resistor must bear 50 kJ, on metal away from anything that burns, with a heat fuse.
- **Product: none shown to fit.** Motor drives use such modules at 48 V, for example the [SRST series](https://www.slideshare.net/slideshow/advanced-motion-controls-srst55/39681433) and a clamp that [works from 24 to 80 V](https://www.slideshare.net/slideshow/applied-motion-products-regen-clamp/39682393) but follows its supply. We found none stated for 90 A at 60.5 V. **It may have to be made and tested.**

| Trial before the house may be used | On paper |
| --- | --- |
| No charging of a frozen battery from shore | **Pass:** two contactors, two frost switches |
| The same from the sun | **Pass:** solar contactors and the controller's own stop |
| No charging above 45 °C, from each source | **Pass with the hot switches;** none is picked |
| Peak when a battery opens in full sun, or its three packs switch off together | **Fail as drawn before. Pass with a clamp that acts within 0.05 ms, about 63 V against 66.** No product yet |

**Weight of all of it, ASSUMED, not yet in the 207 kg:** clamps with resistors, contactors and fuses 4 kg for both halves; hot switches, probes and separate cables 0.8; direct shore path for the room unit 0.7. **Together about 5.5 kg.** A screened lead would add 3 kg, but it is not part of the design.

## 9. Shock from the house itself (HZ-59)

Added 2026-12-25, **reviewed once by a separate reviewer; the corrections since still need a review.** CALCULATED on ASSUMED resistances (0.05 ohm for one earth link, 1,000 ohm for a dry body, 500 for a wet one): `electronics/power/bond.py`. An electrician must judge.

**Is the 122 V right? Yes, and there are five different cases.**

| Case | Who gets it | How many faults |
| --- | --- | --- |
| **A. The one link between battery minus and frame is broken, and a solar plus wire rubs through to the frame.** The frame stands at up to 122 V against battery minus | Someone inside who touches a metal case **and** a bare minus wire. 122 to 244 mA through the body, which can kill | Two, but **the first is not noticed by anybody** |
| **B. The link is whole, the earth-fault device has tripped.** The panels are now cut off from the battery, with their plus still on the frame. **So their own minus wire stands up to 122 V from the frame** | Someone who opens the solar wiring ahead of the contactors | **One.** Until the shutdown units act, up to 30 s; then up to 30 V (maker's sheet) |
| **C. History since DEC-093: a damaged ground lead feeds current into wet soil.** Legs, jacks or straps join the frame to the same soil. Soil near the damage and house can then be up to 122 V apart, **with the earth link whole** | Someone on the grass who touches the house, or the lead itself | **One.** This is the reason for the ban on wet ground, section 7 |
| **D. A roof lead that comes down the wall is bared within reach** | Someone on wet grass who touches it: about 100 to 170 mA, back through soil and legs, or through the earth wire of the shore cable, even with the house on its tyres. **That is under the 0.3 A of the earth-fault device, so it never trips** | **One** |
| **E. Someone holds a bared plus wire and any metal of the house,** for example on a ladder at the roof | That person: up to 122 V, 122 to 244 mA. No wet ground needed, and nothing trips | **One** |

**A person on wet grass who touches the house while a roof wire lies on the frame** gets no shock that we can find in cases A and B: the current has no way from the soil back to the panels or the battery. **In cases C and D it has one, through legs, jacks, straps or the shore cable, and the earth link. There a whole link does not help; it closes the circuit.** The ground panel study pointed this out, and it is right: an earlier answer of ours said there was no such path for the roof panels, and overlooked case D.

**The worst point: with the link broken, the 0.3 A earth-fault device is blind.** It compares the currents in plus and minus, and without the link no current returns by another way. Its [manual](https://www.morningstarcorp.com/ms-001125_v1-6/) says it must be used with grounded systems. It opens both solar wires and never the earth link. It does not say how fast it trips, nor that it watches the link.

**Ways compared**

| Way | One fault | One fault and one dead protection | Judgement |
| --- | --- | --- | --- |
| As drawn: one link, 0.3 A device | about 2 V | Link broken unnoticed: **122 V, and nothing trips** | Not enough |
| **Two links, a watch relay and a second current sensor** | **about 1 V** | **about 2 V** | **Recommended** |
| Solar cut off from earth, with an insulation tester | no current | Depends on the tester; the controller found starts at 120 V and goes on after a fault | Needs other controllers and strings |
| Lower string voltage | One panel alone still 61 V | 61 V | Does not solve it, and cannot charge 48 V well |
| A device for each string instead of each half | about 2 V | The same as today | Finds the faulty string faster, no more safety |

**What we choose**

1. **Two earth links** between the common minus bar and the frame: separate cables, separate bolts at both ends, two ways through the house. Each is thick enough alone for the short of the main fuse (16 mm² ASSUMED, electrician to size). They run side by side through one current sensor, so the frame still has one meeting place with battery minus.
2. **A watch relay that is held in through the frame.** A small isolated 12 V supply sends about 20 mA through the relay coil to a bolt of its own on the frame, and back through the links. **A diode for well over 122 V in its line,** because a small solar leak through 1,000 ohm could otherwise push about 69 mA backwards through the coil and hold it in after both links are gone. **If the last link opens, a wire breaks or the supply dies, it falls: both halves' solar contactors open, the shutdown units' signal stops and a lamp lights.** If the links are gone, its own supply can put at most 12 V on the frame.
3. **The sensor round both links** sounds at 0.5 A and opens the solar contactors at 1 A. So a 0.3 A device that does not trip has a second one behind it, of another kind.
4. **One link broken while the other holds does no harm, but the relay does not see it.** So it is measured twice a year with a clamp meter for closed earth loops, without undoing anything. [One such meter](https://www.fluke.com/en-us/product/electrical-testing/earth-ground/fluke-1630-2-fc) reads from 0.025 ohm. Limit: 0.15 ohm for the loop of both links.
5. **For case B:** all solar wiring ahead of the contactors lies in closed pipe or boxes that open only with a tool. On the lid: "Live after switch-off. Wait one minute, then measure plus, minus and frame against each other." **If a shutdown unit fails, one panel's 61 V stay, or two panels' 122 V where one unit serves two.** The lid is then the only protection left, so nobody works there without measuring.
6. **For case D: no solar lead within reach has only its own insulation.** Roof leads come down inside the wall or in **closed metal pipe joined to the frame,** down to the box of the contactors, with no plug on the way. **The pipe is joined to the frame at both ends,** because a chafed wire in a pipe whose joint has failed would make the pipe itself live. Lining at every cut edge. Whatever cuts into them meets earthed metal first, so the fault becomes the short of the table below and the 0.3 A device sees it. Shutdown units on the roof stay.
7. **An insulation test each morning, before the contactors close.** Then the panels are not yet joined to the battery, so a leak from either wire to the frame can be measured. Under a set limit the contactors stay open. It finds a lead that was damaged the day before or is lying in the wet; **it does not see one that is cut while the sun shines,** because with battery minus earthed no insulation tester can work then. Many grid inverters do such a test at start (from memory, unread). **No separate device for our contactors was looked for yet: OPEN.**
8. **A second, much finer earth-fault sensor round each half's pair of solar wires, about 30 mA,** acting on both solar contactors. With the link whole, the current through a person comes back through the link and not through the solar minus wire, so the pair is out of balance by 100 to 244 mA. **Opening the contactors then breaks that loop at once, also in cases D and E.** This is the only part here that protects a person who already touches the wire. It does not help someone who holds plus and minus together, or a lead with both wires cut in a puddle. **OPEN: no product chosen; its speed and false trips from the panels' own leakage in rain must be proven.** The 30 mA is from memory, unread.
9. **The solar contactors of the roof rows move up to where the roof leads enter the house.** They open both wires at once after a trip (time ASSUMED, still to be read). Only the short piece on the roof then stays live for the up to 30 s of the shutdown units. **The ground rows join behind that place, so they need a pair of their own for each half:** four more contactors, about 1.7 kg. Faster shutdown units alone would not do, because one that fails leaves its panel's 61 V.
10. **Rule for work at the roof, snow clearing too:** solar off, wait one minute, look at every lead before touching metal, no work at a damaged one. Clear snow from the ground or a dry ladder with a tool that does not conduct.

**Shown with one fault and one failed protection**

| Solar plus on the frame, and | Frame to battery minus | Body, dry / wet | What ends it |
| --- | --- | --- | --- |
| both links whole | 1.1 V | 1 / 2 mA | 0.3 A device |
| **one link broken, unnoticed** | **2.1 V** | 2 / 4 mA | 0.3 A device |
| 0.3 A device dead | 1.1 V | 1 / 2 mA | Sensor round the links, at 1 A |
| watch relay stuck | 1.1 V | 1 / 2 mA | 0.3 A device; the links still hold |
| pipe joint at one end broken, wire chafed inside | about 1 V, the other end holds | 1 / 2 mA | 0.3 A device |
| a person touches a bared plus, everything whole | up to 122 V on the person | 122 / 244 mA | 30 mA sensor, **if it is found and works; then a fraction of a second. If it is dead: nothing** |
| both links broken | 122 V would be possible | 122 / 244 mA | The watch relay has already switched solar off |
| both links broken **and** watch relay stuck | **122 V** | 122 / 244 mA | **Nothing.** Three failures; the half-yearly test is what finds the first two |

**Not covered:** a solar contactor that welds. Then the 0.3 A device cuts, if the link is whole. Lightning. Corrosion of both links by the same leak. Whether the current sensor is upset by the inverters' ripple.

**What it means for more panels.** The sliding tray was rejected (DEC-039), so the six fixed roof panels stay. They need all these points as well: **cases A, B, D and E hold for them today.** **Panels on the ground stay banned on wet or dewy grass:** two links do nothing for case C, and neither does the morning test once the lead is out. It needs a guarded lead that is proven, which is the ground panel study's task. Nothing here is released before the review and an electrician.

**Weight:** second link, relay, supply and sensor about 0.8 kg; metal pipe for the roof leads about 2 kg; contactors for the ground rows 1.7; fine sensors 0.5. **Together about 5 kg,** ASSUMED.

## 10. The alarm that wakes people when shore power fails (N-43)

![Alarms that sound with the house power out](../../electronics/power/alarm-supply.svg)

Drawing: `python electronics/power/alarm_supply.py`. Concept, no part chosen.

- **Two of everything.** The alarm battery works siren 1 in the rooms; the bed alarm's own battery works siren 2 at the bed. Each has its own relay that watches shore power and its own 15 °C switch. No controller and no program lies between.
- **Each relay is held in by shore power itself.** Shore gone, breaker tripped or coil dead: its rest contact closes and the siren sounds.
- **It arms itself:** each shore heater's switch has a second, mechanical contact in series with the siren contact. Heater switched on: armed. Heater off: unplugging by day makes no noise. The arming needs no shore voltage, so losing shore cannot disarm it.
- **Both relays sit behind the house's main breaker,** so a tripped main breaker sounds both sirens.
- **Each battery holds in a small relay that sounds the other siren when it drops.** Otherwise one blown 3 A fuse would silence siren 2, the no-air alarm and the carbon dioxide alarm, and nobody would know.
- **Each siren has a button and timer of its own, which silences the shore alarm for 10 minutes.** One shared button that sticks would silence both. The 15 °C alarm comes by itself, whatever was pressed before, as the climate side asks.
- **Battery gas and refrigerant are two separate signals,** each with its own contact and lamp, because people must do different things. The contact is held closed while the sensor is well, so a dead sensor sounds too.
- **Test before every night on shore power:** heaters on, open the house's main shore breaker, both sirens must sound.
- **Energy, CALCULATED on ASSUMED values:** alarm battery 168 Wh for 72 hours with 4 hours of siren, 197 Wh there when aged with 24 Ah. Bed alarm 34 of 49 Wh.
- **Both batteries are lithium iron phosphate, indoors, with two frost switches in a row in each charging lead.**
- **Still to be solved:** siren loudness at the bed through a closed door; a failed half B stops the refrigerant sensor and so sounds siren 2, and how that is silenced without hiding real gas; the relays' listing for 120 V.

## 11. A switch that lets the room unit follow the fuller half

The whole-house simulation (provisional, review still due) finds that in a Phoenix heat wave half A falls to 11% while B stays above 73%, and that both stay above about 41% if the room unit follows the fuller half. **Judgement: yes, it can be built, for the room unit alone, not for the garden machines.**

- **Parts:** two two-pole contactors with a mechanical lock between them, live and neutral switched together, one fed from each inverter. While one is closed or welded the other cannot close. This is a common arrangement for reversing motors and for transfer switches; **no type is chosen and no sheet was read.** The small 30 A change-over relays we looked at state neither a lock nor a motor rating.
- **Never under load:** the unit is stopped first, then change over, then at least 10 minutes of rest for its compressor. The simulation (its review still running) uses 20 points of difference, above 45% and 30 minutes apart. In the Phoenix week it holds the rooms at 27.3 instead of 30.0 °C and the lower half at 41 instead of 11%.
- **Overload lock:** the contactor on a half's side is held in only while that half's hob, water heater and garden unit are off, by relay contacts, not by the program. That removes the two hours of overload in a Denver January.
- **Hob against room unit on B, in hardware:** a contact of the hob's relay holds the room unit's B contactor out, and a contact of the B contactor holds the hob out. So a switch that sticks on B cannot overload that inverter.
- **The garden machines stay where they are.** Moving both groups needs twice the contactors and allows many more wrong combinations. The own/other switch still moves a whole panel by hand.

| Fails | What happens |
| --- | --- |
| Program or its wire | The switch rests on half A, as today. The hand switch still works |
| A coil dies | The room unit gets no power from that side. The heat alarm sounds; hand switch |
| A contact welds | The other side is locked out. The unit stays on the welded half, and the 48.8 V relay can no longer drop it there. **So that relay keeps its own second contactor in the unit's lead** |
| The mechanical lock breaks **and** a contact is welded | Both inverters would be joined. Two failures; both inverters may be damaged. Yearly test of the lock |

**Weight** about 1.0 kg, ASSUMED. **It is a proposal, not in the design,** until the simulation behind it has been reviewed. It is also lighter than the 380 W link between the halves (2.5 kg), and does something else: it moves a load, not energy.
