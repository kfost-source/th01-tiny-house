# MG RS230 under the floor: heat, frost, damp, and what it does by itself

2026-12-25. **DRAFT on paper: the maker's manual 1.2 and data sheet read as text, the rest simulated from assumed inputs. Everything is still to be measured, no maker asked. Nothing here is called safe.** One battery a half, bare in the open frame of the pack thread, 6 mm under the fire floor.

## Answer

1. **Heat: no cooling needed outside Phoenix, if the air under the house is about 3 K warmer than the weather report.** Milder / hard case: Seattle 36 / 42 °C, Denver 40 / 46, Minneapolis 41 / 46, Atlanta 42 / 48. **Phoenix 51 / 56.** So it runs 1 to 2 K warmer than EPT and RoyPow did on the loop page, because its lid now sits 6 mm under the fire floor.
2. **When it gets too hot it stops charging at 45 °C and giving power at 55.** At 60 its control box opens the contactor.
3. **So yes, the house can lose climate units, air fans, lights and network because the battery is hot.** In Phoenix's hard case that happens on about 2 days a year for some hours, on 18 days if the air under the house is 10 K warmer. It comes in the late afternoon and may last into the evening. **The second half is no backup:** it hangs in the same air.
4. **On days with a high of 35 °C or less no run lost power, in any city and any case.** The highest was 50 °C. In these runs the rule "no stay above 35 °C" prevents the loss of power. It does not prevent the loss of charging.
5. **The loss that comes more often is quiet: the sun stops charging.** With our own switch at 42 °C, hard case: Phoenix 165 days a year, Atlanta 55, Denver 16, Minneapolis 6, Seattle none. If the switch cuts the solar controllers off, the house lives on what is stored: from half full about 4 to 5 hours with both climate units running hard. **The sun should go on feeding the house then; electrical has to solve it.**
6. **Damp is this battery's open weak point.** Its maker wants a dry, "non-condensing" place. That is not what a frame under a floor is.

## What the manual says

SOURCED, [manual 1.2](https://s3.us-east-1.amazonaws.com/medusajs.cloud-data-prod-use1-20241127093450366600000001/ebc77ce6215f8f313ff%2Foffgridcentrum-6091628818836-mg-rs230-battery-51-2v-230ah-11-8-kwh-slp-handleiding-01KZ2SFKEY2J5ACW8B4D57CE2W.pdf), sections 7, 8, 13; [data sheet](https://downloads.mgenergysystems.eu/api/v1/resources/232f487f-84dd-46da-ac12-a6ba2c848fde?inline=true).

| Cells at | What it does (setting "Default") |
| --- | --- |
| 43 °C | Warns |
| **45 °C** for 20 s | **"Over temperature" for charging,** free again below 43. The setting "Performance" moves this to 55; we stay with "Default" |
| 50 °C and still being charged | Fail-safe after 60 s |
| 53 °C | Warns for giving power |
| **55 °C** for 20 s | **"Over temperature" for giving power,** free again below 53 |
| **60 °C** for 60 s | **Fail-safe:** the contactor opens |
| 65 °C | Safety lock; how it is undone is unstated |
| 0 °C / -5 °C and still being charged | No charging / fail-safe |
| -19 / **-20** / -25 °C | Warns / no more power / fail-safe while giving power |

- **Which wire carries which message:** the control box reports over a data line, and has two relay contacts, "allow to charge" and "allow to discharge" ([its data](https://www.master-instruments.com.au/files/battery_information/mg_master_lv___technical_specifications_1.pdf)). If nobody acts on them, it opens the contactor. The manual does not say how long it waits.
- **Heater:** none built in. The water path may also warm.
- **Cooling water path: built in, not required.** "Can be used with and without liquid thermal management system." 135 ml, 1 L a minute at 0.3 to 0.5 bar, 2 bar at most, water or glycol at 20 to 30 °C, G 1/4 thread, at the front end.
- **Recommended storage: +10 to +25 °C** (data sheet: to 35). A house left alone in frost doesn't give it that.

## Its own heat at our currents

12 mOhm new, 18 worn out (table 11). CALCULATED; the rise is what it would reach after many hours, time constant about 7 h.

| Current, one half | When | Heat new / worn | Rise over the air, new / worn / worn by the maker's graph |
| --- | --- | --- | --- |
| 9 A | House at its daily mean | 1 / 1 W | 3 / 4 / 4 K |
| 18 A | With one climate unit running hard | 4 / 6 | 4 / 5 / 6 |
| 52 A | One inverter at its lasting 2,400 W | 32 / 49 | 12 / 16 / 25 |
| 69 A | The maker's recommendation with air | 57 / 86 | 18 / 26 / 41 |
| 100 A | What electrical asks for | 120 / 180 | 35 / 51 / 83 |

12 W of own use counted in each (ASSUMED). The maker's graph 7.4.1, without water, shows 20 K for a worn battery at about 46 A, as our reviewer read it; that needs 30 mOhm in our model instead of 18.

**52 A are fine for hours, not for a whole hot day.** 100 A are not lasting under a floor in summer: a worn battery at 35 °C passes 45 after 1 to 1.5 hours. The inverter can't draw that for long, so it matters only if something else may.

## Months and cities

SIMULATED hour by hour with sun and load, weather of 2023 to 2025, `sim/battery-box/mg_heat.py`. "Milder": air under the house 3 K warmer than the weather report, new battery. "Hard": 8 K, worn battery. A third case has 10 K. Charge is kept at half full, so every hour of sun charges.

| City | Highest: milder / hard / 10 K | Days a year MG stops charging, milder / hard | Our switch at 42 °C stops it, milder / hard | Days without power, hard / 10 K | Highest on days up to 35 °C, any case | Lowest |
| --- | --- | --- | --- | --- | --- | --- |
| Phoenix | 51 / 56 / 57 °C | 65 / 136 | 104 / 165 | 2 / 18 | 50 °C | 4 °C |
| Atlanta | 42 / 48 / 50 °C | 0 / 12 | 1 / 55 | 0 / 0 | 47 °C | -6 °C |
| Minneapolis | 41 / 46 / 48 °C | 0 / 1 | 0 / 6 | 0 / 0 | 46 °C | -27 °C |
| Denver | 40 / 46 / 47 °C | 0 / 0 | 0 / 16 | 0 / 0 | 46 °C | -17 °C |
| Seattle | 36 / 42 / 44 °C | 0 / 0 | 0 / 0 | 0 / 0 | 45 °C | -7 °C |

- Still air (3 W/m²K) makes the hard case up to 2 K hotter on days up to 35 °C, and in Phoenix raises the sunny hours without charging from about 1,010 to 1,270 a year. Wind changes it by about 1 K.
- **Small changes decide in Phoenix:** the hard case ends within 1 K of the 55 °C stop, so no margin may be read from it.
- **Frost:** in Minneapolis below -20 °C on about 3 days a year, elsewhere never. Sunny hours a year lost for charging without pads: Minneapolis 700, Denver 510, Atlanta 90, Seattle 30.

## What people lose, and when

**Three steps, decided by the coordinator, provisional: alarm at 42 °C, "leave today" at 45, everybody out at 53.** The first two are our own, the third stands 2 °C before the battery stops giving power.

| | MG RS230 | RoyPow MBmax14.3H, the working design again |
| --- | --- | --- |
| Alarm, our switch stops the chargers | 42 °C | 42 °C |
| "Leave today" | 45 °C, MG also stops charging itself | 45 °C, our own limit for battery life; its paper allows charging to 55 |
| Everybody out | 53 °C, MG warns too | 53 °C, by the same 55 °C limit |
| **Cuts power in heat?** | **Yes, at 55 °C;** contactor at 60 | **Expect it at about 55 °C, still to be shown.** Its [ship approval](https://approvalfinder.dnv.com/api/approval/document?id=TAE0000523) gives "Charge: 0… 55 °C, Discharge: -20… 55 °C", its [brochure](https://www.roypow.com/uploads/ROYPOW-High-Volt-Marine-Battery-System-Brochure-Ver.-May-20-2025.pdf) a "Fail Safe for Over Temperature on Single Cell". At which value it switches, and how it comes back, is in neither |

RoyPow's real switching values are a question for the maker. If one cell stops the whole battery, it can go off while the average is still below 53, so **our alarm has to use the hottest cell, not the average.** The same holds for MG. For RoyPow the table below is an assumption from 55 °C on.

| Cells | Battery | House off-grid | What must happen |
| --- | --- | --- | --- |
| 42 °C | Our own switch stops the chargers | Lives on what is stored, unless the sun may go on feeding the house | Alarm in plain words: garden, hot water and hob off |
| 45 °C | MG says: no charging | The same | **Plan to leave today** |
| 53 °C | Warns | The same | **Everybody out, into shade or a cool place, before the cooling stops** |
| 55 °C | No more power | **Climate units, air fans, lights, network go off.** Don't count on the other half | Alarms and exit lights on their own batteries have to go on |

- By Victron's [handbook](https://www.victronenergy.com/media/pg/Cerbo_GX/en/dvcc---distributed-voltage-and-current-control.html), off-grid the inverters "will shut down if the maximum discharge current is set to zero".
- **A hookup may not help either.** Users [report](https://communityarchive.victronenergy.com/questions/132527/when-bms-switch-dc-off-and-grid-is-available-why-m%EF%B9%96sort=oldest.html) that such an inverter can switch off its loads although shore power is there. No statement of the maker was found. **A bypass switch from shore power to one climate unit and one fan** would settle it.
- **The battery stays off for hours:** it is free again below 53 °C and cools slowly.
- **Can the sun go on feeding the house while charging is forbidden?** With a data line and a charge limit of zero that is what one would want; Victron's page does not say it, and users disagree. **Our hard switch as last step, and before it a softer limit from about 40 °C that lets the chargers cover only the house's load,** would avoid the loss. For electrical to decide.

## If Phoenix in summer is wanted

The battery's own water path makes the loop simple: no plates, no board, two hoses a half. By hand, with 25 °C water and an ASSUMED 10 W/K from cells to water, the hard case rests near 37 °C. Weight, hoses in the rear or front zone, and the holes through the floor as on [the loop page](battery-floor-loop.md).

## Damp

CALCULATED from air temperature and humidity of the same weather files: days a year on which the case can be colder than the dew point and get wet. Air under the house as in the weather file / 3 K warmer: Minneapolis 15 / 1, Atlanta 5 / 1, Seattle, Denver and Phoenix none. With less own heat (5 W) it was 33 in Minneapolis and 25 in Atlanta, by our reviewer. Cooling towards the night sky and wet ground would add days. Spray, rain, washing and salt come on top. The case is IP65 and has its own humidity and leak sensors, but the plugs, the relief and the wording of the manual (8.3.1) stay open. **This and the closed test report are the first questions to the maker, once contact is allowed.** Pads that hold the case above the dew point would need outside power.

## Still to be shown

- The air under a parked house, the air speed there, and everything inside the battery.
- How the control box, our switches and the inverters act together. No wiring guide of the maker could be read.
- Weather hotter than 2023 to 2025.
- Fire: see the cell and bed fire threads. No temperature here is a pass mark for that.

## Checks

`tests/test_battery_floor.py`; the model gives the maker's own heat figures at 115 and 230 A. One separate review, 8 findings, worked in: own use raised from 5 to 12 W, our 42 °C switch simulated, the maker's graph for a worn battery, a 10 K case, damp counted at the case. The corrections still need a second review. The reviewer could not open the two Victron pages; what they say rests on the author's reading.

Hours from stored power: half of 23.6 kWh, less a reserve of 12%, 9 kWh; two climate units and the house 1.8 kW, with losses 1.8 to 2.1 kW.
