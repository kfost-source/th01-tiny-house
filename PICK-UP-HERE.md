# Pick up here

For whoever goes on with TH-01, a person or an AI agent. Written 2026-12-28, when the project was put into the archive. Read this page first, then [the last part of the status page](reports/STATUS.md#where-to-pick-up-open-points-and-next-tasks-2026-12-29-at-the-archive). Where the two differ, the status page counts.

## What TH-01 is

An open design for one towable house for two people that grows food inside and makes its own power. A short gooseneck trailer with a 7.4 m body, the bed over the truck, six solar panels on the roof, 23.6 kWh of battery in the floor, a garden along the sun side fed by the owner's own dosing machine.

**It is a design on paper. Nothing is built, bought or measured. Living in it, sleeping in it, starting its battery and towing it are forbidden today.**

## Where the results are

| You want | Open |
| --- | --- |
| The house in 3D | `cad/freecad/`, `cad/step/`, `cad/blender/`: `th01-house-draft-v13`, and `-home` for the house parked. Tables: [report](reports/gate-2/house-draft-v13.md) |
| House with a truck | `th01-house-with-truck` in the same folders. A concept: [today's Rivian R1T may not tow this house](reports/gate-2/concept-truck.md) |
| Pictures | `reports/gate-2/house-draft-v13/`, `cad/truck/pictures/` |
| What was done, newest first | [reports/STATUS.md](reports/STATUS.md) |
| Why something was chosen | [decisions/](decisions/), one file each |
| Rules, dangers, failures | [requirements/](requirements/), [safety/](safety/) |
| Every shared number | [params/th01.yaml](params/th01.yaml), revision 35, and only there |
| Weight, line by line | [gooseneck-weight.md](reports/gate-1/gooseneck-weight.md), list in `sim/weight/chosen/items.yaml` |
| How to live in it, how to build it | [handbook/](handbook/README.md), [manufacturing/](manufacturing/README.md), both drafts for reading |
| Control program and home server | [software/](software/), for simulation only |

The large house models are not in the repository; they lie in the owner's project folder. `cad/route/build.py` draws them again from the numbers, see [cad/route/README.md](cad/route/README.md).

## What the owner has settled

Leave these closed unless the owner opens them.

- **12,500 lb (5,670 kg) at most, with everything aboard.** Belongings do not come out to pass a check.
- **Safety of people comes first,** before weight, food and speed.
- **As much food as possible, many crops,** not only salad.
- **Lots of daylight.** All windows and the 2 m² skylight stay. A winter mode that saves power is fine.
- **Short gooseneck, bed over the truck, body 2,420 mm wide.** Towed at 55 mph (88 km/h) at most (DEC-030).
- **Solar panels on the roof only,** and no set-up or pack-away step except one that protects people (DEC-093).
- **Leaving in about 1½ hours** is the aim (DEC-094).
- **The battery rides in the floor. The dosing machine stays exactly as it is.**
- **Design and simulate first.** Nobody outside is contacted yet.
- **Every part is drawn by us,** no files of makers. Onshape comes with version 1.0.0, not before.
- Pages use positive wording with clear warnings.

**Ask the owner before** spending money, contacting anyone, publishing anywhere but this repository, changing the license, or calling anything safe, certified or road legal. For small choices that are easy to undo: choose, write it down, go on.

## Where it stands

| | Value | How sure |
| --- | --- | --- |
| Weight, middle estimate | 5,669 kg, **1 under the limit, so nothing is to spare** | CALCULATED from mostly ASSUMED weights. 50% odds of being under; the margins of 10 and 7% are unmet |
| Weight on the hitch | about 1,166 kg, most allowed 1,225 | CALCULATED |
| Truck in every rule | Ford F-350 7.3 | SOURCED ratings, to be weighed |
| Food | 343 g a day if a hookup carries the whole house, 202 with part of the garden, **practically none without a hookup** | CALCULATED from ASSUMED yields |
| Days a year that need outside power | 182 to 278 without the garden, 258 to 329 with it | SIMULATED, five cities |
| Leaving, two people | 2:07 on the day, or 1:49 with 28 minutes the evening before | ASSUMED minutes |
| Fire under the floor | about 2 minutes as drawn, about 6 with boards on the rails, **30 asked** | CALCULATED, coarse |
| Single failures | 85 of 160 can hurt somebody or stop something needed | read, not tested |

MEASURED: nothing.

## Still forbidden

| Forbidden | Until |
| --- | --- |
| Sleeping aboard, naps too | a fire engineer has judged battery gas, bed fire and fire under the floor, and the ways out are tried |
| Towing | the open towing rules hold and the real house has been weighed |
| Starting a battery half | the box proves its contactor is open and an electrician has judged the start |
| Power on while the ground straps are on | an electrician has judged it |
| Garden or dosing water in any house drain (**deadly gas**), filling a garden loop, acid aboard | the garden water's own way outdoors is built and tried |
| Dirty-tank valves and hoses with the shore plug in | always |
| Showers | the dirty tanks' roof vents stand and are tried |
| Hot water | a draw from rest is measured at the tap |
| Opening a gas valve of the climate units | every condition of step C5 is met |
| Being aboard at 3 °C or colder, measured or forecast | the warm trays pass a cold test |
| Travelling with the outdoor units mounted | shaker test PT-55 |
| Building the axle hangers | drawing, shaker test PT-58 and an axle maker's word |
| Using the rear steps, or counting a folding step as a way out | mock-up, load test and wet electric test |
| Using the control program on real parts | its open faults are mended, read and run |

Rules and pages behind each line stand in the status page. No rule is loosened to pass a check.

## Next tasks, in this order

**First of all run the whole test set:** `python -m pytest tests -q`. The owner had the long runs stopped on 2026-12-29. On the joined state 30 of 179 test files ran: 1,769 tests passed, 1 failed (`test_cad_route.py`, only for a user with root rights). The other files last ran on earlier states of the same collection and passed there; [the table](reports/STATUS.md#tests-at-the-archive-run-the-whole-set-first) says which.

1. **Take weight out on paper.** `sim/weight/chosen/`, `params/th01.yaml`, [what comes out first](reports/gate-1/gooseneck-weight.md).
2. **Fire under the floor.** Draw the rails' fire boards (`rail_fire_boards` in `sim/floor-pack/dec-055.yaml`), then the nine tasks at the end of [this page](reports/gate-3/rail-heat-at-the-hangers.md).
3. **Control program.** Open faults and next tasks stand in order in the section [Ninth round](reports/gate-1/controls.md#ninth-round-calls-for-what-nobody-noticed-the-main-valve-by-wire-the-first-night-hour) of its page. Round 9 has had no fault run yet: the known figures (306 of 43,220 cases fail, 14 silent) belong to round 8. The mends of round 9's last twenty findings were read by their author only. So: a fresh reader, then the fault run (`sim/controls/rerun_failed.py`).
4. **House draft 14.** Folding steps from `sim/quick-steps/turnover.yaml` ([parts](reports/gate-2/quick-steps-parts.md)), rail boards, garden water's pipe and relay box, both filling converters, stronger front arms, plate for the front door's stay, bolts of the hangers, inlet of the low power box 2 mm higher. Start from `cad/route/models/`; the report of draft 13 has CAD's own list.
5. **Rear steps:** handrail, first grip, computer model of the side plates, then the wooden mock-up and load tests.
6. **Trailer:** crush run of the rear guard, front arms read by a second person, front legs under full snow, sway with the load further off centre. `sim/gooseneck/`, `sim/towing/`.
7. **Garden water's way:** hole in the wall, flow switch, level contacts, trial with clean water (P-82, P-84).
8. **Wiring:** leg contacts in the START line, tilt alarm and step switch, bench trial of the 8 A converter, a stop at 14 A on a 15 A outlet, relays that draw less, type of solar controller.
9. **Quick departure:** a timed trial.
10. **Protections without a part:** 53 of 80, [most dangerous first](safety/missing-parts.md).
11. **Real tests:** 76 planned, none started, [in order](reports/gate-4/physical-tests.md).

**Fire model of the rooms, easily missed:** [sim/fire-model](sim/fire-model/README.md) has 2 of 30 cases run. Both coarse runs of a bed fire leave about 50 to 60 seconds after the alarm where the hand sums had 114 and 158. The shorter time counts until somebody has checked. A second reader and the fine pair come before anybody relies on the hand sums.

## How to work

- **Start** with this page, the end of the status page, and the decisions that touch your task. The owner also has a private brief beside this folder; it stays private.
- **One task, one branch.** Two people or agents never change the same CAD file, number or page at once.
- **Tag every number** MEASURED, SIMULATED, CALCULATED, SOURCED or ASSUMED. Make a hand estimate before a large run and compare.
- **Anything about safety, weight, power or water gets a separate reader** who is not its author. Many of the last corrections were read by their author only, and the battery gas pages had no separate reader at all.
- **After a change** run the table scripts named in the status page, then `python -m pytest tests -q`. `python tools/rebuild.py` checks everything in about 80 minutes.
- **Before a commit** run Gitleaks. Nothing private goes in: names, places, keys, paths of a private computer.
- **CAD, simulation and firmware** need the owner's engineering tools; load them first. One CAD program at a time.
- **Free numbers** for new decisions, hazards, rules and tests stand at the end of the status page.

## Branches worth knowing

Everything finished is in `main`. Two old branches stay outside on purpose: `gate2/shell-v1`, a first drawing of the shell that has been replaced, and `gate3/controls-2-tests`, tests that fail on purpose on an old program. Other branches are history, already contained in `main`.
