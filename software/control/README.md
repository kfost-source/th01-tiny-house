# Control system, concept level

> **Version 3, 2026-12-25, a simulation only.** New: fire outside, wind, the bed's smoke door, the closed garden, the dosing can, battery steps, a live frame, daily self-checks. Second round: READY after SAF-50, the battery box's flash code, gas fans. Third round, 2026-12-26: storm alarm that outlives its meter, one start by the owner at most, planned alarm test ([alarm_test.py](alarm_test.py)), drying by the climate units and the exchanger. What changed, what the fault run found and what is still open: [controls.md, version 3](../../reports/gate-1/controls.md#version-3). The house has no diesel heater (owner, 2026-12-24). Its rules stay in the logic behind `climate.diesel_fitted: false`, unused. The shower lamp wants 60 minutes at 60 °C (SAF-12); its second probe is still to come. Rules not programmed yet: [controls-next.md](../../reports/gate-1/controls-next.md).

Who does what, which signals exist, and what each part does in every mode and every failure. The logic is in [logic.py](logic.py), its settings in [settings.yaml](settings.yaml), every signal in [signals.csv](signals.csv). It runs against a simulated house in `sim/controls/`. Decision: [DEC-025](../../decisions/DEC-025.md). Results: [controls.md](../../reports/gate-1/controls.md).

**Concept only. Nothing is built, no controller has been chosen or bought, and nobody qualified has judged it safe.** The logic is Python so that it can be tested now; the version for the real controllers must be written later and pass the same tests.

## Three layers

| Layer | What it is | What it may do | If it fails |
| --- | --- | --- | --- |
| **1. Hard-wired** | Alarms, relays, thermostats, series loops, the battery's own management. No software | Always wins. It can stop things; nothing above can overrule it | Each part fails to its safe side where that is possible |
| **2. Six small controllers** | One job each, on a wired CAN bus, each with a separate watchdog relay | Runs the house without the server or the internet | After 2 s without a sign of life its relays drop to the hard-wired default |
| **3. Home server** | Screens, history, remote access | Shows everything. Can ask for three modes: Home, Energy saver, Winter. **Never Away,** because Away silences the wake-ups; only the knob does that | Nobody notices, except that the screens are dark |

| Controller | Job | Outputs when it is dead |
| --- | --- | --- |
| PNL, panel by the door | Mode knob, buttons, buzzer, second opinion on water, tank floats and the whole departure list | Last mode stays. Buzzer on. The second opinion on water is lost |
| PWR, power | Reads both battery halves, orders load shedding for each by itself, starts the strict saver, says how many hours are left | Others count it as stage 1, lamps half. **Charging stays on.** The voltage relay is the backstop |
| WTR, water | Leaks, valves, pump, tank levels | Main valve shut, pump off. **Zone valves stand open**, so that the pipes can drain in frost |
| CLM, climate | Heat, fresh air, drying, garden vent, hood permit | Fan 1 on by relay, garden vent and hood shut, room unit on its own thermostat. People who are out get a message |
| GDN, garden | Lamps, garden pumps, dosing permit | Lamps, pumps and dosing off. **Thin root films then dry out, so its alarm must be loud** |
| TRV, travel | Load cells, latches, departure list, warning to the driver | READY lamp dark |

**Bus:** CAN, so the controllers talk to each other without a server in the middle. RV-C, the open RV standard on CAN at 250 kbit/s, is the first choice of language. Signals are repeated every second; after 10 s of silence a signal counts as missing. A controller whose watchdog trips three times in 10 minutes stays off until a person presses the alarm reset, because one that keeps restarting forgets what it was measuring.

**Network:** guest, home and control networks are separate. The server is the only thing on both the home network and the bus, through a gateway that passes three modes and three weather figures and drops all others. No remote command can open a valve, reset an alarm, close the battery switch or light the READY lamp.

**Beside them, on its own battery:** the siren board for fire outside, [under_house.py](under_house.py) (SAF-49). It hangs on no controller and no server.

## Hard-wired layer

"Tried" says whether the simulated house contains the device: *yes* also means that it was broken on purpose in the tests.

| Device | Acts on | Does, with no software | Tried |
| --- | --- | --- | --- |
| Smoke, heat and CO alarms, linked, own batteries. **One of them hangs in the closed garden** | People | Siren | yes |
| **Fire outside** (SAF-49): one loop of heat switches at each battery half, an air sensor at each wheel (60 °C) and a sensor in each hub (110 °C, or 30 over the others). Two readings in a row count. Own battery | People, bed door, every fan that moves room air, both climate units, hob | Siren, bed door shuts, all fans off **by wire**: two contacts, each to its own relay of each pair, and an open wire counts as fire. The bed window away from the fire is lit; both blink when nobody can tell. Only a person's fresh press ends it, and only when it is cool again | yes |
| **Wind meter** at the house, own relay | People | Siren at a measured 12 m/s, day and night, whatever the forecast said. Off at Away and Travel. The lower limit of 8 without all six straps is told by the program only. **The program also looks at the forecast alone:** a word above 8, everybody out from 15 | yes |
| Slack switches on the six straps | People | Siren when a strap that was set goes slack | yes |
| **Bed door shut and no alarm standing,** contact on the door, sounder with its own battery | Sleepers | Sounds after 60 seconds. Behind the shut door almost no air arrives | yes |
| Meter between the frame and a rod in the soil, over 12 V for 1 s | Shore power | Opens it. Stays open until a person resets it | yes |
| Relay between the hob and **both** climate units | Climate units, hob | The hob gets power only while both stand and every refrigerant sensor is healthy and quiet. The units stay off while it runs and 20 minutes longer | yes |
| Dosing can, 16 L: float at 9 L, float at 13 L, switch under the can (DEC-057) | Dosing machine | At 9 L no feeding. At 13 L, or without the can, the hose shuts and the machine's 24 V is cut until a person presses the can's reset | yes |
| CO alarm at the pillow, sounds by itself, with a relay; two low-level meters, one in the supply air of the bed: 10 ppm for an hour, 9 ppm averaged over 8 hours, or 35 ppm for 30 s | People, every fan, both climate units, hob | Siren, **everybody out, all fans off.** The bed door stays as it is. Only a person starts the fans, after airing, with both meters healthy and under 9 ppm | yes |
| Smoke: three smoke sensors and a 57 °C heat sensor at the hob in the rooms, two smoke sensors at the bed. **Pairs of stop relays,** each pair driven by two contacts. No alarm made for vehicles that also has a relay has been found: **alarm open** | Fans 1 and 2, bed fan, hood, shower, mushroom, doorway and wet-pad fan, dehumidifier; both climate units; hob; bed door | One sensor is enough: all off, bed door shuts. **When one battery feed is lost,** the relays keep their place as long as the other feed lives; when both are gone, all drop out. **Nothing comes back before a person at the house presses the reset** (SAF-22, project decision of 2026-12-25). The relays need power to stay closed, so after a complete power cut they come back stopped, and people asleep are woken by the carbon dioxide alarm at the bed | yes |
| Hob relay, **holds itself in** | Hob | Has power only while the hood really moves air and the hob is latched in its cooking place. Any alarm, a power cut or a hood that stops drops it; only a hand on its button closes it | yes |
| Button SMOKE OUTSIDE | Every fan | Off, the garden vent shuts. 60 minutes at most, then everybody leaves | yes |
| Floor strips in six places: kitchen, toilet, bath, garden, dosing tray, pan under the drinking tank and pump; latching relay | Main valve, supply pump, and the other pumps in that zone | Shut and off until a person presses the water reset | yes |
| **Heat alarm**: a separate bought unit with its own thermometer, battery and phone link | People at home and people who are out | Siren and message at 28 °C, a second, louder sound at 30 °C, and a message when the house loses power, and when the panel or the climate controller opens its contact or dies | yes; no unit chosen, **no message without phone coverage** |
| **Carbon dioxide alarm**, separate, own battery | People | At the bed, loud enough to wake people. Sounds at 2,000 ppm there, and when neither fan gives air for 60 s. Cause unknown: go outside, do not stop to air | yes |
| Main valve, **after the pump and the pressure tank** and before the main meter | Water | Held open by power, shut by a spring. Many small "auto return" valves use a capacitor that needs about a minute to charge, so they do not qualify | yes |
| Shore water | Drinking tank only, through an air gap and a fill valve that shuts at full and without power | It never feeds the pipes, so stopping the pump is a second way to stop water. The floor relay shuts the fill valve too. A meter on the fill | yes |
| Fan 2 relay on the airflow sensors of both air streams of the exchanger, other feed than fan 1 | Fresh air | Starts when fan 1 gives no air for 60 s. If only one stream moves, the exchanger stops until a person resets it. **A stop for smoke or gas beats it:** stopped air does not count as missing air | yes |
| Release of the bed door, small battery of its own | Bed door | Held open by power; shuts on every smoke alarm and when the battery is empty. The panel warns when a quarter is left | yes |
| **Cold night alarm** (ICD-13), two chains with their own batteries, outside all six controllers | Sleepers | Wakes people when shore power or a climate unit stops, a battery half is low, it is colder outside than allowed, or it is 15 °C at the bed. **Only its own green lamps say that sleeping is all right** | yes, `cold_night_alarm.py` |
| Hood contact: desk window open | Hood | Otherwise off | yes |
| Plain thermostats at 5 °C | Tank, pipe and battery warmers | On | tank and battery |
| Charge thermostats, off below 3 °C and above 42 °C, on their own probes | Chargers | Off | yes |
| Low-voltage relay, opens at 49.6 V for 180 s, closes at 53.0 V; each inverter's own low-voltage cut-off | Garden lamps, one relay for each bank; 120 V loads of that half | Off. Essentials sit ahead of both | yes |
| Relay at about 5% charge, one for each battery half | That half's contactor | Opens it. Only a person starts the half again, with a guarded button and shore or truck power (DEC-024) | yes |
| Current relay on the hob | Garden machines | Pause while it runs (DEC-024) | no |
| Refrigerant leak sensors, two for each climate unit, own battery (SAF-14). **A dead one stops both climate units and the hob** (SAF-25) | Both climate units, hob, heaters, lamps, dosing machine, every fan | All off until a technician has confirmed the table with fans on (ICD-07); one setting switches it | yes |
| Gas detector at the battery, two closed contacts; **an open wire on either one counts as gas** | Every fan that moves room air, both climate units, hob, inverters, sockets, lamps, pumps, dosing machine, warmers | All off by a pair of relays, **nothing switches on, also no room lamp and no fan at the battery,** siren, everybody out. Exit lights have their own cells | yes |
| Water in a battery case; a battery half that drops out by itself | People | Siren, everybody out; the text says which half | yes |
| Red switch outdoors | Both battery contactors | Opens them. Everything without its own battery goes dark, so alarms and exit lights have their own | no |
| Battery management | Battery | Disconnects by itself | no |
| Lid switches | Ultraviolet lamps | Off when any cover opens | no |
| Mixing valve, tank thermostat and relief valve | Hot water | No scalding, no overpressure | no |
| Contacts on the knob at Travel, **one pole each** | Water, fan 1, fan 2, room unit | Off on the road (N-40) | yes |
| Series loop through every latch, jack, panel and shore contact | READY lamp | No power while one is open | yes |
| Wax opener on one garden vent, locked for the road | Garden | Last resort against heat. Not proven; useless where the outside air is hot | roughly |
| Two exits | People | Mechanical, never locked by software | no |
| Level switches on the flush cup and the garden feed tank | Their own top-up valves | Shut | no |
| Contact in the water heater | Heater | Off until it is full | no |
| Frost valves near 3 °C, air inlets | Pipes and heater | Open and drain | no, see the water design |

**What nobody notices when it dies:** the full list, with how long and what then, is in [hidden-failures.md](../../reports/gate-1/hidden-failures.md). A pair of relays protects only if the first broken one is found. The daily run finds a dead spare fan, the hob refuses to start with a welded relay, and the airflow at the bed is watched. Everything else shows only in the **monthly test,** which the panel asks for: each alarm, each stop relay, both gas contacts, floor strips, charge thermostats, the charger of the bed door's battery. Until then a hidden fault can be up to a month old.

## The eight modes

The knob by the door sets the mode. On AUTO the server may ask for one of three. A person's setting on the knob always wins.

| Mode | Heat to / cool above | Fresh air | Garden lamps | Water | Dosing | Hood | Backup heater |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Travel | off | off | off | off, pump off. **Garden pump runs** | off | off | off |
| Arrival | 18 / 26 °C | 15 L/s | off | on. **First 2 minutes with the zones shut**, then a leak limit of 0.1 L/min, as a pipe test | off | off | not fitted |
| Home | 20 / 25 °C | 15 L/s, more at 1,000 ppm CO2 | full plan | on | allowed | allowed | not fitted |
| Away | 12 / 27 °C. **No pet and no person who needs help stays alone** from a forecast of 25 °C on or in frost | 15 L/s | full plan | garden only | off | off | not fitted |
| Energy saver | 17 / 27 °C | 15 L/s | off | on | off | allowed | not fitted |
| Winter | 19 / 26 °C | 15 L/s | a quarter | on | allowed | allowed | not fitted |
| Maintenance | 18 / 26 °C | 15 L/s | half | on | off | allowed | not fitted |
| Emergency | 17 / 27 °C; off after smoke, gas or carbon monoxide | 15 L/s; none after smoke, gas or carbon monoxide | off | off | off | off | off |

- **Maintenance:** no siren for a battery half that is off, because somebody works there; the panel names it and buzzes. **Water in a battery case** buzzes by day and sounds the siren from 21 to 8 h, or whenever the hour is unknown or the panel is dead. Everything else that protects people sounds as at Home, also a cell over 53 °C and a leaking drinking tank. Nobody sleeps here while the knob stands on Maintenance. An alarm that already stood before the knob was turned stays until a person presses the reset.
- **Hot battery cell:** 42 °C a warning, 45 "leave today" by day, everybody out at once between 20 and 10 h, or when the cell is 10 K hotter than its pack; 53 everybody out at any hour.
- **Maintenance:** the part being worked on is locked out by hand with its own isolating switch or valve and a padlock. Software lockout does not count.
- **Emergency** starts by itself on smoke, carbon monoxide, battery gas, refrigerant, a battery fault or the red button. It ends only when the alarm is quiet and a person presses reset. After smoke, gas or carbon monoxide there is **no heat** either: people come before pipes. The panel and the message say how many hours are left until 5 °C and whether the water is drained. Frost valves let it out by themselves. Climate, power and garden controller each remember the alarm, so a silent panel starts nothing.
- **A leak is not Emergency.** Water goes off, heat and air stay on.
- Settings for people at home are starting points, ASSUMED.

**Load shedding** by battery level, for each half by itself, released 5 points higher (DEC-024): 45% its lamps half, 35% its lamps off, on half B also drying and dosing, 25% room unit, water heater, sockets and hob off and the strict saver on, 20% call for outside power, 12% inverters, server and internet off. Above 27 °C in the rooms the room unit stays until 12%. The panel says 36 and 12 hours ahead that outside power is needed.

What stays to the end takes 113 W: 46 on half A, 67 on half B with the refrigerator. From 12% down to 5% that is about 21 hours on A and 14 on B, or 6 with the frost warmers at full power (CALCULATED, DEC-024). So when it freezes and a half is at 25% or less, the panel says to get outside power within hours or drain and leave, and at 12% the refrigerator goes off.

**The two battery halves run apart,** so each sheds by its own level. Half A carries the room unit, water heater, sockets, server, fan 1 and the water valve; half B the garden unit with its drying, hob, refrigerator, pumps and fan 2; the lamps are split 40 to 60. No software closes the tie between them.

**Strict saver, the last step of Energy saver.** It starts by itself as soon as either half could only just finish the 72 hours in it, or when a person turns its switch. The panel says what stops: no hot water, no drying, cooling only above 27 °C, one simple hot meal a day, internet from 18 to 20 h. The room unit keeps heating.

**Hot weather.** Rooms can pass 30 °C about 15 minutes after the cooling stops (climate study, hard case at noon, provisional). So there are two alarms, and cooling works from 27 °C at the latest, so that a healthy house sets off neither.

1. **First alarm:** cooling lost in the hot season, or any room over 28 °C in any season. Children, older, ill or pregnant people and pets leave. The garden doors are opened and the doorway fan started only while the leak sensors are healthy and quiet; the lamps go off. People who are out get the message in the same moment, because a pet alone cannot leave.
2. **Second, louder alarm at 30 °C:** everyone leaves now. With the cooling lost, everyone leaves at 28 °C in any room, at once (SAF-21). Everyone also leaves when the cooling is not back 30 minutes after the first alarm, whatever the temperature (SAF-21). It can be made shorter, not longer. One lying thermometer alone warns, but empties no house whose cooling works.

"Hot season" means over 25 °C outdoors at any time in the last 7 days, our own definition. Not knowing counts as hot. A unit that the battery plan has switched off counts as lost, unless rooms are under 26 °C and it is under 24 °C outdoors.

**Outside screens** go down before the heat, from 22 °C outdoors in the hot season, because they help only when already down. The garden window's screen stays up for the plants and comes down with the first alarm. All come in above 10 m/s of wind and for the road, and move by hand without power. If they do not go down, the panel asks a person. The limits are adjustable.

A battery that will not carry the coming hot hours is told ahead. The rule counts the load that is coming (1.2 kW from 9 to 22 h, electrical design, not final), not the small load of a cool morning, less the sun of the last day and hour. In the simulated hottest day the warning came at least 2 hours before the cooling stopped.

**Smoke and carbon monoxide** now act alike on the machines: every fan, both climate units and the hob go off, and only a person starts them. Only smoke shuts the bed door. While an alarm stands, the panel gives no other advice, such as opening a window. A broken alarm wire is told, here and by message, but starts no Emergency; battery gas is the exception.

**No heat.** Below 9 °C in the rooms the alarm says "no heat, someone must come". The separate alarm does the same at 8 °C without software. There is no second source of heat: with both climate units dead in deep frost the house freezes, and the water parts must drain by themselves (SAF-22).

**Sleeping in the cold.** All limits sit in one table in [settings.yaml](settings.yaml) (climate, CALCULATED, provisional). **Real cold and forecast are two numbers.** On shore power people are woken below a real -5 °C with both units, 0 °C with the room unit alone, and the forecast must be 5 K milder: 0 and +5 °C, with both halves at 90% at bedtime. On battery, or with the garden unit alone: real 5, forecast 10 °C. -10 and -3 °C may come back after a test (climate, 73e3597). Always with the bed door open and the bed fan running. A forecast gust over 8 m/s, fewer than six straps, a forecast high over 35 °C, a bed door that does not stand open, a silent battery, a battery over 42 °C, wheels that turned less than an hour ago, a missing self-check or a missing forecast count as no. The panel gives the reasons from 15 h until 7 in the morning and **never says that sleeping is all right**. At night it wakes people at 40% on battery, at 80% on shore power, when a unit stops, at 15 °C at the bed for 20 minutes or 13 °C at once, and at a measured 12 m/s, or 8 without all six straps. At 20% everybody goes. On battery lamps, dehumidifier and water heater stop as soon as people sleep.

**Hot water.** After two hours below 55 °C the green lamp at the shower stays dark until the tank has had an hour at 60 °C or more without a break (SAF-12). A restart or a gap in the readings counts as unclean, so the lamp comes back with the next heating by day.

**Three levels of alarm.** Danger is loud and cannot be silenced while its cause lasts; panel, climate, water and power controller each have their own contact to the sounder, so no single one can keep it quiet. Everything else chirps until a person presses "seen", then a lamp stays on. The same alarm does not chirp again for 12 hours. A broken wire chirps, it is not danger. Information, such as a mode somebody chose, is only a lamp.

**Dosing machine.** Two signals. `feed_permit` goes to a small unit between the level sensors and the machine: from 8 to 20 h, and while its own can has room. Nothing goes into the dirty tank any more (DEC-057). Without it the machine is told that the loops are full. `doser` is the emergency stop and cuts only the feed pump. If the loops are low and nothing is delivered for 6 hours of permit, the panel says so, because the machine itself can stay silent.

**Garden humidity** follows the cold outside, so that the skylight corner stays dry: 70% down to about 7 °C outdoors, 55% at -10 °C, 46% at -20, 38% at -30. The coil cannot reach much below 53%, so gutters catch the rest below about -15 °C. Numbers from the climate study, not reviewed.

**On the road** the garden pump runs, because lettuce, basil and microgreens may wilt within 1 to 4 hours (judgment, not tested). If it stops, a small steady lamp in the cab says so, without sound, apart from the safety warnings. On arrival the panel asks to top up the garden water.

**The garden vent** opens for damp and for stale air. When the drinking tank is under 35% it stays shut to save water, but never at the cost of air or heat.

**Tanks:** a warning at 80% waste, because nothing can stop a gravity toilet being used. The grey tank at 95% shuts shower and basin. Waste tank at 90% shuts kitchen water and the flush pump and stops dosing. The plants keep their water. Each has a float at the top as well, read by the panel too (DEC-023).

**Drinking water:** main valve shut when the ultraviolet unit's own light sensor fails, or when a conductivity sensor behind the filter finds salt from the garden. The shower that uses its own water again is a later module and has no signals here.

## Leaks

The meters, the tap contacts and the floor strips together find a leak. The water controller looks; the panel looks again on its own.

| Sign | Water off after |
| --- | --- |
| A floor strip is wet | at once, by relay |
| Flow in a zone whose taps are shut, 0.5 L/min or more | 20 s, panel 30 s |
| Half a litre in all has passed with every tap shut: slow or pulsing leaks from 0.1 L/min | 5 min at 0.1 L/min |
| Main meter shows more than the zones together, by 0.4 L/min or 8% | 25 s |
| One draw lasts too long: 25 litres or 5 minutes, toilet 2. A lamp warns at 80%, then that zone alone rests until its tap has been shut. A button allows long draws for half an hour, to fill or clean | that long |

Plus up to 8 s for the valve. **Not found in a minute:** a hidden leak in the same zone as a running tap. **Cannot be shut off:** a leak in the drinking tank itself; its level is compared with the meter, and the panel says to drain it. The water controller and the panel each keep that book. Draining the tank by hand raises the same alarm, at Maintenance too; the water reset ends it.

**Buy meters that show 0.1 L/min and stand at zero within 0.05.** A meter that is blind below 0.8 misses a hidden leak of 0.5. The main meter sits after the pressure tank, or its refilling looks like a leak.

**Filling empty pipes looks like a leak.** Open the taps to let the air out while filling, then shut them.

## Manual controls that work with the computer off

| Function | By hand |
| --- | --- |
| Water | Timer switch for valve and pump, 15 minutes at a time, so that it cannot hide a leak for ever. It goes past the controller and the panel; the floor relay still beats it. A separate spring button gives about 1 L of drinking water, also with a full waste tank. Hand valve at the tank |
| Lights | Ordinary wall switches on the 24 V supply. Two exit lights with their own battery |
| Fresh air | Hand switch per fan. Windows |
| Heating and cooling | The room unit's own remote |
| Drying, garden vent, garden lamps, garden pumps | Hand, off, automatic switch each. Crank on the vent |
| Hood, shower fan | Their own switch |
| Shades, windows, panels, jacks, latches | By hand or crank |
| Dosing machine | Its own panel |
| Battery, solar, shore | Main switches with handles |
| Tanks | One drain handle |
| Departure | Paper list by the door, plus a scale ticket |
| Strict saver | A switch by the door |
| Battery half that went flat | Guarded start button, with shore or truck power there |
| Resets | Two separate buttons: water, alarm. Only the moment of pressing counts, so a jammed button resets nothing |

A hand switch bypasses the controller, never the hard-wired layer.

## Departure check

READY lights only when every line is known to be good. Unknown counts as no.

**On top of this list come the dangers of SAF-50:** wind, straps and steps in their travel places, the fire board, the hottest cells, every alarm, and what a qualified person has to clear. See [controls.md](../../reports/gate-1/controls.md#second-round-ready-flash-code-gas-fans). The program of the alarm board that keeps the battery box's flash code is `flash_code.py`.

1. **Weight** at most the cap in `params/th01.yaml` less 2% for sensor error, and within 1.5% of the cap of the last scale ticket, at most 90 days old, plus what is in the tanks. New cargo needs a new ticket.
2. **Hitch load:** the scale must show at least 18.8% of the weight and at most 1,225 kg (`tongue_fraction_min.shown_min` and `tongue_load.shown_max` in `params/th01.yaml`). No upper share. Planning figures, not proven: the frame at the neck is still being repaired.
3. **Left and right** wheels within 5%, and no axle or wheel over its limit.
4. **Tanks, one by one:** drinking 8 L, grey 3, waste 3, garden 25 at most on the probe, and a float of its own in each tank must agree. A sum would let 27 L of waste through.
5. **Twelve latches**, each with a two-way contact, so that a stuck contact shows as broken and not as shut.
6. Jacks up, panels stowed, shore cable off, dosing machine empty and locked, main valve shut, breakaway battery, tyres. Two-way contacts here too.
7. **The truck** can carry the hitch load: door sticker less people, 60 kg of hitch parts and the 455 kg that the loading plan puts in the truck. **These two figures are typed in, and nothing can catch a wrong one.**
8. **Nine things only a person can see**, confirmed at most two hours before: hitch locked with chains and breakaway cable; lights and brakes tried; nobody and no animal inside; cargo where the plan says and nothing heavy on the raised deck; chocks and tie-downs off after one walk round; both steps folded inside with nothing on or under them; house level within half a degree while weighed; both parts of every waste tank empty; the load limit on the panel is the number on this truck's own door sticker.

The lamp needs three things at once: the travel controller, the panel's own run through the whole list, and the hard-wired loop. If something opens on the move, or the speed passes 88 km/h, the driver gets a warning. **It is a lamp and a list. It cannot stop a truck, and it never touches the brakes**, because a false signal at speed would be worse.

## What happens when

| Failure | The house |
| --- | --- |
| No internet | Remote viewing is lost, and so is the forecast. On a mild evening a lamp asks people to look it up; on a cold one the panel says not to sleep here |
| No home server | Nothing changes. Knob on AUTO keeps the last mode |
| One controller unplugged or frozen | Table above, within 2 s, and the panel names it |
| One controller alive but wrong | The hard-wired layer limits the harm. For hidden leaks, full tanks and departure, the panel checks a second time |
| A power cut sets a controller's clock to zero | It throws away saved times and everything people had confirmed |
| The panel breaks for good after an alarm | **Heat stays off, on purpose:** only the panel can end an alarm, and nobody can know whether the danger is over. The climate controller says so aloud, and that the panel must be replaced. A press at the relays still brings fresh air back |
| All six dead | Heat, fresh air, lights and alarms run. Water is off until switched on by hand |
| False sensor | See the last column of `signals.csv`. Room temperature takes the middle of three; CO2 and battery level take the worse of two, but when they disagree and the voltage is fine, only the lamps go off; the worse of the two battery thermometers decides about charging; a tap contact that says open for 30 s without flow is not believed; a jammed reset button does nothing |
| Supply A lost | No water and no fan 1. Fan 2 runs. A person can move A's loads to B |
| Both battery halves flat | Dark, except what has its own battery: alarms, exit lights, heat alarm, cold night alarm |

## Not agreed or not possible yet

- **Solar arc and earth-fault protection is not solved** in the electrical design, so it is not in the table above.
- **The dosing machine has no network interface, and after a power cut it waits for a person.** So every withdrawal of its permit ends in a hand restart. It needs a pause input and a read-only data line; add this to the requests in ICD-01. Its fill valve must also drive the `tap_garden` contact, or filling it looks like a leak.
- How the driver is warned in the cab, by wire or by radio.
- **The heat alarm needs a phone plan** and a place with coverage. Nothing is chosen or bought.
- The garden unit as a stand-in for a lost room unit is on the alarm card, not in the simulated house.
- Which sensors, controllers and valves. No custom circuit boards at this stage.
