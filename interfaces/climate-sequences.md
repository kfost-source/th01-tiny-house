# Climate control: what runs, in which order, and what happens when it fails

**Draft on paper, 2026-12-25. Read by one separate reviewer, 15 findings, all worked in; the corrections were not reviewed again. Nothing here has been programmed as written, built or tested, and it does not make the house safe.** For the shorter gooseneck.

Sources, all PROVISIONAL: climate decisions on `gate1/dark-days` (`dark-days-and-damp.md`, `second-heat.md`), control logic on `gate1/controls` (`software/control/`), the whole-house simulation on `gate5/digital-twin`, `gate2/refrigerant-sleeves`; the rules in `requirements/`; the [handbook cards](../handbook/README.md). **Where they disagree the line carries an N- or M-number and nothing is settled here:** see [disagreements-2.md](disagreements-2.md) and [mismatches.md](mismatches.md). Where a line has such a mark, the stricter order is written, and the owner decides.

## The machines

**Known to the controls?** means that a signal or an output for it exists in `signals.csv` or `logic.py`. **Seven of the sixteen are not.** Their steps below are wishes until someone wires them (**N-21**).

| Short | Machine | Supply | With no controller | Known to the controls? |
| --- | --- | --- | --- | --- |
| RU | Room unit, cools and heats, stops at -25 °C outdoors | Half A | Runs on its own thermostat | Yes |
| GU | Garden unit | Half B | Its own thermostat | **No** |
| DH | Dehumidifier | Half B, can be switched | Off | Yes |
| F1 | Air exchanger, 15 L/s, 10 of them to the bed | Half A | On, by relay | Yes, as "fan 1" |
| F2 | Second supply fan, 7.5 or 10 L/s, with its own damper | Half B | Starts when F1 gives no air for 60 s, by relay | Partly: the controls think it is a full 15 L/s fan, **N-21** |
| BF | Bed fan, 30 L/s of room air to the bed | Not said | Not said | **No** |
| GV | Garden vent damper | 24 V, spring shuts it | Shut | Yes |
| HD | Hood | Half B | Off | Permit only |
| SF, MF | Shower fan, mushroom fan | Not said | Not said | **No** |
| DF | Doorway fan from garden to rooms, by hand | Battery side | Off | **No** |
| BH | Diesel backup heater | Own 12 V battery | Wall thermostat, on at 8 °C, off at 10 | Yes |
| SH | Two fixed electric heaters, shore power only | Shore | Own thermostats | **No** |
| WP | Wet-pad fan at the bed, 100 L/s | Heater's 12 V battery | By hand | **No** |
| OS, GS | Outside screens, garden screen | By motor or by hand | Stay where they are | Yes |

## Always true, whichever mode

0. **People first.** "Everybody leaves" starts with the alarm. Machine steps in the same table run by themselves at the same time; nobody stays to do them.
1. **Stronger beats weaker:** smoke, then battery gas (all fans **off**, SAF-14), then refrigerant (outdoor-air fan **on**), then carbon monoxide (fans full), then heat or cold, then stale air, then damp, then saving power or water. Smoke before carbon monoxide is decided for now (M-28). **The places of battery gas and refrigerant are a proposal, N-17 and N-42.**
2. **Never together:** BH with HD or SF (SAF-23, M-01), and by climate's stricter rule MF too, which SAF-23 allows (**N-22**). BH with an open window near its exhaust (M-54, **N-34**). DF with a refrigerant alarm, or with a gas sensor that is not healthy (SAF-25).
3. **Hard-wired parts always win.** Software may stop a machine sooner, never keep it running against them.
4. A sensor that is missing counts as the dangerous case. Two of three room thermometers decide.
5. A fan is on only when its **airflow** switch says so.
6. After smoke, fire, carbon monoxide or gas nobody goes back in until the fire service or a technician says so. A reset button is no permission.

## 1. Home

Rooms 20 to 25 °C. Garden 22 °C, 70% at most, less in frost.

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | **F1 on**, 15 L/s, 10 to the bed | F2 starts after 60 s without air. Warning. Both out: alarm at the bed, open the hand vent and a bed window (card 9) |
| 2 | Carbon dioxide 1,000 ppm: F1 full; 1,400: F2 too; 2,000: alarm, GV may open | One sensor out: the higher one counts and a warning shows. The separate alarm needs no software; it is set to 2,500 in the controls, 2,000 in the rule (**N-25**) |
| 3 | **RU** heats under 19.7, cools over 25.3 °C | Heat: BH from 12 °C (**N-30**). Cooling: sequence 5, step 5 |
| 4 | **GU** follows the garden | Lamps down, garden doors open, DF on **only if** the gas sensor is healthy and quiet. The garden then follows RU |
| 5 | **DH** on when rooms pass 53% or the garden its limit | GV above 80% and 3 °C outdoors. Lamps off: the twin saw 75% in the rooms because half A's lamps stayed on (**N-38**) |
| 6 | Shower: SF until dry. Cooking: HD, only with the desk window open and BH off | No lock from BH to SF and MF is drawn, **N-22**. In warm rain HD makes damp worse (back in the band after 93 minutes with HD alone, 58 with no fan, 39 with SF alone; SIMULATED, **N-38**) |
| 7 | Night, 22 to 6 h: lamps and dosing machine off, F1 at its quiet speed | Noise budget: [ICD-08](ICD-08-garden-sleeping.md) |

## 2. Away

As Home, with 12 to 27 °C, hood off, dosing off, water for the garden only. **Nobody who cannot leave alone, pets included, is left inside when the forecast is above 30 °C** (SAF-21) or under -20 °C (SYS-006). The controls' Away mode is set "for pets": **N-46**.

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | F1 on; nobody inside, so F2 is only the spare | Message, no hurry |
| 2 | OS down before leaving if 22 °C or more is forecast; in for wind | Bare glass, step 3 has to work harder |
| 3 | RU holds 27 °C. Garden and lamps run on | Message at 28 °C from the separate heat alarm. Lamps off, GS down, GV opens when it is cooler outside. Plants may die; a pet is in danger |
| 4 | Cold: RU at 12 °C, then BH at 9.5 °C | Message at 9 and 8 °C. **In frost water must be drained before leaving**, water heater's breaker off first (card 4); nobody is there to do it later |
| 5 | Any alarm | A message must go out by a way that needs no server (heat alarm's own phone link). Loss of the server or of four controllers sent none (twin) |

## 3. Towing

| Order | Before the wheels turn | If it fails |
| --- | --- | --- |
| 1 | BH off, 4 minutes of run-down, cold | READY stays dark |
| 2 | RU, GU, DH, HD, SF, MF, lamps, dosing off. Boxes with mushrooms shut | GU, SF and MF have no road contact, **N-21** |
| 3 | All windows shut, the bed windows above all (exhaust of the truck, SAF-23). OS and GS in and locked | READY dark; ladder and vents are not on the controls' list (M-47) |
| 4 | F1 off, **F2's damper springs shut**, GV shut and locked | Controls leave F2 free to run on the road; climate shuts its damper. A fan against a shut damper, **N-40** |
| 5 | Garden pump runs from half B (M-19) | Alarm in the cab after 30 minutes without flow. Stop, wet the roots by hand |

Nobody rides in the house. Smoke, gas and carbon monoxide alarms stay live on their own batteries, but **no way for the driver to hear them is drawn (N-40)**. 

**On arrival, before anyone goes in:** engine off, or the truck 10 m away. Read the smoke, gas and carbon monoxide alarms from outside; no way to do so is drawn (N-40). An alarm that sounded on the road: nobody goes in (SAF-45). After an engine has run near the house, air it for 10 minutes until the meter reads under 9 ppm, then enter (SAF-23). Then F1, then heat or cooling at 18 to 26 °C, then water.

## 4. Deep cold

Starts at 0 °C outdoors; the strict part when the forecast low is under -20 °C. **The controls have no forecast (N-27).**

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | GV shut below 3 °C (2 in SAF-22, **N-35**). Garden limit falls with the outdoor temperature. Lamps a quarter in Winter mode | Damper stuck open: shut by hand, cover. Garden cannot dry: gutters, wipe the skylight corner |
| 2 | RU heats. HD off unless cooking | BH |
| 3 | BH starts at 12 °C in the controls; the twin and SAF-22 ask for 18 in the rooms (**N-30**). One hour of RU without success also starts it | One new start after 10 minutes, then locked until a person looks (climate). The controls keep asking, or wait 6 hours (**N-31**). Never lit again by itself after carbon monoxide |
| 4 | Power short: strict saver. F1 off, F2 with 7.5 L/s asleep, 10 awake, into the rooms at BH's warm outlet, BF to the bed | F2 stops: **F1 starts by itself.** BF stops: 1,620 to 1,730 ppm at the bed behind a curtain (allowed 1,800), 2,680 behind a door with 100 cm² (not allowed), SIMULATED |
| 5 | Below -25 °C RU stops, and F1's own damper shuts most of the time to defrost | BH alone. Only one source of heat is left |
| 6 | **Forecast under -20 °C: nobody sleeps in the house**, except on shore power with both SH tried that evening, and not under -25. No hot water while both run | One SH out: leave that evening. No place for SH at the bed is found |
| 7 | **Shore power lost while people sleep on it: both SH stop together.** With BH running: an alarm with its own battery wakes all, and again at 15 °C; one stays awake, all pack, leave at first light or within 6 hours (climate). No house power either: BH's battery lasts 16 to 30 hours and no fan runs, so a bed window stays open or all leave | **No such alarm is drawn, and the controls do not know SH: N-43** |
| 8 | **BH and RU both out: everybody leaves within 2 hours.** Under -20 °C also when only BH is out. **Only if nobody is in danger:** water heater's breaker off first, since it burns when empty (M-23), then drain (card 4) | Controls still say 15 hours, and alarm at -24 °C (**N-27**) |

Fuel: go when 8 L are left (card 4), or when only one full 10 L can is left (climate). **N-28**

## 5. Heat wave

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | OS down **before** the heat, from 22 °C outdoors. Garden window bare while cooling works | By hand, 5 minutes. Above 10 m/s of wind they come in and the glass is bare (M-44, **N-33**) |
| 2 | RU holds 25 °C, 27 when saving. GU holds the garden. Never set to 28: the alarm sounds there | Step 5 |
| 3 | F1 on, GV shut while it is hotter outside than in | Hot air comes in; shut GV by hand |
| 4 | Battery: hob and water heater wait. Half A empties first in heat, half B stays above 72% (twin). Hot battery box stops charging | "No power for cooling" is announced 4 hours ahead: go to a cool place in time |
| 5 | **Cooling lost, or a room at 28 °C:** alarm. **Children, older, ill and pregnant people and pets leave now.** By themselves at the same time: lamps off, OS and GS down. The others help the screens by hand, then open the garden doors and start DF, **only with a healthy, quiet gas sensor** (order: **N-45**) | The controls' alarm text does not name that condition, **N-18** |
| 6 | **Not back within 30 minutes, or 30 °C: everybody leaves.** The separate alarm sounds without software | Told late, 20 minutes remain to 32 °C at noon in Phoenix with bare glass (SIMULATED) |
| 7 | Nobody can leave: WP on, **bed window shut, a living room window open**, curtain drawn, water by hand 2 to 3 L an hour | Runs about 20 of the 24 hours asked, and off in outdoor smoke. SAF-21 at 50 °C is **not shown**. **N-37** |

## 6. Smoke

### Smoke inside

| Order | Step | Who acts | If it fails |
| --- | --- | --- | --- |
| 1 | All linked alarms sound, lights on. **Everybody leaves now** | Alarms' own batteries | Alarm at the bed and one just outside |
| 2 | F1, F2 off | One relay each | One stuck relay: that fan feeds the fire with 15 L/s. Others stop |
| 3 | BF, WP, HD, SF, MF, DF off | **Nobody: not wired.** BF would blow smoke at the pillow | **N-19** |
| 4 | RU, GU, DH off | Relay for RU only. **GU has none**, though its air box now hangs in the rooms | **N-19** |
| 5 | BH stops through its own run-down | Stop loop | |
| 6 | Dampers of F2 and GV shut by spring. Lamps, pumps, dosing off | Controllers dead or alive | |
| 7 | Nobody goes back in | People | Bed windows |
| 8 | **Nothing restarts by itself.** Fans, BH and RU only after a release as in rule 6, and then a reset by a person | The controls let RU back once 10 minutes have passed **since the smoke began** and the detector is quiet, so perhaps the moment it goes quiet; BH 30 minutes after the smoke | **N-19, N-20** |

With no fan running, stale air builds up. In a fire that is the smaller danger. **No alarm counts as false** until the fire service or a technician has said so (SAF-45); only then does anyone go in and reset.

### Smoke outside (wildfire)

No mode and no sensor exists (**N-36**). By hand: leave while the way is clear. Meanwhile F1 and F2 off with their dampers shut, GV, windows and hand vent shut, SF, HD, MF, BH and WP off, RU and GU go on (they only move inside air). **60 minutes at most**, then air is needed: card 9. At 2,000 ppm carbon dioxide wins over smoke outside; above 5,000 nobody stays.

## 7. Refrigerant leak

The gas (R-454B) burns and is heavier than air. **SAF-25 is not met on paper** (share of the burnable amount at the worst place, 25% allowed: 23% at best with a level trough, 27% leaning 0.3°, 34% at 1°, 45 to 50% if it spills over a quarter of its length; all of it in the garden about 40% on average). No line of the control logic knows a leak; a relay in the garden is described, and it does the opposite of step 4 (**N-17**).

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | A sensor in **each** box (room and garden unit) and one low in the garden trips | A dead or missing sensor counts as a leak for DF and as a fault for people. No sensor, no power: the flap opens when the unit's fan stops, and the trough spreads the gas |
| 2 | **That unit's compressor and fan stop**, the flap to the trough opens | Fan runs on: 18 to 23% in the garden, up to 32 if all leaks within a minute (SIMULATED) |
| 3 | Lamps, hob, DH, sockets near the floor: no new switching. Lamps off by a relay outside the garden | No relay cuts both banks (M-02) |
| 4 | **DF does not start. Garden doors stay shut** | It would push gas to the people (M-50) |
| 5 | F1 stays on, outdoor air helps. HD, SF, MF and BH do not start; BH running: stop it | BH takes its flame air from outdoors, but its blower moves room air. **Not studied, N-17** |
| 6 | BF, F2, GV, WP and the **other** unit's fan: **not decided.** BF blows room air to the pillow, and an older answer to M-02 says it is never cut; that was for a leak in the garden only | **N-17** |
| 7 | From the first second: sound "gas, get out". Everybody leaves by the front door, or by a bed window if in doubt. No switch, no flame | No sound exists yet (M-34) |
| 8 | Do not press the red switch: it stops F1 (M-39) | |
| 9 | Back in only after a technician has measured. Then heat or cooling has been lost too: sequence 4 or 5 from outdoors | On a hot or cold day that means another place to stay |

**A leak in the outdoor part** gives no indoor alarm: the unit just stops cooling. That looks like "cooling lost", where people are told to open the doors and start DF. Only the healthy indoor sensors tell the two apart.

## Battery gas (beside the seven)

Not asked for as a sequence, but its fans do the **opposite** of a refrigerant leak, so the two may never share one "gas" signal.

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | Alarm, everybody leaves at once. A burning or venting lithium battery can go up again hours later | Smoke alarms follow |
| 2 | **All room fans off,** all dampers shut (SAF-14). Only the bay's own fan runs, outdoors | The controls keep fan 1 on in Emergency, **N-42** |
| 3 | BH stops and may not start (SAF-22) | Its stop loop has no gas contact and the panel's permit looks at smoke and carbon monoxide only, **N-42** |
| 4 | Nobody goes back before the release of SAF-45 | |

## Two things at once

| Both | Which wins | State |
| --- | --- | --- |
| Smoke and carbon monoxide | Smoke: fans off, all leave | Decided for now, M-28 |
| Smoke and refrigerant | Smoke: fans off, all leave | Proposal, N-17 |
| Battery gas and refrigerant, or one gas alarm of unknown kind | Fans off, all leave | Proposal, N-42 |
| Leak and heat | Leak: doors shut, DF off, all leave | Decided for now, M-50 |
| Leak and deep cold | Leak: all leave, warm place first | Proposal, N-17 |
| Heat and strong wind | Open | M-44 |
| Heat and smoke outside | WP and windows need outside air, smoke forbids it: leave | Open, N-36 |
| Carbon monoxide and deep cold | Fans at full and everybody out. BH stays locked, RU heats on | Pipes may freeze; not drained by itself |
| Stale air and cold | Air: bed window wide until the meter reads under 1,500; if a fan is dead it stays open. Too cold for that: leave | Card 9, N-44 |

## What has to be proven

Each table row is one test in the simulated house once the controls know the machine: **fault it before the step, during it, and stuck in the wrong place.** Smoke, battery gas and the refrigerant leak come first.
