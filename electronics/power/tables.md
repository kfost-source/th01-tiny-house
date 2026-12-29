<!-- written by size.py --sweep, do not edit -->
# Result tables

## Solar strings

| String | Controller | W | Coldest open voltage, with 5% tolerance | Limit V | Hot working V | Short-circuit A | Limit A | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| roof A | 150/35 | 1720 | 116 / 122 | 150 | 66 | 21.5 | 35 | pass |
| roof B | 150/35 | 860 | 116 / 122 | 150 | 66 | 10.7 | 35 | pass |

## Loads together

| Case | Running W | Worst start W | Share of the 2,200 W hot rating | Result |
| --- | --- | --- | --- | --- |
| A room unit hard, heater held off | 1700 | 2300 | 77% | pass |
| A if that relay fails | 2390 | 2990 | 109% | over |
| B no cooking | 1210 | 2110 | 55% | pass |
| A in frost, garden unit at rest | 1792 | 2392 | 81% | pass, cold rating |
| B in frost on a 30 A post | 2394 | 3294 | 109% | pass, cold rating |
| B cooker socket | 1910 | 2810 | 87% | pass |
| B cooking | 2110 | 3010 | 96% | pass |
| B if the pause fails | 3010 | 3910 | 137% | over |
| One inverter lost, cooling and drying | 1800 | 2700 | 82% | pass |

## Wires

| No. | Circuit | V | Design A | Wire | Wire carries A | Fuse or breaker A | Length one way m | Drop % | Protection | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W01 | Each battery pack to its half (6 off) | 51.2 | 100.0 | 2 AWG | 130 | 125 | 0.8 | 0.2 | Class T fuse at the pack | pass |
| W02 | Battery half to its bus (2 off) | 51.2 | 81.9 | 2/0 AWG | 195 | 150 | 4.0 | 0.4 | Class T fuse and contactor in the battery box | pass |
| W03 | Tie between the two buses, normally OPEN | 51.2 | 81.9 | 2 AWG | 115 | 110 | 0.5 | 0.1 | NOT BUILT: DEC-055, the two halves are never joined. Kept for the fault sums only | pass |
| W04 | Bus to inverter (2 off) | 51.2 | 57.6 | 1/0 AWG | 170 | 125 | 0.8 | 0.1 | Class T fuse | pass |
| W06 | 150/35 controllers to bus (2 off) | 51.2 | 35.0 | 6 AWG | 65 | 45 | 0.8 | 0.2 | DC breaker | pass |
| W07A | Roof lead of half A, two rows joined on the roof | 84 | 26.9 | 8 AWG | 50 | 40 | 6 | 1.0 | shutdown unit at each panel, two-pole switch; the panels cannot overload the wire | pass |
| W07B | Roof lead of half B, one row | 84 | 13.4 | 8 AWG | 50 | 20 | 6 | 0.5 | shutdown unit at each panel, two-pole switch; the panels cannot overload the wire | pass |
| W09 | Garden lamps, one bank per half (2 off) | 51.2 | 10.2 | 12 AWG | 20 | 15 | 6 | 1.5 | fuse, then low-voltage relay | pass |
| W10 | 48 to 24 V converter (2 off) | 51.2 | 12.0 | 12 AWG | 20 | 20 | 0.8 | 0.2 | fuse, ahead of the low-voltage relay | pass |
| W10F | Converter to its branch fuses, 24 V (2 off) | 24.2 | 20.0 | 10 AWG | 30 | 25 | 1.0 | 0.7 | fuse at the converter; the converter holds its own current at 21 to 27 A | pass |
| W11 | Essential 24 V, branches of A and B | 24.2 | 1.9 | 12 AWG | 20 | 5 | 8 | 0.8 | fuse for each branch | pass |
| W11F | Each feed of the shared 24 V bar, lines 112 and 139 | 24.2 | 9.0 | 12 AWG | 20 | 15 | 2 | 0.9 | two diodes in a row for each supply, then the fuse with a lamp; one feed carries the whole bar | pass |
| W12 | Dosing machine, 24 V | 24.2 | 9.8 | 10 AWG | 30 | 15 | 3 | 1.0 | fuse | pass |
| W13 | Refrigerator, 24 V | 24.2 | 5.0 | 12 AWG | 20 | 10 | 4 | 1.0 | fuse | pass |
| W14 | Frost heaters of the dirty tanks, 48 V, one per half (2 off) | 51.2 | 2.1 | 14 AWG | 15 | 10 | 5 | 0.4 | fuse and thermostat | pass |
| W15 | Truck charging lead, 12 V | 12.2 | 33.2 | 4 AWG | 85 | 60 | 9 | 4.9 | fuse at the truck battery and at the charger | pass |
| W16 | Shore inlet to main breaker | 120 | 24.0 | 10 AWG | 30 | 30 | 7.5 | 1.2 | two-pole breaker, surge and miswiring guard, contactor in the red-switch loop | pass |
| W17 | Shore to each inverter (2 off) | 120 | 24.0 | 10 AWG | 30 | 30 | 1 | 0.2 | breaker | pass |
| W18 | Inverter to its panel (2 off) | 120 | 20.0 | 10 AWG | 30 | 30 | 1.5 | 0.2 | breaker, then own/other switch that also switches the neutral | pass |
| W19 | Room mini-split; garden mini-split | 120 | 15.4 | 12 AWG | 20 | 20 | 5 | 0.8 | breaker; in the box at the rear wall 5 mA switches for unit and warm tray, switch at the machine | pass |
| W20 | Hob | 120 | 15.0 | 12 AWG | 20 | 20 | 2 | 0.3 | ground-fault breaker | pass |
| W21 | Water heater; exchanger's frost heater | 120 | 8.3 | 14 AWG | 15 | 15 | 4 | 0.6 | ground-fault breaker | pass |
| W22 | Sockets, rooms and kitchen | 120 | 12.0 | 12 AWG | 20 | 20 | 7 | 0.9 | ground-fault and arc-fault breaker | pass |

## Battery short circuit, kA

| One pack's resistance | At one pack, from its half | At one half's bus | If the halves were joined | A from each pack: bus short | converter short | far end of a lamp cable |
| --- | --- | --- | --- | --- | --- | --- |
| 7 mohm | 12.2 | 11.7 | 23.3 | 3887 | 1355 | 284 |
| 20 mohm | 5.1 | 6.2 | 12.3 | 2057 | 1034 | 267 |
| 60 mohm | 1.8 | 2.5 | 5.0 | 840 | 598 | 225 |

## Battery

- nominal_kwh: 30.7
- usable_kwh: 24.1
- days_full: 0.8
- days_winter: 2.1
- saver_hours_at_8: 72.3
- essential_w: 128.2
- essential_a_w: 52.3
- essential_b_w: 75.9
- hours_a_12_to_5pct: 18.5
- hours_b_12_to_5pct: 12.8
- hours_b_with_95w_frost: 5.7
- power electronics and wiring: 157.8 kg against 116 kg budgeted; this size adds 0 kg of battery

## Settings and shared limits

- 30 A post, both inverters: 24 A, pass
- 30 A post, one inverter: 24 A, pass
- 20 A outlet, post or truck: 16 A, pass
- 15 A outlet, post or truck: 12 A, pass
- charge per pack, A, with truck: 22 A
- charge per pack, B: 14 A
- charge per pack, one pack lost in A, its sun off: 16 A
- charge per pack, one pack lost in B: 22 A
- charge per pack, one pack lost in A, nothing switched off: 33 A
- charge into the floor battery's half A, with truck: 66 A of 69
- charge into the floor battery's half B: 43 A of 69
- one battery half lost, one inverter off: 106 A, with 25% 133 A on a 150 A fuse; both inverters would be 164 A

## Locker

- one_inverter_mm: (517, 818)
- two_inverters_mm: (894, 818)
- two_above_each_other_mm: (517, 1496)
- all_equipment_mm: (1194, 1048, 268)
- one_fits: True
- two_fit: False
- two_stacked_fit: False
- flow_l_s: {5: 70.60441091767154, 10: 35.30220545883577}
- inverter_w_at_rise: {0: 2040.0, 5: 1940.0, 10: 1840.0, 15: 1740.0}

## Weight, kg

| Line | Budget | This design |
| --- | --- | --- |
| Two inverter/chargers, 19 kg each (S) | 32 | 38.0 |
| Two solar controllers (S) | 0 | 2.5 |
| Truck charger (S) | 5 | 1.8 |
| Fuses, breakers, buses, solar shutdown | 14 | 15.0 |
| Relays and contactors of sheets E1 to E10 | 0 | 30.5 |
| Four charge meters with shunts, earth-fault switch | 0 | 2.4 |
| Two house panels and own/other switches | 5 | 6.0 |
| Bus and truck cables, from the schedule | 6 | 7.5 |
| Two 48 to 24 V converters (S), one 24 to 12 V | 4 | 3.3 |
| Solar cables, from the schedule | 8 | 3.5 |
| House wiring | 18 | 18.0 |
| Sockets, boxes, bonding | 10 | 10.0 |
| Shore cord and surge guard | 6 | 7.5 |
| Rack | 8 | 8.0 |
| Signal wires for the control program | 0 | 1.4 |
| Garden's water out: selector, clock, button, tape unit, wires, box | 0 | 0.9 |
| Larger filling converters, step contacts, tilt alarm | 0 | 1.6 |

## 72 hours without sun, from full. Energy saver mode

Base load 10.5 kWh/day before the climate machines and frost.

| City | Heat from | Average January kWh in 72 h | Worst | November to March, each half alone: new | aged to 80% | eight packs | January: new | January: aged | January: new, 10% lost to cold | January: aged, 10% lost to cold | Worst hours new | Worst hours aged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Denver | mini-split | 45 | 64 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 11 | 9 |
| Denver | backup heater | 39 | 54 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 27 | 21 |
| Denver | backup heater, warm tanks | 38 | 55 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 27 | 21 |
| Minneapolis | mini-split | 57 | 83 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 8 | 7 |
| Minneapolis | backup heater | 41 | 64 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 23 | 18 |
| Minneapolis | backup heater, warm tanks | 39 | 64 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 23 | 18 |
| Seattle | mini-split | 37 | 54 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 17 | 14 |
| Seattle | backup heater | 37 | 53 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 28 | 22 |
| Seattle | backup heater, warm tanks | 37 | 54 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 28 | 22 |
| Phoenix | mini-split | 36 | 75 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 20 | 14 |
| Phoenix | backup heater | 39 | 78 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 19 | 14 |
| Phoenix | backup heater, warm tanks | 40 | 79 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 19 | 14 |
| Atlanta | mini-split | 38 | 62 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 23 | 16 |
| Atlanta | backup heater | 39 | 65 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 23 | 17 |
| Atlanta | backup heater, warm tanks | 39 | 66 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 23 | 17 |

## 72 hours without sun, from full. Strict saver: no hot shower, no drying or cooling machine, little internet

Base load 5.8 kWh/day before the climate machines and frost.

| City | Heat from | Average January kWh in 72 h | Worst | November to March, each half alone: new | aged to 80% | eight packs | January: new | January: aged | January: new, 10% lost to cold | January: aged, 10% lost to cold | Worst hours new | Worst hours aged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Denver | mini-split | 34 | 56 | 15% | 3% | 51% | 1% | 0% | 0% | 0% | 12 | 10 |
| Denver | backup heater | 20 | 25 | 99% | 69% | 100% | 96% | 35% | 80% | 0% | 69 | 55 |
| Denver | backup heater, warm tanks | 19 | 21 | 100% | 74% | 100% | 100% | 39% | 100% | 0% | 82 | 65 |
| Minneapolis | mini-split | 47 | 76 | 5% | 0% | 22% | 0% | 0% | 0% | 0% | 9 | 7 |
| Minneapolis | backup heater | 23 | 29 | 87% | 42% | 100% | 65% | 12% | 40% | 0% | 58 | 46 |
| Minneapolis | backup heater, warm tanks | 20 | 23 | 100% | 48% | 100% | 100% | 15% | 87% | 0% | 76 | 60 |
| Seattle | mini-split | 24 | 45 | 41% | 7% | 89% | 17% | 5% | 11% | 0% | 21 | 15 |
| Seattle | backup heater | 18 | 22 | 100% | 98% | 100% | 100% | 95% | 98% | 10% | 79 | 62 |
| Seattle | backup heater, warm tanks | 18 | 20 | 100% | 99% | 100% | 100% | 95% | 100% | 0% | 86 | 69 |
| Phoenix | mini-split | 19 | 22 | 100% | 90% | 100% | 98% | 66% | 86% | 0% | 67 | 52 |
| Phoenix | backup heater | 18 | 20 | 100% | 100% | 100% | 100% | 100% | 100% | 5% | 88 | 70 |
| Phoenix | backup heater, warm tanks | 18 | 20 | 100% | 100% | 100% | 100% | 100% | 100% | 0% | 85 | 68 |
| Atlanta | mini-split | 23 | 36 | 72% | 41% | 95% | 41% | 13% | 28% | 0% | 27 | 21 |
| Atlanta | backup heater | 18 | 21 | 100% | 98% | 100% | 100% | 88% | 100% | 0% | 84 | 67 |
| Atlanta | backup heater, warm tanks | 19 | 20 | 100% | 98% | 100% | 100% | 91% | 100% | 0% | 87 | 69 |

## Three years of weather

| Battery / extra shelves | Added kg, shelves not counted | City | Months full, half, rest, winter | Solar / load kWh/day | Crop light delivered, % of full growing | Lamp hours cut | Outside power kWh/year (days) | Solar thrown away kWh/day |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 30.7 kWh / 0 m2 | 0 | Denver | 0, 0, 0, 12 | 9.9 / 12.6 | 5% | 69.5% | 866 (245) | 0.9 |
| 30.7 kWh / 0 m2 | 0 | Minneapolis | 0, 0, 0, 12 | 7.7 / 14.3 | 4% | 78.4% | 2035 (327) | 0.4 |
| 30.7 kWh / 0 m2 | 0 | Seattle | 0, 0, 0, 12 | 7.3 / 12.0 | 4% | 79.4% | 1478 (323) | 0.8 |
| 30.7 kWh / 0 m2 | 0 | Phoenix | 0, 0, 0, 12 | 11.8 / 14.7 | 4% | 74.9% | 862 (308) | 0.7 |
| 30.7 kWh / 0 m2 | 0 | Atlanta | 0, 0, 0, 12 | 9.1 / 13.8 | 4% | 74.7% | 1365 (344) | 0.3 |
| 23.6 kWh / 0 m2 | another battery | Denver | 0, 0, 0, 12 | 9.9 / 12.6 | 6% | 67.4% | 891 (259) | 0.9 |
| 23.6 kWh / 0 m2 | another battery | Minneapolis | 0, 0, 0, 12 | 7.7 / 14.3 | 4% | 77.1% | 2055 (332) | 0.4 |
| 23.6 kWh / 0 m2 | another battery | Seattle | 0, 0, 0, 12 | 7.3 / 12.0 | 4% | 78.0% | 1497 (334) | 0.8 |
| 23.6 kWh / 0 m2 | another battery | Phoenix | 0, 0, 0, 12 | 11.8 / 14.7 | 5% | 72.3% | 889 (315) | 0.7 |
| 23.6 kWh / 0 m2 | another battery | Atlanta | 0, 0, 0, 12 | 9.1 / 13.8 | 5% | 73.3% | 1390 (348) | 0.4 |
| 25.6 kWh / 0 m2 | -53 | Denver | 0, 0, 0, 12 | 9.9 / 12.6 | 5% | 68.1% | 882 (253) | 0.9 |
| 25.6 kWh / 0 m2 | -53 | Minneapolis | 0, 0, 0, 12 | 7.7 / 14.3 | 4% | 77.6% | 2048 (330) | 0.4 |
| 25.6 kWh / 0 m2 | -53 | Seattle | 0, 0, 0, 12 | 7.3 / 12.0 | 4% | 78.6% | 1490 (330) | 0.8 |
| 25.6 kWh / 0 m2 | -53 | Phoenix | 0, 0, 0, 12 | 11.8 / 14.7 | 5% | 73.1% | 880 (313) | 0.7 |
| 25.6 kWh / 0 m2 | -53 | Atlanta | 0, 0, 0, 12 | 9.1 / 13.8 | 5% | 73.8% | 1382 (346) | 0.4 |
| 41.0 kWh / 0 m2 | 105 | Denver | 0, 0, 0, 12 | 9.9 / 12.6 | 5% | 70.9% | 845 (237) | 0.9 |
| 41.0 kWh / 0 m2 | 105 | Minneapolis | 0, 0, 0, 12 | 7.7 / 14.3 | 4% | 79.3% | 2017 (321) | 0.4 |
| 41.0 kWh / 0 m2 | 105 | Seattle | 0, 0, 0, 12 | 7.3 / 12.0 | 3% | 80.1% | 1464 (315) | 0.8 |
| 41.0 kWh / 0 m2 | 105 | Phoenix | 0, 0, 0, 12 | 11.8 / 14.7 | 4% | 77.0% | 839 (305) | 0.7 |
| 41.0 kWh / 0 m2 | 105 | Atlanta | 0, 0, 0, 12 | 9.1 / 13.8 | 4% | 76.0% | 1341 (341) | 0.3 |
| link of 380 W between the halves | - | Denver | 0, 0, 0, 12 | 9.9 / 12.6 | 8% | 54.4% | 805 (164) | 0.3 |
| link of 380 W between the halves | - | Minneapolis | 0, 0, 0, 12 | 7.7 / 14.3 | 3% | 81.2% | 1921 (282) | 0.0 |
| link of 380 W between the halves | - | Seattle | 0, 0, 0, 12 | 7.3 / 12.0 | 5% | 71.2% | 1367 (247) | 0.2 |
| link of 380 W between the halves | - | Phoenix | 0, 0, 0, 12 | 11.8 / 14.7 | 5% | 71.9% | 767 (236) | 0.2 |
| link of 380 W between the halves | - | Atlanta | 0, 0, 0, 12 | 9.1 / 13.8 | 3% | 84.9% | 1206 (301) | 0.0 |
