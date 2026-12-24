# Change log

## Unreleased, Concept stage

- Solar safety compared (DEC-024 addition): two inverters stay, all-in-one is lighter but not safer. Arc-detecting controllers preferred under four conditions; the hazard stays open. Heat-wave version of the strict saver mode: `electronics/power/hot.py`, `reports/gate-1/solar-safety.md`.
- Electrical: earth-fault device and solar contactors chosen on paper, solar minus switched too after a fault, wired locks for the diesel heater, water heater and hob, a second 24 V supply. Heat-wave and January battery hours corrected: they are much shorter than first published. About 169 kg.
- Concept electrical design (DEC-024): two halves that run apart, one-line diagram, protection study and wire schedule in `electronics/power/`. 147 kg against 116 budgeted. Solar arc and earth-fault protection is an open hazard, and 72 hours without sun works only in a strict saver mode. `params/th01.yaml` is not changed yet.
- Legal check of the three trailers still open: `reports/gate-1/legal-three-trailers.md`, `sim/legal-sizes/`, compliance matrix rows CM-36 to CM-41. California row of the legal path corrected.
- `params/th01.yaml` revision 10: the gooseneck's weights and places, concept level (DEC-020). The old bumper-pull's numbers are frozen in `reports/gate-1/params-bumper-pull.yaml`, and the studies made with them read that file.
- Gate 1 verdict: go, with conditions; the part on weight is provisional (`reports/gate-1/closing.md`). All 18 top-level requirements have pass limits, 41 safety and legal ones added, hazard list from 28 to 47, compliance matrix from 27 to 35 rows, risk register re-ranked, `tests/test_requirements.py`.
- Trailer type chosen for the new limit (DEC-020): gooseneck with a bed area over the truck, 8.6 m. Likely 5,160 kg, 57 kg short of the 10% rule. Study of five trailers in `sim/gooseneck/`. Nobody outside is contacted during design.
- Concept water system (DEC-023): `water/`, `sim/water/`, `reports/gate-1/water-system.md`. Hot water needs about 2.2 kWh/day against 0.9 budgeted; revision 10 has it.
- Two small 115 V climate units instead of one (DEC-029), about +15 kg. Gravity toilet with its own open cup and pump, waste tank 100 L (DEC-023). Shared numbers unchanged; values proposed.
- CAD route (DEC-026): `cad/route/` builds a FreeCAD master, STEP AP242 and a Blender twin from `params/th01.yaml`, then checks that they match, looks for clashes and adds up the mass. Proven on test parts with 20 planted faults. The Onshape part is written but has never run.
- Shell joints and dew-point map (DEC-027): `sim/shell-joints/`, `reports/gate-1/shell-joints.md`. Foam to foam with glass-fibre angles; wheel covers, skylight curb and inverter bay need more foam than planned. Revision 10 has the values, and a density for every material to be drawn.
- Weight limit raised from 10,000 to 12,500 lb by the owner (DEC-019), `params/th01.yaml` revision 9. The drawn frame stays checked to 4,536 kg only, now its own number (`chassis.design_mass`), and the mass roll-up reports both.
- Axle mount, frame joints and battery tray designed (DEC-018), `params/th01.yaml` revision 8: axles hang from the side of the rail on flexible steel plates, stronger axle tube, load range F tyres, heater exhaust drawn. Chassis 716 to 775 kg, likely weight 4,368 kg, margin 3.7%, axles at 5.64 m. Battery box walls 38 mm.
- Backup heater and extraction chosen (DEC-017), `params/th01.yaml` revision 7: diesel air heater under the floor, 29 kg with ducts, likely weight 4,309 kg, margin 5.0%, hitch 1,041 lb. Electricity lines updated to the floor plan B rerun, frost heating added. Heat need corrected from 1.3 kW to 2.8 to 3.2 kW after a second review.
- Heat, moisture, water and crops rerun on floor plan B and revision 6: 28.4 kWh/day with the plants' water kept. Steam extraction and a backup heater are now required (DEC-007, HZ-26). The crop program takes its climate electricity from the house model; keeping the water costs 9 to 27 g/day of food, not 33 to 120.
- Chassis checks rerun on revision 6 and corrected after a second review: both ends of the axle mount, planned hitch load from the shared file, fairer steel weights (DEC-015). Shared numbers unchanged.
- Weight study applied (DEC-016), `params/th01.yaml` revision 6: likely weight 4,518 to 4,280 kg, margin 5.6%. The 21 small items are now a budget line. Planned tongue load 1,060 lb, axles at 5.62 m. Windows and door are weighed where they are drawn. Battery box, axle mount and one outrigger 50 mm forward.
- Chassis sized and drawn (DEC-015): `chassis/`, `cad/chassis/chassis.step`, `reports/gate-1/chassis.md`. Chassis line 630 to 716 kg, `params/th01.yaml` revision 5. Likely margin 0.4%. Joints and axle mount are not shown.
- Battery moved beside the walkway and inverter bay to mid-house (DEC-014). 21 uncounted weight items estimated: likely margin 2.3%. Axle range, battery pack fit and wheel covers are now checked.
- Floor plan B, front bath (DEC-013): `layout/`, 3D space model, sway and daylight rerun with real places, `params/th01.yaml` revision 4. `sim/towing/dosing_machine.py` runs on the live numbers again.
- Gate 0: requirements, parameter file, budgets recalculated, 21 conflicts and gaps, risk register, hazard list, dosing machine interface sheet, first decisions, tool checks and Gate 1 plan.
- Gate 1: daylight, roof and crop studies. Owner chose the current dosing machine (DEC-002). Garden budget line raised from 260 to 318 kg.
- Gate 1: heat, moisture and water model for five cities, with an EnergyPlus cross-check. Working choice of a closed garden with two catalog machines (DEC-007).
- Gate 1 combined: `params/th01.yaml` revision 3 holds all five studies; the first baseline is frozen in `reports/gate-0/params-gate0.yaml`. Margin 9.4%.
- Gate 1, legal path: body width 2,420 mm and overall road width 2,438 mm (DEC-004), compliance matrix added.
- Gate 1: wall core study (`sim/wall-core/`) and DEC-005.
