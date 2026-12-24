# Wall core and shell mass (Gate 1, job 3; gaps C-03 and C-05)

Stage: Concept. 2026-12-24. Not a safety or compliance approval. Decision: `decisions/DEC-005.md`.

## 1. Question

Which wall core meets both the heat target (U 0.30 W/m²K with joints, DEC-003, SYS-005) and the shell mass budget (930 kg, SYS-001)?

## 2. Answer

Figures are for a body **2,420 mm wide**, the owner's choice (DEC-004, reported to this job on 2026-12-24; the entry itself belongs to the legal path job). The shared file says 2,420 mm since revision 3; 2,550 figures are kept where marked.

**XPS foam in the walls and floor, PVC foam in the roof, thin glass-epoxy skins.** It meets the heat target and every panel check run here, on foam sheet values. **It does not meet 930 kg.** Expected shell mass is **956 kg, range 874 to 1,078 kg** (986 kg, 904 to 1,110, at 2,550 mm) (CALCULATED from SOURCED foam data and ASSUMED skins, frames and glue).

| | Current dosing machine | Small dosing machine (DEC-002 B) |
| --- | --- | --- |
| Ready-to-tow margin with only the shell changed (all studies combined: 9.4%, see `reports/gate-1/combined.md`) | 8.7%, **fails the 10% rule** | 11.5%, passes |
| Low to high shell mass | 10.5 to 6.0% | 13.3 to 8.8% |
| Heaviest shell that keeps 10% | 898 kg | 1,026 kg |

These margins change only the shell. Every other mass is still the Gate 0 figure for the wider body.

No option studied reaches 930 kg at its expected mass. Two are slightly lighter, 942 and 949 kg, but both have weak roofs (section 5).

**The build**

| Zone | Core | Skins outside + inside | U with 20% for joints |
| --- | --- | --- | --- |
| Roof | PVC 48 kg/m³, 120 mm | 1.2 + 0.8 mm | 0.27 |
| Walls | XPS 33 kg/m³, 135 mm in two bonded boards | 1.2 + 0.8 mm | 0.29 |
| Floor | XPS 33 kg/m³, 135 mm in two bonded boards | 1.2 + 4.2 mm | 0.29 |

Inside floor area is 13.8 m² (14.6 at 2,550 mm), which is now in the shared file.

## 3. Inputs

| Input | Value | Label |
| --- | --- | --- |
| XPS Ravatherm XPS LB | 33 kg/m³, 0.034 W/mK (60 to 100 mm boards), shear 250 kPa and 8 MPa, crush 300 kPa at 10% squash, limit 75 °C, Euroclass E | SOURCED |
| PVC Divinycell H45 | 48 kg/m³, 0.028 W/mK at 20 °C, minimum shear 0.46 and 12 MPa, minimum crush 0.5 MPa | SOURCED |
| PIR Trymer 200L, 250L, 350L | 32, 40, 56 kg/m³, 0.027 W/mK, shear modulus 1.8 to 2.7 MPa | SOURCED |
| PET Gurit PET 65 and 80 | 70 and 80 kg/m³ nominal, 0.032 W/mK, Class E | SOURCED |
| Cut on typical foam strengths | x 0.80 | ASSUMED |
| Extra cut on PIR shear for foam direction | x 0.73, from another maker's sheet (Elfoam P200) | SOURCED ratio, ASSUMED to apply |
| Glass-epoxy skin | 18 GPa (15 to 22), 150 MPa, 1,900 kg/m³ | ASSUMED |
| Least skins, outside + inside | 1.2 + 0.8 mm, floor inside 2.0 mm | ASSUMED |
| Roof load | 40 lb/ft², heaviest zone of 24 CFR 3280.305, sag L/180 | SOURCED, used as a benchmark |
| Wind | 45 m/s, net factor 1.3, 1.61 kPa, sag L/180 | ASSUMED factor |
| Floor | 40 lb/ft² and L/240 (same rule); 3 g on 1.5 kPa; cross members every 1.2 m | ASSUMED spacing and shock spread |
| Small foot | 1,000 N on 50 x 50 mm, factor 1.5 on crushing | ASSUMED |
| Safety factor on skins, wrinkling, core shear | 2.0 | Brief, VT-02 |
| Not skin or core: glue, frames, finish, hard points, trim | 146 / 229 / 353 kg low, expected, high | ASSUMED |

The PIR direction cut matters. Without it PIR with glass skins drops from 1,100 to 957 kg at 120 mm, level with the choice.

## 4. Method

`wall_core.py` sets the core thickness from U, then finds the lightest skins that pass sag, skin stress, wrinkling, core shear and foot load, as one-way strips. `panel_fe.py` checks the chosen panels in CalculiX 2.24 with solid elements on two meshes. To repeat, load the toolset, then:

```text
python sim/wall-core/wall_core.py                  under 1 second, log in run.log
python sim/wall-core/wall_core.py --width 2420     the chosen width; without it, the width in the shared or frozen file
python sim/wall-core/panel_fe.py --width 2420      under 1 minute; fe_run.log is the 2,550 mm run
```

## 5. Results

A quick rule: insulation mass follows conductivity times density. PIR 1.1, XPS 1.1, PVC 1.3, PET 2.2 to 2.6.

| Option (40 lb/ft² roof) | Shell kg at 2,420 mm | At 2,550 mm | Core mm | Verdict |
| --- | --- | --- | --- | --- |
| **XPS walls and floor, PVC roof** | **956** | 986 | 120 / 135 / 135 | Chosen |
| XPS everywhere | 942 | 972 | 135 | Roof foam crushes under a knee or ladder foot; 75 °C limit under solar panels |
| PIR 40, aluminium skins | 949 | 978 | 105 | Tied on mass, 0.5 m² more floor. Roof foam crushes under the same foot (reviewer's run); 60% more heat bow; metal joints leak heat |
| PVC everywhere | 988 | 1,020 | 110 | Good fallback, 0.4 m² more floor. Long window wall sags too much at 110 mm (reviewer's run) |
| PIR 40, glass skins | 1,100 | 1,162 | 105 | Too flexible, needs thick skins |
| PET 70 / PET 80, glass skins | 1,228 / 1,305 | 1,268 / 1,347 | 125 | Too heavy |
| Timber frame, plywood, mineral wool | about 1,300 before trim | about 1,350 before trim | 89 | Too heavy, U about 0.44 |

The mass gaps between the first four are smaller than the uncertainty in frames and glue. XPS over PET is solid; XPS over PIR with aluminium is a judgment.

**CalculiX results (SIMULATED), fine mesh, body 2,420 mm wide.** Only the roof cases depend on the width; at 2,550 mm they gave 16.4 and 12.0 mm against 13.5.

| Case | Result | Limit | |
| --- | --- | --- | --- |
| Roof strip, wall strip against hand formula | sag 0.95 and 0.99 of hand | within 25% | pass |
| Roof with a 1.0 x 2.0 m skylight, no frame | 14.1 mm | 12.8 mm | **fail** |
| The same with a glass-fiber frame and cross ribs | 10.0 mm | 12.8 mm | pass |
| Long wall with a 3.0 x 1.5 m window, no frame | 23.4 mm | 15.0 mm | **fail** |
| The same with full-height framing | 14.1 mm | 15.0 mm | pass, barely |
| Small foot on the floor | 0.155 MPa | 0.24 MPa | pass, factor 1.55 |
| Knee or ladder foot on PVC roof | 0.41 MPa | 0.50 MPa | factor 1.2, use boards |
| The same on XPS roof | 0.40 MPa | 0.24 MPa | **fail** |

So framing round the skylight and the big window is required, not optional.

**What moves the mass** (expected shell; the first two are for the 110 mm roof version, 949 kg)

| Change | Effect |
| --- | --- |
| Skins must be at least 1.5 mm | +113 kg |
| Foam insulates 10% worse than its sheet | +35 kg |
| **Gypsum board over the foam, if a rule demands it** | **+270 to 360 kg; margin falls to 2.0% or 4.8%** |

## 6. The largest open risk: fire lining

The shell mass above holds **no fire lining**. Gypsum board would add 270 to 360 kg, so it is carried as a risk, not in the baseline.

| Path | What it asks of foam | Effect here |
| --- | --- | --- |
| NFPA 1192, recommended by the legal path study | Foam may not be the exposed inside surface; that surface needs a flame spread index of 200 or less. Clause 6.3.1, from 2021-cycle committee papers; the 2015 and 2026 editions are UNREAD | No gypsum board seems to be needed. The inside skin with its final coating must be tested |
| Federal manufactured-home rule, 24 CFR 3280.208 | Foam in wall and ceiling cavities behind 5/16 in gypsum board or an equivalent, or full-scale fire tests; foam flame spread 75 and smoke 450 or less | Binds only if the house counts as a manufactured home. Read only through a page reader |
| Residential code R316.4 | A thermal barrier | Matters if the house is ever approved as a dwelling |

The first and third rows come from the legal path study (branch `compliance/legal-path`, `reports/gate-1/legal-path.md`), and the author of this report did not read those texts. The owner has not yet settled the legal path.

**Foam ratings against 75 and 450.** Neither chosen foam has a US rating on the sheet used here.

| Foam | Flame spread / smoke, ASTM E84 or UL 723 |
| --- | --- |
| XPS Ravatherm LB (chosen) | **Not on the sheet**, only Euroclass E. A comparable US product, DuPont Panel Core XPS, lists 25 / 450 or less |
| PVC Divinycell H45 (chosen) | **Not on the sheet** |
| PIR Trymer 200L, 250L, 350L | 25 / 450, 130, 450, up to 4 in thick; the 105 mm core is just over that |
| PET Gurit | Not on the sheet, only Class E |

Meeting a rule does not show that people have time to get out. Still open: review by a fire engineer; a light barrier tested to NFPA 275, at least at the kitchen, battery bay, bed and exit routes, whose mass is not in this estimate; and ratings from the two foam makers.

## 7. Checks, including the ones that failed

- First CalculiX run disagreed with the hand formula by up to 58%. Cause: a script error that gave roof and wall the floor's thicknesses. Fixed; now within 7%.
- The hand formula for a small foot read 1.3 to 1.6 low against CalculiX. The sizing now carries a factor of 1.65.
- Sag, skin stress and shear change under 9% between meshes; sag under 0.5%. Stress within 100 mm of the sharp hole corner is left out.
- An independent reviewer reproduced the core thicknesses, foam data, areas, mass sum and margins, and made 10 findings. The largest: no fire lining, no safety factor on the floor foot load, and no check of the big window or of a person on the roof. These raised the shell from 945 to 986 kg at 2,550 mm. Not re-reviewed after the fixes.

## 8. What this does not cover

Glue strength, road fatigue, creep under long snow, heat bow with wind (4.7 mm on walls, so the window wall would go over its limit if both are added), racking, tie-down, corner stress at openings, board end joints (boards are 2.4 to 2.6 m long, the wall is 2.7 m), point loads such as the dosing machine, cold bridges (20% is an allowance, not a result), smoke, and moisture. Foam data are at 10 to 24 °C.

## 9. Parameter changes, made in revision 3 of `params/th01.yaml`

To repeat the tables above, set `TH01_PARAMS` to `reports/gate-0/params-gate0.yaml`.

`shell.wall_core` 75 to 135 mm (roof 120); `shell.wall_skin` 1.5 mm to separate outside and inside values; `materials.core.density` 45 to 33 and `conductivity` stays 0.034; `mass_budget.shell` 930 to 956 kg, which goes with the 2,420 mm width. The width itself is changed by whoever carries DEC-004 into the file.

## 10. Next

1. Fire: get US flame ratings for both foams, test the finished inside skin, find a light NFPA 275 barrier, and have a fire engineer review it.
2. Structures: order of tests is skin dent and hail coupons, then a bonded XPS panel with a board joint (bending, peel, heat).
3. Building physics: cold-bridge model of corners and window frames (VT-09).

## Sources

[Ravatherm XPS LB](https://ravagobuildingsolutions.com/industry/wp-content/uploads/sites/68/2026/07/2-tds-rt-xps-lb-gv-en-250317.pdf), [Divinycell H, June 2020](https://www.boatbuildercentral.com/MSDS/Diab-Divinycell-H-June-2020-rev19-SI.pdf), [Trymer Core PIR](https://www.jm.com/content/dam/jm/global/en/industrial-insulation/polyisocynurate/trymer-core/JM%20IND_Trymer%20Core%20PIR%20DS%20Book.pdf), [Gurit PET, June 2025](https://www.gurit.com/wp-content/uploads/2025/12/TDS-Gurit-PET-15-06-25.pdf), [Elfoam P200](https://revchem.com/?p=41362), [24 CFR 3280.305](https://www.law.cornell.edu/cfr/text/24/3280.305), [24 CFR 3280.208](https://www.law.cornell.edu/cfr/text/24/3280.208). Maker sheets are linked, not copied.
