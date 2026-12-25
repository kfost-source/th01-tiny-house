# Two Powerwall-style batteries: what they replace, what they break, and life off the grid

2026-12-25. For Kurt's decision of 2026-12-25: about 27 kWh of lithium in two Powerwall-style units, with or without a hookup. Study on paper: makers' manuals (SOURCED), hand sums (CALCULATED), whole-year run (SIMULATED). Everything is still to be bought, drawn and built. **Reviewed once, corrected; Tesla's, Discover's and Victron's pages were not checked by the reviewer.** Fire tests and the place on the trailer are the battery cooling thread's work.

> **Overtaken in part, 2026-12-25:** Kurt now wants the battery low in the floor, built like an electric car's. Still two separate 48 V halves of about 14 kWh, one for each inverter. The off-grid table, the voltages and the changeover stay; the wall units, their weight and their place do not.

**Recommendation: (b), two 48 V wall batteries of about 14 kWh, one for each half, behind our own two inverters.** Real Tesla Powerwalls are out: the maker writes ["Fully off-grid systems are not supported"](https://energylibrary.tesla.com/docs/Public/EnergyStorage/Powerwall/3/SystemDesign/en-us/GUID-3E19662A-E501-47DB-81AE-E9EC19735B8B.html).

**The largest open point of (b): whether any maker allows such a battery on a trailer.** The EG4 manual says nothing about vehicles, trailers or vibration. The warranty text is still to be read.

## The two ways

| | (a) Complete wall units, Tesla Powerwall 3 as the example | (b) EG4 WallMount All Weather, 48 V, behind our Victron inverters |
| --- | --- | --- |
| Energy | 13.5 kWh usable each, 27 | 14.3 each, 28.6; 22.9 if never below 20%, as the maker advises |
| Off the grid | **Not supported by the maker** | Yes |
| Hookup | Needs [120/240 V in two phases](https://energylibrary.tesla.com/docs/Public/EnergyStorage/Powerwall/3/InstallManual/BackupSwitch/en-us/GUID-EC527BC7-4750-4425-BBC4-DB8C000339B3.html). A 30 A post gives 120 V in one: a transformer would be needed, and the maker does not say if that works | Any 120 V outlet, as today |
| Roof strings | Inputs from 60 to 480 V. A pair gives 84 V, near the lower end; three in a row would suit it better | Pairs and our controllers stay |
| Two halves | Two units, but one gateway joins them: one common point can stop both | One battery, one inverter, one panel for each half, never joined |
| Shock | Solar and battery voltages of hundreds of volts inside the units; our earth-fault design would start again | As today: 122 V solar, up to 57 V battery |
| Night lock, red switch, cold alarm | Red switch only through the maker's own stop input; the rest can stay | All stay |
| Cold | Works from -20 to 50 °C, warms itself below 10 °C | Charges from 0 to 50 °C, discharges from -20 to 55 °C; heater 224 W, on at 0, off at 5 °C |
| Place | "Not in habitable locations"; 1.10 x 0.61 x 0.19 m, upright | Outdoors, IP65; 0.92 x 0.57 x 0.23 m, upright. **Indoors without ventilation only in a space of at least 80 m³, so not in this house; the same holds for a closed outside compartment, which needs ventilation** |
| Charge and fault by wire | Still to be found | **None found:** data cable only (RS485, CAN; Victron is on the list). A wired stop input exists |

## Weight, everything included

| kg | Today, six packs | (a) | (b) |
| --- | --- | --- | --- |
| Batteries | 271 | 264 with brackets (S) | 280 (S) |
| Box, or fixing to the frame | 45 | 15 | 20 |
| Gateway and transformer | 0 | 40 | 0 |
| Inverters | 38 (S) | 0 | 38 (S) |
| Everything else electrical | 169 | about 150 | 169 |
| **Sum** | **523** | **about 470** | **about 507** |

Values without (S) are ASSUMED. On this list (b) is about 16 kg lighter than today and (a) about 50. **But outside compartments, a gas-tight wall and longer cables are not in it, so (b) may save nothing.** (a) would be lighter, but (a) is not allowed off the grid.

**Our own figure for all electrics without batteries is 207 kg** ([electrical power](../gate-1/electrical.md)), against 116 in the old budget. In it: inverters 38, fuses, breakers, contactors and solar shutdown 19, house wiring 18, sockets and bonding 10, rack 8, shore cord 7.5, solar controllers 7, panels and switches 6, converters 4, truck charger 2, cables, and about 60 for safety parts added later. **Part of the cables, two controllers and the ground plugs belong to ground panels. If those stay out, that weight goes too;** about 184 was the figure after all known savings.

## What (b) changes in our design

1. **One battery for each half instead of three packs.** If one fails, that half is gone, not a third of it. So each half must carry air, alarms and one source of heat alone. This was already the rule; now it is needed more often.
2. **Voltages fit:** charge at 56.2 V, hold at 54.0 V, the battery cuts off at 60 V and at 44.8 V. Our 58.5 V relay and 60.5 V clamp stay.
3. **Current fits:** 140 A for long, 200 A for 30 minutes. The inverter needs about 50 A at full power.
4. **Fuses:** the built-in breaker is two single poles **side by side** (125 A each, 250 together), so it opens one line only, not plus and minus. **The wired stop input works by closing a contact: a broken wire does not stop the battery.** So our own contactor and red switch stay necessary. The short-circuit current is unstated, so our large fuse stays right at the terminals.
5. **It works without an app or data cable,** by voltage. **The cold alarm therefore needs its own charge meter with a relay on each half.** It must never depend on the data cable.
6. **Frost, a trap found in the review:** the battery's own heater stops at 5 °C, but our frost relays allow charging only from 6 °C. **A battery that froze once would then never charge again.** So the compartment is insulated and kept at about 8 °C by a warmer of its own, or the relays are set lower, open at 1 and closed at 3 °C (both proposals). Our probes sit outside a sealed case and read the air, not the cells; that needs a test. The heater's own supply is unstated.
7. **Storage only between 0 and 45 °C.** A house parked empty in deep winter must keep the compartment warm or take the batteries out, at 140 kg each.
8. **One battery that switches itself off now empties a whole half's bus in full sun.** Until now all three packs had to leave at once. So the voltage peak, up to the panels' 122 V, follows from a single fault, and the clamp against it becomes a must. None is chosen yet.
9. **Case bonded to the frame** by its earth screw, as the maker asks. On the trailer that is right.
10. **It stands on feet; the wall must not carry it.** So it needs a platform on the frame, with straps for braking and a crash. 15 cm free on each side, also between the two.

**Others like it,** if the papers rule this one out: Discover DLM-16000-48V, 16 kWh, about 136 kg, IP65 (a dealer writes "not rated for excessive vibration"); EG4's indoor model of the same size is not made for outdoors. **No battery with a clear yes for trailers was found.**

## Where the parts sit

Kurt, 2026-12-25: the batteries stay on board at all times. Judgement and hand sums. **For now the inverters stay in the power bay inside; only the batteries go out.** Two places are being compared: the rear wall, or one notch in each long side behind the wheels.

**Cable from battery to inverter, one way, per half:** up to 5 m is fine. Above 5 m the inverter's maker asks for 2/0 AWG instead of 1 AWG, so with 2/0 up to 10 m would do. Each metre of 2/0 pair weighs about 1.4 kg. **The two units may stand apart;** each half has its own cable and its own fuse, and that fuse sits at its battery, never at the inverter's end.

**Inverters and large fuses in outside compartments beside the batteries: recommended, but behind a gas-tight wall, not in the same space.**

| | What it does |
| --- | --- |
| Fire | No 48 V battery cable inside the house. But an inverter has relays that spark, and a failing battery gives off gas that burns. So: separate spaces, separate vents, sealed cable passages |
| Heat | Each inverter gives off roughly 60 W at 1 kW and 130 W at 2 kW (ASSUMED 94%). Good outside the rooms in summer; that heat is lost in winter. Our locker already reaches 43.6 °C on paper, so the compartment needs shade and a filtered fan |
| Water and dust | The inverters are not made for spray. The compartment must keep road water and salt out while air goes through. This is the hard part |
| Noise | Fans and hum leave the bedroom |
| **Shock** | **Still to be solved.** The compartment hangs on the same metal frame. A solar fault still puts its voltage on the frame, so all rules of [electrical safety](electrical-safety.md) stay |

The solar controllers should sit there too; then no solar line enters the house either.

## The rooms' climate unit from either half

Wanted by the climate study, so that one failing half does not end the heating. **Possible, by hand and by itself. Concept, still to be drawn, not in the night lock's table yet.**

- Two contactors with two poles each, live and neutral, **locked against each other mechanically.** Two inverters joined out of step could put 240 V across them. The night lock must know the changeover's position.
- **By hand first:** a switch at the bed, A / off / B, carrying only pilot current, with a pause of about 5 minutes for the compressor (ASSUMED, its manual decides).
- **By itself only if inverter A stopped for a reason that cannot come from the unit.** A short in the unit may stop inverter A before any breaker trips, and the changeover would carry the short to B. So it is blocked after overload, a tripped breaker or earth-fault switch, smoke, refrigerant or the red switch. If that cannot be told apart by wire, it stays by hand and the siren calls.
- **Load:** both climate units and the kitchen's small loads are about 2,100 W, against 1,940 W for the inverter in the hottest bay and 1,840 with one fan dead. **So garden unit, dehumidifier and hob are held off before the room unit comes over.** Half B then lasts about 8 hours, with both units about 5.

## What a pack in the floor must have (electrical side)

Judgement; reviewed once, corrected, the corrections still to be reviewed. For each half:

1. **Fuse at the cell end (class T), and a second one or a fused service plug in the middle of the row.** A plus line touching the case before the fuse is otherwise a dead short through case, frame and joint. The breaking current must exceed the short-circuit current of the cells.
2. **Contactors in plus and minus, inside the pack or in a box right at it, closed only while current holds them.** The red switch, the battery's controller and a separate, hotter limit open them. **Frost and charge-heat switches must not:** they stop the chargers only. Otherwise frost kills the heating of that half and leaves the panels on an open bus, up to 122 V.
3. **Closing order:** test insulation, close minus, then a resistor, compare voltages, then plus, with loads and solar held off. About 20 ohm: 2.9 A, 5 seconds (50 mF ASSUMED). A time limit; proof contacts show a weld.
4. **A service plug reached from outside, with an interlock that opens the contactors first.** Pulled under load it would arc. Locked against children.
5. **Both poles insulated from the case, the case bonded to the frame,** the one joint between 48 V minus and frame outside the pack at the earth-fault device. Insulation is tested before every closing.
6. **By wire:** charge allowed, discharge allowed, fault, gas or smoke, water. A broken wire counts as a fault. "Stop charging" goes out before the battery opens, but **after a short circuit there is no warning, so the voltage clamp stays a must.**
7. **Also:** a gas vent away from doors and beds, warming to about 10 °C, every cell watched, protection against stones and a crash. A pack built from bare cells has no listing of its own.

**Reach:** up to 5 m one way to each inverter with 1 AWG, up to 10 m with 2/0. 16 LFP cells in a row, 51.2 V, charging at 56 V, at least 100 A lasting. No plus line shares a duct with the other half.

## Ready-made batteries for the floor

From public pages only; nobody was contacted.

**RoyPow MBmax14.3H** ([product page](https://www.roypow.com/high-volt-lithium-marine-battery-system-mbmax14-3h-product/)): 51.2 V, 280 Ah, 112 kg, 0.80 x 0.47 x 0.25 m, ship approval, valves for an exhaust duct, a fuse in each pack. **Not usable alone on what is published:** the product page starts at 102.4 V, two in a row, with the maker's own switch box. The ship approval is reported to cover a single one, but with that box (floor pack study, not read here). The page does not say whether contactors, a heater or wired signals are in the module, nor whether its built-in controller works without that box. It gives 140 A in one place as lasting and 100 A in another, and IP67 and IP65.

- **Could be added outside without opening it:** contactors in plus and minus, large fuse, pre-charge, meter, frost and heat stops, insulation test.
- **Could not:** cell voltages and cell temperatures. Without the controller's word that charging is allowed, nobody may charge it. **So it stays out until the maker's papers show one module working alone.**

**EPT 48 V, low-voltage version** ([product page](https://eptechnologies.dk/lv-solid-state/)): 51.2 V, 14.3 kWh, 102 kg, 0.81 x 0.43 x 0.25 m, 220 A lasting, IP65, from -10 to 60 °C, a fuse reachable from outside, data line "Victron compatible", any number side by side. The maker's EU declaration names IEC 62619; no US listing is shown.

| Point | Finding |
| --- | --- |
| One module as one half | Likely, not stated outright |
| Our own fuse and contactors beside it | Possible |
| How it opens its circuit, pre-charge | **Unknown** |
| Cell voltages and temperatures from outside, wired signals | **Unknown** |
| Its own fuse enough for our leads | **Still to be shown:** size and breaking current missing; with 220 A lasting probably too large for 2/0 |
| Gas outlet, heater, limit for charging in the cold | Unstated |

**Not to be chosen before its manual is on the table.**

**Expion360 EX2 Edge 48 V** (maker's [manual of October 2024](https://nomadicsupply.com/wp-content/uploads/2026/05/ex2-manual-48v-10-2-24.pdf), from a dealer; the maker's own site is still to be read): 3.07 kWh, about 30 kg, 60 A lasting, UL 1973 by ETL, made for RVs.

| Question | Finding |
| --- | --- |
| Four side by side as one half | **Yes, as two strings of two on one busbar,** cables of equal length; "more than two in one string" is forbidden. 240 A lasting, 12.3 kWh, about 122 kg. Three strings: 18.4 kWh, 183 kg |
| Victron | Named, with the data cable |
| Data from outside | Voltage, current, temperature, charge, warnings. **No wired signal** for charge or fault |
| **How its switches behave** | They open on short circuit, overcurrent, heat, cold and full, and **close again by themselves once the fault is gone.** It tries again every 60 s and locks after three times. So our own contactor must latch open **at the first trip.** It trips at 58.4 V, so our relay must sit lower. What happens when a switch fails is unstated |
| Cold | **Only 12 A each from 0 to 10 °C,** 48 A for four, while up to about 95 A can come: the chargers need a lower limit in the cold. The manual asks for a switch that cuts solar below 0 °C. Stops charging at 0 °C, discharging at -20 °C. Its heater works between 0 and 15 °C and has a button on each battery, so it can stay off at night |
| Place | "Enclosed compartment with vents", protected from water; upright, flat or upside down, never with the terminals facing down |
| Warranty | Excludes collision and road debris |

**Electrically it was the clearest of the first three:** listed, made for RVs, allowed to run alone, with a manual. Its price is less energy for each kg: 27 kWh would take nine, 24.6 with eight. Fuse, contactors, meter and frost stop stay ours.

**MG RS230 with the maker's control box Master LV** (battery manual 1.2 of 2024-11-08, battery data sheet, [box data sheet of 2024](https://fvcomponentes.com/wp-content/uploads/2024/09/Ficha-tecnica-BMS-MG-Master-LV-24-48V-600A-M12-MGMLV482600.pdf); the box's own manual could not be opened): 51.2 V, 11.8 kWh, 95 kg, 0.65 x 0.39 x 0.29 m; box 6 kg, 0.43 x 0.23 x 0.12 m.

| Question | Finding |
| --- | --- |
| Can each half stand alone? | **Yes, with one box for each half.** The maker wants one box for each string. One box for both would join the halves: no |
| Lasting current | 230 A; 69 A recommended with air cooling only. The inverter's full load is about 54 A: fits. Charging must be held to 69 A: sun, post and truck together could bring 95 |
| Contactor | In the box, **in plus only,** with pre-charge and fuses. Opens by itself on a fault. How it latches, fails or comes back: **still to be read** |
| **Signals by wire** | **Yes, the only one of the four:** relay contacts without voltage for "charging allowed", "discharging allowed" and one free to choose (0.8 A at 60 V). Emergency stop input by wire (M12 model) |
| Victron | Not named in these papers. The relay contacts can work without a data link |
| Cold | Charging from 0 °C, stop at 0, free again above 1 °C. No lower limit on current near 0 °C found. No heater inside; a water circuit can warm it |
| Heat | Default setting stops charging at 45 °C, warning at 43 |
| Own use | **8.7 W a box when on: 0.42 kWh a day for two, about 150 a year** |
| Short circuit | 3.1 kA cold to 6.6 kA hot: a class T fuse can break that |
| Full voltage | Charge at 56.4 V, at most 58.4: our voltage relay at about 57.5 V, as for the Expion360 |
| Place | Battery IP65, but its manual wants a moisture-free space. **Box only IP22, plastic:** dry inside space |
| Energy left when aged and cold | About 8.5 kWh (11.8 x 0.8 x 0.9). The climate table asks 8 for +7 °C: just met, no margin |

**Where its live leads start: at the battery's terminals.** The contactor and the fuses sit in the box, not at the battery. The box is not made for the outside, so it stands in the power bay, and the leads up to it stay live after the red switch. **So it does not solve the live leads for sleeping.** It would only if a maker's box stood dry, right beside the battery. Our large fuse at the terminals, the separate pipes and the service plug remain; our own second contactor covers the minus and a welded one in the box.

**Of the four it is the best on paper for wiring,** because of the wired signals, the stated short-circuit current and a contactor made for it. Against it: less energy, 0.42 kWh a day of its own use, and the unread manual of the box.

**A battery with a listing and a built-in controller that is made to run alone** needs only the box beside it: fuse, contactors, pre-charge, meter and clamp. Its own switch is mostly electronic and can open without warning, and it can fail closed. So our contactors stay. 

## Life off the grid

Same house, same comfort in most hours; the heavy things follow the sun.

| Always | When the sun has filled the batteries | Off without a post |
| --- | --- | --- |
| Alarms, controls, air exchanger, lights, refrigerator, water, phone network, drinking pump | Hot water once a day, about 13 to 18 o'clock; cooking the main meal at noon, best in the pressure cooker; charging devices; dish 4 hours; dryer | Both electric heaters. Garden lamps, except for what the sun leaves over |
| One climate unit, with wider limits by night | Second climate unit; precooling and preheating by day | |

**The rule by charge:** above 80% everything; 80 to 50% no lamps, no dryer, hot water only in the sun; below 50% one climate unit and what always runs; **below the night's mark nobody goes to sleep in cold without a post.** The climate study sets that mark.

What always runs takes about 4.2 kWh a day; with hot water, cooking, dish and devices 6.8, before heating and cooling (today 10.6).

| No garden, two wall units, six roof panels | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Roof brings, kWh a day | 9.9 | 7.7 | 7.3 | 11.8 | 9.1 |
| Off-grid mode uses, kWh a day | 9.8 | 11.3 | 8.8 | 11.6 | 10.4 |
| **Missing, kWh a year (days)** | 692 (137) | 1,603 (196) | 1,097 (201) | 453 (180) | 723 (210) |
| Same with a connected life and all savings, six packs | 879 (157) | 1,935 (256) | 1,367 (226) | 823 (244) | 1,141 (273) |
| **Months that need about nothing** (at most 5 kWh) | Apr, May, Jun, Jul, Aug, Sep | May, Jul | May, Jun, Jul, Aug | Mar, Apr, May | none |

- **So it runs on its own for part of the year.** In the four cooler cities the gap is mostly winter; **in Phoenix it is summer: most of the gap falls in July to October.** Then it needs a hookup or a milder place. Bigger batteries hardly help: doubled, Denver would still miss 623 instead of 653 kWh (reviewer's run, before the valve correction). The sun is missing, not the store.
- **Keeping the batteries warm is not in the table.** Bare cases outdoors would raise Denver from about 650 to 950 and Minneapolis from 1,540 to 2,120 kWh a year (reviewer's sum, ASSUMED heat loss). Good insulation is therefore part of the design.
- The run keeps normal room temperatures. Wider limits save more, not counted. No garden lamps at all are in it.
- **Without any sun, on a January day in Denver,** half A lasts about 1.2 days, because the halves are never joined. Both together would last 1.8.

## Open

Trailer and warranty; short-circuit current; the clamp; warming and ventilating the compartment; the heater's supply; distances to doors and windows (not in the manual, fire rules decide); a meter with a relay for each half; whether 280 kg fit behind or beside the wheels.
