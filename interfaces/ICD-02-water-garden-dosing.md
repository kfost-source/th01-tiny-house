# ICD-02: water system, garden and dosing machine

**Brought up to main c2ab1f71 on 2026-12-28** (DEC-057, DEC-066 to 068, DEC-076, DEC-077). `water/system.yaml` still draws the older scheme with zones, coil water and a drain from the machine: Plumbing renews it.

Sources: `reports/gate-3/plumbing-open-points.md`, `garden-draft12.md`, `dosing-rejects.md`, `water/system.yaml`, `reports/gate-1/water-system.md` (DEC-023), `sim/water/`, `interfaces/ICD-01-dosing-machine.md`, dosing machine 3.11.0, `sim/interfaces/dosing_cases.csv`.

**IN FORCE since 2026-12-29 (SAF-46), wins over every line below: loop water and dosing water are forbidden in every drain of the house.** They leave only by the garden's own way through the sun wall at x 1,586, z 392 ([page](../reports/gate-3/garden-water-out.md)), once that is built and tried. Until then no loop is filled and no acid comes aboard. The lines that still name the rear tank or the kitchen sink for this water describe the older way.

**Path:** drinking tank, open drop, feed tank T-501 (25 L, rear sun-side corner over the water pumps), garden feed pump P-501 with filter F-501 and lamp UV-501, open drop AG-10, dosing machine, nutrient loops. Kitchen, toilet and the garden climate unit drain through open drops into the rear dirty tank (63 L); **the dosing machine's own drain ends in a can that a person empties** (DEC-057). **Water caught by the climate units is thrown away** until a laboratory has tested it (SAF-13), then it may go to the garden only.

## 1. Drinking water to the feed tank

| Item | Value | Tag, source | Owner |
| --- | --- | --- | --- |
| Medium, temperature | Drinking water, 25 °C or less | SAF-12 | Water |
| Flow | 6.7 L/min when no tap runs; held while a tap runs | SIMULATED, `sim/water/results.json` | Water |
| Valve | XV-104, shut without power | Design, `water/system.yaml` | Water |
| Barrier | Open drop AG-4, 25 mm or more, never piped together | SOURCED rule, water report | Water |
| Tank | 25 L, top-up stops there, overflow at 26 L, rim at 27.6; larger overflow than inlet, to outdoors. **Stand and filter overlap other parts in the joined 3D model (3 clashes) and wait for a redesign; the overflow's floor holes wait for trailer and shell** | CALCULATED, garden-draft12.md | Garden, plumbing |
| On the road | Empty | Design | Garden |
| Longest draw | 25 L or 5 minutes | PROVISIONAL, controls | Controls |

**If it fails:** valve stuck open, the overflow takes it, then the pan sensor. Overflow blocked, a level switch shuts XV-104. No drinking water: feeding ends, and the garden lives on what its loops hold.

## 2. Feed tank to the dosing machine

| Item | Water side | Dosing side | Tag | State |
| --- | --- | --- | --- | --- |
| Flow | 5 L/min from P-501, pump still to be chosen | At least 5 L/min; at 4 L/min 10 of 85 of its own test cases fail | ASSUMED / SIMULATED there | No reserve |
| Pressure at its inlet valve | Unstated | 0.28 bar or more | SOURCED | Open, size P-501 for it |
| Connector | Unstated | 3/4 in garden hose | SOURCED | Open |
| Volume for one delivery | 25 L tank, of which 0.7 stay below the pump. **A delivery begins only at 24 L or more** (23 before) | 22.5 L for a delivery of 20, the most the level unit allows | CALCULATED / SIMULATED | M-11: the program takes over the 24 |
| Hardness | Drinking water only for now, so it changes with a new filling | Stops when alkalinity moves by more than 15% plus 0.1 meq/L | SIMULATED | **M-10** |
| Water age | Drinking water. The 24 h rule for caught water returns with that water | No own rule | SAF-13 | M-17 rests |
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

## 4. Drains: outdoors, past the dirty tanks

**Changed 2026-12-29:** water from loops and dosing machine is forbidden in every drain of the house. It leaves by a way of its own through the sun wall ([page](../reports/gate-3/garden-water-out.md)), still to be built and tried; until then no loop is filled and no acid is aboard.

| Item | Water side | Dosing side | State |
| --- | --- | --- | --- |
| Rinse and rejects | By hand pump from the can through the port, at pH 7 or more (DEC-057). The rear tank's sum still counts the 4.2 L a day, the careful side | About 2.8 L after each delivery | M-12 agreed |
| Cleaning every 30 days | Way outdoors free, or four free cans indoors | About 40 L in one go, by the tub of 60 L | M-12 agreed |
| Batch thrown away | Can of 16 L, emptied twice or more | 16 to 23 L for a 20 L delivery, 26 to 33 L for a 29 L one | M-05 |
| Flow | Loops 6 L/min, 12 after a trial | Into the can up to 7.5 L/min | Agreed on paper |
| Old nutrient water | About 17 L a week, by the loops' own pumps, outdoors | none | Agreed, ASSUMED |
| Barrier | Free fall into the can | Free outlet needed | Agreed |
| Full tank | At 90% a level switch shuts the house valve by wire and the program stops toilet, shower and sink. **The eye rinse stays on;** it hangs as a bag of its own, on no pipe | The machine drains into its own can: float at 9 L stops P-501, float at 13 L shuts the hose and cuts the 24 V | M-05 |
| Chlorine | Tank cleaned with chlorine twice a year, only with the waste tank rinsed and the acid locked away | Acid aboard, never chlorine | **M-16** |

**If the can is full** its float at 13 L shuts the hose and cuts the machine's 24 V. If both floats fail, the tray under the machine takes 18 L. **If the rear dirty tank is full** the garden's climate unit rests over 10 °C outdoors, the rooms' unit cools on, and water leaves by the overflow at z 181 mm into the drain hose, 2.1 m from the rear door (SAF-46 is unmet).

## By mode

| Mode | Water | Dosing and garden |
| --- | --- | --- |
| Travel | Main valve shut, all water pumps off | Machine empty (ICD-01). Garden pumps run in short pulses with 25 L in all (M-19, PROVISIONAL), see "A move" |
| Away | Taps shut, garden top-up allowed | The machine is off in Away; 2 days without a top-up, then 10 L a day by the garden's rule (DEC-032), **M-25** |
| Energy saver | All on, heater once a day. On a battery night main valve, taps, pump and lamp rest by the night switch (DEC-069) | Dosing off; garden pumps run on, at a quarter of the time below 35%, off at 12%, **M-07** |
| Emergency | Main valve and house valve shut, all water pumps stop | Loops stop too; nothing drains by itself |

## A move

From the garden thread, `garden/moving-day.md`, 2026-12-25. CALCULATED by hand from ASSUMED tanks and pumps; everything is still to be drawn and tried.

| When | Garden | Water and waste | Dosing machine |
| --- | --- | --- | --- |
| Evening before the last day | Last feeding | | Feeds, then stops |
| Morning | Tanks down to 12 L (leaf shelves), 8 (sun wall), 5 (root trays); lids on, plugs in the overflow pipes | The loops' pumps lift 24 to 84 L together, by the garden's own way outdoors into the place's sewer, **never into a drain of the house**; hose on before the shore plug goes in, off after it is out | Loops "out of use" only after that; empty and locked |
| On the road | Every 5 minutes shelves 20 s and sun wall 30 s, root trays 30 s only at stops. **Always pulses, never a steady run, at stops too.** The next pulse waits until the tank is back within 1 L, read in its middle and averaged over 30 s. Alarm in the cab after two bad pulses; then pulses only at stops, for 10 minutes every 2 hours. The three low shelves across the walkway are on no loop: watered by hand | Main valve shut | Off |
| Arrival | Plugs out, lamps off. 5 L of clean water by hand into each tank once there is a tap or the house tank is filled, the next morning at the latest | 130 to 160 L needed by the next day, waste tank almost empty | Off |
| Next morning | Lamps on only after all loops are fed | Eye rinse water first, then the acid | Told that the water is new; 20 L for each loop |

**Still to be settled:** two measurements of the new water pass the 110 L a day of pump P-501, so one feeding may slip a day; no design keeps the garden at 25 °C on a sunny drive, **M-60**; nobody owns what holds the garden's glass front on the road, **M-61**. The rack is on paper in `reports/gate-3/garden-rack.md`, 95.8 kg by `garden-draft12.md`. **In main since:** the front stands on rails, and its hardest post uses 0.56 of what we allow (`reports/gate-2/shell-rear-units.md`); a pull test still has to show the anchors.
