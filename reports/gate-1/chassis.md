# Chassis

> Third version, 2026-12-24: new axle mount, web plates, battery tray, frame joints and tyres (DEC-018), on `params/th01.yaml` revision 8. The earlier versions are in the repository history.

**Question:** what does the frame weigh when it is sized for the full 4,536 kg, does it fit around the floor plan, and can its joints carry the load? (SYS-001, VT-02, part of VT-03)
**Answer:** the likely chassis weight is **735 kg, 19 kg more than before**, almost all of it stronger tyres and wheels. The house is now likely 4,328 kg, 246 kg short of the 10% rule. The axles now hang from the side of each rail on a steel plate that can flex. With that change every frame part and every bolt group passes the brief's loads with the asked safety of 1.5, also in the cases that failed before: a softer axle tube, plates that slide on each other, uneven axles and both ends of the mount.

**One bought part is below 1.5: the axle tube.** The new mount sends most of the wheel twist into it. With 60% of the load on one axle at 3 g it sees 8.8 kNm, a safety of 1.24 if its steel is what we assume; 1.59 with even axles. The axle maker must confirm a tube that yields at 13.2 kNm or more, or supply a stronger one.

**Life:** plain metal lasts 80,000 km at 0.20 g rms road shake, with more room than before. The metal right at the bolt holes beside the hangers is still not shown. **Towing passes at 88 km/h and is not secure at 105 km/h.** All CALCULATED or SIMULATED from ASSUMED sections, bolts and places. Concept only; no licensed trailer engineer has seen it.

![Chassis from above and from the side](../../chassis/chassis.png)

## Weight

| kg | Low | Likely | High | Before |
| --- | --- | --- | --- | --- |
| Frame, tongue, coupler, jacks, axle hangers | 329 | 397 | 494 | 394 |
| Two axles with brakes, four wheels | 299 | 338 | 406 | 322 |
| **Chassis** | **628** | **735** | **900** | **716** |

| House, ready to tow, all items counted | Mass | Margin to 4,536 kg |
| --- | --- | --- |
| Likely | 4,328 kg | 4.6% |
| The same with the heavy chassis | 4,493 kg | 0.9%, 43 kg |

The project asks for 10% before the preliminary design is closed. A usual welded steel frame would bring the chassis to about 980 kg. The 28 kg battery tray replaces the slings and is counted in the 45 kg of the battery box, whose own count must be checked. Load range F tyres and their wheels are ASSUMED 4 kg heavier each. Coupler, tongue jack and small parts are ASSUMED. The high column has a spare wheel on board. The main metal was weighed in the 3D model.

## The frame

- Two rails, 10 in aluminium channel (254 x 89 mm, 6061-T6), webs 1.5 m apart facing the boxes. A-shaped tongue of 8 in channel, joined to the rails 1.3 m behind the front wall through a tapered packer, because it meets the rail at 13 degrees.
- Six cross-members, the front one doubled, placed only between the boxes. Everything is bolted: a weld takes away more than half of this alloy's strength.
- **Axle hanger**, one per wheel: a 6 mm high-strength steel plate, 400 mm wide, bolted flat on the inner face of the rail web with ten M12 bolts and to a bracket on the axle with six M16. It is stiff up and down and lengthwise, and soft in twist. So the axle tube takes 70 to 87% of the wheel twist and the rail is spared.
- **No holes in the lower flange** and no slide plate any more. The rail web is drilled once, after the house has been weighed.
- **Web plate** behind each hanger: 12.7 mm aluminium on the outer face, 480 mm long. It must not end beside a cross-member: there the stress rose to 320 N/mm² in a trial, so such a plate runs on 90 mm past it.
- **Full-height angles** join the cross-members to the rail web. Without them the web is overloaded at the end of the tongue legs (270 N/mm²).
- **Battery tray:** a bent 5 mm aluminium sheet from the sun-side rail to the beam beside the walkway. It replaces the two slings, so the weak corner joint is gone, and its bolted sides stop the battery from sliding lengthwise.
- 6,000 lb torsion axles, 5.64 m behind the ball, mount from 5.53 to 5.83 m.
- Tyres ST225/75R15 **load range F**, 3,195 lb each, with wheels rated to match.
- The backup heater's exhaust is drawn by the rules of DEC-017, with its steel shield and 50 mm of air: no clash, lowest point 336 mm above the road.

## Results

House at the full 4,536 kg, 1,041 lb on the hitch. N/mm² at 3 g; yield 240 for aluminium, so 160 is the limit for 1.5; the hanger steel yields at 700. "Beam" is the whole-frame model, "plate" the detailed model of one rail. The plate model lets web and plates slide on each other, the bad case.

| Check | Asked | Found | Label |
| --- | --- | --- | --- |
| 3 g, beam, planned place and both ends of the mount | 1.5 | 2.06, front cross-member | SIMULATED |
| 0.8 g braking / 0.5 g side / one wheel 100 mm up, beam only | 1.5 | 2.5 / 1.79 (hanger) / 4.2 | SIMULATED |
| Parked on four jacks, tanks full, beam | 1.5 | 3.9 | SIMULATED |
| Rail, 3 g, plate: 40 to 60% on the front axle, both ends of the mount, floor that gives no sideways hold, joint edges included | 1.5 | 1.6, top flange with no hold from the floor | SIMULATED |
| The same at the edge of the hanger, 13 mm mesh | 1.5 | 1.55, still rising with a finer mesh (131 at 20 mm, 155 at 13 mm) | SIMULATED |
| Hanger, 60% on one axle / the same with an axle tube half as stiff | 1.5 | 2.5 / 1.6 | SIMULATED |
| **Axle tube**, 60% on one axle / even axles | 1.5 | **1.24, fails** / 1.59, steel ASSUMED at 345 N/mm² | SIMULATED |
| Hanger bolts to the web / to the axle bracket | 1.5 | 2.8 / 3.7 | CALCULATED |
| Cross-member, tongue and battery beam bolts, worst | 1.5 | 2.2 | CALCULATED |
| Battery tray, 3 g | 1.5 | 1.76 | CALCULATED |
| Clashes with battery, tanks, floor, wheel covers, exhaust, four axle cases | 0 | 0 | CALCULATED |
| Lowest frame part above the road | 300 mm | 305 mm as drawn, a little less loaded: the battery tray | CALCULATED |

All bolt groups hold by grip alone at 3 g if the friction is 0.25 or more, which is ASSUMED and must be tested for coated steel on isolated aluminium.

**Life, 80,000 km with a factor of 3.** Share of the limit used; 1.0 is the end.

| Place | 0.20 g rms | 0.30 g rms |
| --- | --- | --- |
| Lower flange, plain metal, planned place | 0.50 | 0.75 |
| Lower flange near x 3,150 mm, mount at its rear end, 40% on the front axle | 0.73 | **1.09, fails** |
| Web plate at the hanger edge, plain metal, even axles | 0.70 | **1.04, fails** |
| The same place if a bolt hole sat there | **1.3, fails** | **1.9, fails** |
| Hanger, machined edges, even axles / 60% on one axle | 0.73 / 0.90 | **1.09 / 1.35, fails** |

The bolts sit 30 mm inside the hanger edge, where the model treats plates as clamped, so the stress at the real holes is **not shown**. The drawing must keep holes away from the edge and the corners ground smooth. A cut edge left rough has a lower limit and would fail at 60%.

## Tyres and hitch height

| Load on the worst tyre at the cap, lb | Sides equal | Sides 10% apart |
| --- | --- | --- |
| Even axles | 2,240 | 2,464 |
| Hitch 25 mm too high or low, 52% on one axle | 2,312 | 2,543 |
| 60% on one axle | 2,688 | **2,957** |

Load range E carries 2,830 lb, so the last case overloads it. Load range F carries 3,195 lb and passes with 7% left. The rating comes from two retailer listings in search summaries, not from a maker's sheet. The same size of tyre keeps the wheel space. **Hitch height: within 25 mm of level.** 60% on one axle would take about 155 mm. A wheel riding over a 100 mm bump still passes the steady tyre rating for a moment, as on any trailer.

## Where the axles go

They must be set after the house is weighed, and only then is the web drilled. Left at 5.64 m, the hitch gets 1,047 lb at 4,328 kg and 1,095 lb at 4,536 kg, just under the 1,100 lb limit.

| Weight, tongue as planned | Axles behind the ball | Swing left at 105 km/h: planned / 10% cargo rear / full waste tank | At 88 km/h, worst | 10% cargo front |
| --- | --- | --- | --- | --- |
| **4,328 kg, 1,041 lb** | **5.64 m** | 4.4 / **5.8** / **7.0%** | 1.4% | 1,080 lb |
| 4,328 kg, 1,090 lb | 5.67 m | 2.7 / 3.6 / 4.3% | 0.9% | **1,129 lb** |
| 4,536 kg, 1,041 lb | 5.60 m | **6.8** / **9.0** / **11.0%** | 2.1% | 1,080 lb |
| 4,536 kg, 1,090 lb | 5.64 m | 4.3 / **5.7** / **6.9%** | 1.4% | **1,129 lb** |

Limit 5%, turn only. The full waste tank adds 80 kg, so in the last two rows it stands for 4,616 kg, over the cap. All pass at the 88 km/h design speed. SIMULATED.

## What others must know

1. **Axle purchase.** The tube must yield at 13.2 kNm or more per side and be about as stiff as assumed (1.2 million mm⁴ in steel). The maker must weld on a side bracket for six M16 bolts.
2. **Floor.** Single angles cannot stop the frame from racking sideways. The floor panel must carry that shear and be bonded or bolted to rails and cross-members. This is a requirement for the shell study.
3. **Battery box.** The walls are now 38 mm, 5 of them the tray, which leaves 33 mm for foam and fire barrier together. 30 mm of foam fits only with a barrier of 3 mm or less.
4. **Isolation.** Steel hangers on aluminium rails corrode unless they are coated and kept apart, and the isolation must not creep, or the bolts lose their grip.
5. **Braking.** In a hard stop the push down on the hitch rises to about 1,430 kg for a moment, and the ball also takes about 10 kN lengthwise, or 36 kN if the trailer brakes fail.
6. **Tipping.** At 0.5 g sideways one inner wheel carries only 16 kg.

## Questions for a trailer engineer

Nobody has been contacted. That needs the owner's yes.

1. Can a 6,000 lb torsion axle be had with a side bracket and a tube that yields at 13.2 kNm per side? What overhang from bracket to wheel does the maker allow?
2. Is a flexible 6 mm steel hanger sound, or will it shake sideways or crack at its bends and bolts? Which test would show it?
3. Are bolts that hold by grip right between coated steel and aluminium, with which isolation, tightening and checks?
4. Is 3 g the right shock load, and what road shake should the life check use?
5. May the bonded floor carry the frame's sideways shear?
6. Are load range F tyres and wheels a good match for these hubs?
7. Is the coupler and tongue joint right for a hard stop with failed trailer brakes?
8. Which rule sets the pull a battery mount must hold? 8 g is ASSUMED.
9. What brake size and sway control suit 4,536 kg, and which inspection intervals?

## Method and checks

- `frame_loads.py` spreads every mass along the rails up to 4,536 kg. `frame_mass.py` adds the parts. `frame3d.py` is a beam model of the whole frame. `rail_shell.py` models one rail in plates in CalculiX, 17 cases. `joints.py` sums bolts, tray, axle tube, tyres and hitch height. `chassis_model.py` draws the parts and looks for clashes. All in `chassis/`.
- Mount options were compared at the same load: bolted under the flange as before, a stiff steel plate on the web, and the flexible plate, with several plate sizes.
- Hand estimate for one hanger bolt: 38 kN on ten bolts plus 5.7 kNm of turning gives about 10 kN; the script gives 10.3.
- The beam model gives the textbook answer for a cantilever, upright and level, and its forces balance. A bolt group made too small on purpose is caught by a test.
- Mesh of 40, 20 and 13 mm, even axles: lower flange 91, 96, 101; hanger 209, 223, 226; web plate at the hanger edge 89, 120, 140, not settled.
- REVIEWNOTE

## What this does not cover

Braking, side and raised-wheel loads in the plate model, stress at bolt holes, prying, the coupler, brakes, tie-downs, corrosion, heat stretch between frame and shell, buckling, vibration of the frame and of the soft hangers, and the stiff walls, which will draw load into their joints. Fatigue uses one body-bounce frequency and limits from memory. All loads are steady stand-ins for shocks. The channel sizes and the hanger steel must be checked against a mill's list.

**Next:** a trailer engineer's review once the owner agrees, a test of one hanger joint, ride data, and vibration modes with the shell on.
