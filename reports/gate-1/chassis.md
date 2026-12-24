# Chassis

> 2026-12-24, after this report: the weight study (DEC-016) changed the masses to 4,280 kg, the axle place to 5.62 m and the planned tongue load to 1,060 lb, and moved the battery box and axle mount 50 mm forward. Weights, axle places and sway figures below are the ones before that. See `weight-savings.md`.

**Question:** what does the frame weigh when it is sized for the full 4,536 kg, and does it fit around the floor plan? (SYS-001, VT-02, part of VT-03)
**Answer:** the likely chassis weight is **716 kg, 86 kg over its old budget**. A bolted aluminium frame is about 394 kg with tongue, coupler and jacks, close to the old 382. A usual welded steel one would be about 671 kg. The guess that was wrong is the axles, brakes and wheels: 322 kg, not 248, even with the spare wheel in the truck. The frame fits around the battery and tanks for every axle place. In the models it carries the brief's road loads **away from the joints. The joints, above all at the axle brackets, are not shown to be strong enough or to last.** CALCULATED and SIMULATED from ASSUMED sections and places. Concept only; no licensed trailer engineer has seen it.

![Chassis from above and from the side](../../chassis/chassis.png)

## Weight

| kg | Low | Likely | High | Old budget |
| --- | --- | --- | --- | --- |
| Frame, tongue, coupler, jacks | 324 | 394 | 499 | 382 |
| Two axles with brakes, four wheels | 289 | 322 | 396 | 248 |
| **Chassis** | **613** | **716** | **895** | **630** |

| House, ready to tow | Mass | Margin to 4,536 kg |
| --- | --- | --- |
| Budget lines only | 4,196 kg | 7.5% |
| With the 322 kg of uncounted items | 4,518 kg | **0.4%, 18 kg** |
| The same with the heavy chassis | 4,697 kg | **161 kg over the cap** |

The project asks for 10% before the preliminary design is closed. The savings of the weight study are not in these numbers.

A 5,200 lb torsion axle with brakes is listed at 230 lb shipping weight, a tyre on an aluminium wheel at 45 lb, a pair of 5,000 lb scissor jacks at 23 lb. These came from search summaries of seller listings; the pages were not opened. The chosen 6,000 lb axles are ASSUMED 30 lb heavier each. Coupler, tongue jack and small parts are ASSUMED. The high column has a spare wheel on board. The 3D model gives the main metal at the same weight as the hand list.

Weak cross-check: a commercial 24 ft tiny-house trailer rated for 14,000 lb is listed at 1,890 lb, 857 kg. The same sums give 884 to 993 kg for steel.

## The frame

- Two rails, 10 in aluminium channel (254 x 89 mm, 6061-T6), webs 1.5 m apart facing the boxes. The 89 mm flange just fits the 93 mm beside the tyre space.
- A-shaped tongue of 8 in channel, under the front cross-member and joined to the rails 1.3 m behind the front wall. It meets the rail at 13 degrees, so it needs a tapered packer.
- Six cross-members, the front one doubled, placed only between the boxes. A beam beside the walkway holds the inner edge of the battery box, with two 12 mm slings under it.
- 10 mm plates on the rail webs at every cross-member and axle bracket, and a 16 mm slide plate under each rail for the axle mount.
- Rails and cross-members are bolted: a weld takes away more than half of this alloy's strength.
- 6,000 lb axles, not 5,200: torsion axles do not share the load evenly. With 60% on one axle at the cap it carries about 5,350 lb.

## Results

At 3 g, N/mm²; yield 240, so 160 is the limit for the asked safety of 1.5.

| Check | Asked | Found | Label |
| --- | --- | --- | --- |
| 3 g, whole-frame model | 1.5 | 1.67, rail at the rear axle bracket | SIMULATED |
| 0.8 g braking / 0.5 g side / one wheel 100 mm up, whole-frame model only | 1.5 | 2.6 / 2.2 / 4.4 | SIMULATED |
| Parked on four jacks, tanks full | 1.5 | 4.1 | SIMULATED |
| 3 g, detailed rail, away from joint edges, even axles | 1.5 | 1.9 | SIMULATED |
| The same, 60% on the front axle | 1.5 | 1.7 | SIMULATED |
| The same, and an axle tube half as stiff | 1.5 | **1.36, fails** | SIMULATED |
| Right at a joint edge | 1.5 | **not shown.** 166 and still rising with a finer mesh | SIMULATED |
| 80,000 km with a factor of 3, road shake 0.20 g rms, away from joint edges | 1.0 or less | 0.95 at a hole in the lower flange, 0.71 in plain metal | CALCULATED |
| The same at 0.30 g rms | 1.0 or less | **1.4 at a hole, 1.05 in plain metal: fails** | CALCULATED |
| Clashes with battery, tanks, floor, wheel covers, four axle cases | 0 | 0 | CALCULATED |
| Lowest frame part above the road | 300 mm | 305 mm, the battery sling | CALCULATED |
| Heaviest axle, 60% share, at the cap | 6,000 lb | about 5,350 lb | CALCULATED |

## Where the axles go

They must be set after the house is weighed. Left at the drawn 5.64 m, the hitch gets 1,085 lb at 4,196 kg but **1,159 lb at the likely 4,518 kg, over the 1,100 lb limit**. The mount reaches from 5.58 to 5.88 m.

| Weight, tongue as planned | Axles behind the ball | Swing left at 105 km/h: planned / 10% cargo rear / full waste tank | At 88 km/h, worst | 10% cargo front |
| --- | --- | --- | --- | --- |
| 4,196 kg, 1,090 lb | 5.64 m | 4.2 / **5.6** / **6.7%** | 1.3% | **1,129 lb** |
| 4,196 kg, 1,060 lb | 5.62 m | **5.6** / **7.4** / **8.9%** | 1.8% | 1,099 lb |
| 4,518 kg, 1,090 lb | 5.59 m | **8.4** / **11.0** / **13.5%** | 2.5% | **1,129 lb** |
| 4,518 kg, 1,060 lb | 5.57 m, 10 mm outside the mount | **11.1** / **14.7** / **18.2%** | 3.2% | 1,099 lb |

Limit 5%, turn only. Planning for 1,060 lb gives room for misplaced cargo but costs steadiness at 105 km/h. All pass at the 88 km/h design speed. The uncounted items are spread evenly over the floor here, which is a guess and moves these numbers. SIMULATED.

## What others must know

1. **Axle mount.** The slide plate can only be bolted to the lower flange, right where holes hurt most. Next to the bracket the hole limit is likely passed. It needs a clamped or web-bolted saddle, which is not designed.
2. **Axle purchase.** The wheels stand 0.2 m outside the rails and twist them. The rail passes only because the axle tube takes about half of that twist. The tube must be at least as stiff as assumed (1.2 million mm⁴ in steel) and each bracket must pass about 4.5 kNm into it at 3 g.
3. **Braking.** In a hard stop the push down on the hitch rises to about 1,450 kg for a moment, and the ball also takes about 10 kN lengthwise, or 36 kN if the trailer brakes fail. Real tyres may not reach 0.8 g on their own.
4. **Tipping.** At 0.5 g sideways one inner wheel carries only 27 kg.
5. **The floor** spans 1.5 m between the rails and hangs over them by 0.4 m. The rail edge needs a wide, soft bearing on the foam. Left to the shell study.

## Method

`chassis/frame_loads.py` spreads every mass of the floor plan along the rails, fills up to 4,536 kg, and sums shear and bending. `chassis/frame_mass.py` adds the parts. `chassis/frame3d.py` is a beam model of the whole frame. `chassis/rail_shell.py` models one rail in plates in CalculiX with the twist from the wheels. `chassis/chassis_model.py` draws the parts and looks for clashes. `sim/towing/chassis_sway.py` repeats the turn at three weights.

## Checks

- Hand sum 84 N/mm² against about 88 in the beam model for upright bending. The beam model adds sideways bending from the wheel twist, which the hand sum lacks.
- The beam model gives the textbook answer for a cantilever, and its forces balance.
- Mesh of 40, 20 and 13 mm: lower flange 84, 88, 92, close to settled; top flange 66, 72, 80, not settled; joint edges not settled. The slide plate and flange are modelled as one thick sheet, which flatters them.
- Without the web plates the web reaches 177 N/mm², safety 1.36.
- Tests break the frame on purpose: a thin rail and a cross-member through the tank are caught.
- **A separate reviewer** made 12 findings on the first version and reproduced its numbers. Acted on: axle load range and higher-rated axles, thicker slide plate and web plates, longer slide plate, slings that were far too thin, tongue load and sway at the real weights, missing parts in the weight, and claims that were too strong. Stated here as open: the axle mount, joint edges, the need for a stiff axle tube, and the tongue joint. The corrected version was tested, not reviewed again.

## What this does not cover

Bolts, joints, coupler, brakes, suspension, tie-downs, corrosion, heat stretch between frame and shell, buckling (by the reviewer's rough sum not critical), vibration modes, and the stiff walls, which will draw load into their joints. Fatigue uses one body-bounce frequency, no axle hop, and limits from memory. All loads are steady stand-ins for shocks. The 8 in and 5 in channel sizes must be checked against a mill's list. The spare uses about 24 kg of the truck's payload.

**Next:** saddle for the axle mount and joint design, then a trailer engineer's review (contacting one needs the owner's yes), ride data, and vibration modes with the shell on.
