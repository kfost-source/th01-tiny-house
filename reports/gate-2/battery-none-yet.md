# Way 3: living at a hookup with no house battery yet

2026-12-25. **DRAFT on paper; nothing built, tested or shown to be safe.** Belongs to [the decision page](battery-decision.md). Sums: `sim/battery-box/hookup.py`, CALCULATED from ASSUMED loads.

**Answer: not possible with the power system as designed today.** Every fan, pump, valve, lamp and controller hangs on the battery side. The two inverter/chargers and the solar controllers are built around a battery. **No maker's rule was found that settles it.** In the maker's user forum the inverter is called ["not designed to run without a battery"](https://communityarchive.victronenergy.com/questions/102003/can-a-multiplus-ii-be-started-without-battery-conn.html); a [reply passed on there](https://community.victronenergy.com/t/running-multiplus-2-with-no-batteries/47818.md) says it may pass the post's power through, while others warn of voltage peaks when fans and pumps hang on the battery side. For the solar controllers users say the [same, with a risk of damage](https://community.victronenergy.com/t/can-mppt-function-without-a-battery/19948). The manuals are still to be read; electrical is looking. **It would take a different power system, and even that needs a small battery for people's safety.** So way 3 is really a smaller way 2, not a way of its own.

## What stops the moment the post fails

| | What happens | How long that is all right |
| --- | --- | --- |
| **Fresh air** | All fans stop | Carbon dioxide at the bed passes 2,500 ppm after about **1.4 hours.** Somebody must be woken and open windows |
| Kitchen, hot water, sockets, toilet flush | All stop | **Whoever depends on a medical device needs a battery for it** |
| Gas and smoke protection | Battery alarms still sound. Sensors and automatic stops on house power are dead; the smoke relay needs 120 V, so **smoke would not stop a fan that runs on a small battery** | Must be solved before such a fan is fitted |
| Light, server, internet | Dark; no messages, except from the separate heat alarm if it has phone coverage | Escape lights need their own battery at once, 90 minutes |
| Ways out | We found no electric lock in the designs; both ways out must open by hand. The bed door is meant to shut without power, **still to be checked** | always |
| Water | The main valve shuts by itself: no taps | Drinking water by hand from the tank |
| **Frost** | Frost heaters and both heat pumps stop. Valves that drain the **drinking pipes** by themselves near 3 °C exist only on paper; tanks, waste and garden pipes have no protection. Only the backup heater is left, on its own battery (16 to 30 hours) | **Nobody sleeps there when frost is forecast, even if the heater runs.** Drain the water, leave the same day; within 2 hours if the heater is out too |
| Heat | No cooling | Hours; the heat alarm calls. Pets are in danger first |
| Garden | Pumps and lamps stop, the water runs back into the tanks | Leaves on wet mats about 24 hours, vines 6 to 12, **sweet potatoes and vines without a mat 6; half of that at 35 °C** |
| Nutrient machine | Shuts its valves and stops within a second (simulated) | **After every power cut it waits for a person,** also after a short blink. A batch cut off midway is drained, 16 to 33 L |
| Refrigerator | Warms slowly | about 4 hours closed (from memory) |

**At a campsite the post also blinks.** With no battery every blink stops everything.

## The small battery it needs anyway

Alarms, escape lights, one fan, controllers and gas monitors as now listed (29 W) and the backup heater's fan take about **68 W on average, 1.6 kWh a day.** The heater also has a battery of its own on paper (0.64 kWh); that is left out of the count here. The alarm battery in the control design (20 Ah, about 0.2 kWh) carries only alarms and escape lights, about 29 hours, 9 with sirens sounding, half of that at -20 °C.

- **One 12 V lead battery** of the kind in way 2, about 45 kg with its box (ASSUMED), carries all of it for **about 15 hours** new and warm, 12 when aged, about 8 in deep cold. Without the backup heater about 28. Frost heaters, refrigerator and pumps are not in it.
- SYS-006 asks for 24 hours without anyone's help: **clearly unmet.** Neither is SYS-003 (72 hours).
- It brings the same hydrogen, frost and cut-off questions as way 2, in smaller: at most 13 L an hour with a charger stuck at 5 A.
- **One battery is one fault:** if it is dead, the fan stops with the post. Alarms and escape lights must stay on the separate alarm battery.

## Can the solar panels work without a battery?

**Not as designed.** They would lie idle, and the house would buy all its power: with the full garden about 23 to 28 kWh a day, 8,400 to 10,200 kWh a year, against 5,400 to 7,700 in way 2 (old loads, being summed again). Panels that feed straight into the post's power are another system, and the campsite and the utility would have to allow it.

## What a different power system would look like

The post feeds the 120 V sockets directly. Two power supplies, one for each half, feed the 24 V side (about 250 W running, more when pumps start), and two more feed lamps and frost heaters. **A 30 A post gives 2,880 W for long use, and no battery helps with peaks.** Hob, room heat pump and the 24 V side take about 3,050. Even with the hob off, room heat pump, 24 V side, garden lamps and garden heat pump take about 2,900; with water heater, dryer, frost heaters and sockets about 4,800. So an automatic order of who waits is needed at all times, with frost heaters and fresh air never waiting. Otherwise the post's breaker trips, and that is a power cut. Motor starts still to be checked. Not designed or priced.

## What must be built in now, for ways 2 and 3 alike

Otherwise a later battery means opening floor and walls:

1. **The place behind the wheels:** free of the grey water tank ([why](battery-hookup-box.md)), fixing points for 310 kg, a gas-tight floor above without holes, room for fire shield and ducts. The heater never goes there.
2. **An empty, sealed cable way** from there to the power bay, wide enough for two thick cables for each half and the sensor wires.
3. **Free wall in the power bay** for inverters, fuses and the new cut-off, with its cooling air: about 1,200 x 1,050 mm in all.
4. **Panel cables led to that bay** and ended dead, with the roof switches in place.
5. **Weight:** keep 310 kg free under the limit. A future battery may be of another kind and need another place, so this is no promise that it will fit.
6. **The empty place overloads the hitch if things are packed at the front.** Without the battery it carries about 1,184 kg, 23.2%, with belongings as planned; the limit is 1,225. Belongings at the front bring it to **1,320 to 1,358 kg: the house must not be towed like that.** It needs ballast behind or a packing rule from the sway thread, and weighing before a trip.

## What this means for the choice

**We advise treating it as two ways, not three: big batteries on carts, or a hookup with a lead battery.** Way 3 is not ruled out by physics; it is still to be designed, and the maker's own rule is still unread. It saves about $2,100 of batteries and 265 kg. It costs a second power design, more bought power and an empty solar roof, and it still needs a lead battery. **If way 2 fails its tests, this page is the way back.**

**Checks:** one separate review, six findings, worked in: the small battery's loads were too low, the post is overloaded even without the hob, the frost drain exists only on paper. The corrections still need a second review. Electrical still has to judge this page.
