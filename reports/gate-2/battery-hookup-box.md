# The lead battery of the hookup version: box, protection, hours

2026-12-25. **DRAFT on paper. Not drawn, built or tested; nothing here is shown to be safe.** Belongs to [the three choices](battery-if-no-carts.md). Sums: `sim/battery-box/hookup.py`, CALCULATED from ASSUMED values unless said. **The fire thread has not judged the hydrogen and the floor yet.**

**Weakest point: deep cold without power.** In -20 °C eight **new, full** batteries last **10 to 16 hours** as the house is designed now, 8 to 13 when aged. Only with frost heaters and backup heater off, so the house goes cold and the water must be out first, do low fans, lights and controls last 35 to 57 hours, 28 to 45 when aged. **SYS-003 (72 hours) is not met.** It buys time to leave, not to stay.

| | Four batteries | **Eight (advised)** |
| --- | --- | --- |
| Strings of 48 V | one: a single bad battery takes everything | two, one for each half of the house |
| Weight with box; house, limit 5,670 kg | 155 kg; 5,251 | 300 kg; 5,396 |
| Hitch behind the wheels, 21% allowed | 22.1% | **21.04%, just over** |

## The box

- **Place:** under the floor behind the wheels, on the middle line, x 3,857 to 4,467, where the weight lists have today's battery. **It does not fit yet:** in a block eight need about 0.8 x 0.9 m and the place is 0.61 m long. One row across, about 0.45 x 1.6 m, might fit; the frame rails decide. The diesel heater must stay ahead of the wheels. Straps for a crash, and stone and spray guards that leave the slots open, are not designed.
- **Not a closed box.** A tray with foam on the sides and below, and a steel cover sloping to **two long slots at the top edge, 0.8 m x 40 mm each, on opposite sides,** with as much open mesh low down. Never airtight; [a maker says so too](https://lifelinebatteries.com/wp-content/uploads/2015/12/manual.pdf). The floor above is tight and shielded.
- **Hydrogen** burns from 4% in air. Normal charging of all eight: about 18 L an hour, 0.1% in the box. Stuck chargers: one string at 20 A 0.9%, **both 1.8%,** both at 35 A 3.1%. **So all sources together may give a string 20 A at most, held by hardware.** The sum assumes free air change; with snow or mud on the slots, or no wind, it does not hold.
- **No spark near it:** fuses, switches and relays stand outside the box; slots away from air inlets, heater exhaust and doors.
- **Frost:** at -20 °C warmers need about 85 W to hold 5 °C if hardly any cold air passes the batteries, **about 290 W in the full air flow of the hydrogen sum.** Without power they are at -7 or -17 °C after 12 hours. Not settled: it needs one design for both, then a cold test.

## A stuck charger

**A second cut-off, apart from all chargers and from the home server.** It opens the hookup, sun and truck leads of its string with its own contactors; it does not ask a charger to stop. **The battery stays connected to the house,** so lights and alarms go on and the voltage cannot jump. It trips on any one of:

1. voltage just above the normal charge in cold;
2. a hot battery, felt in the middle of each string;
3. hydrogen under the highest point of the cover, at 0.4% (ASSUMED). This opens both strings. A dead sensor also stops charging.

It stays off until reset by hand and sounds an alarm that needs no house power. **Today's red-switch loop cannot do this:** it also cuts the battery, and keeps the hookup closed while the other half is alive. Electrical must design a new loop.

**Hydrogen alarm or a smell of rotten eggs: everybody out at once. Touch no switch, plug or battery; leave the hookup plugged in.** The sensor itself stops the house fans (not designed yet). Nobody goes back or opens the box until a trained person has measured the air. That gas is poisonous, and the nose soon stops noticing it.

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
| Smoke, carbon monoxide and carbon dioxide alarms | own batteries | not chosen yet; must outlast the fans |
| Heat alarm with phone link | alarm battery | about 178 h, half in cold |
| Escape lights | main battery in the load list; **must move to the alarm battery** | then about 29 h, 9 with sirens sounding, half of that in cold; 90 minutes are asked |
| Fans, low | main battery | 10 to 16; 35 to 57 without any heating |
| Backup heater | main battery, 30 W; electrical asks for its own | 10 to 16 |
| Bed door | meant to shut without power (DEC-046), **not checked** | must open by hand from both sides and keep the air gap of SAF-14 |

**So in frost without power nobody sleeps in the house, and everybody leaves the same day. If the heater stops too: out within 2 hours.** Drain the water (about 38 minutes) only if time allows. The climate thread's sleeping rules hold as well.

## Fire rules it would still need

- **SAF-01** was written for lithium. Spread from cell to cell and hydrogen fluoride fall away. No gas indoors, the floor that holds 30 minutes, and vents away from every way out stay. The plastic cases burn if something else burns.
- **SAF-02** stays: no charge when frozen, cut-off without software, with lead's own numbers.
- **SAF-10, SAF-14, SYS-006** stay: a way out from every room, air inlets 3 m from the slots, no single fault that takes alarms, light or air.
- **New:** acid (gloves, eye rinse, a tray that holds a leak) and short circuit (covers on all terminals).

**Checks:** one separate review, seven findings, worked in: the hydrogen counted one string of two, the red-switch loop would have cut the lights, the hours were best cases, the place is too short. The corrections were not reviewed again.
