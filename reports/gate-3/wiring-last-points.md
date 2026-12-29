# Wiring: the last open points, decided on paper

2026-12-28, on main c2ab1f71 (house draft 12, revision 29). Wins over older wiring pages where they differ. **Design stage: CALCULATED and SIMULATED on the plan as written; readings and trials on real parts come next.** Where only a maker can answer, a careful value is ASSUMED.

**Result:**

1. **26 alarm wires that each stop both climate units: every one becomes a twin wire.** One loose or broken wire in these 26 lines then changes nothing. A blown fuse, a dead coil or a dead contact still counts as the alarm and stops both units, on purpose. **SAF-21 and SAF-22 stay unmet.**
2. **Converter and battery box at rest: 28 W on a careful count, 32 W is the most the night can bear.** 95% at bedtime stays the mark on paper. Two readings settle it before the first night on battery; over 32 W the mark becomes 97%.
3. **Proof that the battery box is open: no way found without the maker's own contact.** So it becomes a buying condition: no battery box without two helper contacts on its main contactor. **Starting a battery half stays forbidden.**
4. **Every device has a place.** The power bay is full; about 1.5 m of rail is left for more relays.
5. **The tray cables are in the weight list** since revision 29. **This page adds 1.95 kg.**
6. **A second cold pressure switch, PS-104,** beside PS-102: one stuck switch opens no hot valve without cold and leaves the cold taps running by day. Asleep on battery, one stuck on "low" ends them after two minutes: canister.
7. **One bar over both lockable switches at the rear wall:** the padlock goes on only with both off. Design on paper, a mock-up has to prove it.
8. **The garden's 25 L tank gets a high float and a five-minute limit;** the high float shuts the whole house's water.

## 1. The 26 alarm wires

| Way | What it gives | Costs | Verdict |
| --- | --- | --- | --- |
| Leave them | Danger always wins | one loose wire takes the heating | was chosen for lack of weight |
| Each unit on one of the two ways | one wire costs one unit | one blind detector lets a unit run on in smoke or gas | out |
| Three ways, two of three decide | one dead part costs nothing | third set of detectors and air switches, about 25 relays, 4 kg, about 10 W by night. **And the seven gas fans still stop both units one by one, on purpose** | out: much more to go wrong in the chain that protects people, for part of the gain |
| **Twin wires** | **the likeliest fault on a moving house, a loose wire, changes nothing** | 1.1 kg, 0 W | **chosen** |

- **14 lines run out to detectors, plug and air switches** (four cores instead of two), 12 stay inside the bay. The list stands in `wiring.yaml`, `twin`; a test compares it with every wire that stops both units.
- **Each conductor gets a clamp of its own at both ends;** two under one clamp would come loose together.
- **The minus of these coils becomes a closed ring** in the bay, so one loose wire there changes nothing either. **Still single: the supply wires of each detector;** a break there reads as its alarm.
- **What stays:** a crushed cable, a fuse, a coil, a contact. The simulation goes on counting each of the 26 lines as one fault, because a fuse or coil still does it. How long the house then stays above 5 °C stands in [wiring-warm-trays.md](wiring-warm-trays.md), section 4.
- **A short between the four cores** can bridge a detector's contact, as in a cable of two. It blinds one way; the other way still stops everything.
- **The first broken conductor shows nowhere.** Once a year: one off, nothing may happen; both off, both units stop.

## 2. Draw at rest

| | W on half A by night | |
| --- | --- | --- |
| Battery box, "active" | 8.7 | SOURCED: maker's sheet, [in a dealer's copy](https://fvcomponentes.com/wp-content/uploads/2024/09/Ficha-tecnica-BMS-MG-Master-LV-24-48V-600A-M12-MGMLV482600.pdf), read in a machine summary. Whether it holds the contactor's coil is unsaid |
| Boards at the battery's cells | 2 | ASSUMED |
| 24 V converter at 158 W | 17.5 | 15 W fixed (ASSUMED, careful) and 2.5 with the load. Full load loses 38 W: 92.6%, SOURCED from the [maker's test report](http://www.meanwellkr.com/upload/pdf/DDR-480/DDR-480C-24-rpt.pdf); it gives no reading without load |
| **Together** | **28.2** | **32 is the most, so 4 W to spare** |

- **It is thin.** A converter of 88% at a third of its load would lose 21.5 W, and the sum would be 32.2.
- **Two readings before the first night on battery:** converter at 160 W, battery box closed and at rest. Such nights are refused by the program anyway until the night switch is built and tried.
- **Over 32 W: the bedtime mark becomes 97%.** That gives 15 W more. A coil of 5 W beside the 8.7 would already ask for it.

## 3. The proof before a start

The lock lets a half start again only if it knows that the maker's contactor has opened (RUNS, two contacts). Tried now:

| Way | Finding |
| --- | --- |
| Box's "programmable contact", its status signal, its "allowed" contacts | the box's program speaking about itself; they can stand after a trip |
| Voltage or current behind the box | sun or post hold the bus up; no current flows at rest either |
| Resistance across the contactor | battery and capacitor row both have so little of it that open and closed look alike |
| **The key for every start, reading only the box's "allowed" contacts** | **One such lock was drawn and walked, SIMULATED (`lock-options.yaml`, `no-proof`), and it fails twice.** After 6 moves a danger comes while our own cut-offs stay closed for a box that is open and might close. After 7 the box closes, trips by itself, and its button is still live |
| The key for every start, with the proof | no way past in 1,001,728 states (all parts well, 45 °C at half A, buttons inside), but it needs the same proof |

**So none of the ways found replaces the contact.** Decided for buying: **the box comes with a main contactor that carries two helper contacts, joined to its main contacts and led out, opening with them** (contactors of the planned kind exist with one, none with two found on a public sheet, so ASSUMED possible). Is it refused, the choice of battery box is opened again. The box stays closed to our own hands.

**After that, before the first start:** every kind of trip once on a bench, both contacts watched, then the walk's assumptions one by one.

## 4. Places

`electronics/power/bay.yaml` holds every box; `tests/test_power_bay.py` checks overlaps, free space, widths against the sheets' own count, and reach.

| What | Where |
| --- | --- |
| Two inverters | hatch side, side by side, 100 free all round |
| Capacitor rows | under them |
| Bus bars, large fuses, shunts | beside the hatch's edge, reached 60 to 270 sideways |
| 23 contactors for 120 V, 10 for direct current | room side of the same plate, lowest two rows |
| **Two 24 V converters of 20 A,** post's supply, 24/12 V, truck charger | room side, in one row, 40 free above and below (ASSUMED) |
| Solar controllers, two since 2026-12-29 (DEC-093) | row above, 100 free |
| **All small relays, the hob's timers, the timers for filling and rinse** | two leaves behind the room's panels, relays toward the room, and a fixed part beside them behind the fixed strip: 5.9 m of relays on 7.4 m of rail. **Each leaf tips forward on its lower edge,** one at a time, to 50 degrees; at 62 it would strike the garden's sliding doors, hinged at the side the water channel. The plate is then reached from beside the leaf: ASSUMED, mock-up |
| Hob START and END | as drawn: 179 mm beside the hob, over the sink's end. Agreed |
| Kitchen frost sensor | as drawn, lowest cold corner of the sink cupboard. Agreed |
| Outdoor thermostat 1 | as drawn, under the house. Agreed |
| **Outdoor thermostat 2** | **moves from the side wall to under the raised front part,** x -1,500, y 1,990. On the wall it stood 30 proud and in the sun |
| **FILL, RINSE 1, RINSE 2** | a hand-held box on 1.5 m of cable, parked in the valve space under the stairs by the lifted third tread, taken out to be pressed: the coil below can scald after a trip. One hand on the by-pass handle, the other on the box |

**The small relays' width of 27 and 35 mm is ASSUMED;** no public drawing was found. Up to 33 and 43 mm they still fit.

## 5. Four findings from the shared numbers' reader

| Finding | Now |
| --- | --- |
| **PS-102 stuck on "cold is there" leaves the cold taps dry** (asked as FM-W39) | **Two switches of the same kind, PS-102 and PS-104,** one change-over contact and one cable each. Lower contacts side by side: either one calls for water. Upper contacts in a row: both have to say "cold is there" before hot flows. A second contact in the same switch was the other way: a stuck body would take both. **Stuck on "low":** cold runs, hot rests, the lamp burns on and the program calls; asleep on battery cold ends after two minutes. **Left:** a blocked tee ahead of both, or both stuck |
| **A stuck contact of KHW or KZS shows nowhere** | Both are of the planned kind with forcibly guided contacts. The program's line now reads the OTHER side of KHW (line 495, IN_HOT_SHUT), so it closes only when the contacts in 907 and 908 have opened. KZS already read so (494). **Guided contacts are a buying condition;** the simulation takes each contact by itself and shows this link nowhere. **Left:** KHW stuck as a whole passes by both cold switches; lights and program tell, the scald trips stay |
| **KYR and its cable have a fuse alone; one lockable switch locked, the other forgotten, they stay live** (asked as FM-P35) | **One red steel bar on the boxes over the rear door** (`rear_boxes.yaml`). Parked, it covers one screw of each lid. It is meant to swing down only with both switches off, and there the padlock goes (ASSUMED until a mock-up). **It covers units and trays. Inside the boxes both feeds stay live ahead of the switches: lock them at the power bay.** A wired interlock was the other way: two more contacts that stop both units. **Then test for voltage: a welded switch looks "off"** |
| **No light for PS-101, KHW, KZS** | Three lights on the clamps beside the relays. Taps shut: HOUSE VALVE SHUT and HOT SHUT burn, NO PUMP PRESSURE is dark; after a drain it burns (new line 498). **Tap open: HOUSE VALVE SHUT goes dark;** burning on, KZS is stuck and hides a house valve that stands open. 0.15 W together (ASSUMED) |

**Twice a year:** pull one cold switch's plug, open a cold tap: it runs, hot rests. Then the other. Hot water stays forbidden (SAF-18).

## 6. The garden's 25 L tank

Asked by the garden: one float alone could send up to 165 L of drinking water outdoors in about 25 minutes.

| Stop | What it does |
| --- | --- |
| Float LS501 | as before: ends each filling |
| **Five minutes** (25 L take 3.7) | relay KFE ends the filling, stays out until a person resets, and the program calls (lines 928, 499). It counts only while the house valve has power too |
| **High float LS502, two contacts** | opens both relays of the house's own water chain (lines 929, 904): pump, main valve and house valve shut, water heater and flush pump off, and the program says why (930). **So it also stops water through a valve XV-104 that sticks open.** What the pressure tank still holds, a few litres, can run out |
| **Drain valves HV-106 and HV-107** | two end switches in a row on HV6: one of them open, no filling and no feed pump |

- **SIMULATED: with both floats up, each single electrical fault leaves the water stopped,** apart from the high float itself stuck.
- **Its height, settled by the garden (CALCULATED there, branch `gate3/garden-tank-stand`): it opens at z 1,552, 5 mm over the overflow's edge.** First asked for at 25.6 L, under the overflow at 26, water from the drying coils (up to 36 L a day) would have tripped it in ordinary use; that trickle stands 0.2 mm over the edge. A wide open valve, 6.7 L a minute, stands about 10 mm over it. The float has to repeat within 3 mm: a trial with a filled tank is planned. **A leak under 2.3 L a minute passes below it.**
- **The price:** an overfull garden tank shuts all taps until a person has looked. **A broken high float or its wire keeps them dry until repaired: canister.** A long shower during a filling can use up the five minutes: reset. On the road the high float can swing open: reset after parking, as the drain knobs ask anyway.
- **Left:** a valve that sticks open together with a stuck high float; a valve that leaks less than 2.3 L a minute, which runs off by the overflow outdoors; a jammed reset button or a stuck contact in line 928, which starts the five minutes anew each time, with both floats still behind it; a slow leak from the garden's tank, refilled in short pieces: the program calls after two fillings without a delivery.
- Relay KFE holds 0.36 W on half A by night: 5 Wh of the 77 to spare.
- Lamp UV-501 at its new place under the filter: line 440 stays. It and both switches hang under water parts, so tight against water (IP67).

## 7. The front dirty tank and the heater's sump

Asked by plumbing (`gate3/plumbing-draft13`, 44308753):

- **Taps and shower rest at 75% of the front tank's grey side,** a contact of its own (LG75, line 906) in the chamber toward the door; the toilet side keeps its 90% (LW90). Either one shuts the house valve, and hot water with it. A broken wire counts as full. So heater, coil and front pipes always find room there if the flap of the heater's drain sticks.
- **The tape in the closed sump round the heater's drains and relief valves** joins the leak chain: pump, main valve and house valve shut until a person resets.

## Weight

| | kg, ASSUMED |
| --- | --- |
| Second pair in 14 field cables, 80 m of way, 2 x 0.5 mm² | +1.0 |
| 52 more clamps and short wires in the bay | +0.1 |
| Two helper contacts and their leads | +0.02 |
| Thermostat 2: lead about as long as before | 0.0 |
| PS-104 with its branch on the tee and 1.5 m of cable | +0.2 |
| Bar with hinges (CALCULATED from its size, hinges ASSUMED) | +0.15 |
| Three lights, one input clamp | +0.03 |
| Cable of the hand-held button box | +0.1 |
| Garden tank: high float, end switch on HV-107, cables, relay and timer | +0.3 |
| Leak tape in the heater's sump: counted by plumbing | 0.0 |
| Contact LG75 with its lead | +0.05 |
| Tray cables 0.39, counted in revision 29 | 0.0 |
| **Together** | **+1.95** |

Likely sum: 5,639 + 1.95 = **5,641 of 5,670 kg; the middle 5,727.9, 58 over.**

## For the others

- **CAD:** draw the bar over both boxes; PS-104 beside PS-102; draw the bay by `bay.yaml`: plate, two leaves that tip forward, their straps; thermostat 2 to its new place; button box in the valve space.
- **Plumbing** (has answered on `gate3/plumbing-draft13`: PS-104, button box and PS-101 placed; its new leak tape in the sump round the heater's drains is in the chain of the leak tapes, and has a battery and buzzer of its own for the hours without power): a second switch PS-104 like PS-102 on the tee of AC-103; PS-101 with two change-over contacts; agree to the button box beside HV-102.
- **Shared numbers:** 1.95 kg; failure rows for PS-102 and for the forgotten switch by section 5; [DEC-082](../../decisions/DEC-082.md); buying condition for the battery box; two readings before a night on battery.
- **Control program:** once the readings are there, 95 or 97%; line 495 has turned round (IN_HOT_SHUT), 498, 499 and 930 are new (IN_PUMP_LOW, IN_FEED_OK, IN_GARDEN_LEVEL_OK); call when IN_HOUSE_SHUT stays while water flows.
- **Garden:** float LS502 is placed; trial with a filled tank; end switch on HV-107; a message "garden drain open" while HV6 is open.
- **Handbook:** lift each garden float twice a year; yearly test of the twin wires, the two plugs twice a year, bar and own lock at the rear wall; the electrician does it.
- **Battery:** ask for the two contacts once makers may be asked.

## Checks

- **A fresh separate reader (Claude)** found seven points: leaves that struck the water channel, buttons behind a fixed step, a sheet that asked for one helper contact where two are needed, and four texts that said more than was computed. All are mended; **a second reader took these mends and section 5.** It found seven more, mended here: feeds live inside the locked boxes, a bar hinged on the lids, the night case of a stuck switch, a stuck KZS that hides an open valve, leaves that struck the garden's doors, buttons over a hot coil, guided contacts taken for granted. A third read section 6: six points, mended too. **The last mends of each round are read by their author only.** Its own sum of the night power agrees: nothing counted twice, 28.2 of 32 W.
- Start lock as walked before, fingerprint 8d0f484bf57d36ea: the circuit is unchanged.
- Whole suite, 2026-12-28 in the cloud: 3,238 passed, 9 skipped, 1 failed (`test_release_never_clears_the_read_only_mark_itself`; the cloud works as root, and root may write to read-only files).
- After the garden's part (section 6): the wiring tests and the tests on power, decisions and pages again, 282 passed. After section 7 the same again, 283 passed; section 7 is read by its author only. 342 lines, 239 relays and contactors, 163.9 kg, 1,979 single faults.

## Still open, by danger

- SAF-18, 21, 22, 25 unmet; hot water and starting a half forbidden.
- A loose wire in 502 or 505 brings the hob back within its hour; the cooker socket comes back after a reset.
- Small relays for real direct current; a contactor and relay heat of about 100 W in a full bay, on top of the inverters: a sum with the bay's air is due.
- An electrician has to read all of it.
