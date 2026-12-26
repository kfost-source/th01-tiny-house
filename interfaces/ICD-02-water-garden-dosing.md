# ICD-02: water system, garden and dosing machine

Sources: `water/system.yaml`, `reports/gate-1/water-system.md` (DEC-023), `sim/water/`, `interfaces/ICD-01-dosing-machine.md`, dosing machine 3.11.0, `sim/interfaces/dosing_cases.csv`.

**Path:** drinking tank or coils, feed tank T-501, garden feed pump P-501 with filter F-501 and lamp UV-501, open drop AG-10, dosing machine, nutrient loops. Waste goes through open drops into the waste tank T-401; **the dosing machine's own drain does not any more, it ends in a can that a person empties** (DEC-057).

## 1. Drinking water to the feed tank

| Item | Value | Tag, source | Owner |
| --- | --- | --- | --- |
| Medium, temperature | Drinking water, 25 °C or less | SAF-12 | Water |
| Flow | 6.7 L/min when no tap runs; held while a tap runs | SIMULATED, `sim/water/results.json` | Water |
| Valve | XV-104, shut without power | Design, `water/system.yaml` | Water |
| Barrier | Open drop AG-4, 25 mm or more, never piped together | SOURCED rule, water report | Water |
| Tank | 25 L, overflow larger than the inlet, to outdoors through AG-14 | ASSUMED size | Water |
| Longest draw | 25 L or 5 minutes | PROVISIONAL, controls | Controls |

**If it fails:** valve stuck open, the overflow takes it, then the pan sensor. Overflow blocked, a level switch shuts XV-104. No drinking water: the garden runs on coil water only.

## 2. Feed tank to the dosing machine

| Item | Water side | Dosing side | Tag | State |
| --- | --- | --- | --- | --- |
| Flow | 5 L/min from P-501, pump still to be chosen | At least 5 L/min; at 4 L/min 10 of 85 of its own test cases fail | ASSUMED / SIMULATED there | No reserve |
| Pressure at its inlet valve | Unstated | 0.28 bar or more | SOURCED | Open, size P-501 for it |
| Connector | Unstated | 3/4 in garden hose | SOURCED | Open |
| Volume for one delivery | 25 L tank | About 22 L for a 19 L delivery; a nearly empty 43 L loop can ask for about 41 L | SIMULATED / SOURCED | **M-11** |
| Hardness | Soft coil water topped up with drinking water | Stops when alkalinity moves by more than 15% plus 0.1 meq/L | SIMULATED | **M-10** |
| Water age | Coil water used or drained within 24 h | No own rule | SAF-13 | **M-17** |
| Second barrier | AG-10 | Own open tank, 3.5 L | SOURCED | Agreed |

**If it fails:** the machine closes its inlet after 8 s without flow and calls "no water". It stops its own supply after 90 L or 30 minutes without a pause, or with a wet tray. A batch already mixed waits, then goes to the drain when a person confirms.

## 3. Dosing machine to the garden

| Item | Value | Tag, source | Owner |
| --- | --- | --- | --- |
| Flow, hose | 7.5 L/min, one outlet at a time, 13 mm | SOURCED, ICD-01 | Dosing |
| One delivery | 12 to 57 L; 19 L into a 43 L loop | SOURCED / SIMULATED | Garden sets its loop size |
| Water in the loops | 130 L in all; three loops of 43 L are our split | ASSUMED, `params/th01.yaml` | Garden |
| Use | About 20 L/day | ASSUMED, ICD-01 | Garden |
| What tells the machine to feed | Level, pH, salt and temperature from its own crop kits, made for 30 and 55 gallon drums | SOURCED | **Nobody, M-04** |
| Nutrient water temperature | 18 to 22 °C asked by the brief | Brief 4.7 | **Nobody, M-18** |
| Loop overflow | Still to be designed | none | Garden, open |

**If it fails:** the machine stops and the plants live on what is in the loops, about six days by volume. If a loop pump stops, plants on a thin film wilt in 1 to 4 hours in warm air (food thread's judgement, ASSUMED). **If the kits are missing the machine feeds by the clock,** about 121 L/day against 20 needed. The first 43 L loop overflows after 12.5 hours (SIMULATED).

## 4. Drains to the waste tank

| Item | Water side | Dosing side | State |
| --- | --- | --- | --- |
| Rinse after each delivery | 1 L/day in the sum | About 2.8 L each time | **M-12** |
| Cleaning every 30 days | Not in the sum | About 40 L in one go, hand sum from its code | **M-12** |
| Batch thrown away | Not in the sum | 16 to 23 L for a 20 L delivery, 26 to 33 L for a 29 L one | **M-05** |
| Flow | Unstated | Up to 7.5 L/min | Open, size the drain |
| Old nutrient water | 20 L/week, by hand | none | Agreed, ASSUMED |
| Below the electrical bay | none | Holds acid and nitrate salts in use | **M-22** |
| Barrier | AG-11, open drop | Free outlet needed | Agreed |
| Full tank | At 90% (was 95%) dosing drains must stop, the acid rinse never | No signal input made for this. Without feed water it drains 0.9 L and holds (SIMULATED), so cutting P-501 stops it | **M-05** |
| Chlorine | Tank cleaned with chlorine twice a year, only with the waste tank rinsed and the acid locked away | Acid aboard, never chlorine | **M-16** |

**If the waste tank is full** and the machine drains anyway, water with nutrients and acid leaves at the open drop or the lowest drain, inside the house.

## By mode

| Mode | Water | Dosing and garden |
| --- | --- | --- |
| Travel | Main valve shut, all pumps off | Machine empty (ICD-01). Pumps run in short pulses with 25 L in all (M-19, PROVISIONAL), see "A move" |
| Away | Garden feed runs from 25 L | About 23 L/day drawn with the rinses, 12 to 18 L/day caught: the 25 L last about 2.4 to 5 days, **M-25** |
| Energy saver | All on, heater once a day | Dosing and nutrient pumps off at 35% charge, **M-07** |
| Emergency | Main valve shut, all pumps stop | Loops stop too; nothing drains by itself |

## A move

From the garden thread, `garden/moving-day.md` on branch `gate3/garden-moving-day`, 2026-12-25. CALCULATED by hand from ASSUMED tanks and pumps; everything is still to be drawn and tried.

| When | Garden | Water and waste | Dosing machine |
| --- | --- | --- | --- |
| Evening before the last day | Last feeding | | Feeds, then stops |
| Morning | Tanks down to 12 L (leaf shelves), 8 (sun wall), 5 (root trays); lids on, plugs in the overflow pipes | Each loop's pump lifts about 45 L, up to 75, through a hose into the kitchen sink, **only with the sewer connected and its valve open** | Loops "out of use" only after that; empty and locked |
| On the road | Every 5 minutes shelves 20 s and sun wall 30 s, root trays 30 s only at stops. **Always pulses, never a steady run, at stops too.** The next pulse waits until the tank is back within 1 L, read in its middle and averaged over 30 s. Alarm in the cab after two bad pulses; then pulses only at stops, for 10 minutes every 2 hours. The three low shelves across the walkway are on no loop: watered by hand | Main valve shut | Off |
| Arrival | Plugs out, lamps off. 5 L of clean water by hand into each tank once there is a tap or the house tank is filled, the next morning at the latest | 130 to 160 L needed by the next day, waste tank almost empty | Off |
| Next morning | Lamps on only after all loops are fed | Eye rinse water first, then the acid | Told that the water is new; 20 L for each loop |

**Still to be settled:** two measurements of the new water pass the 110 L a day of pump P-501, so one feeding may slip a day; plant food water goes through the sink where food is washed, so hose, sink and tap need a rinse and the hose end must stay below the rim; no design keeps the garden at 25 °C on a sunny drive, **M-60**; nobody owns what holds the garden's glass front on the road, **M-61**. The rack is on paper in `reports/gate-3/garden-rack.md` (same branch, about 120 kg, its second version still to be reviewed).
