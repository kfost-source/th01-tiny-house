# Gates 1 to 5: what the brief asks, what exists, what is missing

2026-12-25, 02:00 UTC, `main` at 17aa5fd. For handing out the remaining work.

**No gate is closed. The owner chose the shorter gooseneck on 2026-12-25; gates 1 and 2 now wait for the weight. In gates 3 to 5 most papers exist as first drafts, but there is no house in CAD, and so no drawings, no final weight and no finished visuals.**

**Exists** = a file was opened and holds what is asked, at concept level. **Part** = opened, but incomplete. **None** = no file found on any of the branches at GitHub. Nothing here means reviewed or correct. Work that is only on a thread's own disk is not seen.

| Gate 1, requirements | State | Where | Missing |
| --- | --- | --- | --- |
| Requirement set, each testable | Exists | main, `requirements/` | 67 with pass limits, all still "Draft". Update in `gate3/rules-next`, not at GitHub yet |
| Traceability matrix | Exists | `gate3/traceability` | Every requirement now has a test or a check written down; 13 have no numbered virtual test, 37 nothing designed or no file that names it |
| Legal path | Exists | main, `reports/gate-1/legal-path.md` | NFPA 1192 and the electrical code unread; list of trucks by rating |
| Budgets close, 10% weight margin | **Not met** | main; newest in `gate1/weight-gooseneck` | Today, before the weight plan, the chosen gooseneck is 1.2% over the limit in the middle estimate (frame not final, not reviewed). Power closes only with a smaller harvest |
| Hazard list | Exists | main, `safety/hazard-list.md` | All open |

| Gate 2, concept | State | Where | Missing |
| --- | --- | --- | --- |
| Three different layouts, scored | Exists | main, `layout/` and `interior/` | Both sets are for older trailers |
| For each: section, outside view, food, daylight, energy, water, range, set-up time, sun path | Part | main; finalists in `gate2/interior-short` | Section and pictures for one layout only. **No sun path for any**; range is in `gate2/towing-range` |
| Models: food, daylight, energy, water, weight, towing | Exists | main; sway `gate2/sway-105`, frame `gate1/neck-frame` | Damp, heat and dark days still on the old floor plan (`gate1/dark-days`) |
| One layout chosen by the owner | Part | trailer chosen 2026-12-25; plan in `gate2/interior-short` | The final floor plan |

| Gate 3, preliminary design | State | Where | Missing |
| --- | --- | --- | --- |
| Interface sheets, signed off | Part | main, `interfaces/` ICD-01 to 07 | 29 of 55 mismatches open, none closed. **No sheet for:** shell and chassis, solar roof and structure, towing and water tanks, garden and sleeping place |
| L2 models, parity | Part | main, `cad/`; house script in `gate2/house-scripts` | 38 loose parts and 86 joints match in FreeCAD, STEP and Blender; the script draws only made-up bodies. House, new frame and **Onshape** never done |
| First simulations | Part | main and branches | 21 of 25 virtual tests run at least in part, see [list](gate-4/virtual-tests.md) |
| Failure analysis | Part | main, `safety/fmea.csv` | Trailer, frame, shell, garden and dosing. **No fault trees** |
| No open high hazard | **Not met** | main; `gate3/protections` | 72 single failures hurt or stop something people need |
| Controls and software | Part | `gate1/controls` | Report still holds unfilled places ("@@72@@"). **No program for real controllers, no home server, no update and recovery procedure** |
| Security model | None | – | Its thread runs; nothing at GitHub yet |

| Gate 4, critical design | State | Where | Missing |
| --- | --- | --- | --- |
| L3 models | None | – | All |
| All virtual tests pass or have an accepted plan | **Not met** | `gate4/test-campaign` | None passed in full; 21 have a next step, no plan is accepted. VT-04, 10, 23, 24 not started on main; first runs of 10 and 23 in `gate5/digital-twin` |
| Drawings | None | – | General arrangement, sections, parts with tolerances, exploded view |
| Electrical package | Part | main, `electronics/power/` | One-line diagram and wire table with breakers exist. **No panel schedule, harness drawings or board files** |
| Water package | Part | main, `water/` | Diagram exists. **No isometrics; no sampling plan for drinking water** |
| Climate package | Part | main; pipe sleeves `gate2/refrigerant-sleeves` | Loads and units exist. **No duct drawings; control sequences only inside the control code** |
| Garden package | Exists | main, `garden/` | Yields unproven; dosing sheet lacks road mounts |
| Parts list | Part | main, `bom/` | 44 lines, 33 with a price; no full list from CAD |
| Build plan, jigs, guide, cost | Exists | main, `manufacturing/`, `docs/build-guide/` | 15 blockers. Inspection plan and savings in `gate4/cost-savings` |
| Physical test plan, rebuild | Exists | `gate4/test-campaign` | Nothing started. Clean rebuild passes on Linux, on Windows without the CAD builds |
| 7% weight margin | **Not met** | `gate1/weight-gooseneck` | As gate 1 |
| Human reviews booked | None | question sheets in `gate4/test-campaign` | On hold: the owner wants nobody contacted yet |

| Gate 5, virtual acceptance | State | Where | Missing |
| --- | --- | --- | --- |
| Twin runs all six stories | Exists | `gate5/digital-twin` | First version, runs the control code of `gate1/controls` |
| Twin meets the top requirements | **Not met** | same | Power, humidity, cooling and water fail |
| Visuals match the CAD | Part | main, `gate2/interior-short` | Concept pictures only. **No 90-second film, walkthrough, cutaway, one-page specification or shared CAD link** |
| Owner documents | Part | main, `handbook/`, 9 cards, 5 routines | **Quick start and end-of-life plan.** List of protections in `gate3/protections` |
| Solar home package | Part | main, `gate1/dark-days` | Daylight maps and overheating exist. **No parking guide by season and latitude, no glass and shade schedule** |
| Public release | Part | main | No tag or release; [gaps](gate-4/concept-0.1-gaps.md) |

## What can be handed out now, before the final plan

Most useful first (my judgement):

1. **Finish the control report and merge the controls branch.** The twin and several tests stand on it.
2. ~~Traceability table~~: made, `requirements/traceability.md`.
3. **Failure analysis for garden and dosing,** then fault trees for fire, carbon monoxide and charging in frost.
4. **Interface sheet garden and sleeping place;** then the other three for the chosen trailer.
5. **Drinking water sampling plan;** panel schedule; control sequences for climate written out.
6. **Update and recovery procedure,** then the program for real controllers.
7. **Quick start, end-of-life plan, parking guide, glass and shade schedule.**

**Waits for the final plan and frame:** house CAD, frame drawings, final weight, sway and climate reruns, duct, harness and pipe drawings, film. **Waits for the owner:** what comes out of the house for weight, license table, Onshape key (reported saved, never used; not needed before version 1.0.0), any contact with professionals.

## How this was checked

Requirements, test, interface, safety, cost, garden, handbook and CAD summary files were opened at the start or in the part that matters, not read to the end. Pictures, `.blend`, `.FCStd` and `.step` files sit in large-file storage that cannot be reached from the cloud: seen only as copies or through their check reports. "None" rests on a search of file names on all branches plus word searches on `main`. Not reviewed by anyone else.
