# Gate 0: baseline budgets, recalculated

**Question:** do the owner's five baseline budgets hold when someone else works them out? Serves SYS-001, 003, 004 and 014.
**Answer:** the sums are right. Several lines differ by more than 10%, shown in bold. All results are CALCULATED from ASSUMED inputs, about ±30% on energy and ±15% on mass.

| Budget | Brief | Recalculated | Difference | Why |
| --- | --- | --- | --- | --- |
| Dry mass sum | 3,660 kg | 3,660 kg | 0 | Sum checks |
| Ready to tow | 4,030 kg | 4,114 kg | +2%, margin 9.3% instead of 11.2% | Garden and battery lines below. Shell line left unchanged |
| Ready to tow, PET foam walls that meet the heat target | not given | 4,257 kg | **margin 6.1%** | Shell at least 1,073 kg instead of 930 |
| Garden and dosing machine | 260 kg | 318 kg | **+22%** | Dosing machine is 162.5 kg |
| Battery | 290 kg | 316 kg | +9% | Six rack modules at 45.2 kg plus 45 kg of enclosure |
| Solar array | 240 kg | 234 kg light, 402 kg glass | -2% or **+68%** | The line holds only with glass-free panels |
| Roof solar | 3.4 kW | 2.6 to 3.0 kW | **-13 to -25%** | Area left after skylight and edges |
| Food, midpoint | 800 g/day required | 770 g/day (530 to 1,010) | -4% | Sum of the brief's zones |
| Calories covered | 3 to 7% | 5% | agrees | |
| Garden lights, spring and fall | 8.3 kWh/day | 5.4 to 7.6 | **-8 to -35%** | More sun reaches the crops in most cities |
| Garden lights, all electric | not given | 12.2 kWh/day | | Upper limit |
| Dehumidification, spring and fall | 4.1 kWh/day | 0.2 to 5.0 | **-96 to +21%** | Depends on outdoor air, so on the city |
| Dehumidification, summer | not given | 2.4 to 11.0 | **missing** | |
| Full growing day, spring and fall | 23.1 kWh | 16 to 24 | **-30 to +5%** | Lights and outdoor air |
| Full growing day, summer | not given | 20 to 38 | **missing** | Separate drying and cooling. One combined machine may cut Atlanta from 38 to about 24 |
| Winter mode day | 10.4 kWh | 9.1 to 14.1 | **-13 to +36%** | Heating by city, before evaporation and exhaust losses |
| Solar, summer / spring and fall / winter | 33 / 24 / 9 kWh | 29 to 37 / 20 to 34 / 9 to 26 | agrees for the cloudy north | 4 kWh/day less if only 2.6 kW fits on the roof |
| Heat loss | 42 W per degree | 41.9 | agrees | |
| Heat at -20 °C | 1,740 W | 1,717 W | agrees | |
| Fresh water | 63, or 58 L/day with reuse | 63 and 58, or 77 and 72 with no vapor caught | sum agrees | The 14 L/day of caught vapor is unsupported in 49 of 60 city-months, unless the heat exchanger condenses it |
| Days on one fill | 3.4 | 2.8 to 3.4 | **up to -18%** | Without caught vapor. Waste storage lasts 4.0 days |

## Method

`budget_check.py` reads `params/th01.yaml`, adds the inputs listed under `assumptions` in `budget_results.json`, and works hour by hour through three years of weather (NASA POWER, 2023 to 2025) for Denver, Minneapolis, Seattle, Phoenix and Atlanta. Monthly results are in `climate_monthly.csv`. Light falling on crops uses fixed shares of the light entering the glass. Surplus heat in months above 18 °C average is removed by cooling at 3.5 units of heat per unit of electricity.

## What this does not cover

No heat storage, no hour-by-hour indoor temperature, no snow or dirt on panels, no shade, no leaf shadow, no battery losses beyond the 9% in the brief.

The independent review found heat terms that are missing, with these sizes:

- Outdoor air that replaces the garden exhaust: about 7 kWh/day of extra heat in Phoenix in summer, and 9 to 11 kWh/day of loss in cool-city winters at full growing, before any heat exchanger.
- Heat released when humid outdoor air is dried: about 6 kWh/day in Atlanta in summer.
- Sun entering through the skylight and the other glass.
- Shades also dim the crops: up to about 4 kWh/day more lamp energy in Atlanta in July.
- In winter mode, heat used by plants to evaporate water that is then vented: up to about 6.5 kWh/day of heat, 2.8 kWh/day of electricity.

So treat the summer and winter results as rough, not as limits. It is a set of hand calculations over real weather, not an EnergyPlus run. VT-08 replaces it.

## Independent review

A reviewer other than the author checked this on 2026-12-24 and made 12 findings, all addressed here or carried into Gate 1. The largest: the first draft claimed 1.4 days on one fill, because it sent all wastewater to one tank. That was wrong and is corrected. The reviewer reproduced the weather handling, the unit conversions and all budget sums.

## Next

Building physics engineer: annual EnergyPlus model with a moisture balance, one city first (Gate 1).
