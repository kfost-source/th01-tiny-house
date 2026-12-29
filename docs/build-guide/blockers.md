# What stops a build today

>!! **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** This house exists only on paper. Released drawings, a reading by licensed people, building and testing are all still to come.

Every line needs a written answer first.

| What | Where it is written | Who closes it | Closed before step |
| --- | --- | --- | --- |
| The bolts that hold the floors go through flanges where the frame file allows no hole; brackets on the webs are still to be drawn | DEC-031 against chassis/frame-v1.yaml | structures and trailer | P6 |
| Changing the packers for the axle hangers with the fire floor in place: whether the shared bolts can be drawn outward is still to be tried | manufacturing/plan.yaml, T3 and R2 | CAD and trailer | P6 |
| The hood's air hole lies 180 mm from the front door's hole, 300 are asked | reports/gate-2/plan-5.md | shell | P5 |
| The new steel neck and its joint to the aluminium rail are drawn and hold by calculation only. An engineer still has to read them; friction of the faces, axle hangers (long life holds on paper, shaker test to come, DEC-074), legs and coupler are open | chassis/frame-v1.yaml | structures and trailer engineer | P6 |
| The share of the weight on the hitch, 19.4% by calculation, is still to be weighed. Over 21% or 1,225 kg the frame is unproven | reports/gate-2/plan-5.md | sway | P6 |
| No released drawing exists. Every size here comes from studies and the frozen floor plan 5 | DEC-026 | CAD | P6 |
| The weight margin is under the 10% the project asks for | SYS-001, DEC-028 | weight | P6 |
| No licensed person has read the frame, neck, brakes, hitch or axle mount | chassis.md, neck-frame.md | trailer engineer | P6 |
| Too little time to get out of most fires, and no way out if the bed burns | reports/gate-3/fire-and-escape.md | fire engineer | P6 |
| One stuck part lets the battery charge while frozen | reports/gate-3/charge-faults.md | electrical | P6 |
| No solar earth-fault device that surely fits, no arc listing shown | DEC-024 | electrician | P6 |
| A fast refrigerant leak passes the limit | SAF-25, DEC-029 | climate | P6 |
| Glue, insert and slip strengths are ASSUMED | DEC-027, DEC-031 | test pieces in step P4 | P6 |
| Ground anchors, straps, legs, jacks and neck prop are still to be designed | DEC-031, SAF-16, SAF-17 | structures | P6 |
| The battery: the maker's yes to a towed house and to a damp place is missing, so are a US listing and the fire report. Two MG RS230 are the working design, nothing is bought | sim/floor-pack/dec-055.yaml, reports/gate-3/floor-pack.md | battery and the owner | P6 |
| Nobody may sleep over the battery until a fire engineer has judged its gas. People at the rear have no two separate ways out | reports/gate-3/floor-pack.md | fire engineer | P6 |
| After the ground anchors are on, the power can only be started by a hand on the house from outside | reports/gate-4/faster-anchors.md | electrical | R11 |
| Battery frame, cross tubes, guard, fire floor and gas pipes have a sheet and positions, no released drawing. Still to be shown: the guard under a jack, a side crash on the rail's web, heat round the fire floor through the rails | reports/gate-3/floor-pack.md | battery, road and trailer studies | P6 |
| The axles may stand at most 20 mm from their drawn place. The weight estimate must be surer than that before the build starts | sim/floor-pack/dec-055.yaml | trailer engineer and weight | P6 |
| The real power plug may stand out at most 140 mm ahead of the battery. To be measured with a plug, a loose socket and the maker's drawing before the frame is welded | sim/floor-pack/dec-055.yaml | battery | P6 |
| A finished panel has no way to take plates for bolts. 11 things ask more than their plate carries, 22 plates meet something, 7 have no place | interfaces/fixing-points.md | all owners | P5 |
| To be checked in CAD: the battery frame, 1,420 mm wide, goes down between rails with 1,426 clear, and the fire floor with its loose edge strips after it | manufacturing/plan.yaml, F1 and T3 | CAD | P6 |
| To roll a battery in, the house must stand about 125 mm higher than on the road, with a lift only 60 mm high; legs and jacks of that stroke are still to be chosen | manufacturing/plan.yaml, E6 | trailer and battery | P6 |
| The bed's smoke door leaves 453 mm of stair width; nobody has climbed past it | reports/gate-3/bed-smoke-door.md | layout | P6 |
| Wall fixings for gas pipes and entry steps are still to be drawn, and a finished wall has no way to take them | manufacturing/plan.yaml, S2 | CAD and shell | P6 |
| Indoor climate units hang bare on the rear wall with gas fans under them. No gas test, nobody asked whether outdoor units may be stacked, and person, water pump and lamp stand close under one unit | SAF-25, reports/gate-2/plan-5.md | climate and layout | P6 |
| The garden front's rear post stands under the skylight's hole, held by nothing that was calculated | reports/gate-2/plan-5.md | layout and structures | P6 |
| At battery gas, smoke and carbon monoxide the gas fans must stop, for a refrigerant leak they must run | SAF-25, reports/gate-2/plan-5.md | climate and controls | P6 |
| That the wall holds the six ladder points is still to be shown; no maker for glass-fibre ladders found | reports/gate-2/escape-ladder-design.md | ladders and shell | P6 |
| Insulated entry steps are still to be drawn and missing in every weight list | reports/gate-3/night-and-touch.md | CAD and weight | R12 |
| No inspector has been asked, and closed panels need another proof than an open wall | reports/gate-3/before-the-build.md | legal | P6 |
| Stock tanks are the wrong size, and tanks made to size are still to be drawn | bom/README.md | water | P5 |
| The dosing machine lacks road mounts, and the first one is still to be built | ICD-01 | dosing | D2 |
| The eye and skin rinse has a place in floor plan 5 (in front of the garden glass) but no product and no trial | SAF-15, M-55 | layout and water | D5 |
| The controllers' program is still to be written | ICD-07 | controls | K1 |
| The published RV standard and the electrical code are UNREAD | legal-path.md | compliance | P6 |
| The cleaning method for the drinking water is still to be chosen | SAF-15, IT-04 | water | W7 |
