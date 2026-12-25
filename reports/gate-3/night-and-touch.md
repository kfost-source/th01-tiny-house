# Sleeping on battery or on a post, and what to do about a live house

2026-12-25. Concept on paper, CALCULATED from ASSUMED values unless marked. No part is bought, nothing is built or tested. **Until the night switch is built and tested, the climate study's stricter rule holds: nobody sleeps on battery under a forecast low of 10 °C.** Rules and sums: `python electronics/power/night.py`, checked by a test.

## 1. The night lock

**Second version, not reviewed. Nobody sleeps relying on it until it is drawn, reviewed, built and tested.** The first version's bed lamp showed only that loads were off; a reviewer found ten gaps. This one fits any battery.

One switch by hand, no software. Its contacts lie in the coil lines of contactors that close only with current. **A broken wire, a dead supply or a switch left half way means off, never on.** Dehumidifier, hob and cooker socket need contactors of their own. About 1.2 kg in all (ASSUMED).

| Position | May run | Held off by the lock | Outlet, A allowed | Post, A | Sleep |
| --- | --- | --- | --- | --- | --- |
| awake, 30 A post | lamps, dehumidifier, water heater, hob, cooker socket, garden unit, room unit, post to B | heater 1, heater 2 | 30 A, 24 | 23.2 | no |
| awake, small outlet | lamps, dehumidifier, water heater, hob, cooker socket, garden unit, room unit | heater 1, heater 2, post to B | 15 A, 12 | 12.0 | no |
| awake, electric heaters | hob, heater 1, heater 2 | lamps, dehumidifier, water heater, cooker socket, garden unit, room unit, post to B | 30 A, 24 | 22.9 | no |
| sleep, no post | garden unit, room unit | lamps, dehumidifier, water heater, hob, cooker socket, heater 1, heater 2, post to B | none | 0.0 | **if green** |
| sleep, 30 A post | garden unit, room unit, post to B | lamps, dehumidifier, water heater, hob, cooker socket, heater 1, heater 2 | 30 A, 24 | 23.2 | **if green** |

**Green in "sleep, no post" needs all of:** lamps open; dehumidifier open; water heater open; hob open; cooker socket open; heater 1 open; heater 2 open; post to B open; charge A above the night's mark; charge B above the night's mark; a climate unit draws current; siren 1 armed; siren 2 armed; panel A on its own inverter; panel B on its own inverter.
One real fault and one contact stuck closed: 15 pairs show a wrong green without the evening test, 0 after it.

**Green in "sleep, 30 A post" needs all of:** lamps open; dehumidifier open; water heater open; hob open; cooker socket open; heater 1 open; heater 2 open; charge A above the night's mark; charge B above the night's mark; a climate unit draws current; siren 1 armed; siren 2 armed; panel A on its own inverter; panel B on its own inverter; post at inverter A; post at inverter B.
One real fault and one contact stuck closed: 16 pairs show a wrong green without the evening test, 0 after it.

Stuck contactor in "sleep, 30 A post": heater 2 brings the post to 34.0 A

- **The green lamp means more than "loads off".** It also needs enough charge in each half, a climate unit that really draws current, both sirens armed, each panel on its own inverter, and on a post power at each inverter's own feed. Any one missing: dark. **Dark: nobody goes to sleep in the cold.**
- **The evening test** opens every one of these contacts once and must see the lamp go dark each time. It finds a contact that sticks. The "0 after it" above assumes the test is done; a contact that sticks later is not seen until the next evening. For that there is the cold alarm with its own sensors.
- **The night switch arms the cold alarm** in both sleeping positions, so it no longer hangs on the heaters' switches.
- **The electric heaters are not a sleeping position.** There half B is off the post, and a welded contact could hide a real loss.
- **A stuck heater contactor** brings the post to 34 A, 113% of 30. A main breaker may hold that for a long time while plug and inlet get hot. So the 24 A relay on the inlet, after a short delay for motor starts, does three things: opens inverter B's feed, stops B's charging a second way, sounds the siren.
- **On a small outlet nobody sleeps in frost:** one source of heat and no second.
- **The charge mark** for the night comes from the climate study and depends on the cold and on the battery's age.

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
3. Test the post before plugging in.
4. After solar and post are on again, measure direct **and** alternating voltage between the frame and a metal stake about 1 m away, before anybody on the ground touches the house. High: everything off, call an electrician. Low: no proof, only no alarm.

## 5. Somebody hangs on a live part

For the emergency card. The medical steps need a source of their own before printing.

1. **Do not grab the person.**
2. **Outside, with the post plugged in: breaker at the post first, and touch no wall.** The red switch sits on a wall that may itself be live. **Inside, or not plugged in: red switch first.**
3. Do not wait. Push the person away with something dry that is not metal, standing on something dry. Solar leads can hold up to 122 V for up to 30 seconds after the switch, battery terminals always stay live.
4. Emergency call over the phone network; the red switch also cuts the dish. Then look for breathing, else press the chest.

The red switch also opens the direct post panel when half A is dead: its contact there does not depend on either half (read in the plan, not tested).

## What was checked

A separate reviewer found the mistakes in the first versions of sections 4 and 5 (shock through six anchors and a wet body: 181 mA; through steel legs alone: 170). The first version of section 1 was reviewed and replaced; **the new section 1 and sections 2 and 3 are not reviewed.**
