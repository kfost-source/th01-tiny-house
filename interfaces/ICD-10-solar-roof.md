# ICD-10: solar roof and structure

Sources: DEC-006, `reports/gate-1/1c-roof-plan.md`, `reports/gate-1/electrical.md`, `docs/build-guide/`, hand sums in `sim/interfaces/more_sheets.py`. PROVISIONAL: `gate1/solar-safety`, `gate2/deck-shell`, plan of `gate2/interior-short`.

Shorter gooseneck: **six panels of 430 W** with four as the fallback for weight. The number changes the wiring rows, the weight, the hood outlet and the fan, so it must be fixed first (**N-11**).

## 1. Mechanical

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Panel | 2,054 x 1,093 mm, 7.3 kg, rated 2,400 Pa | SOURCED, maker's sheet | Electrical |
| With its mount | 14 kg | ASSUMED | Electrical |
| Places | Far side 3, sun side 2 ahead of the skylight, 1 crosswise at the rear. 10 mm between, 27 mm to the roof edge | CALCULATED | Layout |
| Beside them | Satellite dish 344 mm wide at the rear. The bath fan must go into a wall. **The hood outlet lies under the sixth panel** | CALCULATED | Layout, **N-11** |
| Mount | 35 mm high, open below for cooling; must also take later panels of another size | ASSUMED, **still to be designed** | Structure, **N-12** |
| Roof | 120 mm, PVC foam H45 between glass-fibre skins | ASSUMED | Shell |
| Snow 1.9 kPa | Roof 3.5 | CALCULATED, provisional | Shell |
| Person, 1 kN on 300 x 300 mm | Only on marked places, never on a panel or the skylight. Panels are cleaned **from a platform** | SAF-29 | Structure, **N-13** |

### Wind: what each mount must hold

| Case | Lift | Each panel | Panel's rated load over it |
| --- | --- | --- | --- |
| 105 km/h and 20 m/s head wind, as SAF-08 asks | 2.07 kPa | **4.7 kN** | **1.16** |
| 88 km/h (our limit) and 20 m/s head wind | 1.69 kPa | 3.8 kN | 1.42 |
| Parked, 45 m/s | 1.74 kPa | 3.9 kN | 1.38 |

CALCULATED with the roof plan's factor of 1.4 for panels, ASSUMED; air pressing from below not counted. With its milder 0.7 for the whole roof the first row would be 2.3. SAF-08 asks for 2.0. **So by the panel's own factor it misses the rule before any mount is drawn** (N-12), and it is still to be checked whether the maker's 2,400 Pa holds for lift, or is a test value. With two separate fixings and one open, the other must carry the whole share. Glue on the panel's backing alone is one fixing, not two.

## 2. Electrical

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Rows | Two panels in series, 116 V on the coldest morning, 122 V at worst. Three rows, or two with four panels. An odd panel is useless | CALCULATED, provisional | Electrical |
| Protection | Own fuse for each row. **Arc and earth-fault protection is unsolved** | open hazard | Electrical |
| Shutdown | Within 30 s: 30 V or less inside, 80 V or less at the panels | SOURCED rule, code text UNREAD | Electrical |
| Cables | In metal pipe **outside** to the power bay, none through the rooms, no holes or channels cut in a panel | Provisional | Electrical |
| Way through the wall | One sealed gland for each cable; bare foam never stays open; drip loop outside | Provisional | Shell makes the hole, electrical the gland |
| Bonding | Mounts, dish and frame joined to the frame's earth. The shell does not conduct, so each mount needs a wire | still to be drawn | Electrical, **N-12** |

## 3. Heat and water

- Hot panels warm the roof: the gap below must stay open at both ends. Foam H45 softens with heat; the roof's temperature under a panel in Phoenix is still to be worked out. **N-12**
- No screw goes through the roof skin into bare foam. Each hard point is potted, sealed, and can be looked at.
- The skylight stands on a curb of 100 mm foam, 80 mm high. Panels keep 30 mm from it, and water from the panels must not dam up against it.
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
| Skylight broken | 2 m² open. No step on the cover | Rows run on |
