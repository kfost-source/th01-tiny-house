# ICD-12: the battery on carts, and the house

2026-12-25. **RECORD ONLY. Carts are out: Kurt decided on 2026-12-25 that the batteries stay on board the house at all times.** Everything is still to be drawn, built, measured or approved, and no distance is proven. The cart itself, its weight, cold and handling: `reports/gate-2/battery-cart.md` on branch `gate2/battery-box` (commit f8b6d0c). Fire: [open-unit.md](../reports/gate-3/open-unit.md). What carts change in dangers, rules and weight: [battery-place-hazards.md](../safety/battery-place-hazards.md).

**Result:** the house can be connected to two carts, one for each battery half, and it goes on running on one half while the other moves. **Four things have no answer yet:** an earthing design that the battery's maker accepts, a damaged cable on wet ground, who notices that a cart stands too near, and a voltage peak when a plug is pulled in full sun.

**The rule above all others:** while a unit is under the house, nobody is in the house. The house may remind; it never locks a door.

## 1. What passes between cart and house

One set for each half. All CALCULATED or ASSUMED by the battery thread unless said.

| | Value | Owner | Open |
| --- | --- | --- | --- |
| Power | 48 V nominal, under 60 V; up to 125 A, 80 A usual at the most | Battery, electrical | |
| Cable | Two wires of 35 mm², 13 m for 10 m of distance. At 125 A 13 m lose 3.3% | Electrical | Type: outdoor, oil, cold, being stepped on. A long cable must not carry current while rolled up |
| Fuse | On the cart, before the cable; one unit gives up to 7.2 kA | Electrical | Must break that current at 60 V DC. Still to be chosen |
| Switch | On the cart, opens plus **and** minus. Held closed by the stop loop, so it opens when the loop loses its feed | Electrical | Still to be chosen; welded contacts must show |
| Main plug | Cannot be touched live on either side; cannot be pulled under load; A does not fit into B | Electrical | The one found carries 110 A and is not rain-proof |
| Signal wires, in the same plug, breaking first | See section 2: about 10 wires (counted, still to be designed) | Controls, electrical | |
| Heat for the unit in frost | From its own warmer; works only above half charge or with a charger | Battery | |
| Force | Cable has its own strain relief at both ends; pulling it must part the plug, not the wall | Shell, battery | |

## 2. Signals

"Lost" means wire broken, plug out, or two sensors that disagree. **Every lost signal counts as the dangerous case.**

| Signal | How | From, to | House does | Lost |
| --- | --- | --- | --- | --- |
| **Stop loop A, B** | One pair of wires, in line through red switch, plug pilot and the cart's switch | Electrical | Broken anywhere: stops solar, shore and truck charging of that half **first**, then its inverter, then the cart's switch opens | That half off |
| **Frost stop, two loops** (SAF-02) | Two plain thermostats at the coldest cells, not the unit's own | Battery to electrical | No charging under 3 °C, no software | No charging |
| **Hot stop** | Plain contact on the case or cells; value from electrical, 40 to 42 °C today | Battery to electrical | No charging | No charging |
| **Fire heat** | Heat contact at the unit, separate from the hot stop | Battery to alarms, on the alarm battery | Everybody out, by the way that is farthest from the carts; fans off; that half off | **Counts as fire if the plug pilot, the unit's data or that half is lost too: everybody out.** Lost alone: loud alarm at the bed, everybody up and out by the far side; nobody sleeps there until it is mended. Nobody goes to the cart |
| **Battery gas** | Detectors **at the house's air inlets and under the floor**, not on the cart: in the open a detector on the cart sees gas only when the wind is right | Climate, controls | All fans off, heater off, "gas, get out" | **Counts as gas:** alarm at the bed, fans and heater off, everybody out. Nobody sleeps there until it is mended |
| Charge, current, coldest and hottest cell, the unit's own alarm | Data, isolated from the house's frame | Battery to controls | Load steps; keeps the units above half in frost; "jacket on", "jacket off" | Charge counts as low. **The unit has no alarm contact (manual, read by the battery thread), only data; so no safety function hangs on it** |
| **Cart is out** | **Two switches in each bay,** different kinds, on the house's side | House to controls and alarms | Both bays empty: step 6 may start | **A broken wire or two different answers count as "still under the house"** |
| **Cart too near** | **Nothing found that measures it.** For now: a white mark on the cable at 10 m, and a line of the same length to lay from door, window and inlet | A person | Nothing by itself; the arrival list asks for the two figures | |
| Road locks | Two contacts a cart | House to cab | Not ready to leave; alarm in the cab | Not ready to leave |
| Plug home, cable stowed | Pilot contact; a contact on the cable's hook | House to cab | Not ready to leave | Not ready to leave |

- **Why "too near" is not automatic:** a full length of cable paid out can still lie in a loop beside the house. Radio distance could do it, but nobody has looked at one. **Until then no text may say that the house checks the distance.**
- **Pulling the plug sounds an alarm** (theft, dog, foot). During a planned move a person quiets it for 10 minutes for that one half. The timer cannot quiet fire, gas or "under the house".

## 3. Who switches what

| Who | Switches | Never |
| --- | --- | --- |
| **The person** | Half A or B off before its cart moves, on again after; quiets the plug alarm; states "both out, both at distance" | Goes to a cart after a fire, gas or heat alarm |
| **Wires and relays** (electrical) | Everything in the stop loop, frost and hot stops, fire heat, bay switches to the red lamp and sounder | Wait for software |
| **Controllers** (controls) | Load steps, sheds hob and lamps, messages, jacket hint | Close the cart's switch by themselves after an alarm |
| **Home server** | Shows and logs | Any of the above |

**Nothing closes again by itself** after fire heat, gas or a broken loop. A frost or hot stop may.

**Pulled in full sun.** The solar controller goes on pushing for a moment after the battery is gone, and the voltage in the house can jump. The unit's own switch can do the same without warning. SAF-02 asks that the voltage stays under the lowest rating of anything on that half, and nothing is shown to hold that yet. Electrical proposes a clamp on the house side of the plug (about 63 V against 66, on paper, no product). With one unit for each half, any switch-off by the unit is the full case, with a fixed battery too. Here it can happen at every stop. So the loop stops solar first, and a person switches off before unplugging. **Shown by a bench test before a plug is chosen.**

**Open:** the cart's switch needs a delay of about half a second, so that chargers stop first. A yanked plug can part sooner and draw an arc. Either a latch holds the plug until the switch is open, or the bench test shows that the pull does no harm. No cart is unplugged while the tie between the halves is closed: the "off" half would be live.

**Plugging in:** the inverter's empty capacitors draw a high current for a moment. The soft start sits across the cart's switch and works only with the plug home and the loop whole. The switch closes when both sides have nearly the same voltage; if that takes too long it stays open and reports a fault. Chargers start last.

## 4. While the carts move

Arriving. Everybody, pets too, stays out until step 6. Leaving is the same backward: people and pets out **first**.

| Step | Half A | Half B | House |
| --- | --- | --- | --- |
| 1. Level, chocked, truck engine off | runs | runs | "Unit under the house": red lamp, sounder; lights, alarms, one fan on low, frost heaters, garden pumps. **Charging, hob, water heater and climate units stay off until step 6** |
| 2. Half A off, unplugged, rolled out | **off, about 6 minutes** | runs | Main water valve shuts, **no water**; fan 1, server, room climate unit off |
| 3. Cart A plugged in, half A on | runs | runs | Still "under the house" because of B |
| 4. Half B off, unplugged, rolled out | runs | **off, about 6 minutes** | Garden and drinking pumps, refrigerator, garden climate unit off; the other fan runs |
| 5. Cart B plugged in, half B on | runs | runs | Both bays empty on both switches |
| 6. **Each cart 10 m or more from every door, window and air inlet; 2 m between them; no tents, dry grass, truck or fuel near.** Otherwise nobody goes in. Alarms tried | runs | runs | Normal life may start |

- **Before touching a cart, and again before it goes under the house: any alarm, smoke, hissing, smell, a hot or swollen unit? Then do not touch, unplug, lower or roll it, do not go under the house. Far away, call the fire service.**
- **Never both off by hand.** The hand switch for the second half does nothing while the first is off. This lock blocks no automatic stop and never the red switch.
- **What must not hang on either half:** all alarms, "under the house", red lamps, exit lights. They need the alarm battery. Exit lights still hang on the two halves in the load list, so that must change with fixed batteries too.
- **The diesel heater** is off and cool before a cart moves and stays locked while one is in its bay (section 7).
- **Garden:** six minutes, or an hour, without pumps harms nothing on wet mats (garden thread, ASSUMED).
- **Dosing machine:** no batch may be running. The feeding permit is taken back before step 2, and a batch in progress is waited for.
- **Cart does not start or gets stuck:** its half stays off. If it still stands under the house, nobody goes in. One half carries lights, one fan and either water valve or pumps, not both, until the plug-in link of the electrical report is moved.

## 5. When something fails, carts in place

| Fault | House does | People do |
| --- | --- | --- |
| One cable pulled or cut | That half stops as in section 3; the other carries on | Switch that half off, look at the cable, not at the wet end |
| One unit switches itself off | The same | By day, from a distance first: smell, smoke, heat? Then nobody goes near |
| Heat, smoke or gas from a cart | Fans off, heater off, all charging off; the stop loop of the burning half opens. The other half keeps the lights until the exit lights have their own battery. A fire engineer to confirm | Out by the far side, crosswise to the wind, far away. Windows shut only if it costs no time |
| Both units below half charge in frost | Hob and lamps off, message | Hookup, or leave before the night (handbook card 4) |
| A cart slid or tipped in the wind | Loop may still be whole: **the house does not notice** | Look after every storm, when no alarm sounds |
| Flood, wildfire | none | Leave. The carts stay |

## 6. Stray voltage

**Electrical's first judgement, 2026-12-25, not calculated or reviewed: as a plain cable, no.** A cart could be accepted only with all of this:

- The case bonded to its **own cart**, frame and rod, **never to the house frame.** Whether the maker accepts that is unknown.
- Battery minus no longer tied to the house frame, or an isolating converter between cart and house.
- A closed, insulating cover, plugs that cannot be touched or pulled under load, and a Class T fuse at the battery.
- **A watch on the insulation that opens both poles at both ends.**

The battery page guesses 17 kg and $1,000 to 2,000 more for this, or 25 kg and $3,000 to 6,000 on top with isolating converters. **Nothing goes onto the ground before it is drawn, reviewed and tried.** Why a plain cable fails:

1. **The case joined to the house's frame.** **The unit's manual asks for it: a grounding screw, its wire and a bonding check (pages 43, 44 and 57, read by the battery thread).** Joined, a fault in the house then stands on a metal box on the lawn: up to about 60 V on shore, 120 V from a miswired campsite post, up to 122 V after a solar earth fault (electrical-safety.md, HZ-59). Not joined: a fault inside the unit puts its own voltage, up to about 57 V, on the case, and no device sees it. No insulation watch that works with battery minus earthed was found, which is why minus has to come off the frame.
2. **A damaged cable in wet grass.** Battery minus is joined to the frame, and legs, jacks and anchors join the frame to the soil. So one cut in the plus wire puts up to 57 V between the damage and the house. **SAF-09 allows 30 V; electrical uses 15 V in the wet until that is settled.** It is half of the ground panels' voltage, but day and night, with a battery behind it, and in every weather. A weak leak trips no fuse. An earthed screen that trips when it is hit is a candidate, but joined to the frame it can bring 60 to 120 V from shore onto the grass; so is an isolating converter; neither is shown.
3. **Lightning and shore faults** get two more long wires into the house (FM-P20). The surge arrester at each inlet is still to be chosen.

## 7. The diesel heater beside the carts

The battery thread's second cart (x 1,620 to 2,120) meets the heater (x 1,950 to 2,600, exhaust at x 2,100). With both carts moved forward 0.17 m are left, instead of the 1.0 m that climate asks.

**Judgement: put the heater back behind the wheels.** It left that bay only to make room for the battery box, and with carts there is no box. That gives about 1.7 m. **It is the better place, not a proven one:** battery gas can still reach the heater's flame, air inlet or exhaust, and 3 m from battery to exhaust stays the aim ([open-unit.md](../reports/gate-3/open-unit.md)). So the lock below stays here too. Its exhaust at the rear, with the new rear glass door as a way out, must be judged again (M-54). In the version without carts, with a lead battery behind the wheels, the heater stays ahead ([lead-box-hydrogen.md](../reports/gate-3/lead-box-hydrogen.md)).

**If it must stay ahead of the wheels,** a lock and a shield can stand in for the 1.0 m **against heat and sparks only, not against fuel.** Values ASSUMED, for the heater's maker and a fire engineer:

- **Lock by wire:** any cart in its bay, or a lost bay signal, and the heater cannot start. It never runs on the road. The lock takes away the start wire, not the supply: the heater needs its 240 s to cool down. A stuck relay or a data command could still start it, so a second contact cuts its supply once it is proven cold, and a stop in the bay lets a cart in only then.
- **Before a cart comes in:** heater off for 15 minutes **and** case, exhaust pipe and shield measured under 50 °C, each by its own sensor. A lost sensor counts as hot. Time alone does not do: a supply that failed during cool-down leaves it hot, and the exhaust runs at up to about 500 °C.
- **Shield:** closed steel faces on both sides, so that the wool cannot soak up diesel and act as a wick; lower edge open, well above any tray; an air gap on both sides; fixed for the road; a stop, so that no cart can touch it. It holds back heat, not a pool of burning fuel.
- **Fuel:** tank, pump and line do not belong beside a cart. SAF-42 asks 1 m between diesel cans and batteries; use the same for tank and line. No line through a cart's bay. A tray under tank and pump that drains away from the carts; a valve at the tank, shut on the road. 5 L of diesel hold about 180 MJ (from memory), more than ten times the gas of the unit's fire test (14 MJ).
- **What stays bad:** if a cart cannot get out in frost, the heater stays locked and the house freezes. Nobody may be in it then anyway, but the water must be drained.

**With 0.17 m and the tank beside the cart: no.**

## 8. On the road

- **Battery thread's choice, on paper:** cart B stays joined through a short fixed socket in its bay and feeds garden pumps (ICD-02), refrigerator and controls. Inverters, solar and truck charging are off. Cart A is off. The long cable is stowed, and the cab alarm means that one.
- Alarm in the cab: fire heat, gas in the bay, lock open, cart missing. People ride in the truck.
- A night on the road is a stop like any other: carts out, or nobody is in the house, not even for a nap.

## 9. What proves it

All on paper or on a bench, none run. They join the test plan only if carts are chosen.

| Check | Passes if |
| --- | --- |
| Table of single faults: every wire of section 2 broken, shorted, crossed A with B | No case ends in "both out" while a unit is in a bay; no case keeps charging a unit that is off or frozen |
| Bench: plug pulled at full solar and full load, 20 times | No voltage over the lowest rating; no arc a hand could reach |
| Steps of section 4 with a clock, both halves | Alarms, red lamps, one fan and exit lights never stop |
| Wet, cut cable in soil, limited test supply | 15 V or less at any place a person can touch, or off in the time the electrician writes down |
| Thirty tries at forgetting a cart, also with one switch jammed | It is noticed thirty times |

## Checks

One separate review by a Claude helper of both pages: 12 findings, all worked in. The worst: a lost fire signal let people stay in bed, and the order of the stop loop did not hold when a plug is yanked. Section 7 had its own review: two findings, worked in. The corrections still need a second review.

