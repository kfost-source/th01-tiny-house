# Chassis

> Third version, 2026-12-24: new axle mount, web plates, battery tray, frame joints and tyres (DEC-018), on `params/th01.yaml` revision 8. The earlier versions are in the repository history.

**Question:** what does the frame weigh when it is sized for the full 4,536 kg, does it fit around the floor plan, and can its joints carry the load? (SYS-001, VT-02, part of VT-03)
**Answer:** the likely chassis weight is **775 kg, 59 kg more than before**: 18 kg for the steel plates the axles hang from and their bolts, 17 for web plates and angles, 17 for a stronger axle tube, 16 for stronger tyres and wheels, less 9 for the old slings. The house is now likely 4,368 kg, 286 kg short of the 10% rule. **With the heavy end of the chassis estimate it would be 12 kg over the 4,536 kg cap.**

The axles now hang from the side of each rail on a steel plate that can flex. With that, the frame parts and bolt groups that were calculated pass the brief's loads with the asked safety of 1.5, also with plates that slide on each other, uneven axles and the mount at either end. **It needs three things to be true:**

1. The floor holds the rails sideways. Without it one corner of the top flange, where the tongue legs end, drops to 1.05.
2. The axle tube is at least three quarters as stiff as assumed. At half the stiffness the web plate drops to 1.35.
3. The cross-member joints stay tight. Fully loose, the web plate drops to 1.33.

**A usual axle tube is not enough.** A 76 x 5 mm one would be past yield (0.93). The design now asks for an 89 mm square tube with a 6.35 mm wall, safety 1.59. The axle maker must confirm it.

**Life:** the plain metal of the rail lasts 80,000 km at 0.20 g rms road shake. Bolt holes, the hanger and the axle tube are at their limit or up to a third over it. At 0.30 g they do not last. **Towing passes at 88 km/h and is not secure at 105 km/h.** All CALCULATED or SIMULATED from ASSUMED sections, bolts and places. Concept only; a licensed trailer engineer still has to see it.

![Chassis from above and from the side](../../chassis/chassis.png)

## Weight

| kg | Low | Likely | High | Before |
| --- | --- | --- | --- | --- |
| Frame, tongue, coupler, jacks, axle hangers | 349 | 420 | 519 | 394 |
| Two axles with brakes, four wheels | 311 | 355 | 436 | 322 |
| **Chassis** | **660** | **775** | **955** | **716** |

| House, ready to tow, all items counted | Mass | Margin to 4,536 kg |
| --- | --- | --- |
| Likely | 4,368 kg | 3.7% |
| The same with the heavy chassis | **4,548 kg** | **over the cap by 12 kg** |

The project asks for 10% before the preliminary design is closed. A usual welded steel frame would bring the chassis to about 997 kg. The 24 kg battery tray replaces the slings and is counted in the 45 kg of the battery box, whose own count must be checked. Load range F tyres and their wheels are ASSUMED 4 kg heavier each. Coupler, tongue jack and small parts are ASSUMED. The high column has a spare wheel on board. The main metal was weighed in the 3D model.

## The frame

- Two rails, 10 in aluminium channel (254 x 89 mm, 6061-T6), webs 1.5 m apart facing the boxes. A-shaped tongue of 8 in channel, joined to the rails 1.3 m behind the front wall through a tapered packer, because it meets the rail at 13 degrees.
- Six cross-members, the front one doubled, placed only between the boxes. Everything is bolted: a weld takes away more than half of this alloy's strength.
- **Axle hanger**, one per wheel: a 6 mm high-strength steel plate, 400 mm wide, bolted flat on the inner face of the rail web with ten M16 bolts and to a bracket on the axle with six M16. It is stiff up and down and lengthwise, and soft in twist. So the axle tube takes about 93% of the wheel twist and the rail is spared.
- **No holes in the lower flange** and no slide plate any more. The rail web is drilled once, after the house has been weighed.
- **Bolt columns** are laid out for each axle place, because two of them also hold the angles of the cross-member beside it. In some places an angle's bolts would cut the hanger's edge, so there the hanger is up to 45 mm wider on one side. Hangers and web are cut and drilled only after the weighing.
- **Web plate** behind each hanger: 12.7 mm aluminium on the outer face, 480 mm long. It must not end beside a cross-member: there the stress rose to 320 N/mm² in a trial, so such a plate runs on 90 mm past it.
- **Full-height angles** join four of the cross-members to the rail web. Without them the web is overloaded at the end of the tongue legs (275 N/mm²). The two beside the axles have pairs of short 12.7 mm angles.
- **Axle tube:** 89 mm square, 6.35 mm wall.
- **Battery tray:** a bent 4 mm aluminium sheet with six small ribs, from the sun-side rail to the beam beside the walkway. It replaces the two slings, so the weak corner joint is gone, and its bolted sides stop the battery from sliding lengthwise.
- 6,000 lb torsion axles, 5.64 m behind the ball, mount from 5.53 to 5.83 m.
- Tyres ST225/75R15 **load range F**, 3,195 lb each, with wheels rated to match.
- The backup heater's exhaust is drawn by the rules of DEC-017, with its steel shield and 50 mm of air: no clash, lowest point 336 mm above the road.

## Results

House at the full 4,536 kg, 1,041 lb on the hitch. N/mm² at 3 g; yield 240 for aluminium, so 160 is the limit for 1.5; the hanger steel yields at 700. "Beam" is the whole-frame model, "plate" the detailed model of one rail. The plate model lets web and plates slide on each other, the bad case.

| Check | Asked | Found | Label |
| --- | --- | --- | --- |
| 3 g, beam: 40 to 60% on the front axle, normal and half-stiff tube, all three axle places | 1.5 | 1.76, hanger; 1.91, front cross-member | SIMULATED |
| 0.8 g braking / 0.5 g side / one wheel 100 mm up, beam only | 1.5 | 2.5 / 2.0 / 5.3 | SIMULATED |
| Parked on four jacks, tanks full, beam | 1.5 | 3.9 | SIMULATED |
| Rail and web plate, 3 g, plate, joint edges included, 13 mm mesh: 50 and 60% on the front axle as planned, 60% at the front end of the mount, 40 and 60% at its rear end | 1.5 | 1.6, lower flange, mount at its rear end | SIMULATED |
| Axle tube three quarters as stiff, 60%, mount at its rear end | 1.5 | 1.65, web plate at the cross-member | SIMULATED |
| **Axle tube half as stiff**, planned place / rear end of the mount | 1.5 | 1.54 / **1.35, fails**, web plate, still rising with a finer mesh | SIMULATED |
| Mount at its rear end, **floor gives no sideways hold** | 1.5 | 1.59 away from the joint; **1.05 right at the corner of the joint, 13 mm mesh: fails** | SIMULATED |
| **Cross-member joints fully loose** | 1.5 | **1.33, fails**, web plate | SIMULATED |
| Hanger, plate, tube normal / half as stiff | 1.5 | 3.5 / 2.3 | SIMULATED |
| **Axle tube**, just outside the hanger, bending and twist, 60% on one axle / even axles | 1.5 | 1.59 / 1.95, steel ASSUMED at 345 N/mm² | CALCULATED |
| Hanger bolts to the web / to the axle bracket | 1.5 | 2.65 / 3.7 | CALCULATED |
| Cross-member, tongue and battery beam bolts, worst | 1.5 | 2.0 | CALCULATED |
| Angles on the rail web, bent open by the cross-member, worst | 1.5 | 1.66 | CALCULATED |
| Battery tray, 3 g | 1.5 | 2.4 | CALCULATED |
| Clashes with battery, tanks, floor, wheel covers, exhaust, hanger and cross-member bolts, four axle cases | 0 | 0 | CALCULATED |
| Lowest frame part above the road | 300 mm | 305 mm as drawn; the tray sags 0.5 mm and the frame around it about 4, so **about 300 loaded, nothing to spare** | CALCULATED |

All bolt groups hold by grip alone at 3 g if the friction is 0.25 or more, which is ASSUMED and must be tested for coated steel on isolated aluminium. The pull on the hanger bolts is counted. Prying is not.

**Life, 80,000 km with a factor of 3.** Share of the limit used; 1.0 is the end.

| Place | 0.20 g rms | 0.30 g rms |
| --- | --- | --- |
| Lower flange, plain metal, planned place | 0.53 | 0.79 |
| Lower flange near x 3,150 mm, mount at its rear end, 40% on the front axle | 0.75 | **1.1, fails** |
| Web plate near the axles, if a bolt hole sat at the worst spot, planned place / mount at its rear end | **1.04 / 1.2, fails** | **1.6 / 1.8, fails** |
| Rail web at the end of the tongue legs, if a hole sat at the worst spot, planned place / mount at its rear end | 0.88 / **1.1, fails** | **1.3 / 1.7, fails** |
| Hanger at its top bolts, limit for a bolted joint, even axles / 60% on one axle | 1.0 / **1.1, fails** | **1.5 / 1.6, fails** |
| Axle tube at the welded bracket, bending and twist, even axles / 60% on one axle | **1.08 / 1.3, fails** | **1.6 / 2.0, fails** |

The bolts are modelled as stiff spots without holes, so the stress at the real holes is still to be shown. The drawing must keep holes away from the worst spots. The 60% rows count that share for the whole life; with a level hitch it should be about 50 to 52%. Limits are from memory and must be checked.

## Tyres and hitch height

| Load on the worst tyre at the cap, lb | Sides equal | Sides 10% apart |
| --- | --- | --- |
| Even axles | 2,240 | 2,464 |
| Hitch 25 mm too high or low, 52% on one axle | 2,312 | 2,543 |
| 60% on one axle | 2,688 | **2,957** |

Load range E carries 2,830 lb, so the last case overloads it. Load range F carries 3,195 lb and passes with 7% left. The rating comes from two retailer listings in search summaries, not from a maker's sheet. The same size of tyre keeps the wheel space. **Hitch height: within 25 mm of level.** 60% on one axle would take about 155 mm. A wheel riding over a 100 mm bump still passes the steady tyre rating for a moment, as on any trailer.

## Where the axles go

They must be set after the house is weighed, and only then is the web drilled. Left at 5.64 m, the hitch gets 1,047 lb at 4,368 kg and 1,086 lb at 4,536 kg, just under the 1,100 lb limit.

| Weight, tongue as planned | Axles behind the ball | Swing left at 105 km/h: planned / 10% cargo rear / full waste tank | At 88 km/h, worst | 10% cargo front |
| --- | --- | --- | --- | --- |
| **4,368 kg, 1,041 lb** | **5.64 m** | 4.6 / **6.1** / **7.4%** | 1.5% | 1,080 lb |
| 4,368 kg, 1,090 lb | 5.67 m | 2.9 / 3.9 / 4.6% | 0.9% | **1,129 lb** |
| 4,536 kg, 1,041 lb | 5.61 m | **6.7** / **8.8** / **10.7%** | 2.0% | 1,080 lb |
| 4,536 kg, 1,090 lb | 5.64 m | 4.2 / **5.5** / **6.7%** | 1.3% | **1,129 lb** |

Limit 5%, turn only. The full waste tank adds 80 kg, so in the last two rows it stands for 4,616 kg, over the cap. All pass at the 88 km/h design speed. SIMULATED.

## What others must know

1. **Axle purchase.** Just outside the hanger the tube carries 9.9 kNm of bending and 5.7 kNm of twist together at 3 g. It must take 1.5 times both without yielding, be at least three quarters as stiff as assumed (2.4 million mm⁴ in steel), and have a life rating at its bracket. The maker must weld on a side bracket for six M16 bolts.
2. **Floor.** The bolted frame alone cannot stop racking sideways, and the top flange of the rail needs the floor near x 3,150 mm. The floor panel must carry that shear and be bonded or bolted to rails and cross-members. This is a requirement for the shell study.
3. **Battery box.** The walls are now 38 mm, 4 of them the tray, which leaves 34 mm for foam and fire barrier together: 30 mm of foam and 4 mm of barrier. In the bottom, six ribs run through the foam and leak some heat. Tray and ribs take 24 kg of the 45 kg allowed for the box, so that budget needs its own count.
4. **Isolation.** Steel hangers on aluminium rails corrode unless they are coated and kept apart, and the isolation must not creep, or the bolts lose their grip.
5. **Assembly.** Between hanger and battery tray there are only 21 mm. The hanger bolts must go in before the tray, with thin heads inside and nuts outside. The inner angles are cut to clear the channel's corners.
6. **Braking.** In a hard stop the push down on the hitch rises to about 1,420 kg for a moment, and the ball also takes about 10 kN lengthwise, or 36 kN if the trailer brakes fail.
7. **Tipping.** At 0.5 g sideways one inner wheel carries only 22 kg.

## Questions for a trailer engineer

Nobody has been contacted. That needs the owner's yes.

1. Can a 6,000 lb torsion axle be had with a side bracket and a tube that takes 9.9 kNm of bending with 5.7 kNm of twist at 3 g, 1.5 times over, and with what life rating? What overhang from bracket to wheel does the maker allow?
2. Is a flexible 6 mm steel hanger sound, or will it shake sideways or crack at its bends and bolts? Which test would show it?
3. Are bolts that hold by grip right between coated steel and aluminium, with which isolation, tightening and checks?
4. Is 3 g the right shock load, and what road shake should the life check use?
5. May the bonded floor carry the frame's sideways shear?
6. Are load range F tyres and wheels a good match for these hubs?
7. Is the coupler and tongue joint right for a hard stop with failed trailer brakes?
8. Which rule sets the pull a battery mount must hold? 8 g is ASSUMED.
9. What brake size and sway control suit 4,536 kg, and which inspection intervals?

## Method and checks

- `frame_loads.py` spreads every mass along the rails up to 4,536 kg. `frame_mass.py` adds the parts. `frame3d.py` is a beam model of the whole frame. `rail_shell.py` models one rail in plates in CalculiX, 25 cases, with every hanger bolt as its own spot. `joints.py` sums bolts, tray, axle tube, tyres and hitch height. `chassis_model.py` draws the parts and looks for clashes. All in `chassis/`.
- Mount options were compared at the same load: bolted under the flange as before, a stiff steel plate on the web, and the flexible plate, with several plate sizes.
- Hand estimate for one hanger bolt: 38 kN on ten bolts plus 5.7 kNm of turning gives 10 to 14 kN, more where the bolt columns sit off centre; the script gives 14.7 for the worst axle place.
- The beam model gives the textbook answer for a cantilever, upright and level, and its forces balance. A bolt group made too small on purpose is caught by a test.
- Mesh of 40, 20 and 13 mm, even axles: lower flange 97, 101, 107; hanger 153, 154, 174; web plate 84, 88, 112, still to be settled.
- **A separate reviewer** checked the first form of this design and made 12 findings, all acted on or stated here. The largest: the axle tube had been checked at the wrong place and without twist, and the web plate failed in two cases that had not been run on the fine mesh. The answers: a bigger tube, M16 bolts in wider rows, paired angles, ribs in the tray, bolts in the clash check, and more model cases.
- **The same reviewer** checked those changes and made 10 more findings. Corrected: cross-member bolts that did not fit, the turning force from off-centre bolt columns, the angle's strength, the axle tube's life with twist, blocked axle places, and five more model cases, two of which fail and are listed above. These last corrections were tested, second review still due.

## What this does not cover

Braking, side and raised-wheel loads in the plate model, the bracket that the axle maker welds on, stress at bolt holes, prying, the coupler, brakes, tie-downs, corrosion, heat stretch between frame and shell, buckling, vibration of the frame and of the soft hangers, and the stiff walls, which will draw load into their joints. Fatigue uses one body-bounce frequency. All loads are steady stand-ins for shocks. The channel sizes and the hanger steel must be checked against a mill's list.

**Next:** a trailer engineer's review once the owner agrees, a test of one hanger joint, ride data, and vibration modes with the shell on.
