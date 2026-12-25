# Keeping the house batteries cool

2026-12-25, for the shorter gooseneck, the owner's choice. Desk study for [SAF-02](../../requirements/safety-and-legal.sdoc): no cell above 45 °C and no half switched off at 50 °C outdoors. **DRAFT. SIMULATED and CALCULATED from ASSUMED inputs. Nothing was bought, built or measured, and nothing here says the battery is safe.**

## Answer

**No design here is ready to build. The lightest way that holds in the model is a small closed water-glycol loop that carries the box's heat into the rooms,** which the climate unit already cools: about **9 kg** (7 to 13) and $600 ($400 to $1,000), all ASSUMED.

| Phoenix, 15 to 21 July 2023, 30 mm foam | No cooling | With the loop, rooms at 28 °C |
| --- | --- | --- |
| Six packs, air under the house 3 K warmer than the weather file | 46.5 °C, no charging all week | **37.8 °C, never blocked** |
| Six packs, hard case: 50 °C outdoors, 5 K warmer air, doubled pack resistance | 50.3 °C, no charging | **39.9 °C, never blocked** |
| Four packs, the same two | 47.2 / 51.0 °C | **38.5 / 40.9 °C, never blocked** |

"Never blocked" is for charging that stops at 41 °C with a switch good to 1 K. **Three conditions, all open:**

1. **Close-tolerance hot switches.** The electrical draft has switches that may open anywhere from 36 to 44 °C, so it asks for a box under 36 °C. **This loop misses that: 37.8 and 39.9 °C.** See "Under 36 °C".
2. **Rooms at about 30 °C or less.** At 32 °C the hard case is blocked all week. If the room unit dies, so does the battery's cooling.
3. **The loop must not become a way for a battery fire into the rooms.**

**Four packs do not save the cooling:** about 8 kg instead of 9. Each pack works harder and has less free surface, and in the hard case only 0.1 K is left under the stop.

**The outdoor air is the problem, not the packs,** which make 14 W on average with contactor coils and gas detector, 18 in the hard case. The hottest week averages 38 °C day and night. In Atlanta, Denver, Minneapolis and Seattle an uncooled box peaked at 34 to 39 °C in three years. In Phoenix charging would be blocked about 1,850 hours a year, or 630 if the air under the house is no warmer than the weather file.

**No cooling, 0 kg,** needs a rule: do not stay where the average of day and night is above about 33 °C (CALCULATED). That misses SAF-02. **Fallback:** a small compressor cooler.

## The ways compared

Six packs. Cases: air as in the weather file / 3 K warmer / hard. Charging stops at 41 °C and starts again at 38 in all.

| | Highest box, °C | Charging blocked, h of 168 | Heat removed, W, mean | Electricity, kWh/day at most, last two cases | Weight | Price | If it fails |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nothing | 43.8 / 46.5 / 50.3 | 168 / 168 / 168 | 0 | 0 | 0 | 0 | |
| 1. Filtered outside air through a closed jacket, when it is cooler | 40.7 / 43.8 / 47.2 | **0** / 69 / 168 | 21 / 21 / 19 | 0.12 | 5 kg | $250 | As nothing. The filter clogs unseen |
| 2. 20 kg of wax, melting at 37 °C | 43.8 / 46.5 / 50.3 | 168 / 168 / 168 | 0 | 0 | 24 kg | $300 | Cannot fail, but wax burns |
| **3. Loop to the rooms** | **36.5 / 37.8 / 39.9** | **0 / 0 / 0** | 26 / 32 / 40 | **0.5 / 0.5,** 0.22 of it pump and fans, the rest the room unit | **9 kg** | $600 | Charging stops after 4 to 24 h |
| 4. Small compressor cooler, 300 W | 34.9 / 34.9 / 34.8 | 0 / 0 / 0 | 28 / 39 / 55 | 0.7 / 0.8 | 10 or 16 kg bare, SOURCED; 13 to 20 fitted | none found, about $1,000 | The same |
| 5. Peltier cooler, 100 W | 35.0 / 35.5 / 37.6 | 0 / 0 / 0 | 28 / 38 / 51 | 1.7 / 2.4 | 6 kg bare, SOURCED; about 8 fitted | $1,426, SOURCED | The same, less to wear out |

Temperatures, heat and power SIMULATED (`sim/battery-cooling/results.csv`). Weights and prices ASSUMED unless marked. Sources: [300 W cooler, 10 kg, 105 W, IP55, R-134a](https://www.bttelecomcabinet.com/product/dc48v-300w-air-conditioner/); [another, 16 kg, 130 to 160 W](https://china.org.ru/product/1600430273528); [Peltier, 13 lb, 118 W, IP66](https://cdn.automationdirect.com/static/catalogs/ent_thermoelectric_and_vortex_coolers.pdf).

- **Outside air is the lightest and would do if the air under the house were no warmer than the weather file.** It fails 3 K above that. Measuring the air under a parked trailer would settle it.
- **Wax** melts once in a hot week and stays liquid.
- **Peltier** weighs about as much as the loop and does not need the rooms, but takes three to four times its electricity, when power is shortest.
- **Compressor cooler:** strongest, and free of the room unit. But at 136 mm deep or more it fits only behind the box, in the 209 mm that a rear crash should find empty, and it makes water that must drain.
- **Room air blown through the box, or refrigerant from the room unit,** was set aside: a duct is a way for fire and battery gas, and the units' refrigerants (R-32, R-454B) burn.

## Under 36 °C, and how thick the foam

Asked for by the electrical draft. **Not reviewed.** `sim/battery-cooling/foam.py`. The loop starts at 31 °C here. Each pair: week with 3 K warmer air / hard case.

| Six packs | Heat loss | Foam at 40 kg/m³ | Loop of 4 W/K, rooms 28 | Loop of 6 W/K, rooms 28 | Loop of 6 W/K, rooms 30 | Heat for the coldest 72 h in Minneapolis, box at 10 °C / 5 °C |
| --- | --- | --- | --- | --- | --- | --- |
| 30 mm | 3.1 W/K | 2.5 kg | 37.5 / 39.5 °C | 35.7 / 37.2 | 37.0 / 38.6 | 6.3 / 5.1 kWh |
| 60 mm | 2.3 W/K | 5.5 kg | 36.4 / 38.1 | **34.6 / 35.9** | 36.1 / 37.4 | 4.3 / 3.4 kWh |
| 100 mm | 1.9 W/K | 10.1 kg | 35.8 / 37.4 | **34.1 / 35.3** | 35.6 / 36.8 | 3.4 / 2.6 kWh |

| Four packs | Heat loss | Foam | Loop of 2.9 W/K, rooms 28 | Loop of 6 W/K, rooms 28 | Coldest 72 h, 10 / 5 °C |
| --- | --- | --- | --- | --- | --- |
| 30 mm | 2.3 W/K | 1.9 kg | 38.2 / 40.4 °C | 34.8 / 36.3 | 4.6 / 3.7 kWh |
| 60 mm | 1.7 W/K | 4.1 kg | 37.1 / 39.2 | **33.8 / 35.1** | 3.2 / 2.5 kWh |
| 100 mm | 1.4 W/K | 7.6 kg | 36.6 / 38.5 | **33.4 / 34.7** | 2.5 / 2.0 kWh |

Heat loss counts the foam on five sides plus 1.1 W/K (0.8 with four packs) that leaks through ribs, bolts, cables and vent, ASSUMED. The tables above use the twin's 3.4 W/K for 30 mm. Denver, Seattle and Atlanta are in `foam-winter.csv`.

- **Under 36 °C in the hard case takes 60 mm of foam, a loop half as strong again, and rooms at 28 °C.** No design for 6 W/K exists; the packs' free faces limit it. With rooms at 30 °C it fails again.
- **60 mm does not fit as drawn:** the box grows 60 mm in length and width and 30 mm in depth, and it already hangs at the lowest height allowed.
- **Foam helps in winter and with a cooler. An uncooled box gets hotter with it,** 48.9 °C at half the leak.
- **Halving the leaks is worth almost as much as doubling the foam:** 2.55 W/K at 30 mm, against 2.3 with 60 mm, for hardly any weight.
- **Holding 5 °C instead of 10** saves about 1.2 kWh in Minneapolis at 30 mm, but the frost switches stand at 4 and 6 °C, so electrical must judge it.

**Recommendation to electrical: choose the hot switches one by one for 41 ± 1 °C,** as their draft already plans for the frost switches, instead of cooling to 36. It costs almost no weight. If no second kind of switch holds that, the compressor cooler is the only way found here that stays under 36 °C with 30 mm of foam: set to start at 33 °C it held 33 °C in the hard case.

## The loop

1. **Tubes on the outside of a thin inner metal case,** on its front and rear end walls, inside the foam. No joint, tube or liquid inside the pack space. The packs have no water protection (IP20), so **the inner case must be watertight at these walls, the foam space needs a drain, and a leak alarm.** The case is not designed; only two end walls are in the 9 kg.
2. **Two small brushless fans inside,** one on each battery half, stir the closed air past those walls. The gas detector switches them off.
3. **Two metal tubes through the floor** with fire-stop.
4. **Radiator with slow fans in the rooms,** low, near the seat above the box. About 1 L of glycol mix that stays liquid at -37 °C.
5. **Two pumps, one on each half;** either is enough. An example shows the size: [3 to 50 W, 50,000 h, $107.51](https://koolance.com/pmp-450s-pump-id-13mm-1-2in) (SOURCED), but at 0.86 kg it is too heavy and at 24 V at most too weak for our 24.2 V. A lighter one is not chosen.
6. **Own thermostat:** on at 34 °C, off at 32, never while the rooms are warmer than the box. No software.

**It carries 4.0 W per degree between packs and room air with six packs, 2.9 with four** (CALCULATED). With six packs 3.5 still works in the hard case, 3.0 does not. **A bench test must show at least 4.** Heat to plan for: 40 W on average in the hard case; the loop moves 48 W at 12 degrees.

**Space:** about 30 mm more length for the box. That leaves about 180 mm to the inside of the rear wall and 316 to its outer edge, over the 300 mm the safety study asks. Not drawn; cables, fuses and contactors want the same 61 mm in front of the packs.

**Water on cold parts:** outdoor dew points reached 25 to 27 °C in Atlanta and Minneapolis while the loop ran (reviewer's run). With rooms at 22 to 24 °C tubes and walls can get wet, so the tubes need closed foam and the drain above.

**Winter:** run below 11 °C the loop takes over most of the electric warmer's work: 43 instead of 106 kWh a year in Minneapolis, 18 instead of 56 in Denver (SIMULATED, rooms at 20 °C; the room heating pays for it). A loop stuck on cannot cook the battery, a warmer can. The warmer and the frost stop stay.

## Battery fire: what the loop must not do

In a pack fire the pumps stop, the liquid beside the case boils, and if a tube burns through it is a gas path to the radiator. So, before it may be chosen for good:

- a valve on each tube **outside the box, below the barrier,** held open by power and shut by a spring on battery gas, smoke or the red switch,
- a relief on the box side that blows **outdoors,** 1 m from every way out,
- metal tubes, and both holes with their fire-stop **in the fire test of the floor** (SAF-01). They are two new holes in a barrier that is not designed yet.

None of these parts is chosen. A fire engineer must judge it.

## When should charging stop?

**At 41 °C, and start again at 38 °C.** The simulation used 40 and 35.

| | |
| --- | --- |
| Maker's limit for charging, and SAF-02 | 45 °C |
| Cell core hotter than the case, 10 W in a pack | -2 K, ASSUMED |
| Probe not on the hottest pack | -1 K, ASSUMED |
| Switch and sensor error | -1 K, ASSUMED; no part with a stated accuracy found |
| **Highest setting** | **41 °C** |

- **44 °C is too high:** with these errors a cell could charge at 48 °C. It also gains little: with 3 K warmer air charging is still blocked for 161 of 168 hours.
- **The restart matters as much.** With 40/35 Phoenix loses about 2,480 hours a year, with 41/38 about 1,850.
- After a hot stop, with the box at 47 °C, the loop brings charging back after 10 to 25 hours.
- **The stop ends hot charging only. It does not keep the cells under 45 °C:** heat from outside goes on.
- One [electronic cabinet thermostat](https://uk.rs-online.com/web/p/thermostats/6974433?gb=s) has about 3 K between stop and restart (SOURCED).
- The maker's papers disagree: 0 to 45 °C in the sheet, as read by the [charge fault study](../gate-3/charge-faults.md); 0 to 50 °C in the [guide](https://eg4electronics.com/wp-content/uploads/2024/06/EG4-LifePower4-Troubleshooting-Maintenance-Guide.pdf), where the pack itself acts only at 70. We keep 45.

## What happens when something fails

| Failure | What follows |
| --- | --- |
| One pump, one inside fan or one battery half | The other carries on. A lamp must show it, or nobody notices |
| Both inside fans, or gas detector triggered | 1.6 W per degree is left: 41.5 °C in the week, charging blocked 79 h; 44.2 °C and blocked all week in the hard case |
| Both pumps, a leak, a valve shut | Charging stops after 14 to 24 h in the week, 4 to 10 in the hard case. **Then the battery runs down and the room unit with it:** an alarm for people, shore power or leave. The box goes on to 46.5 or 50.3 °C: **SAF-02 is not met** |
| Room unit dead, rooms at 35 °C | 41.5 °C, blocked 103 h; hard case 43.3 °C, blocked all week, and with core and probe error a cell can pass 45 °C: **not met** |
| Rooms hotter than the box | Loop stays off |
| Battery fire | See above |

## Method and checks

One temperature for all packs, 5-minute steps, NASA POWER weather, ten hot days before the week. `python sim/battery-cooling/cool.py`; inputs with their tags in `inputs.yaml`.

| Check | By hand or by others | This model |
| --- | --- | --- |
| Uncooled, 3 K warmer | (3.4 x 41.3 + 14 + 0.27 x 28) / 3.67 = 44.1 °C mean | 44.0 °C mean |
| Loop, hard case | 40 W / 4.03 + 28 = 37.9 °C mean | 39.9 °C peak, 40 W |
| Foam alone | 2.46 m² x 0.95 = 2.3 W/K; the twin's 3.4 holds ribs, bolts, cables | input |
| Digital twin, no cooling, stop at 44, weather file air | 43.3 °C, never blocked | 43.9 °C, never blocked from the same start; after ten hot days before it 44.3 °C and 11 h |
| Digital twin, stop at 40, again at 35 | 106 h blocked | 150 h. The twin works out the real house load, ours is a fixed 850 W |
| Digital twin with an earlier, stronger loop (5.2 W per degree, 41/39), box peaks | 35.2 / 36.4 / 37.4 °C, never blocked | **To be run again with 4.0 and 2.9** |

The twin also found that the rooms reach 30 °C with the loop, because battery half A runs flat while B stays full; if the room unit can draw on the fuller half they stay at 27.3 °C (its message, not reviewed). **That change matters for the battery too.**

**Review:** a separate reviewer, a Claude helper and not a person, made 12 findings on the first version. The text and model were changed for all of them: fire path through the loop, second fan, free pack surface (5.2 became 4.0), one stop setting for all options, winter figures. **Not reviewed:** those corrections, the four-pack figures, the parts weights and the whole section "Under 36 °C".

## What this does not cover

- Every heat-path number is a guess until a box with dummy heat is measured. The middle packs will be warmer than the average.
- Hot road, tyres and brakes beside the box; travel with the climate off.
- Cell ageing at 38 °C against 25: no figure was found that could be opened.
- Noise at the table. Web pages were read through a reader that summarises.

## Next

| What | Who |
| --- | --- |
| Hot switches at 41 ± 1 °C of two kinds, or keep 36 °C and take the compressor cooler; two pump and fan feeds; room unit on the fuller half | Electrical, controls |
| Box 30 mm longer, radiator place, two tube holes | Layout |
| Valves, relief and tube holes in the barrier's design | The thread on how the systems connect |
| Heat wave with 4.0 and 2.9 W per degree | Digital twin |
| 9 kg (four packs 8) in the weight list: a safety fix without an offset yet | Weight |
| Bench test: case, tubes, dummy packs, box in 45 °C air, room at 28; and with both fans off | Test campaign |
