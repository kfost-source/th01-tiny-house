# Alarms and water stops that work without software

**Each line below works by a plain contact, with the home server and all controllers dead.** Climate and water only; smoke, fire and battery belong to others. Mostly a list of earlier rules put side by side, with the levels that changed on 2026-12-25. Not built, no products chosen, not reviewed.

## Alarms for people

One small box at the pillow, own battery for 24 hours at least (ASSUMED), one plain contact for each line. A cut wire or a dead sensor lights a fault lamp.

| What | Level | What it does by itself | What people do |
| --- | --- | --- | --- |
| No fresh air at the bed | Airflow contact open for **2 minutes** | Wakes, 75 dBA | Cause not known: out |
| Carbon dioxide | **2,000 ppm** (the controls still say 2,500; the rule says 2,000) | Wakes | Open the window, find the cause |
| Carbon monoxide | As the listed alarm is made | **All fans off, climate units off** | Out; back under 9 ppm |
| Refrigerant that burns | 3% warning, 10% alarm | [own-gas-sensor.md](own-gas-sensor.md) | At 10%: out |
| Cold bedroom | **15 °C for 20 minutes, or 13 °C at once** | Wakes | Climate units dead: leave within 2 hours |
| Battery at night | **40% left** | Wakes | Decide while there is time |
| Shore power lost at night | At once, on nights when battery sleep is not allowed | Wakes | Leave within the time in [nights-on-27-kwh.md](nights-on-27-kwh.md) |
| Heat | 28 °C warning, 30 °C leave | Phone link of its own | Leave |
| Water in danger of frost | 4 °C at the coldest water part | Message; no heater starts | Drain |

**Percent and kWh:** 40% is of what the battery can really hold, not of its label.

## Water: stop first, tell afterwards

**The pump gets power only through a chain of closed contacts.** Any one that opens stops it. A person resets it by hand, not a timer.

| Contact | Opens when | Catches |
| --- | --- | --- |
| Leak tapes on the floor, wired to one relay | wet | Burst or dripping pipe |
| Run timer | the drinking pump runs longer than 15 minutes (ASSUMED; longest normal use is a shower) | Leak outdoors or behind a wall, tap left on |
| Low pressure | pressure stays low for 30 s while the pump runs | Burst pipe, empty tank |
| Float in the grey tank and in the waste tank | nearly full | Overflow |
| Low level in the drinking tank | empty | Dry pump, and the water heater burning dry: **the same contact cuts the heater** |

- **Eight places for tape:** under the kitchen sink, dosing machine, shower and basin, toilet pump, water heater, drinking tank, garden floor under the trays, climate units' drain at the floor below.
- **City water at a campsite:** a pump contact does not stop it. A valve that shuts without current sits right at the inlet, in the same chain.
- **The garden's pump is not in this chain:** a wet kitchen must not dry out the roots. It has a chain of its own: garden tape, low level, no flow for 30 minutes gives an alarm.
- **After a stop** at most the tank above the leak runs out, so the pan under the drinking tank stays, with its drain to the outside.
- **Climate units' water:** a float in the drain pan stops cooling, not the fan.

Weight: inside the 5.0 kg for leak sensors and pans in `water/parts.yaml`; the inlet valve adds about 0.5 kg (ASSUMED).

## Every year

Wet each tape, lift each float, press each alarm, blow into the carbon dioxide sensor, block the bed fan for 2 minutes. An alarm not tried for a year counts as dead.
