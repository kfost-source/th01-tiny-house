# Gate 1 work plan

**Exit:** every requirement testable, budgets close on paper with at least 10% mass margin, legal path chosen. The first three jobs shape the layout, so they start together.

**2026-12-24: go, with conditions. The 10% weight margin is unmet so far.** See [closing.md](gate-1/closing.md).

| Order | Work | Role | Answers | Tools | Done when |
| --- | --- | --- | --- | --- | --- |
| 1a | Crop optimizer | Crop scientist | Which mix gives the best nutrition with at least 15 crops, by season, and what limits it (SYS-013, 014) | OpenMDAO, SciPy, GreenLight for tomato only | Low, expected and high harvest, and the binding limit named |
| 1b | Daylight study | Building physics | Does the glass light the room with plants grown, and feed the plants (SYS-015) | Radiance, Honeybee | Lux map and crop light for three glass layouts |
| 1c | Roof plan | Electrical, structures | How panels, skylight, Starlink, vents and hatch share 17 m² (C-02, C-16) | pvlib, build123d | Three roof layouts scored |
| 2 | Moisture, heat and water in one model | Climate, water | C-06 to C-11 and C-21, summer included, with the heat terms the Gate 0 review found missing | EnergyPlus, OpenModelica | Monthly balance for five cities, checked by hand |
| 3 | Wall core and shell mass | Structures, materials | C-03, C-05 | Hand calculation and CalculiX; eLamX2 only after it solves a known case | One core that meets mass and insulation |
| 4 | Legal path | Compliance | C-19 | Published rules | Matrix with every unread clause marked UNREAD |
| 5 | Tongue load, axle place and sway, first model | Chassis | C-12, SYS-001 | PyChrono | Three water and cargo cases |
| 6 | Requirement set and hazard list, reviewed | Systems, safety | Gate rule | StrictDoc | Reviewer finds no untestable requirement |

Jobs 1a, 1b and 1c share only `params/th01.yaml` revision 1. Job 2 needs the first results of 1a and 1b. Jobs 3, 4 and 5 can run beside job 1. Each result gets a reviewer who did not write it.
