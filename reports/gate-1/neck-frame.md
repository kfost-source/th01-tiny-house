# Gooseneck neck, corner and lower frame

> 2026-12-24. Status: Concept, sizes only, no CAD. Files: `sim/gooseneck/neck.yaml`, `neck_frame.py`, `neck.txt`, `brakes.py`, `brakes.txt`. Trailer: `gooseneck.md`, DEC-020.

**Question:** can the neck and its corner carry bumps, twist, side load, braking and the parked house, and does that change the weight or the choice? (VT-02, VT-03, SYS-001)
**Answer:** **the steel neck alone carries bumps, braking, one wheel up and parking** with a safety of 1.7 or more on yield. **It does not carry hard cornering alone: there the shell must take the twist.** The corner does not come out much heavier. The likely chassis is 1,250 kg, 8 kg more than before the 200 mm cut of the raised part, so the choice stands.

## Results (SIMULATED, beams, ASSUMED sections, 5,670 kg, 17, 19 and 21% on the hitch)

| Case | Smallest safety on yield, shell helps against twist only | Frame alone |
| --- | --- | --- |
| shock 3 g | 2.81, riser | 1.71, cross-members |
| braking 0.8 g, all wheels | 4.00, rail | 4.05, riser |
| house brakes dead, truck stops both at 0.5 g | 2.73, pin beam | 2.18, pin beam |
| side 0.5 g | 4.11, riser | 0.72, neck cross-members. **Too little** |
| side 0.5 g and braking 0.4 g | 3.49, riser | 0.72, neck cross-members. **Too little** |
| one wheel 100 mm up | 9.42, riser | 2.93, neck cross-members |
| parked, four people over the pin | 7.45, rail | 6.81, rail |
| parked, people, one front leg 20 mm low | 6.70, rail | 6.73, rail |

1.5 is asked. In the side cases the frame alone falls short at the light cross-members, the overlap, the lower cross-members and the rail.

- **Life:** at 1 g the most used places are at 0.90 (overlap), 0.80 (neck corner) and 0.79 (riser) of what lasts 80,000 km at 0.20 g rms, **if the shell helps against twist.** Without it, uneven load side to side takes the overlap to about 1.7 times its limit. Gusset welds are counted as class 50, cross-member welds as class 80 (ASSUMED).
- **The 0.20 g is a guess the 80,000 km hangs on.** With today's sizes and 21% on the hitch the overlap is the first part to miss that life, at a ride of about 0.22 g rms. The neck corner and riser follow at about 0.25 g. The sway study is working out the real ride.
- **Corner web:** 130 N/mm² of shear at 3 g against 133 allowed. Nothing to spare: draw a stiffener in.
- **Overlap bolts:** four M16 at each end hold by friction with 1.56 (friction 0.25 ASSUMED, must be tested).

## The parts

| Part | Size |
| --- | --- |
| Neck beams and risers | steel 8 in, 18 lb/ft, 1,580 mm apart. Cover plates 300 mm each way from the corner, 1.6 times the section |
| Risers | stand outside the lower front wall, centre 2,190 mm behind the pin |
| Overlap | steel 10 in channel, 15.3 lb/ft, 810 mm along each rail web. Cut by 300 mm as the weight study asked. Shorter still leaves the bolts too little arm |
| Lower rails | aluminium 12 in channel, 8.3 lb/ft |
| Across the neck | one 8 in beam at the pin, two light channels, two flat diagonals, one light channel between the riser feet |

## What the shell must take

The twist is new work for the shell and its joints to the frame:

| Case | Lower shell | Raised part |
| --- | --- | --- |
| Side 0.5 g, with or without braking | 5.5 kNm | 1.3 kNm |
| 3 g shock, one side 10% heavier | 2.6 kNm | 0.1 |
| One wheel 100 mm up | 2.5 kNm | 0.1 |
| Parked, four people over the pin, one front leg 20 mm low | 7.4 kNm, and one leg lifts off | 0.2 |

These depend on the shell's twist stiffness, a guess of 1,900 N/mm (shear stiffness times skin thickness, a quarter left for openings).

**Side walls as deep beams.** If the walls are glued to neck and rails, they take load whether we count it or not. With glass-fibre skins and half the raised wall left for openings, the bending in the neck corner falls from 30.7 to 8.4 kNm a side at 3 g. That is near the 58 to 71% found by hand in the shell joints study. **It is not counted in the sizes above.** The glue lines at the step must still be sized for it.

**Stiffness of the steel neck,** for the shell study, with the lower rails held behind the overlap: 10 kN at the pin moves it 11.6 mm up and turns the corner 3.5 mrad. 10 kN sideways moves it 37 mm without the shell.

## Standing on its legs

With the tanks full and four people over the pin (6,280 kg in all) the front legs carry 16 and 20 kN, the rear jacks 9 and 12 kN. With one front leg 20 mm low, a stiff house stands on three legs and the worst leg carries 26 kN. **Choose front legs rated for at least 40 kN each** (ASSUMED reserve of 1.5). Wind, and people walking about, are not checked.

## The locker under the raised part

The clear width between the risers is 1,447 mm, from y 350 to 1,796 in room measure. **The locker and climate units need 1,466, so they are about 20 mm too wide;** plan 1,420. The brace between the riser feet sits at 429 to 531 mm above the road, just under the locker's underside at 544. Hang the 152 kg on the risers, not on the wall: at 3 g that is 2.3 kN on each side, small next to the neck's own load. It was not run as its own case.

## Chassis weight

Every part has its own low, likely and high weight in `neck.yaml`. All low gives 1,055 kg and all high 1,564. Parts varied on their own, 90% of the draws fall between **1,241 and 1,337 kg**, middle 1,288. The spread upward from the likely 1,250 kg is thus about 90 kg, not 290. This holds only if the parts are wrong in different directions; a wrong load or a wrong rule would move them together.

## House brakes that cannot lock, a first look

The house may brake itself this hard before its lightest wheel locks (CALCULATED, equal push on all four wheels, friction ASSUMED):

| | Dry, 0.8 | Wet, 0.5 | Snow, 0.25 |
| --- | --- | --- | --- |
| Axles and sides even | 0.54 g | 0.36 g | 0.19 g |
| 40% on one axle | 0.45 g | 0.30 g | 0.16 g |
| 40% on one axle, one side 10% light | 0.41 g | 0.27 g | 0.14 g |
| The same in a 0.3 g bend | 0.27 g | 0.17 g | 0.09 g |

**A firm stop on a wet road can lock a wheel, and the sway study shows what follows.** A lower brake setting only trades that for a longer stop and more push on the truck.

| Option | For | Against |
| --- | --- | --- |
| 1. Electric drum brakes, set low | Light, cheap, known | Can still lock on wet roads and in bends |
| **2. Electric drum brakes with a trailer ABS** | Made for 5,200 to 7,000 lb axles, by retailers' lists. About 5 kg (ASSUMED) | Limited to makers' own hubs and sensors |
| 3. Hydraulic disc brakes, electric pump, with ABS | Stronger and steadier when hot | Heavier, more parts, fluid; one ABS unit for this was found |
| 4. Truck's own trailer sway control | No weight | Does not stop a locked wheel |

**Go on with option 2.** That such systems exist rests on search summaries only: [an ABS brake for 5,200 to 7,000 lb axles](https://www.etrailer.com/Trailer-Brakes/Lippert/LC83PX%20.html), [a stand-alone unit for hydraulic discs](https://cdn.shopify.com/s/files/1/1726/5421/files/website_version_Standalone_ABS_Installation_and_User_Guide_1.1_DEC2018.pdf). How well they hold the house straight still has to be simulated.

## Checks

- Hand sum for the corner: 11.7 kN at the pin, 2.2 m arm, less the raised part's own weight, about 21 kNm at 1 g for both sides, 63 at 3 g, 35 for the heavier side without the shell. The model gives 31.
- Forces and reactions balance to 0.1 N in every case. Bars of 200 mm instead of 100 give the same smallest safety within 0.01, tried on an earlier version of the same model.
- An early run had the risers turned the wrong way and gave false failures; found and corrected.

## What this does not cover

Weld and bolt details, warping of the open sections, a fine model of the corner, the hanger and axle tube at the new load, the frame's hold on the floor (the shell joints study gives 1.67 for the drawn frame at 4,536 kg, the gooseneck needs its own check), the coupler, wind on the parked house, and slopes. The raised part's own beams for people and bed. Section sizes are from memory. **Not yet reviewed by anyone but the author.** Nothing was built or measured, and nothing here is a safety approval.
