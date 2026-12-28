# ICD-10: solar roof and structure

**Brought up to main c2ab1f71 on 2026-12-28.** Sources: DEC-040 (six panels), DEC-044, DEC-048, `reports/gate-2/roof-panel-mounts.md`, `reports/gate-3/wiring-plans.md`, older hand sums in `sim/interfaces/more_sheets.py`.

**Six panels of 430 W, 2.58 kW** (N-11 is settled). The eight ground panels ride along as cargo; nobody connects them on any ground (DEC-039).

## 1. Mechanical

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Panel | 2,054 x 1,093 mm, 7.3 kg, rated 2,400 Pa | SOURCED, maker's sheet | Electrical |
| With its mount | About 14 kg, 85 for all six | CALCULATED | Electrical |
| Places | Far side 3, sun side 2 ahead of the skylight, 1 crosswise at the rear. 10 mm between, 27 mm to the roof edge | CALCULATED | Layout |
| Beside them | Satellite dish 344 mm wide at the rear. The hood blows out through the wall | Design | Layout |
| Mount | 15 glass-fibre strips across each panel, part of the roof, no bolt and no hole in it; panel glued on; stainless wires over the panel as second hold (DEC-044). **By the counting figures 2.05 at the measured wind factor and 1.39 at the upper one, 1.03 and 0.70 with one inner glue line open; 2.0 asked. Unmet until pull tests** | CALCULATED | Structure, **N-12** |
| Roof | 120 mm, PVC foam H45 between glass-fibre skins | ASSUMED | Shell |
| Snow 1.9 kPa | Roof 3.5 | CALCULATED, provisional | Shell |
| Person, 1 kN on 300 x 300 mm | Only on marked places, never on a panel or the skylight. Panels are cleaned **from a platform**; the leash's anchor is an extra, tested to 22 kN | SAF-26, SAF-29 | Structure, **N-13**: whether plate and roof carry 22 kN is still to be calculated |

### Wind: what each mount must hold

*Older hand sum with a factor of 1.4, kept as the reason for the strips. The mounts page found 1.4 too low and wins.*

| Case | Lift | Each panel | Panel's rated load over it |
| --- | --- | --- | --- |
| 105 km/h and 20 m/s head wind, as SAF-08 asks | 2.07 kPa | **4.7 kN** | **1.16** |
| 88 km/h (our limit) and 20 m/s head wind | 1.69 kPa | 3.8 kN | 1.42 |
| Parked, 45 m/s | 1.74 kPa | 3.9 kN | 1.38 |

CALCULATED with the roof plan's factor of 1.4 for panels, ASSUMED; air pressing from below not counted. With its milder 0.7 for the whole roof the first row would be 2.3. SAF-08 asks for 2.0. **So by the panel's own factor, held only at its edge, it misses the rule** (N-12), and it is still to be checked whether the maker's 2,400 Pa holds for lift, or is a test value. With two separate fixings and one open, the other must carry the whole share. Glue on the panel's backing alone is one fixing, not two.

## 2. Electrical

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Rows | Two panels in series, 116 V on the coldest morning, 122 V at worst. Three rows, or two with four panels. An odd panel is useless | CALCULATED, provisional | Electrical |
| Protection | Own fuse for each row. **Arc and earth-fault protection is unsolved** | open hazard | Electrical |
| Shutdown | Within 30 s: 30 V or less inside, 80 V or less at the panels | SOURCED rule, code text UNREAD | Electrical |
| Cables | In metal pipe **outside** to the power bay, none through the rooms, no holes or channels cut in a panel | Provisional | Electrical |
| Way through the wall | A saddle over the roof's edge, then a box in the wall and one sealed gland for each cable, z 2,370 or lower; drip loop outside | Drawn | Shell makes the hole, electrical the gland |
| Bonding | Mounts, dish and frame joined to the frame's earth. The shell does not conduct, so each mount needs a wire | still to be drawn | Electrical, **N-12** |

## 3. Heat and water

- Hot panels warm the roof: the gap below must stay open at both ends. Foam H45 softens with heat; the roof's temperature under a panel in Phoenix is still to be worked out. **N-12**
- No screw goes through the roof skin into bare foam. Each hard point is potted, sealed, and can be looked at.
- The skylight (1.72 m²) stands on a curb of 100 mm foam, 80 mm high. Panels keep 30 mm from it, and water from the panels must not dam up against it.
- Panels cover the roof that catches rain; dirt from panels goes into any rainwater that is ever collected.

## 4. Data

Each row's voltage and current to the power controller. No sensor says that a panel is loose. The departure check asks for a look at the mounts, and **from the ground they cannot be seen**. N-12.

## When one side fails

| Fault | Roof and structure | Solar |
| --- | --- | --- |
| One fixing opens on the road | The second must hold until the next stop | Nothing notices |
| Panel tears off | Hole or torn skin, danger to others on the road | Row open: 122 V at the torn cable. The shutdown must act by itself |
| Arc or fire on the roof | Foam burns; the bed place is 1.4 m high, right below | Shutdown leaves up to 80 V. Nobody goes on the roof |
| Snow deeper than planned | Nobody can see the load (M-51) | No power on the days it is needed most |
| Leak at a gland or hard point | Wet foam, hidden | Earth fault possible |
| Skylight broken | 1.72 m² open. No step on the cover | Rows run on |
