# Heat and frost of the floor battery in an open frame

2026-12-25. **DRAFT on paper. Simulated from assumed inputs, nothing built or measured, no maker asked. Nothing here is called safe.** The battery hangs bare in an **open frame** under the floor: no board, no foam, 20 mm of moving air (the coordinator's decision after the fire and cell studies). This replaces the loop and the heat figures of the [first page](battery-floor-heat.md) and the [vehicle page](battery-vehicle-48v.md). One half is one EPT 48 V or one RoyPow MBmax14.3H; both behave the same within 1 °C.

## Answer

1. **Outside Phoenix the battery needs no cooling loop IF the air under the house is no more than about 3 K warmer than the weather report:** Atlanta 41 °C, Minneapolis 40, Denver 38, Seattle 35. **Take the 13 kg loop out of the first build, keep a place for one, and measure that air before the choice is final.**
2. **Phoenix in summer does not work without it: 49 °C in July.** Over 45 °C on about 39 days a year, over 40 on 113. From November to April it stays under 39.
3. **And the loop doesn't rescue the worst case.** With the air under the house 8 K warmer and heavy use the best acceptable loop ends at 47 °C. Without a loop that case gives 57 in Phoenix, 49 in Atlanta, 46 to 48 in Minneapolis and Denver. **So the real temperature under a parked house decides. A $20 thermometer under any parked trailer in summer would tell.**
4. **In frost the battery follows the weather within hours,** time constant about 6 h (4.5 to 9). EPT gets too cold to give power on about 30 days a year in Minneapolis, 4 in Denver, none in Atlanta or Seattle. RoyPow, good to -20 °C: 3 days in Minneapolis.
5. **To give power, the battery needs no heater on nights when people may sleep on battery.** The rule in force is a forecast of +10 °C or more (later +2). The older handbook cards still say -10 °C, and even there EPT's cells rest near -7.5. **So the heater runs only with outside power, and climate's +5 °C limit stays as it is.** What is lost is charging on frosty mornings.
6. **The target of 40 °C or less at the start of a fire** is met without a loop in Denver, Minneapolis and Seattle in every month, in Atlanta except about 8 hours from June to July, in Phoenix from November to April. All for the milder case.

## Which months, which city

EPT, no loop, no heater, weather of 2023 to 2025, SIMULATED (`floor_months.csv`):

| City | Highest, milder / hard | Months over 40 °C, milder | Months over 45 °C, milder; hard | Lowest | Months below -10 °C |
| --- | --- | --- | --- | --- | --- |
| Phoenix | 49 / 57 °C | May, Jun, Jul, Aug, Sep, Oct | Jun, Jul, Aug, Sep; Apr, May, Jun, Jul, Aug, Sep, Oct | 2 °C | none |
| Atlanta | 41 / 49 °C | Jun, Jul | none; Jun, Jul, Aug, Sep | -7 °C | none |
| Denver | 38 / 46 °C | none | none; Jul | -19 °C | Jan, Feb |
| Minneapolis | 40 / 48 °C | none | none; Jun, Jul, Aug, Sep | -28 °C | Jan, Feb, Mar, Nov, Dec |
| Seattle | 35 / 43 °C | none | none; none | -8 °C | none |

"Milder": air under the house 3 K warmer than the weather station's. "Hard": 8 K warmer day and night, twice the battery's own heat. Both ASSUMED.

## What a heater costs a night

Heating pads on the bare case, both halves together, CALCULATED hour by hour from the weather. Night means the hours without sun.

| Both halves, January, kWh | A night at -8 °C: mean / most | A night at +5 °C: mean / most | 24 hours at +5 °C: mean / in wind |
| --- | --- | --- | --- |
| Minneapolis | 0.7 / 3.9 | 2.8 / 6.6 | 4.2 / 6.8 |
| Denver | 0.1 / 2.3 | 1.8 / 4.9 | 2.5 / 4.2 |
| Atlanta | 0.0 / 0.1 | 0.5 / 2.4 | 0.7 / 1.2 |
| Seattle | 0.0 / 0.2 | 0.3 / 2.9 | 0.4 / 0.8 |
| Phoenix | 0.0 / 0.0 | 0.0 / 0.6 | 0.1 / 0.1 |

- **Charging needs the case at about +5 °C,** so that the cells pass the 3 °C of our own switch. Giving power needs -8, which is cheap even in Minneapolis.
- **Most power needed for +5 °C, both halves:** Minneapolis 520 W, in wind (8 W/m²K) 820; Denver 360 and 580. **Proposed: 400 W of pads a half,** each with its own fixed cut-out, only with outside power. About 2 kg, ASSUMED. A place on the case and the maker's yes are missing.
- **Warming up cold cells to 3 °C with 400 W a half** takes about 1 h at -10 °C outside, 2 at -20, 3 to 5 at -30. With 250 W it can fail in wind at -30.
- **Without a heater** these sunny hours a year are lost for charging: Minneapolis 790, Denver 640, Atlanta 130, Seattle 50, Phoenix 2.
- **If outside power fails in frost,** a battery kept at +5 °C reaches -10 in 6 to 12 h at -15 °C outside, in 2 to 3 h at -34. After that EPT no longer helps. **Leave before that.**

## The rule, corrected

| | EPT | RoyPow |
| --- | --- | --- |
| Gives power | cells at -10 °C or warmer | -20 or warmer |
| Lowest forecast, for the stay **and the day before** | **-10 °C** | **-20 °C** |
| Charging | cells above 0 °C; our own switch stops it below 3 °C | the same |
| Highest forecast without a loop, provisional | **35 °C** | the same |

- **Why the day before counts:** the cells lag about 6 hours, so after a hard night they can still be a little colder than the coldest air of the new day (0.7 K in three years of weather). They never got colder than the coldest air of the last day, because they make a little heat themselves.
- **35 °C keeps the milder case under 41 °C, but does not protect the hard one:** there the cells reach 45 to 46 in Atlanta and Minneapolis on such days, 48 in Phoenix. In that case Atlanta would pass 42 °C on 65 days a year and lose about 330 sunny hours of charging. **So the thermometer on the battery decides, not the forecast.** At 42 °C charging stops, at 45 people get an alarm: less load, plan to leave. No switch opens the battery.
- **Winter cover:** only on a parked house with nobody in it, as the pack thread proposed. It must come off before anybody goes in.
- These are the battery's limits. Climate's rules for sleeping are much stricter and stay in force.

## If Phoenix in summer is wanted: the loop, kept as an add-on

SIMULATED, EPT, highest °C, milder / hard:

| Way | °C |
| --- | --- |
| 1 no loop | 49 / 57 |
| 2 plate under it, radiator in the rooms' air | 44 / 50 |
| 3 as 2, radiator in the climate unit's cold air | 42 / 48 |
| 4 as 3, 150 W heater, starts early | 42 / 48 |
| 5 as 4, plates on both short ends too | 41 / 47 |
| 6 as 5, 10 mm of board outside the plates | 40 / 45 |
| 7 as 4, second plate on the lid | 40 / 46 |
| 8 as 5, liquid chilled to 5 C | 37 / 42 |
| 5 without outside power | 41 / 47 |

- **Without fire board the best open way gives 41 / 47.** That is the cell thread's edge: by its model one failed cell stays alone up to a start of 46 °C, barely at 53, no more at 55.
- **The board helps heat and hurts fire,** so way 6 is out. **The lid plate is out too:** it would sit in the gas and could block outlets.
- **Chilled liquid** holds 42 in the hard case, but needs a small cooling machine of its own, 10 kg or more, not studied.
- **Weight of way 5:** about 16 kg for both halves instead of the 13 listed (ASSUMED: plates 2.3, pads 0.5, liquid 1.5, pump and valves 0.8, radiator and fan 1.5, heater, clips and pipes 1.3 for one half), four tube holes through the floor.
- Pump at frost: 50% glycol needs about 50 kPa at 0 °C and 130 at -10 through 20 m of 8 mm tube (viscosity 17.5 and 45 mPa·s from one [table](https://ingener.by/hvac-fundamentals/material-properties/secondary-coolant-properties/glycol-solutions/propylene-glycol/)), so wider tubes would be needed. The mix starts to freeze near -34 °C.

**Weak guesses in it:** way 5, hard case 47.0; with calm air 44.3, wind 49.5; cells that give heat to the case worse 48.1; 50 W of own heat 51.4; rooms at 30 °C and no cold air 50.1.

## Epoch as second case

- **Heat and frost:** as EPT within 1 °C (`floor_loop.csv`).
- **It doesn't fit the frame as now drawn.** Two side by side are 1,028 mm across with 20 mm between them; the pack thread's bay has 858. In a frame of its own the height would be close: about 307 mm above the road with a guessed 30 mm for the terminals on the lid, against a limit of 300.

## MG RS230, asked by the pack thread

653 x 389 x 288 mm, 95 kg, 11.8 kWh, iron phosphate. By its [data sheet](https://downloads.mgenergysystems.eu/api/v1/resources/232f487f-84dd-46da-ac12-a6ba2c848fde?inline=true): charging 0 to 55 °C, giving power -20 to 55 °C, 230 A lasting "depending on battery temperature", **below 69 A only recommended when cooled by air.** Recommended for storage +10 to +35 °C.

- **Heat and frost:** Phoenix 50 / 58 °C, Minneapolis -28, so as EPT.
- **Current: enough for the daily load.** One MultiPlus-II 48/3000 gives 2,400 W lasting (from memory of its data sheet, to be checked), about 52 A at 50 V and 93%; its half of the roof panels brings at most about 55 A (CALCULATED). Both stay under 69. The 100 A that electrical asks for is allowed by the sheet, above its recommendation, and shorter when the battery is hot. **Heat inside at 69 or 100 A is not published and not simulated.**
- **For Phoenix it's the interesting one:** it has its own cooling water path to the cells, so a loop would need no plates and no board outside. Not simulated.

## Not shown

- Anything by measurement. **First to measure: the air under a parked trailer in summer sun, day and night.**
- Air to case: 5 W/m²K assumed. In wind the battery follows the air faster, which is worse in frost and in hot wind.
- Sun on the guard, hot asphalt and a hot tire after driving are only in the 3 or 8 K. Skirts round the house stop the moving air and are not in the sums.
- Inside of both batteries. Storage limits of EPT below -10 °C are not published; a house left alone in Minneapolis in winter needs outside power for the pads or the battery taken care of.

## Checks

`python sim/battery-box/floor_loop.py` writes `floor_loop.csv` and `floor_months.csv`; `tests/test_battery_floor.py`, 25 passed. EPT's limits from its [page](https://eptechnologies.dk/lv-solid-state/), Epoch's from its [manual](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_BB51150A-Kit-1_User_Manual_Letter.pdf). Two separate reviews, 18 findings, worked in: days counted in local time, the pads' wind margin, the case's 5 °C, the hard case beside the forecast limit. The corrections were not reviewed again.
