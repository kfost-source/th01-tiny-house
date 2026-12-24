# Which trailer is steadier, and can the gooseneck reach 105 km/h? (SYS-001, VT-01, VT-05, supports DEC-020)

2026-12-24. Everything here is SIMULATED from ASSUMED tyres, springs, trucks and places. Nothing is measured. **Draft: not yet reviewed by a second person.** Models, trucks, disturbances and the 5% limit are those of `reports/gate-1/gooseneck-sway.md`: a sudden lane change, a gust and a passing truck, worst of the three, behind a long-bed truck, a short-bed truck, and the short-bed truck with softer trailer springs (1.5 instead of 2.0 Hz).

## Answers

1. **The gooseneck (C) is not clearly steadier than the 8.0 m bumper-pull (E).** As planned they are about equal at both speeds. Loaded wrong, the gooseneck is more forgiving.
2. **The power locker and climate units on the front wall count**, at about 60% of their weight, but the draft layout passes at 88 km/h with them there.
3. **105 km/h looks reachable with the draft layout, for about 5 kg.** Put the locker and climate units on the lower floor, plan 20% on the hitch and never tow with less than 18%, and make the trailer springs 1.25 times the ride frequency. This changes the earlier answer, "105 km/h is not supported", which came from a mass model with more weight over the truck. It holds only for this layout and for the assumed tyres.

## 1. C against E

Swing left after three cycles, worst of the three trucks and springs, likely weight. C was run with two mass models: that of DEC-020, and that of our earlier report, which puts more shell weight over the truck.

| | E, 105 km/h | C, 105 km/h | E, 88 km/h | C, 88 km/h |
| --- | --- | --- | --- | --- |
| As planned (E 13%, C 19% on the hitch) | 1.8% | 1.9% or 4.8% | 0.4% | 0.5% or 1.3% |
| All cargo at the rear wall | 75% | 9% or 25% | 5.7% | 2.0% or 5.1% |
| Varied inputs that pass, a tenth of the cargo at the rear | 80% | 90% or 73% | 99% | 100% or 98% |

DEC-020's 99% against 79% came from the flat model alone. That leaves out the body rolling on its springs, which costs the gooseneck more (0.037 of damping ratio, E 0.010), and it put E behind a different, electric truck. `sim/towing/bumper_or_gooseneck.py`.

## 2. The front wall

Draft layout A, 5,127 kg, deck 2,450 mm. Worst of three, 17% on the hitch:

| | 88 km/h | 105 km/h |
| --- | --- | --- |
| As drawn, 152 kg on the front wall | 1.4% | 5.2% |
| The 152 kg along the lower floor | 0.8% | 2.8% |
| The 152 kg over the truck | 2.1% | 8.3% |
| As drawn, 50 kg more over the truck | 1.9% | 7.2% |

From the damping ratios: moving 152 kg from the lower floor to the wall costs 0.031, moving it over the truck 0.052. That is the 60%.

## 3. Ways to reach 105 km/h

One change at a time, draft weight, axles set for the planned share, then load slid to the rear wall until only the lowest share is left. Added weights are ASSUMED and not in the runs.

| Change | Weight | Left, worst truck |
| --- | --- | --- |
| None: 19% planned, 17% lowest | 0 | 6.5% |
| 20% planned, 19% lowest | 0 | 1.7% |
| Locker and units to the lower floor | 0 | 3.3% |
| 20% planned, 18% lowest | 0 | 3.4% |
| Three axles | about 170 kg | 3.8% |
| Tyres 15% stiffer sideways | about 25 kg | 4.0%, but no tyre data found to rely on |
| Sway control that brakes one side, 0.30 s lag | about 8 kg | 4.2% |
| Springs 1.25 times the ride frequency | about 5 kg | 4.8% |
| Axles 1.25 m apart; ball 150 mm ahead; track +100 mm; double dampers | 0 to 15 kg | 5.9 to 6.0% |

Together, 105 km/h, load slid to the lowest share. The last column is the share of 512 sets of varied inputs that passes, with normal / soft springs:

| Planned / lowest share | Draft weight | 12,500 lb | Varied inputs, draft weight |
| --- | --- | --- | --- |
| As drawn, 19 / 17% | 6.5% | 4.3% | 74 / 64% |
| As drawn, 20 / 19% | 1.7% | 1.0% | 95 / 89% |
| Locker down, 20 / 18% | 1.8% | 1.1% | 95 / 89% |
| **Locker down, 20 / 18%, stiffer springs** | **1.2%** | **0.7%** | **96 / 95%** |

The bold package also passes with all cargo at the rear wall and trailer tyres 20% softer (3.0%), and with 100 kg more over the truck (0.2%).

**The catch is the hitch limit.** The 1,191 kg limit is 21% at 12,500 lb, so the window there is 18 to 21%. All cargo at the front of the lower floor puts 1,249 kg on the hitch, and 100 kg more over the truck 1,205 kg: both over the limit. At draft weight neither is. The hitch load must be weighed after every change of loading.

**Sway control is a backup, not a reason to allow the speed.** It works on an assumed brake lag, needs working brakes and battery, and can fail unnoticed. No maker's data was found that says it suits this gooseneck.

## Proposals for DEC-020

- Stop giving "steadier" as a reason for C. Say it forgives wrong loading better.
- 88 km/h stays the limit until the layout is fixed, the tyres have side-stiffness data and this is rerun with the CAD masses.
- Design for 105: 20% planned, 18% lowest, 21% highest; locker and climate units low; trailer ride frequency 2.5 Hz (never under 1.9). Axles then about 5.97 m behind the pin. The stiffer ride must be checked against frame fatigue and the contents.

## Limits

- The draft layout is unfinished. `layout_a.csv` is a copy of concept A in `interior/masses.csv` of 2026-12-24, with the deck shortened to 2,450 mm by us: deck shell 20 kg lighter, things on it 150 mm further back.
- Tyre side stiffness is still the guess most likely to change the result. The varied inputs cover 21% less to 40% more.
- Springs, dampers and sway control were tried only with the trucks in the table. Braking in a turn was not rerun. The brakes still need their own study.

Files: `sim/towing/reach_105.py` (`layout`, `levers`, `pack`, `checks`), `bumper_or_gooseneck.py`, `results/reach_105_*`, `results/bumper_or_gooseneck.*`, `tests/test_reach_105.py`.
