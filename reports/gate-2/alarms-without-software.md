# Alarms and water stops that work without software

**Each line below works by a plain contact, with the home server and all controllers dead.** Climate and water only; smoke, fire and battery belong to others. Still to be built, no products chosen.

**Checked by a second thread, 2026-12-25. Biggest mistake: every alarm hung on one box with one battery and one sounder at the pillow.** One dead box silenced all nine, its fault lamp woke nobody, and people in the rooms or behind a shut door heard nothing. SYS-006 allows no single fault to do that. Corrected below, with eight smaller ones. A separate reader then checked the corrected page; their findings are worked in.

## Two alarm boxes, not one

| | Box 1 | Box 2 |
| --- | --- | --- |
| Where | At the pillow | In the rooms, by the front door |
| Power | Battery half A, own battery for 24 hours (ASSUMED) | Battery half B, own battery for 24 hours |
| Lamp | Green while everything on it is healthy | The same |

- **Either box sounds both sounders,** 75 dBA at the pillow with the bed door shut. A cut line between them is a fault.
- **Fault, dead sensor or low battery: a short chirp every minute in both places,** not only a lamp. A box that is completely dead makes the other one chirp.
- **Both lamps green, or nobody sleeps.** Look at them every evening.
- **Two sensors each,** one on each box: carbon dioxide, carbon monoxide, bedroom temperature. The others have one, and a dead one counts as an alarm for sleeping.
- Carbon monoxide and smoke alarms are listed products with batteries of their own; the boxes only repeat them.

## Alarms for people

**If two alarms sound, take the harder one: out.** Do not look for the cause first.

| What | Level | What it does by itself | What people do |
| --- | --- | --- | --- |
| No fresh air | Airflow contact open for **2 minutes**, at the bed fan **or** at both fresh-air fans | Wakes | Cause still unknown: out |
| Carbon dioxide | **2,000 ppm** (the controls still say 2,500; the rule says 2,000) | Wakes | No other alarm: open the window and the bed door. **With any other alarm: out** |
| Carbon monoxide | As the listed alarm is made | **All fans off, climate units off** | Out, at once. **Nobody goes back on a reading of their own.** The fire service or a technician clears the house: the fans are off, and a battery fire may be the source |
| Refrigerant that burns, warning | 3% | **Wakes.** Both compressors off, gas fans at the units stay on, hob and dosing machine dead | **Out as well.** A slow leak of the whole charge never passes 10%. No switch, no flame. Nobody sleeps there until a technician has repaired it; without the units there is no heat either |
| Refrigerant, alarm | 10% | **Wakes.** Compressors, hob, water heater, dosing machine, garden lamps and pumps off. **Gas fans at the units and fresh air on. Garden fan, doorway fan, ceiling fans and bed fan off, hood flap shut** | Out by the front door, not under a unit; touch no switch |
| Cold bedroom | **15 °C for 20 minutes, or 13 °C at once** | Wakes | Climate units dead: leave within 2 hours |
| Battery at night | **40% left** | Wakes | Decide while there is time |
| Shore power lost at night | At once, on nights when battery sleep is not allowed | Wakes | **Leave within 2 hours** |
| Heat | 28 °C | **Siren in the house** and phone link of its own | Children, old, ill and pregnant people and pets leave at once; **everybody if the cooling is not back in 30 minutes** |
| Heat | 30 °C | A second, louder siren | Everybody out |
| Water in danger of frost | 4 °C at the coldest water part | Message; no heater starts | Drain |

**Percent and kWh:** 40% is of what the battery can really hold, not of its label.

**Nobody is home:** heat, frost, water and a dead box also go out over the phone link. If that link is down for an hour, the phone says so (its watchdog sits outside the house).

## Water: stop first, tell afterwards

**The pump, the main valve XV-101 at the tank's outlet and the quick valve XV-102 behind the pressure tank get power only through one chain of closed contacts.** Any one that opens stops all three. A person resets it by hand, not a timer. **This page used to stop only the pump, and the tank could run out through any leak below its water level.** XV-101 needs 25 seconds to shut, XV-102 is quick.

| Contact | Opens when | Catches |
| --- | --- | --- |
| Leak tapes on the floor, each on a relay that is held closed | wet, **or the tape is cut or unplugged** | Burst or dripping pipe |
| Run timer | the drinking pump runs longer than 15 minutes (ASSUMED; longest normal use is a shower) | Leak outdoors or behind a wall, tap left on |
| Low pressure | pressure stays low for 30 s while the pump runs | Burst pipe, empty tank |
| Float in the grey tank and in the waste tank | nearly full | Overflow |
| Low level in the drinking tank | empty | Dry pump. The tank can still be filled: the inlet valve below is not on this contact |

- **The tape must be a watched one.** A plain tape only closes when wet, so a cut tape looks dry for ever. A resistor at its far end shows that it is whole.
- **The water heater has two guards of its own, both reset by hand: no water at its top (LS-103), and its element too hot or dry (LS-104).** The level in the tank is not enough: after a frost drain the heater can be empty beside a full tank, and burn dry.
- **Places for tape:** under the kitchen sink, dosing machine, shower and basin, toilet pump, water heater, drinking tank, garden floor under the trays, **and in the drip tray under each climate unit,** not on the worktop, where every splash would set it off.
- **City water at a campsite:** a pump contact does not stop it. The inlet has a valve of its own, XV-107, that shuts without current. It hangs on the tapes and the tank floats, not on "tank low". The pipe before it stays under pressure: outdoors only.
- **The garden's pump is not in this chain:** a wet kitchen must not dry out the roots. It has a chain of its own: garden tape, low level, no flow for 30 minutes gives an alarm.
- **After a stop** only what comes in those 25 seconds and the water in the pipes runs out. The pan under the drinking tank stays, with its drain to the outside, for a cracked tank.
- **4 L by hand without power** come from a carried 15 L canister that stays full while somebody lives aboard (plumbing, 2026-12-25). No tap at the tank: it would be one more opening below the water, above the battery. SYS-006 still says "from the tank"; its wording has to follow.
- **Climate units' water:** a float in the drain pan stops cooling, not the fan.

SYS-009 asks for a stop within 60 seconds of a leak of 0.5 L a minute. The timer does not do that; only a tape under the leak does. **Behind walls it is unmet.**

Weight: inside the 5.0 kg for leak sensors and pans in `water/parts.yaml`; the inlet valve adds about 0.5 kg, the second box about 1 kg (both ASSUMED).

## Every year

Wet each tape and unplug it once, lift each float, press each alarm, blow into both carbon dioxide sensors, block the bed fan and then the fresh-air fans for 2 minutes. **Take the power and the battery from one box: the other must chirp.** An alarm still to be tried for a year counts as dead.
