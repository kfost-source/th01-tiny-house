# House wiring plans, sheets E1 to E9

2026-12-25, electrical. **CONCEPT, NOT FOR CONSTRUCTION. Design stage, buying and tests still to come; nobody sleeps aboard with this battery (DEC-055).** Labels: S = SOURCED, A = ASSUMED, the rest CALCULATED or SIMULATED as said.

**Result**

- The missing circuits are drawn, nine sheets. A small program tries every sheet: each wire broken, each contact stuck, each relay stuck, against 19 events in three states of the household. **No single one of these keeps a danger running,** except the hand switch for the garden lamps, where one stuck contact leaves half the lamps on.
- **One whole sensor or switch that always says "well" goes unnoticed** for refrigerant, wet floor, the truck plug's socket, one gas fan's air switch, and the main or red switch itself. Smoke, carbon monoxide, battery gas, wheels, frame watch, water and heat at the batteries have two devices each.
- **That checks the plan on paper, not a house.** Still to be tried: two faults at once, shorts between wires, wrong wiring, timing, fire in the bay.
- **72 hours without sun is not reachable where the house needs heat.** Aged battery, everything off that may go off: about 51 h with no heating at all, 21 h in a Minneapolis January.
- Weight of the power equipment: 164 kg, was 154. The old packs' cables are out, 238 relays and contactors are in.
- The relays need more power than planned: 73 W off the grid instead of 12.
- **New on 2026-12-26:** [a full drain stops a climate unit only over 10 °C outdoors, garden flap, hob alarm, frost sensors in the water chain](wiring-frost-flap.md). That page counts where it differs.
- **New on 2026-12-25, evening: a lock in the wires.** After heat, battery gas, water or fire at the batteries, or when a half drops out by itself, START stays dead until a professional turns a key inside the closed bay (section "The lock"). It holds after a power loss, and a dead sensor locks too. **Two readers got past the first versions. The lock is now a new, simpler one (DEC-063):** a permit for one start, spent when BOX is pressed. A program walked it through every order of switching, with all parts well and with every single fault: no way past on paper. **It stands on a proof that the maker's box is really closed; that part is still to be found.**
- **Also new:** an air switch at every gas fan, the fans in two groups on two supplies, garden lamps off at 30 °C, drying by the climate units and the exchanger, a rounded saddle for the roof leads, shore plug before the start.
- **2026-12-25, 10:10 UTC: a tripped battery box is set back with two buttons on the bath wall, nobody opens the power bay** (section "Reset"). On the way a real mistake turned up: as drawn before, no start would ever have held, because the plan waited for a "yes" that the maker's box gives only minutes later. Mended and tried by the program.

## The sheets

Data `electronics/power/wiring.yaml`, program `wiring.py`, all faults and the relay count in [faults.md](../../electronics/power/wiring/faults.md).

| Sheet | Shows |
| --- | --- |
| [E1](../../electronics/power/wiring/E1.svg) | Main switch inside, red switch, START and BOX buttons, the lock, both battery cut-offs, filling and emptying the capacitors |
| [E2](../../electronics/power/wiring/E2.svg) | Shore inlet: earth-fault switch, guard, two cut-offs, the direct circuit for the room unit |
| [E3](../../electronics/power/wiring/E3.svg) | Frost and heat stops of the chargers, solar cut-offs, battery warmer |
| [E4](../../electronics/power/wiring/E4.svg) | Gas, smoke, carbon monoxide, fire outside, road: which fans and machines each one stops |
| [E5](../../electronics/power/wiring/E5.svg) | Night lock, machines on 120 V, changeover of the room unit |
| [E6](../../electronics/power/wiring/E6.svg) | Garden lamps: supplies and the second cut |
| [E7](../../electronics/power/wiring/E7.svg) | Charge contacts at 80 and 40%, green lamps |
| [E8](../../electronics/power/wiring/E8.svg) | Alarm chain, both sirens, bed door magnet, frame watch |
| [E9](../../electronics/power/wiring/E9.svg) | Router, dish, water valves, pump |

**How it is built:** everything that may run is held in by current, so a broken wire means off. Every cut against danger has two ways with their own contacts, relays and fuses; where one sensor feeds both, it is named above. After a stop a person starts again, and a stuck button starts nothing.

**Choices made here, easy to change:**

- **Main switch and red switch have six poles,** two for each half and two for shore, and eight small contacts that close when it is off, four for the alarms ("switched off on purpose") and four for the lock. With four, one welded pole kept half the house on.
- **Gas, smoke and carbon monoxide relays are fed from both batteries and one alarm battery.** Before, one flat alarm battery stopped all fresh air.
- **"Fire outside" (SAF-49) stops every fan that moves room air and shuts the bed door, by relay, without program.** Today it listens to the four wheel sensors and the heat loops under the house. Other places are for safety to name.
- **Wind meter at 12 m/s, and a bed door that fell shut at night,** sound both sirens by relay.
- **Smoke, battery gas, unknown gas and carbon monoxide stop every fan, the gas fans too, and both climate units** (climate study, 6c96613). Unknown gas opens the same contact as battery gas. **So each of these sensors must be shown to be blind to R-454B before a unit is filled,** or a leak switches off its own protection.
- Unknown gas, a dead gas detector or its broken wire make the house dark after 10 s. Sirens and exit lights have their own batteries. False alarms are the price.
- **After smoke, carbon monoxide, battery gas, fire outside or refrigerant nothing comes back by itself:** fans, climate units, hob and heaters wait for a person at the reset button (decision of the project, same as in the control program). Smoke cuts shore too, with a reset of its own.
- **"Frame may be live, stay inside" has its own sounder.** While it sounds, only an "out at once" can start the siren, and then it falls silent: gas, fire, a dropped battery half, refrigerant, wind at 12 m/s. **A dropped or burning half wins** (coordinator), because nobody can wait above it. Out by the nearest way without smoke, away from the battery: down the insulated steps, hand on their rail only, touch nothing else. No steps, or fire at them: jump clear, feet together, never one foot on the ground and a hand on the house. A low frame reading never changes this text, because a loose rod wire also reads low.
- **A short false alarm locks fans and heat until somebody presses reset, so it sounds both sirens until then,** by day too.
- **A gas fan without air** stops both climate units, hob, water heater, garden lamps, dosing machine, drinking pump and its ultraviolet lamp, by relay. So a dead gas fan also means no running water. The hood runs only with its flap proven open (P-30). Since the evening every one of the seven fans has its own air switch: one still fan is enough.
- **A timed button asks for the hob.** The hob has power only while both climate units are off and air is proven at all seven gas fans. The units wait 20 minutes after the hob (A).
- **Refrigerant** (climate study, `gate2/cold-nights` 6c96613): **the gas fans at the units run on, always,** from a battery of their own if the house is dark. At the warning, 3% of the burnable limit, **the drinking pump P-101, its lamp UV-101 and the dosing machine lose power together,** by the same two relays, KSPK1 and KSPK2, which sit in the power bay, away from the units. City water shuts too, because it would run past a dark lamp. Climate units, hob, heaters, garden lamps, garden pumps and all other room fans go off as before; fresh air runs on. The switch is only a help: in a one-minute leak the sensor is too slow, the fans are the protection.
- **Water:** pump, tank valve and house valve hang on one chain in two copies: leak tapes, 15 minutes of pumping, low pressure, full or empty tanks. City water has its own valve. A person lets the water back.
- **Either alarm board sounds both sirens,** and a dead board sounds the other one's.
- **After frost charging waits 6 hours,** two timers, because a warm case can hide frozen cells.
- Truck charging has the same two stops as sun and shore, and stops with the main switch.

`electronics/power/one-line.svg` still shows the old six packs and the tie. It is redrawn without the dryer; its picture copy `one-line.png` is still the older one, to be redrawn with `one_line.py` on the owner's computer. Sheets E1 to E3 count where they differ.

## Reset: a tripped battery box in a closed bay

**Yes, two closed panels are fine. Nothing used daily or monthly sits behind them.** The outside hatch is no way for the owner: its sill is about 2.3 m over the ground.

**What the maker's box offers** ([manual](https://manuals.plus/_mg/master-lv-battery-management-controller-manual), read in a machine summary, S): an input for a button of our own and an output for its lamp. Held 2 s it starts or stops the box; a tap under 1 s clears a fault; without a tap the box goes dark after 10 minutes by itself, and stays off. **So the button, called BOX, comes out of the bay:** one a half beside START on the bath wall, one a half outside beside the red switch.

**Every start in two steps:**

1. **Hold START for a second.** The capacitor row fills with 5 A, 4 to 5 minutes (25 F). Then the FULL lamp in the button lights. Before that BOX is dead.
2. **Hold BOX for 2 seconds.** Its lamp turns steady: the half runs. After our own switching off it may still flash 8: tap it once, then hold.

**BOX works for 60 seconds from the first press (A), then this half locks.** Nobody pressed BOX: after 10 minutes everything lets go by itself, and one more start is allowed.

**Names, settled:** FULL is the lamp in the START button ("filled, now BOX"). LOCKED is the lamp beside it. READY is only the lamp in the cab that belongs to driving.

**After a trip nobody switched, the flashes say who may start.** They last 10 minutes only, and people must be outside then. **So the alarm board has to write the code down and show it later; that is still to be built or programmed. Until it is: code unknown means no start.**

- Out first. **Back in only when nothing is seen, smelled or heard for an hour (A; a fire engineer has to set it)** and no gas, smoke, heat or water alarm sounds.
- **One try. The same half trips again within a day: leave it off,** its service plug is pulled by a professional.

| Flashes | Meaning (S) | Then |
| --- | --- | --- |
| 8, **and a hand moved the switch before** | Stop line open: main or red switch, service plug, heat in the bay, gas | **You switched it off yourselves: one start. Heat, gas or unsure: no start, also when the cause seems gone. Professional** |
| 5 | Filling unfinished | One more start, if LOCKED stays dark |
| 4 | Too hot or too cold | No start. Professional. The rules for 42, 45 and 53 °C count besides |
| 3 | Voltage too low or too high | No start. Professional: the box's contactor is open, so nothing can charge the battery until the maker says how |
| 2, 6, 7, 9 to 13, or unknown | Fault in battery or box, blown fuse | No start. Professional, by the outside hatch |

**Stricter since 2026-12-25, evening:** the first version of line 8 allowed a start after heat or gas "once the cause is gone". The owner's page [Starting the battery](../../handbook/routines/18-starting-the-battery.md) forbids it, and the stricter one counts. SAF-45 now says it too: a half that switched itself off for heat, gas or an unknown cause stays off until a professional has cleared it. After smoke, fire or a gas alarm people go back in only when the fire service or a qualified technician says so. Since the evening the wires forbid it as well, see "The lock".

**What the wires add:**

- **START is dead after heat, gas, water or fire at the batteries, until the key** (relays KBS and KPM, see "The lock").
- **BOX alone starts nothing, also when it sticks,** and cannot wipe out a code: it is dead until FULL.
- **A dead short is found while filling:** 5 A cannot lift the voltage, so our cut-off never closes.
- **A low half can charge again.** Before, it dropped off as soon as the box forbade giving power. Now, as long as the box itself has not tripped, it stays connected with its loads off, and sun or post fills it.
- **No charger may push into a bus without its battery:** charging also waits for our own cut-off.
- **A resistor empties the capacitor row after OFF,** 47 ohm, 1.2 A, under 10 V in about 35 minutes. Before, it could have stayed at 50 V for hours.
- **Moving day is quiet.** Switching off on purpose, straps off, wind and no fresh air would have sounded both sirens on the road. Now a half switched off by hand is no drop-out until it runs again. Gas, water, heat, fire and refrigerant always sound, and with the night switch on sleep nothing is muted.

**Before the panels come off** (professional only): red switch off, post unplugged, both service plugs pulled, dark or covered roof, 45 minutes, then measure. The leads from the batteries are live until the service plugs are out. A sign on each panel says so.

**Still unknown, ask or measure:** whether 8 hides the true code after a trip, because our own relays open the box's loop half a second later; whether the outside lamp shows the same flashes as the box; what "allowed" contacts do while the box is off; how long the box waits for the voltage; the buzzer stays in the bay; whether a stuck BOX button makes the box toggle; whether the box starts with our cut-off in its minus. The button's wires are joined to the battery's minus, so A's and B's never share a cable or a switch block.

**What people must reach, and where**

| Thing | Place |
| --- | --- |
| Main switch, START and BOX for A and B | Bath wall, x 1,210 to 1,290, y 800 to 890, z 1,450 to 1,700: handle above, four 22 mm buttons in two rows below, z 1,460 to 1,550 (A) |
| 120 V breakers with their test buttons | Breaker panel at the bay's entrance end, as planned |
| Alarm reset, shore reset, water reset, mute for each half, four charge meters | **New, a proposal:** flat box beside the breaker panel on the bay's entrance end, y 1,560 to 1,820, z 1,420 to 1,980, at most 60 deep, glued on; its wires go through one sealed hole. **It is 0.18 m from the front door's hole, the breaker panel too, so both can be reached from the grass:** all plastic, with a lid, and a sign "both feet inside". Layout has to agree, also that breakers keep their free space |
| Night switch, knob A / B / POST | At the bed, as before |
| Inlet guard, earth-fault switch | Inlet box outside |
| Battery warmer's hand-reset cut-out, solar earth-fault device, fuses, service plugs | Behind panels or at the battery: professional |

## The lock: START stays dead after heat or gas

**What it does (DEC-063, sheet E1).** A half starts only with a **permit**: two relays, KPM1 and KPM2, one a way. **Pressing BOX spends it.** Two things bring it back:

1. **A hand opens the main or red switch while the box is closed and allows giving or charging,** and the batteries were well all through the run (relay KWL remembers).
2. **A professional turns the key of this half** inside the closed bay.

**Every other ending leaves the half locked, with the limits named below:** a trip, also one in the moment of closing, a box that takes back both "allowed" (in frost from the next switching off), a box that refuses for 60 s (A), a blown fuse, a pulled service plug, a dead 12 V supply. Without a permit START and BOX are dead, inside and outside, and the LOCKED lamp lights.

**These take the permit away as well, also from a half that is switched off:** battery gas, unknown gas, 45 or 53 °C at the battery, 75 °C in the bay, water or fire at the batteries: both halves. A dead sensor or a broken wire in the chain of these sensors does the same; a broken wire inside one half's lock blocks that half. A half that already runs goes on in heat, as before; gas, 75 °C in the bay and the box itself stop it. **LOCKED also lights while a half runs and has lost its good record: heat, gas, water, fire, or a broken sensor. It counts as an alarm: out, professional.** Keeping the half running to avoid the lock is forbidden.

**What stays allowed to the owner,** as SAF-45 says: a start after our own switching off, and after a filling in which nobody pressed BOX.

**How a professional clears it:** check the battery and mend the cause; main switch off; box's lamp dark; open the bay's panel, turn the key of this half and let go; main switch on; START, then BOX. One turn gives one permit. No timer sits in it: a relay (KAK) has to see the key at rest first, so a key left turned, turned too early or turned while the power returns frees nothing. **The key stays with the service firm, and none lies in the house.**

**What it stands on: "RUNS", two proofs a half that the box is closed.** They must open in the moment the maker's contactor opens, for whatever reason; a helper contact on it would do. The box's "allowed" contacts and any voltage reading are forbidden for this: both can stand after a trip. **Still to be found and to be tried with every kind of trip.** **Without this proof no half starts or runs by these sheets, and bridging it is forbidden.** If it cannot be had, the lock has to be drawn anew.

**Compared** (`electronics/power/lock-options.yaml`, DEC-063)

| Lock | All parts well | Each single fault |
| --- | --- | --- |
| The older one, listening for trips and refusals | **FAIL** | |
| Plain latch that drops at a trip or refusal | **FAIL:** switch off while the box still refuses, start again | |
| Permit, trusting the box's "allowed" contacts | **FAIL:** a danger in frost leaves the half armed. A contact that stays closed after a trip also gives the permit back | |
| Permit, key for every start | PASS | PASS |
| **Permit with a proof of its own** | **PASS** | **PASS** |

**Tried on paper, two ways.** `lock_walk.py` moves owner, professional, box, danger, timers and both 12 V supplies one step at a time, in every possible order, and goes on until no new state appears. SIMULATED: eleven dangers and the buttons outside, each with all parts well, more than a million states a walk; then again with each of 278 single faults arriving at any moment (for ten of the dangers only the faults between their sensors and the lock, because the rest is the same). **No way past** ([lock-walk.md](../../electronics/power/wiring/lock-walk.md), with everything it takes for granted). It finds the holes of three other locks, and it notices each contact of the lock that is bridged in both ways at once. The house program tells 15 single stories with every fault ([faults.md](../../electronics/power/wiring/faults.md), second table).

**What it cannot do, and what it costs**

- **It counts no tries inside the 60 seconds.** A box that refuses without closing may be asked again until they are over, because the first tap has to clear an old code. **Only the handbook stops it: any count other than 8 means hands off BOX.** 
- **A box that opens by itself in the second and a half after our own OFF** counts as switched off. The program also takes it that nobody switches on again, presses START or turns the key inside that time.
- **A welded contactor in the box holds both proofs closed.** START is then dead, and our own cut-off opens as soon as the box takes back both "allowed". In frost only the hand switches, gas and 75 °C open it.
- **A closing shorter than about 10 ms** is too short for any relay (A). **KRX, the timer that remembers a closing, has to pull in within 20 ms.** The last reader's own program tried it: with 4 to 20 ms none got past, with 40 to 150 ms about 1 run in 55 did, because BOX stayed live after a real trip (SIMULATED). The walk above sets KRX by hand and is blind to this. A buying rule for the part; its data sheet and a trial have to show it. If no such timer can be had, an ordinary relay has to remember "has closed".
- **The 60 s run from the first press and are started once,** when KBO pulls in. A timer that starts anew at each press would allow asking without end, so that kind is forbidden here; the same for TW and TF.
- **With one lock contact welded** the two ways' 60 s can follow each other, so asking a refusing box again can take longer than 60 s. Switched off, on and off within half a second, a permit refused at the first OFF can come back if the box allows again in that moment.
- **These gaps are open against SAF-45:** a refusal inside the 60 s, and a trip in the 1.5 s after our own OFF. They have to be closed, or taken on by the project lead by name, before the first real start.
- **A lock relay that sticks shows only at a professional's visit.** The interval for that visit is still to be set.
- **A hand on the red switch before the sensor speaks** counts as switching off on purpose. Smell, hissing or warmth without an alarm: the table above still decides.
- **A false alarm of a battery sensor needs a professional too.** Until then the room climate unit and fresh air run on the post alone (knob POST DIRECT); without a post the house is dark, people leave. **Storage:** with the main switch off, relays, sensors, boards and gas fans still take about 40 to 50 W (A) ahead of every cut-off. Both batteries are empty in about three weeks, sooner when aged, and then both halves lock. So an electrician pulls the service plugs before a long pause (handbook page 5).
- **One loose wire or fuse can do the same:** lines 402, 403, 404, 427 and 428 stop both halves and lock them; 440, 441 and 809 lock them without a stop, which shows by the LOCKED lamps; the program chirps as soon as one lights.
- **Smoke alone leaves the lock open, on purpose:** burnt toast would otherwise need a service visit. After smoke or fire the page's rule counts: back in and START only when the fire service or a qualified technician says so. Heat, gas or water at the batteries lock by wire.
- **Frost with a low battery:** the box then forbids charging and giving. The half stays connected without loads for as long as the box stays closed, and charges again once it is warm for 6 hours. Switched off in that state it needs the key.
- A hot wheel or brake counts as fire outside, so it locks the next start. That is on purpose: the battery hangs beside the wheels.
- **Two heat probes, two water tapes, two heat switches, two heat loops under the house and two RUNS proofs a half are needed,** one a way, and a key switch a half. The parts list has to follow. Somebody with tools can bridge any lock.
- **To be measured on the maker's box:** how fast it opens after its loop opens (longer than 1 s would lock at every OFF); the time from BOX to closed (sets the 60 s).
- **Contacts of way 1 and way 2 sit on different relays.** A lock relay that sticks in stays unnoticed until the professional tests both ways at each visit.
- "A half dropped out" (DROP) now serves the alarms only. It must be told within 10 s and be true again when FULL lights.

## Before anybody plugs in

**Rule, parked: no plug and no main switch on until insulated steps hang at both doors.** Straps may go on first, with nothing plugged in and the main switch off; the roof panels are then cut off as well. No danger seen in that order.

**On the road it cannot hold:** refrigerator and garden pumps run while driving, and then the truck's plug is in. **The order, a proposal, still to be tried:**

- **Leaving:** read the frame's voltage while everything is still on, then post breaker off, shore plug out. Everybody and everything out over the steps, somebody looks through the house. **Red switch outside off,** steps up, straps off, truck plug in. Then red switch on, START and BOX beside it for each half, about 5 minutes. **That person touches only the plastic box and its buttons;** truck braked, wheels chocked, nobody in the driver's seat, nobody aboard. **They stand beside the front corner on the driver's side and reach round it. Standing under the raised part is forbidden. Out of reach: the house stays parked.** Afterwards the same person reads the volts from frame to stake before anybody touches metal.
- **Arriving:** **red switch outside off before anybody touches the house.** Truck plug out and into its parking socket, straps, both steps. Then red switch on, main switch inside still off, everybody clear.
- **Plugging in, settled: the shore plug comes before the start.** With the main switch off: post breaker off, cord in, one person inside, post breaker on. From here nobody outside touches house or truck. Main switch on, shore reset, read frame against ground. Then half A (START, FULL, BOX), read again, then half B, read again. **So each step adds one half, and the bad one is known by name.** A half brings its roof panels with it by itself, so a leak there reads as that half; after dark it stays hidden, so read again by daylight. Page 12 of the handbook says the same. The other order would start the battery first and then bring the one source that can make the ground itself live to a house people already touch.
- **Shore plug before start also saves the battery:** a flat half fills from the post
- **Start buttons outside,** START and BOX for each half, beside the red switch under a locked cover (sheet E1, lines 113, 114 and 119). It works only while the truck plug is out of its parking socket. Then refrigerator, garden pumps, gas fans and alarms run; climate units, heaters, lamps, other fans and house water stay off by relay. **Wall sockets, router and dish are live too,** so pull everything that is plugged in. **Plugging the truck plug back in while the house runs starts climate units and heaters at once:** red switch off first. Parked, the house starts from inside only.
- **The frame reading counts before the plug is pulled and before anybody steps down.** With plug and red switch off a low reading says nothing about the post. A high one still means: do not touch.
- The handbook's page for moving day must say the same. Its routine 2 asks for "all hands off" and "press both start buttons", without FULL and BOX.

Left over: battery leads and roof leads stay live inside the house, behind their covers. The old metal entry steps (12 kg) go. The steps are still to be designed, and must pass a wet test first (card 13).

**No bed window counts as a way out while the frame is live.** The ladders have glass-fibre side rails (`gate2/ladders-lower-sills`). By hand, wet, salty and with the house's metal at 122 V, 9 mA flow through a person, against 122 mA with bare metal. Insulating caps over the wall's metal and a wet test are missing. In a fire with no other way the window stays the last resort.

**After pulling the shore plug its pins must be dead.** That hangs on the inverter's own guard against feeding back. Choose one with proof, and measure in a trial.

## Products

Nothing is ordered. Prices are not quotes.

| Place | Product | What matters | Still unknown |
| --- | --- | --- | --- |
| Earth-fault switch | [Blue Sea 3106100](https://www.bluesea.com/products/3106100), 30 A, two poles | Trips at 30 mA, breaks 5 kA, 0.39 kg (S) | Trip time; whether the inverter's change from post to battery trips it. Needs a trial |
| Inlet guard | Progressive Industries EMS-HW30C, about $210 | Cuts on open earth, swapped wires, 104 / 132 V (S). Returns by itself after 15 or 136 s | Weight, outdoor rating. **Its bypass switch may not be fitted** |
| **What no guard sees** | | **A post whose earth itself is live** ([how it happens](https://rvelectricity.substack.com/p/what-is-a-reverse-polarity-bootleg)). Only our frame watch finds that | |
| Contactor, 120 V | [Eaton DILM25-01(RDC24)](https://www.eaton.com/gb/en-gb/skuPage.277178..html), 24 V | 0.9 W held, 12 W to pull in, 40 A at 60 °C, 0.53 kg, mirror contact (S) | Locked pair with this coil. Extra contact blocks for the hob's contactor |
| Small relay, linked contacts | Elesta [SIR 4 sensitive](https://pdf.directindustry.com/pdf/elesta-gmbh/sir-4-sensitive-series/13781-845615.html) and [SIR 6 sensitive](https://pdf.directindustry.com/pdf/elesta-gmbh/sir-6-sensitive-series/13781-845621.html) | 0.36 and 0.5 W, -40 to 70 °C, 10 g shock (S) | 12 and 48 V coils |
| Contactor, 48 V and solar | Gigavac GV200, 48 V economizer coil, **with own contact** | About 2 W, 0.38 kg, sealed (S) | Breaking against its preferred direction. **The one in the parts list, GV200QA-1, has no own contact and does not fit** |
| Charge meter | Victron BMV-712, two for each half | 80 and 40%, contact 60 V 1 A (S) | **When the meter dies its contact stays as it was.** So the wire runs over the meter's own feed: power lost counts as low. A meter that hangs is found only by the evening test |

## Relays that need less power

| Off the grid, mean of a January day | Before | Now | How |
| --- | --- | --- | --- |
| Small relays and the timers | 32 W | 53 W | Real relays with a small coil, 0.36 and 0.5 W (S). My first guess of 0.3 W was too low |
| Solar cut-offs, four | 8 W | 3.2 W | Open at dusk by a light switch, close at dawn (9.5 h of light, A) |
| Room unit's contactors, three | 7.2 W | 2.7 W | Eaton instead of Schneider |
| Battery cut-offs in minus, two | 4 W | 4 W | Stay |
| **Together** | **51 W** | **73 W** | Reset and quiet moving day add 7 W, the lock and the air switches 14 W, the drain stop 3 W, the voltage watches and hob relays 7 W: 1.5 kWh a day more than the 12 W of the yearly runs, CALCULATED |

- **All of them still fall open without power.** No latching relay: what carries no safety takes under 2 W, and a relay that stays put without power could stay put when it must not.
- **A saving resistor for each small relay was worked out and dropped.** It would save about another 8 W. The separate reader showed that a hot relay would hold with no reserve, and after a blink of a quarter second would stay off for ever, with false alarms. An electronic holding circuit for each relay may save about 15 W without that (A, still to be designed).
- **The supply of the 24 V relays must stay above 22 V,** because a coil at 70 °C needs 21.5 V to pull in. How the 48 V kind bears 57 V, and whether it is sold, must be asked.
- The contactors take 12 W each for a moment: start them one after another.
- **A welded solar cut-off stays undetected by the house,** because nothing reads its own contact yet.

## The battery's own control box (Master LV)

From the [manual, version 2.0](https://manuals.plus/_mg/master-lv-battery-management-controller-manual); its drawings could not be seen. All S.

| Manual says | What we do |
| --- | --- |
| Fills at most 2 farad before closing. Our capacitor row has about 25 | Our own small converter fills it first, sheet E1 |
| After a fault it waits 10 minutes, then goes to standby. **Whether it then closes by itself is unstated** | Our second cut-off stays open until a person presses START, then BOX |
| Outputs of plug A are tied to battery minus | Only the free contacts of plug B are used, 60 V 0.8 A |
| Which way these contacts rest without power is unstated | **Ask or measure.** If they rest closed, "allowed" lies when the box is dead |
| Its fuses are of the MEGA type, 58 V. What short circuit they break is still to be found | The large fuse at the battery must break it: 3 to 7 kA |
| Dry place, IP22, upright | Power bay |

## Weight

`python electronics/power/size.py --weight` writes the table. The battery's own list (515 kg, DEC-055) holds both control boxes, the second cut-offs, the fuses at the batteries, service plugs and leads. They are now out of ours, and so is the tie that DEC-055 forbids.

| | Before | Now |
| --- | --- | --- |
| Bus and truck cables | 26.2 | 8.2 |
| Fuses, breakers, buses, solar shutdown | 19.0 with contactors | 15.0 |
| Relays and contactors, counted | | 26.6 |
| Charge meters, earth-fault switch | | 2.4 |
| **All power equipment and wiring** | **153.8** | **163.8** |

- Buttons, lamps, key switches, start timers and the emptying resistor, about 2.5 kg (A), are not in it.
- The capacitor row (12 kg, A) and the alarm boards (9 kg, A) are not in it.
- **For the weight list:** with the capacitors 172 kg, before savings. The shared number, 177 after savings, stays high enough; do not lower it before the cable routes are drawn.
- Since 2026-12-29 the ground panels and their leads are out (DEC-093): 153.1 kg with today's relays, [solar-on-roof-wiring.md](solar-on-roof-wiring.md).

## Floor plan 5

Checked against `gate2/interior-short` 3e8c066, by its numbers, not in CAD.

| Point | Finding |
| --- | --- |
| **Alarm box 1** | **Its place is taken** by the control cabinet (x 1,215 to 1,560, y 0 to 600, z 1,995 to 2,440). New place: **above the front door, inside,** x 1,370 to 1,670, y 2,016 to 2,146, z 2,100 to 2,400. The door ends at 2,050 and opens outwards. Points x 1,410 and 1,630, z 2,140 and 2,360, four bolts into plates, so that 6 kg cannot fall into the way out |
| Alarm box 2 | Fits: x -485 to -265, z 1,875 to 2,125 on the bed's door-side wall. 365 mm to the window, 265 to the bed door |
| Power bay, ties to the ceiling | Free. x 2,205 and 3,351 lie inside the bay, 20 mm under the ceiling, 365 mm from the mixing fans |
| Four lead holes, 32 mm | At x 2,262, 2,334, 2,410 and 2,482, so 40 mm of floor stay between them (CAD). **No doubler needed on paper** (shell thread, final frame, all glue torn, severe storm: 70 of 75 N/mm² at the hole's edge, part SIMULATED, part by hand; **no room for larger holes**). Round and smooth, not one long slot, nothing nearer to the wheel box, a sleeve glued through both skins against water. Free. **The plan draws them 24 mm: change.** 98 mm to the fire floor's tube |
| Lead holes and the rail | The rails are channels with the web inside and flanges **outwards** (`chassis/chassis.yaml`), web at y 1,794. The two signal holes sit at y 1,746 to 1,770, moved 3 mm by CAD so that 40 mm of floor stay beside the lead holes: **24 mm free to the web.** If CAD turns the flange inwards, it reaches 1,705 and all six move 67 mm towards the aisle |
| **Red switch outside, start buttons beside it** | Had no place. **Lower front wall under the bed deck, at the sun-side corner: y -100 to 160, z 355 to 655,** so 1.20 to 1.50 m over the road, middle of the switch y 30, z 555. A flat box, 260 wide, 300 high, at most 60 mm proud to the front (x -197 to -137; sizes A). Above: the red switch, never locked. Below: START and BOX for each half, four buttons, under a locked flap. About 107 mm beside the neck's riser (`chassis/frame-v1.yaml`: y 340, 146 wide), which stands further forward and shields it. Leads go down outside into the low power box behind the corner, then to the power bay, about 5 m; none through the shower wall. **Not on a side wall:** the house is 2,420 wide and may be 2,438 on the road, everything included (`params/th01.yaml`), so 60 mm there is too much; the front door also opens over the door-side wall, and behind it come wheels and battery. A sign on the sun-side wall must point round the corner. **From the front door it is a walk round the neck,** so the inside main switch is the first choice there. Fixing, agreed by the shell thread on paper: two plates of 120 x 120 x 5 mm glued in behind the outer skin, middles at y 90, z 415 and 595, 1.6 kN of pull a bolt. The part of the box from y -100 to 20 hangs free over the wall's corner. **Reach, by numbers only:** a hand comes round the corner from the sun side, 167 mm to the switch's middle, and does not pass the riser. To be tried in CAD, also with the truck hitched and turned |
| **Inside main switch** | **Moved to the bath wall,** x 1,210 to 1,290, y 800 to 890, z 1,450 to 1,700 (`plan-5-ways-out.md`), 1.26 m from the front door's hole. Its wires carry only coil current and go up the wall and over the ceiling to the bay, about 4 m; a break means off. Two poles and two wires for each half and for shore, own fuse each |
| **Power bay's front** | **Two closed panels, 433 wide, captive screws. Agreed.** No tool-free door, no leaf of 290. The fire blanket stays on the strip, x 3,050 to 3,366 |

## Roof: two different kinds of wire

**The 10 mm beside the skylight are the problem of the thin steel wires that hold the panels down** (`roof-panel-mounts.md`), not of the power leads. Both are answered, both are sketches.

**Power leads. Chosen: under the panels, then through the wall, no hole in the roof.**

| Way | Finding |
| --- | --- |
| Round the rear of the skylight | Blocked: 9 mm between the last far panel and the crosswise one, and the hold-down wires use the roof's edges |
| Through the skylight's curb | Possible, but ends in the wet garden, and needs a pipe across the whole ceiling |
| **Through openings in the strips under the far row, then the door-side wall into the power bay** | Works on paper |

- **Openings, not a gap** (roof thread, `roof-panel-mounts.md` section 7 on `gate2/roof-mounts-test-load`): each hollow glass-fibre strip under the three far panels keeps its top and all its glue. Only its two sides get an opening 40 mm wide and 18 high, at y 1,800 to 1,840, with a rubber sleeve. My earlier 40 mm gap took 4% of the glue; with one line open the panel then held less than the wind pulls. Sketch: [roof-leads.svg](../../electronics/power/roof-leads.svg).
- **Room:** the sleeve (1.5 mm, A) leaves 37 x 15 mm: four leads of 8 mm side by side need 32. **Plugs do not pass** (about 19 mm thick, A), so they are put on after threading. The leads go in before the panel is glued.
- **Strength of a strip's top over the opening,** by hand, SAF-08 with the upper wind: 22 N/mm² in 1 mm of glass fibre, against about 150 (A). The sides and the glue line next to the opening are still to be calculated; the roof thread adds one such strip to its pull test.
- Sun-side panels: leads run across the house between two strips and join the others at the openings. Crosswise panel: straight forward through the openings.
- **Out:** between two strips to the door side at x about 3,200, over the roof's edge, a drop loop, then level through the wall at z about 2,380 into the bay. A small cover in a 30 mm pocket, so the house gets no wider. It can be seen from a ladder. Metal pipe or box from there to the cut-offs.
- **The roof's edge: solved on paper, see the next section.** The saddle there takes the place of the 30 mm pocket.
- **Bend radius 45 mm or more** with the fine-stranded lead below. Between two strips 113 mm or more are free. **Edges:** a sleeve in every opening, a rounded sill 15 mm at the roof's edge. The strips carry the leads every 153 mm, so no clips under the panels. Nothing touching the panel's back.
- **Usual solar wire is not enough here.** Under the panels it gets 71 to 87 °C, plus its own warmth. A 90 °C wire may carry 41% at 80 °C and 29% at 85 °C ([table](https://www.elliottelectric.com/StaticPages/ElectricalReferences/ElectricalTables/ambient-temperature-correction-factors.aspx), S), nothing above. 8 AWG then gives 16 A at 85 °C, and a string asks for 16.8 with the code's margins. **So a kind for 120 °C is chosen,** next section; its plugs are still to be chosen. Wire table and weight count 8 AWG.
- **Open:** the shutdown units. They are 23 mm thick, fit in the 25 mm gap with 2 mm to spare, and are rated to 75 °C at full current ([sheet](https://ressupply.com/documents/tigo/TS4-A-F_Data_Sheet.pdf), S). It gets hotter there. Free, airy place: the sun side beside the skylight, 124 mm wide.

### Over the roof's edge

`python electronics/power/roof_edge.py`; drawing to scale: [roof-edge.svg](../../electronics/power/roof-edge.svg). CALCULATED from the shell's sizes, sketch.

| Way | Bend, mm | Cut into the corner, diagonal, mm | Least foam left, mm | Inside surface at -10 °C outdoors | For and against |
| --- | --- | --- | --- | --- | --- |
| 1. Square pocket, stiff 8 AWG | 64 | 97 | 61 | 17.8 °C | Cuts through the glued corner of wall and roof; sharp inner corners in the foam |
| 2. Rounded saddle, stiff 8 AWG | 64 | 35 | 123 | 19.3 °C | Works; larger cut, and the lead is only good to 90 °C |
| 3. Tube at a slant through the roof, under the panel | 45 | 0 | hole | – | The lead rises 19 of the 25 mm; but the hole, 30 mm long, sits under a glued panel where nobody can see or mend a leak, right above the power bay |
| 4. Rounded saddle, fine-stranded lead | 45 | 28 | 122 | 19.3 °C | **CHOSEN.** Smallest cut, seen and mended from a ladder, lead for 120 °C at the copper |

- **Chosen: way 4.** A moulded glass-fibre saddle, 43 mm wide inside, lies in the corner, which is cut round by hand. The leads lie on it at a bend of 45 mm, then run 13 mm deep down the wall behind a flush cover. So the house stays as wide as it is.
- **Then a box in the wall,** 69 deep, 60 wide, about 100 high, open slot at the bottom. There the leads turn inwards and rise 10° through a sealed gland into the power bay, at about z 2,390, under the bay's top of 2,420. Water drips off before the hole. 66 mm of foam stay behind the box: 18 °C inside by the simple sum.
- **Lead:** [Helukabel SOLARFLEX-X H1Z2Z2-K UL](https://shop.helukabel.com/us-en/helupower-solarflex-x-h1z2z2-k-ul-m11025147/11025149), 1 x 10 mm², 8 AWG: copper up to 120 °C, surroundings up to 90, 2,000 V, UL 4703, sun and ozone, 8.3 to 8.9 mm thick, bend 5 times that when fixed (S, read in a machine summary). Under the panels 71 to 87 °C are expected, so 3 °C are left; the leads' own warmth adds about 1 °C (CALCULATED). Its UL mark for wet use at that heat is still to be read. Compared: [Prysmian Tecsun](https://www.prysmian.com/sites/www.prysmian.com/files/media/documents/Tecsun-PV-_H1Z2Z2-K.pdf), bend 23 mm but without the US mark; [Southwire high-flex](https://www.southwire.com/wire-cable/power-control/2000-volt-high-flex-copper-type-pv/p/SPEC45412), bend 33 mm, US mark, but 90 °C.
- **Tight:** four leads at their thickest are 35.6 mm wide, the opening in the strips with its sleeve 37. Thread one to try before any panel is glued.
- **For the shell:** cut the corner round, 56 mm along the roof and 43 down the wall, 47 mm wide; saddle laps 25 mm a side and 60 along; joint strength and warmth in its own model. **For the roof:** the strip that holds the wires' ends is cut 47 mm wide between two ends that stand 153 mm apart (93 mm are used, so 30 a side stay). It needs its own way round the saddle and a place in the pull test.

**Steel hold-down wires at the skylight: no hook.** The skylight gets 35 mm narrower instead (coordinator; roof thread, section 7), so the wires end low on the roof as on the other side. The steel hook proposed here before is withdrawn. All wires follow the strips, every 153 mm.

## 72 hours without sun (SYS-003)

`python electronics/power/three_days.py`. Hand sum. Loads A; heat SIMULATED for the older, longer house with average January weather, so it is only a guide. Full at the start, down to 20%, battery aged to 80%: 15.1 kWh, 5.0 a day.

| Average January day | Needs a day | New battery lasts | Aged battery lasts |
| --- | --- | --- | --- |
| Neither heating nor cooling | 7.1 kWh | 63 h | **51 h** |
| Phoenix | 7.7 | 59 h | 47 h |
| Atlanta | 9.0 | 50 h | 40 h |
| Seattle | 9.3 | 49 h | 39 h |
| Denver | 12.7 | 36 h | 29 h |
| Minneapolis | 17.0 | 27 h | **21 h** |

- **Stays on:** refrigerator, fresh air, gas fans, leak sensors, garden fan, alarms, controls, one lamp, phones, router, water by hand for 2 h a day, one simple hot meal.
- **The household switches off:** hot water, dish and server, garden lamps, garden climate unit, extra drying air, dosing machine, three quarters of the garden pumping. Normal life without a post needs 13.0 kWh a day before any heating.
- **Not reachable, said plainly:** an aged battery misses 72 hours in every city's January, and by 21 hours even with no heating at all. A new one misses them too. Minneapolis would need about 80 kWh of battery. The two halves cannot help each other except by the changeover knob, so real life is worse. Hot summers were not counted; there cooling alone empties it.
- **Proposal for the requirement, older sum:** 72 hours only where no heating or cooling is needed and with a new battery (63 by today's sum). Otherwise the house says in the morning how many hours are left, and people plug in or leave.

## Gas fans, garden lamps and drying (climate study of 2026-12-25)

- **Every gas fan has its own air switch** with two contacts: four at the room unit, three at the garden unit. One still fan stops both climate units, hob, heaters, garden lamps, pump and dosing machine by relay, and wakes sleepers. SAF-25 stays UNMET until the gas test.
- **Two groups across both units,** each with its own fuse, converter and two diodes, each fed from the house and from the fans' own battery. One dead supply stops none, one dead converter three or four of the seven. **A broken wire in the smoke and gas chain (14 places) counts as smoke or gas and stops all seven,** and the compressors with them.
- **Garden lamps go off at 30 °C** by two switches of different make, one in each cut.
- **The dryer is out,** with its breaker line, contactor and lock contacts. Its breaker now feeds the exchanger's frost heater, 1 kW, on half B, only on a 30 A post. It runs only while an air switch in the exchanger's duct sees air and panel A is alive, and rests while hob or cooker socket run.
- **Drying:** one relay line sets the exchanger to its fast step (45 L/s, about 60 W more, A); garden flap and garden fan share a line of their own. The fast step rests while the water heater runs, in refrigerant, smoke, gas and carbon monoxide, and under 3 °C without the frost heater. The flap shuts by its spring.

| Together on one inverter, W, three garden bars (210) in each | Runs | Worst start | Limit 2,200 hot, 5,500 start |
| --- | --- | --- | --- |
| A: room unit, sockets, exchanger on its fast step | 1,700 | 2,300 | holds |
| A, if the current relay that holds off the water heater fails | 2,390 | 2,990 | **over by 190,** the inverter has to stop itself |
| B: garden unit, kitchen sockets | 1,210 | 2,110 | holds |
| B in frost: garden unit, frost heater, kitchen sockets | 2,210 | 3,110 | holds against the cold rating of 2,400, 92% |
| B: garden unit, cooker socket, kitchen sockets | 1,910 | 2,810 | holds |
| B cooking: hob, kitchen sockets | 2,110 | 3,010 | holds |
| One inverter lost: room unit dries, sockets, exchanger | 1,800 | 2,700 | holds |

**Locks for that, on sheet E5:** the water heater waits while the room unit draws over 3 A (current relay), hob, cooker socket and frost heater exclude each other.

The climate study's worst hour, 2.5 kW for the whole house, fits the 30 A post: two inverters at 11 A take 2.6 kW, the rest comes from the batteries. Little is left, so charging waits in such an hour.

## What the control program has to follow

Nothing of it replaces a wire. The program's files are untouched.

1. Keep the box's flash code and show it to a person later; show LOCKED for each half with the text "professional"; lit while the half runs it counts as an alarm: "out, professional", and chirp as soon as it lights.
2. Air at each of the seven gas fans: one still: chirp by day, "nobody sleeps here until it is mended". A second one: "everybody out".
3. Shed loads early, well above the box's own low limit, and warn before it in frost. Drying: ask for garden flap and fast step from 6 to 22 h while the rooms are over 50%; exchanger halved under -10 °C outdoors; frost heater holds 0 °C, and "no air through the exchanger" is a fault of its own; units dry from 55 to 52% as in `garden-dryer.md`. Their slow fan step is forbidden. No line for a dryer any more.
4. Garden fan 60 L/s. Lamps off at 30 °C is a wire; the program shows it and lowers the lamps before.
5. Lamp names: FULL, LOCKED, READY (cab only).
6. The order at the panel: post, half A, half B, frame reading after each.

## The charge marks and the 10 °C line, on 23.6 kWh

Half A carries the room unit. Flat out with the few loads that stay: 1.31 kW. The inverters stop at 12%.

| Mark | Aged half, hours to 12%, flat out | A tenth lost to cold as well | Finding |
| --- | --- | --- | --- |
| 80%, on a post in frost | 4.9 | 4.4 | Holds: people have 2 hours to leave |
| 50%, awake on the units | 2.7 | 2.5 | Holds |
| **40%, on battery** | 2.0 | **1.8** | **Just misses the 2 hours if the unit runs flat out.** At 10 °C outside it needs far less, so the mark may stay for the nights that are allowed. **Never use it in frost** |

**Out of force since DEC-068: the bedtime mark on battery is 95%, with water valves and water lamp off, see [the newer sum](wiring-one-supply.md).** It counts fans that were missing here. What follows is the older sum.

**10 °C line, older sum: it holds at 90%.** The climate study's table for this battery asks 6.3 kWh above empty in the half with the room unit for lows of 10 to 15 °C (`nights-on-27-kwh.md`, `gate2/cold-nights`). It counts 110 W of small loads; ours are 174 W by night, so in the worst case, all that can hang on that half, it needs 7.27. A cold, aged half at 90% holds 7.32. **Only 0.05 kWh is left over**, and climate's 72% for cold and age is assumed. A line at 7 °C does not fit. **It holds only with the refrigerator and the garden's stirring fans on half B;** on A they take 0.3 to 0.4 more and it no longer fits. The other half needs 5.7 and holds 7.3. **The 40% alarm may still sound before morning:** in the worst case half A falls from 90 to about 36% in 12 hours, and even a full battery falls to about 37% in 14. The alarm stays, because it means get up and look, but people must know it. A fourth separate reader checked this sum. *Corrected on 2026-12-25: an earlier version asked for 95%. It used the table for a larger battery and took the reserve off twice.*

## Open

**Paused again on 2026-12-25, evening. Whoever goes on starts here, in this order:**

1. Find the proof RUNS: ask the maker for a helper contact on the box's contactor, then try it with every kind of trip. Without it no half may start by these sheets (DEC-063). Then the walk's assumptions, one by one, on the real box.
2. Controls: write down the box's flash code before it goes dark; show it to a person. Ask the maker the points under "Reset".
3. CAD: a hand at the red switch, also with the truck hitched and turned; two lines of the parts list (contactors with their own contact, relays).
4. Choose: small relays for real direct current. At 24 to 57 V a contact carries far less than its 10 A label (Elesta: 7.5 A at 24 V, nothing found for 57 V, S). Fuses behind them are 5 A now; the lamp supplies and the filling converter must be switched by their on/off input. Then: fresh-air sensor, off-delay timers, a place for the shutdown units, a way to start from flat batteries.
5. Run the year again with 73 W for the relays instead of 12, and with the drying of `garden-dryer.md`. The yearly tables still hold the dryer.
6. Copy the branch to the owner's computer.

- **Not on the sheets:** the double earth link with its watch relay (`electrical-safety.md`, section 9), exit lights, chargers of the alarm batteries, minus wires.
- **A battery so empty that its own protection has opened cannot be started here.** Less empty, it charges from sun or post (section "Reset"). With both halves off, on the post alone, the room unit and fresh air run, but a short failure of the post stops them until somebody presses reset.
- "Battery cells too hot" reaches us only through the maker's box; a second sensor at the cells would be better.
- A broken wire in the alarm chain stops all fresh air: 19 places. "Fresh air stopped" must wake people; its sensor is still to be chosen.
- The program stops the fresh air in a refrigerant leak until a technician confirms the opposite (ICD-07). The relays alone let it run.
- The gas fans with their trays (5 kg) and their battery (0.5 kg), A, stand in the climate's weight; the garden fan too.
- After everybody is out the sirens may be silenced by hand; no such button is drawn.
- Refrigerant trips at 3% standing for one minute, or at 10% at once. That delay sits in the sensor's own unit, still to be chosen.

- Whether the contacts of the control box rest open. How the climate units report a fault. Whether anything may switch at all in battery gas: a fire engineer's question.
- The bedtime mark is still read by eye. Exit lights have no product. Which bed window lights up is still to be drawn.
- Steps, rail and frame rod are still to be designed. The acid rinse and the 90% waste switch disagree (SAF-46).
- The yearly runs still count 12 W for relays. 73 W is about 1.5 kWh a day more; off-grid days shrink a little.
- **On a 15 or 20 A outlet and on battery there is no frost heater,** so under 3 °C outdoors the exchanger's fast step rests there. The garden's fan and flap run on: they have their own line now ([wiring for frost and flap](wiring-frost-flap.md)). How the exchanger's core is kept free of ice then: climate.
- **Places:** where the key switches and the LOCKED lamps sit is still to be drawn (bay; beside the START buttons).
- The parts list needs the products above; its owner adds them.

**Review:** a seventh separate reader (Claude, a program run, no person) attacked the new lock with all orders of switching and 2,600 further part faults. With the box behaving as assumed they found no way past. **Five weak points were real:** the box's "allowed" contacts as proof, a refused start that stayed armed in frost, one key for both halves, a BOX window too short for people, a lost good record without a lamp. The first two led to the proof RUNS; all five are mended, the walk was made stricter in the places they named (both supplies apart, each half's sensors apart, contacts bridged on purpose), and it was run again. An eighth separate reader then attacked the mended lock: a box that closes and trips within a tenth of a second was forgotten, a box that takes back both "allowed" for a fault was treated as healthy, one jam in the key switch reached both ways, a welded contactor in the box was missing, and several sentences were too strong. **All mended; the last corrections were walked by the program and are still to be read.**

**Review:** a sixth separate reader (Claude, a second program run, no person) read the evening's changes: 12 findings. Three ways past the lock, the frost heater without air, an overloaded inverter, frost with a low battery and storage are mended or written into the pages; smoke and the lock was decided the other way, reason above. **The corrections were tried by the program; a second reading is still to come.**

**Review:** a fifth separate reader (Claude, not a person) went through reset, outside start, red switch, roof leads, pump and lamp: 12 findings, all worked in or listed as open. The worst: pressing BOX too early locked a half in a state where the sun charged a bus without a battery; the fault code was gone before anybody could read it; moving day set off both sirens. **The corrections after that reading were tried by the program, but they are still to be read.**

**Review:** four separate readers (Claude, not people), 12, 7, 5 and 3 findings, worked in; the third read only the relay saving, the fourth only the bedtime charge. **Nobody has read the last corrections.** The worst of the first: the small converter that fills the capacitors led past both battery cut-offs, so one stuck relay kept half the house live after "off". The worst of the second: with a live frame at night the siren sent people out while the other sounder told them to stay. The first reader also read handbook cards 11 and 13: card 13's order agrees with these papers. **Card 11 must say that a person who had a shock is first pulled at least 3 m clear by dry clothes, before anybody touches them for heart massage.** A first-aid professional must confirm.
