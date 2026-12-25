# Sleeping on battery or on a post, and what to do about a live house

2026-12-25. Concept on paper, CALCULATED from ASSUMED values unless marked. No part is bought, nothing is built or tested. **Until the night switch is built and tested, the climate study's stricter rule holds: nobody sleeps on battery under a forecast low of 10 °C.** Rules and sums: `python electronics/power/night.py`, checked by a test.

## 1. The night switch

One switch by hand at the bed with four positions, no software. Its contacts lie in the coil lines of contactors that close only with current. **A broken wire or a dead supply means off.** The dehumidifier needs a contactor of its own; today it shares one with the garden unit. About 0.8 kg in all (ASSUMED).

| Night switch | May run | Kept off | Post, A of 24 |
| --- | --- | --- | --- |
| awake | lamps, dehumidifier, water heater, garden unit, room unit, post to inverter B | heater 1, heater 2 | 23.2 |
| sleep, no post | garden unit, room unit | lamps, dehumidifier, water heater, heater 1, heater 2, post to inverter B | 0.0 |
| sleep on post, climate units | garden unit, room unit, post to inverter B | lamps, dehumidifier, water heater, heater 1, heater 2 | 23.2 |
| sleep on post, heaters | heater 1, heater 2 | lamps, dehumidifier, water heater, garden unit, room unit, post to inverter B | 23.0 |

- **Awake** keeps all older locks (hob, cooker socket, heater 1). They are not repeated here.
- **Sleeping without a post** no longer lets lamps and dehumidifier empty half B down to 35%, nor the water heater half A.
- **Heaters or climate units, never both.** With the heaters on, inverter B is off the post, because three loads do not fit. Half B then feeds only small things, about 100 to 200 W: 7 to 13% of its charge in ten hours. **With the garden unit on it would lose a third to a half,** so that unit is off here.
- **The bed lamp** lights only when every contactor that must be open is open, each proven by its own mirror contact. **Lamp dark: do not go to sleep on it.** The lamp must also be tested by a button, because a burnt lamp is only dark, never wrongly lit.

| One contactor stuck closed | In position | Extra W | Post, A | Bed lamp |
| --- | --- | --- | --- | --- |
| lamps | sleep, no post | 760 | 0.0 | dark |
| dehumidifier | sleep, no post | 580 | 0.0 | dark |
| water heater | sleep, no post | 750 | 0.0 | dark |
| heater 1 | sleep, no post | 1000 | 0.0 | dark |
| lamps | sleep on post, climate units | 760 | 23.2 | dark |
| dehumidifier | sleep on post, climate units | 580 | 23.2 | dark |
| water heater | sleep on post, climate units | 750 | 23.2 | dark |
| heater 1 | sleep on post, climate units | 1000 | 23.2 | dark |
| heater 2 | sleep on post, climate units | 1250 | 34.0 **too much** | dark |
| lamps | sleep on post, heaters | 760 | 23.0 | dark |
| dehumidifier | sleep on post, heaters | 580 | 23.0 | dark |
| water heater | sleep on post, heaters | 750 | 23.0 | dark |
| garden unit | sleep on post, heaters | 900 | 23.0 | dark |
| room unit | sleep on post, heaters | 1100 | 23.0 | dark |
| post to inverter B | sleep on post, heaters | 0 | 34.0 **too much** | dark |

**The two cases over 24 A** are a stuck contactor of heater 2 or of inverter B's post feed. The lamp shows it before people sleep. If it happens later, the main breaker trips, the post is gone and the siren for lost shore power wakes people. The 24 A relay on the inlet does not help when the stuck contactor is the one it opens.

**Not solved:** the switch is one part; if its own contact fails closed the lamp shows it only if the lamp's line uses the mirror contacts, never the switch. What the rooms' temperature does in each position is the climate study's work.

## 2. How little an inverter can take from a post

**The maker gives [9.5 to 50 A](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/configuration.html) for a 3,000 VA unit with battery support on (SOURCED).** So:

- both inverters held to 13 A or 5 A together: **not possible;** here each is set to 11 A;
- **an older table of ours is wrong:** 8 A each on a 20 A outlet and 6 A each on a 15 A outlet cannot be set. **On those outlets only one inverter may be on the post:** 16 A or 12 A for one, the other's contactor open. By day the two can take turns. This halves nothing in the total power, but it needs a switch position and new sums for charging;
- without battery support a lower limit may be possible (owners' reports), but how the unit then behaves is not in the pages read.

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

A separate reviewer found the mistakes in the first versions of sections 4 and 5 (shock through six anchors and a wet body: 181 mA; through steel legs alone: 170). **Sections 1 to 3 have not been reviewed yet.**
