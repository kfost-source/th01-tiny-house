# Electrical safety: frost charging, earth faults, lamp and heater locks

2026-12-25, reviewed once by someone other than the author: 10 findings, acted on; the corrections were not reviewed again. Written by the electrical side in answer to the fault study of charging (`charge-faults.md`, safety coverage branch) and to two reviews of [DEC-024](../../decisions/DEC-024.md). **Paper only: logic, hand sums and makers' sheets. Nothing is bought, built or tested, and no electrical code was read.** A licensed electrician must review all of it.

**Result**

- **SAF-02 (no charging of a frozen battery) can be met on paper by a simpler arrangement than the 17 extra parts.** It is not met until three bench tests are done.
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

1. **The box is held at 7 °C all winter**, measured at the coldest pack of each half. Charging never waits for warming, so no sun is lost. Holding it at 1 °C and warming it first would save a little energy but could cost a short winter day of sun.
2. **Two frost switches per half, of different kinds:** T1 electronic with a probe on every pack, the lowest one counts; T2 a sealed bimetal switch on the outermost pack, away from the warmer. Both open at 4 °C and close at 6 °C. Real bimetal switches may spread by a few degrees, so each must be picked and tested one by one. A cut wire opens the loop.
3. **Each charger has two different stops, one on each loop:**

| Charger | Loop 1 | Loop 2 |
| --- | --- | --- |
| Solar controller | Solar contactors, plus and minus (already in the design) | The controller's own stop input, the one that rests when its wire is cut |
| Inverter/charger, from shore, generator or truck outlet | First two-pole contactor in its 120 V feed | Second two-pole contactor in the same feed |
| 12 V truck charger, half A | Relay in the 12 V lead | Its stop input |
| Start supply, 48 V, 3 A | It feeds only contactor coils and loops, through a diode, never the bus | A fuse of 2 A and the guarded button |

4. **Ahead of the frost contactors: a small direct shore panel.** It sits behind the inlet's miswiring guard and main breaker and behind **a contactor of its own, held in by shore power itself and opened by its own contact on the red switch.** So it works with a flat battery, and the red switch still kills it. Each circuit has a 5 mA ground-fault breaker. It feeds a 120 V warmer for the battery box, 150 W, with its own thermostat and cut-out, and one of the two fixed room heaters (section 4). **So a false alarm costs charging, never heat, while the house is on shore power.**
5. **Every warmer** has its thermostat, a **hand-reset cut-out at 40 °C on the pack side** and a heat fuse on itself.
6. **After a long cold spell the case is warm before the core.** If the lowest probe has been under 4 °C, charging waits **four hours** after it is back at 6 °C (ASSUMED; needs a cold-chamber test). The wait sits in both loops, **and starts anew whenever the timer has lost its power,** because a flat, frozen house is just where that happens.
7. **The key switch of each half has two contacts,** one per loop. A half that is locked off has dead chargers, also with the tie closed.

**Does any single stuck part still charge a frozen pack?** Checked by hand, one part at a time. The study's script was not run on this version.

| Stuck part | Result |
| --- | --- |
| T1 or T2 stuck closed, or its probe in the wrong place | The other loop stops every charger |
| A solar contactor, shore contactor or truck relay welded | The second stop of that charger acts |
| Stop input ignored, or its wire cut | The contactor or relay acts |
| Time delay fails in one loop | The other loop still waits |
| T1 or T2 stuck open | That half does not charge. The other half does, heat stays, a lamp shows it |
| Warmer thermostat stuck on | The cut-out opens at 40 °C |
| Warmer dead | The box cools, both loops open, the "box cold" lamp lights at 5 °C |
| Neighbour packs charging each other in a frozen box | **Not covered.** Rule: in frost nobody switches a pack back on |

**Still open without shore power:** a battery that is both flat and cold blocks its own solar charging and has no power for its warmer. Then only shore, or the truck's outlet with its warmer, helps.

**Two hidden faults together can still fail.** So each loop is tested before every winter: probe in ice water, that loop's lamp must go out and all chargers must stop.

### The voltage peak

- **Remove the causes.** The voltage relay stops all chargers at 58.5 V, before the packs' own 60.0 V. The two frost loops stop charging at 4 °C, long before the packs' -5 °C.
- **Right order in hardware.** The red switch and the half's key switch drop the solar and shore contactors first. The battery contactor follows about half a second later through a delay relay that switches its coil off sharply. **No capacitor or extra diode on the coil:** the maker of the solar contactor warns that this slows the opening. If the coil supply itself dies, the order is not kept; that case belongs to the bench test.
- **What is left:** a main fuse or cable that opens in full sun. The bus is then fed by solar with only the inverter's own capacitors on it. **No clamp was found. It stays open.**
- **Bench tests that must come first:** (1) open the battery contactor with solar and shore charging at full current, and record the bus voltage; (2) open the inverter's stop input for an hour on shore and see if it charges; (3) cold-chamber test of the four-hour wait.

**Extra parts per half against DEC-024:** one more frost switch, two shore contactors, one voltage-relay contact, one timer, one cut-out. For the house also one truck relay and one shore warmer. About **3.5 kg in all**, ASSUMED.

**New wording proposed for SAF-02:** "No single failed part lets any source charge a cell below 0 °C, or heats a pack above 45 °C. Each source has two different stops, worked by two temperature switches of different kinds, without software. Each warmer has a thermostat, a hand-reset cut-out and a heat fuse. A false trip of either frost switch leaves lights, alarms, fresh air and one source of heat working. Both stops are tested before each winter."

## 2. Earth faults, circuit by circuit

How the house is earthed: one bar on the frame; battery minus joined to it once; each 24 V minus joined to it; neutral joined to earth in the inverter off shore, and at the campsite post on shore. **"Touch voltage" is between the frame and wet ground.** On our own supplies it is the fault current times the resistance of the bond, taken as 0.05 ohm (ASSUMED). **On shore the shore cable's earth wire counts too, so speed protects people there, not a low voltage.** All CALCULATED.

| Circuit | One earth fault | Touch voltage, bond good | What detects it | How fast | Which part cuts | Answer? |
| --- | --- | --- | --- | --- | --- | --- |
| **Solar plus**, roof or ground, up to 116 V | Current runs through the frame to battery minus | 43 A at most: 2 V | Difference of the two solar wires, trips at 0.3 A (SOURCED) | Time not read in the maker's paper | GFPD-150V cuts plus and minus of that half | Yes; the time is **open** |
| **Solar minus** to frame | A second path for the current | under 2 V | The same, only while the sun shines | the same | the same | Yes, by day |
| **Ground panel frame or lead, earth wire broken** | Panel frame at up to 116 V on wet grass | **116 V** | Only the leak through the person or the grass, if over 0.3 A. **That is too much to protect a person** | too slow | Nothing. The shutdown unit and covered plugs only make it rarer | **OPEN** |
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
- **Not worked out:** two faults at once, lightning, and corrosion of the frame through the shore earth.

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
| Power | 1,000 W at 120 V not confirmed in the manual read | 1,250 W, 10.7 A at 120 V, own circuit of 15 A or more |
| Weight | not stated | 1.7 kg |
| Bedrooms, trailers | not stated | not stated. **"Supplemental heat", not a main heat source** |

- **Under the ceiling at 2.17 m with 40 mm above, blowing forward into the bed space: not allowed for either.** The wall type needs more room above it. The ceiling type must sit on the ceiling and blows down.
- **What works there: the ceiling type, screwed to a level ceiling in front of the bed space,** 305 mm from any wall or panel, with nothing that burns within 0.9 m below it and the curtain well to the side. It does not blow at the bed. **The climate study must say if that still warms the sleepers.**
- **On the rear wall over the window: the wall type, only with its top 254 mm under the ceiling** and no blind, curtain or cable near its sides or within 0.9 m in front. **A blind in the window just below is not shown to be allowed: use a shade outside or between the panes there.**
- **Both makers' texts leave sleeping next to it, and trailers, unanswered.** An electrician must accept it.

**Weight:** heaters about 5 kg, wiring, breakers, contactor, relays and alarm about 4 kg, ASSUMED. The 1.5 kg plug-in heater goes. **Net about 7.5 kg.**

## 5. Inspection list, before each winter

1. Frost loops 1 and 2, one after the other: ice water, lamp out, all chargers stop.
2. **The room unit's 48.8 V relay:** a test button feeds it a low test voltage; the second contactor must open. A stuck wall thermostat gives no sign, so this is the last guard.
3. Warmer cut-outs: sleeve probe in 45 °C water, must trip, reset by hand.
4. Bond: under 0.1 ohm from each metal case to the earth bar.
5. Ground-fault breakers: test button, monthly.
6. Shore-loss alarm: pull the plug with the switch armed.

**The room unit's two contactors:** the wall thermostat works the first one, the 48.8 V relay the second in the same line. A lamp lights when the unit draws current without being called, so one welded contactor shows and cannot empty the battery.

## 6. Battery fire test

The full report is not public. The tester's two-page [summary](https://eg4electronics.com/wp-content/uploads/2024/08/EG4-LifePower4-48V-v2-UL9540A-Test-Verification-of-Conformity.pdf) is (SOURCED, Intertek, 2024, model SR-48-100-LP4-IN-02, 470 x 442 x 154 mm, 44 kg, tests of one module):

- One cell was heated until it ran away. **A second cell followed. A third vented.** It stayed inside the pack.
- Peak heat 11.8 kW, 53.5 L of burnable gas counted as methane, 0.6 kg lost. **The gas can burn.**
- The tester says a test of the complete unit is still needed. **So SAF-01 stays open:** our sealed box with six packs is such a unit.
