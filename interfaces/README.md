# Interface documents, Gate 3

Revision C, 2026-12-28, brought up to main c2ab1f71 (decisions up to DEC-078). Design stage: everything here is on paper, building and measuring come later.

These sheets say what passes between two systems of the house, who owns it, and what each side does when the other fails. **Start with [who answers what](owed.md)** for the open points.

| Sheet | Between |
| --- | --- |
| [ICD-01](ICD-01-dosing-machine.md) | Garden and the Nutrient Dosing Machine as a product |
| [ICD-02](ICD-02-water-garden-dosing.md) | Water system, garden and dosing machine |
| [ICD-03](ICD-03-climate-water-garden.md) | Climate units, air, garden and water |
| [ICD-04](ICD-04-electrical-water.md) | Electrical and water |
| [ICD-05](ICD-05-electrical-climate.md) | Electrical and climate |
| [ICD-06](ICD-06-electrical-garden-dosing.md) | Electrical, garden and dosing machine |
| [ICD-07](ICD-07-controls.md) | Control system and all others (`software/control/`) |
| [ICD-08](ICD-08-garden-sleeping.md) | Garden and sleeping place |
| [ICD-09](ICD-09-shell-chassis.md) | Shell and chassis |
| [ICD-10](ICD-10-solar-roof.md) | Solar roof and structure |
| [ICD-11](ICD-11-towing-tanks.md) | Towing and water tanks: weight and moving water |
| [ICD-12](ICD-12-battery-carts.md) | Battery on two carts and the house. **Record only: carts are out, the batteries stay on board** |
| [Climate sequences](climate-sequences.md) | Which unit, fan, damper and screen does what in seven situations, and what happens when one fails. **Draft** |
| [Wind limits](wind-limits.md) | Older pages that still say leave at 22 m/s or pull to 9 kN |
| [Fixing points](fixing-points.md) | Every place in walls, floor and roof that needs a plate before the panels are ordered |
| [Disagreements, part 2](disagreements-2.md) | 55 more points where two designs disagree, N-01 to N-55, as they were found |
| [Where they stand](disagreements-status.md) | Open, decided or closed, for every N- and M-point |
| [Cold nights on battery](disagreements-to-close.md) | One sum, and a record of the older closing list |
| [Mismatches](mismatches.md) | Where two designs disagree, worst first |
| [Status](status.md) | Running list: owner, status and decision for each mismatch |
| [Load list](loads.yaml) | Full list of electrical loads, with the gaps still to be filled (M-13) |
| [First tests](first-tests.md), [dead pipes](dead-pipes.md) | What the first tests of the plan gave |
| [owed.md](owed.md) | **Who answers what:** every open point by thread |
| [ICD-14](ICD-14-floor-battery.md) | Battery pack under the floor, one set of sizes for five threads. **Draft,** still to be tested |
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
- **PROVISIONAL** marks a decision that waits for a review, a trial or a specialist.
- **Owner** is the side that sets the value. The other side may not change it, only ask.
- Shared numbers stay in `params/th01.yaml`. These sheets quote them and never replace them.

**Failure of single parts** is studied in [the failure analysis](../reports/gate-3/failure-analysis.md), with its rows in [safety/fmea.csv](../safety/fmea.csv); `status.md` names the rows for each mismatch.

## Checks

`python interfaces/check.py` prints the running list from `mismatches.yaml` and says for each mismatch that can be worked out whether it is still in the design files; `--write` renews `status.md`. `sim/interfaces/dosing_cases.cpp` runs the dosing machine's own simulator, unchanged, with this garden; its results are in `dosing_cases.csv`. `tests/test_dosing_unit.py` repeats the runs of the level unit.
