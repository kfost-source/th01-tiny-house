# Keeping the house batteries cool

2026-12-25, for the shorter gooseneck, the owner's choice, with six packs. Desk study for [SAF-02](../../requirements/safety-and-legal.sdoc): no cell above 45 °C and no half switched off at 50 °C outdoors. **DRAFT. SIMULATED and CALCULATED from ASSUMED inputs. Everything is still to be bought, built and measured, and nothing here says the battery is safe.**

> **Correction, 2026-12-25: the packs give off more heat than this study counts, so its "holds below 40 °C" is withdrawn.** It takes 14 W: standby, coils and resistance. The review of the digital twin points out that at small currents most of a cell's loss is not resistance. With 1% of the energy lost in the packs each way (ASSUMED, no maker's figure) that adds about 26 W in the Phoenix week, 52 W at 2%.
>
> | Adopted loop, extra heat | Week, rooms 28 °C | Hard case, rooms 28 °C |
> | --- | --- | --- |
> | none, as below | 36.9 | 38.5 to 38.7 |
> | 13 W | 39.2 | 40.9 |
> | **26 W** | **41.2** | **42.5** |
> | 52 W | 45.8 | 47.1 |
>
> **So the loop as drawn does not keep the limit;** it would need to be stronger, about in step with the heat. All temperatures below are too low in the same way. The comparison between the ways, the leaks and the hot switch findings still help. The box under the floor is on hold anyway: gas from a failing pack could explode in it. This correction still needs a review.

## Answer

**No design here is ready to build. The one that holds best in the model for its weight is a closed water-glycol loop that carries the box's heat into the rooms,** which the climate unit already cools. Third version, after three reviews:

- the tubes also run **under the metal floor the packs stand on,** so no fan is needed inside the box. That makes it no cooler than the first version with two fans, but it takes away the fans' failure, heat and wear,
- the tray's ribs are **5 mm lower, with foam over them,** which cuts the leak through the ribs from 0.94 to 0.19 W/K (CALCULATED).

| Phoenix, 15 to 21 July 2023, rooms at 28 °C. Highest box, °C | 3 K warmer air under the house | Hard case: 50 °C outdoors, 5 K warmer air, doubled pack resistance |
| --- | --- | --- |
| No cooling, 30 mm foam as drawn | 46.5 | 50.3 |
| First loop, two fans inside, as drawn | 38.3 | 40.4 |
| New loop, low ribs, 30 mm foam | 37.4 | 39.3 |
| **New loop, low ribs, 45 mm foam on the sides and 30 below (adopted on paper)** | **36.9** | **38.7** |
| New loop, low ribs, 60 mm foam (does not fit) | 35.8 | 37.4 |

**It weighs about 13.5 kg (10 to 17) instead of the 9 kg of the first version, which left out most of the watertight inner case.** About $600 ($400 to $1,000). All ASSUMED.

**Four open conditions:**

1. **Hot switches.** The electrical design allows a box of 40 °C and wants switches at 42 °C. **No sheet read here promises a mechanical switch that is exact enough.** See "Hot switches".
2. **Rooms at 30 °C or less.** At 30 °C the box reaches 40.0 °C in the hard case, with nothing to spare. If the room unit dies, so does this cooling.
3. **The loop must not become a way for a battery fire into the rooms.**
4. **The packs must really touch the cold floor.** With 3 mm of air under them instead of 1.5 the hard case is 0.9 °C warmer (60 mm foam).

**The outdoor air is the problem, not the packs,** which make 14 W on average with contactor coils and gas detector, 18 in the hard case. The hottest week averages 38 °C day and night. In Atlanta, Denver, Minneapolis and Seattle an uncooled box peaked at 34 to 39 °C in three years. In Phoenix charging would be blocked about 1,850 hours a year, or 630 if the air under the house is no warmer than the weather file.

**No cooling, 0 kg,** needs a rule: do not stay where the average of day and night is above about 33 °C (CALCULATED). That misses SAF-02. **Fallback:** a small compressor cooler. At 13 to 20 kg it is no longer clearly heavier.

## The ways compared

30 mm foam as drawn. Cases: air as in the weather file / 3 K warmer / hard. Charging stops at 41 °C and starts again at 38 in all.

| | Highest box, °C | Charging blocked, h of 168 | Heat removed, W, mean | Electricity, kWh/day at most, last two cases | Weight | Price | If it fails |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nothing | 43.8 / 46.5 / 50.3 | 168 / 168 / 168 | 0 | 0 | 0 | 0 | |
| 1. Filtered outside air through a closed jacket, when it is cooler | 40.7 / 43.8 / 47.2 | **0** / 70 / 168 | 21 / 21 / 19 | 0.12 | 5 kg | $250 | As nothing. The filter clogs unseen |
| 2. 20 kg of wax, melting at 37 °C | 43.8 / 46.5 / 50.3 | 168 / 168 / 168 | 0 | 0 | 24 kg | $300 | Cannot fail, but wax burns |
| **3. Loop to the rooms,** first version | 37.0 / 38.4 / 40.4 | **0 / 0 / 0** | 25 / 30 / 38 | about 0.6 / 0.7; 0.36 of it pump, fans and valves, the rest the room unit | about 13 kg | $600 | Charging stops after 4 to 23 h |
| 4. Small compressor cooler, 300 W | 34.9 / 34.9 / 34.8 | 0 / 0 / 0 | 29 / 39 / 54 | 0.7 / 0.9 | 10 or 16 kg bare, SOURCED; 13 to 20 fitted | none found, about $1,000 | The same |
| 5. Peltier cooler, 100 W | 35.0 / 35.5 / 37.6 | 0 / 0 / 0 | 28 / 38 / 51 | 1.7 / 2.4 | 6 kg bare, SOURCED; about 8 fitted | $1,426, SOURCED | The same, less to wear out |

Temperatures, heat and power SIMULATED (`sim/battery-cooling/results.csv`). Weights and prices ASSUMED unless marked. Sources: [300 W cooler, 10 kg, 105 W, IP55, R-134a](https://www.bttelecomcabinet.com/product/dc48v-300w-air-conditioner/); [another, 16 kg, 130 to 160 W](https://china.org.ru/product/1600430273528); [Peltier, 13 lb, 118 W, IP66](https://cdn.automationdirect.com/static/catalogs/ent_thermoelectric_and_vortex_coolers.pdf).

- **Outside air is the lightest and would do if the air under the house were no warmer than the weather file.** It fails 3 K above that. Measuring the air under a parked trailer would settle it.
- **Peltier is now the lightest that holds,** but takes two to four times the electricity, when power is shortest.
- **Compressor cooler:** strongest, free of the room unit, and no fire path into the rooms. But at 136 mm deep or more it fits only behind the box, in the space that a rear crash should find empty, and it makes water that must drain.
- **Why still the loop:** least electricity of those that hold, and it is the only one with a place. **The lead is small. If the fire engineer refuses the two tubes, take the compressor cooler.**
- **Room air blown through the box, or refrigerant from the room unit,** was set aside: a duct is a way for fire and battery gas, and the units' refrigerants (R-32, R-454B) burn.

## What buys two degrees for the fewest kilograms

`sim/battery-cooling/leaks.py`. Each change alone on the first loop, then together. Rooms at 28 °C.

| | Heat loss, W/K | Week / hard, °C | Extra weight | Heat for Minneapolis' coldest 72 h, box at 10 °C |
| --- | --- | --- | --- | --- |
| First loop as drawn | 3.4 | 38.3 / 40.4 | | 7.0 kWh |
| Radiator twice as big | 3.4 | 37.9 / 39.9 | about 1 kg | 7.0 |
| **Low ribs** | **2.6** | **37.4 / 39.2** | **0.3 kg** | **5.0** |
| 60 mm foam, ribs as drawn | 1.7 | 36.0 / 37.5 | 6.6 kg | 2.8 |
| Cold floor, no fans inside | 3.4 | 38.4 / 40.5 | about none | 7.0 |
| Cold floor, with fans | 3.4 | 36.9 / 38.7 | about 1.2 kg | 7.0 |
| Cold floor and low ribs, 30 mm | 2.6 | 37.4 / 39.3 | 0.4 kg | 5.0 |
| **The same, 45 mm on the four sides, 30 below** | **2.3** | **36.9 / 38.7** | **2.4 kg** | **4.2** |
| The same, 60 mm all round | 1.6 | 35.8 / 37.4 | 7.0 kg | 2.7 |

Extra weight counts foam, the larger 4 mm tray and the ribs, not more fire board.

**Low ribs are the cheapest step:** 1.2 °C for 0.3 kg. 60 mm of foam gives 2.9 °C for 6.6 kg. It also buries the ribs, so low ribs then add little.

**60 mm all round does not fit as drawn.** The box would hang 30 mm lower than the lowest height allowed, grow 60 mm in width with 44 mm free between the rails, and 60 mm in length. With 45 mm on the sides and 30 below it grows 30 mm each way and keeps 7 mm to each rail. Without cooling, thicker foam makes the box hotter, 48.9 °C at half the heat loss.

## Halving the leaks past the foam

![Cut through the corner of the box, as drawn and proposed](battery-box-leaks.svg)

| W/K | As drawn | Proposed | What changes |
| --- | --- | --- | --- |
| Six ribs in the tray | 0.94 | 0.19 | 25 x 30 x 4 mm angle instead of 30 x 30 x 3; 5 mm of foam over it |
| Four 2/0 cables | 0.18 | 0.13 | 250 mm inside the foam; enter the case high, above any leaked liquid |
| Rim under the house floor | 0.10 | 0.10 | ASSUMED, and only if case and tray stay 30 mm apart, held by plastic. A case flange resting on the tray would leak several W/K |
| Bolts to the rails | 0.05 | 0.05 | ASSUMED. They stay outside the foam |
| Vent | 0.10 | 0.10 | ASSUMED, with a flap shut at rest. An open vent at 1 L/s would leak 1.2 |
| **Sum** | **1.37** | **0.57** | |

Ribs CALCULATED with a 1 mm grid of one rib pitch, cables by the fin formula. **Only the ribs and cables are calculated; the total is unproven.** The other three lines are guesses, and the 1.4 W/K the digital twin's figure leaves for leaks is a guess too, so their agreement proves nothing.

- **Strength:** the lower, thicker rib carries 116 N/mm² at 3 g against 114 as drawn, by the sum of `chassis/joints.py` for a 620 mm span (CALCULATED).
- **But that sum no longer fits the place of the box.** Behind the wheels it hangs between the two rails, 1,406 mm apart instead of 620. The ribs must run along the road and hang on the front and rear tray sides, which become the beams. The trailer thread must check that.
- **The foam carries the packs, unevenly.** On average 4 kPa at rest and 33 at 8 g. But 5 mm over a rib is six times stiffer than 30 mm, so with a stiff floor the strips take about 15 kPa at rest and 120 at 8 g (reviewer's sum). A foam sheet with a long-time load must confirm it, or a stiffer strip.
- **The tubes cut into the foam:** about 21 mm are left below each. That adds about 0.03 W/K. Tubes cross no rib; their links run up the walls.
- The packs are held against 8 g by nothing drawn yet. Any strap or bolt through the foam adds a leak.

## Hot switches

**For people who design the stop: sheets read through a reader that summarises, not on the page itself. Look at the originals before ordering.**

| Kind | Sheet | What it promises near 42 °C | Fits? |
| --- | --- | --- | --- |
| Mechanical, adjustable | [Therm-O-Disc 58T](https://23653763.fs1.hubspotusercontent-na1.net/hubfs/23653763/58T%20Adjustable%20Temperature%20Controls.pdf) | ±2.8 °C "preferred", tighter on request without a figure; 4 ± 2.8 °C to the restart; AC ratings only; no word on sealing | **No.** ±1.7 and ±1.1 are not in the sheet, and it is adjustable |
| Mechanical, sealed | [Sensata Klixon M2](https://www.sensata.com/sites/default/files/a/sensata-M2-series-low-profile-narrow-diff-hermetic-tstat-datasheet.pdf) | **±1.7 °C on the closing point** (±2.2 is also sold, so the order code matters), 1.1 to 2.8 °C between the two; hermetic; 2 A at 30 V DC, 250,000 times; can be had to open on rise | **Nearest found.** The opening point may be anywhere from 38.4 to 43.5 °C for one ordered to close at 39 |
| Mechanical, sealed | [Honeywell 3800](https://www.farnell.com/datasheets/4826228.pdf) | One reading of the sheet showed a row with ±1.7 °C, the reviewer's showed ±2.2 as the best; 5 A at 30 V DC | Perhaps. The maker must say |
| Mechanical, sealed | Honeywell 3100, 3106, 3150, 3156, same sheet | ±2.8 °C | No |
| Magnetic reed | [KEMET OHD, 40 °C](https://www.farnell.com/datasheets/2719358.pdf) | ±5 °C, up to 10 °C to the restart | No |
| Electronic with platinum probe | [TB225](https://static.mercateo.com/e1/7c1b4c7103954aeebb7f18b1025e43eb/pdf/ghm_pi-ma-TB225_d_datenblatt.pdf) | 0.2% ± 1 digit; 18 to 230 V AC/DC; under 5 VA; 2 A at 30 V DC; [probe break and short switch off, relay drops out when unpowered](https://static.mercateo.com/f4/7c1b4c7103954aeebb7f18b1025e43eb/pdf/TB225_Betriebsanleitung_D_web.pdf) | **Yes, if** 0.2% is of the reading. Of its 700 °C range it would be 1.4 °C. The sheet does not say |
| Electronic with platinum probe | [JUMO safetyM](https://assets.tequipment.net/assets/1/26/JUMO_safetyM_STB-STW_Ex_Data_Sheet.pdf) | 0.1% or 0.5% of the largest range, by the wiring; 20 to 30 V; 3 A at 30 V DC; one or two probes; 12 VA | Yes with the 0.1% wiring, about 1 °C; not with 0.5% |

- **Both electronic ones take 5 to 12 W each, always,** and read one or two probes, not one on every pack. The sheets give no other way. Their heat should stay out of the box.
- **Setting:** 45 °C less 2 for the core of a cell and 1 for a probe that is not on the hottest spot leaves **42 °C as the highest point where any switch may open. 42 ± 1.7 reaches 43.7: too high.** With ± 1.7, set 40.3; it may then open at 38.6, just under our hard case.
- **An M2 that never opens above 42** must be ordered to close at 37.5 °C and may then open at 36.9. Our box reaches 38.7 in the hard case, so **an M2 taken from the shelf would stop charging too early.**
- **So measure each switch and keep those that open between 40 and 42 °C,** and measure them again after ageing. Picking removes the first error, not drift. Until that is shown, no mechanical switch fits.
- **30 V contacts must not break the 48 V coil circuit.** All contacts above are rated at 30 V DC, and the electrical draft feeds the contactor coils from the 48 V bus. It takes a 24 V control loop or a relay, with the coil's spark suppressed.

## The loop

1. **Tubes on the outside of a watertight inner metal case,** under its floor and on its front and rear walls, inside the foam. The fire board runs below the tubes. No joint, tube or liquid inside the pack space: the packs have no water protection (IP20). The foam space needs a drain and a leak alarm.
2. **No fan inside.** The upper packs give their heat down through the lower ones and to still air. The lamp and alarm for a dead fan go too.
3. **Two metal tubes through the floor** with fire-stop.
4. **Radiator with a slow fan in the rooms,** low, near the seat above the box. About 1 L of half propylene glycol, half water, to stay liquid at about -33 °C (from memory; the maker's table must confirm). Not ethylene glycol: it is poisonous, and this loop passes the living space.
5. **Two pumps in line,** one on each battery half; either is enough. An example shows the size: [3 to 50 W, 50,000 h, $107.51](https://koolance.com/pmp-450s-pump-id-13mm-1-2in) (SOURCED), but at 0.86 kg it is too heavy and at 24 V at most too weak for our 24.2 V. A lighter one is still to be chosen.
6. **Two valves held open by power, fed from both halves.** They stand in line, so either one shut stops both pumps.
7. **Expansion vessel on the box side.** With the valves shut the liquid there is trapped and grows about 0.5% for 10 °C. Without a vessel the relief spills it and later sucks air.
8. **Own thermostat, two settings.** Cooling: on at 34 °C, off at 32, never while the rooms are warmer than the box. Winter: see below. No software.

**It carries about 3.6 W per degree between the upper packs and room air** (CALCULATED, with eleven tubes under a 1 mm floor; 3.0 with 3 mm of air under the packs; 4.0 for the first version). **A bench test must show at least 3.5.** With fans inside it would be 5.4.

**Space:** no extra length for fans. With thicker foam see above. The safety study asks 300 mm to the outer edge of the rear wall; the box leaves about 346 as drawn.

**Water on cold parts:** outdoor dew points reached 25 to 27 °C in Atlanta and Minneapolis while the loop ran (reviewer's run). With rooms at 22 to 24 °C tubes and case can get wet, also under the packs. So tubes need closed foam and the drain above.

**Winter:** run below 11 °C from warm rooms, the first loop halves the electric warmer's work: 53 instead of 106 kWh a year in Minneapolis, 26 instead of 56 in Denver (SIMULATED, rooms at 20 °C; the room heating pays for it). **That is a second mode of the thermostat, and a loop stuck in it in a hot closed house warms the battery.** The hot stop then ends charging. The warmer and the frost stop stay. The modelled 90 W warmer let the box fall to 5.6 °C in Minneapolis, under the 6 °C at which the frost switches close again; the electrical design has 150 W.

## Battery fire: what the loop must not do

In a pack fire the pumps stop, the liquid beside the case boils, and if a tube burns through it is a gas path to the radiator. Tubes now also lie under the packs. So, before it may be chosen for good:

- a valve on each tube **outside the box, below the barrier,** tight from both sides, held open by power and shut by a spring on battery gas, smoke or the red switch,
- a relief for steam and liquid on the box side that blows **outdoors,** 1 m from every way out,
- metal tubes, and both holes with their fire-stop **in the fire test of the floor** (SAF-01). They are two new holes in a barrier that is still to be designed.

None of these parts is chosen. A fire engineer must judge it.

## What happens when something fails

Worked out for the first version with 30 mm foam as drawn; the new one is still to be run for each failure.

| Failure | What follows |
| --- | --- |
| One pump, or one battery half | The other carries on. A lamp must show it, or nobody notices |
| Both pumps, a leak, **one valve shut, battery gas or smoke, a false alarm** | The loop carries nothing. Charging stops after 13 to 23 h in the week, 4 to 10 in the hard case. **Then the battery runs down and the room unit with it:** an alarm for people, shore power or leave. The box goes on to 46.5 or 50.3 °C: **SAF-02 is unmet** |
| Room unit dead, rooms at 35 °C | 42.0 °C, blocked all week; hard case 43.8 °C, and with the core's 2 °C a cell can pass 45: **unmet.** The digital twin finds a doorway fan from the garden unit would hold 39.4 °C (its message, on paper only) |
| The red switch | It cuts loop and room unit at once, so the rooms warm up too. Still to be worked out |
| Rooms hotter than the box | Loop stays off in the cooling mode |
| Battery fire | See above |

After a hot stop, with the box at 47 °C, the loop brings charging back after 15 to 27 hours. **The stop ends hot charging only. It does not keep the cells under 45 °C:** heat from outside goes on.

The maker's papers disagree: 0 to 45 °C in the sheet, as read by the [charge fault study](../gate-3/charge-faults.md); 0 to 50 °C in the [guide](https://eg4electronics.com/wp-content/uploads/2024/06/EG4-LifePower4-Troubleshooting-Maintenance-Guide.pdf), where the pack itself acts only at 70. We keep 45.

## Method and checks

One temperature for all packs, 5-minute steps, NASA POWER weather, ten hot days before the week. In the new loop the upper and lower packs are told apart for the heat path only. `cool.py`, `leaks.py`, `foam.py` in `sim/battery-cooling/`; inputs with their tags in `inputs.yaml`. `foam.py` holds the older foam tables, also with four packs.

| Check | By hand or by others | This model |
| --- | --- | --- |
| Uncooled, 3 K warmer | (3.4 x 41.3 + 14 + 0.27 x 28) / 3.67 = 44.1 °C mean | 44.0 °C mean |
| Upper packs over the tubes, 40 W | two equations by hand, in the test | the same within 0.05 W/K |
| Plain foam, no rib | 1 / (0.17 + 0.030 / 0.034 + 0.004 / 0.25) = 0.936 W/m²K | grid 0.936 |
| Digital twin, first loop without fan heat, box peaks in the three cases | 36.4 / 37.8 / 39.4 °C, never blocked, rooms at most 27.3 (its message, review still due) | 37.0 / 38.4 / 40.4 with fan heat and rooms at 28 |

**Four packs were dropped** by the project, since the house does not last 72 hours in January with them.

**Review:** three rounds by separate reviewers, Claude helpers and not people: 12, 12 and 10 findings, all worked in. The third found that the first sum for the cold floor left out half a pack, so **earlier figures of 36.3 / 38.0 °C and 4.5 W/K were wrong;** that the weight of thicker foam left out the bigger tray; and that the switch setting forgot one error. The corrections after the third round still need a review.

## What this does not cover

- Every heat-path number is a guess until a box with dummy heat is measured. How flat the packs stand, and whether they have feet, is still to be found.
- Hot road, tyres and brakes beside the box; travel with the climate off.
- Cell ageing at 38 °C against 25: no figure was found that could be opened.
- Noise at the table.

## Next

| What | Who |
| --- | --- |
| Hot switch parts and setting; feeds of pumps and valves; room unit on the fuller half | Electrical, controls |
| Foam 45 and 30 mm; radiator place, two tube holes | Layout |
| Tray with ribs along the road, hung between the rails; hold for 8 g | Trailer |
| Valves, relief and tube holes in the barrier's design | The thread on how the systems connect |
| Heat wave with 3.6 W/K, no fans, and 2.3 W/K of heat loss | Digital twin |
| **About 13.5 kg instead of 8** in the weight list, and about 2.3 kg for thicker foam, bigger tray and ribs: a safety fix without an offset yet | Weight |
| Bench test: case, tubes, dummy packs, box in 45 °C air, room at 28 | Test campaign |
