# Electrical power, concept design

**Question (brief 4.4, SYS-003, SYS-006):** what electrical system carries the house, and what still works when a part fails?
**Answer:** two equal halves that **run apart**. Each has three battery packs, a 3 kVA inverter/charger, two solar controllers and a 24 V supply. With the present 30.7 kWh battery and 5.59 kW of solar **every string, wire, charging setting and normal load combination checked passes**. Losing one inverter, one battery half, one controller or one 24 V supply leaves lights, alarms and a fresh-air fan working, and the water shut off or still controlled. **After a battery fire or the red switch, only what has its own battery works; fresh air then means opening a window.**
**Not met:** 72 hours without sun (SYS-003) always fails in ordinary Energy saver mode. It passes only with a stricter mode and the diesel backup heater. **The locker drawn under the bed is too small;** see below. **Solar arc and earth-fault protection is an open hazard.** The equipment weighs about 169 kg, **53 kg over its budget**.
CALCULATED from datasheets and ASSUMED loads. Nothing is built, bought or measured, and no electrical code was read. Decision: [DEC-024](../../decisions/DEC-024.md).

![One-line diagram](../../electronics/power/one-line.svg)

## Open hazards

| Hazard | Who is at risk | What the design does | What is still missing |
| --- | --- | --- | --- |
| **Solar arc or earth fault starts a fire.** The controllers have no arc detection and no earth-fault protection, and their solar side is not isolated from the battery | Occupants | One ground-fault device in the only link between battery minus and earth; shutdown units on the roof | **A listed arc detector and a listed ground-fault device for this voltage were not found.** The US code is understood to ask for arc detection from 80 V on a building (from memory, UNREAD); two panels in a row work at 84 V. If none is found, use the all-in-one inverter, option 1 of DEC-024 |
| Shock from ground panels on wet grass, about 116 V, enough to kill | Occupants, visitors | Two-pole switch off first, then the plug; plugs that cannot be touched live; the inlet cover opens the switch; a warning at each plug | A test that a wet, damaged lead trips the device |
| Charging frozen cells, which can cause a later battery fire | Occupants | A thermostat for each half, not part of the battery, stops solar, truck and shore charging below 3 °C without software | The maker's papers disagree: charge from 0 °C, but the pack refuses only below -5 °C |
| Bus voltage climbs when packs switch themselves off in full sun | Occupants, all 48 V equipment | A voltage relay for each half stops its controllers, the truck charger and the shore charger | A bench test: is it fast enough? |
| Fire in the power locker under the bed | Sleepers | See the locker section | Fire rating, a fire engineer's review, the place itself |

## What must be settled before this can be built

1. The solar protection above.
2. **The solar panels** show only an international 1,000 V rating on their sheet. No US listing was seen.
3. **Battery listing.** The packs are a *recognized component* to UL 1973. Their UL 9540 system listing is with another inverter, not this one.
4. **Pack resistance** is not published. While the halves run apart the worst case is 12 kA, inside the 20 kA of common Class T fuses. Joined it would be 23 kA.
5. **Codes UNREAD:** NFPA 70 Articles 551, 690 and 706, NFPA 1192, the 2025 RV low-voltage standard. A licensed electrician must review all of it.

## Loads

Full list with every assumption: `electronics/power/system.yaml`.

| Supply | Loads | Shed at battery level |
| --- | --- | --- |
| 48 V direct | Garden lamps, 760 W: 40% on half A, 60% on half B, to match each half's sun | half at 45%, off at 35% |
| 120 V, inverter B | Garden mini-split 900 W, dehumidifier 580 W | 35% |
| 24 V, half B | Dosing machine, on a supply of its own | 35%, but only after it has finished its batch |
| 24 V, half B | Garden pumps 55 W. Below 35% they run a quarter of the time | 12% |
| 120 V, inverter A | Room mini-split 1,100 W, water heater 750 W, sockets | 25% |
| 120 V, inverter B | Hob 1,800 W, kitchen sockets and hood | 25% |
| 24 V | Server and Starlink 45 W, room lights 30 W. Both inverters are switched off too | 12% |
| 24 V and 48 V, kept to the end | Controllers, fresh-air fans on low, bed-space fan 5 W, water valve, drinking-water pump, escape lights, gas and battery monitors, contactors, standby, refrigerator: **128 W, 59 on half A and 69 on half B** | never |
| 48 V, kept to the end | Frost heaters, up to 190 W on the coldest night | never |

- The maker advises not to go below 20% in normal use. From 12% down to 5% half A lasts about **16 hours**, half B with the refrigerator **14**, and only **6 with its frost heaters at full power**. At about 5% a relay opens that half's contactor, so that a flat battery is not drained further.
- **Starting again from flat:** all contactors need 48 V to close, and the solar contactors open with them, **so full sun alone could not wake the house.** Needed: a small isolated 48 V start supply, at least 1 A, fed from shore, from the truck, or from the solar wires ahead of the contactors. It works only while someone presses the guarded start button, runs through the red switch and the cold thermostat, and holds off only the 5% relay for a set time. **Concept only: supply and timer are not chosen,** about 0.5 kg.
- As a last step without software, a voltage relay drops the lamps at 49.6 V and restores them at 53.0 V (ASSUMED, to be set by a discharge test).
- **The hob pauses the garden machines** through a current-sensing relay. Together they would ask 3,380 W of an inverter rated 2,200 W when hot. If the relay fails, the inverter shuts itself off and half B's 120 V loads are lost.
- **The water heater waits for the room unit** through a second relay of the same kind: above about 700 W of room unit the heater is off.
- **One own/other switch turned to the other inverter cuts the hob** and the garden mini-split by contacts on the switch, no software. Hob and room unit together would ask 2,900 W or more. **The switch also reports its position** to the controls, so they know which half cools. One relay contact is enough for both jobs only if it opens without power.

| Together | Running W | Worst start W | Limit 2,200 / 5,500 W |
| --- | --- | --- | --- |
| Half A, room unit at full power, water heater held off | 1,400 | 2,000 | pass |
| Half A if that relay fails | 2,150 | 2,750 | 98%, but over what one gives in the hottest bay |
| Half B, no cooking | 1,580 | 4,600 | pass |
| Half B, cooking | 1,900 | 2,800 | pass |
| One inverter for both panels: room unit, dehumidifier, sockets; no hob, water heater or garden mini-split | 2,080 | 5,100 | pass, 95%. In the hottest bay (about 1,940 W) the sockets must stay nearly empty |

## Locks that other designs asked for

All are wired and work without software. Relay types are not chosen; weights ASSUMED.

| Danger or gap | Lock | kg |
| --- | --- | --- |
| Hood or shower fan pulls the diesel heater's exhaust inside (SAF-23) | One contactor feeds both fans. The heater's start wire runs through its *closed-when-off* contact, so it cannot start while a fan can run. The heater's call drops the contactor, and a timer keeps it off until the heater has cooled down. A broken coil leaves the fans off. The heater's own supply is never cut while it burns. The heater maker must confirm the start wire | 0.4 |
| Water heater gets power while empty (SAF-34) | A probe at the tank's highest point holds a relay in the heater's supply. No water, broken wire or no 24 V: no power. The heater's own cut-out stays as a second barrier | 0.3 |
| Water heater against room unit; hob against a turned own/other switch; switch position to the controls | See above | 0.4 |
| Dosing machine and other 24 V loads overload one supply | The machine gets a second 380 W supply on half B. The waste flush pump, about 157 W and not chosen, shares it and is locked out while a batch runs: 237 W or 157 W, never both | 1.9 |
| Refrigerant leak in the garden | Waits for the climate study. Its wire would open both lamp banks and start the doorway fan | open |

**The loop heater of 1,700 W** does not fit an inverter beside anything else. It is refused on battery and allowed only on a 30 A post with the water heater off. **Ultraviolet lamps, small valves, coil pumps, garden fans, damper, refrigerant sensor and the backup heater's battery charger** are not in the load list until their owners send watts and hours.

## Shore and charging limits

Set with the inverters' own hand panel and inside each controller, so they hold without the server.

| Source | Inverter A / B may take | Sum against 80% of the outlet |
| --- | --- | --- |
| 30 A post | 12 / 12 A, or 24 A for one alone | 24 of 24 A |
| 20 A outlet, post or truck | 8 / 8 A | 16 of 16 A |
| 15 A outlet, post or truck | 6 / 6 A | 12 of 12 A |

Charging is held to 30 A for each pack, the stricter of the maker's two figures. **With one pack lost,** the other two of that half would get up to 45 A, under the 50 A of the maker's other paper; switching off that half's ground panels brings it to 28 A. With one half lost it can reach 36 A, still under the 50 A of the other paper, after one ground group and one charger are switched off.

## Energy, and what a larger system would bring

Three years of hourly weather, 2023 to 2025, each half counted on its own. Each month grows the largest garden its average day can power, and outside power is taken only to stay at 20%. SIMULATED with the house model of DEC-007.

| Battery / ground panels | Added weight | Crop light delivered, % of full growing: Denver, Minneapolis, Seattle, Phoenix, Atlanta | Outside power, kWh/year, same order |
| --- | --- | --- | --- |
| **30.7 kWh / 8, chosen** | 0 | 69, 26, 28, 68, 30 | 253, 911, 524, 93, 304 |
| 25.6 kWh / 8 | -53 kg | 69, 25, 28, 67, 30 | 298, 956, 562, 121, 370 |
| 41.0 kWh / 8 | +105 kg | 71, 26, 28, 68, 31 | 199, 852, 478, 57, 212 |
| **30.7 kWh / 12, best use of extra weight** | +69 kg | 85, 48, 45, 92, 57 | 177, 846, 419, 77, 569 |
| 30.7 kWh / 16 | +138 kg | 94, 63, 57, 97, 76 | 148, 780, 356, 52, 670 |
| 30.7 kWh / 12, 2 m² more shelves | +69 kg and the shelves | 95, 48, 47, 102, 50 | 204, 836, 440, 83, 290 |

- **Solar limits the food, not the battery.** Four more ground panels bring 16 to 27 points more crop light. Two more battery packs bring 0 to 2 points and weigh more.
- More panels also let the garden grow through poorer months. In Atlanta that raises the outside power needed, from 304 to 569 kWh a year.
- The house needs outside power on 45 to 138 days a year, depending on city.
- Hot water is counted at 1.7 kWh/day (DEC-023), not the 0.9 of the shared file. That costs 2 to 3 points of crop light and 14 to 76 kWh a year of outside power. The loop shower, 2.2 kWh/day, is not counted.
- "Crop light" is not grams. The crop plan must turn it into harvest.
- The extra weight counts panels, backing, anchors, a controller and cable at 16 kg a panel (ASSUMED). A place to carry and set out more panels is not studied.
- To try another size: `python electronics/power/size.py --packs 8 --ground 12 --shelves 2`.

## 72 hours without sun (SYS-003): not met as written

Share of all 72-hour stretches in three years that a **full, new** battery survives with no sun at all, down to 20%. Each half has 12.0 kWh usable and runs apart. SIMULATED, ranges over the five cities.

| | Average January need in 72 h | Halves left alone | 120 V loads moved to the fuller half by hand | The same, battery aged to 80% | The same, eight packs, +105 kg |
| --- | --- | --- | --- | --- | --- |
| Energy saver, heat from the mini-split | 30 to 53 kWh | 0% | 0% | 0% | 40 to 88% |
| Energy saver, heat from the backup heater | 28 to 33 kWh | 0% | 0% | 0% | 43 to 90% |
| Strict, heat from the mini-split | 16 to 45 kWh | 62 to 100% | 70 to 100% | 59 to 100% | 82 to 100% |
| Strict, heat from the backup heater | 15 to 22 kWh | 95 to 100% | 96 to 100% | 87 to 100% | 100% |

**Those shares count summer days too. January alone, strict mode, heat from the backup heater:**

| | Halves left alone | Loads moved by hand | Moved, battery aged | Worst stretch, new / aged |
| --- | --- | --- | --- | --- |
| **Minneapolis** | **66%** | **71%** | **35%** | **56 / 45 h** |
| Denver | 97% | 98% | 79% | 70 / 56 h |
| Seattle | 100% | 100% | 98% | 72 / 68 h |
| Phoenix, Atlanta | 100% | 100% | 100% | 72 / 72 h |

**Last step in deep cold: only what keeps people alive.** Diesel heater, fresh-air and bed-space fans, small controllers, escape lights, radio, monitors and contactors: 105 W. Frost heat for the battery box: 81 W. Inverters, server, refrigerator, water valve and pump are off, and the alarms have their own batteries. From full to 20%, coldest three Minneapolis days (`hot.py`, CALCULATED, loads ASSUMED):

| | W | New | Aged |
| --- | --- | --- | --- |
| Tanks kept warm too | 313 | 76 h | **61 h** |
| **Tanks drained, only the battery box kept warm** | 186 | 129 h | **103 h** |

- **So it holds 72 hours, but only with the tanks drained and only if it starts early:** an aged battery must still be at 66% to last 72 hours down to 10%. Drinking water comes from cans kept inside.
- The two halves must share these loads. The heater's own battery is left out, on the safe side. **Diesel is the real limit:** 5 L runs 18 to 24 hours in the worst cold, so 72 hours need 15 to 20 L.
- **If the diesel heater does not light at -30 °C,** the room unit is off as well. Holding the rooms at 10 °C takes at least 1.4 kW through the walls, more with fresh air. The battery gives 1.5 kW for **13 h new, 10 h aged**; 1 kW for 19 / 15 h; 500 W, for the bed space only, for 34 / 27 h; tanks drained in all of them. **That is one night to get help or a campsite post, not three days.** It needs a plug-in heater with a thermostat and tip-over switch, about 1.5 kg, not chosen; whether 500 W keeps two sleepers warm is for the climate study.
- **Frost heaters** are counted at 5.0 kWh a day in the coldest three Minneapolis days, the climate study's newer figure, and scaled up by the same share, 24%, in the other cities. Minneapolis sets the low end of every row with the backup heater in strict mode.
- **Energy saver:** garden lamps off, plants kept nearly dry, short showers with 1.7 kWh/day of hot water (DEC-023), one full meal a day; 8.5 kWh/day before the climate machines.
- **Strict** adds: no hot water, one simple hot meal, an hour or two of internet, dehumidifier and cooling off; 4.7 kWh/day. **How damp or hot the house gets for those three days is not checked.** In summer heat that can be dangerous (HZ-14).
- The backup heater's fuel must last, too: 5 L runs 18 to 24 hours in the worst cold (DEC-017).
- Moving loads means turning the own/other switch once or twice a day.
- **Recommendation:** reword SYS-003 to name the strict mode and the backup heater. Two more packs do not meet it either.

## Strict saver mode in a heat wave

Without cooling the rooms reach 44 to 48 °C in a Phoenix July (climate study, SIMULATED). So the strict mode gets a hot-weather version: **one room unit on above 27 °C, fresh-air fans always on.** 27, because the first heat alarm is at 28. No battery is added. Size it on the hard case.

Hours from a **full** battery until the half that feeds the room unit is at 20%, for the worst hour of the day to start (`electronics/power/hot.py`). Cooling follows the day, up to 1.7 to 2.9 times its average in the afternoon. No sun is CALCULATED. Sun is SIMULATED on every real 72-hour summer stretch of three years within 5% of the sun given: the worst one is shown, with the share that hold 72 hours. Each pair is new battery / aged to 80%. Loads are the climate study's final hard case at 27 °C; its review is not finished.

| Stretch: sun, kWh/m² a day | Cooling, kWh a day | No sun, unit on half A | No sun, unit moved to B by hand | All solar, on A | All solar, on B | Ground panels away, on B |
| --- | --- | --- | --- | --- | --- | --- |
| Phoenix, darkest: 5.9 | **screens 6.4** | 29 / 25 | 51 / 37 | 72 / 72 | 72 / 72 | 61 (46%) / 38 (0%) |
|  | no shades 9.3 | 24 / 14 | 36 / 29 | 72 / 36 (91%) | 72 / 35 (90%) | 31 (0%) / 19 (0%) |
| Phoenix, most need for its sun: 7.7 | **screens 9.2** | 24 / 14 | 36 / 30 | 72 / 72 | 72 / 72 | 37 (0%) / 28 (0%) |
|  | no shades 12.5 | 13 / 9 | 30 / 25 | 36 (89%) / 28 (28%) | 37 (97%) / 30 (94%) | 25 (0%) / 18 (0%) |
| Phoenix, most cooling: 8.2 | **screens 10.5** | 18 / 11 | 33 / 27 | 72 / 72 | 72 / 72 | 37 (0%) / 29 (0%) |
|  | no shades 14.2 | 11 / 8 | 27 / 22 | 40 (14%) / 33 (0%) | 61 (89%) / 36 (31%) | 22 (0%) / 15 (0%) |
| Atlanta, darkest: 3.3 | **screens 3.4** | 49 / 33 | 71 / 54 | 72 / 72 | 72 / 72 | 72 / 49 (12%) |
|  | no shades 5.3 | 30 / 27 | 54 / 43 | 72 / 63 (75%) | 72 / 60 (67%) | 39 (0%) / 30 (0%) |
| Atlanta, most cooling: 7.2 | **screens 6.9** | 27 / 24 | 48 / 33 | 72 / 72 | 72 / 72 | 72 / 56 (20%) |
|  | no shades 10.3 | 17 / 10 | 32 / 27 | 72 / 72 | 72 / 72 | 30 (0%) / 25 (0%) |

- **No solar and nobody switching, aged battery: 11 hours of cooling in Phoenix and 24 in Atlanta with the screens; 8 and 10 without shades.** From half full, 4 and 5 hours with screens, 3 and 3 without. The climate study's rule stands above this: once cooling is lost, rooms can pass 32 °C within an hour.
- **With all solar and the screens, all 72 hours hold in every stretch, on either half, also with an aged battery.** Without shades Phoenix fails, whichever half carries the unit.
- **The ground panels are worth 40 hours or more:** with screens the worst Phoenix stretch falls from 72 to 29 hours, aged, when they stay packed. Without shades they add about 20 hours.
- **Cooling only the bed space:** if that needs half the cooling, the 11 hours become 28; at three quarters, 20. The real share is not known and is for the climate study.
- **These solar hours need controllers that keep working in a 53 °C bay.** Those chosen are rated to 40 °C. If they stop, the "no sun" columns apply. With solar efficiency at 0.70 instead of 0.78 the screens cases still hold 72 hours.
- **A sixth roof panel** would lift the hottest Phoenix stretch without shades to 72 hours, new and aged; the one with most need for its sun to 72 new and 35 aged.
- **The battery plan never stops the room unit silently.** At 40% in the half that cools, the screen and a sound say "cooling will stop" and ask for the switch to the other half. **With an aged battery that is only 2 to 3 hours before the stop in Phoenix.** At 30% the heat alarm sounds. The unit is switched off only at 20%, and the alarm then counts it as cooling lost.
- **Hob:** none while the room unit runs on half B; the lock above enforces it.
- **Both units at once,** when one cannot hold the rooms: one on each half, both at the no-shades figure. Without sun **8 hours** aged in Phoenix, with all solar 28 at worst. Then one unit.
- 72 is the longest time simulated. The fan is counted twice, 15 W, on the safe side. The bay fans are not in the sums. The batteries' own heat limit is not checked.
- Hand sum, aged: half A holds 9.6 kWh. About 97 W of other loads and 14.2 kWh a day of cooling, at 1.66 times its average, draw 1.15 kW at the worst, so not under 8.4 hours.

**Backup supply for the alarms.** A small battery of its own, 12.8 V and 20 Ah, about 2.6 kg, all ASSUMED:

- It runs all three alarms: heat, carbon dioxide and no fresh air. It needs 146 Wh for 72 hours of watching at 1.7 W and 4 hours of siren at 6 W. It holds 205 Wh when new and 164 when aged to 80%. Converter losses are not counted. The real alarms must be measured. 20 Ah weighs about 1.0 kg more than 12 Ah.
- Both halves charge it through separate fused converters and diodes. It feeds only the sensors, sirens and phone message, never the house.
- It stays on when the red switch is pulled, so it needs its own fuse and a label at the red switch.
- The heat alarm must sound on lost cooling, on 30% charge in the half that cools, and on its own battery running low. A phone message needs network and is extra, not the alarm itself.

## Solar strings

Coldest hour -34 °C, 5% tolerance on the panels.

| String | Controller | W | Coldest voltage, normal / worst | Limit | Short-circuit A | Limit |
| --- | --- | --- | --- | --- | --- | --- |
| Roof, 3 panels | 250 V / 60 A | 1,290 | 174 / 183 V | 250 V | 10.7 | 35 |
| Roof, 2 panels | 150 V / 35 A | 860 | 116 / 122 V | 150 V | 10.7 | 35 |
| Ground A and B, 2 x 2 panels each | 150 V / 35 A | 1,720 each | 116 / 122 V | 150 V | 21.5 | 35 |

- **Better panels later (DEC-006):** the ground controllers take panels of up to 14 A and 2,000 W per group; the small roof one up to 28 A and 2,000 W. Voltage is the tighter limit: no more than about 61 V per panel on the coldest morning for the 150 V units.
- **Ground panels stand on wet grass at about 116 V, which can kill.** Two-pole switch off first, then plug or unplug; plugs that cannot be touched live; a warning at each plug; the inlet cover opens the switch.
- The three-panel string goes to half B and the two-panel string to half A.
- Each roof panel has its own shutdown unit. The two-pole switches must be rated for solar direct current in both directions.

## Protection

| Fault | What clears it |
| --- | --- |
| Short on a battery lead | The pack's own electronics, stated at over 300 A in under 0.1 ms; behind it a 125 A Class T fuse at each pack |
| Short on a 48 V bus | The packs of that half switch off; behind them its 150 A fuse. **The other half is not connected and carries on** |
| Short close by in a small branch | Its fuse, but each pack still gives 600 to 1,350 A, so **the whole half may switch off as well**. The maker does not say how the packs come back |
| Short at the far end of a lamp cable | Its own fuse: 225 to 284 A per pack is under the pack's limit, by a little |
| Solar plus wire touching the frame | The earth-fault device ([solar safety](solar-safety.md)) cuts both solar plus wires and opens the earth link. **If only plus were cut, the panels would still hold the frame at about 116 V, at worst 122 V, against battery minus in daylight: a shock hazard.** So a relay that senses the lost earth link also opens the contactors in solar plus AND minus of both halves. A second fault before repair would be a short |
| 48 V plus wire touching the frame | The same device trips, but **the fuses may not blow** and the battery keeps the frame at up to 57 V against battery minus, under the 60 V usually taken as the shock limit (from memory). The house keeps running; the alarm sounds. Switch the halves off one at a time to find it |
| Battery-minus or solar-minus wire touching the frame | **Not detected by the device,** and it can blind it to a later plus fault. Found only by a test: once a year, and after every repair, open the earth link and measure the insulation to the frame |
| 24 V wire touching the frame | Its own fuse: the converters are isolated and each 24 V minus is earthed at the bar |
| Earth fault or shock at 120 V | Ground-fault breakers on every 120 V circuit; arc-fault breakers on sockets |
| Miswired or surging campsite post | Guard and surge arrester at the inlet |
| Lightning, solar side | Surge arresters at both roof entries. A direct strike is not covered |
| Leaking battery gas | A gas detector in the battery box, wired straight to **the box's own outdoor vent fan** and an alarm, no software between. Not the power bay's fans: they would not clear the box. Detector and a fan that cannot spark are not chosen |
| Any emergency | Red switch on the outside wall |

**The red switch** runs in two separate loops, one per half, fed from the battery side. It opens both battery contactors, the shore contactor and the breakers of the ground panels, and stops both inverters, the roof panels, the truck charger and all controllers. The shore contactor stays closed while either loop is alive. A broken wire in one loop takes out one half, not the house. **The leads from the ground panels to the house stay live in daylight,** and if a controller ignored its stop signal only the panel switches would keep the bus dead.

**Short-circuit current, kA**

| One pack's resistance | At one pack | At one half's bus | If the halves were joined |
| --- | --- | --- | --- |
| 7 milliohm | 12.2 | 11.7 | **23.3** |
| 20 milliohm | 5.1 | 6.2 | 12.3 |
| 60 milliohm | 1.8 | 2.5 | 5.0 |

**The tie** between the halves is a hand switch, normally open and locked. **Its key comes free only when one half's battery switch is locked off, and that switch cannot be turned on again while the tie is closed.** So two halves at different charge can never be joined, not even by a welded contactor. Before closing it, the dead bus must be checked for a short: never close it onto a shorted bus. Then the healthy half feeds both buses with one inverter off: 101 A, 127 A with a quarter added, on a 150 A fuse. Both inverters would draw 159 A and are not allowed. **While the tie is closed, contacts on it put the chargers and stops of both halves under the live half's red-switch loop, thermostat and voltage relay.** Without that, the dead half's solar could charge the live battery when it is frozen, or a smoke trip would leave one battery feeding both buses.

Fuse curves have not been compared, so it is not shown that the smaller fuse always blows first.

## Earthing

- One earth bar, bolted to the aluminium frame at one place with a joint that resists corrosion. All metal that could become live is joined to it. **The frame never carries working current.**
- Battery minus is joined to the earth bar once, **through the solar ground-fault device**. The controllers' solar minus is the same wire as battery minus, so a second link anywhere would blind the device.
- Data cables between 48 V machines and the controllers must be isolated, or they become a second earth link.
- Off shore, each inverter joins its own neutral to earth. On shore, that link opens and the campsite post does it. So **the neutrals of the two inverters must never be joined**, and the own/other switch must switch the neutral as well as the live wire.
- Shore earth also joins the frame to the campsite's earth, which can corrode aluminium and jacks in wet soil. An isolator is an open question.

## Wire schedule

Lengths are for floor plan B and **must be redone for the gooseneck**. Wire capacities are the usual US table quoted from memory (ASSUMED). Heat in bundles and warm places is not yet taken off. Where a maker gives a smallest and largest fuse, the script checks both. **W17 and W18:** the inverter manual asks for 6 AWG at its full 50 A; 10 AWG is used behind 30 A breakers, and the electrician must agree.

| No. | Circuit | Design A | Wire | Wire carries A | Fuse or breaker A | Length one way m | Drop % | Protection |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W01 | Each battery pack to its half (6 off) | 100.0 | 2 AWG | 130 | 125 | 0.8 | 0.2 | Class T fuse at the pack |
| W02 | Battery half to its bus (2 off) | 79.4 | 1/0 AWG | 170 | 150 | 2.5 | 0.3 | Class T fuse and contactor in the battery box |
| W03 | Tie between the two buses, normally OPEN | 79.4 | 2 AWG | 130 | 100 | 0.5 | 0.1 | Class T fuse at each end; hand switch with a key lock, see the tie |
| W04 | Bus to inverter (2 off) | 57.6 | 1/0 AWG | 170 | 125 | 0.8 | 0.1 | Class T fuse |
| W05 | Roof 3 controller to bus | 26.0 | 4 AWG | 85 | 70 | 0.8 | 0.1 | DC breaker |
| W06 | 150/35 controllers to bus (3 off) | 35.0 | 6 AWG | 65 | 45 | 0.8 | 0.2 | DC breaker |
| W07 | Roof strings to controllers (2 off) | 13.4 | 10 AWG | 35 | 20 | 6 | 0.8 | shutdown unit at each panel, two-pole switch; the panels cannot overload the wire |
| W08 | Ground leads (2 off), with plugs | 26.9 | 8 AWG | 50 | 40 | 15 | 2.4 | two-pole DC breaker at the house inlet, opened by the red switch too |
| W09 | Garden lamps, one bank per half (2 off) | 10.2 | 12 AWG | 20 | 15 | 6 | 1.5 | fuse, then low-voltage relay |
| W10 | 48 to 24 V converter (2 off) | 9.5 | 12 AWG | 20 | 15 | 0.8 | 0.2 | fuse, ahead of the low-voltage relay |
| W11 | Essential 24 V feed A and feed B | 2.9 | 12 AWG | 20 | 5 | 8 | 1.2 | fuse for each branch |
| W12 | Dosing machine, 24 V | 9.8 | 10 AWG | 30 | 15 | 3 | 1.0 | fuse |
| W13 | Refrigerator, 24 V | 5.0 | 12 AWG | 20 | 10 | 4 | 1.0 | fuse |
| W14 | Frost heaters, 48 V, one per half (2 off) | 2.1 | 14 AWG | 15 | 10 | 5 | 0.4 | fuse and thermostat |
| W15 | Truck charging lead, 12 V | 33.2 | 4 AWG | 85 | 60 | 9 | 4.9 | fuse at the truck battery and at the charger |
| W16 | Shore inlet to main breaker | 24.0 | 10 AWG | 30 | 30 | 7.5 | 1.2 | two-pole breaker, surge and miswiring guard, contactor in the red-switch loop |
| W17 | Shore to each inverter (2 off) | 24.0 | 10 AWG | 30 | 30 | 1 | 0.2 | breaker |
| W18 | Inverter to its panel (2 off) | 20.0 | 10 AWG | 30 | 30 | 1.5 | 0.2 | breaker, then own/other switch that also switches the neutral |
| W19 | Room mini-split; garden mini-split | 15.4 | 12 AWG | 20 | 20 | 5 | 0.8 | ground-fault breaker, switch at the machine |
| W20 | Hob | 15.0 | 12 AWG | 20 | 20 | 2 | 0.3 | ground-fault breaker |
| W21 | Water heater; dehumidifier | 6.2 | 14 AWG | 15 | 15 | 4 | 0.4 | ground-fault breaker |
| W22 | Sockets, rooms and kitchen | 12.0 | 12 AWG | 20 | 20 | 7 | 0.9 | ground-fault and arc-fault breaker |

## Heat in the power bay

Both inverters near full load, controllers at full sun: about 380 W of heat (CALCULATED). Keeping the bay within 10 °C of outdoors takes about 32 L/s of outdoor air. The inverters fall from 2,400 to 2,200 W at 40 °C.

## The power locker under the bed

The new layout (DEC-022, in review) offers 611 x 330 x 1,080 mm on the outside of the lower front wall, under the bed. **It is too small.** The inverter's manual asks for 100 mm free under, above and beside each unit. CALCULATED:

| | Needs, wide x high | In 611 x 1,080 mm |
| --- | --- | --- |
| One inverter alone | 517 x 818 mm | fits |
| Two inverters above each other | 517 x 1,496 mm | no |
| Two inverters side by side | 894 x 818 mm | no |
| **Everything: inverters, controllers, chargers, fuses** | **about 1,200 x 1,050 mm, 330 deep is enough** | **no** |

- **Place:** 1,466 mm of wall is free between the neck's risers. Power needs about 1,200, the two outdoor climate units 840. **Not both.** Recommended: power takes 1,200 mm and the outdoor units go to another outside wall. It is near the battery and opens only from outside. Way back: a bay inside the house, 600 mm wide, 450 deep and 1.6 m high or more, opened from outside, as in DEC-014.
- **Heat:** the hottest hour in Phoenix in three years was 48 °C. With 380 W of heat, 71 L/s of outdoor air keeps the locker 5 °C above that. An inverter then gives about 1,940 W, less than the 2,050 W of half A's worst case, so **the water heater must pause while the room mini-split runs hard**. The outdoor units' warm air must not reach the intake: at 15 °C over outdoors only 1,740 W is left. The door needs shade.
- **Dry:** the inverter is IP21, no spray protection, and this wall faces the truck's rear wheels. It needs a gasketed door and vents with baffles and a drain, shut for driving with all inverters off. A hose test must prove it.
- **Fire:** no battery, fuel or stored things inside. Metal box lined with mineral board, an air gap to the house wall and the deck, sealed cable holes, and a barrier meant to hold 30 minutes on the deck underside and the wall toward the stairs (ASSUMED, a fire engineer must set it). Warm air leaves low and sideways, never under a bed window. **A smoke and heat sensor inside opens both red-switch loops and sounds the alarm at the bed,** without software. A second switch-off inside, at the bed. If the fire engineer refuses this place, use the inside bay.
- **Not checked:** fan noise at the pillow, cable bends, room to work, vibration.

## What still works when something fails

| Failure | Lost | Still working | What people do |
| --- | --- | --- | --- |
| Inverter A or B | Its 120 V loads | All 24 and 48 V loads, the other mini-split, solar | Turn the own/other switch; no hob |
| One battery pack | A third of that half | Everything, that half sheds sooner | Switch off that half's ground panels, replace the pack |
| Battery half or its main fuse | That half | The other half | Lock that half off, take its key, check its bus, close the tie, one inverter off |
| 48 V bus A shorted | Half A, water (its valve closes, its pump stops), server | Fan 2, escape lights, monitors, refrigerator, garden machines, hob | Move the link of valve and pump to B. Never close the tie |
| 48 V bus B shorted | Half B, garden pumps, refrigerator | Fan 1, water with valve and pump, room mini-split | Plug the refrigerator into A, water the plants by hand. Never close the tie |
| One 24 V supply | That feed | The other feed: fan, lights, monitors | Move the plug-in links |
| Voltage relay stuck off / stuck on | One lamp bank / the last-step protection for it | Everything else | Repair |
| Charging thermostat stuck off | Charging of one half | The other half | No bypass; warm the box, repair |
| Charging thermostat stuck on | Cold protection of one half | The battery's own cut at -5 °C, too late | A second thermostat in line removes this |
| One red-switch loop broken | That half | The other half | Repair |
| Solar ground-fault device trips | **All solar**, both halves | The battery and all loads, about a day | Find the fault first, then reset |
| Battery flat | That half | The other half, alarms | Start button with shore or truck plugged in |
| Controllers, server or internet | Coordination | Fuses, relays, thermostats and switches need no software | Use the hand switches |
| Shore post miswired | Shore power | The house on battery | Use another post |
| Common minus bar loose | **Both halves** | Only items with their own battery | Leave; two separate bolted joints and a yearly check |
| **Battery fire, or red switch** | **All house power** | Smoke, heat and carbon monoxide alarms, two escape lights and the backup heater, on their own batteries. Water valve closed, both exits open by hand | Leave the house. Open a window for air if staying after a switch-off |

**SYS-006 is met on paper for every single electrical part except two:** the common minus bar and a battery-wide loss. In those cases powered ventilation stops. The ground-fault device can also stop all solar at once. The alarms and escape lights must therefore have their own batteries. This is a desk study, not a fault test.

## Weak points found by the failure analysis

| Point | Answer | Change |
| --- | --- | --- |
| Water needed both halves: valve on A, pump on B | **Right** | Drinking-water pump moves to half A, on the same half as the main valve but behind its own fuse, so a stuck pump cannot take valve, fan and lights with it. If A is lost, the valve closes and one plug-in link moves both to B. Compared below |
| One smoke sensor in the power bay opened both red-switch loops | **Right** for a design with one sensor | One sensor per half, see below |
| One bay fan | **Right** | Two equal fans, one on each half's 24 V, see below |
| Hot-water tank: no thermometer, heater off in the saving modes | **Right** | See below |
| Alarms must run without house power | **Confirmed** | The 20 Ah alarm battery feeds all three, see the heat wave section. The bed alarm has its own battery and sensor, separate from it, and fan 1's airflow relay sounds it with every controller dead |

**Water when one half is lost**

| | **Both on half A, one link moves them to B** | Automatic switch to the other half | Hand valve and hand pump |
| --- | --- | --- | --- |
| Losing B | Water runs on | Water runs on | Pump by hand if the electric one was on B |
| Losing A | Off until someone moves one link | Runs on | Pump by hand |
| Losing both | Off; water by hand from the tank's drain | The same | Runs by hand |
| New danger | None | One shorted pump can pull down both halves | A valve open by hand no longer shuts on a leak |
| Weight, ASSUMED | 0 | 0.3 kg | 1 kg |

**Chosen: both on A with one link.** It is the simplest, and drinking water can always be tapped by hand at the tank's drain.

**Smoke sensors in the bay.** Both choices are without software:

| | Two that must agree | **One per half** |
| --- | --- | --- |
| One false trip | Nothing goes dark | One half goes dark, the other carries on |
| One dead sensor | **No shutdown at all in a fire** | Its half goes dark at once, if its contact opens on loss of power |
| Real fire | Waits for the slower sensor in both halves | Each half stops at its own sensor. The first one also sounds the alarm, and the red switch cuts everything |

**Chosen: one per half.** Both sit in the outgoing air, side by side. The bay holds about 0.5 m³ and the fans change its air every 7 seconds, so both should see a real fire within seconds of each other (CALCULATED air change, no test). As a second way, a heat fuse link in each loop opens it at a bay temperature well above 65 °C; type not chosen. A sensor gone blind is not noticed, so both are tested twice a year.

**Bay fans, Phoenix at 48 °C** (`hot.py`, CALCULATED, bay loss and metal ASSUMED):

- Both fans, 71 L/s: 53 °C. **One of two, half the flow: 58 °C,** and each inverter still gives about 1,840 W, enough with the water heater paused.
- No fan at full load: past the inverters' 65 °C limit in about 15 minutes. In strict mode, with only about 60 W of heat, it ends near 63 °C.
- So a second fan is enough for a fan failure. For a blocked intake each half gets a thermostat at 62 °C that switches its inverter off, with a warning at 57 °C. The warning matters: an inverter that stops also stops cooling.
- Each fan has its own flow switch and a flap that shuts when it stops; without the flap the good fan would suck air back through the dead one and the 58 °C would not hold. About 0.5 kg more, ASSUMED. The solar controllers' 40 °C limit is a separate open point.

**Hot-water tank** (DEC-023 holds it at 60 °C):

- **A thermometer in the heater,** near the bottom where it is coolest, on the controls' signal list.
- **Heater supply:** the battery plan may delay the heater, but not let the tank fall below 55 °C. In Energy saver it stays on; the 1.7 kWh a day used here already holds the standing loss.
- **In strict mode the heater is off,** and the tank falls to 50 °C in about 6 hours and 42 in 12 (water study), where Legionella grows. The same if inverter A is lost and nobody turns the own/other switch.
- **Warning lamp at the shower** (controls): after a day below 50 °C it stays dark until the tank has been at 60 °C for half an hour. **Nothing stops a person from opening the hot tap while it is dark.** If the failure analysis finds that too weak, the heater's zone valve can be shut as well.
- **Coming back:** heat until the lamp is lit, then flush every hot tap.
- **Scalding:** not electrical and works without power: a mixing valve at the shower with a stop at 49 °C and mixers at the sinks (DEC-023). The heater keeps its own thermostat and its own cut-out that a person resets.

## Weight

| | Now budgeted | This design |
| --- | --- | --- |
| Two inverter/chargers, four solar controllers | 32 kg | 44.8 kg |
| Fuses, contactors, solar shutdown, panels, switches | 19 kg | 25 kg |
| Battery, bus, truck and solar cables, from the wire schedule | 14 kg | 28.2 kg |
| Everything else | 51 kg | 49 kg |
| **Sum** | **116 kg** | **147 kg** |

**Since then about 22 kg more:** the solar, earth-fault and alarm parts in [solar safety](solar-safety.md), and 3 kg of locks and a second 24 V supply. The new sum is about **169 kg**, 53 over the budget. The gooseneck house was already 57 kg short of the 10% rule (DEC-020); with this it is about **110 kg short**, before any extra solar. One inverter and a small spare would save about 12 kg, but then one failure leaves 1,000 W and neither shore charging nor a sure way to cool the house.

## Proposed shared values, for the requirements thread

| Entry | Now | Proposed | Label |
| --- | --- | --- | --- |
| `mass_budget.power_wiring` | 116 kg | 147 kg | ASSUMED, inverters and controllers SOURCED |
| `power.battery_nominal` | 30.0 kWh | 30.7 kWh (six packs of 5.12) | SOURCED |
| `power.battery_usable` | 25.6 kWh | 24.1 kWh (to 20%, the maker's advice) | CALCULATED |
| new `power.inverter_continuous` | | 2 x 2,200 W at 40 °C | SOURCED |
| new `power.essential_load` | | 117 W with the refrigerator | ASSUMED |

## What other work must know

- **Climate:** mini-splits with two indoor coils seem to come only for 208/230 V ([one maker says so](https://help.pioneerminisplit.com/en-US/difference-115v-230v-systems-1352126)). Plan two small 115 V units, one on each inverter.
- **Chassis and layout:** the packs have no water protection (IP20), so the box must be dry inside, above 3 °C when charging and below 45 °C.
- **Control system:** the tie is normally open and each half sheds by its own charge level. A strict saver mode is needed. Battery temperature comes from a sensor that is not the battery's own.
- **Hazard list:** the open hazards above need their own numbers there.

## Sources

Read in the maker's own sheet or manual unless marked: [battery sheet 1.1.2](https://eg4electronics.com/wp-content/uploads/2024/06/EG4-LifePower4-Spec-Sheet.pdf) and [connections guide 1.1.7](https://eg4electronics.com/wp-content/uploads/2024/06/EG4-LifePower4-Connections-Paralleling-Guide.pdf); [inverter/charger](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/technical-specifications-mp-ii-120v.html) and its [installation chapter](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/installation.html); [small inverter](https://www.victronenergy.com/upload/documents/Datasheet-Phoenix-Inverter-VE.Direct-250VA-1200VA-EN.pdf); [all-in-one inverter](https://ressupply.com/documents/eg4/6000XP_Data_Sheet.pdf); controllers [150/35](https://www.victronenergy.com/media/pg/Manual_SmartSolar_MPPT_150-35__150-45/en/technical-specifications.html) and [250/60](https://www.victronenergy.com/media/pg/Manual_SmartSolar_MPPT_150-60_up_to_250-70/en/technical-specifications.html); [converters](https://www.victronenergy.com/media/pg/Orion-Tr_Smart_DC-DC_Charger_-_Isolated/en/specifications.html); [solar panel](https://www.vvsg.be/system/files/2025-02/SMF430F-12X12UW.pdf). Search summary only: [Class T fuse, 20 kA at 125 V](https://www.bluesea.com/products/5113/Fuse_A3T___Class_T_125_Amp), Starlink Mini 25 to 40 W, mini-split currents.

## Checks

- `size.py` refuses a string over its controller's limits, a wire thinner than its fuse allows, a fuse outside the maker's range and shore settings that overload the outlet. `tests/test_power.py` breaks each on purpose. 18 tests pass.
- Hand sums: two panels at -34 °C, 2 x 49.8 x (1 + 0.0028 x 59) = 116 V. Inverter, 2,400 / 0.93 / 44.8 = 58 A. Usable battery, 30.72 x 0.8 x 0.98 = 24.1 kWh.
- **Reviewed by someone other than the author: 12 findings, acted on or stated.** The biggest: with the halves joined, one short could have switched off all six packs and blacked out the house.
- **The changed design was reviewed again: 8 findings, acted on or stated.** The biggest: a flat battery locked out its own charging, and each half alone does worse than one shared battery. These last corrections, and the locker study, were not reviewed again.

## What this does not cover

Fuse curves, wire heating in bundles, final lengths, radio noise, the campsite's own wiring, lightning design, the trailer's road lights and brakes, battery fire (VT-14), and every real load. No physical test.

**Next:** settle the locker's place with the layout. Find listed solar arc and earth-fault protection, or change to option 1. Then redo lengths on the gooseneck layout. Owner of both: electrical.
