# Can Gate 1 close?

2026-12-24. Covers job 6 of the [work plan](../gate-1-plan.md) and the whole gate.

## Verdict: go, with conditions. The weight test is not passed yet

Concept work (Gate 2) may go on, on paper. **The gate is not fully closed until condition 1 is met**, because it asks for a 10% weight margin and no checked trailer shows one. Nothing may be bought, built or towed on this verdict.

| What the gate asks | Result | |
| --- | --- | --- |
| Every requirement can be tested | Yes, on paper. All 54 have a pass limit with a number, a proof, an owner and a source label. Two are judged against lists still to be written, see condition 5 | **Pass** |
| 10% weight margin | **No.** On the reviewed gooseneck frame the likely house is 5,160 kg against 5,670, a margin of 9.0%, 57 kg short. On the frame as drawn it is 4,368 kg, which is 23% under the new limit but only 3.7% under the 4,536 kg that frame was analysed at | **Not met** |
| Power and water budgets | Full growing needs 26 to 30 kWh/day and the sun gives less for most of the year. Only Denver and Phoenix have full-growing months; Seattle, Minneapolis and Atlanta never do. With the garden cut back it closes except in winter: short by up to 9.2 kWh/day in Minneapolis and 5.9 in Seattle, where the brief allows outside power. A 200 L water fill lasts 3.3 days | **Closes only with a smaller harvest** |
| Legal path chosen | Yes: build and inspect to NFPA 1192, the RV standard. Where people may live in it is decided place by place. The published standard is still unread | **Pass**, with condition 6 |

Weights are CALCULATED from ASSUMED parts, power is SIMULATED. The gooseneck figures come from DEC-020; they are not in the shared numbers yet.

"Can be tested" is not "met". Few requirements are met so far, and none by a measurement.

## Where the 54 requirements stand

| Standing | How many | Which |
| --- | --- | --- |
| Met on paper or in a model | 6 | SYS-004, 011, 015, SAF-14, LEG-02, 04 |
| Partly met | 5 | SYS-013, SAF-15, 16, 29, 30 |
| **Not met** | 10 | SYS-001, 003, 014, SAF-03, 06, 17, 21, 22, LEG-01, 03 |
| Not designed yet | 13 | SAF-05, 07, 09, 11, 12, 13, 18, 20, 23, 24, 26, 31, 32 |
| Not studied or not started | 19 | SYS-002, 005 to 010, 012, 016 to 018, SAF-01, 02, 04, 08, 10, 19, 25, 27 |
| Only if a gooseneck is chosen | 1 | SAF-28 |

The ten that are not met:

| Requirement | Now | Asked |
| --- | --- | --- |
| SYS-001 Weight | 9.0% margin on the gooseneck frame | 10% until preliminary design closes |
| SYS-014 Harvest | About 660 g/day at most in the best months, 298 in winter mode | 800 and 300 g/day |
| SYS-003 Three days without sun | Energy saver uses about 7.0 kWh/day in mild weather and 9.1 in a Minneapolis January. An aged battery gives 6.4, a new one 8.0. The loads are not reviewed yet | 72 hours in every month with an aged battery |
| SAF-03 Stable on the road | Holds at 88 km/h by model, on the lighter house | 105 km/h |
| SAF-06 Rated for the load | At 10,000 lb the axle tube, web plate and hanger use 1.0 to 1.3 times their life. At 12,500 lb the 6,000 lb axles and the tyres are too small | 12,500 lb with full life |
| SAF-17 Wind when parked | Could tip near 30 m/s when empty, without tie-downs | 45 m/s |
| SAF-21 Heat when the cooling fails | 41 to 49 °C in July | One place at 35 °C or less for 24 hours |
| SAF-22 Cold with the power lost | Tanks and battery under the floor freeze | No freezing for 18 hours |
| LEG-01 Truck and driver | No list of trucks. A bumper hitch uses up its 1,100 lb limit at 10,000 lb | List by the makers' ratings |
| LEG-03 Label and lights | No weight can go on the label yet | Label that matches the frame |

## Conditions

1. **Bring the weight back to 10% margin on a checked and reviewed frame** (DEC-020, and the weight search in DEC-028). At least 57 kg must come out before anything is added. The rear guard, reflective tape, tie-downs, a second way of cooling and about 16 kg of wet mushroom straw found by the food study must be counted too, where they are not yet.
2. **Axles, tyres, brakes and hitch sized for the new weight**, with full life. Axles of about 7,000 lb are the likely size. Rerun sway and tipping for that trailer. Until then 88 km/h stays the limit in the model.
3. **Settle the harvest against weight and power** (DEC-021). If 800 g/day does not fit, the owner decides on the target.
4. **Find a second way to keep one place cool** when the main cooling fails. Until then nobody who cannot leave alone, pets included, may stay behind when the forecast is above 32 °C.
5. **Write the missing lists:** automated functions (SYS-007) and the failure table (SYS-006). Bring energy saver down to about 6 kWh/day for an aged battery, and size outside power for deep cold.
6. **Read the published NFPA 1192 and NFPA 70** before the exits, gas, fuel and electrical details are frozen.
7. **All 37 hazards are still open.** 31 of them could badly hurt or kill. None of those may be open at Gate 3.

## What would turn this into a no-go

- No frame carries the house at 10% margin, and nothing more can be taken out.
- The published RV standard asks for something this floor plan cannot give.
- The owner's must-haves on food, light and weight turn out not to fit together.

## Evidence

- [System requirements](../../requirements/system.sdoc), [safety and legal requirements](../../requirements/safety-and-legal.sdoc), [compliance matrix](../../requirements/compliance-matrix.csv)
- [Hazard list](../../safety/hazard-list.md), [risk register](../../safety/risk-register.md)
- [Combined studies](combined.md), [floor plan](layout.md), [chassis](chassis.md), [weight](weight-savings.md), [heat, moisture and water](2-moisture-heat-water.md), [legal path](legal-path.md)
- [DEC-019](../../decisions/DEC-019.md), the weight limit
- `tests/test_requirements.py` checks that no requirement lacks a limit, proof, owner or hazard link. It cannot judge whether a limit is a good one.

## Review

A separate reviewer, not the author, read the whole set on 2026-12-24 and made 15 findings, 8 of them serious. All were acted on:

- **The verdict was too kind.** It called the weight test passed at 23%. It is not met.
- **Missing hazards:** rollover, tyre or wheel failure, and the house coming off the hitch. Added as HZ-35 to HZ-37 with SAF-30 to SAF-32.
- **Limits that could not fail or were too soft:** sway, solar shutdown, heat with nobody there, storm on open panels, refrigerant, battery gas, cold water and *Legionella*, fans with the heater, harvest in months when crops rest. All tightened.
- **The frame** was described as good for 10,000 lb, though parts of it miss their life there.
- **A bumper hitch** was said to work up to 11,000 lb. At the planned hitch share it stops at 10,000 lb.

The reviewer agreed with going on under conditions. The corrections were tested, not reviewed again. The gooseneck and battery figures came in later and were not part of this review.

## Limits of this verdict

- Nothing has been built, weighed or measured. No engineer, authority or supplier has been asked.
- Many pass limits are the team's own first choice, marked ASSUMED, some from memory. Fire, electrical, water, refrigeration and trailer professionals must confirm the ones on safety.
