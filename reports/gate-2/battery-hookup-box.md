# The lead battery of the hookup version: box, protection, hours

> **Closed by the owner on 2026-12-25:** lithium in wall units, always on board. Kept as a record; see [batteries on board](battery-on-board-units.md).

2026-12-25. **DRAFT on paper. Still to be drawn, built or tested; nothing here is shown to be safe.** Belongs to [the three choices](battery-if-no-carts.md). Sums: `sim/battery-box/hookup.py`, CALCULATED from ASSUMED values unless said. **The fire thread has judged hydrogen and floor by hand sums** (`reports/gate-3/lead-box-hydrogen.md`, branch `gate3/battery-carts`): worth keeping as the fallback, but only with weak charging.

**Weakest point: deep cold without power.** In -20 °C eight **new, full** batteries last **10 to 16 hours** as the house is designed now, 8 to 13 when aged. Only with frost heaters and backup heater off, so the house goes cold and the water must be out first, do low fans, lights and controls last 30 to 48 hours, 24 to 38 when aged (by electrical's newer load list, 16 W more than before). **SYS-003 (72 hours) is unmet.** It buys time to leave, not to stay.

| | Four batteries: **out,** too few for today's two inverters | **Eight (advised)** |
| --- | --- | --- |
| Strings of 48 V | one: a single bad battery takes everything | two, one for each half of the house |
| Weight with box; house, limit 5,670 kg | 155 kg; 5,251 | 300 kg; 5,396. With ducts and crash straps (guess) 310; 5,407. Stone guard not in it |
| Hitch, axles 5.67 m behind the pin | 1,159 kg, 22.1% | **1,135 kg, 21.0%** |

**New hitch rule (provisional): at most 1,225 kg on the scale and at least 18.8%, no longer 21%.** **The axles stay at 5.67 m, as drawn;** at 5.55 m the full house would have only 18.4%. This holds with a packing rule: at most half the belongings at the front wall and at most half at the rear wall. (Sway thread, CALCULATED from the parts list, review still due.)

## The box

- **Place: only if the grey water tank moves.** In layout's newest plan (`gate2/interior-short`, af72790) that tank fills the place behind the wheels, and a block of 0.8 x 0.9 m fits only ahead of them. Checked on the plan, CALCULATED, still to be drawn:
  - **Best left: three rows of three places behind the wheels, x 3,857 to 4,467, about 0.61 x 1.08 m between the rails,** narrow side of the batteries along the house, eight places used. The grey water tank (675 x 903 mm) goes ahead of the wheels. Plumbing (hand sum): yes, at about x 1,300 to 2,315, not further forward, where the pipe would lie in the frost; forgotten full it puts about 16 kg more on the hitch. **Tank and diesel heater fit side by side there on paper:** tank y 870 to 1,773, heater y 373 to 673 as drawn, 0.2 m between them, the fuel tank moved ahead of the heater. The heater's heat on a plastic tank needs a shield. Layout must confirm.
  - **Only without the diesel heater:** the fire thread's advice (`reports/gate-3/lead-box-hydrogen.md` section 6, a85d7d2, hand reasoning). The heater would end 1.3 m from the box, its exhaust 1.8 m; it asks 3 m, and a lock does not replace that. So nothing heats while people pack or in an empty house without power. Climate is judging. The tank then has the bay to itself.
  - **The ducts' ends are still to be solved.** The sun side one ends about 1.1 m from the rear glass door, the other under the kitchen window, which opens; both on one side would be shut by one snow bank. The path worth a sketch: low inlets on both sides and one closed duct up the outside wall to above the roof edge. First sums, still to be finished: [battery-vent-duct.md](battery-vent-duct.md). It needs a watched fan; blocked means no charging.
  - Out: ahead of the wheels (beside the heater, under front door and bath window; hitch 1,276 to 1,295 kg against 1,225). One row across (1.41 m long, 1.40 between the rails). Beside the tank as it stands (two or three batteries). The sun side strip (60 mm out of balance to the heavier side).
  - Straps for a crash, and stone and spray guards that leave the slots open, are still to be designed.
- **Not a closed box.** A tray with foam on the sides and below, and a steel cover sloping to **two long slots at the top edge, 0.8 m x 40 mm each, on opposite sides,** with as much open mesh low down. **Each slot needs its own rising duct to the outside edge of the house;** ending under the floor it would fill the bays between the beams. Air washes only over the tops, foam that does not burn sits tight around the rest. Never airtight; [a maker says so too](https://lifelinebatteries.com/wp-content/uploads/2015/12/manual.pdf). The floor above: no hole, steel, an air gap, a board that does not burn. The plastic cases could burn for over two hours, so this buys time to leave.
- **Hydrogen** burns from 4% in air. Normal charging of all eight: about 18 L an hour, 0.1% in the box. Both chargers stuck at 20 A: 1.8% by our sum, 2.5% by the fire thread's, 3.9% with one side shut by snow. **So no more than about 5 A may go into a string from all sources together, held by hardware:** 0.8 to 1.0%, 1.6% at most with one side shut. That needs about 200 cm² free on each side, low and also high, behind the mesh. **It cannot be set at the chargers,** because the house itself takes about 4.3 A from each half: it is measured at the string, and a separate relay opens the sources. Whether chargers can follow such a limit is unknown. **Price:** a refill takes 16 to 24 hours, and only about 2.7 kWh of sun is stored on a good day (electrical, hand sums, review still due). The makers' lowest charging current must be read first. **Snow or mud on both sides: no charging at all.**
- **No spark near it:** fuses, switches and relays stand outside the box. From each duct's mouth: 1.5 m to sparks and hot parts, 3 m to air inlets and the diesel heater, as far from both doors as the house allows.
- **Frost:** at -20 °C warmers need about 85 W to hold 5 °C if hardly any cold air passes the batteries, **about 290 W if the full air flow of our hydrogen sum washes all around them.** Without power they are at -7 or -17 °C after 12 hours. Still to be settled: it needs one design for both, then a cold test.

## A stuck charger

**A second cut-off, apart from all chargers and from the home server.** It opens the hookup, sun and truck leads of its string with its own contactors; it does not ask a charger to stop. **The battery stays connected to the house,** so lights and alarms go on and the voltage cannot jump. It trips on any one of:

1. voltage just above the normal charge in cold;
2. a hot battery, or a lost temperature signal, felt in the middle of each string;
3. too much current into one string: a battery with a bad cell can heat itself at normal voltage;
4. hydrogen under the highest point of the cover, 0.4% (ASSUMED). This opens both strings and sends a message. **1% is the gas alarm: fans off, everybody out.** A dead sensor stops charging, sounds a loud alarm, and the fans stay on (provisional, only while the box has no opening into the house).

Two contacts in line, each checked by itself every month. The two strings are never joined.

It stays off until reset by hand and sounds an alarm that needs no house power. **Today's red-switch loop cannot do this:** it also cuts the battery, and keeps the hookup closed while the other half is alive. Electrical must design a new loop.

**Gas alarm or a smell of rotten eggs: everybody out at once. Touch no switch, plug or battery; leave the hookup plugged in.** The sensor itself stops the house fans (still to be designed). Nobody goes back or opens the box until a trained person has measured the air. That gas is poisonous, and the nose soon stops noticing it.

## Seeing a flat or worn battery in time

- **A meter counts current in and out** of each string, with voltage and temperature. Voltage alone tells little under load.
- **The middle of each string is watched:** if its two halves drift apart, one battery is failing.
- **Once a month** the house runs an hour from the battery by itself. Under 80% of the new value: replace.
- **Frost makes everything earlier.** An empty battery freezes at about -6 °C, a quarter full at -13, half full at -25, three quarters at -47 (manual above; another maker names lower ones):

| Left | Mild | Frost |
| --- | --- | --- |
| 60% | message | **loud: plug in now, or everybody leaves now;** pumps and refrigerator off |
| 50% | refrigerator off | **all stops but the alarm battery: no fans, no heater. Nobody may be inside** |
| 20% | all stops but the alarm battery; nobody may be inside. Charge before the first frost | |

- **Below -25 °C outdoors** each step comes at 25 points more.
- **A battery that may have frozen is never charged by itself.** Thaw it 24 hours, look for cracks, then reset by hand.

## What lasts how long at -20 °C, new and full

| | Runs on | Hours |
| --- | --- | --- |
| Smoke, carbon monoxide and carbon dioxide alarms | own batteries | still to be chosen; must outlast the fans |
| Heat alarm with phone link | alarm battery | about 178 h, half in cold |
| Escape lights | main battery in the load list; **must move to the alarm battery** | then about 29 h, 9 with sirens sounding, half of that in cold; 90 minutes are asked |
| Fans, low | main battery | 10 to 16; 30 to 48 without any heating |
| Bed door | meant to shut without power, **still to be checked** | must open by hand from both sides and keep the air gap of SAF-14 |

**So without power in the cold nobody sleeps in the house, and everybody leaves at once,** because without the diesel heater nothing warms it. Drain the water (about 38 minutes) only if time allows. The climate thread's sleeping rules hold as well.

## Fire rules it would still need

- **SAF-01** was written for lithium. Spread from cell to cell and hydrogen fluoride fall away. No gas indoors, the floor that holds 30 minutes, and vents away from every way out stay. The plastic cases burn if something else burns.
- **SAF-02** stays: no charge when frozen, cut-off without software, with lead's own numbers.
- **SAF-10, SAF-14, SYS-006** stay: a way out from every room, air inlets 3 m from the slots, no single fault that takes alarms, light or air.
- **New:** acid (gloves, eye rinse, a tray that holds a leak) and short circuit (covers on all terminals).

**Checks:** one separate review, seven findings, worked in: the hydrogen counted one string of two, the red-switch loop would have cut the lights, the hours were best cases, the place is too short. The fire thread's own judgement had a separate review too. The corrections, and the change from 20 to 5 A, still need a second review.
