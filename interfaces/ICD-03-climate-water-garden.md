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

**If a climate unit fails:** lamps off; open the garden doors and start the doorway fan (150 L/s) **only while the leak sensor is healthy and quiet** (SAF-25, M-50). The garden unit then follows the room's temperature. **If the pumps fail,** vapour and drying fall away and plants wilt.

## 3. Refrigerant in the garden

0.49 kg in a closed 4.2 m³ garden gives about 39% of the amount that can burn (climate report, limit from memory). SAF-25 allows 25% **with every fan off**. Two openings of 1,000 cm² that cannot be shut, 1.8 m apart in height, bring it down, but a leak in one minute still gives 46% on the floor of the rooms: SAF-25 is **not met**, **M-02**. What stops and what runs on a leak: [ICD-07](ICD-07-controls.md), "Refrigerant leak".

## 4. Air for people

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Fresh air | 15 L/s in every mode, two fans on separate supplies; with one stopped 7.5 L/s is the least allowed (SAF-14), 10 is planned (air page) | ASSUMED, `params/th01.yaml` | Climate |
| Way of the fresh air (PROVISIONAL) | **Into the rooms first,** all of it. The bed fan then moves 20 L/s of room air to the bed (air page, waiting; SAF-14 asks 10, or 20 where a door can shut the bed space off) | CALCULATED, table below | Climate |
| Hood, shower fan | 95 and 25 L/s, straight outdoors; hood only with a window open | SOURCED | Climate |
| Diesel or other spare heater | None in the design any more. Heat comes from the two climate units only | Project lead, 2026-12-25 | |
| Fan stopped (PROVISIONAL) | 2,500 ppm carbon dioxide after 1.2 to 1.4 h, 5,000 after 3.8 to 5.6 h | CALCULATED | Alarm: controls |

**Changed on 2026-12-25.** This sheet sent 10 of the 15 L/s straight from outdoors to the bed. In deep cold that gives 6 to 11 °C there (climate's study, in review). Carbon dioxide at the pillow with the new way, after 8 hours, two people asleep / awake at rest, `sim/interfaces/safety_first.py`, CALCULATED from ASSUMED inputs, leaks of 0.2 per hour counted:

| Case | Curtain | Door, 100 cm² of gap |
| --- | --- | --- |
| Both fans, bed fan moves 10 L/s of room air | 970 / 1,230 | 1,480 / 2,000 |
| Both fans, bed fan moves 20 L/s of room air | 950 / 1,200 | 1,170 / 1,540 |
| One fan stopped, bed fan moves 10 L/s of room air | 1,300 / 1,730 | 1,810 / 2,490 |
| One fan stopped, bed fan moves 20 L/s of room air | 1,280 / 1,690 | 1,500 / 2,030 |
| Both fans, bed fan stopped | 1,000 / 1,280 | 8,770 / 12,830 |

**Reading it,** against 1,500 ppm, and 1,800 with one fan stopped, the bed fan included:

- **Curtain:** passes for sleepers on these inputs. For people awake with one fresh-air fan stopped there is no margin: without leaks in the body it is about 2,000, with half the exchange of air through the curtain or half the leaks about 1,800 to 1,850. The sum assumes 0.5 m² of gap and a bed place 2 K warmer. With a gap of only 0.05 m² the bed fan's stop gives about 2,500: the gap must stay large.
- **Shut door:** 10 L/s fails as soon as one fresh-air fan stops. 20 L/s passes only for sleepers. **When the bed fan itself stops no door passes,** and a bigger fan does not help (FM-C31). It needs a second way for air, or a door that is not kept shut while people sleep.
- **Defrosting:** the exchanger may stop for 47 of 51 minutes below -30 °C. Room air moved by the bed fan thins nothing then: about 2,700 ppm after a night behind the curtain. So 15 L/s of outdoor air, 7.5 at the least, must come in during those hours too. **No design does that yet.**

**Warmth at the pillow at -20 °C outdoors** (climate's study, in review; SAF-14 asks for 16 °C):

| Bed space | °C | |
| --- | --- | --- |
| Door open | 17 | holds |
| Curtain drawn, bed fan running | 16 | holds, nothing to spare |
| Door shut, bed fan running | 15 | **misses** |
| Curtain drawn, no bed fan | 14 | **misses** |

So in such cold the door stays open, or the curtain is drawn with the bed fan running. **Decided in SAF-14: the bed door stands open for sleeping and shuts on smoke only** (N-01, M-59).

**On battery alone at -20 °C** the first half is used up after about 6 hours from full, sooner from less (climate's study, in review). People would have to leave in the middle of the night, so they leave before it. **In force, SYS-006, provisional:** on battery nobody sleeps there with a forecast low under 10 °C until the big loads are locked off at night by wire; on shore power under -15 °C with both units, -5 °C with the room unit alone, and only with 90% in both halves at bedtime.

## 5. Heat between water and air

| Item | Value | Tag |
| --- | --- | --- |
| Hot water tank loss to the room | 35 W | ASSUMED |
| Frost protection of tanks | 3 °C in the tank covers | SIMULATED |
| Frost heaters | 1.4 kWh/day, January average; up to 4.0 in the coldest three days (PROVISIONAL) | SIMULATED |
| Cold water | 25 °C or less in tank and pipes; nobody has shown it for a hot July | SAF-12, open |
