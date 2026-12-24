# Chassis

**Question:** what does the frame weigh when it is sized for the full 4,536 kg, and does it fit around the floor plan? (SYS-001, VT-02, part of VT-03)
**Answer:** a bolted aluminium frame weighs about 381 kg with tongue, coupler and jacks, which is what the budget said. An ordinary welded steel one would be about 636 kg. The axles, brakes and wheels were guessed too light: 295 kg instead of 248, and that is with the spare wheel in the truck. **The chassis is about 676 kg, 46 kg over its old budget.** It fits around the battery and tanks for every axle place. In the models it carries the brief's road loads, but fatigue holds only if the road shakes it no more than assumed. CALCULATED and SIMULATED from ASSUMED sections and places. Concept only; a licensed trailer engineer has not seen it.

![Chassis from above and from the side](../../chassis/chassis.png)

## Weight

| kg | Low | Likely | High | Old budget |
| --- | --- | --- | --- | --- |
| Frame, tongue, coupler, jacks | 316 | 381 | 477 | 382 |
| Two axles with brakes, four wheels | 253 | 295 | 354 | 248 |
| **Chassis** | **569** | **676** | **831** | **630** |

The high column includes a spare on board. Main sources: a 5,200 lb torsion axle with brakes is listed at 230 lb shipping weight, a tyre on an aluminium wheel at 45 lb, a pair of 5,000 lb scissor jacks at 23 lb (seller listings read as search summaries; the pages were not opened). Coupler, tongue jack and most small parts are ASSUMED. The likely frame figure has 12% for brackets and bolts and 5% for what a concept forgets. The 3D model gives the main metal within 1% of the hand list.

**Cross-check:** a commercial 24 ft steel tiny-house trailer rated for 14,000 lb is listed at 1,890 lb, 857 kg. The same sums give 824 to 931 kg for steel.

**House:** 4,156 kg ready to tow on the budget, 8.4% margin. With the 322 kg of uncounted items, 4,478 kg, 1.3% margin.

## The frame

- Two rails, 10 in aluminium channel (254 x 89 mm, 6061-T6), webs 1.5 m apart facing the boxes. The 89 mm flange just fits the 93 mm beside the tyre space.
- A-shaped tongue of 8 in channel, passing under the front cross-member and bolted to the rails 1.3 m behind the front wall.
- Six cross-members, placed only between the boxes. A beam beside the walkway holds the inner edge of the battery box, with two slings under it.
- 8 mm plates on the rail webs at every cross-member and axle bracket, and a 10 mm slide plate under each rail for the axle mount. Both came out of the simulation.
- Rails and cross-members are bolted, not welded: a weld takes away more than half of this alloy's strength.

## Results

| Check | Asked | Found | Label |
| --- | --- | --- | --- |
| 3 g shock, safety on yield, whole-frame model | 1.5 | 1.58, rail at the rear axle bracket | SIMULATED |
| 0.8 g braking / 0.5 g side / one wheel 100 mm up | 1.5 | 2.6 / 2.1 / 4.2 | SIMULATED |
| Parked on four jacks, tanks full | 1.5 | 4.0 | SIMULATED |
| 3 g in the detailed rail model, away from the edges of joints | 1.5 | 1.70, 141 N/mm² | SIMULATED |
| The same, right at a joint edge | 1.5 | **not shown.** 199 N/mm² and still rising with a finer mesh | SIMULATED |
| 80,000 km with a factor of 3, at 0.20 g rms | 1.0 or less | 0.92 at bolt holes in the lower flange, 0.70 in plain metal | CALCULATED |
| The same at 0.30 g rms | 1.0 or less | **1.4 at bolt holes, 1.05 in plain metal: fails** | CALCULATED |
| Clashes with battery, tanks, floor, wheel covers, four axle cases | 0 | 0 | CALCULATED |
| Lowest frame part above the road | 300 mm | 312 mm, the battery sling | CALCULATED |
| Axle load, front and rear | 5,200 lb each | about 4,460 lb each at the cap | CALCULATED |

## What others must know

1. **Braking.** In a hard stop the push on the hitch rises to about 1,450 kg for a moment, three times the parked value. Coupler, ball and truck hitch must be judged for it.
2. **Bolt holes** stay out of the lower flange next to the axle brackets and out of the lowest 40 mm of the web there. In that web area the stress is 0.70 of the plain-metal limit but 1.3 times the limit for a hole.
3. **Tipping.** At 0.5 g sideways one inner wheel carries only 28 kg, so the house is close to lifting its wheels.
4. **Outriggers** hold the edge of the floor at both ends and beside the wheel openings. No wheel opening is crossed.
5. **The floor** spans 1.5 m between the rails and hangs over them by 0.4 m. Both are left to the shell study; the rail edge needs a wide, soft bearing on the foam.
6. **Tongue load.** The axles are set for 1,081 lb. The weight study recommends 1,060 lb; the mount covers it, 5.58 to 5.88 m behind the ball.

**Sway** with the new masses: 4.3% of the swing left at 105 km/h as planned (limit 5%), 5.7% with 10% of the cargo at the rear, 7.2% with a full waste tank. At 88 km/h all three stay at or under 1.4%. With 10% of the cargo at the front the tongue reads 1,120 lb, so the departure check would stop it.

## Method

`chassis/frame_loads.py` spreads every mass of the floor plan along the rails, fills up to 4,536 kg, and sums shear and bending for three axle places and three ways the axles share the load. `chassis/frame_mass.py` adds the parts. `chassis/frame3d.py` is a beam model of the whole frame. `chassis/rail_shell.py` models one rail in plates in CalculiX with the twist from the wheels, which stand 0.2 m outside the rail. `chassis/chassis_model.py` draws the parts and looks for clashes.

## Checks

- Hand sum against the beam model: 85 against about 91 N/mm² in upright bending. The beam model adds about 60 N/mm² of sideways bending that the hand sum does not have: the wheels stand outside the rails and twist them. That is why the plates and the moved cross-member exist.
- The beam model gives the textbook answer for a simple cantilever, and its forces balance.
- Detailed model at 40, 20 and 13 mm mesh: flanges 85 to 92 N/mm², settled; joint edges not settled.
- Without the web plates the web reaches 180 N/mm², safety 1.33: they are needed.
- Tests break the frame on purpose: a thin rail and a cross-member through the tank are both caught.

## What this does not cover

Bolts, joint design, coupler, brakes, suspension, wheel bearings, tie-downs, corrosion, heat stretch between frame and shell, vibration modes, and the help or harm from the stiff walls, which will draw load into their joints. Fatigue uses a simple random ride and handbook limits from memory. All loads are steady stand-ins for shocks. Section sizes must be checked against a mill's list. The spare in the truck uses up payload. Air suspension was not studied.

**Next:** trailer engineer's review (needs the owner's yes to contact one), then joint design, measured or published ride data, and vibration modes with the shell on.
