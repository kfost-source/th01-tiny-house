# Shell joints and dew-point check

**Question:** how are wall, floor, roof, corners and window edges joined so that no inside surface gets wet, and can the floor hold the frame sideways? (SYS-005, VT-09, DEC-018)

**Answer:** foam must meet foam at every edge, with thin glued glass-fibre angles outside and inside and no metal through the foam. In the model every chosen joint then stays above the dew point of the **room** air at -10 °C outdoors. **Garden air (22 °C, 70%) still wets windows, skylight, door, wheel covers and three-way corners.** Glue alone does not hold the frame well enough; glue plus eight bolts per side at one place does, in the model. All results are SIMULATED or CALCULATED. No joint has been built or tested.

Drawings: `sim/shell-joints/details.png` and `step.png`. Heat map: `joints.png`. Full table: `joints.csv`.

## Dew point at -10 °C outdoors

Room 21 °C and 55%, dew point 11.6 °C. Glass, frames and door are judged with an open surface (0.13 m²K/W), the rest as a still corner (0.25). These values come from a software maker's help page quoting ISO 13788; the standard is UNREAD.

| Place | Chosen build | Coldest °C | To spare | Garden air | What fails |
| --- | --- | --- | --- | --- | --- |
| Wall to floor | foam to foam | 16.2 | 4.6 | dry | aluminium edges, -6.8 |
| Wall to roof | foam to foam | 17.2 | 5.6 | dry | aluminium edges, -7.1 |
| Wall corner | long wall runs through | 16.9 | 5.3 | dry | aluminium edges, -5.9 |
| Two walls and floor | as above, 3D | 12.3 | **0.7** | wet | |
| Two walls and roof | as above, 3D | 14.1 | 2.5 | wet | |
| Window edge / its corner | foam-filled glass-fibre frame, glass 30 mm deep, vacuum pane outside | 15.2 / 14.0 | 3.6 / 2.4 | wet | aluminium frame, -0.1; vacuum pane alone, 9.0 |
| Skylight edge / its corner | curb of 100 mm firm foam | 15.4 / 12.5 | 3.8 / **0.9** | wet | 40 mm curb, 10.1 at the corner |
| Door sill | two hollow seals | 13.7 | 2.0 | wet | one solid seal, 10.3 |
| Wheel cover | 40 mm PVC foam, wall's inner skin cut | 14.7 | 3.1 | wet | **the 20 mm cover in the floor plan, 8.9** |
| Inverter bay / at the floor | 50 mm foam, skins cut under it, 25 mm foam lining in the bay | 15.7 / 12.3 | 4.1 / **0.7** | dry / wet | plain 50 mm, 10.0 at the floor |
| Frame bolt | blind insert | 19.1 | 7.5 | dry | through bolt, -0.1 |
| Step over the truck | foam to foam | 19.2 | 7.6 | dry | |

- **Finer grids** move results by 0.2 °C at most. Then 0.5 to 0.8 °C is left at the three tightest places.
- **Less air movement at the glass** (0.20, a harder check): window corner 12.0 still passes, **skylight corner 10.7 fails**. With closed shades or in still air both get wet.
- **Behind tight furniture** (0.50, ASSUMED): wheel cover 11.3, floor corner 9.4 and roof corner 11.3 °C, all wet. **Cupboards, tanks and shelves need an air gap there.**
- **Garden air** needs drip gutters under glass and drier air in cold weather. This was already a condition of DEC-007.
- **Extra heat** through the panel joints: 0.96 W/K, against 15.3 with aluminium edges. Openings are not in this sum.
- **Solver check:** ISO 10211 test case 2 within 0.05 °C and 0.1% of the values COMSOL prints; plain wall exact.

## Strength of the joints

A slice across the whole house in CalculiX, no windows, both angles. The brief asks 2.0 on glued joints.

| Load | Lowest safety | Where |
| --- | --- | --- |
| Wind pulling, 45 m/s | 6.9 | roof foam at the inside corner |
| Snow, 40 lb/ft² | 3.5 | floor foam over the rail |
| 3 g on the road | 2.3 | floor foam squeezed over the rail |
| -30 °C outside, 21 °C inside | **2.0** | roof foam squeezed over the wall |
| Side wind if only these joints hold the house square | **1.4, and 83 mm of movement: fails** | floor and roof foam |

- **Cross walls must hold the house square.** By hand, the two end walls can: a 45 m/s side wind of 2.5 kPa on 8.6 x 2.7 m sends half its force to the roof, about 14 kN per end wall, 3.3 N/mm² in their skins and 0.11 N/mm² in the glue. Their openings are left out of the count.
- **Without angles** the cold case falls to 1.6, so the angles are needed.
- **The 120 mm strip between the two garden windows fails** by hand sum: 0.55, and it bows 62 mm. With PVC foam and 2 mm doublers it reaches 2.9 but still bows 24 mm (full-height strip, free ends: the severe case). A strip of 240 mm without doublers is not enough either (1.0). The new floor plan should keep windows further apart, and this wall needs a 3D model.
- **Weight** of angles and glue: 58 kg on today's body, about 73 kg on the gooseneck, against 57 kg allowed for the same edges in the wall study.

## Can the floor hold the frame sideways?

Checked on the **drawn bumper-pull frame at 4,536 kg**, its worst case. Chassis limit 1.5.

| Hold | Safety at the weak corner, 13 mm mesh | Away from it |
| --- | --- | --- |
| None | 1.05 | 1.59 |
| Glue 50 x 5 mm | **1.28** | 2.33 |
| Glue a third as stiff | 1.19 | 2.00 |
| Glue 80 x 3 mm | 1.38 | 2.61 |
| Glue 50 x 5 mm and 4 bolts | 1.51 | 2.33 |
| **Glue 50 x 5 mm and 8 bolts** | **1.67** | 2.33 |
| Rigid | 2.05 | |

- The bolts are M8 in potted blind inserts, all within 100 mm of the end of the tongue leg, on each rail. They are the one fixed point; everything else may slide on the glue. At the far end the metal then shrinks 2.4 mm more than the floor, and the glue keeps 2.6.
- The stress at this corner still rises with a finer mesh, so 1.67 is a comparison, not a proven margin. Bolt stiffness (5 kN/mm) and glue stiffness are ASSUMED.
- The floor panel itself is strong enough at 5,670 kg: shear 7.3, sideways bend 7 mm.
- **The gooseneck needs its own check.** Use the same idea: elastic glue, and bolts at one place where the neck meets the rail.

## Step up over the truck bed (concept only)

- Deck floor and lower front wall lap foam to foam, with angles as elsewhere. The steel neck stays outdoors, so the step is not a cold spot.
- The underside of the deck panel is about 1,761 mm above the road; the neck beams hang below it.
- By hand, the side walls would take 58 to 71% of the neck's bending. The corner is pulled with 13 to 50 N/mm² at 3 g, safety 3 or more; on rebound it is pressed, also 3 or more. A stress rise of 3 is ASSUMED.
- So: rounded corner, 2 mm doublers on both side walls (2.4 kg), **no opening within 0.5 m of the corner**. The way out of the bed area must respect that. The neck model must include the walls, or it will misjudge both.

## Proposed shared numbers (not entered; the requirements thread owns the file)

| Item | Now | Proposed |
| --- | --- | --- |
| Wheel cover, `layout/layouts.yaml` | 20 mm | 42 mm: 40 mm PVC foam and skins |
| Inverter bay partition | 30 mm foam | 50 mm, plus 25 mm lining inside the bay |
| Skylight curb | none given | 100 mm foam all round, 80 mm high |
| Angles and glue at panel edges | 57 kg in the wall study | 73 kg for the gooseneck |
| Garden windows | 120 mm apart | at least 300 mm to start from, then a 3D check (ASSUMED) |
| Furniture over wheel covers and in outer corners | tight | vented gap, 20 mm to start from (ASSUMED) |

## Review and limits

A separate reviewer made 10 findings on the first version. The largest: skylight and inverter bay passed as straight edges but **failed at their corners**. Both were rebuilt and now pass by 0.9 and 0.7 °C. Missing load cases, the window strip, the sign error in the step sums and the clash between bolts and soft glue were also put right. One finding did not hold: the rail model does carry 4,536 kg instead of 4,368. **The corrections were tested, second review still due.**

Not covered: foam and glue ageing, creep and water; vacuum pane in a deep frame; leaks of air; door sides and hinges; window fixings; fire; fatigue from the road; the 3D wall with openings. Conductivities of frame, spacer, seals and vacuum pane edge are ASSUMED. Before building: a cold-box test of a window corner, a skylight corner and a floor corner, and pull tests of glued joints and potted inserts.
