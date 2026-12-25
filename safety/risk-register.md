# Risk register

Re-ranked 2026-12-25, after the failure analysis and the first fire, frost, storm and braking sums. The ranking before was made at the end of Gate 1.
Likelihood (L) and harm (H) run from 1 to 5 and are ASSUMED. L means: how likely it is to happen in the life of the house **if it were built as drawn today**. Ranked by their product; among equals, danger to people comes first.

| Rank | Before | Risk | L | H | Score | What makes it rank here | First action | Owner role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | **Weight grows past what frame, hitch, truck or the 12,500 lb limit allow** | 5 | 5 | 25 | Chosen gooseneck as it stands: 1.2% over the limit in the middle estimate, 7% under it asked. About 2 chances in 3 of ending over the limit. Frame weight not final, sums not reviewed | Settle the frame, then choose what comes out; nothing comes aboard unless as much goes out; weigh parts as they are bought | Chief engineer |
| 2 | watched | **One failure takes several protections with it, or a protection has been dead for months and nobody knows** | 4 | 5 | 20 | 72 of 116 single failures hurt somebody or stop something needed. 32 of 50 safety rules have no test of their limits | Write the list of protections with test and date (SAF-41); close the worst rows first | Safety |
| 3 | 3 | **Too hot or too cold with the machines dead.** Glass, lamps and plants make it worse in summer | 4 | 5 | 20 | July without cooling: 41 to 49 °C by model, 35 allowed. Below -25 °C one diesel heater is the only heat. Three days without sun is not met | Second means against heat; leave-now alarm with its own battery; the -20 °C sleeping rule stays | Building physics, climate |
| 4 | 2 | **Garden damp makes mold or wet surfaces** | 4 | 4 | 16 | Passes only if walls and furniture soak up what we assume; with a third of it four of five cities fail | Measure it (PT-05); repeat on the chosen house | Climate |
| 5 | 8, wider | **Fire with too little time to get out.** Kitchen, bed, battery or diesel | 3 | 5 | 15 | 30 to 55 s after the alarm for most fires, 45 to 65 needed, 180 asked. Six measures bring it to about 95 to 140, still short. Fire in the bed leaves no way out by our own rule | Build the adopted measures into the plan, model the fire (VT-14), then a fire engineer | Safety |
| 6 | 9 | **Wheels lock or the house swings on a wet road** | 3 | 5 | 15 | By hand sum a wheel can lock at 0.17 g in a wet bend. Lane keeping in the wet is not shown | Anti-lock on the house brakes; wet braking runs; trailer engineer; closed track | Chassis |
| 7 | part of 8 | **Electric shock, solar arc, or a frozen battery that is charged** | 3 | 5 | 15 | No listed arc detector or ground-fault device found. Both drafts of the frost lock fail with one stuck part | Second frost loop, or one listed set of battery, inverter and solar | Electrical |
| 8 | watched | **Storm tips the parked house** | 3 | 5 | 15 | Without anchors tipping can start at 22 m/s. Setting them may take two people about an hour (ASSUMED), so they will be skipped | Anchor design, pull test, rule to leave in time | Structures |
| 9 | new | **Stale air, carbon monoxide or refrigerant while people sleep** | 3 | 5 | 15 | House power off at night stops the air. A quick refrigerant leak reaches 46% of the burnable limit at the floor, 25 allowed | Fans on two supplies, alarms with their own battery, leak answer reviewed by a technician | Climate |
| 10 | 4 | **Someone builds from an unproven release and is hurt** | 3 | 5 | 15 | The repository is public now, some of its figures are old, and no test has passed in full | Notice on top of every release; [close the gaps](../reports/gate-4/concept-0.1-gaps.md) before the first one | Release manager |

**Dropped out of the top ten, still open:** no accepted legal category for living in it (4 x 3); waste and drinking water last about three days (4 x 3); leaks from road shake (3 x 4); food under 800 g a day (5 x 2). They hurt the plan more than people.

**Also watched:** germs in warm water and no way to disinfect without chlorine (3 x 4); falls from the raised bed and its stairs (3 x 4); acid spill; loose panels; big glass breaking on the road; greywater reuse not allowed in some states; set-up takes longer than 20 minutes, so steps get skipped.

**What would change this ranking most:** the frame and what comes out of the house (1), the fire model (5), and PT-05 (4). Rank again at the next gate. Reviews that each risk needs: [question sheets](reviews/README.md). Real tests: [plan](../reports/gate-4/physical-tests.md).
