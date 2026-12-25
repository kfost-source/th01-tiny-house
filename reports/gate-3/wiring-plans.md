# House wiring plans, sheets E1 to E9

2026-12-25, electrical. **CONCEPT, NOT FOR CONSTRUCTION. Nothing is bought, built or tested, and nobody sleeps aboard with this battery (DEC-055).** Labels: S = SOURCED, A = ASSUMED, the rest CALCULATED or SIMULATED as said.

**Result**

- The missing circuits are drawn, nine sheets. A small program tries every sheet: each wire broken, each contact stuck, each relay stuck, against 15 events in three states of the household. **No single one of these keeps a danger running,** except the hand switch for the garden lamps, where one stuck contact leaves half the lamps on.
- **One whole sensor or switch that always says "well" is not caught** for refrigerant, wet floor, the truck plug's socket, and the main or red switch itself. Smoke, carbon monoxide, battery gas, wheels and frame watch have two devices each.
- **That checks the plan on paper, not a house.** Not tried: two faults at once, shorts between wires, wrong wiring, timing, fire in the bay.
- **72 hours without sun is not reachable where the house needs heat.** Aged battery, everything off that may go off: about 63 h with no heating at all, 23 h in a Minneapolis January.
- Weight of the power equipment: 156 kg, was 154. The old packs' cables are out, 121 relays and contactors are in.
- The relays need more power than planned: 41 W off the grid instead of 12.

## The sheets

Data `electronics/power/wiring.yaml`, program `wiring.py`, all faults and the relay count in [faults.md](../../electronics/power/wiring/faults.md).

| Sheet | Shows |
| --- | --- |
| [E1](../../electronics/power/wiring/E1.svg) | Main switch inside, red switch, start button, both battery cut-offs, filling the capacitors |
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

- **Main switch and red switch have six poles,** two for each half and two for shore. With four, one welded pole kept half the house on.
- **Gas, smoke and carbon monoxide relays are fed from both batteries and one alarm battery.** Before, one flat alarm battery stopped all fresh air.
- **"Fire outside" (SAF-49) stops every fan that moves room air and shuts the bed door, by relay, without program.** Today it listens to the four wheel sensors and the heat loops under the house. Other places are for safety to name.
- **Wind meter at 12 m/s, and a bed door that fell shut at night,** sound both sirens by relay.
- Unknown gas, a dead gas detector or its broken wire make the house dark after 10 s. Sirens and exit lights have their own batteries. False alarms are the price.
- **After smoke, carbon monoxide, battery gas, fire outside or refrigerant nothing comes back by itself:** fans, climate units, hob and heaters wait for a person at the reset button (decision of the project, same as in the control program). Smoke cuts shore too, with a reset of its own.
- **"Frame may be live, stay inside" has its own sounder.** While it sounds, only an "out at once" can start the siren, and then it falls silent: gas, fire, a dropped battery half, refrigerant, wind at 12 m/s. **A dropped or burning half wins** (coordinator), because nobody can wait above it. Out by the nearest way without smoke, away from the battery: down the insulated steps, hand on their rail only, touch nothing else. No steps, or fire at them: jump clear, feet together, never one foot on the ground and a hand on the house. A low frame reading never changes this text, because a loose rod wire also reads low.
- **A short false alarm locks fans and heat until somebody presses reset, so it sounds both sirens until then,** by day too.
- **A gas fan without air** stops both climate units, hob, water heater, dosing machine and lamps, by relay. The hood runs only with its flap proven open (P-30).
- **A timed button asks for the hob.** The hob has power only while both climate units are off and air is proven at both gas fans. The units wait 20 minutes after the hob (A).
- **Refrigerant** (climate study, `gate2/cold-nights` 73e3597): from the 3% warning on, everything it names is cut at once. Its new gas fans at the units run on, from a battery of their own if the house is dark; they stop on smoke, carbon monoxide, battery gas and fire outside.
- **Water:** pump, tank valve and house valve hang on one chain in two copies: leak tapes, 15 minutes of pumping, low pressure, full or empty tanks. City water has its own valve. A person lets the water back.
- **Either alarm board sounds both sirens,** and a dead board sounds the other one's.
- **After frost charging waits 6 hours,** two timers, because a warm case can hide frozen cells.
- Truck charging has the same two stops as sun and shore, and stops with the main switch.

`electronics/power/one-line.svg` still shows the old six packs and the tie. Sheets E1 to E3 count where they differ.

## Before anybody plugs in

**Rule, parked: no plug and no main switch on until insulated steps hang at both doors.** Straps may go on first, with nothing plugged in and the main switch off; the roof panels are then cut off as well. No danger seen in that order.

**On the road it cannot hold:** refrigerator and garden pumps run while driving, and then the truck's plug is in. **The order, a proposal, not tried:**

- **Leaving:** read the frame's voltage while everything is still on, then post breaker off, shore plug out. Everybody and everything out over the steps, somebody looks through the house. **Red switch outside off,** steps up, straps off, truck plug in. Then red switch on and the start button beside it, and nobody aboard or holding on.
- **Arriving:** **red switch outside off before anybody touches the house.** Truck plug out and into its parking socket, straps, both steps, red switch on, start from inside, shore plug last.
- **New: a start button outside,** one for each half, beside the red switch under a locked cover (sheet E1, lines 113 and 114). It works only while the truck plug is out of its parking socket. Then refrigerator, garden pumps, gas fans and alarms run; climate units, heaters, lamps, other fans and house water stay off by relay. **Wall sockets, router and dish are live too,** so pull everything that is plugged in. Not read by a second reader. Parked, the house starts from inside only.
- **The frame reading counts before the plug is pulled and before anybody steps down.** With plug and red switch off a low reading says nothing about the post. A high one still means: do not touch.
- The handbook's page for moving day must say the same.

Left over: battery leads and roof leads stay live inside the house, behind their covers. The old metal entry steps (12 kg) go. The steps are not designed, and must pass a wet test first (card 13).

**No bed window counts as a way out while the frame is live.** The ladders have glass-fibre side rails (`gate2/ladders-lower-sills`). By hand, wet, salty and with the house's metal at 122 V, 9 mA flow through a person, against 122 mA with bare metal. Insulating caps over the wall's metal and a wet test are missing. In a fire with no other way the window stays the last resort.

**After pulling the shore plug its pins must be dead.** That hangs on the inverter's own guard against feeding back. Choose one with proof, and measure in a trial.

## Products

Nothing is ordered. Prices are not quotes.

| Place | Product | What matters | Not known |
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
| Small relays, 72 held, and six timers | 32 W | 32 W | Real relays with a small coil, 0.36 and 0.5 W (S). My first guess of 0.3 W was too low |
| Solar cut-offs, four | 8 W | 3.2 W | Open at dusk by a light switch, close at dawn (9.5 h of light, A) |
| Room unit's contactors, three | 7.2 W | 2.7 W | Eaton instead of Schneider |
| Battery cut-offs in minus, two | 4 W | 4 W | Stay |
| **Together** | **51 W** | **41 W** | **0.2 kWh a day less,** CALCULATED. Against the 12 W of the yearly runs 0.7 kWh a day stay |

- **All of them still fall open without power.** No latching relay: what carries no safety takes under 2 W, and a relay that stays put without power could stay put when it must not.
- **A saving resistor for each small relay was worked out and dropped.** It would save about another 8 W. The separate reader showed that a hot relay would hold with no reserve, and after a blink of a quarter second would stay off for ever, with false alarms. An electronic holding circuit for each relay may save about 15 W without that (A, not designed).
- **The supply of the 24 V relays must stay above 22 V,** because a coil at 70 °C needs 21.5 V to pull in. How the 48 V kind bears 57 V, and whether it is sold, must be asked.
- The contactors take 12 W each for a moment: start them one after another.
- **A welded solar cut-off is not found by itself,** because nothing reads its own contact yet.

## The battery's own control box (Master LV)

From the [manual, version 2.0](https://manuals.plus/_mg/master-lv-battery-management-controller-manual); its drawings could not be seen. All S.

| Manual says | What we do |
| --- | --- |
| Fills at most 2 farad before closing. Our capacitor row has about 25 | Our own small converter fills it first, sheet E1 |
| After a fault it waits 10 minutes, then goes to standby. **Whether it then closes by itself is not said** | Our second cut-off stays open until a person presses start |
| Outputs of plug A are tied to battery minus | Only the free contacts of plug B are used, 60 V 0.8 A |
| Which way these contacts rest without power is not said | **Ask or measure.** If they rest closed, "allowed" lies when the box is dead |
| Its fuses are of the MEGA type, 58 V. What short circuit they break was not found | The large fuse at the battery must break it: 3 to 7 kA |
| Dry place, IP22, upright | Power bay |

## Weight

`python electronics/power/size.py --weight` writes the table. The battery's own list (515 kg, DEC-055) holds both control boxes, the second cut-offs, the fuses at the batteries, service plugs and leads. They are now out of ours, and so is the tie that DEC-055 forbids.

| | Before | Now |
| --- | --- | --- |
| Bus and truck cables | 26.2 | 8.2 |
| Fuses, breakers, buses, solar shutdown | 19.0 with contactors | 15.0 |
| Relays and contactors, counted | | 21.4 |
| Charge meters, earth-fault switch | | 2.4 |
| **All power equipment and wiring** | **153.8** | **155.6** |

- The capacitor row (12 kg, A) and the alarm boards (9 kg, A) are not in it.
- **For the weight list:** with the capacitors 167 kg, before savings. The shared number, 177 after savings, stays high enough; do not lower it before the cable routes are drawn.
- W08, the loose panels' leads, still counts although they may not be connected.

## Floor plan 5

Checked against `gate2/interior-short` 3e8c066, by its numbers, not in CAD.

| Point | Finding |
| --- | --- |
| **Alarm box 1** | **Its place is taken** by the control cabinet (x 1,215 to 1,560, y 0 to 600, z 1,995 to 2,440). New place: **above the front door, inside,** x 1,370 to 1,670, y 2,016 to 2,146, z 2,100 to 2,400. The door ends at 2,050 and opens outwards. Points x 1,410 and 1,630, z 2,140 and 2,360, four bolts into plates, so that 6 kg cannot fall into the way out |
| Alarm box 2 | Fits: x -485 to -265, z 1,875 to 2,125 on the bed's door-side wall. 365 mm to the window, 265 to the bed door |
| Power bay, ties to the ceiling | Free. x 2,205 and 3,351 lie inside the bay, 20 mm under the ceiling, 365 mm from the mixing fans |
| Four lead holes, 32 mm | At x 2,262, 2,334, 2,410 and 2,482, so 40 mm of floor stay between them (CAD). **No doubler needed on paper** (shell thread, final frame, all glue torn, severe storm: 70 of 75 N/mm² at the hole's edge, part SIMULATED, part by hand; **no room for larger holes**). Round and smooth, not one long slot, nothing nearer to the wheel box, a sleeve glued through both skins against water. Free. **The plan draws them 24 mm: change.** 98 mm to the fire floor's tube |
| Lead holes and the rail | The rails are channels with the web inside and flanges **outwards** (`chassis/chassis.yaml`), web at y 1,794. The two signal holes sit at y 1,746 to 1,770, moved 3 mm by CAD so that 40 mm of floor stay beside the lead holes: **24 mm free to the web.** If CAD turns the flange inwards, it reaches 1,705 and all six move 67 mm towards the aisle |
| **Red switch outside, start buttons beside it** | Had no place. **Lower front wall under the bed deck, at the sun-side corner: y -100 to 160, z 355 to 655,** so 1.20 to 1.50 m over the road, middle of the switch y 30, z 555. A flat box, 260 wide, 300 high, at most 60 mm proud to the front (x -197 to -137; sizes A). Above: the red switch, never locked. Below: the two start buttons under a locked flap. About 107 mm beside the neck's riser (`chassis/frame-v1.yaml`: y 340, 146 wide), which stands further forward and shields it. Leads go down outside into the low power box behind the corner, then to the power bay, about 5 m; none through the shower wall. **Not on a side wall:** the house is 2,420 wide and may be 2,438 on the road, everything included (`params/th01.yaml`), so 60 mm there is too much; the front door also opens over the door-side wall, and behind it come wheels and battery. A sign on the sun-side wall must point round the corner. **From the front door it is a walk round the neck,** so the inside main switch is the first choice there. Fixing, agreed by the shell thread on paper: two plates of 120 x 120 x 5 mm glued in behind the outer skin, middles at y 90, z 415 and 595, 1.6 kN of pull a bolt. The part of the box from y -100 to 20 hangs free over the wall's corner. **Reach, by numbers only:** a hand comes round the corner from the sun side, 167 mm to the switch's middle, and does not pass the riser. To be tried in CAD, also with the truck hitched and turned |
| Inside main switch | Free, on the bay's front, 1.1 m behind the front door's hole |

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
- **Strength of a strip's top over the opening,** by hand, SAF-08 with the upper wind: 22 N/mm² in 1 mm of glass fibre, against about 150 (A). The sides and the glue line next to the opening are not calculated; the roof thread adds one such strip to its pull test.
- Sun-side panels: leads run across the house between two strips and join the others at the openings. Crosswise panel: straight forward through the openings.
- **Out:** between two strips to the door side at x about 3,200, over the roof's edge, a drop loop, then level through the wall at z about 2,380 into the bay. A small cover in a 30 mm pocket, so the house gets no wider. It can be seen from a ladder. Metal pipe or box from there to the cut-offs.
- **Bend radius 64 mm or more** (8 times an 8 mm lead, A). Between two strips 113 mm or more are free. **Edges:** a sleeve in every opening, a rounded sill 15 mm at the roof's edge. The strips carry the leads every 153 mm, so no clips under the panels. Nothing touching the panel's back.
- **Usual solar wire is not enough here.** Under the panels it gets 71 to 87 °C, plus its own warmth. A 90 °C wire may carry 41% at 80 °C and 29% at 85 °C ([table](https://www.elliottelectric.com/StaticPages/ElectricalReferences/ElectricalTables/ambient-temperature-correction-factors.aspx), S), nothing above. 8 AWG then gives 16 A at 85 °C, and a string asks for 16.8 with the code's margins. **So 8 AWG of a kind for 105 °C or more, wet and in the sun, plugs too; none is chosen.** About 1 kg more, not in the table.
- **Open:** the shutdown units. They are 23 mm thick, fit in the 25 mm gap with 2 mm to spare, and are rated to 75 °C at full current ([sheet](https://ressupply.com/documents/tigo/TS4-A-F_Data_Sheet.pdf), S). It gets hotter there. Free, airy place: the sun side beside the skylight, 124 mm wide.

**Steel hold-down wires at the skylight: no hook.** The skylight gets 35 mm narrower instead (coordinator; roof thread, section 7), so the wires end low on the roof as on the other side. The steel hook proposed here before is withdrawn. All wires follow the strips, every 153 mm.

## 72 hours without sun (SYS-003)

`python electronics/power/three_days.py`. Hand sum. Loads A; heat SIMULATED for the older, longer house with average January weather, so it is only a guide. Full at the start, down to 20%, battery aged to 80%: 15.1 kWh, 5.0 a day.

| Average January day | Needs a day | New battery lasts | Aged battery lasts |
| --- | --- | --- | --- |
| Neither heating nor cooling | 5.7 kWh | 79 h | **63 h** |
| Phoenix | 6.3 | 72 h | 58 h |
| Atlanta | 7.6 | 60 h | 48 h |
| Seattle | 7.9 | 57 h | 46 h |
| Denver | 11.3 | 40 h | 32 h |
| Minneapolis | 15.6 | 29 h | **23 h** |

- **Stays on:** refrigerator, fresh air, gas fans, leak sensors, garden fan, alarms, controls, one lamp, phones, router, water by hand for 2 h a day, one simple hot meal.
- **The household switches off:** hot water, dish and server, garden lamps, dryer, garden climate unit, dosing machine, three quarters of the garden pumping. Normal life without a post needs 10.6 kWh a day before any heating.
- **Not reachable, said plainly:** an aged battery misses 72 hours in every city's January, and by 9 hours even with no heating at all. Minneapolis would need about 73 kWh of battery. The two halves cannot help each other except by the changeover knob, so real life is worse. Hot summers were not counted; there cooling alone empties it.
- **Proposal for the requirement:** 72 hours only where no heating or cooling is needed and with a new battery. Otherwise the house says in the morning how many hours are left, and people plug in or leave.

## The charge marks and the 10 °C line, on 23.6 kWh

Half A carries the room unit. Flat out with the few loads that stay: 1.30 kW. The inverters stop at 12%.

| Mark | Aged half, hours to 12%, flat out | A tenth lost to cold as well | Finding |
| --- | --- | --- | --- |
| 80%, on a post in frost | 4.9 | 4.4 | Holds: people have 2 hours to leave |
| 50%, awake on the units | 2.8 | 2.5 | Holds |
| **40%, on battery** | 2.0 | **1.8** | **Just misses the 2 hours if the unit runs flat out.** At 10 °C outside it needs far less, so the mark may stay for the nights that are allowed. **Never use it in frost** |

**10 °C line: it holds, and the bedtime mark stays at 90%.** The climate study's table for this battery asks 6.3 kWh above empty in the half with the room unit for lows of 10 to 15 °C (`nights-on-27-kwh.md`, `gate2/cold-nights`). It counts 110 W of small loads; ours are 160 W by night, so in the worst case, all of them on that half, it needs 7.1. A cold, aged half at 90% holds 7.3. **Only 0.2 kWh are left over**, and climate's 72% for cold and age is assumed. A line at 7 °C does not fit. **It holds only with the refrigerator and the garden's stirring fans on half B;** on A they take 0.3 to 0.4 more and it no longer fits. The other half needs 5.7 and holds 7.3. **The 40% alarm may still sound before morning:** in the worst case half A falls from 90 to about 36% in 12 hours, and even a full battery falls to about 37% in 14. The alarm stays, because it means get up and look, but people must know it. A fourth separate reader checked this sum. *Corrected on 2026-12-25: an earlier version asked for 95%. It used the table for a larger battery and took the reserve off twice.*

## Open

**Paused on 2026-12-25, 07:45 UTC. Whoever goes on starts here, in this order:**

1. Merge PR 99 first, then this branch (`gate3/wiring-plans`). Until then `tests/test_trace.py` fails: SAF-49, DEC-055 and DEC-056 are missing here. Everything else run passed.
2. Have a separate reader check what nobody has read again: the start button outside (sheet E1), its order on moving day, the red switch's place, the roof leads' openings.
3. CAD: a hand at the red switch, also with the truck hitched and turned; two lines of the parts list (contactors with their own contact, relays).
4. Choose: fresh-air sensor, off-delay timers, wire for 105 °C under the roof panels, a place for the shutdown units, a way to start from flat batteries.
5. Run the year again with 41 W for the relays instead of 12.
6. Copy the branch to the owner's computer.

- **Not on the sheets:** the double earth link with its watch relay (`electrical-safety.md`, section 9), exit lights, chargers of the alarm batteries, minus wires.
- **No start from a flat battery.** Every half starts on its own charge. With both flat, on the post alone, the room unit and fresh air run, but a short failure of the post stops them until somebody presses reset.
- "Battery cells too hot" reaches us only through the maker's box; a second sensor at the cells would be better.
- A broken wire in the alarm chain stops all fresh air: 21 places. "Fresh air stopped" must wake people; its sensor is not chosen.
- The program stops the fresh air in a refrigerant leak until a technician confirms the opposite (ICD-07). The relays alone let it run.
- The gas fans (4 kg, both sets) and their battery (0.5 kg), both A from the climate study, are not in the power equipment's weight. Neither is the garden fan.
- After everybody is out the sirens may be silenced by hand; no such button is drawn.
- Refrigerant trips at 3% standing for one minute, or at 10% at once. That delay sits in the sensor's own unit, not chosen.

- Whether the contacts of the control box rest open. How the climate units report a fault. Whether anything may switch at all in battery gas: a fire engineer's question.
- The bedtime mark is still read by eye. Exit lights have no product. Which bed window lights up is not drawn.
- Steps, rail and frame rod are not designed. The acid rinse and the 90% waste switch disagree (SAF-46).
- The yearly runs still count 12 W for relays. 41 W is about 0.7 kWh a day more; off-grid days shrink a little.
- The parts list needs the products above; its owner adds them.

**Review:** four separate readers (Claude, not people), 12, 7, 5 and 3 findings, worked in; the third read only the relay saving, the fourth only the bedtime charge. **Nobody has read the last corrections.** The worst of the first: the small converter that fills the capacitors led past both battery cut-offs, so one stuck relay kept half the house live after "off". The worst of the second: with a live frame at night the siren sent people out while the other sounder told them to stay. The first reader also read handbook cards 11 and 13: card 13's order agrees with these papers. **Card 11 must say that a person who had a shock is first pulled at least 3 m clear by dry clothes, before anybody touches them for heart massage.** A first-aid professional must confirm.
