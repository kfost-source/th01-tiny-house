# Heat and frost of a flat battery under the floor

> **Newer:** The battery now hangs bare in an open frame. Its heat, frost and loop are on [this page](battery-floor-loop.md); the heat figures below are for wrapped trays and stay as a record.

2026-12-25. **DRAFT. SIMULATED from ASSUMED inputs, nothing built or measured. Nothing here is called safe.** Asked: what keeps a flat sealed battery under the floor within its limits, with at most about 15 W a half for warmth on a frosty night.

## Answer

1. **Phoenix: without liquid cooling the cells pass our own 45 °C.** In the tray as first drawn they reach 49 °C on hot days and stand above 45 for about 180 hours a year; with much warmer air under the house and heavy use, 57. Only a floor that lets warmth through to the rooms stays below in the milder case, and it reaches 51 in the hard one. RoyPow allows neither charging nor discharging above 55 °C, so in the hard case the house would lose this battery, not only its charging.
2. **More foam alone makes summer worse,** because the battery's own heat stays inside.
3. **Best of the ways compared: foam plus a small liquid loop to the rooms.** 39 °C on hot days, 45 in the hard case, about 25 to 35 W a half to move. **The 45 holds only with rooms at 28 °C or cooler and at least 2 W/K.** The tubes sit on the outside of the tray's long walls, so nothing pierces the tray and the tubes cost no height. The foam does: it fills the 25 mm below and the 20 mm above that the road and fire threads want as air. Either they agree, or up to 45 mm are added.
4. **Frost: with foam the night needs no warmth, if the battery may discharge at -20 °C.** That holds by data sheet for the RoyPow and Expion360 packs, not for EPT's Svenner (-10 °C). Coldest cells in Minneapolis, -34 °C outside: -10 with a heater that runs by day in any sun, -16 if it needs strong sun, -17 with no heater at all. **Without foam they fall below -20 (to -24 with no heater), past the limit.**
5. **Charging needs cells above 0 °C.** The heater then runs only while the sun shines, or the loop brings warmth from the rooms.

**Warning from the cell thread:** in its model, more insulation lets a failed 280 Ah cell take the whole module. Foam as recommended here must be checked there first. The bay has since changed; [the later sums](battery-vehicle-48v.md#heat-and-frost-in-the-bay) use the fire board as the only insulation.

## Ways compared

One RoyPow MBmax14.3H (800 x 465 x 247 mm, 112 kg) in the lead thread's tray (gate2/floor-pack 471623c). Weather files of 2023 to 2025, hour by hour. Foam in mm: below, at the sides, above.

| Way | Heat through the tray's walls | Phoenix, air 3 K warmer: highest, hours a year over 45 | Phoenix, air 8 K warmer and heavy use | Minneapolis, heater only in sunshine: coldest cells, sunny hours a year without charging |
| --- | --- | --- | --- | --- |
| Tray as first drawn (0, 20, 0) | 3.3 W/K | 49 °C, 181 | 57 °C, 2,749 | -20 °C, 174 |
| Foam 25, 50, 20 | 1.7 | 50, 664 | 62, 4,228 | -10, 66 |
| Foam 45, 80, 40 | 1.3 | 51, 1,478 | 65, 5,227 | -6, 31 |
| Foam 25, 50, 20, floor lets warmth through (1 W/K) | 1.7 | 43, 0 | 51, 2,004 | -5, 18 |
| Tray as first drawn, with loop | 3.3 | 42, 0 | 47, 157 | -9, 40 |
| **Foam 25, 50, 20, with loop** | 1.7 | **39, 0** | **45, 0** | **0, 2** |

- **The floor that lets warmth through** needs no pump, but it asks for a good heat path exactly where the fire floor must stop heat. Kept only as a fallback.
- **A fan that blows outside air along the pack whenever that air is cooler** (6 W/K, ASSUMED) nearly does it in the milder case: 46 °C, 4 hours a year over 45. In the hard case it reaches 55. It needs an air gap where this table has foam, and brings dust and salt.
- **With 15 W at night as well,** foam 25-50-20 without a loop reaches -6 °C instead of -10 in Minneapolis. It isn't worth the energy.
- **Rooms' price:** at most about 35 W a half go into the rooms in summer; in frost the loop takes up to about 37 W a half from them for some hours.

## How sure is it?

| What changes (foam and loop, hard case) | Highest |
| --- | --- |
| Loop carries 2 W/K a half, as assumed | 44.9 °C |
| 3 W/K | 41.7 |
| 1.5 W/K | 47.2, 278 hours a year over 45 |
| 1 W/K | 50.4 |
| Rooms at 30 °C instead of 28 | 46.0, 40 hours a year over 45 |
| Rooms at 32 °C | 47.1, 318 hours |
| Twice the own heat (50 W a half all day) | 51.4 |
| Lighter pack, 80 kJ/K | 45.4 |

- **The 2 W/K is the weak point.** Hand sum: tray wall with tubes and pads about 6 W/K, inside the module about 5 (unknown), half of the radiator 12, flow 50: together 2.1. The 5 inside the module is left out of the way to the outside air, which makes the no-loop rows a little too good in frost and too warm in heat. Only the maker or a test can say how well a module gives off heat through its sides.
- **Sun:** if the heater may run only above 300 W/m2 instead of 100, 191 sunny hours a year are lost in Minneapolis without the loop instead of 66, with the loop 5 instead of 2. At 100 W/m2 the roof gives about 470 W, less than the house uses.
- **The hard case leaves no margin.** A core warmer than the case, a sensor error of 1 K and a switch that opens at 42 °C would stop charging for some hours on the hottest days.
- **When nobody cools the rooms,** the loop can't help either: charging stops until it is cooler.
- **Hand check:** at 51 °C air and 25 W the loop case rests at (1.73 x 51 + 2.1 x 28 + 25) / 3.83 = 45 °C, as the hours show.

## What the pack needs from this

- Foam 25 mm below, 50 mm outside the tray at sides and ends, 20 mm above, of a kind the fire threads accept, and their yes to giving up those two air gaps. About 5 kg, ASSUMED.
- Loop: two short tube fields on the long walls, one pump, one radiator in the rooms; about 13 kg for both halves, ASSUMED from the [earlier box study](battery-cooling.md). Water with 50% propylene glycol. Valves that shut when a tube melts, as there.
- Heater of about 150 W a half that runs only from the roof's power, if the pack has none.
- Hot switch at 42 °C or lower, as before.

## Not counted

Heat from tires and brakes, sun on the road beside the house, wind while driving, the gas pipe as a heat bridge beyond a flat 0.5 W/K, aging, uneven cells. One temperature stands for a whole half. The Expion360 pack is 105 mm flat in two layers and is still to be run.

## Checks

`python sim/battery-box/floor_heat.py` writes `floor_heat.csv`; `tests/test_battery_floor.py`.
