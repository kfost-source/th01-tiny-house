# ICD-07: control system with all others

**Brought up to main c2ab1f71 on 2026-12-28.** The control program (`software/control/`, rounds 1 to 7, DEC-025) is in main. **"In the program" below means: written and tried on the simulated house, still to be tried on hardware.** Its last fault run: of 25,960 cases 263 break a rule, 17 of them silently (`reports/gate-1/controls.md`). What is marked C was first agreed with that thread on 2026-12-24.

## Rules both sides follow

- Signals once a second; older than 10 s counts as lost (C).
- A lost signal is treated as the dangerous value. No side waits for the server to become safe.
- Protection that people depend on is wired or mechanical first. Software may only ask earlier, never replace it.
- No software may close a battery contactor (C, electrical agrees).
- Topic names as in the brief, `th01/<part of the house>/<what>/<signal>`.

## Signals

| Signal | Unit, range | From, to | Used for | When lost or failed |
| --- | --- | --- | --- | --- |
| Main valve XV-101 and house valve XV-102, open or shut | on/off, end switch | Controls to water | Leak, mode, salt, lamp fault, hob alarm | Shut without power |
| Hot water allowed | by wire, lines 905 to 923 | Water to electrical | Hot valves open only with cold water at pressure and XV-102 shown open | Hot side stays shut. **Hot water is forbidden until a trial at the tap (SAF-18)** |
| Drains of both climate units free | on/off, one each | Water to electrical, controls | A full drain rests that unit's cooling over 10 °C outdoors; heating stays | That unit rests its cooling |
| Warm trays well, dirty-tank mats | on/off, °C | Electrical to controls | Chirp and words "look at the rear steps, grit them"; nobody stays at 3 °C or colder before the cold test | Counts as unwell |
| Night switch: post, battery, day | on/off | Bed to electrical, controls | On battery it rests main valve, hot valves, top-ups, inlet, pump, lamp, server and dish (DEC-069) | **Still to be built; until then every night on battery is refused** |
| Flow, pressure at the pump | 0 to 8 L/min, 0 to 4 bar | Water to controls | Leak: 38 s asked by water, 40 s found (C) | Main valve shuts |
| Tap switches | on/off, one per tap | Water to controls | Tells a leak from a tap | Tap counts as shut |
| One draw at most 25 L or 5 min | | Controls (C) | Leak hidden behind a tap. "Allow long draws", 30 minutes, for the first filling | Agreed, M-11 |
| Salt behind the filter | µS/cm | Water to controls | Nutrients in drinking water | Main valve shuts |
| Lamp fault UV-101 | on/off | Water to controls | Untreated water | Main valve shuts |
| Tank levels, 80% alarm, 90% stop of the waste tank (was 95%), **never of the acid rinse** | 0 to 100% | Water to controls | Grey: shower, basin. Waste: kitchen, toilet, what a person pours in from the dosing can, at pH 7 or more (DEC-057) | Waste and grey count as full (C). Drinking and feed tank: counted as nothing yet, only a message |
| Fill meter on the shore water, inlet valve XVIN | L, on/off | Water to controls | Filling stops at the tank's size (C); the inlet opens only while a hose is told to be on | Filling by eye; inlet shut |
| Hot tank thermometer | °C | Water to controls | Hot side shut until all of the tank has had 60 minutes at 60 °C, read by two probes (SAF-12). **The program still counts by heat cuts, about 10 minutes at 60 °C: M-20, M-48** | Counts as too cold: message |
| Pipe temperature | °C | Water to controls | Frost: warn and drain (C) | Counts as frost; the frost valves need no signal |
| Feeding permit `feed_permit` | dry contact, closed = may feed (C) | Controls to the level unit, which shows the machine full loops without it | From 8 to 20 h, and only with 24 L or more in the feed tank (DEC-076; the program still says 23). 45 L free in the rear dirty tank before a cleaning (DEC-057) | **No feeding,** with an alarm. See "The level unit" |
| Emergency stop of the feed `doser` | on/off (C) | Controls, and by wire a float at 9 L in the machine's own 16 L can (DEC-057, was a switch in the waste tank), to feed pump P-501. **A second float of another make at 13 L, and a switch under the can, shut a valve in the hose and cut the machine's 24 V by the same contact;** it stays cut until a person resets it, lamp "Can full. May be acid." Before a reset the acid bottle comes out (ICD-01). No server, no controls in it | Can at 9 L; 13 L or can missing: machine dark | Pump off, **eye rinse stays on**. The machine then waits for a person |
| Dosing state and alarms | text | Dosing machine to controls | Show and pass on | Only `GET /state` on its own computer. Alarm if silent |
| Loop level, litres arrived, pH, salt, temperature | %, L, 0 to 14, mS/cm, °C | Garden to the level unit and controls | When to feed; the machine checks that what it sent arrived | Unit shows full: no feeding, alarm. Sensors still to be chosen, **M-04, M-18** |
| Nutrient loop flow | on/off | Garden to controls | Loud alarm at once (C) | Counts as stopped |
| Charge of each half | 0 to 100% | Electrical to controls | Steps 45, 35, 25, 12% (C agrees) | Voltage relay: lamps by electrical, lamps **and** 120 V loads by controls (C), **M-26** |
| `inverter_a_ok`, `inverter_b_ok`, `contactor_a_closed`, `contactor_b_closed`, `tie_closed`, `shore_a` | on/off, A | Electrical to controls | Load choice, alarms | Counts as lost |
| Start permit of each half, LOCKED, FULL and READY lamps | by wire, key switch (DEC-063) | Electrical to people, controls reads | One start for one permit; after heat, gas or an unknown code only a professional's key | No permit. **Starting is forbidden until a proof of the open contactor is found** |
| Hob wanted, hob contactors, two hob alarms | on/off | Electrical to controls | A welded contactor keeps the hob dead and the units free; a hob alarm also cuts heater, pump and house valve | Hob dead |
| `batt_v`, `batt_i`, `batt_t_min`, `batt_t_max` | V, A, °C | Electrical to controls | Warning before cooling stops | Alarm; charging already stops by thermostat |
| Room and garden temperature, humidity | °C, % | Climate to controls | Units, garden flap and fan, heat alarm when cooling is lost or at 28 °C, "leave" at 28 °C with cooling lost (SAF-21; the program still waits) and at 30 °C always, message at 9 °C and cold alarm at 8 °C; garden lamps off at 30 °C there | Own contacts of the wall panel and of the climate controller sound the alarm without the server (C) |
| Rooms unit and garden unit running, fault | two contacts each | Climate to controls | Cooling or heating lost. A garden unit that stands behind a healthy wire is found after 15 to 35 minutes; an evening trial from 19 to 22 h in a cool season | Counts as lost |
| Outside screens, position; wind | up/down, m/s | Climate to controls | Down before the heat, in for wind and travel (C) | Message; by hand |
| Carbon dioxide at the bed | ppm | Climate to controls | At 2,000 ppm "open a bed window wide" (SAF-14; the hand vent in the front door is out, M-30). **It stays open until under 1,500 ppm, and as long as one fan is dead (N-44).** **A dead bed fan means nobody sleeps there, for good** (climate: a gap of 600 x 100 mm brings 1.6 L/s at 5 K and 3.1 at 20 K, two sleepers need 7.5)**; the open window is for people awake: nothing stops a fall of about 2.2 m,** it has no "a little open", and above about 18 m/s of wind on that side it needs the window on the other side (windows thread, on paper). Too cold for that: leave. **Both fans or the power gone, cause unknown: everybody out at once, no airing,** it may be the battery (N-52); also sounds when fan 1 stops (C) | Own battery alarm at 2,000 ppm (N-25, in the program) |
| Fresh-air fan turning | on/off, each fan | Climate to controls | Wakes people when it stops (C) | Counts as stopped |
| Refrigerant, sensors under both units and at the garden's slot | % of limit | Sensors by wire to relays outside the gas, KSPK1 and KSPK2 | See "Refrigerant leak" below. 3% for a minute or 10% at once stops both compressors | Counts as a leak: units off, garden doors stay shut, doorway fan off (SAF-25). **M-02** |
| Carbon monoxide | alarm contact | Own device by wire to every fan | 10 ppm for an hour, or 9 over 8 hours, wakes everybody; 35 ppm within 60 s (SAF-23). **All fans that move room air off by the list in SAF-14, the gas fans at the climate units included (provisional), flaps shut, both climate units off, everybody out** (M-28, in the program): it can only come from an engine outside, a fire or the battery. The alarm sounds at the pillow and needs no server; carbon monoxide alone never shuts the bed door; only a person resets the fans; nobody back before the release of SAF-45 and a meter under 9 ppm | Own battery alarm |
| Smoke | alarm contact | Own device to controls | **Every fan that moves room air off until a person resets it** (SAF-14): both air fans, bed fan, garden and doorway fan, mixing fans, the gas fans at the climate units, **and the hood** (provisional until a fire engineer answers). Hob off, drinking pump off, house valve shut. Both climate units off; **nothing comes back by itself, in an empty house too:** only a person at the house starts heating again, after the release of SAF-45 (project lead, 05:02 UTC). An empty house may freeze after a false alarm; the message must say so. In the program. A planned test of an alarm has its own way: test mode, a confirmed press, ten quiet minutes (DEC-064). Smoke wins over carbon monoxide; everybody leaves. PROVISIONAL, **M-28, N-19, N-20** | Own battery alarm |
| Battery gas | alarm contacts from the pack and from the rooms | By wire to the alarms, the relays and the stop loops, then controls | **Every room fan off and everything that can spark or heat off:** climate units, hob, preheater, water heater, garden lamps, dosing machine, mats and trays, charging, then inverters. **Exit lights and both sirens come on first, on their own batteries; room lamps stay as they are** ([ICD-14](ICD-14-floor-battery.md), section 4). Everybody out. No fan at the battery until a fire engineer decides. In the program and on the wiring sheets, N-42 | Counts as gas |
| One battery half off, cause still unknown | contact | Electrical to alarms, controls | Alarm at the bed too: **everybody out first.** Changing over to the other half comes after that and only keeps the house from freezing | Counts as off. **N-52** |
| Ground strap slack | contact, opens for alarm | Straps by wire to a sound of its own | **Siren only: it cuts nothing** (project lead, 05:02 UTC). It needs a sound of its own, unlike fire or battery: the way out differs | Counts as slack |
| Voltage on the frame | V | Electrical | **May open the shore contactor,** never the battery contactors. What people do when the voltage is high and the house must be left: open, electrical | Counts as present. Still to be drawn |
| Road contact | on/off | House to controls and fans | Both air fans, bed fan, both climate units off on the road. One pole each for fan 1, fan 2 and the rooms unit, in the program | Counts as driving: not ready, message. An alarm in the cab is still missing, **N-40** |
| Load cells, departure contacts | kg, on/off | House to controls | READY by SAF-50: gusts of 10 m/s or less for 30 watched minutes, tanks at most 8 L drinking, 3 grey, 3 waste, 25 garden (**too much: the rules SAF-05 and SAF-48 ask 4 drinking, 3 front, 2 rear, N-55; the program follows**), hitch 1,070 to 1,225 kg shown and 18.8% or more | READY stays dark |
| Battery gas pipes, two contacts on each: "down and caught", "up and locked" | on/off, broken wire = neither | Pipe to controls, lamps at the bed and in the cab | Departure check and sleep lamp (C) | Neither made: not ready to leave, nobody sleeps there |
| Hood's own flap open | on/off, broken wire = shut | Flap to controls | Hood runs only with it open. **Drawn, the program still has to take the contact over** | Counts as shut: hood off |
| Button SMOKE OUTSIDE | contact | People to controls and a relay | Every fan off, vent shut, 60 minutes at most, words on the panel (N-36, in the program) | none |

## The bed smoke door's magnet line

From DEC-056 (`reports/gate-3/bed-smoke-door.md`), taken over 2026-12-25. On paper, nothing chosen or tried. **No software, server or controls are needed to shut the door.**

| | |
| --- | --- |
| Line | 24 V from the door's own battery through all contacts one after the other to the magnet, at most 3 W or 0.13 A (ASSUMED) |
| In the line | Every smoke alarm, the wheel fire siren, the controls' watchdog, the red button at the bed, the melting link, "door battery healthy" |
| Each contact | Free of voltage, closed while all is well. **Open at an alarm, without power, or with a broken wire: the door shuts** |
| Wheel fire siren | Its contact opens as it sounds and stays open until a person resets it at the siren |
| Time | Magnet free within 1 s, leaf shut within 10 s of the alarm |
| Bed fan | Its supply runs over a relay on the same line: line open, fan off |
| **What a wire cannot show** | **A short across a contact keeps the door open and nobody notices.** So the siren's wire runs apart from the battery's; only a test at each alarm finds it |
| **To mind** | An alarm for smoke and carbon monoxide in one case must not open this contact for carbon monoxide alone ([climate sequences](climate-sequences.md), M-28) |
| Electrical owes | Charger and fuse for the door's battery (170 to 340 Wh, warns 7 days ahead), the bed fan's relay, the separate wire |

## Refrigerant leak

From climate's review and SAF-25. Both climate units hang on the rear wall, none in the garden, so one rule serves a leak at either. **The program's switch `refrigerant_fans` stays on "every fan stops" until the maker or a refrigeration technician confirms the fan rows below.** A leak sounds "gas, get out" and people leave at once, today already. The whole chain is a design, its test is to come, and SAF-25 is unmet with it.

| Part | On a leak | Why |
| --- | --- | --- |
| People | **Out at once, entrance door left open;** by a bed window if the way past the garden is doubtful. No switch, plug or flame on the way | First line of defence |
| Both compressors | Off at 3% of the burnable limit for a minute, or at once at 10%; everybody goes out at 3% | May slow the leak. It does not stop it: the pressure stays in the pipes |
| Gas fans at each climate unit, 110 L/s or more asked | **On, as always:** they run day and night in every power mode, with motors that cannot light the gas (SAF-25) | Mix the gas where it comes out. Drawn: 148 L/s at the rooms unit, 118 at the garden unit; with one fan dead the garden's has 83 and misses |
| Fresh-air fans 1 and 2 | On | Thin the gas |
| Mixing fans under the ceiling, bed fan, garden fan (flap shuts) and doorway fan | Off | They would carry the gas to the bed and between garden and rooms |
| Hood | Off, its flap shuts | It would pull the gas past the hob |
| Hob, preheater, water heater, both lamp banks, garden pumps, drinking pump and its lamp, feed pump, its lamp and valve, **dosing machine** (electrical cuts its 24 V feed from outside; the machine stays unchanged; restart only by the check in [ICD-01](ICD-01-dosing-machine.md)) | Off, by relays outside the gas area | Could light it |
| Leak sensor and alarm | On | |

**The hob has power only while** both climate units are off, the sensors are quiet and both groups of gas fans are shown to blow (SAF-25). A cut wire, a dead sensor or a gas fan without air stops the compressors and warns, and nobody sleeps there until it is repaired.

**Order with other alarms** (provisional): smoke, battery gas, carbon monoxide or an unknown gas wins, then every fan that moves room air stops. **The old battery bay had a fan of its own that ran on battery gas; the pack under the floor has none** until a fire engineer decides (SAF-14 still points here for it). An unknown gas counts as battery gas for now. That also stops the fans that would thin out a real refrigerant leak: a question for the technician. After a leak nothing returns by itself, also not after a power cut: a person resets it once SAF-45 is met.

**Still to be settled, for climate, electrical and the technician:**

- **The two units' own fans in a leak:** each stops with its compressor's power (DEC-088, SAF-25): it would blow the gas past the tray, 58 to 96% of the burnable limit in its stream against 33 to 41 with the gas fans alone. The slow step, 96%, is forbidden until a gas test.
- **OPEN, before any unit is bought:** its maker says what the unit's own gas sensor makes its indoor fan do at a leak, and on which step. One manual for R-454B starts that fan (SOURCED), our rule stops it. If it starts, the gas test PT-47 is run with that fan on as well and has to pass. Nobody defeats a maker's safety function ([rear-wall-leak.md](../reports/gate-3/rear-wall-leak.md), section 8).
- **Sensors:** SAF-25 asks for one at the drip tray of each unit and one 50 to 100 mm above the garden's floor under the trays. None is chosen.
- **Still outside every list:** wall sockets, laptops and other things people plug in.
- **In frost** everything that heats is off. People need the warm vehicle of SAF-43, and the water parts must drain by themselves (SAF-22).
- **The red switch stops the fans** too, so it is not for a leak. Its label: "Only for smoke or fire you see, or when somebody can't let go of a live part. Never for a smell, hissing or a gas alarm." (M-39).

## The level unit

Decided on 2026-12-24 for M-04, M-05, M-11 and M-24: a small unit between our level sensors and the unchanged dosing machine. Without the permit it shows full loops; with it, never more than 20 L of free room. The food thread designs it. Tried on the machine's own simulator with assumed loops (`sim/interfaces/`, SIMULATED):

| Built as | Result in 4 days |
| --- | --- |
| CUT: it cuts the level off at "20 L free" | From nearly empty loops one delivery each, then the machine sees a loop that did not rise, **raises an alarm and stops feeding it** |
| FLOW: it adds an offset, held from the first litre that arrives until 150 s after the last | Works, **except** when the permit ends in the 9 seconds between the start of a delivery and its first litre: then the same alarm, and that loop runs dry |
| **IDLE: the offset changes only while the machine says it is idle, and 150 s after the last litre** | Works in all five cases tried: at most 20 L each, no alarm, no start without a permit, also when the permit ends while mixing or as a delivery starts, and with arrival meters 0.02 L wrong |
| The same with loops entered as 50 L | **Never feeds,** without an alarm: the machine waits until 45% of the loop is free, and that signal always stays away |
| Permit by cutting feed pump P-501 | If a loop gets low at night the machine starts, finds no water and stops until a person comes. Begun at 20 h: no delivery in 4 days. Begun at 9 h: no stop |

**So:** use the IDLE rule, with the machine's own state from `GET /state`, and no feeding when that is silent; keep offset and hold through a power cut, because a restart in mid delivery gives the alarm too (reviewer's run); enter at most 44 L for each loop in the machine; pass on the litres that arrived as well, because the machine compares them; and the controls need their own alarm for "loop low, nothing delivered". `tests/test_dosing_unit.py` repeats these runs for the final design. **Still to be tried:** a feed tank that runs empty (the simulated supply never ends; the next batch can begin 25 s after the last), and real sensors.

## When the control system is down

| System | What it does alone |
| --- | --- |
| Water | Main and house valve shut; each tap has its hand stop (SYS-007). The pump stops too (C): by hand only what the 8 L pressure tank still gives, and the tank's own drain |
| Dosing machine | No permit, so it finishes its batch and begins no other. The float in its can still stops P-501 |
| Climate | Units hold their last set point by their own thermostat; fans stay on; the garden's flap shuts by its spring |
| Electrical | Converters, chargers and breakers work by themselves. The steps at 45, 35 and 25% do not happen; the voltage relay is the last step, **M-26** |
| Alarms | Heat, smoke, carbon monoxide and carbon dioxide alarms work alone (C) |
