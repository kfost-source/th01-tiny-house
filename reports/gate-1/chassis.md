# Chassis

> Second version, 2026-12-24: rerun on the weights and axle places of `params/th01.yaml` revision 6 (DEC-016) and corrected after a second separate review.

**Question:** what does the frame weigh when it is sized for the full 4,536 kg, and does it fit around the floor plan? (SYS-001, VT-02, part of VT-03)
**Answer:** the likely chassis weight is **716 kg, 86 kg over its first budget**. A bolted aluminium frame is about 394 kg with tongue, coupler and jacks. A usual welded steel one would be about 644 kg. The guess that was wrong is the axles, brakes and wheels: 322 kg, not 248, even with the spare wheel in the truck. The frame fits around the battery and tanks for every axle place.

In the models the frame carries the brief's road loads away from the joints, **but only under three conditions: an axle tube as stiff as assumed, web plates that act as one with the web, and a slide plate that acts as one with the lower flange. Without any one of them it falls below the asked safety.** The 80,000 km life is only just met on the assumed road (0.97 of the limit at a bolt hole) and is not met on a rougher one or with the axle mount at its rear end. The joints, above all at the axle brackets, are not shown to be strong enough or to last. **Towing passes at 88 km/h and is not secure at 105 km/h.** The tyres have little to spare. CALCULATED and SIMULATED from ASSUMED sections and places. Concept only; no licensed trailer engineer has seen it.

![Chassis from above and from the side](../../chassis/chassis.png)

## Weight

| kg | Low | Likely | High | Old budget |
| --- | --- | --- | --- | --- |
| Frame, tongue, coupler, jacks | 324 | 394 | 499 | 382 |
| Two axles with brakes, four wheels | 289 | 322 | 396 | 248 |
| **Chassis** | **613** | **716** | **895** | **630** |

| House, ready to tow, all items counted | Mass | Margin to 4,536 kg |
| --- | --- | --- |
| Likely | 4,280 kg | 5.6% |
| The same with the heavy chassis | 4,459 kg | 1.7%, 77 kg |

The project asks for 10% before the preliminary design is closed. The chassis has nothing left to give, and small parts may still be 3 to 8 kg short (the second reviewer's estimate). Hitch load cells and sway control parts are not in the list by name.

A 5,200 lb torsion axle with brakes is listed at 230 lb shipping weight, a tyre on an aluminium wheel at 45 lb, a pair of 5,000 lb scissor jacks at 23 lb. These came from search summaries of seller listings; the pages were not opened. The chosen 6,000 lb axles are ASSUMED 30 lb heavier each. Coupler, tongue jack and small parts are ASSUMED. The high column has a spare wheel on board. The 3D model gives the main metal at the same weight as the hand list.

Weak cross-check: a commercial 24 ft tiny-house trailer rated for 14,000 lb is listed at 1,890 lb, 857 kg. The same sums give 857 to 966 kg for steel. The first version gave 884 to 993, because it charged steel with the stiffening plates that only aluminium needs.

## The frame

- Two rails, 10 in aluminium channel (254 x 89 mm, 6061-T6), webs 1.5 m apart facing the boxes. The 89 mm flange just fits the 93 mm beside the tyre space.
- A-shaped tongue of 8 in channel, under the front cross-member and joined to the rails 1.3 m behind the front wall. It meets the rail at 13 degrees, so it needs a tapered packer.
- Six cross-members, the front one doubled, placed only between the boxes. A beam beside the walkway holds the inner edge of the battery box, with two 12 mm slings under it.
- 10 mm plates on the rail webs at every cross-member and axle bracket, and a 16 mm slide plate under each rail for the axle mount.
- Rails and cross-members are bolted: a weld takes away more than half of this alloy's strength.
- 6,000 lb axles, not 5,200: torsion axles do not share the load evenly. With 60% on one axle at the cap it carries about 5,360 lb.
- Tyres of **load range E, 2,830 lb each, are a must**: that same case puts about 2,680 to 2,750 lb on each tyre if left and right are equal. A side difference of 3 to 5% uses up the rest, and 10% passes the limit.

## Results

House at the full 4,536 kg, 1,060 lb on the hitch. N/mm² at 3 g; yield 240, so 160 is the limit for the asked safety of 1.5. "Beam" is the whole-frame model, "plate" the detailed model of one rail.

| Check | Asked | Found | Label |
| --- | --- | --- | --- |
| 3 g, beam, planned place and both ends of the mount | 1.5 | 1.66, rail at the rear axle bracket | SIMULATED |
| 0.8 g braking / 0.5 g side / one wheel 100 mm up, **beam only** | 1.5 | 2.5 / 2.3 / 4.3 | SIMULATED |
| Parked on four jacks, tanks full, beam | 1.5 | 3.9 | SIMULATED |
| 3 g, plate, away from joint edges, even axles | 1.5 | 1.8 | SIMULATED |
| The same, 60% on the front axle | 1.5 | 1.6 | SIMULATED |
| The same, mount at its front or rear end, 40, 50 and 60% on the front axle, 20 mm mesh | 1.5 | 1.7 | SIMULATED |
| 60% on the front axle, and an axle tube half as stiff | 1.5 | **1.28, fails** (even axles 1.49, just under) | SIMULATED |
| 60% on the front axle, and web plates that do nothing | 1.5 | **1.28, fails** (even axles 1.40, fails). 0.83 at the joint edge of the tongue leg: the metal yields | SIMULATED |
| Even axles, no slide plate | 1.5 | **1.31, fails**. 0.97 at the joint edge | SIMULATED |
| Right at a joint edge, 13 mm mesh | 1.5 | **not shown.** 1.4 with even axles, 1.2 with 60%, and still falling with a finer mesh | SIMULATED |
| 80,000 km with a factor of 3, road shake 0.20 g rms, away from joint edges | 1.0 or less | 0.97 at a hole in the lower flange, 0.76 in plain metal | CALCULATED |
| The same, hole near x 3,150, mount at its rear end | 1.0 or less | **1.07 to 1.17, fails** | CALCULATED |
| Holes in the web near the axle brackets, 0.20 g rms | 1.0 or less | **not shown.** 1.4 if a hole sat at the most stressed place | CALCULATED |
| Planned place at 0.30 g rms | 1.0 or less | **1.5 at a hole, 1.1 in plain metal: fails** | CALCULATED |
| Battery slings, 3 g (second reviewer's hand sum) | 1.5 | 2.06, 116 N/mm² | CALCULATED |
| Clashes with battery, tanks, floor, wheel covers, four axle cases | 0 | 0 | CALCULATED |
| Lowest frame part above the road | 300 mm | 305 mm as drawn, about 301 loaded: the battery sling | CALCULATED |
| Heaviest axle, 60% share, at the cap | 6,000 lb | about 5,360 to 5,500 lb, sides equal | CALCULATED |
| One wheel 100 mm up: load on that tyre and axle, for a moment | 2,830 / 6,000 lb steady ratings | **about 3,840 / 6,160 lb, over both** | SIMULATED |

Braking, side load and a raised wheel were run only in the beam model. It cannot show the web bending at the brackets, so those three are not shown there.

## Where the axles go

They must be set after the house is weighed. Left at the planned 5.62 m, the hitch gets 1,055 lb at 4,280 kg but **1,112 lb at 4,536 kg, over the 1,100 lb limit**. The mount reaches from 5.53 to 5.83 m. Its rear end is for a house with its weight further back: at the cap as drawn it would put about 1,400 lb on the hitch. The strength checks above use that harsher case.

| Weight, tongue as planned | Axles behind the ball | Swing left at 105 km/h: planned / 10% cargo rear / full waste tank | At 88 km/h, worst | 10% cargo front |
| --- | --- | --- | --- | --- |
| **4,280 kg, 1,060 lb** | **5.62 m** | 3.6 / 4.7 / **5.8%** | 1.2% | 1,099 lb |
| 4,280 kg, 1,090 lb | 5.65 m | 2.7 / 3.6 / 4.3% | 0.9% | **1,129 lb** |
| 4,536 kg, 1,060 lb | 5.58 m | **6.2** / **8.2** / **10.1%** | 2.0% | 1,099 lb |
| 4,536 kg, 1,090 lb | 5.60 m | 4.7 / **6.2** / **7.6%** | 1.5% | **1,129 lb** |

Limit 5%, turn only. The full waste tank adds 80 kg, so in the last two rows it stands for 4,616 kg, over the cap. Gusts and passing trucks are in `weight-savings.md` and are slightly worse. 1,060 lb is planned because 1,090 leaves no room for cargo at the front (DEC-016). All pass at the 88 km/h design speed. The small items now sit at their listed places instead of being spread evenly; only the last kilograms up to the cap are still spread. SIMULATED.

## What others must know

1. **Axle mount.** The slide plate can only be bolted to the lower flange, right where holes hurt most. Next to the bracket the hole limit is likely passed. It needs another kind of saddle, which is not designed. A clamped one does not make plate and flange act as one, and a web-bolted one puts holes in the most stressed part of the web, so either needs its own strength and life check. Keep holes out of the lower flange near x 3,150 mm too, where the tongue legs end.
2. **Web plates.** They are drawn as one piece with the web. Bolts must make that true, or the rail fails, at the end of the tongue legs as much as at the axles. Holes near the axle brackets must sit where the 3 g stress is under 108 N/mm². That place is not worked out.
3. **Axle purchase.** The wheels stand 0.2 m outside the rails and twist them. The rail passes only because the axle tube takes about half of that twist. The tube must be at least as stiff as assumed (1.2 million mm⁴ in steel) and each bracket must pass about 4.7 kNm into it at 3 g.
4. **Tyres and hitch height.** Load range E only, weighed wheel by wheel. Tyres with a higher rating would be better, if they fit the axle and the wheel space. A hitch set too high or low shifts load between the axles, and beyond 60% on one axle the tyres soon pass their limit. The hitch height needs a tolerance, not set yet.
5. **Battery slings.** No holes near the middle of a span. The corners are drawn square and must become bolted angles. A stop against sliding lengthwise is missing. The gap to the battery box is 7.5 mm where 10 is asked.
6. **Braking.** In a hard stop the push down on the hitch rises to about 1,440 kg for a moment, and the ball also takes about 10 kN lengthwise, or 36 kN if the trailer brakes fail. Real tyres may not reach 0.8 g on their own.
7. **Tipping.** At 0.5 g sideways one inner wheel carries only 21 kg.
8. **The floor** spans 1.5 m between the rails and hangs over them by 0.4 m. The rail edge needs a wide, soft bearing on the foam. Left to the shell study.

## Method

`chassis/frame_loads.py` spreads every mass of the floor plan along the rails, fills up to 4,536 kg, and sums shear and bending. `chassis/frame_mass.py` adds the parts. `chassis/frame3d.py` is a beam model of the whole frame. `chassis/rail_shell.py` models one rail in plates in CalculiX with the twist from the wheels. `chassis/chassis_model.py` draws the parts and looks for clashes. `sim/towing/chassis_sway.py` repeats the turn at two weights. The planned hitch load and the mount's reach are read from the shared files.

## Checks

- Upright bending only, 3 g, equal rails, front end of the mount: hand sum 74 N/mm², beam model 79 and 89 in the two rails. The beam model adds sideways bending from the wheel twist, which the hand sum lacks.
- The beam model gives the textbook answer for a cantilever, and its forces balance.
- Mesh of 40, 20 and 13 mm: web plate away from joints 116, 128, 130, close to settled; lower flange 83, 88, 91; top flange 64, 70, 83, not settled; joint edges 116, 140, 174, not settled. The slide plate and flange are modelled as one thick sheet, which flatters them.
- Tests break the frame on purpose: a thin rail and a cross-member through the tank are caught.
- **A separate reviewer** made 12 findings on the first version and reproduced its numbers. All were acted on or are stated here.
- **A second separate review**, of the corrected version, made 10 findings; the concept stood. Acted on: both ends of the mount are now in the checks, small items sit at their listed places, steel is no longer charged with aluminium's plates, joint edges are given for uneven axles, and the 105 km/h result is in the answer. Stated as open: tyres, web plates, slings, small parts, and what the beam model cannot show.
- **A third reviewer** checked this version against the stored results and reproduced the beam model: 10 findings, all corrected here. The largest: the slide plate as a third condition, the thin tyre margin with unequal sides, and web bolt holes. Those last corrections were tested, not reviewed again.

## What this does not cover

Bolts, joints, coupler, brakes, suspension, tie-downs, corrosion, heat stretch between frame and shell, buckling (by the reviewer's rough sum not critical), vibration modes, and the stiff walls, which will draw load into their joints. Fatigue uses one body-bounce frequency, no axle hop, and limits from memory. All loads are steady stand-ins for shocks. The 8 in and 5 in channel sizes must be checked against a mill's list. The spare uses about 24 kg of the truck's payload.

**Next:** saddle for the axle mount and joint design, then a trailer engineer's review (contacting one needs the owner's yes), ride data, and vibration modes with the shell on.
