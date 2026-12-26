# Can Gate 1 close?

2026-12-24. Covers job 6 of the [work plan](../gate-1-plan.md) and the whole gate.

## Verdict: go, with conditions. The present gooseneck fails the weight test

**Later figures, 2026-12-24 evening, in review with the chassis: 5,334 kg (5.9%) for the shorter gooseneck and 5,285 kg (6.8%) for the bumper-pull with a longer tongue. None keeps the 10% rule today, by 231 and 182 kg.** The present, 8.6 m gooseneck is dropped for its weight. A savings plan is being made.

**Earlier likely weights** (DEC-028, `sim/weight/gooseneck/trailers.txt`, reviewed once, later runs not reviewed again; CALCULATED from ASSUMED parts, everything is still to be weighed):

| Trailer | Ready to tow | Margin to 12,500 lb | 10% rule |
| --- | --- | --- | --- |
| Present gooseneck | 5,368 kg | 5.3% | Unmet, 265 kg over |
| Gooseneck 1.0 m shorter | 5,161 kg | 9.0% | Unmet, 58 kg over |
| Bumper-pull, 8.0 m body | 4,966 kg | 12.4% | Met on paper, 137 kg to spare |

The owner has been asked which one. The shared numbers (`params/th01.yaml`, revision 11) still add up to 5,175 kg and change with that choice.

Concept work (Gate 2) may go on, on paper. **The gate is not fully closed until condition 2 is met**, because it asks for a 10% weight margin and no trailer checked in detail shows one. Nothing may be bought, built or towed on this verdict.

| What the gate asks | Result | |
| --- | --- | --- |
| Every requirement can be tested | Yes, on paper. All 68 have a pass limit with a number, a proof, an owner and a source label. Two are judged against lists that exist only as a first draft, see condition 7 | **Pass** |
| 10% weight margin | **No** for the present gooseneck: 5.3%. The bumper-pull kept it in the table above, but not in the later figures. No frame has been checked in detail at its weight | **Unmet** |
| Power and water budgets | Full growing needs 26 to 30 kWh/day, and by the water study another 1.3 for hot water, and the sun gives less for most of the year. Only Denver and Phoenix have full-growing months; Seattle, Minneapolis and Atlanta never do. With the garden cut back it closes except in winter: short by up to 9.2 kWh/day in Minneapolis and 5.9 in Seattle, where the brief allows outside power. A 200 L water fill lasts 3.2 days | **Closes only with a smaller harvest** |
| Legal path chosen | Yes: build and inspect to NFPA 1192, the RV standard. Where people may live in it is decided place by place. The published standard is still unread | **Pass**, with condition 9 |

Weights are CALCULATED from ASSUMED parts, power is SIMULATED. The gooseneck figures are concept level: its study was reviewed, then corrected and checked by its author only. The sway study was reviewed too; its corrections were tested, second review still due.

"Can be tested" is not "met". Few requirements are met so far, and none by a measurement.

## Where the 68 requirements stand

| Standing | How many | Which |
| --- | --- | --- |
| Met on paper | 2 | LEG-02, 04 |
| Partly met | 9 | SYS-004, 005, 013, 015, SAF-03, 11, 14, 15, 29 |
| **Unmet** | 25 | SYS-001 to 003, 006, 007, 009, 011, 014, SAF-04, 06, 09, 10, 12, 17, 21, 22, 25, 28, 36 to 40, LEG-01, 03 |
| Still to be designed, or only as a concept | 19 | SAF-05, 07, 13, 18, 20, 23, 24, 26, 31 to 35, 41 to 46 |
| Not studied or not started | 13 | SYS-008, 010, 012, 016 to 018, SAF-01, 02, 08, 16, 19, 27, 30 |

Humidity, daylight and escape were met on floor plan B of the old trailer. **The gooseneck has another shape and about 20% more shell, so these must be shown again, and so must every figure here on heat, cold and power.** By the reviewer's hand sum the 3.5 kW backup heater has no reserve left in the bigger body.

The twenty-five that are unmet. Heat, storm, glue and frame figures marked * are provisional, their reviews are still running:

| Requirement | Now | Asked |
| --- | --- | --- |
| SYS-001 Weight | 5.3% on the present gooseneck | 10% until preliminary design closes |
| SYS-006 One failure | 72 of 116 failures looked at can alone hurt somebody or stop something people need | None may |
| SYS-007 By hand | First list made. Seven hand controls or signs are missing | Every automated function |
| SYS-011 Escape | No safe second way out of the raised bed, more than 1.9 m above the road | Two ways, without power or tools |
| SAF-28 Room to turn | 117 mm to the cab on level ground, gone at about 7 degrees of tilt | 75 mm at 6 degrees |
| SYS-014 Harvest | 595 to 745 g/day from March to October, short in every city. The winter 300 is met | 800 and 300 g/day |
| SYS-003 Three days without sun | Ordinary Energy saver never reaches 72 hours on six packs. A stricter step without hot water, drying or cooling does not always do so in a Minneapolis January; the hours are being rerun. In hot weather it is not survivable: 44 to 48 °C in a Phoenix July * | 72 hours in every month with an aged battery |
| SAF-38 Hitch load before every trip | All cargo at the front wall overloads the hitch on every trailer studied; loads being recalculated. No loading plan | 1,167 kg shown at most, 18.7 to 20.2% shown |
| SAF-40 Two ways out of every sleeping area | The raised bed has only its stairs | Two separate ways, with a way down to the ground |
| SAF-39 No chemicals at the power bay | The dosing machine sits below the bay in floor plan B | Written acceptance by its maker or a fire engineer, or another place |
| SYS-009 Leaks | Stopped in about 38 seconds with all taps shut. Not known while a tap runs. A leak at the drinking tank cannot be shut off by itself | 60 seconds, always |
| SAF-09 No electric shock | No listed arc detector; preferred solar controller is stated for 40 °C; the earth-fault device is found on paper only | Listing or written acceptance, 55 °C |
| SAF-12 *Legionella* | Hand taps cannot flush by themselves | Automatic flush after 3 days |
| SAF-06 Rated for the load | Rails and neck pass at concept level. The open hitch beam failed in twist, 0.3 to 0.5 *; a closed box replaces it. Twist at the hangers is open. Neck corner, bolts, axle tube and brakes are still to be checked | 12,500 lb with full life |
| SAF-10 Time to get out of a fire | After the alarm 30 to 55 seconds are left in the gooseneck, 43 to 110 in the bumper-pull; two people need 45 to 65 * | 180 seconds or more |
| SAF-04 Brakes | Staying in the lane on a wet road is still to be shown for either trailer *. No anti-lock designed | In its lane, wet or dry |
| SAF-36 Stairs to the raised bed | 230 mm deep, edge to edge | 250 mm |
| SYS-002 Set-up time | Six anchors alone take two people about an hour * | One person, 20 minutes |
| SAF-25 Refrigerant leak | A full leak in the garden reaches about 39% of what can burn; in the latest sum a one-minute leak still gives 46% on the room floor * | 25% |
| SAF-17 Wind when parked | Could tip from 22 m/s when lightest, slide from 17 on wet ground *. No anchors designed | 45 m/s with anchors, fitted before any gust of 15 m/s |
| SAF-37 House stays on its frame | Without the glue the frame does not hold the body at 0.5 g sideways * | 1.5 with all glue gone |
| SAF-21 Heat when the cooling fails | 41 to 49 °C in July | Sleeping area at 35 °C and wet-bulb 26 °C or less for 24 hours |
| SAF-22 Cold with the power lost | Tanks and battery under the floor freeze; bare pipes in about 9 minutes at -18 °C with no heat | No freezing for 24 hours untouched and 72 with refilling, drained in 10 minutes |
| LEG-01 Truck and driver | One truck fits on paper, no list | List by the makers' ratings |
| LEG-03 Label and lights | No weight can go on the label yet | Label that matches the frame |

## Conditions

1. **Settle the trailer first.** The gooseneck with a bed over the truck was chosen partly because it looked steadier. The finished sway study does not support that, and it misses the weight rule, the second way out and the cab clearance. The bumper-pulls score higher, but no trailer keeps the 10% today, and their sway study is still in review. Run it, score again, then decide with the owner. The towing speed is decided: 88 km/h (55 mph) at most (DEC-030).
2. **Bring the weight back to 10% margin** (DEC-028): no trailer keeps it today. Take 231 kg out of the shorter gooseneck or 182 kg out of the bumper-pull.
3. **Check the gooseneck in detail:** neck corner, twist, axles, brakes that cannot lock, legs, side wind, and softer tyres in the sway model. The limit stays 88 km/h, at least 18% on the hitch and at most 100 kg of loose things over the truck. Locked house wheels in a gentle turn swing the house out, so this comes first.
4. **Find a safe second way out of the raised bed.** If there is none, nobody sleeps there and the trailer choice is open again.
5. **Settle the harvest against weight and power** (DEC-021). 800 g/day is missed in every city. The owner decides on the target after the trailer is chosen; until then it stays.
6. **Find a second way to keep one place cool** when the main cooling fails. Until then nobody who cannot leave alone, pets included, may stay behind when the forecast is above 30 °C, and everyone leaves after 30 minutes without cooling or at 30 °C in the rooms, whichever is first. At a hard noon that takes about 15 minutes *. A power-saving mode for hot weather must keep cooling on.
7. **Close the gaps of the first failure analysis** (`reports/gate-3/failure-analysis.md`), those that can hurt somebody first, and finish its two lists (SYS-006, SYS-007). Decide with the owner whether the 72 sunless hours may be met by a stricter step than Energy saver, which is weaker than the brief, and check that people can live safely in it.
8. **Settle the open water points** (DEC-023): emptying before frost, leaks while a tap runs, and flushing. The loop shower stays locked off until germ tests pass.
9. **Read the published NFPA 1192 and NFPA 70** before the exits, gas, fuel and electrical details are frozen.
10. **All 70 hazards are still open.** 62 of them could badly hurt or kill. None of those may be open at Gate 3.

## What would turn this into a no-go

- No trailer carries the house at 10% margin, and nothing more can be taken out.
- The published RV standard asks for something this floor plan cannot give.
- The owner's must-haves on food, light and weight turn out not to fit together.

## Evidence

- [System requirements](../../requirements/system.sdoc), [safety and legal requirements](../../requirements/safety-and-legal.sdoc), [compliance matrix](../../requirements/compliance-matrix.csv)
- [Hazard list](../../safety/hazard-list.md), [risk register](../../safety/risk-register.md)
- [Combined studies](combined.md), [floor plan](layout.md), [chassis](chassis.md), [weight](weight-savings.md), [heat, moisture and water](2-moisture-heat-water.md), [legal path](legal-path.md)
- [Water system](water-system.md), [gooseneck sway](gooseneck-sway.md)
- [DEC-019](../../decisions/DEC-019.md), the weight limit; [DEC-020](../../decisions/DEC-020.md) and [its study](gooseneck.md), the gooseneck
- `tests/test_requirements.py` checks that no requirement lacks a limit, proof, owner or hazard link. It cannot judge whether a limit is a good one.

## Review

A separate reviewer, not the author, read the set as it then stood (51 requirements, 34 hazards) on 2026-12-24 and made 15 findings, 8 of them serious. All were acted on:

- **The verdict was too kind.** It called the weight test passed at 23%. It is unmet.
- **Missing hazards:** rollover, tyre or wheel failure, and the house coming off the hitch. Added as HZ-35 to HZ-37 with SAF-30 to SAF-32.
- **Limits that could not fail or were too soft:** sway, solar shutdown, heat with nobody there, storm on open panels, refrigerant, battery gas, cold water and *Legionella*, fans with the heater, harvest in months when crops rest. All tightened.
- **The frame** was described as good for 10,000 lb, though parts of it miss their life there.
- **A bumper hitch** was said to work up to 11,000 lb. At the planned hitch share it stops at 10,000 lb.

The same reviewer then checked the corrections and the gooseneck's figures and made 8 more findings, also acted on. The largest: the reasons for choosing this gooseneck are weaker than written, now condition 1. Others: a chain limit that could not be met, a hitch-load window too tight for its sensor, rollover called partly met without support, the backup heater sized for the smaller house, and falls from the raised bed missing.

The reviewer agreed with going on under conditions, for concept work on paper only. The last corrections were tested, second review still due.

A second reviewer read the later rules (SAF-37 to SAF-41, HZ-46 to HZ-59 and those they changed) the same day: 27 findings, 8 critical. **The worst: a rule let heat come back by itself after a false alarm, which could have restarted a burner that makes carbon monoxide.** Now a person must reset it. Others: a shock limit no house could meet, a water heater without a second cut-out, fuel for three days with a heater battery for one, loading figures that broke their own limit. Acted on, except the wind limit for anchors, which waits for the shell study. The reviewer then rechecked the corrections, SAF-42 to SAF-44 and HZ-62 to HZ-67, and found 7 more points, also acted on; those last changes were tested, second review still due. One stays hard: after a carbon monoxide alarm below about -25 °C nothing aboard can heat the house, so people must leave and the water must drain by itself.

## Limits of this verdict

- Everything is still to be built, weighed and measured. No engineer, authority or supplier has been asked.
- Many pass limits are the team's own first choice, marked ASSUMED, some from memory. Fire, electrical, water, refrigeration and trailer professionals must confirm the ones on safety.
