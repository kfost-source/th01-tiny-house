# Climate control: what runs, in which order, and what happens when it fails

**Draft on paper, 2026-12-25. Read by one separate reviewer, 15 findings, all worked in; the corrections still need a second review. Nothing here has been programmed as written, built or tested, and it does not make the house safe.** For the shorter gooseneck.

Sources, all PROVISIONAL: climate decisions on `gate1/dark-days` (`dark-days-and-damp.md`, `second-heat.md`), control logic on `gate1/controls` (`software/control/`), the whole-house simulation on `gate5/digital-twin`, `gate2/refrigerant-sleeves`; the rules in `requirements/`; the [handbook cards](../handbook/README.md). **Where they disagree the line carries an N- or M-number and nothing is settled here,** unless the project lead has decided it (04:49 UTC and before): see [disagreements-2.md](disagreements-2.md) and [mismatches.md](mismatches.md). Where a line has such a mark, the stricter order is written, and the owner decides.

**Changed since 04:56 UTC; climate has read an earlier state down to section 6 (05:22 UTC) and its corrections are in, sections 7 on not:** no diesel heater, no electric heaters, no wet-pad fan, no mushroom box in the first build; fresh air by the newest air page (`gate2/quiet-air`); night lines of SYS-006. What still names one of them elsewhere is out of date.

## The machines

**Known to the controls?** means that a signal or an output for it exists in `signals.csv` or `logic.py`. **Five of the thirteen are not, and F2 only in part.** Their steps below are wishes until someone wires them (**N-21**). Climate's own list with half, watts and stops is announced (`reports/gate-2/machines.md`, gate2/cold-nights) and will replace this table.

| Short | Machine | Supply | With no controller | Known to the controls? |
| --- | --- | --- | --- | --- |
| RU | Room unit, cools and heats, stops at -25 °C outdoors | Half A | Runs on its own thermostat | Yes |
| GU | Garden unit | Half B | Its own thermostat | **No** |
| DH | Dehumidifier | Half B, can be switched | Off | Yes |
| F1 | Air exchanger, 15 L/s, **all of it into the rooms** (air page) | Half A | On, by relay | Yes, as "fan 1" |
| F2 | Second supply fan, 7.5 or 10 L/s, with its own damper | Half B | Starts when F1 gives no air for 60 s, by relay | Partly: the controls think it is a full 15 L/s fan, **N-21** |
| BF | Bed fan, 20 L/s of room air to the bed | Unstated | Unstated | **No** |
| GV | Garden vent damper | 24 V, spring shuts it | Shut | Yes |
| HD | Hood | Half B | Off | Permit only |
| SF | Shower fan | Unstated | Unstated | **No** |
| DF | Doorway fan from garden to rooms, by hand | Battery side | Off | **No** |
| PH | Preheater in F1's intake, 1 kW, shore power only | Shore | **Must be off without airflow, by its own cut-out** | **No** |
| OS, GS | Outside screens, garden screen | By motor or by hand | Stay where they are | Yes |

## Always true, whichever mode

0. **People first.** "Everybody leaves" starts with the alarm. Machine steps in the same table run by themselves at the same time; nobody stays to do them.
1. **Stronger beats weaker:** smoke, then battery gas (all fans **off**, SAF-14), then refrigerant (outdoor-air fan **on**), then carbon monoxide (**all fans off too, dampers shut, everybody out**), then heat or cold, then stale air, then damp, then saving power or water. Smoke and carbon monoxide now ask the same of the fans (M-28, climate and bed fire, 05:04 UTC). **The places of battery gas and refrigerant are a proposal, N-17 and N-42.** Carbon monoxide and refrigerant together: see the table "Two things at once".
2. **Never together:** DF with a refrigerant alarm, or with a gas sensor that is not healthy (SAF-25).
3. **Hard-wired parts always win.** Software may stop a machine sooner, never keep it running against them.
4. A sensor that is missing counts as the dangerous case. Two of three room thermometers decide.
5. A fan is on only when its **airflow** switch says so.
6. After smoke, fire, carbon monoxide or gas nobody goes back in until the fire service or a technician says so; after carbon monoxide the meter must also show under 9 ppm. A reset button is no permission.

## 1. Home

Rooms 20 to 25 °C. Garden 22 °C, 70% at most, less in frost.

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | **F1 on**, 15 L/s into the rooms, BF 20 L/s to the bed | F2 starts after 60 s without air. Warning. **Both out, or the power gone, and nobody knows why: everybody out at once, no airing;** F1 hangs on one battery half and F2 on the other, so it may be the battery (N-52). A bed window wide open is for one dead fan, or stale air with the power on (the hand vent in the front door is out). **It is for people awake: a fall of 2.2 m, and nothing holds them** |
| 2 | Carbon dioxide 1,000 ppm: F1 full; 1,400: F2 too, its way-out damper shut while F1 runs; 2,000: alarm, GV may open | One sensor out: the higher one counts and a warning shows. The separate alarm needs no software and sounds at 2,000 ppm (setting in the program still to be changed, **N-25**) |
| 3 | **RU** heats under 19.7, cools over 25.3 °C | **RU out in the cold: GU may help, but alone it does not count as heat** (SYS-006). Forecast low under 10 °C: nobody sleeps here, get up and leave within 2 hours. Cooling: sequence 5, step 5 |
| 4 | **GU** follows the garden | Lamps down, garden doors open, DF on **only if** the gas sensor is healthy and quiet. The garden then follows RU |
| 5 | **DH** on when rooms pass 53% or the garden its limit | GV above 80% and 3 °C outdoors. Lamps off: the twin saw 75% in the rooms because half A's lamps stayed on (**N-38**) |
| 6 | Shower: SF until dry. Cooking: HD, only with **its own flap proven open,** not the desk window (climate, 05:22 UTC; the flap is still to be drawn) | In warm rain HD makes damp worse (back in the band after 93 minutes with HD alone, 58 with no fan, 39 with SF alone; SIMULATED, **N-38**) |
| 7 | Night, 22 to 6 h: lamps and dosing machine off, F1 at its quiet speed | Noise budget: [ICD-08](ICD-08-garden-sleeping.md) |

## 2. Away

As Home, with 12 to 27 °C, hood off, dosing off, water for the garden only. **Nobody who cannot leave alone, pets included, is left inside when the forecast is above 30 °C** (SAF-21) or under -20 °C (SYS-006). **In force until the gas test of SAF-23, so now: in any forecast of frost no child, helpless person or pet stays without an able adult** (SYS-006). The controls' Away mode is set "for pets": **N-46**.

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | F1 on; nobody inside, so F2 is only the spare | Message, no hurry |
| 2 | OS down before leaving if 22 °C or more is forecast; in for wind | Bare glass, step 3 has to work harder |
| 3 | RU holds 27 °C. Garden and lamps run on | Message at 28 °C from the separate heat alarm. Lamps off, GS down, GV opens when it is cooler outside. Plants may die; a pet is in danger |
| 4 | Cold: RU at 12 °C, GU helps | Message at 9 and 8 °C. **There is no other heat. In frost water must be drained before leaving**, water heater's breaker off first (card 4); nobody is there to do it later. **Under -25 °C both units stop, the fans go on and no alarm sounds:** in the simulated house in Minneapolis six nights in three winters fell under 5 °C that way (twin, 164417c). A line of its own is needed: fans down, message |
| 5 | Any alarm | A message must go out by a way that needs no server (heat alarm's own phone link). Loss of the server or of four controllers sent none (twin) |

## 3. Towing

| Order | Before the wheels turn | If it fails |
| --- | --- | --- |
| 1 | PH off and cold, hob off | READY stays dark |
| 2 | RU, GU, DH, HD, SF, lamps, dosing off | GU and SF have no road contact, **N-21** |
| 3 | All windows shut, the bed windows above all (exhaust of the truck, SAF-23). OS and GS in and locked | READY dark; ladder and vents are not on the controls' list (M-47) |
| 4 | F1 and F2 off by the road contact, **F2's dampers spring shut**, GV shut and locked | The contact stops F1 only: a second one is to be drawn, **N-40** |
| 5 | Garden pump runs from half B (M-19) | Alarm in the cab after 30 minutes without flow. Stop, wet the roots by hand |
| 6 | **Both battery gas pipes folded down and caught:** a person looks at each, and the cab shows each one down (raised 4.97 m, height limit used 4.11 m) | A pipe up, a broken wire or a lost link: nobody drives. Not wired yet |

Nobody rides in the house. Smoke, gas and carbon monoxide alarms stay live on their own batteries, but **no way for the driver to hear them is drawn (N-40)**. 

**On arrival, before anyone goes in:** engine off, or the truck 10 m away. Read the smoke, gas and carbon monoxide alarms from outside; no way to do so is drawn (N-40). An alarm that sounded on the road: nobody goes in (SAF-45). After an engine has run near the house, air it for 10 minutes until the meter reads under 9 ppm, then enter (SAF-23). **Raise both battery gas pipes, lock them, look at both, do the blow test; before that nobody sleeps there.** An hour between the end of the drive and anyone sleeping (road, ASSUMED). Then F1, then heat or cooling at 18 to 26 °C, then water.

## 4. Deep cold

Starts at 0 °C outdoors. **Two climate units are the only heat.** **The controls have no forecast (N-27).**

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | GV shut below 3 °C (2 in SAF-22, **N-35**). Garden limit falls with the outdoor temperature. Lamps a quarter in Winter mode | Damper stuck open: shut by hand, cover. Garden cannot dry: gutters, wipe the skylight corner |
| 2 | RU heats. HD off unless cooking | GU helps the rooms, if its gas sensor is healthy and quiet |
| 3 | Under -7 °C the preheater of F1 (PH) warms the air, on shore power only; **on battery it is locked off** (air page). It may be hot only while F1's airflow switch says there is air | Core frozen: warning. People get up and leave, or open a window. F1 starts again only after a person has thawed and reset it |
| 4 | Power short: **F1 stays on** (16 W; it saves more heat than it costs), BF to the bed. F2 stays the spare | F1 stops: F2 starts by itself. BF stops: 1,380 ppm at the bed behind a curtain with 15 L/s, 2,700 behind a door with 100 cm² (allowed 1,800; air page, CALCULATED). So the door stands open for sleeping. **A dead bed fan means nobody sleeps there** (project lead, 05:15 UTC) |
| 5 | **Outdoors or forecast under -20 °C: everybody has left within 2 hours, awake or not, even with both units working** (SYS-006 asks it with the diesel heater out, and it is always out now). Below -25 °C RU stops | Drain first only if nobody is in danger. **Then no source of heat is left** |
| 6 | **Forecast low under the line: sleeping ends.** On shore power 0 °C with both units, +5 °C with one, until an air test allows -5 and +2 (DEC-058). On battery 10 °C, in force until the night lock is accepted; after that by climate's table below. On shore power only with 90% in both halves at bedtime | A unit fails at night: the line for what still works counts at once. Under it: get up, leave within 2 hours |
| 7 | **Shore power lost while people sleep on it, or a half at 80% in frost: an alarm with its own battery wakes all.** Get up at once, dress, to the warm vehicle, and leave | Alarm drawn twice, still to be built: electrical and [ICD-13](ICD-13-cold-night-alarm.md), **N-43, N-47, N-48** |
| 8 | **RU and GU both out in frost: everybody leaves within 2 hours. Only if nobody is in danger:** water heater's breaker off first, since it burns when empty (M-23), then drain (card 4) | Controls still say 15 hours, and alarm at -24 °C (**N-27**) |

**Charge at bedtime on battery, usable kWh above empty** (climate's table of 05:10 UTC, passed on by the twin thread, gate5/digital-twin 164417c; draft). Add 0.8 to each if the pack stops at 20% of its label. **The rule of 10 °C stays in force; the lines under it count only once the night lock is accepted:**

| Forecast low | Rooms' half | Other half | |
| --- | --- | --- | --- |
| Over 24 °C | 10 | 6 | |
| 16 to 24 °C | 6 | 6 | |
| 10 to 15 °C | 6.5 | 6 | |
| 7 °C | 8 | 6 | Lowest for an aged battery |
| 5 °C | 9 | 6 | Lowest with the room unit alone. Aged only with heat recovery proven in frost, and battery heaters off or an insulated box |
| 2 °C | 11 | 6 | New battery only, both units working. **Lower is not allowed on battery** (SYS-006) |

**With the battery of `decisions/DEC-055.md`, 11.8 kWh a half by its label instead of 14.3, the margins shrink.** The figures contain the untouched 20%, so they are compared with all a battery holds. New: 5 °C and nights over 24 °C still fit, **2 °C (11 to 11.8) needs a full battery, no margin, so do not count on it.** Aged, 80% left, 9.4 kWh: **nights over 24 °C (10 to 10.8) are out.** Aged and cold, 72%, 8.5 kWh: **7 °C (8 to 8.8) is on the edge,** 10 °C fits. CALCULATED here after a separate reader's correction; climate has to give the table for 11.8 kWh.

**If a half dies: everybody out at once (N-52).** The hours of heat left, about 6 at 5 °C and 5 at 2 °C, only protect the house.

## 5. Heat wave

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | OS down **before** the heat, from 22 °C outdoors. Garden window bare while cooling works | By hand, 5 minutes. Above 10 m/s of wind they come in, GS too, also on a hot day: **the house then counts as without shade** (N-33), so step 5 comes sooner |
| 2 | RU holds 25 °C, 27 when saving. GU holds the garden. Never set to 28: the alarm sounds there | Step 5 |
| 3 | F1 on, GV shut while it is hotter outside than in | Hot air comes in; shut GV by hand |
| 4 | Battery: hob and water heater wait. Half A empties first in heat, half B stays above 72% (twin). Hot battery box stops charging | "No power for cooling" is announced 4 hours ahead: go to a cool place in time |
| 5 | **Cooling lost, or a room at 28 °C:** alarm. **First children, older, ill and pregnant people and pets leave.** By themselves at the same time: lamps off, OS and GS down. Then the others shut the screens by hand, and open the garden doors and start DF **only with a healthy, quiet gas sensor** | The controls' alarm text does not name that condition, **N-18** |
| 6 | **Not back within 30 minutes, or 30 °C on either thermometer: everybody leaves.** The separate alarm sounds without software. **The program f1f3ec2 calls at once only if both read over 30:** one reading low delays it to 30 minutes | Told late, 20 minutes remain to 32 °C at noon in Phoenix with bare glass (SIMULATED) |
| 7 | Somebody cannot leave: **nobody shelters at the bed in heat** (climate, 05:04 UTC). Call the emergency number and leave by any means | The wet-pad fan is out of the design. SAF-21 stays "not met" (N-37) |

## 6. Smoke

### Smoke inside

| Order | Step | Who acts | If it fails |
| --- | --- | --- | --- |
| 1 | All linked alarms sound, lights on. **Everybody leaves now** | Alarms' own batteries | Alarm at the bed and one just outside |
| 2 | F1, F2 off | One relay each | One stuck relay: that fan feeds the fire with 15 L/s. Others stop |
| 3 | BF, HD, SF, DF off | **Nobody: not wired.** BF would blow smoke at the pillow. HD stops too, until a fire engineer has answered (decided, provisional) | **N-19** |
| 4 | RU, GU, DH off | Relay for RU only. **GU has none**, though its air box now hangs in the rooms | **N-19** |
| 5 | Hob and PH off | Relay for the hob announced by controls. **PH without air stays hot:** its own cut-out must act | |
| 6 | Dampers of F2 and GV shut by spring. Lamps, pumps, dosing off | Controllers dead or alive | |
| 7 | Nobody goes back in | People | Bed windows |
| 8 | **Nothing restarts by itself, in an empty house too** (project lead, 05:02 UTC). Fans and RU only after a release as in rule 6, and then a reset by a person at the house. Stricter than SAF-22, which allows a return after a single sensor's alarm | The program (f1f3ec2, in review) still brings RU back after 30 quiet minutes. **An empty house may then freeze after a false alarm:** the message must say so | **N-19, N-20** |

With no fan running, stale air builds up. In a fire that is the smaller danger. **No alarm counts as false** until the fire service or a technician has said so (SAF-45); only then does anyone go in and reset.

**A smoke alarm in an empty house in frost also stops the heat until a person resets it.** Simulated for Minneapolis, nights under -18 °C, 1,500 W in the house: under 5 °C after 6.9 hours at the shortest with the garden running, 3.6 without (twin, 164417c). That is why water is drained before leaving in frost.

### Smoke outside (wildfire)

No mode and no sensor exists (**N-36**). By hand: leave while the way is clear. Meanwhile F1 and F2 off with their dampers shut, GV and windows shut, SF and HD off, RU and GU go on (they only move inside air). BF off. **60 minutes at most**, then air is needed: card 9. At 2,000 ppm carbon dioxide wins over smoke outside; above 5,000 nobody stays.

## 7. Refrigerant leak

The gas (R-454B) burns and is heavier than air. **SAF-25 is unmet on paper.** **Troughs and drained boxes are both gone (05:28 UTC, provisional): each unit hangs bare, as the maker builds them: 150 mm free above, 120 at each side, underside 1,998 mm over fixed furniture**, electrical devices 1 m away, not beside the front door, no seat below or within 1.5 m in the air stream. **The sensor always has power: saving power never switches a unit off completely.** **No 120 V unit was found that states a sensor of its own (789397e), so the house brings one beside each unit,** with a relay that stops the compressor and a mixing fan; still to be chosen. The older figures are for a trough (share of the burnable amount at the worst place, 25% allowed: 23% at best with a level trough, 27% leaning 0.3°, 34% at 1°, 45 to 50% if it spills over a quarter of its length; all of it in the garden about 40% on average). No line of the control logic knows a leak; a relay in the garden is described, and it does the opposite of step 4 (**N-17**).

| Order | Step | If it fails |
| --- | --- | --- |
| 0 | **No detachable joint of the refrigerant pipes indoors, all joints outside** (climate, 05:22 UTC) | Still to be drawn. The coil and its soldered joints stay indoors, so a leak is still possible |
| 1 | A sensor in **each** unit (rooms and garden) and one low in the garden trips | A dead or missing sensor counts as a leak for DF and as a fault for people. No sensor or no power: nothing holds the gas back any more, so people leave |
| 2 | **Both compressors stop.** The gas fans at both units, 110 L/s each, run on as always (SAF-25; ICD-07, provisional, not switched on before a technician confirms). **Open, climate:** what the units' own fans do | The older figures for a trough, 18 to 23% in the garden and up to 32, do not hold for it |
| 3 | Hob, PH, DH, water heater, both lamp banks and the dosing machine off, **by relays outside the gas area.** People switch nothing | No relay cuts both banks (M-02); PH and DH are in no relay list yet |
| 4 | **DF does not start. Garden doors stay shut** | It would push gas to the people (M-50) |
| 5 | F1 and F2 on, outdoor air helps. HD stops and its flap shuts, SF does not start | Provisional until a technician confirms |
| 6 | BF, DF and the mixing fans under the ceiling off (ICD-07, SAF-14). GV: still to be decided | The controls' plan keeps BF on, **N-17** |
| 7 | From the first second: sound "gas, get out". Everybody leaves by the front door, or by a bed window if in doubt. No switch, no flame | No sound exists yet (M-34) |
| 8 | Do not press the red switch: it stops F1 (M-39) | |
| 9 | Back in only after a technician has measured. Then heat or cooling has been lost too: sequence 4 or 5 from outdoors | On a hot or cold day that means another place to stay |

**A leak in the outdoor part** gives no indoor alarm: the unit just stops cooling. That looks like "cooling lost", where people are told to open the doors and start DF. Only the healthy indoor sensors tell the two apart.

## Battery gas (beside the seven)

Not asked for as a sequence, but its fans do the **opposite** of a refrigerant leak, so the two may never share one "gas" signal.

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | Alarm, everybody leaves at once, away from the battery. A burning or venting lithium battery can go up again hours later | Smoke alarms follow |
| 2 | **All room fans off,** all dampers shut (SAF-14). No fan at the battery until a fire engineer decides ([ICD-14](ICD-14-floor-battery.md)) | Programmed in f1f3ec2, in review; the relays are still to be shown wired. It still starts a fan at the battery, which must go, **N-42** |
| 3 | **By wire everything off that can spark or heat:** RU, GU, DH, hob, PH, water heater, garden lamps, dosing machine, the pack's warmers, charging, then the inverters. **Exit lights and sirens come on first. Room lamps are not switched;** the program still switches them on at every alarm | Programmed, in review (f1f3ec2): fans, room unit, hob. The garden unit's output has nothing behind it; the rest is not wired, **N-42** |
| 4 | Nobody goes back before the release of SAF-45 | |

## One battery half goes dark, or both

Cause still unknown: it may be the first sign of a failing cell. **Everybody out at once, no airing, no waiting, also from the bed (N-52).** Nobody goes in to change over until the cause is known. The sirens have two batteries, each exit light its own ([ICD-14](ICD-14-floor-battery.md), section 4). If the cause is known and harmless (a person switched it off), changing over keeps the house from freezing. No alarm for it is wired.

## Carbon monoxide

Climate's decision, bed fire agrees, 05:04 UTC. Provisional. No burner is left in the house, so it comes from an engine outside, a fire or the battery.

| Order | Step | If it fails |
| --- | --- | --- |
| 1 | Alarm at the pillow, 75 dBA, **without the home server:** 10 ppm for an hour, 9 over 8 hours, or 35 within 60 s | A second alarm in the rooms, linked |
| 2 | **Everybody out at once.** The door stays open behind them, **if there is no smoke or fire** | A bed window |
| 3 | **All fans off, the gas fans at the climate units too (provisional, climate is asked), dampers shut, both climate units off.** An engine outside would be drawn in | The program still says "full"; one stuck fan blows on |
| 4 | **The bed door never shuts for carbon monoxide alone** | It would lock people in with the gas |
| 5 | Nobody back in before the release of SAF-45 **and** a meter under 9 ppm. Only a person resets the fans | |

## Two things at once

| Both | Which wins | State |
| --- | --- | --- |
| Carbon monoxide and refrigerant | **Everybody out.** Fresh-air fans would thin the refrigerant but draw exhaust in; provisionally all fans off, because people are out and nobody is helped by them | **Open, climate and a technician, N-17** |
| Smoke or battery gas, and carbon monoxide | No conflict any more: fans off, all leave. **The bed door shuts for smoke, never for carbon monoxide alone** | Decided for now, M-28 |
| Smoke and refrigerant | Smoke: fans off, all leave | Proposal, N-17 |
| Battery gas and refrigerant, or one gas alarm of unknown kind | Fans off, all leave | Proposal, N-42 |
| Leak and heat | Leak: doors shut, DF off, all leave | Decided for now, M-50 |
| Leak and deep cold | Leak: all leave, warm place first | Proposal, N-17 |
| Heat and strong wind | Wind: screens in, house counts as without shade, people leave earlier | Decided for now, M-44 |
| Heat and smoke outside | Open windows need outside air, smoke forbids it: leave | Open, N-36 |
| Carbon monoxide and deep cold | Everybody out, all fans off. RU and GU stop too (climate, 05:22 UTC); the program lets them run. The house cools down with nobody in it | Pipes may freeze; not drained by itself |
| Stale air and cold | Air: bed window wide until the meter reads under 1,500; if one fan is dead it stays open. Both dead: out. Too cold for that: leave | Card 9, N-44 |

## What has to be proven

Each table row is one test in the simulated house once the controls know the machine: **fault it before the step, during it, and stuck in the wrong place.** Smoke, battery gas and the refrigerant leak come first.
