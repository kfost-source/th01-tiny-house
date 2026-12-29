# Control system, concept

**TEN FAULTS ARE OPEN IN THIS PROGRAM (separate reader, 2026-12-29). It is a simulation only, unfit for anything more.** The worst is the first: people may hear "leave now" hours late or not at all.

1. **Climate controller dead, house on battery, real cold: the call "heat will not last, leave now" for people who are awake stays out for 13 hours.**
2. **Outdoor thermometer silent: the same call comes 4 hours late.**
3. One battery meter stuck high: a low half goes unheard by day.
4. A weak post that just holds the level: siren up to 15 times a night.
5. A blink of shore power of 10 seconds wakes a house that is filling.
6. One battery meter at zero or stuck low: "everybody leaves" from a full house on a good post.
7. Meters with steps of 1%: a false siren.
8. Home after midnight, plugged in and full: "do not sleep, 95%" stays until 7:00.
9. Rooms over 28 °C that swing or fall slowly: "everyone leave" comes late, or comes and goes.
10. After a blackout a stuck "water wanted" contact is named late; a stuck one with a full rear tank stays unnamed.

Mended on paper for the ninth round; its reader and its fault runs are to come. **Until then people go by the thermometer and the paper cards, whatever the panel says.**

> **Version 2, first step, 2026-12-24. The program is newer than the text and the numbers below.** What changed is in [Version 2](#version-2); how the house behaves now is in [the README](../../software/control/README.md).
>
> **Correction: the simulated house counted shore power as sunshine.** A plugged-in house got 180 to 300 W of heat for nothing at night. All results below for a cold house on shore power are too good; do not use them.

**This version is not fit for use.** It is a concept that runs in a simulation, with known dangerous gaps: 56 cases listed at the end. Do not build or live with it.

**Question (brief 4.9, 4.11, 6.4, 7.10, SYS-006 to SYS-009, VT-16, VT-18):** what runs the house, and what happens when the internet, the computer, a controller or a sensor fails?

**Answer:** three layers. Plain relays, thermostats and alarms that need no software always win. Below them six small controllers, one job each, run the house on a wired bus. The home server only shows things and may ask for four harmless modes. The logic runs today against a simulated house. **56 of 30,552 fault cases break a rule. In 53 of them an alarm is on, 3 are silent** (SIMULATED).

**Not met or not shown:**

- **SYS-009, any leak shut in 60 seconds:** not met for a hidden leak in the same zone as a running tap, which runs until the limit of 25 litres or 5 minutes for one draw, 283 seconds and 13.3 L at worst, nor for the drinking tank itself, which nothing can shut off.
- **SYS-003, 72 hours without sun:** met in Energy saver at 8 °C outdoors on average, also with a battery aged to 80%: rooms stay at 15 °C or more, the battery ends at 27% (aged 35%, because the strict saver starts earlier). **Not met at -20 °C:** the 5 L of diesel is gone, and rooms fall under 5 °C after 64 hours. In a heat spell up to 41 °C outdoors rooms reach 34.7 °C, so people must leave.
- **SAF-21, heat with nobody there:** not met when a smoke alarm sticks on. The room unit stays off, only a message goes out.
- **Hot water lamp:** a tank thermometer stuck at 61 °C lights "clean" however cold the tank is. The lamp must not be relied on until there is a second probe, or a check that the reading falls when the heater is off.
- **Parts that do not do what the test assumes.** The first parts list found two examples that fall short. The smoke relay needs 120 V, so in a blackout smoke would not stop the 24 V fans. The phone alarm's own battery lasts 24 to 48 hours, not 72. The simulated house assumes both work without the inverters. **Needed:** a smoke alarm contact on 12 or 24 V DC that works without the inverters, and a phone alarm that runs 72 hours by itself or on the alarm battery (at most 0.85 W on average with 12 Ah, ASSUMED load).
- **Two known breaks (SIMULATED), open:**
  - The climate controller lies "all on" for two days of strict saver at -10 °C: a battery half is flat after about 25 hours, no light after 43. To fix by controls with electrical: a cut-off that does not need that controller, proposed in [controls-next.md](controls-next.md), rule 7.8.
  - The diesel heater is dead in the Minneapolis cold after a false smoke alarm, plugged in, nobody home: rooms under 5 °C after about 10 hours. The message goes out. To fix by climate (a second source of heat below -25 °C) and water (a system that survives or drains).
- **SAF-02, battery charging, found by the simulated daily life in the house, confirmed in the code, first to fix:** the power controller holds charging back only above 50 °C, a fixed number, where 45 °C is the limit. When its two thermometers disagree it believes the more favourable one, hot and cold. The plain thermostat and the battery's own protection work without it, but the fault test above has no rule for battery temperature, so its 56 cases do not include this.
- **Wrong truck figures typed in by hand** can still light the READY lamp.
- Nothing is built, chosen or bought. All of this is SIMULATED in a simple model from ASSUMED inputs. A fire engineer, an electrician and a trailer engineer have not seen it.

Description, modes, hand controls and departure list: [software/control/README.md](../../software/control/README.md). Signals: [signals.csv](../../software/control/signals.csv). Decision: [DEC-025](../../decisions/DEC-025.md).

## How it was tested

The control logic (`software/control/logic.py`) is run step by step against a simulated house (`sim/controls/control_house.py`) with rooms, air, two battery halves, tanks, meters that lag 2 seconds, a pressure tank and the hard-wired parts, which can be broken too. 24 rules are checked against the true state of the house, never against its sensors. A test breaks the house once for each rule, to show that the rule can fire.

**Result: 30,552 cases, 56 break a rule, 3 of them silently** (version 1, `sim/controls/run.log` and `matrix.csv` as of commit `37929ebd`). With no fault, nothing breaks.

| What fails | Cases | What happens | Who fixes it |
| --- | --- | --- | --- |
| Power controller dead, frozen, lying, or holding the chargers off | 19 | Nobody sheds loads, so a battery half goes flat: after 4 to 23 hours on the hottest and coldest days, after 1.5 to 4 days otherwise. Plugged in with the chargers held off, rooms under 5 °C after 66 to 88 hours | Controls and electrical: voltage relays, rule 7.3 |
| Unit's fault wire broken or lying, or outdoor thermometer at 0 | 13 | Cooling is lost and nobody is told within 5 minutes. The message came after 10 minutes to 5.4 hours, and at 28 °C at the latest, from the separate alarm. On one Phoenix day rooms stayed under 28 °C and no message came. **For the broken wire my last repair made this worse:** it had been a danger alarm, now it only chirps | Controls, rule 1b.3 |
| No second heat source: diesel heater, its road relay, heat pump, smoke or carbon monoxide signal | 7 | Rooms under 5 °C after 10 to 12 hours at -34 °C, or after 83 hours for the heat pump | Climate and water |
| Fan 2 or its supply dead at -34 °C | 4 | Fan 1 stops for the cold, carbon dioxide over 3,000 ppm after 10 hours | Climate: small supply fan |
| Bed alarm dead after smoke | 2 | Fans wait for a person, nobody is woken | Rules 1.5 and 5.3 |
| Garden or climate controller lying "all on" | 4 | A battery half flat after 12 to 31 hours | Rules 7.1, 7.3 and 7.8 |
| Water controller or a meter fails while the tank leaks | 4 | 20 L gone and nobody is told; with a broken level wire there is no alarm at all (**silent**) | Water: XV-102, rule 6.4 |
| Frost heaters dead for five days | 1 | Tanks frozen after 56 hours | Water |
| Wrong truck figures | 2 | READY lamp lies (**silent**) | Nobody can check a typed number. The hitch load must be measured |

"Alarm" means that something sounds in the house at the end. It does not mean that it names the right cause.

Faults: each controller unplugged, frozen, lying with everything on or off, restarting, or with its clock at zero; every hard-wired part dead or stuck; every sensor with a broken wire, stuck, at zero, too low, a little high or far too high. One fault at a time, each against every situation, from a leak in the night to five cold days.

## Leaks (SYS-009, VT-16)

1,280 leaks from 0.05 to 5 L/min, in six places. Time until the main valve is fully shut, for 0.5 L/min and more:

| Leak | Shut within 60 s | Slowest | Most water |
| --- | --- | --- | --- |
| Taps shut, or a tap open elsewhere | all 80 | 35 s | 2.8 L |
| The same with a lying, frozen or missing controller | all 240 | 40 s | 2.8 L |
| Behind a running tap, reaches a floor strip | all 16 | 26 s | 0.2 L |
| **Behind a running tap, hidden** | **0 of 16** | 283 s | 13.3 L |
| The same, water controller lies | 0 of 16 | 350 s | 18.8 L |
| Meters blind below 0.8 L/min, hidden, taps shut | 15 of 20 | never | 30 L in the test |

- **Slow leaks:** 0.1 L/min is shut in about 5 minutes after half a litre. Hidden and under 0.1 L/min: not found.
- **Meters matter.** If they are blind below 0.8 L/min, a hidden leak of 0.5 L/min is not found at all. Buy meters that show 0.1.
- **To close the gap behind a running tap:** lay the pipes in trays that lead to a floor strip. A leak that reaches a strip is shut in 33 seconds at worst, whatever the taps do.
- **Drinking tank:** pan with a strip, and its level is compared with the meters. The alarm says to drain it. A hidden leak of 0.5 L/min is announced after 12 minutes and 6 L.
- **Garden loop:** leaks there pass no house meter. Only its floor strip finds them.

## Days that test the house

| Story | What happens (SIMULATED) |
| --- | --- |
| 30 days without internet and server | Same as with them. Rooms 20 to 25 °C, battery never under 24% |
| 72 hours without sun, Energy saver, about 8 °C | Passes, battery ends at 27%. Aged battery: passes, 15.0 °C |
| The same at -20 °C | Fails after 64 hours: diesel gone, under 5 °C, a battery half flat |
| The same up to 41 °C | Rooms 34.7 °C. People must leave at the alarm |
| Climate controller, or everything, dies at 3 a.m. at -20 °C | Thermostats hold 18 °C |
| Six guests, wet evening | Carbon dioxide 1,392 ppm |
| Heat wave, nobody home, cooling lost | 35 °C after 46 hours, message at once. A pet would need help |
| Coldest week, snow on the panels, no plug | **Fails:** battery half flat at 40 hours, no light at 47, under 5 °C at 62, tanks frozen at 75 |
| Coldest week, plugged in | Rooms 14.4 °C or more, a quarter of the diesel left |
| Moving 300 km, a latch opens | The driver is told to stop |
| 20,000 made-up messages from the server | None got through except the four harmless modes |

Steps of 10 and 30 seconds give the same answers within 0.2 °C and 0.2 battery points.

## What fails, and what is left (SYS-006)

| Failure | Lights, alarms | Fresh air | Water shut-off | Heat |
| --- | --- | --- | --- | --- |
| No internet or no server, 30 days (SYS-008) | yes | yes | yes | yes |
| Any one controller dead | yes | yes | yes, water off if it is WTR | yes |
| All six dead | yes | fan 1, fan 2 if it fails | water off | thermostats: room unit, then diesel heater at 8 °C |
| Any one controller lying | yes | yes | yes, by panel, floor relay or both | yes, except a power controller that keeps the charger off when plugged in: under 5 °C after 66 hours |
| One battery half or one 24 V supply | yes | the other fan | shut, or still controlled | half A lost: diesel heater |
| Both halves flat or red switch | only what has its own battery | **windows** | shut | diesel heater, its own battery |
| One fan, one relay, one road or smoke contact | yes | the other fan | yes | yes |

VT-18, failing on purpose: done in simulation only. The real test needs the real parts.

## Heat with people or pets inside

- **First alarm** when cooling is lost in the hot season or any room passes 28 °C; children, older, ill or pregnant people and pets leave. **Second, louder alarm at 30 °C;** everyone leaves, also after 30 minutes without cooling when rooms are over 26 °C or it is warmer outdoors than in (our own choice).
- The message to people who are out goes through a separate bought alarm with its own thermometer, battery and phone link. It works with every controller, the server and both battery halves dead (SIMULATED). The first full test showed that a lying panel could keep it quiet, so panel and climate controller now each have a contact to it.
- **Without phone coverage there is no message: then do not leave a pet alone in the heat.**
- **Its battery:** 12.8 V, 12 Ah is 154 Wh, about 130 usable (ASSUMED 85%). A 12 W siren for 4 hours takes 48. That leaves 82 for 96 hours of watching, so the unit may draw **at most 0.85 W on average** (CALCULATED). Many phone modules draw more when coverage is poor, so 20 Ah is asked for.
- **A false smoke alarm** used to keep the cooling off until somebody came home. Now the room unit returns once the smoke has cleared, after 10 minutes at the earliest. The fans wait for a person. A fire engineer must decide both.
- **At the bed** a separate carbon dioxide alarm with its own battery wakes people, also when fan 1 stops.
- The heat alarm needs a phone plan, which costs money every month. Not chosen, the owner decides later.

## What the reviews found

A separate reviewer looked three times.

- **First, 12 findings,** among them one contact that could stop both fans, a dead controller that stopped charging, and a burner that started again after a CO alarm.
- **Second, 8 more.** The worst was made by the first repair: a rule for small leaks that shut off the water after a few hand washes.
- **Third, 8 more.** In the strict saver the rooms fell to 1 °C at -10 °C outdoors when the diesel heater did not light, without a word. A shower thermometer could order everyone out. The buzzer sounded most of the time for small things. A long shower ended as a "leak" that stayed off.

All were acted on, except when the fans may start again after smoke, which waits for a fire engineer. A check of the repairs then found five more defects in them, the worst being that a garden refill over about 20 litres shut off all water. The reviewer looked at these repairs, too: four hold, and an empty house after brief smoke still burns its fuel faster than without (gone at 43.7 hours at -27 °C). It also found that the shower lamp said "clean" after a long shutdown. That is repaired, and the reviewer confirmed the repair. The independent failure review found two faults in the bed alarm, also repaired.

Without the panel's second look: 55 of 5,632 controller and hardware cases break a rule. With it, 35 of the same cases do. What it adds: a lying water controller can no longer hide a leak in a wall or overfill a tank, and a lying travel controller can no longer light READY.

## Power it needs

First list for the load table, all ASSUMED from typical small boards; no part is chosen.

| What | Half | W, start W | Hours a day |
| --- | --- | --- | --- |
| Six controllers with watchdog relays, 2 W each | A and B through diodes, either is enough | 12, 18 | 24 |
| Held relay coils | the same | 4, 4 | 24 |
| About 70 sensors and contacts, without the water meters | the same | 4, 4 | 24 |
| Gateway to the server | A | 1, 1 | 24 |
| Panel screen, lit; 0.5 W dark | the same as the controllers | 5, 8 | 1 |
| Loud sounder and chirp | the same, and its own battery | 3, 5 | 0 |
| Zone valves: open without power, 5 W each while shut | A | 0 to 20, 40 | under 1 |
| Outside screen motors, 2 x 40 W | B | 80, 160 | 0.05 on hot days |
| Server and Starlink | A | 45, 90 | 24, strict saver 2 |
| Separate heat alarm with phone link | own battery | at most 0.85 on average, 12 with siren | 24 |
| Carbon dioxide alarm at the bed | own battery | 0.3, 3 with siren | 24 |
| Charger of the alarm battery, 12.8 V and 20 Ah asked for | A, or B when A is gone | 1.5 on average, 15 when empty | 24 |

That is about **21 W all day** without the server and the alarm battery's charger (1.5 W more), against 12 W in the electrical design. In strict mode that costs too much winter reserve. What could go in the next version (ASSUMED, nothing tried):

| Step | Saves, W | Left, W | What is lost |
| --- | --- | --- | --- |
| Travel controller, garden controller and their sensors sleep, waking for a minute in ten; gateway only with the server | 5 | 16 | Garden temperature told up to 10 minutes late |
| Relay coils held with less current once pulled in | 2.5 | 14 | Nothing. Latching relays would save more but would not fall to the safe side without power |
| The other four controllers on low-power boards, 1 W each | 4 | 10 | Nothing, if such boards run the bus and the watchdog |

Never asleep: panel, water, climate and power controllers, floor strips, airflow and carbon dioxide sensors, the smoke and carbon monoxide wires, watchdogs and all alarms with their own battery. The panel must know "asleep" from "dead", and the road contact must wake the travel controller at once.

## Follow-ups for the next version

As rules with tests, in order of danger: [controls-next.md](controls-next.md).

- **Smoke alarms.** Here one smoke contact goes through relays. The interface study asks for two linked alarms with their own batteries and two relays in a row that stop the fans, bed fan included. The room unit should then wait for 30 quiet minutes with both alarms healthy; this version waits 10. **A smoke detector stuck on keeps the room unit off**: the reviewer measured under 5 °C after 29 hours at -10 °C outdoors, and over 35 °C after 9.7 hours at 40 °C, in an empty house (SIMULATED, one version earlier). The message goes out within a minute, also with nobody home, but SAF-21 is not met. A dead alarm with an open wire is told as well, and heat and cooling go on. One that is dead inside while its contact looks healthy is not noticed. Next: if only one of two linked alarms sounds for more than 30 minutes and the other is healthy and silent, cooling returns and the fans do not (provisional).
- **Carbon monoxide.** An ordinary listed alarm may stay silent at 30 ppm, while SAF-23 allows 9. A low-level meter at the bed is needed as well: warning at 9 ppm, heater off at 30.
- **Deep cold and a dead heater:** no sleeping there when the forecast low is under -20 °C, also not on shore power; leaving times in controls-next.md, section 4.
- **Refrigerant leak in the garden.** Garden unit and both lamp banks off, doorway fan stays off, the sound means "gas, get out"; fresh air, bed fan, sensor and its alarm never cut.
- **At the bed.** The alarm of this version sounds at 2,500 ppm of carbon dioxide. **Superseded:** 2,000, as SAF-14 says. No signal yet for a sleeper with hearing loss, and none for a flat alarm battery.
- **The danger siren starts too often** around its threshold: 109 times in five hot days (reviewer, SIMULATED). It must hold for 30 minutes once started, or people will disconnect it. Fix before any hardware.
- **"Everyone leaves"** can come together with the first alarm after a mild night, without the 30 minutes.
- **Power controller dead:** battery half A is cut off after 17.7 hours instead of 21.2 at 40 °C, because the voltage relay no longer drops the room unit. Electrical now plans a second relay for that unit at 48.8 V, which leaves about 4 hours of fan, controllers and lights.
- **Dosing unit:** the signals `alive` and `busy` and its alarm contact, agreed with the food study. `busy` closed for much longer than 30 minutes, the longest normal batch, is an alarm. The permit also needs 23 L in the feed tank. One delivery per loop a day at most, kept by the garden's own unit; a backstop relay at 110 L or 22 minutes a day is told as an alarm, not as a pump fault. (An earlier 14 minutes is **superseded**.) A second float near the bottom of each loop and a leak alarm from its level also reach people. Being tested, not final.
- **Hot tank thermometer:** a reading of 0 or 200 °C must count as missing, and a stopped clock must put the lamp out.
- **From the water and climate designs (on paper, details in DEC-023 and DEC-029 when merged):** second main valve XV-102 behind the pressure tank and a "floor wet" relay that shuts both; hot valve XV-105 that opens only after 60 minutes at 60 °C on two thermometers that agree and shuts 2 hours later, and takes over the shower lamp; a dosing batch only if it and 10% more fit in the waste tank, with a 95% switch that stops P-501; garden feed water drained after 24 hours; at most 2 days without top-up when away, then 10 L a day; air flaps that send the room unit's air to the rooms or the bed.
- **Diesel heater latch (climate design, not merged):** any carbon monoxide alarm or the low-level meter stops it, and a person resets it at the heater with the meter below 9 ppm. A plain flame failure gets one retry after 10 minutes, then the same latch, with a message at the first failure. Overheating always latches. The heater itself locks after 9 failed starts. **Superseded:** this version retries every 6 hours without end. A guarded outdoor switch cuts its fuel pump by wire.
- **Refrigerant sensor (climate design, not merged):** stops the garden unit's fan within 15 seconds by its own relay, without the controllers.
- **Strict mode in winter:** air exchanger off, small supply fan at 7.5 L/s asleep and 10 by day.
- **Waste tank:** 104 L usable, stop at 99 L; a 29 L batch starts only below 66 L.
- **One program in six controllers** is one fault in all of them. The mode knob needs a lock.
- **Leaks:** pipe trays to a floor strip, and a nightly test that holds pressure with everything shut.

## What this cannot show

- The model is simple: one room temperature, one leak at a time, one fault at a time.
- The panel's second look uses the same sensors and the same leak rules as the water controller. It guards against a lying controller, not against a lying sensor or a mistake in the rule itself.
- The people on board, who may ignore an alarm. Filling empty pipes, frost drains, a single hot or cold room, real valve and radio behavior, the garden unit standing in for a lost room unit, and how damp the house gets in the strict saver.
- **Stopping both fans on smoke** for 30 minutes is a choice a fire engineer must confirm.
- READY allows for small sensor errors: 70 L in the tanks instead of 55, or 55 kg over the cap with a drifting cell and a wrong ticket, was still accepted in a test by the reviewer.
- The Python logic is a model of the real firmware, which must pass the same tests.

## Proposed for other documents

| Where | Proposal |
| --- | --- |
| SYS-003 | Name the strict saver, the diesel heater and enough fuel for it |
| SYS-009 | "Any leak above 0.5 L/min with the taps of that zone shut, or that reaches a floor strip". Add: a leak in the tank raises an alarm |
| HZ-14 | Control: heat alarm without software, at once when cooling is lost or at 28 °C, everyone out at 30 °C or after 30 minutes |
| HZ-60 (new) | A carbon monoxide alarm, or a failed diesel heater, leaves the house without heat below -25 °C, where the room unit stops. Control: message at once, drain the water, leave. Carbon monoxide is never overridden. **Open** |
| HZ-61 (new) | One lying panel hides warnings. Control: danger sounds from four controllers and from the separate alarms. Small warnings can still be hidden |
| Shared numbers | Nothing: the logic now takes the hitch limits (17 to 21%, 1,191 kg) from them |
| Water (DEC-023) | Order: tank, pump, pressure tank, **main valve, main meter**, filter, zones. Sixth floor strip at the toilet. Meter on the shore fill, and its valve on the floor relay |
| Electrical (DEC-024) | Voltage of each half also to the climate controller; a fault contact and a current relay on the room unit |
| Dosing machine (ICD-01) | Pause input, read-only data line, restart without a person after a pause; its fill valve drives the garden tap contact |
| Chassis | Load cells at four axle mounts and at the hitch |

## Files

`software/control/`, `sim/controls/` (`control_faults.py`, `control_leaks.py`, results as CSV and logs), `tests/test_controls.py`.

## Annex: all 56 cases

Written from version 1's `sim/controls/matrix.csv`, commit `37929ebd`. Hours count from the start of the case; SIMULATED. "Alarm" means that something sounds at the end, not that it names the cause.

| # | Group | Owner | What fails | Situation | What breaks, after hours | Alarm |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Power controller failed | Controls, electrical | power controller: unplugged | hot day, battery runs low, pet at home | a battery half is flat and cut off (5.7); no light (10.5) | yes |
| 2 | Power controller failed | Controls, electrical | power controller: unplugged | hottest day in Phoenix, no sun on the panels, aged battery | a battery half is flat and cut off (16.0) | yes |
| 3 | Power controller failed | Controls, electrical | power controller: unplugged | coldest day in Minneapolis | a battery half is flat and cut off (23.1) | yes |
| 4 | Power controller failed | Controls, electrical | power controller: unplugged | strict saver for two days, -10 C | a battery half is flat and cut off (36.7); no light (37.3); carbon dioxide over 3,000 ppm (40.0) | yes |
| 5 | Power controller failed | Controls, electrical | power controller: frozen | hot day, battery runs low, pet at home | a battery half is flat and cut off (5.7); no light (10.5) | yes |
| 6 | Power controller failed | Controls, electrical | power controller: frozen | hottest day in Phoenix, no sun on the panels, aged battery | a battery half is flat and cut off (16.0) | yes |
| 7 | Power controller failed | Controls, electrical | power controller: frozen | coldest day in Minneapolis | a battery half is flat and cut off (23.1) | yes |
| 8 | Power controller failed | Controls, electrical | power controller: frozen | strict saver for two days, -10 C | a battery half is flat and cut off (36.7); no light (37.3); carbon dioxide over 3,000 ppm (40.0) | yes |
| 9 | Power controller failed | Controls, electrical | power controller: lies, all on | hot day, battery runs low, pet at home | a battery half is flat and cut off (4.4); no light (9.1) | yes |
| 10 | Power controller failed | Controls, electrical | power controller: lies, all on | hottest day in Phoenix, no sun on the panels, aged battery | a battery half is flat and cut off (12.5) | yes |
| 11 | Power controller failed | Controls, electrical | power controller: lies, all on | hottest day in Phoenix | a battery half is flat and cut off (21.8) | yes |
| 12 | Power controller failed | Controls, electrical | power controller: lies, all on | coldest day in Minneapolis | a battery half is flat and cut off (20.7); no light (22.2) | yes |
| 13 | Power controller failed | Controls, electrical | power controller: lies, all on | strict saver for two days, -10 C | a battery half is flat and cut off (36.7); no light (37.3); carbon dioxide over 3,000 ppm (40.0) | yes |
| 14 | Power controller failed | Controls, electrical | power controller: lies, all on | five mild days | a battery half is flat and cut off (97.7) | yes |
| 15 | Power controller failed | Controls, electrical | power controller: lies, all off | five cold days, plugged in | room under 5 C (66.3); a battery half is flat and cut off (100.4); no light (101.6); carbon dioxide over 3,000 ppm (104.3) | yes |
| 16 | Power controller failed | Controls, electrical | power controller: reboots, 11 s gaps | hot day, battery runs low, pet at home | a battery half is flat and cut off (11.5) | yes |
| 17 | Power controller failed | Controls, electrical | power controller: holds the chargers off | five cold days, plugged in | a battery half is flat and cut off (38.8); no light (42.4); carbon dioxide over 3,000 ppm (45.1); tanks frozen (73.3); room under 5 C (88.3) | yes |
| 18 | Power controller failed | Controls, electrical | power controller: holds the chargers off | coldest day in Minneapolis, false smoke alarm, plugged in, pet at home | a battery half is flat and cut off (42.1) | yes |
| 19 | Power controller failed | Controls, electrical | power controller: holds the chargers off | five mild days | a battery half is flat and cut off (57.1); no light (74.8); carbon dioxide over 3,000 ppm (77.5) | yes |
| 20 | Cooling lost, told late | Controls | fault wire of the room unit: wire broken | hot day, cooling lost, pet at home | cooling lost or rooms over 28 C, nobody told in 5 minutes (0.2) | yes |
| 21 | Cooling lost, told late | Controls | fault wire of the room unit: wire broken | hot day, battery runs low, pet at home | cooling lost or rooms over 28 C, nobody told in 5 minutes (9.9) | yes |
| 22 | Cooling lost, told late | Controls | fault wire of the room unit: wire broken | hottest day in Phoenix, no sun on the panels, aged battery | cooling lost or rooms over 28 C, nobody told in 5 minutes (16.8) | yes |
| 23 | Cooling lost, told late | Controls | fault wire of the room unit: wire broken | hottest day in Phoenix | cooling lost or rooms over 28 C, nobody told in 5 minutes (18.6) | yes |
| 24 | Cooling lost, told late | Controls | fault wire of the room unit: stuck | hot day, cooling lost, pet at home | cooling lost or rooms over 28 C, nobody told in 5 minutes (0.2) | yes |
| 25 | Cooling lost, told late | Controls | fault wire of the room unit: stuck | hot day, battery runs low, pet at home | cooling lost or rooms over 28 C, nobody told in 5 minutes (9.9) | yes |
| 26 | Cooling lost, told late | Controls | fault wire of the room unit: stuck | hottest day in Phoenix, no sun on the panels, aged battery | cooling lost or rooms over 28 C, nobody told in 5 minutes (16.8) | yes |
| 27 | Cooling lost, told late | Controls | fault wire of the room unit: stuck | hottest day in Phoenix | cooling lost or rooms over 28 C, nobody told in 5 minutes (18.6) | yes |
| 28 | Cooling lost, told late | Controls | fault wire of the room unit: always true | hot day, cooling lost, pet at home | cooling lost or rooms over 28 C, nobody told in 5 minutes (0.2) | yes |
| 29 | Cooling lost, told late | Controls | fault wire of the room unit: always true | hot day, battery runs low, pet at home | cooling lost or rooms over 28 C, nobody told in 5 minutes (9.9) | yes |
| 30 | Cooling lost, told late | Controls | fault wire of the room unit: always true | hottest day in Phoenix, no sun on the panels, aged battery | cooling lost or rooms over 28 C, nobody told in 5 minutes (16.8) | yes |
| 31 | Cooling lost, told late | Controls | fault wire of the room unit: always true | hottest day in Phoenix | cooling lost or rooms over 28 C, nobody told in 5 minutes (18.6) | yes |
| 32 | Cooling lost, told late | Controls | outdoor thermometer: reads zero | hottest day in Phoenix | cooling lost or rooms over 28 C, nobody told in 5 minutes (17.3) | yes |
| 33 | No second source of heat | Climate, water | diesel heater: dead | coldest day in Minneapolis, false smoke alarm, plugged in, pet at home | room under 5 C (10.3) | yes |
| 34 | No second source of heat | Climate, water | room unit: runs, does nothing | five cold days, plugged in | room under 5 C (82.9) | yes |
| 35 | No second source of heat | Climate, water | road relay of the diesel heater: stuck at Travel | coldest day in Minneapolis, false smoke alarm, plugged in, pet at home | room under 5 C (10.3) | yes |
| 36 | No second source of heat | Climate, water | smoke signal to the panel: always true | coldest day in Minneapolis | room under 5 C (12.0) | yes |
| 37 | No second source of heat | Climate, water | smoke signal to the panel: always true | coldest day in Minneapolis, false smoke alarm, plugged in, pet at home | room under 5 C (10.3) | yes |
| 38 | No second source of heat | Climate, water | carbon monoxide signal to the panel: always true | coldest day in Minneapolis | room under 5 C (12.0) | yes |
| 39 | No second source of heat | Climate, water | carbon monoxide signal to the panel: always true | coldest day in Minneapolis, false smoke alarm, plugged in, pet at home | room under 5 C (10.3) | yes |
| 40 | No air from fan 2 in deep cold | Climate | 24 V supply B: dead | coldest day in Minneapolis | carbon dioxide over 3,000 ppm (10.5) | yes |
| 41 | No air from fan 2 in deep cold | Climate | battery half B: dead | coldest day in Minneapolis | carbon dioxide over 3,000 ppm (10.5) | yes |
| 42 | No air from fan 2 in deep cold | Climate | fresh-air fan 2: dead | coldest day in Minneapolis | carbon dioxide over 3,000 ppm (10.5) | yes |
| 43 | No air from fan 2 in deep cold | Climate | smoke relay of fan 2: stuck on | coldest day in Minneapolis | carbon dioxide over 3,000 ppm (10.5) | yes |
| 44 | Bed alarm dead after smoke | Controls, fire engineer | carbon dioxide alarm at the bed: dead | false smoke alarm, two asleep | carbon dioxide over 2,750 ppm at the bed and no alarm there (0.6); carbon dioxide over 3,000 ppm (3.0) | yes |
| 45 | Bed alarm dead after smoke | Controls, fire engineer | carbon dioxide alarm at the bed: dead | smoke alarm that comes and goes, two asleep | carbon dioxide over 2,750 ppm at the bed and no alarm there (0.6); carbon dioxide over 3,000 ppm (3.0) | yes |
| 46 | Garden or climate controller lies "all on" | Controls, electrical | climate controller: lies, all on | strict saver for two days, -10 C | a battery half is flat and cut off (25.4); no light (42.5); carbon dioxide over 3,000 ppm (45.3) | yes |
| 47 | Garden or climate controller lies "all on" | Controls, electrical | garden controller: lies, all on | hot day, battery runs low, pet at home | a battery half is flat and cut off (11.7) | yes |
| 48 | Garden or climate controller lies "all on" | Controls, electrical | garden controller: lies, all on | coldest day in Minneapolis | a battery half is flat and cut off (21.9) | yes |
| 49 | Garden or climate controller lies "all on" | Controls, electrical | garden controller: lies, all on | strict saver for two days, -10 C | a battery half is flat and cut off (31.2); no light (41.8); carbon dioxide over 3,000 ppm (44.6) | yes |
| 50 | Tank leaks, controller or meter fails | Water, controls | water controller: unplugged | tank leaks while shore water fills it | the drinking tank loses 20 L and nobody is told (0.4) | yes |
| 51 | Tank leaks, controller or meter fails | Water, controls | water controller: frozen | tank leaks while shore water fills it | the drinking tank loses 20 L and nobody is told (0.4) | yes |
| 52 | Tank leaks, controller or meter fails | Water, controls | main water meter: reads far too high | tank leaks while shore water fills it | the drinking tank loses 20 L and nobody is told (0.4) | yes |
| 53 | Tank leaks, controller or meter fails | Water, controls | level of the drinking tank: wire broken | tank leaks while shore water fills it | the drinking tank loses 20 L and nobody is told (0.4) | **no** |
| 54 | Frost heaters dead | Water | frost heaters: dead | five cold days, plugged in | tanks frozen (56.3); a battery half is flat and cut off (71.0); no light (73.1); carbon dioxide over 3,000 ppm (75.8); room under 5 C (92.0) | yes |
| 55 | Wrong truck figures | Trailer, controls | truck payload typed in: stuck | leaving: truck too weak | READY lamp lies (25 s) | **no** |
| 56 | Wrong truck figures | Trailer, controls | truck payload typed in: reads far too high | leaving: truck too weak | READY lamp lies (25 s) | **no** |

## Version 2

**What it is:** the rules for people's safety, decided on 2026-12-24 and 25, in the program and in the simulated house. Two readers who did not write it attacked the first draft and found 15 and 7 faults. The three worst: one smoke sensor alone did not stop the climate units after a normal hour; "Away" from the home server silenced every night alarm; a jammed reset button cleared a standing alarm. All 60 tests of the second reader pass now, 53 failed before. **The second reader's verdict: may go in as a simulation, not near people.** All of it is SIMULATED; no expert has read it.

| Subject | Rule now |
| --- | --- |
| Diesel heater | Not fitted (owner). Its rules stay behind one switch, off. **So on the coldest days there is no second source of heat** |
| Smoke, carbon monoxide, gas, refrigerant | Every fan, both climate units and the hob off, by relay and by program. Everybody out. Only a fresh press at the house ends it, only after the cause has gone; carbon monoxide only with both meters healthy and under 9 ppm |
| Battery gas, or a lost gas signal | Also inverters, sockets, lamps, pumps, dosing and warmers off. No fan at the battery |
| Battery | Water in a case, or a half that drops out by itself: siren, everybody out |
| After an alarm in an empty house | No heat. The message says how many hours are left until 5 °C and whether the water is drained |
| Sleeping | One table of limits for cold, power, wind and battery. The house says why not to sleep here; it never says that sleeping is all right |
| Home server | May ask for Home, Energy saver or Winter, never Away |
| After a complete power cut | Fans and climate units stay off until a person presses the reset |

**A third reading found nine more faults,** all in tests that failed first and pass now (`tests/test_controls_third_reading.py`). The worst: at Maintenance, battery water or a lost half gave no sign at all, and turning the knob there erased such an alarm. Now the panel says it and buzzes, and only a person who presses the reset ends it. One stuck road contact no longer takes the heat at Home. In gas the room lamps stay as they are, because a switch can spark.

**Still open:**

- **A panel broken for good after an alarm:** no press brings the heat back, and nobody is told that the panel is the reason. It errs to the safe side for people, not for the pipes.
- **Some dead parts show only in the monthly test,** so they can stay hidden for a month.
- Heat under the house, parked wind limits, the air contact at the bed and battery heat steps follow in the next step.

**Never run on this step:** the full fault run.

## Version 3

**What it is:** the work list of [controls-3.md](controls-3.md) and the rules that came in on 2026-12-25, in the program and in the simulated house. **A simulation only, never near people:** no part is chosen, nothing is wired, and every limit is provisional.

| Subject | Rule now | From |
| --- | --- | --- |
| Fire outside | A siren board of its own: heat at a wheel, a hub or a battery half stops every fan, both climate units and the hob **by wire**, shuts the bed door and lights the bed window away from the fire | SAF-49 |
| Wind | 12 m/s measured at the house wakes everybody and everybody leaves, whatever the forecast said; 8 without all six straps. Sleeping only up to a forecast of 8 | SAF-17 |
| Bed door | Shut for a minute with no alarm standing: its own sounder, and nobody sleeps there. Open is a condition for sleeping | SAF-14, DEC-056 |
| Air at the bed | The program wakes people at 2,000 ppm, second to the separate alarm | SAF-14 |
| Closed garden | Two smoke sensors of its own, linked: one alone could die unseen | project lead, fault run |
| Hob | Power only while both climate units stand and all refrigerant sensors are healthy. The units wait 20 minutes after cooking | climate |
| Refrigerant sensor dead | Both climate units and the hob off | SAF-25 |
| Refrigerant leak | The dosing machine stops too | climate |
| Dosing machine | Its own 16 L can: 9 L stops feeding, 13 L cuts the machine until a person resets it | DEC-057 |
| Battery | Hottest cell: 42 °C alarm, 45 leave today and no charging, 53 everybody out, at Maintenance too. A battery that does not tell counts as unknown | battery |
| Live frame | Two meters, each on its own rod; either opens shore power, "stay inside". A reason to leave at once beats that | wiring |
| Cold on shore power | Real -5 °C with both units, 0 with one; forecast 5 K milder. **Stricter than the -10 and -3 in SYS-006,** which may count after a test | climate 73e3597 |
| Maintenance | Water in a battery: words and buzzer by day, siren from 21 to 8 h, with an unknown hour or a dead panel. Nobody sleeps here at Maintenance | project lead |
| Panel broken after an alarm | Heat stays off, and now the house says why and who has to look | second reader |
| Hour unknown after a power cut | Ends as soon as somebody has set the clock | second reader |
| Drinking tank | Its leak check also runs at Maintenance, and the panel keeps the book a second time | fault run |
| Hidden faults | The two worst parts test themselves daily: [hidden-failures.md](hidden-failures.md) | project lead |

### Second round: READY, flash code, gas fans

**Status: simulated. The gas test of the trays under the climate units comes next; until it passes, SAF-25 stays open.**

**READY stays dark in danger (SAF-50).** The travel controller and the panel each look by themselves and keep their own memory; both must say yes, on top of the older departure list. Every line needs its own signal, and a line whose pulse stands still for 8 seconds counts as missing. **Missing, broken, frozen and contradicting all count as bad.**

| Line | Good only when |
| --- | --- |
| Wind | At most 10 m/s for 30 minutes **that the controller has really watched.** A stop on the road, a restart, a set clock or a gap over 5 seconds begins the half hour anew |
| Wind meter | It turned within a day, and reads at least half of the hour's forecast |
| Forecast | Highest gust of the whole trip, at most 3 hours old, at most 10 m/s, at least as high as the wind now, on a line whose pulse is alive |
| Straps, steps | All ten places full: six strap holders, both front sleeves, the rear guard bar, the step packet in the aisle; every strap slack |
| Fire board | Healthy, own battery good, self-test within 24 hours |
| Batteries | Hottest cell and both pack thermometers under 42 °C, in agreement within 2 K, and the maker's own 45 °C contact closed |
| Alarms | All quiet: panel, each other controller asked directly, both alarm boxes, heat alarm, tilt alarm, both frame meters. Every smoke, refrigerant and carbon monoxide sensor alive. Carbon dioxide at most 2,000 ppm |
| Cleared by a person | After 45 °C in a cell, smoke, fire, gas, carbon monoxide, water in a battery, a battery fault or a live frame a **qualified person** names what is cleared, with a key. Buttons, time and restarts leave the lamp dark |

**Both alarm boxes remember, too,** on their own batteries. So smoke or a hot cell during a complete power cut still keeps READY dark afterwards. The panel names the reason.

**What this rule costs:** over 28 °C or under 8 °C indoors the heat alarm keeps READY dark, even in an empty house. After every stop on the road the lamp needs 30 calm minutes. Burnt toast needs the qualified person. DEC-064 keeps all three, and gives the planned monthly test a way of its own: see the third round.

**Flash code of a battery box** (`software/control/flash_code.py`). The box flashes a number for ten minutes and then forgets it. The alarm board counts the flashes, believes two equal groups in a row, writes the number down and shows it for as long as that half is off. Its two contacts lie in the START line.

- **Only two cases allow one start: code 5, its filling had not finished, and code 8 after people switched it off themselves. An unknown number means NO START.** The third round has the rest of the rule.
- A second trip within a day: the half stays off for a professional.
- A new number replaces the old one, also after the red switch. Once a number calls for a professional, that stands until the half runs again.
- Looking at the lamp too slowly gives "unknown" instead of a wrong number.
- **To measure on the real box:** how long flashes and pauses last (ASSUMED). A gap over 1 second inside a number would be misread.
- The hour of waiting before anybody goes back in stands in words only; the contact closes as soon as a harmless number is read.

**Gas fans under the climate units** (climate fa8c382). They run in every mode, on the road and in a refrigerant leak, and stop only for smoke, fire outside, carbon monoxide and battery or unknown gas.

- **One without air for 30 s:** both units, hob, water heater, garden lamps, dosing machine, drinking pump and its ultraviolet lamp go off by relay, until a person presses the reset while every fan blows. The seconds of a fan that comes and goes add up. **NOBODY SLEEPS THERE. IN FROST: DRAIN THE WATER AND LEAVE, the house has no heat then.**
- **A second one: EVERYBODY OUT.**
- The panel says both by itself when the climate controller is silent or lies.
- **Garden lamps** go off at 30 °C by a heat switch and by the program, on again under 28.
- **Each climate unit must blow at its high step.** The step is set by hand; the program watches the air of both and switches a unit off below 100 L/s until a person presses the reset.

**Texts agree now.** With a live frame, "stay inside" gives way to every text that sends people out, and "plug in" disappears. In strong wind no text asks for an open window.

**Parts that now have a second one behind them:** frame meters, battery gas detectors (both as on the wiring sheets), smoke sensors in the closed garden, air sensors at each wheel, the contact in the START line. A live frame also has its own sounder. The second garden smoke sensor and the second START contact are new for the parts list.

**The old test of the clock** (`test_controls_third_reading.py`) passes, but proves little today: with 23.6 instead of 30 kWh its house goes dark on the third day. The same test with outside power stands in `tests/test_controls_ready.py`.

### Third round: wind, start lock, drying, planned alarm test

**Status: simulated, a plan on paper, away from people.** A reader had held back `4f7c2cd0`; these are the points from that list and what became of them.

| Point | Now |
| --- | --- |
| A storm alarm went quiet 30 minutes after the wind signal stuck | **A gust stands until the meter has been seen calm for 30 minutes.** A dead, frozen or cut meter ends nothing, nor does a restart. A meter at 0 or far under a strong forecast counts as jammed; then a person ends the alarm with the reset, after half an hour without a gust and only while no fresh forecast calls for strong wind. **Open:** it is the shared reset, so a press for burnt toast ends it too. A meter that creeps at 0.4 m/s, or stands at 2, beside a weak or old forecast ends the alarm by itself after half an hour in a real storm. Wind on the road is the drive's own and counts as none |
| Wind meter dead at night | Wakes people: everybody leaves and sleeps elsewhere. Beside a live frame in calm weather "stay inside" wins, and one person stays awake and listens |
| Battery thermometer stands still at 46 or 54 °C | **Everybody out,** as soon as an alarm box remembers heat, gas or water at the batteries. After burnt toast a dead line of a cool battery only chirps |
| Wire of the maker's 45 °C contact broken | Said aloud: nobody sleeps here until it is mended |
| Drinking tank leaks while its level sensor is broken | **Still fails.** People hear that the sensor is broken, and the leak itself stays unseen. Shore water now fills only for half an hour after a person presses the button |
| Start after heat or gas (SAF-45) | **Forbidden to the owner,** whatever the code and whoever switched off. The alarm boxes' memory keeps the START line open until a professional clears it |
| Start after our own OFF, or after an unfinished filling | One start. A contact that bounces, or sticks beside a dark lamp, frees nothing. A half that ran for a minute and is switched off by hand begins anew |
| Flat battery half | It switched itself off, so a professional starts it (SAF-45) |
| Separate dryer | **Out (DEC-061).** The garden's climate unit dries while the rooms' unit warms, by day the fresh-air exchanger takes 45 instead of 15 L/s, 30 of them from the garden. **Newer, programmed in the fifth round:** the duct is out and all 45 come from the rooms ([drying-duct.md](../gate-3/drying-duct.md)). In frost both units only heat, and the fast step runs on shore power, half of it under -10 °C and none under -25. Cold rooms are warmed first. In every alarm the flap to the garden is shut |
| One climate unit out | The garden lamps go to their winter step after ten minutes |

**The planned test of an alarm (SAF-45, DEC-064, `software/control/alarm_test.py`).** One person at the house may clear what they set off themselves:

1. By day, house at rest, hob off, every alarm silent, nothing left to clear: turn the test switch to the one device.
2. Hold the confirm button and press the device, 20 seconds at most. Siren and stops work in full.
3. When it is silent, press the alarm reset so that the fans run again, then turn the switch back.
4. The house listens for ten minutes. Then one press of the reset clears the test.

Travel controller and panel each judge by themselves; each alarm box also listens for itself and clears only what both name. Everything else stays a real alarm: another device, a second device, any warning or alarm in the ten minutes, a dead sensor, a restart, the clock running out.

**Open in the test mode:**

- **Real smoke at the named device alone, inside the 20 seconds and the 60 after them, passes as the test.** The house can tell this only when a device says "test" on a wire of its own. The hob's heat sensor has no second one beside it. A test in `tests/test_controls_ready.py` keeps this gap in sight. **The rule's owner has decided (SAF-45): the 60 seconds stay, the gap stays named as unmet, and every alarm to be bought is asked for a "test" wire.**
- Test switch, handset and the wire with the name of the first device are still to be drawn, and each device needs a wire of its own for that.
- The step "press the reset, then turn the switch back" has to go onto the card.

**New wires for the wiring sheets:** alarm box contacts for "remembers heat, gas or water at the batteries", once to the panel and once in the START line; outdoor humidity; the garden flap; the wheel speed and the hour's wind forecast to the climate controller; the stop relays' contact to the travel controller.

**Open elsewhere:** the wind has one meter, so one that reads low from the start hides a storm; the garden unit's heat is outside the simulated house, so "five cold days, plugged in" ends at 4.5 °C there and fails; a room unit that runs and warms nothing is noticed only by the cold; the daily change of the drying unit.

### Fault run

**Full run, 2026-12-25, on `de0a4fd3`: 134,654 cases in 6 hours on four cloud processors (SIMULATED).** Every controller, part, signal and line broken in every way on the list, against 81 demands and 67 departures (`sim/controls/run.log`, `matrix.csv`, `results.json`).

| Result | Cases |
| --- | --- |
| A fault breaks a rule that the healthy house keeps | **294** |
| of these silent, nothing sounds | **31** |
| READY dark although all is in order, because a part is broken | 323 of 773 |

**Two demands fail in the healthy house, too** (three since the third round, see below): the coldest day in Minneapolis (rooms under 5 °C) and two days of strict saver at -10 °C (the same, and a battery half goes flat). The smaller battery and the missing second heater cause that; both stand as failures. In the stories of section 6.4, 72 hours without sun and the coldest week fail as before.

**What fails aloud (263):** 163 end with cold rooms, frozen tanks or a flat battery half, because heat has no second source. The rest is mostly one voice that is missing: with a dead panel people hear the sounder, but "leave today" for a hot battery and the word about a gas fan are gone; a dead fire board sees no fire; an outdoor thermometer that lies hides a cold night.

**Two words used here.** **Silent:** at the end of the case nothing sounds, neither siren, sounder, buzzer nor the chirp of a warning, and at no time a message went to people who are out. **A case that only chirps counts as heard,** also when the chirp tells the wrong thing. So a second count belongs beside it: **heard, but misled,** where something sounds and people are still left without the word that they need, to leave, to wake up or to take care. In the state of `4f7c2cd0` **81 of the 257 loud failures broke such a rule** by a separate reader's count; the wider list of rules in `sim/controls/rerun_failed.py` gives 87.

**What fails in silence (31), and what became of it, by the third round:**

| Fault | Cases | Now |
| --- | --- | --- |
| Battery thermometer reads zero or 12% low while a cell is at 46 or 54 °C | 5 | **Mended for zero, and for any senseless reading:** the maker's own 45 °C contact counts, too. When the two disagree, everybody out. **Still fails for 12% low at 54 °C:** the reading of 47.5 agrees with the open contact, so sleepers get "leave today" where "get out" belongs. People hear it; only a second measure of the hottest cell can close this |
| The same thermometer stands still | 3 | The second round only made it chirp, and its page said "Mended" too early. **Mended in the third:** with the alarm boxes' memory of heat everybody out |
| Wind meter stands still at "calm" in a storm at night | 1 | The second round only made it chirp. **Mended in the third:** people are woken and leave |
| Fault contact of the climate unit says "well" while the unit stands, -5 °C | 2 | **Mended:** asked for heat and standing for 10 minutes counts as out, people are woken |
| Level sensor of the drinking tank broken while the tank leaks | 1 | **Still fails:** the broken sensor is said aloud, the leak stays unseen |
| Wind meter reads zero or 12% low, asleep or before a drive | 6 | **Open: there is one wind meter.** A second one is needed |
| Smoke at one place only, and the sensor there is dead inside | 4 | Open: the monthly test finds it |
| Truck figures typed in wrong | 5 | Open: the hitch load has to be measured |
| Cell at 43 °C read 12% low, before a drive | 1 | Open: under 45 °C only this one thermometer sees it |
| Contact for the fire board's battery or for tilt stuck at "good" | 3 | Open: two-way contacts, as at the latches |

Two faults that were heard are mended as well: a leaking tank asked people to go outside beside a live frame, and a lying water controller could hide a wet floor from READY.

**Run again after the second round (SIMULATED):** 9,474 cases, namely all 2,314 that broke a rule, every fault of the changed signals and a random 2% of the rest. **A fault then broke a rule in 276 cases instead of 294, 19 of them silent instead of 31.** One case is new, and people hear it: the maker's 45 °C contact breaks on a cool battery during five cold days, the house takes the battery out of use as if it were hot and sends everybody out, and the rooms fall to 4 °C. The other 125,180 cases stand as the full run on `de0a4fd3` left them.

**Run again after the third round (SIMULATED, on `2454a315`):** 26,116 of now 141,766 cases: all that broke a rule before, every fault of the changed signals, everything new and a random 2% of the rest (`sim/controls/rerun_failed.py`, `rerun_after_mends.csv`). The cases outside it stand as the full run on `de0a4fd3` left them.

| Only demands that the healthy house meets | Full run | Second round | Third round |
| --- | --- | --- | --- |
| A fault breaks a rule | 188 | 169 | **159** |
| of these silent | 31 | 19 | **20** |
| of these heard, but misled | 88 | 81 | **71** |

- **The raw count says 188 instead of 276, and most of that drop is worth nothing:** a third demand now fails in the healthy house, and faults inside a demand that fails anyway drop out of the count.
- **That third demand: five days at -20 °C, plugged in.** On the fourth day the rooms fall under 5 °C (4.5 at the end; people have been sent away long before). The old dryer's waste heat is gone, half A runs down behind the 15 A post, and half B stays full. The garden's own climate unit could heat from half B; the simulated house leaves its heat out. **Next: count that heat, then decide whether the program must use it.**
- **Three cases are new, all heard:** a wind meter that reads zero or 12% low from the start in the new demand "strong wind, then the meter dies", which is the gap of the single meter; and a lying climate controller on the coldest day in Minneapolis, which now also empties a battery half.
- **One old case has gone from heard to silent:** smoke sensor 1 dead inside, smoke at that place alone, nobody home at -10 °C. The other 19 silent ones: wind meter 6, smoke sensor 4, truck figures 5, contacts for fire board battery and tilt 3, cell at 43 °C 1.

Start it with `python sim/controls/control_faults.py --workers 4`; a stopped run goes on where it was.

### Read by somebody else

**First reader, 15 points:** 13 mended with a test each, two went to others. READY became SAF-50. The cold limits of the handbook's card 4 (-5 °C with both units, 2 °C with one) are milder than the program's (0 and 5); the stricter one should win.

**Second reader (a separate Claude, on `3850ab3b`), 24 points, verdict "no" for that state.** The reader also went through the 13 earlier corrections: nine held, two were mended halfway, two only in the cases that had a test. The worst of the new points:

- Smoke, gas or a hot cell while both controllers were without power left no trace, and the reset button then lit READY.
- One lying panel could light READY beside an alarm of another controller.
- An old harmless flash code hid a new dangerous one; a set clock wiped out "twice within a day".
- "Stay inside" still stood beside "leave now" with an almost empty battery.
- **Some checks of the simulated house were too soft and hid these cases.** They are stricter now.

Mended with a test each: 1 to 15, 17 to 22 and 24, and both halfway points. **These last corrections were read by their author only.** Open from that list: 16 (the hour of waiting is only a text) and 23 (a unit that stops its indoor fan while it defrosts would be switched off after a minute: ask the maker).

**Third round, two more fresh readers, one after the other** (separate Claudes, on `178e267a` and `e2a2e9d0`): 11 and 10 points, and both said "keep it out of main" for the state they saw. The worst: after nearly every drive the house ordered everybody out for half an hour; other alarms during a planned test were cleared with it; the test failed in a house at Home, because the stopped fans set off the air alarm; the storm alarm could last forever in calm air. All mended with a test each, apart from the gaps listed as open above. **The last corrections, `2454a315`, were read by their author only.**

**Reader before the merge, on `f963e500`** (a separate Claude, 2026-12-26): **yes as a simulation, with open points.** Every count on this page follows from the files. Three points mended the same day, a test each; **these three mends were read by their author only:**

1. **The planned test of the fire board cleared real heat.** The board stands for every wheel, hub and battery half. With a wheel at 90 °C from second 11 to 45 of its test, one reset emptied both alarm boxes and lit READY. Now the test ends as soon as the board names a place. The board's words need a wire to the travel controller, too.
2. **One press of the reset ended a storm alarm** beside a fresh forecast of 20 m/s and a jammed meter. Now the forecast holds it.
3. **A thermometer that reads nonsense** beside the maker's open contact brought "leave today". Now everybody out.

**Run again after these mends (SIMULATED, revision 21): 8,830 cases,** every fault of wind, forecast, straps, hottest cell, the maker's contact, reset, test mode and fire board, and all that failed before, the days-long demands mostly left out. **One old failure is gone** (thermometer far too high beside a cell at 54 °C), so 158 instead of 159 fail, 20 of them silent, 70 misled. Four cases read worse only because "five cold days, plugged in" now fails without any fault, and they had stood as the full run left them. `rerun_after_mends.csv` is still the third round's.

Open from this reader, besides the lines above:

- **Knob at Travel, truck standing, people inside, 14 m/s at night:** silence. By design, and people have to know it.
- **The owner's own OFF of a battery half at Home** sounds "battery fault, get out", and after the owner's own start READY still waits for a professional. The safe side, and against the one start that SAF-45 gives the owner.
- **Two faults together:** the alarm board dark for some minutes while a half trips, then the owner turns it off: the board comes back and allows a start. Heat, gas or water kept by an alarm box still blocks it.
- **Colder than before on a damp day at 0.5 °C on shore power** with a room unit that runs and warms nothing: 16.7 °C at the lowest instead of 20.0, half A at 14%.
- **Softer tests, named:** "one false battery level" asks no room temperature any more, because the healthy house fails that cold day; the cold night cases moved with the stricter limits from -12 to about -3 °C; the row with 88% charge on shore power in frost is gone without a successor.

### Fourth round: a cell that reads too low, and the forecast alone

2026-12-26, branch `gate3/controls-5`. SIMULATED, away from people. **It closes the two most dangerous open points of the third round.**

| Danger | Before | Now |
|---|---|---|
| Cell at 54 °C, thermometer 12% low (47.5) | sleepers hear "leave today" | **everybody out at once**, three ways to notice: the cell stands 10 K above its own pack; the pack's own thermometers show 53 °C; a cell passes 45 °C between 20 and 10 h or with the bed switch on, because somebody may sleep above it. With a dead panel the power controller drives the sounder; see the open list |
| Forecast gust of 15 m/s or more (SAF-17) | nobody is sent out | **everybody leaves now, day and night.** Above 8 a warning to check all six straps, from 12 with a strap missing "put on all six now, or leave" |
| The call to leave, once made | | stands until the forecast is under 12 **and** a person has typed a newer one or pressed the reset; else a day after the last strong word. A home server that dies or suddenly says "calm" ends it only with a person. A drive ends it |
| A press of the shared reset for burnt toast, heating or a gas fan | ended a storm alarm as well | the storm alarm wants a press of its own, five minutes away from any other alarm; a strong forecast, typed or from the server, holds it |
| Forecast beside a live frame | | "call the operator now"; only measured wind, fire or gas sends people over a live frame |
| Planned test of the fire board with a dead text wire | a real fire passed as the test | the board has to say "nothing burns" in the message of its pulse; silence ends the test |

**Two separate readers, one after the other (both Claude).** The first read the first version and the three mends that had been read by their author only: "do not merge yet", 12 findings. Of the three older mends, the senseless thermometer held; **the fire board's test had a gap (dead text wire), and the storm alarm listened to the typed forecast only.** The second read the mends: "not yet", 8 points. All 20 are mended with a test each or listed here; **the last mends were read by their author only.**

**Fault cases that this round touches, 29,302 run on `f327f316` (SIMULATED).** After it only one sentence of a warning changed. Counted over demands that the healthy house meets:

| | Cases |
|---|---|
| Third round, as told then | 159 fail |
| Mended: cell at 54 °C, its thermometer 12% low or far too high | 2 fewer |
| **Older failures that the third round's selection had missed,** the same on main: one gas fan's air switch dead at -20 °C or colder takes the heat, room under 5 °C | 15 more |
| New demands of this round: panel dead or frozen beside a cell at 54 °C (4), the server's forecast figure dead, stuck, zero or 12% low (12) | 16 more |
| **Now** | **188 fail, 25 silent, 80 heard but misled** |

So the 159 of the third round was too kind by 15. **In this count no case that held before breaks through this round's changes.** The 12 forecast cases say that the program knows a coming storm only from the server or a person; the measured wind stays the second guard. Files: `rerun_after_mends.csv`, `rerun_failed.py`.

Open from this round:

- **By day, from 10 to 20 h, one thermometer 12% low in an evenly warm pack still gives "leave today" at 54 °C** while the pack's own thermometers stay under 53. A second sensor at the hottest cell would close it.
- **With the panel dead or frozen, a cell at 54 °C brings only noise:** the power controller sounds the danger sounder, but "get out" stands on no screen that sleepers can see. As before this round. A siren contact for 53 °C at the battery itself would close it.
- 10 K, the hours 20 to 10, the day and the five minutes are ASSUMED. The battery thread has to confirm the 10 K.
- **The home server's forecast carries no age.** A server that repeats yesterday's calm figure hides a storm until the wind is measured. One that keeps saying "20" calls people out at any hour, also in deep cold; the person's only answer is the knob at Away.
- If the fire board's text alone stands still at "nothing burns" while its pulse lives, a real fire during its own test still passes. Build rule in `signals.csv`: text and pulse in one message.
- One broken tray wire keeps every press from counting for the storm alarm; it ends by itself after half an hour with a meter that turns.
- New wires for the sheets: night switch, both frame meters, the maker's 45 °C contacts to the power controller; both frame meters to the climate controller; the fire board's text to panel and travel controller. The list also lacked fire outside and refrigerant to the power controller, which it had read all along.

### Fifth round: full drains, garden fan, garden flap

2026-12-26, branch `gate3/controls-5`. SIMULATED, away from people. The program now follows wiring's lines 460 to 474 (`reports/gate-3/wiring-frost-flap.md`, `reports/gate-3/garden-flap.md`, DEC-067, pull request 114).

| Point | Now |
|---|---|
| A climate unit's drain is full | **That unit may only heat,** at any temperature. Over 10 °C outdoors the wires take its power as well, and it rests until 30 minutes after the drain is free. Under 10 °C the program is the only stop. A message names the funnel to empty; a drain counts as free after 5 minutes, so a bobbing float switches nothing |
| Rear dirty tank | "Over three quarters full" from 16 to 22 h, so that it is emptied before the night; at 90% it counts as a full drain of the garden's unit |
| What the remote does | The wanted setting goes out at every change, at every return of power, every minute for ten minutes until the unit follows or as long as it does the opposite, else once an hour. So after a longer failure of the remote the heating can come back up to an hour late |
| A unit cools although it may only heat | Alarm within a quarter of an hour, with "water runs over"; in the cold it wakes sleepers |
| Sirens for a dead unit | A resting unit excuses its own absence only. A second unit that dies, or both at rest, wakes people. A resting rooms unit counts for the night again once it has been seen heating |
| Cooling lost while the rooms unit rests | Said at once when it is, or will be by the forecast, 25 °C or more outdoors, or when the rooms pass their limit |
| Garden fan | 60 L/s by day, 30 at night, from its own flap. It starts after both leaves have left their seats and stops 5 seconds before they shut. Every alarm that stops fans shuts it |
| A leaf sticks, or a switch contradicts itself | The fan is locked off and the leaf is named; the "seen" button clears it once the leaf moves. Both leaves still means no power: it starts again by itself. Once a month at noon the flap is tried |
| Exchanger's fast step | Free of the garden flap: its 45 L/s come from the rooms, the duct is out of the program |
| Drying at night | At most 24 minutes in an hour |
| Bedtime without shore power (SYS-006, DEC-068) | From 20 h both halves have to be at **95%**, whatever the forecast, else "do not sleep here tonight". The sum behind it counts water valves, drinking water lamp, server and dish as off. The wires for the first two are drawn now (DEC-069, lines 478 to 483), their rules came with the sixth round. **So until `night_switch` is true, every evening and night without shore power says "nobody sleeps here on battery",** also when shore power is lost late; a line and a lamp without a chirp, so that it hides no other alarm |
| Hob's two contactors (lines 475 to 477, DEC-068) | A welded own contactor is named, and the climate units run on. The shared one shows only while nobody wants it, so once a day at 10 h the wish for hob and cooker socket pauses for half a minute; welded, the hob stays off. Both welded: "THE HOB IS LIVE", a danger alarm, also when they weld while somebody cooks. While people have to leave, it asks nobody to go to a breaker |
| A hob that the program took away | (Replaced in the sixth round: the hob waits for its own START button) |
| Relay that asks for a new press stuck | Named as soon as it is in during a gas alarm or beside a welded contactor |

**A fresh separate reader (Claude) read the first version and the last mends of the fourth round.** Fourth round: most mends hold, two were half done (a stuck flap kept the reset from the storm alarm; the maker's contact counted only beside a live thermometer) and are mended. The new rules: "do not merge yet", 12 findings, the worst a full garden drain that silenced the siren for a dead rooms unit. **All are mended with a test each or listed below; a second fresh reader has read them, see below.** Twelve rules were then broken on purpose: the tests noticed seven, three more after new tests, and for the last two another rule gives the same result.

**Fault cases (SIMULATED): 26,513 run on `aa897a64`, then the 9,869 that the later mend and DEC-068 touch, on `6934f028`.** Counted over demands that the healthy house meets:

| | Cases |
|---|---|
| Fourth round | 188 fail |
| Older failures that its selection had skipped, the same on its own code: rooms unit dead or without effect at -22 °C (2) or beside carbon monoxide (1), an air switch's wire broken in an empty house at -20 °C (1) | 4 more |
| New demands and the new rule "a unit cools into a full drain": climate controller lies (3), rooms unit's remote dead (1), rear tank's contact lies (2), outdoor thermometer wrong (3), shore power's contact lies (1) | 10 more |
| Rooms unit's own "I am fine" contact lies while it rests | 3 found, mended |
| **Now** | **202 fail, 25 silent, 84 heard but misled** |

**No case that held before breaks through this round's changes in this selection.** The three demands that the healthy house itself fails stay the same: five cold days on shore power, the coldest day in Minneapolis, two days in the strict saver at -10 °C. Faults of the battery's level sensors were left out of the second run, because the 95% mark only adds a sentence.

**Second fresh reader (Claude), before the join with DEC-069:** the mends hold; no new rule turns heating off in the cold or silences a siren (about 120 cases, SIMULATED). Three points in the DEC-068 part, all mended with a test each, these mends read by their author only: two contactors welded while cooking were named by nobody; that alarm sent people to a breaker during a gas alarm; nights on battery above 95% passed without a word. 2,514 cases around the hob and shore power, then 1,298 with a live frame, run again (SIMULATED): the first run found one mistake in these mends, a line that said "plug in" beside a live frame; the second is clean, and the counts stay as they were.

Open from this round:

- The rooms unit rests for its drain and the garden unit is dead while its wire says "fine": closed in the sixth round.
- Shore power lost at night in mild weather is a line on the panel; it wakes nobody.
- A leaf's contact that flaps every 10 seconds switches the garden fan 120 times in 20 minutes, unsaid. The same for the hob's contact.
- `garden_unit_cools` stuck at "cools" beside a free drain gives no alarm in 4 hours.
- The feed of the rooms unit's inputs dead and its funnel full, in mild weather: sleepers are woken for nothing. Two faults at once.
- With the forecast missing, a resting rooms unit counts as cooling lost, also on a mild night: "leave" for nothing. The strict side is chosen on purpose.
- The heating cable at the outdoor units (line 458) and its current are still to be programmed.
- The relay that asks for a new press at the hob is tried by an alarm or by hand twice a year; the night switch, which would try it every night, has still to reach the program. What happens after its failure is outside the simulated house.
- The daily pause cuts the cooker socket as well, for half a minute.
- A level contact of the rear tank that says "free" for ever lets the garden unit dry into a full tank; the message "tank is full" from the tank's own gauge still comes.
- One outdoor thermometer: wrong, it hides a night colder than the limit. Known before; the separate cold night alarm stands behind it.
- "Seen heating" is watched for the rooms unit only.
- **Wires still to be drawn:** a thermometer on the garden unit's coil (`garden_unit_cools`), the speed signal of the garden fans (`garden_fan_turns`), the "seen" button to the climate controller (`btn_seen`).
- The minutes and degrees in `settings.yaml`, `drains` and `garden_fan`, are ASSUMED where they say so.

### Sixth round: the garden unit's word, water past the lamp, a night on battery

2026-12-26, branch `gate3/controls-6`. SIMULATED, away from people. The program now follows wiring's lines 478 to 483 and the board for the taps (`reports/gate-3/wiring-night-water.md`, DEC-069). `NIGHT_SWITCH` and `night_switch` stay off and the sleeping ban stands.

| Point | Now |
|---|---|
| The rooms unit rests for its drain and the garden unit is dead behind a wire that says "fine" (the most dangerous point of the fifth round) | The program asks the garden unit for warmth and wants to **see its current**. After 10 minutes without it: "the garden unit was asked for heat and stands", and it counts as a dead unit for the wake-up siren and the limits of the night. It stays counted out until it has been seen running. Asked again after an hour or six, or at the alarm reset. When the room grows warmer all the same, the current's contact is the liar: nobody is woken |
| Battery too low for the garden unit while the rooms unit rests | Both are named: "both climate units stand", and what to do |
| Garden unit's set temperature | Sent with its mode: 18 °C as a helper, the rooms' wish when it is alone |
| Drinking water lamp (line 483, 480) | The lamp burns only while water is wanted, so it is judged only then: dark for 10 s, water off **until a person presses the water reset**. A known cause (gas, supply A, a gas fan) is no failed lamp. Light 10 s after nobody wants water: the sensor lies, TAPS opens and all taps stay shut until sensor and person say otherwise. A broken "wanted" wire is named; so is a tap that drips |
| 24 V supplies A and B (lines 478, 479) | Named, and a broken wire apart from a dead supply. After supply A was gone the dosing machine waits for a person: look at the batch, press "seen". This is kept through a restart |
| Hob (lines 481, 482, 505, 530 to 535) | The hob starts and ends by its own button and timers. The program's word is only the wish for the cooker socket. It names a pause timer that does not hold and a START button that is held or jammed. Both contactors welded with a broken wire counts as live |
| Home server and dish on battery | Off 5 minutes after a word to the server, from 22 to 7 h, only in a calm night by the forecast, with people here and no shore power. **Any alarm, and the call for help, bring both back,** because messages leave through them. The last forecast counts on meanwhile, and for half an hour while the server starts |
| Outside power fails in the night | Said, with one advice only: silent beside a live frame, an alarm or a call to leave |
| City water inlet (10 W) | Open only while the tank has room and water comes. No water for a minute: shut, tried again after 6 hours or at the button for long draws. Shut in a night on battery. A dead fill meter is named and the level judges instead; a level that stands still while water comes shuts the inlet and asks for a look under the tank |
| The drinking tank's own book | The hose is no longer credited. A stuck level sensor beside a running hose woke people for a leak that was none; a real leak without a hose shows as before, one while the hose runs after 5 to 20 L |

**The simulated house** now has: a garden unit that heats by its own thermostat (3 kW at 7 °C, 1.1 kW from half B, ASSUMED), two 24 V supplies with delayed watches, a water lamp that lets go after 5 s, a drip, a home server that needs 4 minutes to start, the hob's new wiring, a hose. Three demands and two rules more ("the water lamp's sensor lies and the taps stay open", "city water stands at the inlet and the tank runs dry").

**Five cold days on shore power at -20 °C, which ended under 5 °C, now stay at 11.7 °C and above.** The reason is the garden unit's heat, which the simulated house had left out. Two demands stay unmet by the healthy house: the coldest day in Minneapolis (3.9 °C; both units stop under -25 °C) and two days in the strict saver at -10 °C on battery (half A flat after 44 hours, 7.0 °C).

**A fresh separate reader (Claude) read the first version and the mends that others had read by their author only** (hob contactors welded while cooking, breaker advice, nights on battery): "do not merge", 15 findings, 14 shown in the simulated house. The worst: a drip hid a lying lamp sensor, and untreated water reached the tap (16 L in 8 h); home server and dish stayed off through smoke, gas and the call for help; a needless "people leave now" while the server started in the morning; "plug in" beside a live frame. All but one mended, with a test each. **A second fresh reader read these mends:** 9 points, among them a false siren when the strict saver is chosen at night, a slow tank leak hidden by a restless fill meter and a dead garden unit found five hours late. All mended with a test each.

**A third fresh reader read those last mends, before the join with main** (about 100 own runs, twelve faults put in on purpose, ten caught by the tests): heating, fresh air and sirens stay as they should. Mended then, with a test each that fails on the older program; **these five are read by their author only:**

- A blip of one second at a gas fan's air switch put the watch over the water lamp to sleep for a day. Now the fan has to be out for 30 s, and a lit lamp ends it.
- "Switch off its breaker" stood beside "everybody goes outside now", "drain the water and leave now" and "get ready, leave".
- In the strict saver an alarm brought back the server and left the dish off.
- A dead meter at the city water with a slow hose: the inlet gave up after a minute without a word, and the tank ran nearly dry. Now the level gets five minutes to judge.
- **A tank that leaks under a dry floor strip while the hose runs was named after 45 to 170 L, where the older program needed 5.** The level now has to show 70% of the litres that came in, 30% before: 5 to 9 L with leaks of 3 to 7 L/min; a leak of 1 L/min still takes 15 to 20 L (SIMULATED, hose 8 L/min, noise of the level sensor left out).

2,985 cases around the city water, the water lamp and the gas fans, run again with these mends (SIMULATED): every count stays as it was, no case breaks anew.

**Fault cases (SIMULATED): 26,926 of 167,770 run on `3f6b707e`** (what this round touches, every older failure, a random part). Counted over demands that the healthy house meets in both rounds:

| | Fail | Silent | Heard but misled |
|---|---|---|---|
| Fifth round | 202 | 25 | 84 |
| **Now** | **203** | **24** | **92** |

- **7 older failures are gone,** all "room under 5 °C" at -20 to -22 °C with the rooms unit or half A dead: the garden unit's heat, which the simulated house had left out.
- **8 are new.** Four: the power controller lies "all off", or feed A is dead, and a storm is forecast. The server is dark then, and the simulated house now lets its forecast go dark as well; before, it told a forecast without power. Two: level sensor stuck or reading too high, floor strip dry **and** the tank leaks, silent. The old program sounded there because its sum was wrong. One: the climate controller restarts every 3 seconds in a cold house at 9.8 °C and nobody is told; before, the room was colder and the separate cold alarm spoke. One fails on the fifth round's program just the same, its selection had skipped it.
- After the run a filled tank is judged after 15 L instead of 40; the 98 cases with a hose that this can touch were run again and stay the same.

Open from this round:

- A storm forecast that first arrives after the server has gone to rest is lost. The wind meter stays the guard, and the server rests only in a night whose forecast is under 8 m/s.
- The home server needs a clean stop at the word `server_rests`; its own software has still to learn it.
- Both hob contactors welded **and** the relay for a new press stuck: the hob is live and nobody says so. Three faults; no wire tells it from cooking.
- The garden unit's current contact stuck on "runs": a dead garden unit stays unseen, as before.
- A dead garden unit while the rooms unit is well is found only once it is asked for heat. The evening trial of the seventh round finds it the same day.
- Off the grid the pumps and the main valve run on at night in the simulated house, where the wiring rests them.
- A tank that leaks while the hose fills it shows by its falling level, or else once 15 L have come in or the hose is off. **A level sensor that is stuck, with a dry floor strip, hides a tank leak.** A second level sensor would close it.
- **Untreated water with three faults at once:** lamp dead, its sensor stuck on "lit", the switch "water is wanted" stuck on: 32 L in 2 hours and nobody says so.
- A drip or a stuck switch is named only while nobody draws water in between: any real draw sets its count to zero.
- An alarm that comes and goes every 10 minutes at night leaves the server usable for 14% of the time; it needs a least time on.
- A main water meter that is dead or reads half gives a false "drinking tank may be leaking", as on the older program.
- The city water inlet has no frost rule: it opens at -6 °C too.
- Shore power lost in mild weather stays a chirp.
- A leaf's contact that flaps is still ahead.
- **Wires still to be drawn:** the program's contact in the inlet's line 914 (`fill`), the "seen" button to climate and garden controller (`btn_seen`), the garden unit's set temperature by its remote, and as before `garden_unit_cools` and `garden_fan_turns`.
- The times and shares in `settings.yaml`, `leak`, `power` and `climate`, are ASSUMED where they say so.

### Seventh round: a button's press, warm trays, nobody aboard at 3 °C

2026-12-27, branch `gate3/controls-7`, from main `12ec8b1b` with the newest wiring, climate and shell pages (`gate3/tray-fit`). SIMULATED, away from people. `NIGHT_SWITCH`, `night_switch`, `TRAY_TESTED` and `cold_tested` stay off; the sleeping ban stands.

| Point | Now |
|---|---|
| "Seen" button in the wake-up rule | Its **press** counts, in both places. A jammed or dead button keeps the wake-up call going and is named, as information without a chirp |
| Warm trays under the outdoor units (lines 484 to 493, DEC-071) | The program counts the seconds in which a tray has power beside its unit and its warm contact is still open. **After 45 minutes: "ICE CAN FORM AT THE REAR STEPS", which tray, and what to do;** water falls 0.8 m from the rear door after 3 to 7 hours (climate). A contact that chatters or flickers changes little. The old heating cable (line 458) is gone |
| Dirty tanks and their mats | Cold at the thermometer: "about to freeze, empty it now", a first mat that is dead, a thermometer that is silent. On the road these rest, and after it the mats get six hours |
| **Nobody stays aboard at 3 °C or colder** (measured, or forecast before morning) | Said day and night with a chirp, until the trays' cold test has passed; the home server's page says no as well. When the server falls silent, the last low goes on counting |
| Sleeping line in strong wind, once that test has passed | **-3 °C real (2 °C forecast) where -5 °C stood,** when a gust of 5 m/s or more was measured within the hour or is forecast (the strongest word counts until 9 h), or when either is unknown for 20 minutes. 5 m/s belongs to the 25 W/m²K of climate's sum, by a plate rule (CALCULATED) |
| Evening trial of the garden unit | Between 19 and 22 h it runs once when the rooms allow it and the battery plan lets it. Stands it, or was no trial possible, the panel says so before people sleep |
| Starts one after the other | After a loss of power: drinking pump 25 s, garden pump 40, water heater 55 |
| Controllers that restart again and again | Four starts or more within an hour are named with the controller; several at once point to plug and battery. The minutes that count for the water are kept through a restart |
| Errands beside a danger | Beside a live frame, fire, gas, strong wind or a call to leave, the panel and all pages of the home server (one shared filter) hold back what sends people to steps, tanks, plug or luggage. The ice hint shrinks to "hold the rail, step slowly" |
| Smaller | A level sensor that stands still while 20 L are drawn; a hob request that is stuck; an outdoor thermometer or forecast that falls silent; READY takes 13% off the wind limit for the meter's error, and impossible truck loads count as unknown |

**The simulated house** now has both trays with their cables, thaw water and ice, both dirty tanks with their mats, the hob's two requests, and four rules more (cold tray untold, 3 °C untold, dirty tank freezes untold, errand beside "stay inside" or "leave now").

**Six fresh separate readers (Claude), each on the mends of the one before: 15, 12, 7, 6, 7 and 6 findings.** The worst of each: a resting garden unit behind a broken hob wire still counted for the night limit; the home server's screen sent people to the icy steps while the panel said leave; a forecast typed at the house was left out of the wind line; the server cut long alarms at 200 characters and lost "drain the water and leave now"; a new filter hid the advice for people whom smoke holds inside. All 53 are mended, with tests. **The mends of the last six, all in the home server's advice, are read by their author only.** After them 1,521 control and server tests pass.

**Fault cases (SIMULATED): 25,960 of 172,703 run on the final program, `36486684`** (what this round touches, every older failure, a random 2% of the rest; the others stand as they were). Counted over demands that the healthy house meets in both rounds:

| | Fail | Silent | Heard but misled |
|---|---|---|---|
| Sixth round | 266 | 24 | 94 |
| **Now** | **263** | **17** | **97** |

The sixth round's own table says 203 because it left out the five cold days, which the round before had failed.

- **7 of the 24 silent cases are gone:** a climate controller that restarts every few seconds while people sleep in the cold; a wind meter that reads 12% low before departure (two); impossible truck loads (three); a forecast gust that reads zero at night, which is heard now and still ends in failure.
- **3 cases fail anew.** Two by the new 3 °C rule: the only outdoor thermometer reads far too warm beside a mild forecast, and nobody is told that it is 3 °C or colder. The same fault breaks this rule as a further one in 11 cases that failed before. A second outdoor thermometer would close it. The third, a broken fan wire in the empty house at -20 °C (4.8 °C in the room), fails on main's program just the same; its selection had skipped it.
- **The 17 silent ones left:** smoke sensor 1 dead inside (3), the gust forecast broken, stuck or zero while a storm is announced (4), the drinking tank's level sensor stuck or too high while the hose runs (2), the wind meter at zero before departure (2), truck load stuck (2), a cell thermometer 12% low, the fire board's battery (2) and the tilt switch stuck on "well". Each hides behind one sensor that looks healthy: a second sensor or the monthly test finds it.
- After the fifth reader's mends the 9,852 cases around trays, wind, forecast and live frame were run again on `a3330171`: every count stays. The later mends touch the home server's advice only; its long test passes on them.
- The healthy house fails the same two demands as before: Minneapolis' coldest day and two days in the strict saver at -10 °C.

Open from this round:

- A second short blackout within ten minutes started pump and heater together: mended in the eighth round.
- A tray's contact that chatters beside a dead cable delays the warning: closed for half the time about 1.7 hours, for three quarters 4.3 to 4.6 hours (SIMULATED), while water falls after 3 to 7. Closed for more than nine tenths of the time it hides the cable.
- Beside a live frame "empty the funnel" of the rooms unit is held back with the other errands. Whether that funnel can be reached from indoors is for climate to say.
- "Freezing and battery low" switches the siren on and off many times in a cold flat house. Older.
- Beyond the program, for the monthly test or a second sensor: a smoke sensor dead inside, `under_batt_ok` and `tilt_ok` stuck on "well", a truck load that is typed wrong, a wind meter at zero beside a calm forecast, a cell thermometer 12% low in an evenly warm pack by day, a forecast that stands still.
- The cold night alarm box (ICD-13) has the 3 °C rule since shared numbers revision 28. Two switches, `cold_tested` and `TRAY_TESTED`, are held equal by a test.

**Asked for, still to be programmed:**

- Two levels for refrigerant, 3% and 10%. The program does the 10% actions at the first signal, which is the stricter side, but it also stops fresh air: `refrigerant_fans` stays off until the gas table is agreed.
- The hood flap's contact, the light switch that opens the solar cut-offs at dusk. The simulated house has to get them first.
- A reset of its own for the live frame, and the plug pulled before it: a low reading may only mean that the relay has opened. The shared alarm button does it today.
- An age for the forecast of the night. An old one after the server's death still counts there; for the trip the age is in.
- A bed door that a person has to push back after an alarm. In the simulated house it opens by itself.
- Two alarm boxes that watch each other (climate).
- A second watcher for a climate unit that blows too slowly while the climate controller is dead.
- The cold thermostat -20 °C and "neither unit comes back in 5 minutes" as their own wake-ups; today the cold limits and the unit alarm cover both cases.
- A daily word about the dosing can, and its check after 45 L of cleaning water.
- The diesel heater's rules can go (DEC-058). They stay behind one switch, off, because other tests still use them.
- From the handover's "later" list: sleeping travel and garden controllers, taps shut at night, pump pulses on the road.

### Eighth round: the water lock, the rinse, the garden's feed tank

**Ten faults found in this round by a later reader are open: the list at the top of the page.**

2026-12-28, on main `c2ab1f71`, DEC-081. **A simulation, away from people.** It takes in what wiring (DEC-077), garden (DEC-076) and climate (DEC-075) asked of the program. All results SIMULATED, all new times and litres ASSUMED unless a line of the wiring gives them.

| Subject | What the program does now |
|---|---|
| House valve (line 494) | It belongs shut while nobody wants water, while the lamp is dark, and while the program holds the taps. Open for 20 s then: TAPS opens, main valve, house valve and pump rest, "use the canister". Where the lamp was dark meanwhile: **"no tap until the water reset, then run each tap for a minute"** |
| Hot water relay (495) | IN_HOT_SHUT says that both hot contacts are open. Out while nobody wants water: a contact is stuck or a wire broken, water heater off, call. "Use the cold taps only" stands there only while the cold taps may run |
| Cold water switch (496) | "Cold water is there" and "house valve shut" while water flows for two minutes and nobody wants it: taps shut |
| House valve says shut while people draw water with the lamp lit | Called after 20 s: its relay or end switch is stuck. Water stays on, for the lamp still guards it |
| Pressure at the pump (498) | "Pressure" for two minutes in a drained house: PS-101 is stuck, water heater off until the water reset |
| Garden's filling (499) and high float (930) | "Ran past five minutes": call, locked by wire until the water reset. **"Garden tank, use the canister"**: all taps rest by wire. The words stand until the water reset, also once the float is well again |
| Blackout of the whole house (903, 904, 928) | Two relays of the water chain and the garden's filling wait for a person then: **"taps that stay dry wait for the water reset"**, until water runs |
| One fuse for four water inputs (465) | Four contacts silent together: the feed is named, and valve and relay are accused of nothing |
| Garden drain (HV-106, HV-107) | "Garden drain open": named, and the emptied tank is no split tank |
| Three limits made stricter | 90% in both halves at bedtime and the wake-up at 80% on every night with shore power under 10 °C, unless the lowest half fills: for the first quarter of an hour the watts tell, then the level itself. At 20% everybody leaves all the same; nobody who needs help alone from 25 °C forecast; the hot water lamp after 60 minutes at 60 °C, dark again after two hours below 55 °C (N-48, N-46, M-48) |
| Rules of the shared numbers (PR 123) and plumbing (DEC-080) | Cooling lost and 28 °C in any room: everybody out at once (SAF-21). On battery, measured under 10 °C outdoors and one half at 40%: everybody out, awake as well (SAF-22), also when the sun is filling it. Two meters that differ or say nothing count as low only when the voltage agrees. Road water 4, 3 and 2 L (SAF-05, SAF-48). All house taps rest at 75% of the front grey tank, so that the heater's relief water finds room. The alarm test knows four carbon monoxide devices, 19 in all |
| Filling (497) | In for more than five minutes: call. With the tank's level unknown as well the pump rests |
| "Water is wanted" says no although water has just run | Named itself, and it accuses no other part |
| Rinse after a scald trip (RINA, RINB, lines 925 and 926) | The program counts 2 L through the by-pass, then 10 s without flow and with cool probes, then 1.5 L with button 2. Any doubt, a restart or a dead program keeps both contacts open: hot water stays off. **Hot water stays forbidden until the trial with a thermometer; SAF-18 is unmet** |
| Leaks during a filling or rinse | Water through the by-pass passes no zone meter, so that comparison rests, for eleven minutes at most, and in a rinse only while the by-pass is open |
| Garden's feed tank (ASK.FEED, line 440) | A delivery begins from 24 L. Topped up twice, or by 12 L, without a delivery: call, and the garden gets no more drinking water until a person has looked into the pan and pressed "seen" |
| Two short blackouts | The watch of supply B tells a blackout from a controller that restarts alone. Pump after 25 s once the water reset is pressed, heater after 55 s, also at the second blackout within ten minutes; a restarting controller gets water to the taps again |
| Rooms unit's funnel beside a live frame, strong wind or ice | Climate's text, word for word, **behind the switch `funnel_inside`, off until an electrician has agreed** |
| Server's gust forecast | Counts only with a fresh pulse. Broken, stuck or zero: said by day after five minutes, or twenty when it stands still |
| Drinking tank that reads full from one moment to the next | Called: the level sensor is wrong |
| Home server's rest at night | A leak, or carbon monoxide at 9 ppm, takes the word back, so that the message goes out |

**The simulated house** now has the house valve with its end switch, the hot relay, filling and rinse with by-pass and probes, the feed tank with its pump and top-up, and one rule more (feed tank loses 20 L untold). Its garden is filled at 6.7 L/min, with the five-minute lock and the high float. It has no hot valves and no scald trips, and its PS-101 only says "drained": **these runs say nothing about scalding.**

**Five fresh separate readers (Claude), each on the mends of the one before: 12, 9, 8, 9 and 10 findings.** The worst of each: a feed tank that lost more than a litre a minute emptied the drinking tank without the right call; the very press that the alarm asked for shut off the whole house's water; a house valve stuck open hid behind every ordinary draw, because the simulated relay held five seconds longer than the wired one; after an overfull garden tank the house stayed dry and the reason vanished; one stuck battery meter could keep the cold night call silent on shore power. All are mended with tests, or stand in the list below. **The mends of the last reader are read by their author only.**

**Fault cases (SIMULATED): 43,220 of 185,513 run on the program of `a3734c48`** (what this round touches, every older failure, a random part of the rest; the others stand as they were). Shared numbers were at revision 30 then; the joined state has 33, which changes panels, weights and food, and leaves battery, tanks and air as they were. Counted over demands that the healthy house meets in both rounds:

| | Fail | Silent | Heard but misled |
|---|---|---|---|
| Seventh round | 263 | 17 | 97 |
| **Now** | **306** | **14** | **141** |

- **The rise comes from one new demand: "the garden's feed tank leaks" while something else is broken as well. 44 cases fail there, 3 of them silent.** The feed tank loses 20 L and nobody is told by name: beside a dark lamp, a broken wire at a flow meter, leak tape or tap contact, or a garden meter that stands still or reads zero (silent, as is a panel that lies "all off"). In most of them the other fault is called aloud. Likely reason (ASSUMED, to be checked in round 9): the call counts what is topped up, and while the program holds the water nothing is topped up. The feed tank's own level falling without a delivery would show it.
- **6 of the 17 silent cases are gone:** the storm forecast broken, stuck or zero (4), and the drinking tank's level sensor stuck or too high while the hose runs (2).
- **3 cases are mended:** people asleep in cold beyond the limit are woken now with a shore signal that always says yes (2) and with an outdoor thermometer that reads zero (1).
- **2 older demands fail anew, both heard:** a dead gas sensor at the rooms unit beside slow carbon monoxide (3.2 °C in the room, 4.5 before; a demand with a diesel burner, which this house lacks), and a feed pump stuck on while the hose fills a tank a third full, which runs the drinking tank dry.
- **The 11 older silent ones left:** smoke sensor 1 dead inside (3), the wind meter at zero before departure (2), truck load stuck (2), a cell thermometer 12% low, the fire board's battery (2), the tilt switch stuck on "well". Each hides behind one sensor that looks healthy: a second sensor or the monthly test finds it.
- The healthy house fails the same two demands as before: Minneapolis' coldest day and two days in the strict saver at -10 °C.

Open from this round:

- **For wiring, first: a leak that only the program finds has no contact that shuts the main valve.** Line 905 carries TAPS alone, and TAPS stays closed with a dead program. The simulated house has a contact of the program's own there (`main_valve`, open when the program is dead) with the hand switch round it. Either that contact is drawn, or TAPS gets this job and the hand switch a way round it, never round the lamp. The panel's own water contact (`water_ok`) and the garden's zone are missing on the sheet in the same way.
- **For wiring, new wires asked for:** relays KR1 and KR2, by-pass switch, probes of the rinse, rinse button 2; the feed tank's float at 24 L and a contact that says that P-501 runs; the switches of HV-106 and HV-107 (HV6), and "the house is drained" to the water controller.
- **For wiring: the program sees neither relay of the water chain (KFW1, KFW2).** A house whose chain waits for the water reset says so after a blackout and after an overfull garden tank, and stays silent after every other cause. A contact of each would mend that. And: does the house have to wait for a person after every blackout?
- **For wiring:** the leak tape of the heater's new closed box joins the chain by wire (DEC-080); the program hears it with the others. The front grey tank's contact at 75% opens the whole chain, garden included; the program rests kitchen, toilet and bath.
- A shorter alarm round (SAF-45) can be programmed once the board names the first device of every sound by its own wire. Today: 19 devices, about 3 hours and three quarters.
- **For wiring: the five-minute clock of the garden's filling runs while the program rests the garden's own zone.** Then no water comes, the lock falls after five minutes, and a person has to press the water reset after "seen". The alarm asks for both. A contact of the garden's zone in the clock's line would spare the second press.
- After a restart of the power controller the hot water lamp stays dark until the next heating by day has held 60 °C for an hour. With little sun that can be a day.
- The cold night alarm box wakes at 80% on every night with shore power in its simulation too; whether its wires do is for wiring to say.
- Taps used again and again with less than about 95 s between draws hide a fault of the lock until the first longer pause.
- A feed tank that breaks and loses more than a litre a minute is called after about 12 L in a full tank, and later while it is still being refilled after a delivery or the road.
- After a filling, a pipe that breaks during the four minutes themselves is found by the floor strips alone.
- The garden controller still guesses blackouts from supply A: at a second short one its pump may start with the refrigerator.
- For the monthly test or a second sensor, as before: smoke sensor dead inside, `under_batt_ok` and `tilt_ok` stuck on "well", truck load typed wrong, wind meter at zero beside a calm forecast, a cell thermometer 12% low, a level sensor that stands still while a leaking tank stands unused.
- Plumbing's earlier warning at 8 °C in the front corner (TS-107) waits for a wire of its own.
- **For round 9, asked by wiring and climate on 2026-12-29 (DEC-090, DEC-091):** the garden unit takes half of the heating while half A stands 10 points under half B; the doorway fan waits for ON beside the main switch; the dosing machine's leak tape stops its 24 V and its drain valve, and its lamp after a blackout asks for a reset. The wake-up at 80% on shore power stays at 80.
- **Found by climate's reader after the fault run had started, open until round 9:** whether the battery fills at the post is judged for the lowest half alone, so the other half can lose its charger unseen, up to 97 minutes in a leaky house on a weak post (SIMULATED). And at 22:00, right after showers and lamps, the siren sounds on many healthy evenings and ends a quarter of an hour later; from 23:00 on it leaves none. Proposal: each half judged by itself, and until 23:00 a quiet warning, with the siren at 40%, at lost shore power, or when a half goes on falling. Agreed with climate; wiring is still to be asked. "Goes on falling" means lower at 22:30 than at 22:00.
- **Decided after this round's program was closed, for round 9:** 14 and 10 A only after "30 A" is confirmed (DEC-096); program and panel shut the main valve by wire, with a water clock of 15 minutes (DEC-098); garden and dosing water in no drain of the house, so pumping a loop into sink or shower has to be impossible from the panel (SAF-46).
- **Asked by the shared numbers thread, for round 9:** water heated before dinner, and garden lamps dimmed in the evening until both halves stand at 90% (`sim/controls/evening_mark.py`).
- **Asked by climate, for round 9 ("Cold evenings on a post", `reports/gate-3/cold-evenings.md`):** the level to which the post charges becomes a setting. It stays at 95% until the battery maker's word on 100% is read. After that, 100% on a post when the night's forecast is under 10 °C, begun by 13:00 and held until 22:00. The water heater runs as always, for a rest in the evening trips the germ lock. The 90% test and the siren at 80% stay.
- **Wiring has drawn the wires asked for above** (branch `gate3/wiring-program-wires`, `reports/gate-3/wiring-program-wires.md`, section 3 with the names), after this round's program was closed. For round 9: take in `chain_1`, `chain_2`, `front_cool`, `water_by_hand`, `main_open` and 19 yes/no inputs in place of `first_alarm`; open TAPS together with `main_valve` at a leak; bring the program's limit for the garden's filling from 300 s to about 270 s, for the wired clock is five minutes too; say "wire or tank" where `feed_runs` rests at a refill; rest the pump through `main_valve`; let the house go cold only with `water_drained` and an empty tank; 14 and 10 A only while the panel holds "30 A" and half B has power from the post, else 12 and 12. In that drawing `zone_garden` is open with a dead program; the simulated house has to follow. The house waits for a person after losing all its power, because the lock forgets then whether a tape was wet.

### Ninth round: calls for what nobody noticed, the main valve by wire, the first night hour

2026-12-29, branch `gate3/controls-9`, on round 8 and shared numbers 34, with DEC-096 to DEC-098. **The last round before the project's archive. A simulation, away from people.** All results SIMULATED, all new times and litres ASSUMED unless a wiring line gives them. `NIGHT_SWITCH`, `night_switch`, `TRAY_TESTED`, `cold_tested`, `funnel_inside`, `full_on_cold` and `brake_test` stay off.

| Point | Now |
|---|---|
| Main valve (DEC-098) | Program and panel each shut it by wire. A leak that only the program finds shuts it and opens TAPS as well, also beside a broken salt meter and a running hand clock. A valve that stays open, a hand clock jammed over 20 minutes and a water lock that waits or disagrees are named |
| 30 A post (DEC-096) | 14 and 10 A only while a person has told the panel "30 A" and half B has post power, else 12 and 12. The word is dropped after every loss of the post, also with the panel silent or the house dark |
| First hour of the night | 22 to 23 h: "WAIT WITH SLEEPING" without the siren, unless a half falls on after half past ten. Siren at 40% or less, or two minutes after shore power goes. Each half is judged by itself, by its two meters and the counted energy |
| Garden's feed tank | Called by its own float when it falls again and again without a delivery |
| Garden water in a dirty tank (SAF-46) | 6 L gone from the garden and found in the dirty tanks within half an hour: everybody out |
| READY | Folded steps by four latches (DEC-097), a wind meter that stands still, the truck's sticker, and contacts that have not moved in the fire board's daily test. A brake test may pause the wind's count once SAF-50 allows it |
| Dosing can full and the floor at it wet | "ACID MAY BE ON THE FLOOR, EVERYONE LEAVE NOW" |
| Words | Rear steps, dosing can, dirty tanks and drinking tank only with the shore plug out, no filling of garden loops: as in the newest handbook, on the panel and on the home server. No old wording is known to be left on the panel |

**Readers:** one read round 8's last mends (ten findings, all mended), two read this round (twenty findings). The two worst, both made by this round and mended with tests: beside a live frame at night the words sent sleepers out over the frame, and a silent battery meter let the 40% siren come at 25%. **The mends of these last twenty are read by their author only.**

**Tests:** all 1,847 control, server, handbook and network tests pass on the final program; so do the home server's long run (634 s) and its 20,000 lines of nonsense. The healthy house does as before: only the coldest day in Minneapolis and two days of strict saver at -10 °C fail.

**Fault cases: none were run on this program.** The table of the eighth round (43,220 cases, 306 fail, 14 silent, 141 misled) belongs to the program of round 8. Of its 14 silent ones the feed tank cases are mended; wind meter, truck sticker, fire board battery and tilt contact are caught when the fault stands for longer than the last seconds before leaving; three with a smoke sensor dead inside and one with a cell thermometer 12% low need a monthly test or a second sensor.

**Next tasks, in this order:**

1. **A fresh reader on the last twenty mends, then the fault run** on a fresh clone: `python3 sim/controls/rerun_failed.py --count`, then `--workers 4` (about 170 cases a minute on 4 cores). Only then renew the fault numbers.
2. **Garden water in a dirty tank is still missed in two ways (deadly gas):** while the front tank is being drained the rear one can take 25 L unseen, because both are counted together; a slow way in at 10 L an hour stays unseen. One book for each tank, and a second, longer count. Better, by wire: wiring's `pan_dry` and `funnel_free`.
3. **Wiring's thirteen newer inputs** (branch `gate4/wiring-garden-water-out` 9bc7ccc6, `reports/gate-4/garden-water-wires.md` section 3, and `reports/gate-4/wiring-start-and-contacts.md` section 2): `pan_dry` or `funnel_free` open stops all three loop pumps, call at once; while `way_shut` is open order no water for the loops; one input with four states for each step latch.
4. **A battery meter that freezes** (still sending, the number stands) can still delay the 40% siren: seen at 25% in place of 40%. Treat watts that stand unchanged for an hour as silent.
5. **"SHORE POWER IS GONE" also sounds when somebody pulls the plug at night** to empty a tank. The seen button ends it. A press beforehand should hold it for half an hour.
6. **Front corner's warning at 8 °C chatters** in cold weather with the knob at Away (up to 44 times a day at -12 °C, on an ASSUMED corner 4 K under the room). Settle the mark with plumbing.
7. **"The water lock has let go"** should name a full dirty tank, an empty drinking tank or frost as the cause where one of them opened it.
8. **Still wind meter on the READY list:** on a calm day with a forecast over zero the confirmation does not help; confirmed too early it holds for two hours in place of half an hour. Each cause needs its own words, and the word counts only once the meter has stood still for 30 minutes.
9. **Night switch:** at 23 h with the switch still on "awake" and people aboard a loud "turn the night switch or leave". The program has no signal of the switch's position: a wire for wiring.
10. **Asked by others, to be programmed:** 19 yes/no inputs in place of `first_alarm` and the shorter alarm round (SAF-45); garden unit takes half the heating while half A stands 10 points under half B; doorway fan waits for ON; the dosing machine's own leak tape; hot water before dinner and garden lamps dimmed until both halves show 90%; "the house may go cold" only once it is drained; "wire or tank" for `feed_runs`.
11. **Straps and the crank** still need contacts for their travel places before READY can see them.
