# If Kurt says no to the carts

> **Closed by the owner on 2026-12-25:** lithium in wall units, always on board. Kept as a record; see [batteries on board](battery-on-board-units.md).

2026-12-25. **DRAFT on paper; nothing chosen, bought or shown to be safe.** Sums: `sim/battery-box/hookup.py`. Carts: [battery-cart.md](battery-cart.md). **The lead battery in detail: [battery-hookup-box.md](battery-hookup-box.md).**

**There is a fallback: live at a hookup and keep only a small sealed lead battery for outages.** It drops the lithium fire and 110 to 255 kg against the carts, and the garden can have its full light. **It gives up a main goal: the house no longer lives on its own power.** Weakest point: in deep cold the battery lasts less than a day.

| | **1. Carts** | **2a. Hookup, small lead: OUT,** too small for today's two inverters | **2b. Hookup, middle lead** | **3. Wait for a better battery** |
| --- | --- | --- | --- | --- |
| Battery | 32 kWh lithium | 4 AGM, 5.3 kWh, 4.2 usable | 8 AGM, 10.6 kWh, 8.4 usable | outdoor pack whose test shows one or two failed cells and little gas |
| Weight; axles for the hitch (at most 1,225 kg, at least 18.8%) | 410 kg, 427 with earthing; 5.44 m behind the pin, frame must change | about 155 kg; still to be worked out | about 300 kg; 5.67 m, as drawn | unknown |
| Money | about $14,000 to 16,000 with the earthing parts (guess) | [$1,183](https://invertersrus.com/product/victron-energy-12v-110ah-agm-deep-cycle-battery/), about $1,700 with box | $2,366, about $3,100 with box | nothing now |
| Work at a stop | 12 to 15 minutes each way | plug in | plug in | none |
| Nights away from a hookup | yes, with 5 to 10 m of room | **no** | **no** | no, until then |
| Outage: alarms, low fans, lights, pumps, controls | 72 h in strict saving | **34 h; 27 when aged; 27 with refrigerator** | **68 h; 54; 54, under the 72 h asked** | none |
| At -20 °C, with frost heaters, no refrigerator | needs jacket and warmer | **5 to 8 h** | **10 to 16 h** | none |
| **Shock** | **open: only with a new earthing design** | no new question; the old one of the frame (HZ-59) stays | the same | the same |
| **Main danger left** | lithium fire and poison gas; no distance proven | hydrogen, acid, stuck charger, frost | the same, twice the size | no house battery until then |

**Energy an outage takes:** 125 W, or 157 with the refrigerator: **3.0 kWh for 24 hours and 9.0 for 72;** 3.8 and 11.3 with it. Coldest nights add about 220 W: 9.1 and 27.2. (Renewed after electrical's load list of 04:37 UTC, which counts 16 W more; eight batteries no longer reach 72 hours even when new.) CALCULATED from ASSUMED loads; hours are for a full, new, warm battery. Garden lamps, hob, hot water and both climate units stop. Only the backup heater still heats while the battery lasts; there is no cooling. The leaving rules hold.

## Why lead, and what it brings

- **No small lithium pack we found is ready.** One 5 kWh pack still gives perhaps 130 to 360 L of burnable gas, 1.4 to 2.0 m in still air, and unknown poison. The one with the least gas is not made for outdoors. It would need the carts' rules, in smaller.
- **Hydrogen while charging:** about 9 L an hour for four, 18 for eight. The [common rule](https://www.aecups.com/en/blog/battery-room-ventilation/) asks for two openings, high and low, of 30 or 59 cm² each. The box on paper has far more, about 640 cm² each, and a string may get only about 5 A, for a stuck charger.
- **Not a store for the sun.** With 5 A a string the batteries take only about 2.7 kWh on a good day, and a refill takes 16 to 20 hours from half full, 24 from a fifth (electrical, hand sums, review still due).
- **A charger that sticks:** one at 35 A makes up to 350 L of hydrogen an hour, enough for 9 m³ of burnable air; several make more. The battery can heat itself, swell and give off poisonous hydrogen sulfide (rotten eggs). **So a second cut-off, apart from all chargers, must disconnect hookup, sun and truck on high voltage, heat or hydrogen, and sound an alarm.** At a hydrogen alarm or a smell of rotten eggs everybody goes out at once, touches no switch or plug, and nobody opens the box.
- **Frost:** an empty lead battery freezes at about -6 °C, half full at -25 ([maker](https://lifelinebatteries.com/wp-content/uploads/2015/12/manual.pdf)), a full one far lower. Charging a frozen one can burst it. The box needs insulation and a lock on all charging while it may be frozen, and loads must stop before it is empty.
- **Place:** a vented box open only to the outdoors, never at the bed or in the rooms, away from air inlets and sparks. Behind the wheels on paper, only if the grey water tank moves. A fire engineer must look at it.

## What the six roof panels still do

- **At a hookup:** they give 6 to 10 kWh a day. With only the small winter garden the house needs 11 to 13 and buys about 2,200 to 3,100 kWh a year. **With the full garden it needs 23 to 28 and buys about 5,400 to 7,700.** The battery must be kept full, or an outage finds it empty.
- **With the big battery and roof panels alone** it still needs outside power on 329 to 364 days a year, and the garden gets under a tenth of its full light. With the eight ground panels, now banned, it would be 46 to 147 days and 32 to 75% of the light. SIMULATED for five cities.

## Advice

**The big battery gives a life off the grid only together with more solar panels.** So the first question is: **must the house live away from a hookup?** If yes: carts are the only way studied so far, with more panels and a new earthing design, and not yet shown to fit or to be safe. If no: 2b, about three days when new and warm, less than one in deep cold. Leave room in the wiring for option 3.

**Checks:** one separate review, six findings, worked in: the battery was emptied daily in the first energy sum, the loss of the garden was hidden, frost was missing. The corrections still need a second review.
