<!-- written by size.py --sweep, do not edit -->
# Result tables

## Solar strings

| String | Controller | W | Coldest open voltage, with 5% tolerance | Limit V | Hot working V | Short-circuit A | Limit A | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| roof 3 | 250/60 | 1290 | 174 / 183 | 250 | 99 | 10.7 | 35 | pass |
| roof 2 | 150/35 | 860 | 116 / 122 | 150 | 66 | 10.7 | 35 | pass |
| ground A | 150/35 | 1720 | 116 / 122 | 150 | 66 | 21.5 | 35 | pass |
| ground B | 150/35 | 1720 | 116 / 122 | 150 | 66 | 21.5 | 35 | pass |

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
| W05 | Roof 3 controller to bus | 51.2 | 26.0 | 4 AWG | 85 | 70 | 0.8 | 0.1 | DC breaker | pass |
| W06 | 150/35 controllers to bus (3 off) | 51.2 | 35.0 | 6 AWG | 65 | 45 | 0.8 | 0.2 | DC breaker | pass |
| W07 | Roof strings to controllers (2 off) | 84 | 13.4 | 8 AWG | 50 | 20 | 6 | 0.5 | shutdown unit at each panel, two-pole switch; the panels cannot overload the wire | pass |
| W08 | Ground leads (2 off), with plugs | 84 | 26.9 | 8 AWG | 50 | 40 | 15 | 2.4 | two-pole DC breaker at the house inlet, opened by the red switch too | pass |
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
- power electronics and wiring: 164.2 kg against 116 kg budgeted; this size adds 0 kg of battery and panels

## Settings and shared limits

- 30 A post, both inverters: 24 A, pass
- 30 A post, one inverter: 24 A, pass
- 20 A outlet, post or truck: 16 A, pass
- 15 A outlet, post or truck: 12 A, pass
- charge per pack, A, with truck: 30 A
- charge per pack, B: 30 A
- charge per pack, one half lost, one ground group and one charger off: 36 A
- charge per pack, one pack lost in A, its ground group off: 28 A
- charge per pack, one pack lost in B, its ground group off: 28 A
- charge per pack, one pack lost in A, nothing switched off: 45 A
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
| Four solar controllers (S) | 0 | 6.8 |
| Truck charger (S) | 5 | 1.8 |
| Fuses, breakers, buses, solar shutdown | 14 | 15.0 |
| Relays and contactors of sheets E1 to E9 | 0 | 29.5 |
| Four charge meters with shunts, earth-fault switch | 0 | 2.4 |
| Two house panels and own/other switches | 5 | 6.0 |
| Bus and truck cables, from the schedule | 6 | 8.2 |
| Two 48 to 24 V converters (S), one 24 to 12 V | 4 | 3.3 |
| Solar cables, from the schedule | 8 | 9.8 |
| House wiring | 18 | 18.0 |
| Sockets, boxes, bonding | 10 | 10.0 |
| Shore cord and surge guard | 6 | 7.5 |
| Rack | 8 | 8.0 |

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

| Battery / ground panels / extra shelves | Added kg, shelves not counted | City | Months full, half, rest, winter | Solar / load kWh/day | Crop light delivered, % of full growing | Lamp hours cut | Outside power kWh/year (days) | Solar thrown away kWh/day |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 30.7 kWh / 8 / 0 m2 | 0 | Denver | 8, 1, 1, 2 | 22.9 / 21.3 | 69% | 12.1% | 253 (70) | 2.5 |
| 30.7 kWh / 8 / 0 m2 | 0 | Minneapolis | 0, 2, 6, 4 | 18.0 / 17.6 | 26% | 19.6% | 911 (136) | 3.0 |
| 30.7 kWh / 8 / 0 m2 | 0 | Seattle | 0, 4, 2, 6 | 16.6 / 15.6 | 28% | 23.3% | 524 (138) | 2.8 |
| 30.7 kWh / 8 / 0 m2 | 0 | Phoenix | 5, 5, 2, 0 | 26.4 / 23.9 | 68% | 9.3% | 93 (45) | 2.6 |
| 30.7 kWh / 8 / 0 m2 | 0 | Atlanta | 0, 3, 8, 1 | 20.4 / 18.7 | 30% | 20.7% | 304 (93) | 2.7 |
| 25.6 kWh / 8 / 0 m2 | -53 | Denver | 8, 1, 1, 2 | 22.9 / 21.3 | 69% | 13.2% | 298 (83) | 2.8 |
| 25.6 kWh / 8 / 0 m2 | -53 | Minneapolis | 0, 2, 6, 4 | 18.0 / 17.6 | 25% | 20.9% | 956 (146) | 3.2 |
| 25.6 kWh / 8 / 0 m2 | -53 | Seattle | 0, 4, 2, 6 | 16.6 / 15.6 | 28% | 23.8% | 562 (149) | 2.9 |
| 25.6 kWh / 8 / 0 m2 | -53 | Phoenix | 5, 5, 2, 0 | 26.4 / 23.9 | 67% | 10.0% | 121 (55) | 2.8 |
| 25.6 kWh / 8 / 0 m2 | -53 | Atlanta | 0, 3, 8, 1 | 20.4 / 18.7 | 30% | 21.8% | 370 (110) | 3.0 |
| 41.0 kWh / 8 / 0 m2 | 105 | Denver | 8, 1, 1, 2 | 22.9 / 21.3 | 71% | 10.2% | 199 (55) | 2.2 |
| 41.0 kWh / 8 / 0 m2 | 105 | Minneapolis | 0, 2, 6, 4 | 18.0 / 17.6 | 26% | 17.8% | 852 (121) | 2.8 |
| 41.0 kWh / 8 / 0 m2 | 105 | Seattle | 0, 4, 2, 6 | 16.6 / 15.6 | 28% | 22.4% | 478 (126) | 2.6 |
| 41.0 kWh / 8 / 0 m2 | 105 | Phoenix | 5, 5, 2, 0 | 26.4 / 23.9 | 68% | 8.2% | 57 (28) | 2.4 |
| 41.0 kWh / 8 / 0 m2 | 105 | Atlanta | 0, 3, 8, 1 | 20.4 / 18.7 | 31% | 18.8% | 212 (67) | 2.4 |
| 30.7 kWh / 12 / 0 m2 | 69 | Denver | 10, 1, 1, 0 | 30.3 / 23.0 | 85% | 8.1% | 177 (47) | 7.5 |
| 30.7 kWh / 12 / 0 m2 | 69 | Minneapolis | 3, 5, 1, 3 | 23.8 / 22.0 | 48% | 21.3% | 846 (152) | 4.7 |
| 30.7 kWh / 12 / 0 m2 | 69 | Seattle | 4, 2, 2, 4 | 21.8 / 19.3 | 45% | 21.0% | 419 (130) | 4.2 |
| 30.7 kWh / 12 / 0 m2 | 69 | Phoenix | 11, 1, 0, 0 | 34.7 / 27.0 | 92% | 6.2% | 77 (26) | 7.4 |
| 30.7 kWh / 12 / 0 m2 | 69 | Atlanta | 3, 9, 0, 0 | 26.8 / 24.6 | 57% | 25.5% | 569 (154) | 4.9 |
| 41.0 kWh / 12 / 0 m2 | 175 | Denver | 10, 1, 1, 0 | 30.3 / 23.0 | 86% | 6.4% | 115 (31) | 7.2 |
| 41.0 kWh / 12 / 0 m2 | 175 | Minneapolis | 3, 5, 1, 3 | 23.8 / 22.0 | 49% | 19.5% | 744 (129) | 4.3 |
| 41.0 kWh / 12 / 0 m2 | 175 | Seattle | 4, 2, 2, 4 | 21.8 / 19.3 | 45% | 19.8% | 346 (107) | 3.9 |
| 41.0 kWh / 12 / 0 m2 | 175 | Phoenix | 11, 1, 0, 0 | 34.7 / 27.0 | 93% | 5.2% | 50 (16) | 7.2 |
| 41.0 kWh / 12 / 0 m2 | 175 | Atlanta | 3, 9, 0, 0 | 26.8 / 24.6 | 58% | 24.1% | 433 (126) | 4.4 |
| 30.7 kWh / 16 / 0 m2 | 138 | Denver | 12, 0, 0, 0 | 37.6 / 24.0 | 94% | 7.3% | 148 (38) | 13.5 |
| 30.7 kWh / 16 / 0 m2 | 138 | Minneapolis | 8, 1, 1, 2 | 29.6 / 25.4 | 63% | 21.2% | 780 (152) | 7.1 |
| 30.7 kWh / 16 / 0 m2 | 138 | Seattle | 6, 2, 1, 3 | 27.1 / 21.5 | 57% | 19.0% | 356 (115) | 7.0 |
| 30.7 kWh / 16 / 0 m2 | 138 | Phoenix | 12, 0, 0, 0 | 43.0 / 27.5 | 97% | 3.4% | 52 (15) | 14.6 |
| 30.7 kWh / 16 / 0 m2 | 138 | Atlanta | 11, 1, 0, 0 | 33.2 / 28.8 | 76% | 25.7% | 670 (167) | 7.8 |
| 30.7 kWh / 12 / 2 m2 | 69 | Denver | 9, 1, 0, 2 | 30.3 / 26.4 | 95% | 10.9% | 204 (56) | 4.8 |
| 30.7 kWh / 12 / 2 m2 | 69 | Minneapolis | 1, 4, 3, 4 | 23.8 / 23.7 | 48% | 23.5% | 836 (149) | 3.8 |
| 30.7 kWh / 12 / 2 m2 | 69 | Seattle | 3, 2, 1, 6 | 21.8 / 21.6 | 47% | 27.2% | 440 (146) | 3.2 |
| 30.7 kWh / 12 / 2 m2 | 69 | Phoenix | 8, 3, 1, 0 | 34.7 / 30.4 | 102% | 8.1% | 83 (31) | 4.5 |
| 30.7 kWh / 12 / 2 m2 | 69 | Atlanta | 0, 3, 9, 0 | 26.8 / 24.0 | 50% | 19.2% | 290 (95) | 4.5 |
| 41.0 kWh / 16 / 2 m2 | 244 | Denver | 10, 2, 0, 0 | 37.6 / 28.3 | 111% | 7.5% | 102 (32) | 9.4 |
| 41.0 kWh / 16 / 2 m2 | 244 | Minneapolis | 4, 4, 1, 3 | 29.6 / 27.0 | 66% | 20.2% | 644 (131) | 5.7 |
| 41.0 kWh / 16 / 2 m2 | 244 | Seattle | 5, 1, 2, 4 | 27.1 / 24.1 | 62% | 20.8% | 280 (98) | 5.0 |
| 41.0 kWh / 16 / 2 m2 | 244 | Phoenix | 12, 0, 0, 0 | 43.0 / 32.5 | 120% | 4.7% | 47 (18) | 9.9 |
| 41.0 kWh / 16 / 2 m2 | 244 | Atlanta | 4, 8, 0, 0 | 33.2 / 30.1 | 78% | 22.7% | 390 (119) | 6.1 |
| ground panels on dry days only | - | Denver | 1, 8, 1, 2 | 20.8 / 18.7 | 49% | 15.0% | 366 (91) | 3.4 |
| ground panels on dry days only | - | Minneapolis | 0, 0, 0, 12 | 8.9 / 14.3 | 6% | 64.1% | 1886 (280) | 0.7 |
| ground panels on dry days only | - | Seattle | 0, 0, 0, 12 | 6.6 / 12.0 | 4% | 76.7% | 1542 (307) | 0.3 |
| ground panels on dry days only | - | Phoenix | 2, 8, 2, 0 | 25.5 / 22.7 | 59% | 11.1% | 161 (53) | 3.1 |
| ground panels on dry days only | - | Atlanta | 0, 0, 0, 12 | 9.4 / 13.8 | 5% | 71.3% | 1305 (292) | 0.4 |
| link of 380 W between the halves | - | Denver | 8, 1, 1, 2 | 22.9 / 21.3 | 70% | 12.0% | 171 (50) | 2.2 |
| link of 380 W between the halves | - | Minneapolis | 0, 2, 6, 4 | 18.0 / 17.6 | 25% | 21.9% | 806 (114) | 2.8 |
| link of 380 W between the halves | - | Seattle | 0, 4, 2, 6 | 16.6 / 15.6 | 28% | 23.8% | 495 (121) | 2.7 |
| link of 380 W between the halves | - | Phoenix | 5, 5, 2, 0 | 26.4 / 23.9 | 68% | 8.5% | 79 (27) | 2.5 |
| link of 380 W between the halves | - | Atlanta | 0, 3, 8, 1 | 20.4 / 18.7 | 30% | 20.8% | 272 (78) | 2.6 |
| both | - | Denver | 1, 8, 1, 2 | 20.8 / 18.7 | 49% | 15.2% | 298 (68) | 3.1 |
| both | - | Minneapolis | 0, 0, 0, 12 | 8.9 / 14.3 | 5% | 68.6% | 1824 (248) | 0.6 |
| both | - | Seattle | 0, 0, 0, 12 | 6.6 / 12.0 | 4% | 78.5% | 1509 (267) | 0.2 |
| both | - | Phoenix | 2, 8, 2, 0 | 25.5 / 22.7 | 59% | 10.1% | 148 (36) | 2.9 |
| both | - | Atlanta | 0, 0, 0, 12 | 9.4 / 13.8 | 4% | 74.0% | 1272 (267) | 0.3 |
