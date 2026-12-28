# ICD-03: climate units and air with garden and water

**Brought up to main c2ab1f71 on 2026-12-28** (DEC-058, 061, 066, 067, 070, 071, 075). Sources: `reports/gate-3/climate-draft12.md`, `slot-and-meltwater.md`, `garden-flap.md`, `drying-duct.md`, `plumbing-three-points.md`, `tray-fit.md`, `params/th01.yaml`. Older: `reports/gate-1/climate-units.md` (DEC-029).

## 1. Water caught by the climate units

| Item | Climate side | Water side | State |
| --- | --- | --- | --- |
| Amount | Both units together up to 23 L/day | Garden unit's half fills the rear dirty tank, 63 L, in 1.9 to 2.8 days, in frost with the meltwater in 1.3 to 1.6 | CALCULATED, provisional |
| Rooms unit | Drains outdoors by its own hose on the sun side | No pump, no tank | Agreed (DEC-066) |
| Garden unit | Drains through the kitchen funnel into the rear dirty tank | Funnel, trap and tank | Agreed (DEC-066) |
| Meltwater of the outdoor units | Two warm trays at the rear wall lead it through the wall into the same tank (DEC-071) | Open while the trays are warm | **Cold test to come; until then nobody stays aboard when 3 °C or colder is measured or forecast** |
| Use | Thrown away. After a laboratory test: garden only | Feed tank T-501 stays with drinking water | SAF-13 |

**If it fails:** a blocked drain or a full tank stops **one** unit at most, by its own level contact, and only over 10 °C outdoors. Under 10 °C both units go on heating (DEC-067); up to 1 L an hour may then reach the floor. In the warm season the rear tank is emptied the same day it reaches 90%.

## 2. Garden air

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Vapour from plants | About 19 L/day | SIMULATED | Garden |
| Garden set point | 22 °C, 70% humidity at most | ASSUMED | Garden asks, climate holds |
| Drying | **By both climate units and the fresh-air exchanger, no separate dryer** (DEC-061). On at 55%, off at 52%; at most 24 minutes an hour at night. Under 0 °C outdoors both units only heat and the exchanger dries alone; the rooms unit already stops drying under 5 °C | SIMULATED | Climate |
| Limit in the cold (PROVISIONAL) | 66% at 0 °C, 55% at -10, 46% at -20, 38% at -30 | SIMULATED | Climate |
| Garden to rooms | Three fans in a flat box on the garden's front, 60 L/s by day, 30 at night, through a flap of two leaves on a rubber seat. Fans off: flap shut, about 1 cm² left (target, bench test to come) | CALCULATED | Climate |
| Way back into the garden | One slot at the foot of the front, 868 cm²; 727 stay free, at least 430 must (keep leaves and bags away) | CALCULATED | Garden keeps it free |
| Exchanger | 15 L/s; 45 while the rooms are damp, 6 to 22 h. It draws all its air from the rooms through the bath, none from the garden | SIMULATED | Climate |
| Lamp heat | 400 W at most over trays and vines; lamps off at 30 °C in the garden by two switches without software | ASSUMED | Garden |

**If a climate unit fails:** lamps off; open the garden doors and start the doorway fan **only while the leak sensor is healthy and quiet** (SAF-25, M-50). The unit that is left then follows the rooms. **If the pumps fail,** vapour and drying fall away and plants wilt.

## 3. Refrigerant

Both indoor units hang on the rear wall of the rooms, none in the garden; gas R-454B, which can burn. All screwed joints of the pipes lie outdoors (DEC-035, DEC-075). A sloping tray with fans sits under each unit: 148 L/s at the rooms unit, 118 at the garden unit, 118 and 83 with one fan dead (CALCULATED; 110 asked, so the garden's fails with one fan dead). In a one-minute leak that leaves 58% of the burnable limit in the middle of the stream, 41% with the unit's own fan off. **SAF-25 asks for 25% with every fan off and is unmet;** M-02 rests on it. The garden's feed tank stands under one of the leak fans: 47% there, 67 with a fan dead, about 250 with all of them dead. No unit is filled with gas before the gas test of step C5. What stops and what runs on a leak: [ICD-07](ICD-07-controls.md), "Refrigerant leak".

## 4. Air for people

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Fresh air | 15 L/s in every mode by the exchanger on inverter A; when it stops, the spare fan on the shared 24 V bar brings 10 L/s; with one stopped 7.5 L/s is the least allowed (SAF-14), or more is planned | ASSUMED, `params/th01.yaml` | Climate |
| Way of the fresh air (PROVISIONAL) | **Into the rooms first,** all of it. The bed fan then moves 20 L/s of room air to the bed (air page; SAF-14 asks 10, or 20 where a door can shut the bed space off) | CALCULATED, table below | Climate |
| Hood | 95 L/s, straight outdoors, only while its own flap for incoming air is proven open | SOURCED / design | Climate |
| Bath | The exchanger draws through it; no shower fan of its own. 300 cm² stay open at the bath door | CALCULATED, drying-duct.md | Climate |
| Preheater for the exchanger | 1 kW, on half B only with a 30 A post, only while air flows | CALCULATED | Climate, electrical |
| Heat | The two climate units only. No burner and no loose heater (SAF-23, DEC-058) | Design | Climate |
| Fan stopped (PROVISIONAL) | 2,500 ppm carbon dioxide after 1.2 to 1.4 h, 5,000 after 3.8 to 5.6 h | CALCULATED | Alarm: controls |

**Changed on 2026-12-25.** This sheet sent 10 of the 15 L/s straight from outdoors to the bed. In deep cold that gives 6 to 11 °C there (climate's study). Carbon dioxide at the pillow with the new way, after 8 hours, two people asleep / awake at rest, `sim/interfaces/safety_first.py`, CALCULATED from ASSUMED inputs, leaks of 0.2 per hour counted:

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

**Warmth at the pillow at -20 °C outdoors** (climate's study, provisional; a comparison of bed closures only, because today's cold rules send everybody away long before; SAF-14 asks for 16 °C):

| Bed space | °C | |
| --- | --- | --- |
| Door open | 17 | holds |
| Curtain drawn, bed fan running | 16 | holds, nothing to spare |
| Door shut, bed fan running | 15 | **misses** |
| Curtain drawn, no bed fan | 14 | **misses** |

**Nobody sleeps in the raised bed until its self-closing door is fitted and tried (SAF-14).** So in such cold the door stays open, or the curtain is drawn with the bed fan running. **Decided in SAF-14: the bed door stands open for sleeping and shuts on smoke only** (N-01, M-59).

**On battery alone at -20 °C** the first half is used up after about 6 hours from full, sooner from less (climate's study). People would have to leave in the middle of the night, so they leave before it. **In force, provisional (SYS-006, DEC-071):** nobody stays aboard when 3 °C or colder is measured or forecast before morning, until the warm trays have passed their cold test. After that test, on shore power: a forecast of 0 °C with both units, 5 °C with the rooms' unit alone (with the garden unit alone nobody sleeps there under 10 °C), and really no colder than -5 and 0, in strong wind -3; both halves at 90% at bedtime. On battery: a forecast of 10 °C or more and 95% at bedtime, with the night switch on. That switch is drawn and still to be built, so today every night on battery is refused.

## 5. Heat between water and air

| Item | Value | Tag |
| --- | --- | --- |
| Hot water tank loss to the room | 35 W | ASSUMED |
| Frost protection of the dirty tanks | One mat a half in each tank, 48 V, holds 5 to 8 °C; the second steps in under 3 | Design (DEC-071) |
| Trays and tank mats | 2.1 kWh on an average January day in Denver, 4.8 in Minneapolis | SIMULATED |
| Cold water | 25 °C or less in tank and pipes; a hot July in Phoenix passes that, and so may the pipe over the aisle in damp summers | SAF-12, unmet |
