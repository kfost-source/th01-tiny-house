# Interface documents, Gate 3

Revision B, 2026-12-24. Concept level: nothing here has been built or measured.

These sheets say what passes between two systems of the house, who owns it, and what each side does when the other fails. ICD-02 to ICD-07 cover what does **not** depend on the trailer. ICD-08 to ICD-11 and the climate sequences were written on 2026-12-25 for the shorter gooseneck, which the owner has chosen.

| Sheet | Between |
| --- | --- |
| [ICD-01](ICD-01-dosing-machine.md) | Garden and the Nutrient Dosing Machine as a product (older sheet, not changed here) |
| [ICD-02](ICD-02-water-garden-dosing.md) | Water system, garden and dosing machine |
| [ICD-03](ICD-03-climate-water-garden.md) | Climate units, air, garden and water |
| [ICD-04](ICD-04-electrical-water.md) | Electrical and water |
| [ICD-05](ICD-05-electrical-climate.md) | Electrical and climate |
| [ICD-06](ICD-06-electrical-garden-dosing.md) | Electrical, garden and dosing machine |
| [ICD-07](ICD-07-controls.md) | Control system and all others. **Provisional:** its design is not in the repository yet |
| [ICD-08](ICD-08-garden-sleeping.md) | Garden and sleeping place |
| [ICD-09](ICD-09-shell-chassis.md) | Shell and chassis |
| [ICD-10](ICD-10-solar-roof.md) | Solar roof and structure |
| [ICD-11](ICD-11-towing-tanks.md) | Towing and water tanks: weight and moving water |
| [ICD-12](ICD-12-battery-carts.md) | Battery on two carts and the house. **Record only: carts are out, the batteries stay on board** |
| [Climate sequences](climate-sequences.md) | Which unit, fan, damper and screen does what in seven situations, and what happens when one fails. **Draft** |
| [Wind limits](wind-limits.md) | Sheets that still say leave at 22 m/s or pull to 9 kN, with owners |
| [Fixing points](fixing-points.md) | Every place in walls, floor and roof that needs a plate before the panels are ordered |
| [Disagreements, part 2](disagreements-2.md) | 54 more points where two designs disagree, N-01 to N-54; where they stand: [status](disagreements-status.md), [ready to close](disagreements-to-close.md) |
| [Mismatches](mismatches.md) | Where two designs disagree, worst first |
| [Status](status.md) | Running list: owner, status and decision for each mismatch |
| [Load list](loads.yaml) | First full list of electrical loads, with gaps for the owners to fill (M-13) |
| [First tests](first-tests.md), [dead pipes](dead-pipes.md) | What the first tests of the plan gave |
| [owed.md](owed.md) | What each side still owes the other, one table per system, by thread |
| [ICD-14](ICD-14-floor-battery.md) | Battery pack under the floor, one set of sizes for five threads. **Draft,** nothing shown to work |
| [ICD-13](ICD-13-cold-night-alarm.md) | The alarm that wakes people on a cold night: what wakes them, test, lamps, who does what. **Draft** |
| [Test plan](test-plan.md) | How each connection and each safety point will be proven. **Draft** |
| [Test plan, part 2](test-plan-2.md) | The same for ICD-08 to ICD-11 and the climate sequences. **Draft** |
| [Safety coverage](safety-coverage.md) | Which test proves which safety rule, and which rules have none |
| [Test procedures](test-procedures.md) | Steps for the first five: loss of cooling, stale air, smoke, carbon monoxide, drinking water. **Draft** |
| [Test procedures, part 2](test-procedures-2.md) | Refrigerant leak, empty water heater, hot water in every mode. **Draft** |
| [Owner's handbook](../handbook/README.md) | Cards and routines, first draft; they rest on many of the open points here |

## How to read them

- **Tags:** SOURCED, CALCULATED, SIMULATED and ASSUMED, as in the brief. No value is MEASURED. A tag belongs to the value in the source file named beside it.
- **M-01, M-02 ...** point to the list of mismatches. A value with such a mark is **not agreed**.
- **N-01, N-02 ...** point to the second list, [disagreements-2.md](disagreements-2.md), in the same way.
- **PROVISIONAL** marks what comes from work not merged when this was written: branches `gate1/solar-safety` (solar safety, strict and hot-weather modes), `gate1/dark-days` (days without cooling), and the control system.
- **Owner** is the side that sets the value. The other side may not change it, only ask.
- Shared numbers stay in `params/th01.yaml`. These sheets quote them and never replace them.

**Failure of single parts** is studied in [the failure analysis](../reports/gate-3/failure-analysis.md), with its rows in [safety/fmea.csv](../safety/fmea.csv); `status.md` names the rows for each mismatch.

## Checks

`python interfaces/check.py` prints the running list from `mismatches.yaml` and says for each mismatch that can be worked out whether it is still in the design files; `--write` renews `status.md`. `sim/interfaces/dosing_cases.cpp` runs the dosing machine's own simulator, unchanged, with this garden; its results are in `dosing_cases.csv`. `tests/test_dosing_unit.py` repeats the runs of the level unit.
