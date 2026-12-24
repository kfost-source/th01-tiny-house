# Control system, concept level

Who does what, which signals exist, and what each part does in every mode and every failure. The logic is in [logic.py](logic.py), its settings in [settings.yaml](settings.yaml), every signal in [signals.csv](signals.csv). It runs against a simulated house in `sim/controls/`. Decision: [DEC-025](../../decisions/DEC-025.md). Results: [controls.md](../../reports/gate-1/controls.md).

**Concept only. Nothing is built, no controller has been chosen or bought, and nobody qualified has judged it safe.** The logic is Python so that it can be tested now; the version for the real controllers must be written later and pass the same tests.

## Three layers

| Layer | What it is | What it may do | If it fails |
| --- | --- | --- | --- |
| **1. Hard-wired** | Alarms, relays, thermostats, series loops, the battery's own management. No software | Always wins. It can stop things; nothing above can overrule it | Each part fails to its safe side where that is possible |
| **2. Six small controllers** | One job each, on a wired CAN bus, each with a separate watchdog relay | Runs the house without the server or the internet | After 2 s without a sign of life its relays drop to the hard-wired default |
| **3. Home server** | Screens, history, remote access | Shows everything. Can ask for four modes: Home, Away, Energy saver, Winter | Nobody notices, except that the screens are dark |

| Controller | Job | Outputs when it is dead |
| --- | --- | --- |
| PNL, panel by the door | Mode knob, buttons, buzzer, second opinion on water, tank floats and the whole departure list | Last mode stays. Buzzer on. The second opinion on water is lost |
| PWR, power | Reads the battery, orders load shedding, says how many hours are left | Others count it as stage 1, lamps half. **Charging stays on.** The voltage relay is the backstop |
| WTR, water | Leaks, valves, pump, tank levels | Main valve shut, pump off. **Zone valves stand open**, so that the pipes can drain in frost |
| CLM, climate | Heat, fresh air, drying, garden vent, hood permit | Fan 1 on by relay, garden vent and hood shut, mini-split on its own thermostat |
| GDN, garden | Lamps, garden pumps, dosing permit | Lamps, pumps and dosing off. **Thin root films then dry out, so its alarm must be loud** |
| TRV, travel | Load cells, latches, departure list, warning to the driver | READY lamp dark |

**Bus:** CAN, so the controllers talk to each other without a server in the middle. RV-C, the open RV standard on CAN at 250 kbit/s, is the first choice of language. Signals are repeated every second; after 10 s of silence a signal counts as missing. A controller whose watchdog trips three times in 10 minutes stays off until a person presses the alarm reset, because one that keeps restarting forgets what it was measuring.

**Network:** guest, home and control networks are separate. The server is the only thing on both the home network and the bus, through a gateway that passes four messages and drops all others. No remote command can open a valve, reset an alarm, close the battery switch or light the READY lamp.

## Hard-wired layer

"Tried" says whether the simulated house contains the device: *yes* also means that it was broken on purpose in the tests.

| Device | Acts on | Does, with no software | Tried |
| --- | --- | --- | --- |
| Smoke, heat and CO alarms, linked, own batteries | People | Siren | yes |
| CO alarm relay, **latching, with a reset of its own** | Stop loop of the backup heater | Heater stops through its own cool-down; its power is never cut. The general alarm reset does not start it again | yes |
| Smoke alarm relays, **one with its own timer for each fan and the mini-split** | Both fresh-air fans, mini-split | Off for 30 minutes. One stuck relay stops one fan only. **A fire engineer must agree** | yes |
| Floor strips in six places: kitchen, toilet, bath, garden, dosing tray, pan under the drinking tank and pump; latching relay | Main valve, supply pump, and the other pumps in that zone | Shut and off until a person presses the water reset | yes |
| Main valve | Water | Held open by power, shut by a spring. Many small "auto return" valves use a capacitor that needs about a minute to charge, so they do not qualify | yes |
| Shore water | Drinking tank only, through an air gap and a fill valve that shuts at full and without power | It never feeds the pipes, so stopping the pump is a second way to stop water | no |
| Fan 2 relay on an airflow switch, other feed than fan 1 | Fresh air | Starts when fan 1 gives no air for 60 s | yes |
| Backup heater stop loop: CO, smoke, lounge and rear window, road contact, room over 28 °C | Backup heater | Stops | yes |
| Wall thermostat, on at 8 °C, off at 10 °C | Backup heater, inside the same stop loop | Starts it | yes |
| Hood contact: desk window open, backup heater off | Hood | Otherwise off | yes |
| Plain thermostats at 5 °C | Tank, pipe and battery warmers | On | tank and battery |
| Charge thermostat at 3 °C, on its own probe | Chargers | Off when colder | yes |
| Low-voltage relay, opens at 49.6 V for 60 s, closes at 53.0 V; each inverter's own low-voltage cut-off | Garden lamps; 120 V comfort loads | Off. Essentials sit ahead of both | yes |
| Gas detector in the battery bay | Bay fan and alarm | On | yes |
| Red switch outdoors | Both battery contactors | Opens them. Everything without its own battery goes dark, so alarms and exit lights have their own | no |
| Battery management | Battery | Disconnects by itself | no |
| Lid switches | Ultraviolet lamps | Off when any cover opens | no |
| Mixing valve, tank thermostat and relief valve | Hot water | No scalding, no overpressure | no |
| Contacts on the knob at Travel, **one pole each** | Water, fan 1, backup heater, mini-split | Off on the road. Fan 2 has no such contact: a little air on the road harms nobody, and one bad contact must not stop both fans | yes |
| Series loop through every latch, jack, panel and shore contact | READY lamp | No power while one is open | yes |
| Wax opener on one garden vent, locked for the road | Garden | Last resort against heat. Not proven; useless where the outside air is hot | roughly |
| Two exits | People | Mechanical, never locked by software | no |
| Frost valves near 3 °C, air inlets | Pipes and heater | Open and drain | no, see the water design |

## The eight modes

The knob by the door sets the mode. On AUTO the server may ask for one of four. A person's setting on the knob always wins.

| Mode | Heat to / cool above | Fresh air | Garden lamps | Water | Dosing | Hood | Backup heater |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Travel | off | off | off | off, pump off | off | off | off |
| Arrival | 18 / 26 °C | 15 L/s | off | on. **First 2 minutes with the zones shut**, then a leak limit of 0.1 L/min, as a pipe test | off | off | allowed |
| Home | 20 / 25 °C | 15 L/s, more at 1,000 ppm CO2 | full plan | on | allowed | allowed | allowed |
| Away | 12 / 30 °C | 7.5 L/s | full plan | garden only | off | off | allowed |
| Energy saver | 17 / 28 °C | 10 L/s | off | on | off | allowed | allowed |
| Winter | 19 / 26 °C | 10 L/s | a quarter | on | allowed | allowed | allowed |
| Maintenance | 18 / 26 °C | 15 L/s | half | on | off | allowed | allowed |
| Emergency | 12 °C, no cooling | 15 L/s; none for 30 min after smoke | off | off | off | off | off |

- **Maintenance:** the part being worked on is locked out by hand with its own isolating switch or valve and a padlock. Software lockout does not count.
- **Emergency** starts by itself on smoke, CO, battery gas or the red button. It ends only when the alarm is quiet and a person presses reset. Heat stays at 12 °C, because a false alarm in an empty house in winter must not freeze it.
- **A leak is not Emergency.** Water goes off, heat and air stay on.
- Settings for people at home are starting points, ASSUMED.

**Load shedding** by battery level, released 5 points higher, agreed with the electrical design (DEC-024, in work): 45% lamps half, 35% lamps off, 25% comfort loads off and heating 3 K lower, 20% call for outside power, At 25%, or in Energy saver when the battery holds under 7 kWh for each day still to go, the **strict saver** starts: no hot water, no Starlink at night, short cooking. The panel says 36 and 12 hours ahead that outside power is needed. 12% essentials only: alarms, lights, water shut-off, one fan, refrigerator, controllers, frost warmers. When the frost warmers run on a battery at 25% or less, the panel says to get outside power within hours or drain and leave; at 12% the refrigerator goes off too, because the warmers cut the last reserve from about 33 to about 11 hours (CALCULATED by the electrical design).

**Tanks:** grey tank at 95% shuts shower and basin. Waste tank at 95% shuts kitchen and toilet and stops dosing. The plants keep their water. Each has a float at the top as well, read by the panel too (DEC-023).

**Drinking water:** main valve shut when the ultraviolet unit's own light sensor fails, or when a conductivity sensor behind the filter finds salt from the garden. The shower that uses its own water again is a later module and has no signals here.

## Leaks

The meters, the tap contacts and the floor strips together find a leak. The water controller looks; the panel looks again on its own.

| Sign | Water off after |
| --- | --- |
| A floor strip is wet | at once, by relay |
| Flow in a zone whose taps are shut, 0.5 L/min or more | 20 s, panel 30 s |
| Half a litre in all has passed with every tap shut: slow or pulsing leaks from 0.1 L/min | 5 min at 0.1 L/min |
| Main meter shows more than the zones together, by 0.4 L/min or 8% | 25 s |
| One draw lasts too long: toilet 3, kitchen and garden 10, bath 15 minutes; all together 20 | that long |

Plus up to 8 s for the valve. **Not found in a minute:** a hidden leak in the same zone as a running tap. **Cannot be shut off:** a leak in the drinking tank itself; its level is compared with the meter, and the panel says to drain it. Draining the tank by hand raises the same alarm, unless the knob is at Travel first.

**Filling empty pipes looks like a leak.** Open the taps to let the air out while filling, then shut them.

## Manual controls that work with the computer off

| Function | By hand |
| --- | --- |
| Water | Hand switch for valve and pump. It goes past the controller and the panel; the floor relay still beats it. A separate spring button gives about 1 L of drinking water, also with a full waste tank. Hand valve at the tank |
| Lights | Ordinary wall switches on the 24 V supply. Two exit lights with their own battery |
| Fresh air | Hand switch per fan. Windows |
| Heating and cooling | The mini-split's own remote. Wall thermostat for the backup heater |
| Drying, garden vent, garden lamps, garden pumps | Hand, off, automatic switch each. Crank on the vent |
| Hood, shower fan | Their own switch |
| Shades, windows, panels, jacks, latches | By hand or crank |
| Dosing machine | Its own panel |
| Battery, solar, shore | Main switches with handles |
| Tanks | One drain handle |
| Departure | Paper list by the door, plus a scale ticket |
| Resets | Three separate buttons: water, alarm, backup heater. Only the moment of pressing counts, so a jammed button resets nothing |

A hand switch bypasses the controller, never the hard-wired layer.

## Departure check

READY lights only when every line is known to be good. Unknown counts as no.

1. **Weight** at most the cap in `params/th01.yaml` less 2% for sensor error, and within 1.5% of the cap of the last scale ticket, at most 90 days old, plus what is in the tanks. New cargo needs a new ticket.
2. **Hitch load** inside its share and under its largest value. Provisional from the gooseneck study: 17 to 21%, at most 1,191 kg. They are replaced when the shared file has `pin_share_min`, `pin_share_max` and `pin_load` under `limits`.
3. **Left and right** wheels within 5%, and no axle or wheel over its limit.
4. **Tanks** at most the road water in the shared file, and a float of its own in each tank must agree.
5. **Twelve latches**, each with a two-way contact, so that a stuck contact shows as broken and not as shut.
6. Jacks up, panels stowed, shore cable off, backup heater off and cooled, dosing machine empty and locked, main valve shut, breakaway battery, tyres. Two-way contacts here too.
7. **The truck** can carry the hitch load: door sticker less people and 60 kg of hitch parts. **These two figures are typed in, and nothing can catch a wrong one.**
8. **Five things only a person can see**, confirmed at most two hours before: hitch locked with chains and breakaway cable; lights and brakes tried; nobody and no animal inside; cargo where the plan says and nothing heavy on the raised deck; chocks and tie-downs off after one walk round.

The lamp needs three things at once: the travel controller, the panel's own run through the whole list, and the hard-wired loop. If something opens on the move, or the speed passes 88 km/h, the driver gets a warning. **It is a lamp and a list. It cannot stop a truck, and it never touches the brakes**, because a false signal at speed would be worse.

## What happens when

| Failure | The house |
| --- | --- |
| No internet | Nothing changes. Only remote viewing and weather are lost |
| No home server | Nothing changes. Knob on AUTO keeps the last mode |
| One controller unplugged or frozen | Table above, within 2 s, and the panel names it |
| One controller alive but wrong | The hard-wired layer limits the harm. For hidden leaks, full tanks and departure, the panel checks a second time |
| All six dead | Heat, fresh air, lights and alarms run. Water is off until switched on by hand |
| False sensor | See the last column of `signals.csv`. Room temperature takes the middle of three; CO2 and battery level take the worse of two; both battery thermometers must agree before software holds back charging; a tap contact that says open for 30 s without flow is not believed; a jammed reset button does nothing |
| Supply A lost | No water and no fan 1. Fan 2 runs. A person can move A's loads to B |

## Not agreed or not possible yet

- **Solar arc and earth-fault protection is not solved** in the electrical design, so it is not in the table above.
- **The dosing machine has no network interface, and after a power cut it waits for a person.** So every withdrawal of its permit ends in a hand restart. It needs a pause input and a read-only data line; add this to the requests in ICD-01. Its fill valve must also drive the `tap_garden` contact, or filling it looks like a leak.
- How the driver is warned in the cab, by wire or by radio.
- Which sensors, controllers and valves. No custom circuit boards at this stage.
