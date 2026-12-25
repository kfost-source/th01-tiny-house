# Sleeping on battery or on a post, and what to do about a live house

2026-12-25. Concept on paper, CALCULATED from ASSUMED values unless marked. No part is bought, nothing is built or tested. **Until the night switch is built and tested, the climate study's stricter rule holds: nobody sleeps on battery under a forecast low of 10 °C.** Rules and sums: `python electronics/power/night.py`, checked by a test.

## 1. The night lock

**Fourth version. Three were reviewed; this one works the last findings in and is not reviewed. Nobody sleeps relying on it until it is drawn, reviewed, built and tested.** It fits any battery. The electric wall heaters are gone from the house, so their position is gone too.

One switch by hand, no software. Its contacts lie in the coil lines of contactors that close only with current. **A broken wire, a dead supply or a switch left half way means off, never on.** Dehumidifier, hob and cooker socket need contactors of their own. Room sockets stay live. About 1.2 kg in all (ASSUMED).

| Position | May run | Held off by the lock | Outlet, A allowed | Post, A | Sleep |
| --- | --- | --- | --- | --- | --- |
| awake, 30 A post | lamps, dehumidifier, water heater, hob, cooker socket, garden unit, room unit, post to B | nothing | 30 A, 24 | 23.2 | no |
| awake, small outlet | lamps, dehumidifier, water heater, hob, cooker socket, garden unit, room unit | post to B | 15 A, 12 | 12.0 | no |
| sleep, no post | garden unit, room unit | lamps, dehumidifier, water heater, hob, cooker socket, post to B | none | 0.0 | **if green** |
| sleep, 30 A post | garden unit, room unit, post to B | lamps, dehumidifier, water heater, hob, cooker socket | 30 A, 24 | 23.2 | **if green** |

**Green in "sleep, no post" needs all of:** lamps open; dehumidifier open; water heater open; hob open; cooker socket open; post to B open; charge A above the bedtime mark; charge B above the bedtime mark; garden unit has power and no fault; room unit has power and no fault; inverter A gives 120 V; inverter B gives 120 V; siren 1 armed; siren 2 armed; panel A on its own inverter; panel B on its own inverter.
Without a test, 16 pairs of one real fault and one stuck contact show a wrong green.

**Green in "sleep, 30 A post" needs all of:** lamps open; dehumidifier open; water heater open; hob open; cooker socket open; charge A above the bedtime mark; charge B above the bedtime mark; garden unit has power and no fault; room unit has power and no fault; inverter A gives 120 V; inverter B gives 120 V; siren 1 armed; siren 2 armed; panel A on its own inverter; panel B on its own inverter; post at inverter A; post at inverter B.
Without a test, 17 pairs of one real fault and one stuck contact show a wrong green.

- **Green is checked all night, not only at bedtime.** If it is lost in a sleeping position, **the siren sounds**; nobody looks at a lamp while asleep. After bedtime a lower wake mark for the charge takes over, because the charge falls every night. Both marks come from the climate study.
- **The charge mark counts kWh in each half, not percent.** Climate study, provisional, being recomputed by a checker. **The figures already contain a reserve of 20%, about 2.1 kWh.** For the half with the rooms' unit:

  | Forecast low | +7 °C | +5 °C | +2 °C |
  | --- | --- | --- | --- |
  | Needed at bedtime | 8.0 kWh | 9.1 | 10.8 |

  - **An aged, cold half holds about 10.3 kWh in all** (14.3 x 0.8 x 0.9). So with aged batteries the forecast low may be +7 °C; +5 °C only when almost full; +2 °C not at all. If our relays stop at 20% of the label instead, 0.8 kWh are to be added.
  - **The meter sits in each half's battery line and counts against the measured capacity,** taken from a full discharge once a year and in the cold.
  - **A dial for tonight's forecast low** chooses the mark. **It springs back to the coldest step every morning,** or yesterday's mild setting gives a false green. An outdoor thermostat sounds the siren if it gets colder than the dial says; a broken wire to it sounds too. No meter is chosen.
  - **If one half dies: change over by hand, then leave. If the rooms' unit itself dies: leave.** The changeover ([sketch](wall-batteries.md)) buys time to leave, not a night's sleep.
- **Both climate units and both inverters are proven, each by itself:** the unit has power and reports no fault. **Not "it draws current":** a unit pauses in a warm room and while it defrosts, and the siren would sound on ordinary nights until people switch it off. Whether it really heats, the cold alarm's own room sensors tell. At bedtime the test also makes each unit run once.
- **The evening test has one button for each group:** loads, post, charge, sirens. **The button must really move each contactor and relay, not just break the lamp's row;** otherwise the lamp goes dark whatever is stuck. Each contact has a small lamp of its own, so a stuck one shows its name. It finds only what sticks at that moment. The cold alarm with its own sensors is the second net.
- **A stuck contactor on a small outlet:** if B's feed sticks closed, 23 A flow through a 15 A or 20 A outlet. Our 24 A relay does not see that; only the outlet's own breaker does. So B's feed gets a second contactor in a row, **each with its own proof, or one stuck stays hidden.**
- **Nothing yet stops "30 A post" being chosen on a small adapter.** Proposal: the adapters carry a coding pin, and without the 30 A code B's feed stays open.
- **On a 30 A post** the 24 A relay on the inlet, after a short delay for motor starts, opens B's feed, stops B's charging a second way and sounds the siren.
- **On a small outlet nobody sleeps in frost.** Below what the two climate units hold, nobody sleeps in the house at all: no electric heater is left as a second source.

## 2. How little an inverter can take from a post

**The maker gives [9.5 to 50 A](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/configuration.html) for a 3,000 VA unit with battery support on (SOURCED).** So:

- both inverters held to 13 A or 5 A together: **not possible;** here each is set to 11 A;
- **an older table of ours is wrong:** 8 A each on a 20 A outlet and 6 A each on a 15 A outlet cannot be set. **On those outlets only one inverter may be on the post:** 16 A or 12 A for one, the other's contactor open. By day the two can take turns. The table is corrected now. 
- without battery support a lower limit may be possible (owners' reports), but how the unit then behaves is not in the pages read.

**What the house can do on such an outlet** (hand sums, inverter A on the post, B on its battery):

| | 20 A outlet, 1,920 W | 15 A outlet, 1,440 W |
| --- | --- | --- |
| Cooking | Yes, from battery B: 1.3 kWh a day, 8% of its charge. B then takes its turn on the post | the same |
| Hot water, 750 W | Yes, beside the room unit only just (1,850 W). Better one after the other | Yes, not beside the room unit |
| One climate unit | The room unit, 1,100 W | The room unit, with 340 W left for the rest and for charging |
| **Sleeping in frost** | **No.** One source of heat, about 1 kW or one climate unit, and no second one if it fails. Heater 2 leaves too little for an inverter | **No** |

Over a day even 12 A bring up to 34 kWh, more than the house uses. So it is the moment that is short, not the day.

**Holding the batteries at exactly 90%: no.** The chargers work by voltage, and these batteries hardly change voltage between 30 and 90%. Keep them full on the battery maker's own float voltage, not on the inverter's factory value of 55.2 V, which is for lead. The alarm at 80% comes from the charge meter.

**Running without any house battery:** the four manual pages read do not forbid it in words. They assume a battery everywhere (disconnect, fuse, 100 to 400 Ah for each unit, connection to a system "with its own battery"). **Not shown to work, so not a choice to plan with:** any gap at the post would stop everything, and solar controllers need a battery to hold the voltage.

## 3. The 30 mA sensor on the solar leads: a must

It is the only part that helps somebody who already touches a bared solar wire (122 to 244 mA, [shock study](electrical-safety.md)). With steel legs or anchors in the ground the 0.3 A device does not trip.

- **Candidate:** Bender RCMB131-01, one round each pair of solar leads. Reads up to ±100 mA of direct and alternating current, runs on 12 to 24 V, has two switching outputs and tests itself ([maker's sheet](https://www.bender-group.com/fileadmin/content/Products/d/e/RCMB131-01_D00358_D_XXEN.pdf), by a search summary). **To read before buying:** how fast it switches, whether the output falls to "off" when it fails, what it does far above 100 mA, whether our wires fit through it at 20 to 40 A.
- **When it fails:** its output holds a relay that permits the solar contactors of that pair. No healthy signal, no solar on that pair.
- **When it cannot be bought:** that pair stays unconnected. No jumper in its place.
- **It also sees the panels' own leakage in rain.** If that trips it often, people will bridge it. So a trial in wet weather comes before anybody relies on it.

## 4. Straps on and off, and the post

A low voltage reading with everything switched off **proves nothing**: the sources are gone.

1. Breaker at the post off, then unplug. Roof solar off. Wait one minute. Not in a thunderstorm.
2. Buried lines are marked before any anchor goes in ([where to park](../../handbook/guides/2-where-to-park.md)). Hook up the straps. The chains may conduct; **they are never counted as the house's earth:** 120 V on the frame drives about 7 A into six anchors, too little for a 30 A breaker.
3. Test the post. **Then the cord goes into the house first, into the post last;** out again in the reverse order.
4. Switching on again: only as in section 6, from inside, measured against a stake.

## 5. Somebody hangs on a live part

For the emergency card. The medical steps need a source of their own before printing.

1. **Do not grab the person.**
2. **Outside, with the post plugged in: breaker at the post first, and touch no wall.** The red switch sits on a wall that may itself be live. **Inside, or not plugged in: red switch first.**
3. Do not wait. Push the person away with something dry that is not metal, standing on something dry. Solar leads can hold up to 122 V for up to 30 seconds after the switch, battery terminals always stay live.
4. Emergency call over the phone network; the red switch also cuts the dish. Then look for breathing, else press the chest.

The red switch also opens the direct post panel when half A is dead: its contact there does not depend on either half (read in the plan, not tested).

## 6. Switching on, and working at the anchor straps

Answers for the build plan, corrected after a review (2026-12-25). Judgement, not measured, no code read.

**Switching on after the frame may have been live**
- The frame is measured against a metal stake at least 2 m from wheels, legs and anchors. **The reading shows inside and outside,** because whoever closes the post breaker stands outside. A test button proves meter and stake wire; a broken stake wire reads zero.
- The plug brings the post's earth wire to the frame at once, before any breaker is closed. So nobody touches the house from the grass once the plug is in, until the reading is low.
- **Insulated steps, handrail and door handle at both doors: yes.** A foot on the grass and a hand on metal at 120 V means about 183 mA. The steps stand on the ground on their own feet and do not hang on the frame; glass-fibre, not wood that gets wet. **Dirt and rain can make them conduct, so they are a help, never the proof.** The inside main switch sits **at least 1.25 m from the threshold** (from memory; 0.7 m can be reached from the grass) or has an insulated handle.

**Main switch inside, start inside.** Two poles, one in each half's loop, in a row with the red switch. Off opens the same contactors as the red one. **The start button sits beside it, and the one outside goes away:** with straps on nobody may touch the house from the grass. One button, two poles; nothing starts by itself when either switch is turned back. The red switch stays outside for emergencies only and is reset there, plug out and everything off. A lamp fed by the contactors' own proof contacts says "really off"; the switch position alone proves nothing. **Switched off in a sleeping position the siren sounds,** so the night lock goes to "awake" first. The alarms stay alive on their own batteries. **None of this opens the post's earth wire; only the plug does.**

**The house must be left although the frame is live (fire, gas, storm)**

1. Press the main switch off on the way. It ends every source of the house itself; solar can take 30 seconds. **Do not wait for it in fire or gas.** If gas or refrigerant is the reason, touch no switch, just go.
2. Shoes on, lamp in hand or on the head, other hand empty. Choose the door away from fire and with even ground. Light the landing place.
3. Go down to the lowest step. **Standing on the house's own step is no danger; the danger is one foot on the ground while anything still touches the house.**
4. **First person: let go of rail and door, jump off feet together,** land feet together, touch nothing behind. Then small shuffling steps, at least 10 m away, clear of anchors, chains, legs and cord.
5. **Second person only after the first is away. Never hand each other down, never reach back:** one on the grass and one on the step would close the circuit through both.
6. Somebody who cannot jump: sit on the lowest step only if it is insulated and stands on the ground; otherwise drop a dry foam mattress or rubber mat out and step on it with both feet before letting go. In fire a shock is the smaller risk: go.
7. Nobody goes back. Emergency call: "house may be live". The post's plug is pulled only by somebody who touches nothing but dry plastic, or the site operator cuts the supply.

In a storm the same way, but only if staying is worse; the storm rules of the anchor work decide that. The jump and the distance are carried over from general advice on fallen power lines, not from a source for houses.

**A strap alarm must not open the shore contactor by itself.** It sounds the siren. Opening the shore line would not remove a live earth, and on a cold night it would take the heating away. An alarm for **voltage on the frame** may open both shore lines and stop solar by itself, together with the siren.

**Somebody holds the steel test line or is under the house:** post breaker off, then plug out, and that person keeps the plug. Roof solar off, red switch, truck plug out, one minute. Panels in daylight and battery terminals stay live; the line stays away from them.

**Straps on, everything off**
- **One person may go in only if** the post is unplugged, solar has been off for a minute, no smoke, battery gas or refrigerant alarm sounded, and the carbon monoxide meter carried along reads under 9 ppm. That meter does not show battery gas or refrigerant. The second person stays outside.
- **Frame to stake above 12 V direct or 5 V alternating: stay inside, call the electrician.** 5 V already drives 10 mA through a wet body, about where a hand can fail to let go. **Below the limit is no proof, only no alarm.** The post's supply must be cut by the site operator, or the plug pulled by somebody who touches only dry plastic.
- **Fire or gas: jump clear,** feet together, never touching house and ground at once, then small steps away.
- **The first switching on with straps on only with an electrician present; and every new post is tested first.**

## What was checked

A separate reviewer found mistakes in every version so far (shock through six anchors and a wet body: 181 mA; through steel legs alone: 170). **Not reviewed: section 1 as it stands now, sections 2 and 3, and in section 6 the steps for leaving a live house and the inside switch.**
