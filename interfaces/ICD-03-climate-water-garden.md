# ICD-03: climate units and air with garden and water

Sources: `reports/gate-1/climate-units.md` (DEC-029), `2-moisture-heat-water.md` (DEC-007), `backup-heat-extraction.md` (DEC-017), `params/th01.yaml`. PROVISIONAL: `dark-days-and-damp.md` on `gate1/dark-days`.

## 1. Water caught by the coils, to the feed tank T-501

| Item | Climate side | Water side | State |
| --- | --- | --- | --- |
| Average | 18.1 L/day, damper shut; 12.2 to 12.3 in use | 18.1 | SIMULATED. Two averages in use, say which |
| Most | 36 L/day, 2.4 L/h | 25 L tank, overflow outdoors | Agreed |
| Quality | Filtered and lit before use, never to a tap | F-501, UV-501 | SAF-13 |
| Age | Used or drained within 24 h | Tank turns over in about 33 h at 18.1 L/day | **M-17** |
| Lifting it to the tank | A pump per coil, not listed | Not listed | **M-13** |

**If it fails:** coil drain blocked, the pan sensor stops that unit. Feed tank full, the rest runs outdoors, where it can freeze: keep it 2 m from steps.

## 2. Garden air

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Vapour from plants | About 19 L/day | SIMULATED | Garden |
| Garden set point | 22 °C, 70% humidity at most | ASSUMED | Garden asks, climate holds |
| Limit in the cold (PROVISIONAL) | 66% at 0 °C, 55% at -10, 46% at -20, 38% at -30 | SIMULATED | Climate |
| Garden to room | 15 L/s when open | SIMULATED | Climate |
| Damper outdoors | Shuts by itself below 2 °C and without power | SAF-22 | Climate |
| Lamp heat | 760 W at most | ASSUMED, `electronics/power/system.yaml` | Garden |

**If a climate unit fails:** open the garden doors, start the doorway fan (150 L/s), lamps off. The garden unit then follows the room's temperature. **If the pumps fail,** vapour and drying fall away and plants wilt.

## 3. Refrigerant in the garden

0.49 kg in a closed 4.2 m³ garden gives about 39% of the amount that can burn (climate report, limit from memory). SAF-25 allows 25% **with every fan off**. The report answers with a sensor, a fan and lamps off, and no design carries that chain. Newer answer, not reviewed: two openings of 1,000 cm² that cannot be shut, 1.8 m apart in height: **M-02**.

## 4. Air for people

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Fresh air | 15 L/s in every mode, two fans on separate supplies; 7.5 L/s with one stopped (SAF-14) | ASSUMED, `params/th01.yaml` | Climate |
| To the bed space (PROVISIONAL) | 10 of the 15 L/s | In review | Climate |
| Hood, shower fan | 95 and 25 L/s, straight outdoors; hood only with a window open | SOURCED | Climate |
| Backup heater | Never together with hood or shower fan | SAF-23 | **Nobody owns the lock, M-01** |
| Fan stopped (PROVISIONAL) | 2,500 ppm carbon dioxide after 1.2 to 1.4 h, 5,000 after 3.8 to 5.6 h | CALCULATED | Alarm: controls |

## 5. Heat between water and air

| Item | Value | Tag |
| --- | --- | --- |
| Hot water tank loss to the room | 35 W | ASSUMED |
| Frost protection of tanks | 3 °C in the tank covers | SIMULATED |
| Frost heaters | 1.4 kWh/day, January average; up to 4.0 in the coldest three days (PROVISIONAL) | SIMULATED |
| Cold water | 25 °C or less in tank and pipes; nobody has shown it for a hot July | SAF-12, open |
