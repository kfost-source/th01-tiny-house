# Which design and which test stand behind each requirement

Made by `python requirements/trace.py --write`; do not edit. The links come from the requirement files, decisions, study reports, build plan, test lists, hazard list and failure table.

**0 of 68 requirements have passed their virtual test, and no real test has started.** 25 have at least a design, a numbered virtual test and a planned real test; for 14 of these the virtual test already misses its limit.

**A link proves little.** It says that a file names the requirement, not that the design is good or finished, nor that the test covers the whole limit. "None" can also mean that the work exists but never names the requirement; then its author adds the number.

The trailer is the shorter gooseneck, chosen by the owner on 2026-12-25. Most linked studies were made before that, for other bodies.

| Gap (in brackets: harm, 5 can kill several people) | How many | Which, worst first |
| --- | --- | --- |
| No test of any kind | 0 | – |
| No numbered virtual test | 12 | SAF-04 (5), SAF-09 (5), SAF-41 (5), SAF-43 (5), SAF-44 (5), SAF-45 (5), SAF-18 (4), SAF-33 (4), SAF-36 (4), SAF-19 (3), LEG-01, LEG-04 |
| No real test | 5 | SAF-01 (5), SAF-10 (5), SAF-21 (5), SAF-39 (5), SYS-018 |
| Nothing designed, or no file names it | 34 | SAF-03 (5), SAF-04 (5), SAF-05 (5), SAF-07 (5), SAF-08 (5), SAF-17 (5), SAF-21 (5), SAF-23 (5), SAF-27 (5), SAF-28 (5), SAF-30 (5), SAF-31 (5), SAF-32 (5), SAF-34 (5), SAF-35 (5), SAF-37 (5), SAF-38 (5), SAF-41 (5), SAF-42 (5), SAF-43 (5), SAF-44 (5), SAF-45 (5), SAF-16 (4), SAF-18 (4), SAF-26 (4), SAF-29 (4), SAF-33 (4), SAF-36 (4), SAF-13 (3), SAF-20 (3), SAF-24 (3), SAF-46 (3), LEG-02, LEG-03 |
| Test tied to no requirement | 2 | VT-06, VT-12 |
| Decision not in this repository version | 4 | DEC-028, DEC-031, DEC-037, DEC-041 |

## No real test planned, worst first

| Requirement | Harm | Any virtual test | Why, and what would close it | Owner |
| --- | --- | --- | --- | --- |
| **SAF-01** Battery fire stays in its box | 5 | yes | A burning battery cannot be tried in the house. First read the maker's fire test of the pack; if it does not cover the box, a laboratory burns a copy of the box | Electrical power |
| **SAF-10** Time to get out of a fire | 5 | yes | The trials PT-06 and PT-30 measure how long people need, not how long a fire leaves them. A fire engineer has to say what would show that | Safety |
| **SAF-21** Heat with nobody there | 5 | yes | Nobody has planned a hot day with the cooling off and nobody inside. Could follow PT-27 | Building physics |
| **SAF-39** No chemicals at the power bay | 5 | yes | The place away from the power bay is not drawn. Then a look during the electrical inspection, PT-17 | Electrical power |
| **SYS-018** Public rebuild | – | yes | A person outside the team rebuilds a release. No release exists | Release manager |

## Where reading, measuring or a script is enough

No numbered test is asked for here, so these are not counted as gaps, nor as rules with a test. **None of them has been done.**

| Requirement | Instead of | Why |
| --- | --- | --- |
| **LEG-02** Body size | a virtual test | Three outside sizes are read off the released model and compared with three numbers. The real house is measured in PT-36 |
| **LEG-03** Label and lights | a virtual test | Label, ratings and lamps are compared with a list, and three sums are done by hand: axles plus hitch, tyres on each axle, cargo with water. The state's inspector looks at the trailer; PT-36 comes before |
| **SYS-012** Model parity | a virtual test | The rule asks for a script, cad/route/check.py, run on every release. It waits for the house in all three programs |
| **SYS-012** Model parity | a real test | The rule compares three computer models with each other. There is nothing physical to test; the finished house against the model is another question |

## How to read the tables

- **Named in:** decisions (DEC) and studies that name the requirement or are named by it. *By coverage* = only the [safety coverage](../interfaces/safety-coverage.md) points there. Steps are those of the [build plan](../manufacturing/results.md). **Nothing designed** = the requirement says so itself, or no part is chosen for it.
- **Virtual test:** VT from the [list of 25](../reports/gate-4/virtual-tests.md) with its state. *Also* = that list names the requirement, but the requirement's own proof line does not, so it closes no gap. IT from the [interface test plan](../interfaces/test-plan.md); beside it how much of the rule the plan checks. IT-26, reading the handbook, is left out: it proves no limit.
- **Real test:** PT from the [plan](../reports/gate-4/physical-tests.md).
- **Hazard:** from the requirement; *failures* = only the [failure table](../safety/fmea.csv) makes the link.
- **The check** stops a merge when a number leads nowhere or a gap is new. An old page or a closed gap is only reported. The gaps above are listed in `trace-gaps.yaml`. **Listed does not mean accepted.** A requirement that loses one of several tests shows only as a change on this page.

## House as a whole

| Requirement | Standing | Named in | Virtual test | Real test | Hazard | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| **SYS-001** Loaded mass | Not met with its 10% margin on the present gooseneck | [DEC-002](../decisions/DEC-002.md), [DEC-004](../decisions/DEC-004.md), [DEC-005](../decisions/DEC-005.md), [DEC-012](../decisions/DEC-012.md), [DEC-015](../decisions/DEC-015.md), [DEC-016](../decisions/DEC-016.md), [DEC-017](../decisions/DEC-017.md), [DEC-018](../decisions/DEC-018.md), [DEC-019](../decisions/DEC-019.md), [DEC-020](../decisions/DEC-020.md), [DEC-021](../decisions/DEC-021.md), DEC-028 (not here yet), [DEC-030](../decisions/DEC-030.md), [chassis](../reports/gate-1/chassis.md), [gooseneck-sway](../reports/gate-1/gooseneck-sway.md), [gooseneck](../reports/gate-1/gooseneck.md), [legal-path](../reports/gate-1/legal-path.md), [tongue-load-and-sway](../reports/gate-1/tongue-load-and-sway.md), [weight-savings](../reports/gate-1/weight-savings.md), [towing-range](../reports/gate-2/towing-range.md); steps P5, R1, R7 | VT-01 (misses) | PT-23 | – | Chief engineer |
| **SYS-002** Set-up time | Not met whenever anchors must go on | [DEC-023](../decisions/DEC-023.md), [DEC-025](../decisions/DEC-025.md), [harvest-target](../reports/gate-1/harvest-target.md), [spare-weight-food](../reports/gate-1/spare-weight-food.md), [water-system](../reports/gate-1/water-system.md), [fast-setup](../reports/gate-4/fast-setup.md), [handbook-gooseneck](../reports/gate-4/handbook-gooseneck.md), [owner-guides](../reports/gate-4/owner-guides.md), [service-and-setup](../reports/gate-4/service-and-setup.md) | VT-20 (misses) | PT-26 | – | Industrial design |
| **SYS-003** Days without sun | Not met | [DEC-024](../decisions/DEC-024.md), [DEC-025](../decisions/DEC-025.md), [controls](../reports/gate-1/controls.md), [electrical](../reports/gate-1/electrical.md) | VT-11 (misses), IT-19 (not run) | PT-18 | failures: HZ-14, HZ-47, HZ-56, HZ-59 | Electrical power |
| **SYS-004** Humidity | Partly met | [DEC-007](../decisions/DEC-007.md), [DEC-017](../decisions/DEC-017.md), [2-moisture-heat-water](../reports/gate-1/2-moisture-heat-water.md), [backup-heat-extraction](../reports/gate-1/backup-heat-extraction.md) | VT-08 (misses), VT-10 (not started), IT-14 (not run) | PT-05, PT-15, PT-27 | failures: HZ-13 | Climate |
| **SYS-005** No condensation | Partly met in the model for room air (DEC-027) | [DEC-003](../decisions/DEC-003.md), [DEC-005](../decisions/DEC-005.md), [DEC-007](../decisions/DEC-007.md), [DEC-027](../decisions/DEC-027.md), [2-moisture-heat-water](../reports/gate-1/2-moisture-heat-water.md), [shell-joints](../reports/gate-1/shell-joints.md); steps P4 | VT-09 (part) | PT-04, PT-15 | – | Building physics |
| **SYS-006** Single failure | Not met | [DEC-007](../decisions/DEC-007.md), [DEC-023](../decisions/DEC-023.md), [DEC-024](../decisions/DEC-024.md), [DEC-025](../decisions/DEC-025.md), [controls](../reports/gate-1/controls.md), [electrical](../reports/gate-1/electrical.md), [water-system](../reports/gate-1/water-system.md); steps K4 | VT-16 (misses), IT-16 (run in part), IT-23 (not run), IT-25 (not run); plan checks main limits | PT-22 | HZ-56, HZ-61, failures: HZ-04, HZ-05, HZ-08, HZ-11, HZ-13, HZ-14, HZ-20, HZ-26, HZ-27, HZ-43, HZ-45, HZ-53, HZ-54, HZ-55 | Safety |
| **SYS-007** Manual control | Not met | [DEC-023](../decisions/DEC-023.md), [DEC-024](../decisions/DEC-024.md), [water-system](../reports/gate-1/water-system.md); steps K2, K4 | VT-16 (misses), IT-16 (run in part), IT-23 (not run); plan checks main limits | PT-22 | failures: HZ-08, HZ-14, HZ-26, HZ-43, HZ-54, HZ-55, HZ-56 | Software and controls |
| **SYS-008** No internet | Not studied | [controls](../reports/gate-1/controls.md); steps K5 | VT-18 (part), IT-23 (not run); plan checks only a piece | PT-22 | failures: HZ-14, HZ-26 | Software and controls |
| **SYS-009** Leaks | Not met | [DEC-023](../decisions/DEC-023.md), [DEC-025](../decisions/DEC-025.md), [controls](../reports/gate-1/controls.md), [water-system](../reports/gate-1/water-system.md); steps W6, G2, K4 | also VT-16 (misses), IT-17 (not run); plan checks main limits | PT-08, PT-14 | failures: HZ-23, HZ-42, HZ-43, HZ-56 | Water |
| **SYS-010** Night noise | Not studied | [DEC-013](../decisions/DEC-013.md), [DEC-014](../decisions/DEC-014.md) | also VT-15 (part), IT-21 (not run) | PT-22 | – | Acoustics |
| **SYS-011** Escape | Not met | [DEC-004](../decisions/DEC-004.md), [DEC-013](../decisions/DEC-013.md), [DEC-014](../decisions/DEC-014.md), [DEC-050](../decisions/DEC-050.md), [layout](../reports/gate-1/layout.md), [legal-path](../reports/gate-1/legal-path.md), [legal-three-trailers](../reports/gate-1/legal-three-trailers.md), [escape-ladder-design](../reports/gate-2/escape-ladder-design.md), [latches-and-hinges](../reports/gate-2/latches-and-hinges.md), [fire-and-escape](../reports/gate-3/fire-and-escape.md), [fire-options](../reports/gate-3/fire-options.md), [escape-ladders](../reports/gate-4/escape-ladders.md); steps S9, I3 | VT-14 (misses) | PT-06, PT-30 | failures: HZ-05, HZ-45, HZ-66 | Safety |
| **SYS-012** Model parity | Not started | [DEC-001](../decisions/DEC-001.md), [DEC-026](../decisions/DEC-026.md) | **none** | **none** | – | CAD |
| **SYS-013** Crop variety | Partly met | [DEC-002](../decisions/DEC-002.md), [DEC-004](../decisions/DEC-004.md), [DEC-021](../decisions/DEC-021.md), [1a-crop-plan](../reports/gate-1/1a-crop-plan.md), [spare-weight-food](../reports/gate-1/spare-weight-food.md), [vt-21-food-year](../reports/gate-3/vt-21-food-year.md) | VT-21 (misses) | PT-01 | – | Crop scientist |
| **SYS-014** Harvest | Not met in any study city | [DEC-002](../decisions/DEC-002.md), [DEC-004](../decisions/DEC-004.md), [DEC-006](../decisions/DEC-006.md), [DEC-016](../decisions/DEC-016.md), [DEC-021](../decisions/DEC-021.md), [1a-crop-plan](../reports/gate-1/1a-crop-plan.md), [harvest-target](../reports/gate-1/harvest-target.md), [spare-weight-food](../reports/gate-1/spare-weight-food.md), [vt-21-food-year](../reports/gate-3/vt-21-food-year.md) | VT-21 (misses), also VT-15 (part) | PT-01, PT-27 | failures: HZ-12 | Crop scientist |
| **SYS-015** Daylight | Partly met | [DEC-006](../decisions/DEC-006.md), [DEC-013](../decisions/DEC-013.md), [1b-daylight](../reports/gate-1/1b-daylight.md), [layout](../reports/gate-1/layout.md) | VT-22 (part) | PT-22 | – | Building physics |
| **SYS-016** Overheating | Not studied on floor plan B | [2-moisture-heat-water](../reports/gate-1/2-moisture-heat-water.md), [layout](../reports/gate-1/layout.md) | VT-23 (not started) | PT-27 | – | Building physics |
| **SYS-017** Any heading | Not studied | [2-moisture-heat-water](../reports/gate-1/2-moisture-heat-water.md) | VT-23 (not started) | PT-27 | – | Building physics |
| **SYS-018** Public rebuild | Not started | [DEC-001](../decisions/DEC-001.md), [DEC-026](../decisions/DEC-026.md) | VT-25 (part) | **none** | – | Release manager |

## Safety

| Requirement | Standing | Named in | Virtual test | Real test | Hazard | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| **SAF-01** Battery fire stays in its box | Not studied | [battery-cooling](../reports/gate-2/battery-cooling.md), [battery-place](../reports/gate-3/battery-place.md), [fire-and-escape](../reports/gate-3/fire-and-escape.md), [fire-options](../reports/gate-3/fire-options.md) | VT-14 (misses), IT-55 (not run); plan checks only a piece | **none** | HZ-01, HZ-23, failures: HZ-05, HZ-55, HZ-57 | Electrical power |
| **SAF-02** Battery protects itself | Not studied | [controls](../reports/gate-1/controls.md), [battery-cooling](../reports/gate-2/battery-cooling.md), [charge-faults](../reports/gate-3/charge-faults.md); steps E2, E6, E9, E10 | VT-16 (misses) | PT-07, PT-17, PT-18 | HZ-01, HZ-51, HZ-52, HZ-57 | Electrical power |
| **SAF-03** Stable on the road | Partly met | **nothing designed**; [DEC-030](../decisions/DEC-030.md), [gooseneck-sway](../reports/gate-1/gooseneck-sway.md) (by coverage) | VT-05 (part) | PT-13, PT-24 | HZ-02 | Chassis and towing |
| **SAF-04** Brakes | Not met | **nothing designed**; [DEC-030](../decisions/DEC-030.md), [handbook-gooseneck](../reports/gate-4/handbook-gooseneck.md); steps R2, R8 | also VT-05 (part) | PT-12, PT-13, PT-24 | HZ-02, HZ-37, HZ-69 | Chassis and towing |
| **SAF-05** Departure check | Not designed | **nothing designed**; [DEC-048](../decisions/DEC-048.md), [DEC-050](../decisions/DEC-050.md), [handbook-gooseneck](../reports/gate-4/handbook-gooseneck.md); steps R7 | VT-01 (misses), VT-16 (misses), VT-20 (misses), IT-22 (not run); plan checks only a piece | PT-26, PT-23 | HZ-15, HZ-25, HZ-29, HZ-64 | Chassis and towing |
| **SAF-06** Everything is rated for the load | Not met yet | [chassis](../reports/gate-1/chassis.md) (by coverage), [gooseneck](../reports/gate-1/gooseneck.md) (by coverage) | VT-02 (part, already misses), VT-03 (part, already misses), VT-04 (not started) | PT-02, PT-03, PT-11 | HZ-02, HZ-29 | Chassis and towing |
| **SAF-07** Rear end seen and safe to hit | Not designed | **none**; steps R5 | IT-41 (run in part); plan checks main limits | PT-36, PT-35 | HZ-30 | Chassis and towing |
| **SAF-08** Nothing comes loose | Not studied | **nothing designed**; [DEC-030](../decisions/DEC-030.md), [DEC-044](../decisions/DEC-044.md), [DEC-048](../decisions/DEC-048.md), [latches-and-hinges](../reports/gate-2/latches-and-hinges.md), [outside-parts-in-wind](../reports/gate-2/outside-parts-in-wind.md), [roof-panel-mounts](../reports/gate-2/roof-panel-mounts.md), [loading-plan](../reports/gate-4/loading-plan.md), [equipment-cad](../reports/gate-2/equipment-cad.md) (by coverage); steps W1, I2, G1, G5 | VT-07 (part), VT-24 (not started), IT-51 (not run); plan checks only a piece | PT-03, PT-32, PT-33, PT-31 | HZ-03, HZ-24 | Structures |
| **SAF-09** No electric shock | Not met on published data | [DEC-024](../decisions/DEC-024.md); steps T4, E8, E4, E5, E9, E10, E7 | **none** | PT-17 | HZ-04, HZ-20, HZ-38, HZ-47, HZ-50, HZ-59, HZ-71, failures: HZ-01, HZ-05, HZ-08, HZ-14, HZ-39, HZ-40, HZ-52, HZ-53, HZ-55 | Electrical power |
| **SAF-10** Time to get out of a fire | Not met in either trailer still open | [legal-three-trailers](../reports/gate-1/legal-three-trailers.md), [fire-and-escape](../reports/gate-3/fire-and-escape.md), [fire-options](../reports/gate-3/fire-options.md); steps I4 | VT-14 (misses), IT-22 (not run); plan checks only a piece | **none** | HZ-05, HZ-23, failures: HZ-01, HZ-04, HZ-27, HZ-28, HZ-55, HZ-66 | Safety |
| **SAF-11** Drinking water stays clean | Partly met | [DEC-023](../decisions/DEC-023.md); steps W3, W7, D3 | VT-17 (part), IT-12 (run in part); plan checks main limits | PT-21 | HZ-06, failures: HZ-56, HZ-58 | Water |
| **SAF-12** No Legionella | Not met | [DEC-023](../decisions/DEC-023.md), [tap-temperature](../reports/gate-3/tap-temperature.md), [service-access](../reports/gate-4/service-access.md); steps W7 | IT-05 (not run), IT-24 (run in part); plan checks main limits | PT-21 | HZ-07, failures: HZ-56 | Water |
| **SAF-13** Caught water is not drinking water | Not designed | **none** | IT-11 (not run); plan checks only a piece | PT-21 | HZ-21 | Water |
| **SAF-14** Air to breathe at night | Partly met | [controls-next](../reports/gate-1/controls-next.md), [controls](../reports/gate-1/controls.md), [fire-and-escape](../reports/gate-3/fire-and-escape.md), [fire-options](../reports/gate-3/fire-options.md); steps C1, C4 | VT-16 (misses), IT-13 (not run), IT-16 (run in part), IT-22 (not run), IT-56 (not run); plan checks main limits | PT-15, PT-19 | HZ-08, HZ-53, HZ-62, HZ-66, failures: HZ-05, HZ-14, HZ-26, HZ-27, HZ-55, HZ-67 | Climate |
| **SAF-15** Acid stays put | Partly met | [handbook-gooseneck](../reports/gate-4/handbook-gooseneck.md); steps W7, D2 | VT-17 (part), IT-01 (not run), IT-04 (not run); plan checks only a piece | PT-09, PT-32, PT-29, PT-31 | HZ-09, failures: HZ-49 | Garden and dosing |
| **SAF-16** Stands safely when parked | Not studied for the gooseneck | **nothing designed**; [anchors-or-not](../reports/gate-4/anchors-or-not.md), [front-hold](../reports/gate-4/front-hold.md), [handbook-gooseneck](../reports/gate-4/handbook-gooseneck.md); steps S11, R4, R9 | IT-48 (run in part); plan checks only a piece | PT-28 | HZ-10 | Structures |
| **SAF-17** Wind when parked | Not met | **nothing designed**; DEC-031 (not here yet), [DEC-048](../decisions/DEC-048.md), [latches-and-hinges](../reports/gate-2/latches-and-hinges.md), [outside-parts-in-wind](../reports/gate-2/outside-parts-in-wind.md), [anchor-stand](../reports/gate-4/anchor-stand.md), [anchors-or-not](../reports/gate-4/anchors-or-not.md), [fast-setup](../reports/gate-4/fast-setup.md), [faster-anchors](../reports/gate-4/faster-anchors.md), [front-hold](../reports/gate-4/front-hold.md), [home-spot](../reports/gate-4/home-spot.md), [owner-guides](../reports/gate-4/owner-guides.md), [reusable-anchors](../reports/gate-4/reusable-anchors.md), [strap-bracket](../reports/gate-4/strap-bracket.md); steps R10 | VT-07 (part) | PT-34, PT-25 | HZ-16, HZ-31 | Structures |
| **SAF-18** No scalding | Not designed beyond the concept | **nothing designed**; [tap-temperature](../reports/gate-3/tap-temperature.md); steps W5 | **none** | PT-08 | HZ-11, HZ-40, failures: HZ-38, HZ-39, HZ-42 | Water |
| **SAF-19** Food is safe to eat | Not started | [vt-21-food-year](../reports/gate-3/vt-21-food-year.md); steps G6 | **none** | PT-01 | HZ-12 | Food science |
| **SAF-20** No mold or spores | Not designed | **nothing designed**; [refrigerant-sleeves](../reports/gate-2/refrigerant-sleeves.md); steps G4 | VT-08 (misses) | PT-01 | HZ-13 | Climate |
| **SAF-21** Heat with nobody there | Not met | **nothing designed**; [DEC-029](../decisions/DEC-029.md), [controls](../reports/gate-1/controls.md) | VT-23 (not started), IT-25 (not run); plan checks main limits | **none** | HZ-14, HZ-53, HZ-54, HZ-60, HZ-61, failures: HZ-22, HZ-26, HZ-55 | Building physics |
| **SAF-22** Cold with the power lost | Not met | [DEC-017](../decisions/DEC-017.md), [DEC-023](../decisions/DEC-023.md), [service-access](../reports/gate-4/service-access.md), [backup-heat-extraction](../reports/gate-1/backup-heat-extraction.md) (by coverage) | VT-13 (part), IT-25 (not run); plan checks main limits | PT-08 | HZ-22, HZ-26, HZ-44, HZ-54, HZ-60, failures: HZ-01, HZ-14, HZ-56, HZ-57 | Climate |
| **SAF-23** Backup heater and hood do no harm | Not designed beyond the concept | **nothing designed**; [controls](../reports/gate-1/controls.md), [fast-setup](../reports/gate-4/fast-setup.md), [faster-anchors](../reports/gate-4/faster-anchors.md), [service-and-setup](../reports/gate-4/service-and-setup.md); steps C1, C3 | IT-02 (not run); plan checks main limits | PT-19 | HZ-27, HZ-28, HZ-62, HZ-66, failures: HZ-55 | Climate |
| **SAF-24** No ultraviolet light on people | Not designed | **none**; steps W5 | IT-43 (not run); plan checks main limits | PT-38 | HZ-17 | Water |
| **SAF-25** Refrigerant leak | Not met | [DEC-035](../decisions/DEC-035.md), [refrigerant-sleeves](../reports/gate-2/refrigerant-sleeves.md), [service-access](../reports/gate-4/service-access.md); steps C1, C2, C5, G5 | IT-03 (not run); plan checks main limits | PT-20 | HZ-18, failures: HZ-55 | Climate |
| **SAF-26** Work on the roof | Not designed | **none**; steps S6, E4, E10 | VT-19 (misses) | PT-16 | HZ-19 | Service |
| **SAF-27** Does not roll away | Not studied | **nothing designed**; [handbook-gooseneck](../reports/gate-4/handbook-gooseneck.md); steps R9, R8 | IT-45 (run in part); plan checks only a piece | PT-12 | HZ-32 | Chassis and towing |
| **SAF-28** Gooseneck: room to turn and a way out | Not met | **nothing designed**; [legal-three-trailers](../reports/gate-1/legal-three-trailers.md), [handbook-gooseneck](../reports/gate-4/handbook-gooseneck.md), [loading-plan](../reports/gate-4/loading-plan.md), [gooseneck](../reports/gate-1/gooseneck.md) (by coverage); steps R9 | IT-50 (run in part); plan checks only a piece | PT-30 | HZ-33 | Chassis and towing |
| **SAF-29** Snow and people on the roof | Partly met | **nothing designed**; [DEC-005](../decisions/DEC-005.md), [outside-parts-in-wind](../reports/gate-2/outside-parts-in-wind.md); steps S6 | IT-49 (run in part); plan checks only a piece | PT-02, PT-16 | HZ-34 | Structures |
| **SAF-30** Does not roll over | Not studied on springs | **none** | IT-47 (run in part); plan checks main limits | PT-13, PT-24 | HZ-35 | Chassis and towing |
| **SAF-31** Tyre, hub and wheel failure | Not designed | **none**; steps R8 | IT-52 (not run); plan checks only a piece | PT-24, PT-31 | HZ-36 | Chassis and towing |
| **SAF-32** Stays attached if the coupler fails | Not designed | **nothing designed**; [handbook-gooseneck](../reports/gate-4/handbook-gooseneck.md); steps R4, R9 | IT-46 (run in part); plan checks main limits | PT-12 | HZ-37 | Chassis and towing |
| **SAF-33** Loop shower is clean | Not designed beyond the concept | **nothing designed**; [DEC-023](../decisions/DEC-023.md) | **none** | PT-10 | HZ-39, failures: HZ-38, HZ-40 | Water |
| **SAF-34** Water heater cannot burst or burn dry | Not designed beyond the concept | **nothing designed**; [DEC-023](../decisions/DEC-023.md), [tap-temperature](../reports/gate-3/tap-temperature.md); steps W5 | IT-06 (not run), IT-54 (not run); plan checks only a piece | PT-08 | HZ-41, HZ-42, failures: HZ-11, HZ-55 | Water |
| **SAF-35** Cracked tank | Not designed | **nothing designed**; [DEC-023](../decisions/DEC-023.md); steps W1 | IT-17 (not run), IT-53 (not run); plan checks only a piece | PT-29 | HZ-43, HZ-23 | Water |
| **SAF-36** No falls from the raised bed | Not met | **nothing designed**; [interior](../reports/gate-2/interior.md) (by coverage); steps I3 | **none** | PT-06, PT-16, PT-30 | HZ-45 | Industrial design |
| **SAF-37** House stays on its frame | Not met | **nothing designed**; [shell-joints](../reports/gate-1/shell-joints.md) (by coverage); steps S3, R8 | VT-02 (part, already misses) | PT-03 | HZ-46 | Chassis and towing |
| **SAF-38** Hitch load measured before every trip | Not met | **nothing designed**; [DEC-020](../decisions/DEC-020.md), [DEC-030](../decisions/DEC-030.md); steps R7 | VT-01 (misses) | PT-23 | HZ-25, HZ-48 | Chassis and towing |
| **SAF-39** No chemicals at the power bay | Not met | [DEC-024](../decisions/DEC-024.md); steps D2 | IT-01 (not run); plan checks only a piece | **none** | HZ-49, failures: HZ-09 | Electrical power |
| **SAF-40** Two ways out of every sleeping area | Not met | [DEC-050](../decisions/DEC-050.md), [escape-ladder-design](../reports/gate-2/escape-ladder-design.md), [fire-and-escape](../reports/gate-3/fire-and-escape.md), [escape-ladders](../reports/gate-4/escape-ladders.md), [faster-anchors](../reports/gate-4/faster-anchors.md), [fire-options](../reports/gate-3/fire-options.md) (by coverage); steps S9, R10 | VT-14 (misses) | PT-06, PT-30 | HZ-05, HZ-33, HZ-66 | Safety |
| **SAF-41** Protections are tested | Not designed | **nothing designed**; [tap-temperature](../reports/gate-3/tap-temperature.md), [service-access](../reports/gate-4/service-access.md), [service-and-setup](../reports/gate-4/service-and-setup.md); steps K2, R6 | also VT-20 (misses) | PT-30 | HZ-55, HZ-58, failures: HZ-04, HZ-05, HZ-08, HZ-17, HZ-20, HZ-53 | Safety |
| **SAF-42** Diesel is stored safely | Not designed | **nothing designed**; [handbook-gooseneck](../reports/gate-4/handbook-gooseneck.md), [service-access](../reports/gate-4/service-access.md) | IT-42 (run in part); plan checks main limits | PT-37 | HZ-63 | Climate |
| **SAF-43** Somewhere to go | Not designed | **nothing designed**; [loading-plan](../reports/gate-4/loading-plan.md) | **none** | PT-30 | HZ-65 | Safety |
| **SAF-44** Alarms are told apart | Not designed | **nothing designed**; [fire-options](../reports/gate-3/fire-options.md); steps C5, I4 | **none** | PT-06, PT-30 | HZ-67, failures: HZ-08, HZ-53 | Software and controls |
| **SAF-45** Going back in | Not designed | **none** | **none** | PT-30 | HZ-68 | Safety |
| **SAF-46** Sewage stays out of the rooms | Not designed | **nothing designed**; [DEC-023](../decisions/DEC-023.md) | IT-44 (run in part); plan checks main limits | PT-27, PT-39 | HZ-58 | Water |

## Law

| Requirement | Standing | Named in | Virtual test | Real test | Hazard | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| **LEG-01** Truck and driver | Not met | [DEC-020](../decisions/DEC-020.md); steps R7 | **none** | PT-23 | – | Compliance |
| **LEG-02** Body size | Met on paper | **none** | **none** | PT-36 | – | Compliance |
| **LEG-03** Label and lights | Not met | **none**; steps R5 | **none** | PT-36 | – | Compliance |
| **LEG-04** Greywater | Met on paper | [DEC-016](../decisions/DEC-016.md) | **none** | PT-21 | failures: HZ-06, HZ-58 | Compliance |
