# Which design and which test stand behind each requirement

Made by `python requirements/trace.py --write`; do not edit. The links come from the requirement files, decisions, study reports, build plan, test lists, hazard list and failure table.

**Of 67 requirements, 26 have all three: a design item, a numbered virtual test and a planned real test. 0 have passed their virtual test.** A link says only that a file names the requirement. It does not say that the design is good or finished, or that the test covers the whole limit. And "none" can also mean that the work exists but never names the requirement; then its author adds the number.

| Gap | How many | Which |
| --- | --- | --- |
| No test of any kind | 6 | LEG-02, LEG-03, SAF-07, SAF-24, SAF-42, SYS-012 |
| No numbered virtual test | 25 | LEG-01, LEG-02, LEG-03, LEG-04, SAF-04, SAF-07, SAF-09, SAF-16, SAF-18, SAF-19, SAF-24, SAF-27, SAF-28, SAF-29, SAF-30, SAF-31, SAF-32, SAF-33, SAF-36, SAF-41, SAF-42, SAF-43, SAF-44, SAF-45, SYS-012 |
| No real test | 11 | LEG-02, LEG-03, SAF-01, SAF-07, SAF-10, SAF-21, SAF-24, SAF-39, SAF-42, SYS-012, SYS-018 |
| No design item | 24 | LEG-02, LEG-03, SAF-05, SAF-06, SAF-07, SAF-13, SAF-15, SAF-16, SAF-17, SAF-20, SAF-23, SAF-24, SAF-25, SAF-26, SAF-27, SAF-30, SAF-31, SAF-32, SAF-36, SAF-37, SAF-42, SAF-43, SAF-45, SYS-008 |
| Test tied to no requirement | 3 | VT-06, VT-12, VT-15 |
| Decision not in this repository version | 2 | DEC-028, DEC-031 |

**How to read it.** *Design item*: a decision (DEC) or study that names the requirement, or is named by it; steps are those of the [build plan](../manufacturing/results.md). *No part* means that the [safety coverage](../interfaces/safety-coverage.md) found none chosen. *Virtual test*: VT from the [list of 25](../reports/gate-4/virtual-tests.md) with its state, IT from the [interface test plan](../interfaces/test-plan.md). IT-26, the reading of the handbook, is left out because it proves no limit. *Real test*: PT from the [plan](../reports/gate-4/physical-tests.md); none has started. A new gap, or a link to something that does not exist, stops the merge. The gaps above are known and listed in `trace-gaps.yaml`; **listed does not mean accepted.**

## House as a whole

| Requirement | Standing | Design item | Virtual test | Real test | Hazard | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| **SYS-001** Loaded mass | Not met with its 10% margin on the present gooseneck | [DEC-002](../decisions/DEC-002.md), [DEC-004](../decisions/DEC-004.md), [DEC-005](../decisions/DEC-005.md), [DEC-012](../decisions/DEC-012.md), [DEC-015](../decisions/DEC-015.md), [DEC-016](../decisions/DEC-016.md), [DEC-017](../decisions/DEC-017.md), [DEC-018](../decisions/DEC-018.md), [DEC-019](../decisions/DEC-019.md), [DEC-020](../decisions/DEC-020.md), [DEC-021](../decisions/DEC-021.md), DEC-028 (not here yet), [DEC-030](../decisions/DEC-030.md), [chassis](../reports/gate-1/chassis.md), [gooseneck-sway](../reports/gate-1/gooseneck-sway.md), [gooseneck](../reports/gate-1/gooseneck.md), [legal-path](../reports/gate-1/legal-path.md), [tongue-load-and-sway](../reports/gate-1/tongue-load-and-sway.md), [weight-savings](../reports/gate-1/weight-savings.md); steps P5, R1, R7 | VT-01 (misses) | PT-23 | – | Chief engineer |
| **SYS-002** Set-up time | Not studied | [DEC-023](../decisions/DEC-023.md), [harvest-target](../reports/gate-1/harvest-target.md), [spare-weight-food](../reports/gate-1/spare-weight-food.md), [water-system](../reports/gate-1/water-system.md), [service-and-setup](../reports/gate-4/service-and-setup.md) | VT-20 (misses) | PT-26 | – | Industrial design |
| **SYS-003** Days without sun | Not met | [DEC-024](../decisions/DEC-024.md), [electrical](../reports/gate-1/electrical.md) | VT-11 (misses), IT-19 | PT-18 | – | Electrical power |
| **SYS-004** Humidity | Partly met | [DEC-007](../decisions/DEC-007.md), [DEC-017](../decisions/DEC-017.md), [2-moisture-heat-water](../reports/gate-1/2-moisture-heat-water.md), [backup-heat-extraction](../reports/gate-1/backup-heat-extraction.md) | VT-08 (misses), VT-10 (not started), IT-14 | PT-05, PT-15, PT-27 | – | Climate |
| **SYS-005** No condensation | Partly met in the model for room air (DEC-027) | [DEC-003](../decisions/DEC-003.md), [DEC-005](../decisions/DEC-005.md), [DEC-007](../decisions/DEC-007.md), [DEC-027](../decisions/DEC-027.md), [2-moisture-heat-water](../reports/gate-1/2-moisture-heat-water.md), [shell-joints](../reports/gate-1/shell-joints.md); steps P4 | VT-09 (part) | PT-04, PT-15 | – | Building physics |
| **SYS-006** Single failure | Not met | [DEC-007](../decisions/DEC-007.md), [DEC-023](../decisions/DEC-023.md), [DEC-024](../decisions/DEC-024.md), [electrical](../reports/gate-1/electrical.md), [water-system](../reports/gate-1/water-system.md); steps K4 | VT-16 (misses), IT-16, IT-23, IT-25 | PT-22 | HZ-56 | Safety |
| **SYS-007** Manual control | Not met | [DEC-023](../decisions/DEC-023.md), [DEC-024](../decisions/DEC-024.md), [water-system](../reports/gate-1/water-system.md); steps K2, K4 | VT-16 (misses), IT-16, IT-23 | PT-22 | – | Software and controls |
| **SYS-008** No internet | Not studied | **none**; steps K5 | VT-18 (part), IT-23 | PT-22 | – | Software and controls |
| **SYS-009** Leaks | Not met | [DEC-023](../decisions/DEC-023.md), [water-system](../reports/gate-1/water-system.md); steps W6, G2, K4 | IT-17 | PT-08, PT-14 | – | Water |
| **SYS-010** Night noise | Not studied | [DEC-013](../decisions/DEC-013.md), [DEC-014](../decisions/DEC-014.md) | IT-21 | PT-22 | – | Acoustics |
| **SYS-011** Escape | Not met | [DEC-004](../decisions/DEC-004.md), [DEC-013](../decisions/DEC-013.md), [DEC-014](../decisions/DEC-014.md), [layout](../reports/gate-1/layout.md), [legal-path](../reports/gate-1/legal-path.md), [legal-three-trailers](../reports/gate-1/legal-three-trailers.md), [fire-and-escape](../reports/gate-3/fire-and-escape.md), [fire-options](../reports/gate-3/fire-options.md); steps S9, I3 | VT-14 (misses) | PT-06, PT-30 | – | Safety |
| **SYS-012** Model parity | Not started | [DEC-001](../decisions/DEC-001.md), [DEC-026](../decisions/DEC-026.md) | **none** | **none** | – | CAD |
| **SYS-013** Crop variety | Partly met | [DEC-002](../decisions/DEC-002.md), [DEC-004](../decisions/DEC-004.md), [DEC-021](../decisions/DEC-021.md), [1a-crop-plan](../reports/gate-1/1a-crop-plan.md), [spare-weight-food](../reports/gate-1/spare-weight-food.md), [vt-21-food-year](../reports/gate-3/vt-21-food-year.md) | VT-21 (misses) | PT-01 | – | Crop scientist |
| **SYS-014** Harvest | Not met in any study city | [DEC-002](../decisions/DEC-002.md), [DEC-004](../decisions/DEC-004.md), [DEC-006](../decisions/DEC-006.md), [DEC-016](../decisions/DEC-016.md), [DEC-021](../decisions/DEC-021.md), [1a-crop-plan](../reports/gate-1/1a-crop-plan.md), [harvest-target](../reports/gate-1/harvest-target.md), [spare-weight-food](../reports/gate-1/spare-weight-food.md), [vt-21-food-year](../reports/gate-3/vt-21-food-year.md) | VT-21 (misses) | PT-01, PT-27 | – | Crop scientist |
| **SYS-015** Daylight | Partly met | [DEC-006](../decisions/DEC-006.md), [DEC-013](../decisions/DEC-013.md), [1b-daylight](../reports/gate-1/1b-daylight.md), [layout](../reports/gate-1/layout.md) | VT-22 (part) | PT-22 | – | Building physics |
| **SYS-016** Overheating | Not studied on floor plan B | [2-moisture-heat-water](../reports/gate-1/2-moisture-heat-water.md), [layout](../reports/gate-1/layout.md) | VT-23 (not started) | PT-27 | – | Building physics |
| **SYS-017** Any heading | Not studied | [2-moisture-heat-water](../reports/gate-1/2-moisture-heat-water.md) | VT-23 (not started) | PT-27 | – | Building physics |
| **SYS-018** Public rebuild | Not started | [DEC-001](../decisions/DEC-001.md), [DEC-026](../decisions/DEC-026.md) | VT-25 (part) | **none** | – | Release manager |

## Safety

| Requirement | Standing | Design item | Virtual test | Real test | Hazard | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| **SAF-01** Battery fire stays in its box | Not studied | [fire-and-escape](../reports/gate-3/fire-and-escape.md), [fire-options](../reports/gate-3/fire-options.md) | VT-14 (misses) | **none** | HZ-01, HZ-23 | Electrical power |
| **SAF-02** Battery protects itself | Not studied | [charge-faults](../reports/gate-3/charge-faults.md); steps E2, E6 | VT-16 (misses) | PT-07, PT-17, PT-18 | HZ-01, HZ-51, HZ-52, HZ-57 | Electrical power |
| **SAF-03** Stable on the road | Partly met | [DEC-030](../decisions/DEC-030.md); no part | VT-05 (part) | PT-13, PT-24 | HZ-02 | Chassis and towing |
| **SAF-04** Brakes | Not studied | [DEC-030](../decisions/DEC-030.md); steps R2, R4, R8; no part | **none** | PT-12, PT-13, PT-24 | HZ-02, HZ-37 | Chassis and towing |
| **SAF-05** Departure check | Not designed | **none**; steps R7; no part | VT-01 (misses), VT-16 (misses), VT-20 (misses), IT-22 | PT-26, PT-23 | HZ-15, HZ-25, HZ-29, HZ-64 | Chassis and towing |
| **SAF-06** Everything is rated for the load | Not met yet | **none** | VT-02 (part, already misses), VT-03 (part, already misses), VT-04 (not started) | PT-02, PT-03, PT-11 | HZ-02, HZ-29 | Chassis and towing |
| **SAF-07** Rear end seen and safe to hit | Not designed | **none**; steps R5; no part | **none** | **none** | HZ-30 | Chassis and towing |
| **SAF-08** Nothing comes loose | Not studied | [DEC-030](../decisions/DEC-030.md); steps W1, I2, G1, G5; no part | VT-07 (part), VT-24 (not started) | PT-03, PT-32, PT-33, PT-31 | HZ-03, HZ-24 | Structures |
| **SAF-09** No electric shock | Not met on published data | [DEC-024](../decisions/DEC-024.md); steps T4, E8, E4, E5, E7 | **none** | PT-17 | HZ-04, HZ-20, HZ-38, HZ-47, HZ-50, HZ-59 | Electrical power |
| **SAF-10** Time to get out of a fire | Not studied | [legal-three-trailers](../reports/gate-1/legal-three-trailers.md), [fire-and-escape](../reports/gate-3/fire-and-escape.md), [fire-options](../reports/gate-3/fire-options.md); steps I4 | VT-14 (misses), IT-22 | **none** | HZ-05, HZ-23 | Safety |
| **SAF-11** Drinking water stays clean | Partly met | [DEC-023](../decisions/DEC-023.md); steps W3, W7, D3 | VT-17 (part), IT-12 | PT-21 | HZ-06 | Water |
| **SAF-12** No Legionella | Not met | [DEC-023](../decisions/DEC-023.md), [tap-temperature](../reports/gate-3/tap-temperature.md); steps W7 | IT-05, IT-24 | PT-21 | HZ-07 | Water |
| **SAF-13** Caught water is not drinking water | Not designed | **none** | IT-11 | PT-21 | HZ-21 | Water |
| **SAF-14** Air to breathe at night | Partly met | [fire-and-escape](../reports/gate-3/fire-and-escape.md), [fire-options](../reports/gate-3/fire-options.md); steps C1, C4 | VT-16 (misses), IT-13, IT-16, IT-22 | PT-15, PT-19 | HZ-08, HZ-53, HZ-62, HZ-66 | Climate |
| **SAF-15** Acid stays put | Partly met | **none**; steps W7, D2 | VT-17 (part), IT-01, IT-04 | PT-09, PT-32, PT-29, PT-31 | HZ-09 | Garden and dosing |
| **SAF-16** Stands safely when parked | Not studied for the gooseneck | **none**; steps S11, R4; no part | **none** | PT-28 | HZ-10 | Structures |
| **SAF-17** Wind when parked | Not met | **none**, DEC-031 (not here yet); no part | VT-07 (part) | PT-34, PT-25 | HZ-16, HZ-31 | Structures |
| **SAF-18** No scalding | Not designed beyond the concept | [tap-temperature](../reports/gate-3/tap-temperature.md); steps W5 | **none** | PT-08 | HZ-11, HZ-40 | Water |
| **SAF-19** Food is safe to eat | Not started | [vt-21-food-year](../reports/gate-3/vt-21-food-year.md); steps G6 | **none** | PT-01 | HZ-12 | Food science |
| **SAF-20** No mold or spores | Not designed | **none**; steps G4; no part | VT-08 (misses) | PT-01 | HZ-13 | Climate |
| **SAF-21** Heat with nobody there | Not met | [DEC-029](../decisions/DEC-029.md); no part | VT-23 (not started), IT-25 | **none** | HZ-14, HZ-53, HZ-54 | Building physics |
| **SAF-22** Cold with the power lost | Not met | [DEC-017](../decisions/DEC-017.md), [DEC-023](../decisions/DEC-023.md) | VT-13 (part), IT-25 | PT-08 | HZ-22, HZ-26, HZ-44, HZ-54 | Climate |
| **SAF-23** Backup heater and hood do no harm | Not designed beyond the concept | **none**; steps C1, C3 | IT-02 | PT-19 | HZ-27, HZ-28, HZ-62, HZ-66 | Climate |
| **SAF-24** No ultraviolet light on people | Not designed | **none**; steps W5; no part | **none** | **none** | HZ-17 | Water |
| **SAF-25** Refrigerant leak | Not met | **none**; steps C2, G5 | IT-03 | PT-20 | HZ-18 | Climate |
| **SAF-26** Work on the roof | Not designed | **none**; steps S6, E4; no part | VT-19 (misses) | PT-16 | HZ-19 | Service |
| **SAF-27** Does not roll away | Not studied | **none**; steps R8; no part | **none** | PT-12 | HZ-32 | Chassis and towing |
| **SAF-28** Gooseneck: room to turn and a way out | Not met | [legal-three-trailers](../reports/gate-1/legal-three-trailers.md); no part | **none** | PT-30 | HZ-33 | Chassis and towing |
| **SAF-29** Snow and people on the roof | Partly met | [DEC-005](../decisions/DEC-005.md); steps S6; no part | **none** | PT-02, PT-16 | HZ-34 | Structures |
| **SAF-30** Does not roll over | Not studied on springs | **none**; no part | **none** | PT-13, PT-24 | HZ-35 | Chassis and towing |
| **SAF-31** Tyre, hub and wheel failure | Not designed | **none**; steps R8; no part | **none** | PT-24, PT-31 | HZ-36 | Chassis and towing |
| **SAF-32** Stays attached if the coupler fails | Not designed | **none**; steps R4; no part | **none** | PT-12 | HZ-37 | Chassis and towing |
| **SAF-33** Loop shower is clean | Not designed beyond the concept | [DEC-023](../decisions/DEC-023.md); no part | **none** | PT-10 | HZ-39 | Water |
| **SAF-34** Water heater cannot burst or burn dry | Not designed beyond the concept | [DEC-023](../decisions/DEC-023.md), [tap-temperature](../reports/gate-3/tap-temperature.md); steps W5 | IT-06 | PT-08 | HZ-41, HZ-42 | Water |
| **SAF-35** Cracked tank | Not designed | [DEC-023](../decisions/DEC-023.md); steps W1; no part | IT-17 | PT-29 | HZ-43, HZ-23 | Water |
| **SAF-36** No falls from the raised bed | Not designed | **none**; steps I3; no part | **none** | PT-06, PT-16, PT-30 | HZ-45 | Industrial design |
| **SAF-37** House stays on its frame | Not met | **none**; steps S3, R8; no part | VT-02 (part, already misses) | PT-03 | HZ-46 | Chassis and towing |
| **SAF-38** Hitch load measured before every trip | Not met | [DEC-020](../decisions/DEC-020.md), [DEC-030](../decisions/DEC-030.md); steps R7; no part | VT-01 (misses) | PT-23 | HZ-25, HZ-48 | Chassis and towing |
| **SAF-39** No chemicals at the power bay | Not met | [DEC-024](../decisions/DEC-024.md); steps D2 | IT-01 | **none** | HZ-49 | Electrical power |
| **SAF-40** Two ways out of every sleeping area | Not met | [fire-and-escape](../reports/gate-3/fire-and-escape.md); steps S9 | VT-14 (misses) | PT-06, PT-30 | HZ-05, HZ-33, HZ-66 | Safety |
| **SAF-41** Protections are tested | Not designed | [tap-temperature](../reports/gate-3/tap-temperature.md), [service-and-setup](../reports/gate-4/service-and-setup.md); steps K2, R6; no part | **none** | PT-30 | HZ-55, HZ-58 | Safety |
| **SAF-42** Diesel is stored safely | Not designed | **none** | **none** | **none** | HZ-63 | Climate |
| **SAF-43** Somewhere to go | Not designed | **none** | **none** | PT-30 | HZ-65 | Safety |
| **SAF-44** Alarms are told apart | Not designed | [fire-options](../reports/gate-3/fire-options.md); steps I4; no part | **none** | PT-06, PT-30 | HZ-67 | Software and controls |
| **SAF-45** Going back in | Not designed | **none**; no part | **none** | PT-30 | HZ-68 | Safety |

## Law

| Requirement | Standing | Design item | Virtual test | Real test | Hazard | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| **LEG-01** Truck and driver | Not met | [DEC-020](../decisions/DEC-020.md); steps R7 | **none** | PT-23 | – | Compliance |
| **LEG-02** Body size | Met on paper | **none** | **none** | **none** | – | Compliance |
| **LEG-03** Label and lights | Not met | **none**; steps R5 | **none** | **none** | – | Compliance |
| **LEG-04** Greywater | Met on paper | [DEC-016](../decisions/DEC-016.md) | **none** | PT-21 | – | Compliance |
