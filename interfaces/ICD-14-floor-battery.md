# ICD-14: battery pack under the floor

2026-12-28, fourth version, sizes brought up to main c2ab1f71 (DEC-055, DEC-063, DEC-070, `params/th01.yaml` revision 29, `reports/gate-3/battery-guard.md`). **DRAFT on paper. Drawn; still to be bought, built and tested, and no fire test exists for such a pack. The gas and fire lines are unchanged since 2026-12-25 and still to be reviewed by a specialist.** The owner's words, passed on by the project lead (04:39 UTC): "Design the battery compartment similar to how an EV would be designed ... plant the battery in the floor down low to reduce center of gravity." **A finished product with the maker's dimensions, no pack of our own** (project lead, 04:49 UTC): two sealed batteries in one open steel frame of ours. It replaces the sheet for two outside wall units (commit 89427cc, kept as a record there).

**Five threads, one set of sizes.** Pack = "Design EV-style floor battery pack" (lead, owns every size). Gas = "Vent floor battery gas away". Cells = "Stop fire spreading between battery cells". Road = "Protect floor battery on the road". This sheet = "Write how the house systems connect". **○ means: no figure yet, the owner named fills it in.** Sizes come from DEC-055; this sheet repeats them.

**Four older findings this pack must answer, most dangerous first:**

1. **Its gas has to leave where nobody has to pass.** Four cells of 280 Ah can make about 15 m³ of burnable air; under the house there are about 11. **So nothing opens under the floor.** On a house 7.4 m long no outlet was found that misses every way out in every wind (`reports/gate-3/gas-in-wind.md`, fire thread's `battery-on-board.md`).
2. **A closed box full of cells can burst if its gas lights inside.** Hand sums gave 2 to 5 bar for our earlier boxes, 3.1 to 4.9 for one under the floor, and a duct of 200 x 500 mm still left 2 to 4 (`reports/gate-3/blast-vent.md`). **So a duct is for slow gas and no protection against a blast; without a test with real gas there is no answer.** A strong sealed case like a car's does not settle that; a car's case is not under sleeping people, and is tested.
3. **People stand, sit and cook on top of it.** Floor above under 60 °C for 30 minutes and no gas indoors (SAF-01). Our floor foam softens near 75 °C. The best build-up on paper, E (41 mm, 22.6 kg/m²), keeps its **foam side** under 70 °C for 42 minutes by hand sum, tight against the box, screws and edges not counted; now there are 10 mm of air above it and about 6 below, still to be run. **The 60 °C on top are still to be shown.**
4. **The road is 280 mm below.** Stones, kerbs, a jack in the wrong place, water and salt reach it first.

What the place is good at: low weight, far from the bed, away from the sun, no hole in a wall.

## 1. One set of sizes

**Frozen for drawing on 2026-12-25 by `decisions/DEC-055.md` (positions for CAD in `sim/floor-pack/dec-055.yaml`, lower frame and guard since DEC-070 in `sim/floor-pack-road/`): two finished MG Energy Systems RS230 side by side in one place between the axle tubes, in one open steel frame.** Provisional, on paper, nothing bought. **Changes only if a later fact breaks it.** Where a line further down still speaks of a half, it means one battery with its own fuse, control box, contactors, leads and gas pipe; where it speaks of a tray, a lid, a blanket or two places, this section counts. x from the inside of the front wall, y from the inside of the sun wall, z above the road, millimetres.

| | Value | Tag, owner |
| --- | --- | --- |
| Battery 1 | Box x 2,834 to 3,383, front sockets from 2,763, gas outlet to 3,421; y 634.5 to 1,023.5; underside z 346.5, 288 high; 95 kg | SOURCED size, pack |
| Battery 2 | the same x and z, y 1,122.5 to 1,511.5. **The 100 mm between them stay empty** | Pack |
| Energy | 23.6 kWh together, about 27 were asked | SOURCED |
| Cross tubes, steel 80 x 80 x 4 | x 2,584 to 2,664 and 3,652 to 3,732, rail to rail, z 550 to 630, 8 lower since DEC-070. **The rear one is also the frame's cross-member** | CALCULATED, pack, trailer |
| Side beams, steel 80 x 40 x 4 | x 2,664 to 3,652, middles at y 593 and 1,553. End plates of 8 mm at x 2,736 and 3,397, a crossbar 68 x 50 x 4 behind each. Frame along the road 31 Hz where 30 are asked, so nothing to spare | Read by the anchor study; welds, the rails and the maker's brackets still to be checked |
| Second hold | Steel angle as a catching shelf on the rail's web under each tube end | Trailer study, still to be solved |
| Fire floor | 41 thick, 10 of air above it, 14 below it to the batteries, x 2,584 to 3,732, rail to rail, top at z 689.5. It may sag 1 at most, and after every lift with a jack somebody looks at it. **The older order had 20 of air; the heat run for 10 is missing** | Pack, cells |
| Guard | Version 5: top sheet 3 mm on twelve runners of 2.5, 132 slots of 14 x 16.5, 0.030 m² open; 41 kg. **Air above it: 29 to the batteries, 9 to their cradles.** Underside z 280.5, 280 at least asked when hung. SIMULATED: all twelve fine runs hold 50 kN on a 30 mm stone, 40 asked; at a slot's edge just at our mesh rule | **Press test PT-54 on a real piece comes before the guard is built** (SAF-51 unmet) |
| **The 29 mm, settled here 2026-12-28** | This sheet asked 30. **29 as drawn is accepted, provisionally, until press test PT-54 has measured the dent.** The 30 had no sum behind it. What counts is SAF-51: nothing touches the battery. With 45 kN under the guard it comes about 6 mm closer to the batteries at most and 4.3 to the cradles, so about 23 and 4.7 stay (CALCULATED for the older 2.5 mm sheet; ASSUMED for the stone and for 3 mm). **The cradles are the narrow place, so both are measured with the batteries hung: 25 or more under the batteries, 8 or more under the cradles.** The simulated jack cases lift guard and batteries together. What a smaller gap means for gas stays with the fire study | CALCULATED, interface thread; road confirms the two fitting marks |
| Gas outlets | Rear end, to x 3,421, y 829 and 1,317, z 520, falling to 500 at x 3,652; pipe 80 inside, one each, never joined; 34 over the axle tube, 17 under the cross tube. Clamped to the frame, never to an axle | Outlet's height 7 lower since DEC-070: pack and gas draw the fall to 500 again |
| Gas pipes further on | Up the rear sun-side corner, x 4,960 and 5,095, to 1.5 m over the roof panels, folded for the road (4,972 up, 3,472 down, limit used 4,110). Two contacts each: "down and caught", "up and locked" | Gas, controls |
| Plugs | Front end; the plugs reach about 61 ahead of x 2,763, as high as the front cross tube. Cables 15 clear of the lower frame | Pack |
| Fuse | One at each battery, breaks at least 10 kA at 58 V DC | Electrical |
| Power bay | For each battery one Master LV (426 x 225 x 117, 4.9 kg, its contactor cuts plus) and **a second contactor in minus,** own pre-charge. **So the leads from the battery's fuse up to the bay are always live,** also after the red switch | Electrical |
| Currents used | 100 A for short times, 52 for hours, 69 charging | Cooling, electrical |
| Drains and tanks | No drain goes down between x 2,540 and 3,760. **The rear dirty tank goes behind the rear axle, from x 3,775** | Plumbing |
| Axles | 5,610 behind the hitch pin; may move 30 mm either way after the bare house is weighed, no more | Trailer |
| **Weight** | **538 kg complete, 546 with the rails' fire boards as now proposed:** batteries 190, the rest frame, cradles, guard 41, fire floor, shields, gas pipes, cables. The house: likely sum 5,577 kg, 93 under 5,670; middle of the estimate 5,664, 6 under. READY goes dark at 5,557 shown (12,250 lb) | CALCULATED, `params/th01.yaml` revision 35 |
| Hitch | 1,185 kg at 5,670 kg, 20.9%; the scale may show at most 1,225 | CALCULATED, weight study |
| Around the parked house | One hour between the end of a drive and anyone sleeping there; bare ground, nothing that burns, 1.5 m round and under it. Wading 15 cm yes, a flood of 1 m no | Road, ASSUMED |

**What a failing battery does** (cell thread and DEC-055's own answers, scaled from other cells, CALCULATED):

| | One cell | One battery, 16 cells | Both |
| --- | --- | --- | --- |
| All gas | 170 to 345 L | 2,800 to 5,500 L | **Plan with this: double** |
| Hydrogen fluoride | 12 to 26 g | 190 to 420 g | **double** |

- **Both batteries count as one fire and one gas source, always.** The maker's "no propagation" test counts as nothing until its report is seen.
- **Warning before the first gas: count zero.** The battery's own voltages, temperatures and dampness come as data, and nothing safe hangs on data.
- **The raised outlet has not passed:** by the gas page a large cell that empties in 9 s gives about 470 ppm where the fire thread takes 95 in ten minutes as lasting harm.
- **What one place costs:** one knock, flood or fire can take both. A fault in one may leave the other running, still to be shown.

**Accepted for drawing, still to be solved:** 23.6 instead of about 27 kWh; 280 instead of 300 mm; no UL listing; the maker asks for a moisture-free place and a splash cover, open below, is our ASSUMED answer; Phoenix from June to September is out without cooling.

**Where it does not fit the rest of the house yet:**

1. **The leads' holes are settled on paper:** four of 32 mm at x 2,262, 2,334, 2,410 and 2,482, two for signals beside them, under the power bay; the shell found 70 of 75 N/mm² at the edge, so there is no room for larger ones (`reports/gate-3/wiring-plans.md`). They lie inside the 0.6 m round the battery where section 2 wants no hole. Each lead therefore needs a gas-tight sleeve, and **fire still has to say yes.**
2. **The house floor over the pack carries fixing plates,** listed in the [fixing points](fixing-points.md). They may be glued in from above, but **no bolt goes through.**
3. **OPEN DANGER, HZ-72: the duct blocks at night after the evening test.** Ice, wet snow, a nest, a slipped joint, a crushed low run. Nothing notices, and there is no other relief: the gas leaves by the weakest joint or past the pipe, under the floor. **Nobody sleeps aboard with this pack.** What pack and fire answer together (05:09 to 05:11 UTC, hand sums, review still due):
   - **A second mouth on the same riser,** about 3.6 m up, behind a membrane at 4 kPa, about 3 kg. It covers ice at the top, a slipped joint, a top nobody raised, **not a blocked low run.** It is an emergency mouth: with the wind straight at it 2 to 6 times over the mark at the sun-side bed window.
   - **The blow test repeats itself through the night,** for example every half hour, by a small pump outside the gas path; blocked means bed alarm, everybody out. A pressure watch alone comes too late, since pressure rises only when gas is there.
   - A full second pipe costs about 30 kg and more joints: not now, unless a frost test shows that the low run ices up.
   - **Decided by the project lead, 05:12 UTC, provisional:** no gas-tight tray. An open frame, the duct straight on the battery's own valves, a gas outlet is a must, and nothing opens under the floor, so no weak place either. **It does not close the danger:** with a blocked low run the gas then leaves by the weakest joint under the floor, and the fire thread can show no way out for anybody. The same holds for a battery without an outlet, so the EPT is out unless its maker offers one.
4. **The drinking tank stands above the battery.** A tray round it with a sump ahead of the battery is on paper (`reports/gate-2/under-the-floor.md`); room for it and a trial with water are still to come (SAF-35 unmet).
5. **Tires stand on both sides, a tire fire of 60 minutes is unmet,** and the aluminum rails lead heat round the fire floor.
6. **The rear dirty tank stands above the gas pipes,** from x 3,775, with 50 mm and a steel shield between. In a battery fire its foam may soften and it may leak.
7. **The fuse sits at the battery in an open frame, and the leads to the bay are always live.** Section 2 asked for a gas-tight room of its own for all that can spark. With the contactors in the power bay only the fuse is left outside: it may open in gas. Electrical and fire have to judge it.
8. **Whether the bay's gas openings are large enough** has not been counted again for one place.

**HZ-72 stands in the [hazard list](../safety/hazard-list.md) now,** so the ready line that stood here is out.

## 2. Line by line

| Line | What crosses | Rule | Owner | State |
| --- | --- | --- | --- | --- |
| **Load path** | Weight, 3 g up and down, 0.8 g forward, 0.5 g sideways, 1.5, one fixing open (SAF-08). The fire thread wishes 20 g along the road | Hung on both rails by the pack's own frame. **Never on the floor panel, and the pack is no part of the trailer's frame:** taken out, the frame is as stiff as before | Pack, trailer | Still to be calculated |
| **Frame twist** | The rails twist on the road | Mounts let the frame twist without bending the case or opening its seal | Pack, trailer | Still to be calculated |
| **Heat to the frame** | A burning pack between aluminium rails | Aluminium loses strength from about 150 °C (ASSUMED). Shield toward each rail, or a proof that the house stands until everybody is out | Pack, trailer | Still to be studied |
| **Rear crash** | A car's front hits at just this height | About 1.5 m of free room behind the batteries now (DEC-055 study), 580 were asked. **The gas pipes and the rear dirty tank stand in that room.** Road's sum holds a side crash to about 19 km/h instead of 30 | Road, trailer | On paper |
| **Side crash** | The wheels do not cover the whole length | A push of 100 kN, our own number, passes by hand sums only if each tube end gets two steel angles; rail and bolts not summed for one place | Road | On paper |
| **Stones, kerb, grounding** | From below | Guard hung on the cross tubes, **never on the battery's frame.** **Slotted sheet of 3 mm on runners, 29 mm of air to the batteries and 9 to the cradles, simulated (section 1).** A 45 kN jack belongs under the marked places of the lower frame only; at the guard's free side 31 kN hold. A lasting dent over 5 mm: new guard. The case: no dent at all. After any hard blow a trained person looks from below before anybody goes back in (SAF-51) | Road | SIMULATED, press test to come |
| **Jack, legs, straps** | Somebody lifts at the wrong place; ground straps run below | Marked lifting places away from the pack; no strap touches it at any angle | Road, trailer, anchors | New |
| **Tyre burst, hot brake, fire from the road** | From the wheels | **Board on the rails only, 25 mm outside, 10 inside, along 2.0 m at the wheels; never on or round the battery,** where it would turn one failed cell into a whole battery (spread study). **60 minutes of tyre fire are unmet:** rail 21 to 35 minutes, cells about 5 (road, hand sums). Heat sensors at each wheel and under each half: section 4 | Road | On paper |
| **Water, salt, washing** | From outside | Case tight; drain holes in the guard, not in the case. **A tight case breathes with the weather and collects its own water:** a breather with a membrane that ends in the gas duct, never under the floor, and a water sensor at the lowest point. **The maker asks for a moisture-free place.** Ours is a splash cover on four sides, open below (ASSUMED enough); the case can be colder than the dew point on 1 to 33 days a year in Minneapolis. Wading 15 cm at most | Pack, gas, road | New |
| **Tanks and drains beside it** | A cracked tank, a wet joint | No tank, joint or drain above it. A tray and a slope that lead water away, frost included (SAF-35). Tank warmers never touch the case | Plumbing, pack | **Open: the drinking tank stands above it,** its tray is still to be tried. The rear dirty tank is behind x 3,775; its overflow and drain hose end 2.1 m from the rear door |
| **Floor above** | Fire and gas toward the rooms | **The house floor counts as no fire barrier, and in a fire as no gas seal** (project lead, 05:02 UTC): its foam softens and its glue lets go. Case, pipe and fire floor must do all of it alone. The house floor still has no hole, hatch, cable, pipe, screw or duct over the pack and 0.6 m past it, **except the leads' six holes, which fire still has to accept** (section 1, point 1): that helps only while it is cold. **Its underside stays at 75 °C or less for 30 minutes** (project lead, provisional; the foam softens there), its top under 60 °C, tested with a person's load | Pack, fire; the floor without holes: shell | **Still to be shown** |
| **Air gap** | Between pack and floor | Open air, 10 mm in DEC-055 (20 in the fire thread's order), **between house floor and barrier.** Never a closed hollow space | Fire, pack | Provisional, still to be tested |
| **Inside of the case** | Gas that lights before it leaves | Gas must have a short free way to the relief opening, past the cells. The case is the maker's: its opening pressure is still unknown, so the gas study's careful figure counts | Gas, pack | **Still to be shown** |
| **Gas duct** | Hot, burnable, poisonous gas and sparks. **Slow gas only, no blast** | Steel, own way to outdoors, outside the rooms, no other pipe in it. One for each half, or a flap that cannot let gas from one half into the other. Water, ice, insects, mud and a parked snow bank must not shut it, and somebody can see that. No fan in it or among the cells until a fire engineer decides | Gas | 80 mm inside, outlet flange kit MG3000473; its seals count as lost in a fire, so the joint needs a metal clamp of its own |
| **Outlet** | The same, outdoors | Not under the floor. Not within 3 m of an air inlet (SAF-14), not within 1 m of a way out (SAF-01): **both are least figures, not safe distances** | Gas, fire, layout | 1.5 m over the roof panels, not passed |
| **Main cable** | At 48 V: 100 A for short times, 52 for hours | Plus and minus together, in closed pipe along a rail, up to 5 m; to 10 m thicker (electrical). Enters the house where no fire of the pack reaches it. **Plugs at the front end; always live up to the bay** | Electrical | Holes placed, section 1 |
| **Fuse** | Short circuit | As near to the cells as it can be, in the open frame (DEC-055). Breaks the full current at 60 V DC. One for each half; the short lead before it has double insulation | Electrical, pack | 150 A in the older study, at least 10 kA breaking; none chosen |
| **Room for everything that can spark** | A fuse, a cut-off or a relay that opens in gas can light it, and the first alarm opens the cut-off just then | Contactors, relays and control boxes in the power bay (DEC-055), so the bay must keep battery gas out. **Only the fuse stays at the battery,** see section 1, point 7 | Pack, electrical | Decided, fuse open |
| **Start again** | After the red switch. A half whose box has opened by itself, also when empty, needs the professional's key | **START and BOX for each half, inside; a second set outside under a locked flap works only for the road** (wiring plans, 2026-12-25). It never starts a half whose gas, heat or water signal is on. After heat or gas the half stays off until a professional has cleared it, also when the signal has gone out (SAF-45); the lock for that is drawn (DEC-063): a permit for one start, a key for each half in the closed bay. **It needs from the maker's box two proofs a half that its contactor is closed, opening at once. That part is still to be found; until it is found and tried with every kind of trip, starting a half is forbidden, and so is bridging the proof** | Electrical | Drawn on paper, proof still to be found |
| **Cut-off** | Plus **and** minus of each half | In the power bay, held closed by the stop loop; a welded contact shows. Chargers stop first; the box follows 0.5 s later, our own cut-off after 1.5 s. A pull handle a person or the fire service reaches **from the side of the house, without crawling under it** | Electrical, pack | Still to be chosen. The cable from the battery's own fuse to the bay **stays live after the cut-off opens** |
| **Voltage clamp** | One half switches itself off in full sun | A must (electrical). Between solar controller and cut-off, not in the pack | Electrical | None chosen, **N-52** |
| **Two halves** | | Electrically apart, never joined; 100 mm of empty air between them. **Expect a fire in one to take the other:** both count as one in every sum of gas | Pack, cells | Settled, DEC-055 |
| **Earth** | Case, guard, shield and duct | Joined to the earth bar at 0.1 ohm or less (SAF-09), by a wire of their own, thick enough for the short-circuit current. Battery minus meets earth at one place only, inside the house | Electrical | Not sized |
| **Warmth and cooling** | Section 3 | | Pack, climate | ○ |
| **Service** | The pack comes out | Lowered on a table, house on its stands; nobody lies under it while it hangs on one fixing. One battery weighs 95 kg | Pack, build plan | New |
| **Tests** | Protections nobody can see | Every sensor in the case has a test point reached from the side of the house; cut-off and locks are tried before each winter and summer; relief, heat fuses and membrane carry a date for replacement (SAF-41). **What cannot be tested is not counted as a protection** | Pack, electrical | New |

## 3. Frost and heat

- **Adopted from the cooling thread, 05:36 UTC, provisional, SIMULATED:** no cooling loop; no stay above a forecast high of 35 °C; forecast low for the stay and the day before not under -20 °C; heater pads of 400 W a half, only with outside power.
- **Heat steps, decided by the coordinator, provisional** (gate2/battery-on-board 7165e2a). The signal is the hottest cell, not the average. It comes as data, so our own heat sensors stand beside it:

| Hottest cell | House | People |
| --- | --- | --- |
| 42 °C | Our own switch stops the chargers, never the battery; alarm | Less load |
| 45 °C | The battery also stops charging by itself | Leave today |
| 53 °C | Alarm | **Everybody out** |
| About 55 °C | The battery may stop giving power: climate units, fans, lights, network off | Already out |

- **Both halves hang in the same air and can stop on the same afternoon:** two halves are no backup for heat, so alarms and exit lights need batteries of their own. In Phoenix's worst case MG passes 55 °C on about 2 days a year; no run did on days up to 35 °C (SIMULATED).
- **Open since the free air round the battery was settled:** a bare half follows the weather within about 4 hours (pack thread, ASSUMED). Proposed until cooling has run it: no charging under 0 °C at the cells, no discharge under the maker's limit of -20 °C. A cover only on a parked, empty house. The older aim was 8 to 10 °C by insulation all round, **which is out.** Bare cases cost much power: by electrical's review (passed on by the project lead at 04:42 UTC, no page seen here) Denver would miss about 950 instead of 650 kWh a year, Minneapolis 2,120 instead of 1,540.
- **The frost trap (N-50).** If a pack's own heater stops at 5 °C and charging is freed only at 6, a frozen pack never charges again. **The warmer's switch-off point lies above the lock's release point:** charging stops at 4 °C and comes back at 6 (electrical; SAF-02 asks 3 at least), so the warmer holds 8 to 10. The lock is never lowered to fit a heater.
- **A lock on the case can free a frozen core.** The modules are sealed, so our sensors sit on their cases, two of different kinds, and only a cold chamber test can set the wait after frost.
- **Warmer:** thermostat, a hand-reset cut-out at 43 °C and a heat fuse in line (SAF-02), a lamp for "tripped". It must not need the frozen half's own charge. **Both halves share one frost, so with both flat and frozen only a shore lead, the truck or milder weather helps.** No feed from one half to the other without electrical's word: it would be a way past the locks.
- **Heat:** no cell over 45 °C at 50 °C outdoors (SAF-02). Under the floor there is shade, but the road is hot, and the guard shuts out some of the wind. The old box needed a liquid loop. **A loop crosses the gas-tight floor nowhere; it goes round outside.** Coolant that leaks into a 48 V pack is a fire of its own: no joint inside the case.
- **Our frost and heat switches stop the chargers only, never the battery contactors** (project lead, 05:02 UTC): a false trip must not make the house dark. The disconnect at too much heat that SAF-02 asks for is the battery's own guard, at its maker's limit. The heat contacts that show a failing cell are another thing: they belong to the alarm of section 4 and do open that half.
- **Insulation that burns counts in the fire sums.** Mineral or ceramic first.

## 4. Signals

**Every lost signal counts as the dangerous case.** No safety function uses the data line, the server or the network.

| Signal | How | To | The house does | Lost | Owner |
| --- | --- | --- | --- | --- | --- |
| **First sign of a failing cell** | **OPEN since the open frame: the wired sensor has no place any more,** since no tray holds the gas for it. To try: one in each pipe at the valves, two of different kinds, one under each half where a leak would drift. **Until placed and tried nobody sleeps aboard.** With it and heat contacts on the module's case. Hydrogen is one kind, pressure or heat of the case top the other. They see a failing cell only after its first gas; the module's own warning comes by data. They run on the alarm battery, or on one fused, isolated converter for each half ahead of the cut-off, marked "live after switch-off": gas can come after the switch-off | Alarms by wire, controls | "Battery, get out." **By wire, everything off that blows or can spark: all fans, both climate units, hob, preheater, water heater, garden lamps, dosing machine, both halves' pack warmers, charging, then inverters and that half's cut-off.** What stays on: next table | Counts as alarm if the data or that half is lost too. Alone: loud, everybody up, nobody sleeps there until mended | Cells, pack; alarms: electrical |
| **Battery gas in the house** | Detectors at the fresh-air inlet and low in the rooms above the pack | The same | "Gas, get out", the same things off | **Counts as gas** | Climate |
| Relief opening or duct has opened | Contact or tear wire | The same | As the first sign | Counts as open: not ready to leave, message | Gas |
| Frost lock, hot lock | Plain thermostats, two loops each; hot at 40 to 42 °C | Electrical | No charging. **The contactors stay closed** | No charging | Pack, electrical |
| Water in the case | Two contacts at the lowest place of each guard, a broken wire counts as wet (pack thread plans them); test point at the side, no place yet | **By wire to both sirens and the exit lights,** then controls and a lamp. Still to be drawn: until then nobody sleeps aboard | **Both halves stop charging, everybody out.** A cut-off does not make wet cells dead | Counts as wet: message, nobody sleeps there | Pack |
| **Wheel or tyre fire while parked** | Hub, tyre and wheel-air sensors stay awake: heat sensors in the air at each of the four wheels and two under each half, 60 °C (ASSUMED), hub limits as in SAF-31 | By wire to the bedroom siren within 30 seconds, on a small battery of their own, no home server between; **works with the house power off and after battery gas has cut the house.** The bed door shuts by itself, as on smoke. The bed window away from the burning wheel lights up; wheels on both sides hot: both blink | Everybody out: from the bed by a bed window, from the rooms by the door away from the fire. **That both sleepers get out in time is still to be shown, so it blocks sleeping** (bed fire, gate3/bed-fire-simulated 3bd4bac) | Amber lamp, nobody sleeps in the house | Road (62a1ce1), bed fire, electrical |
| *With the line above* (bed fire, 05:44 UTC) | | **The fire sound of SAF-44, no fifth sound:** out by a window at once, as in any fire; which window, the light says | **Wheel fire and battery gas together: no window lights alone, both blink.** Take the one without glow or smoke. Battery gas never names a side | | Bed fire |
| Blow from below | **Nothing yet;** asked for: tear wire or dent mark on the guard | Cab, departure check | Lamp, "stop and look". Until then a look before every trip | Not ready to leave | Road |
| **Charge for the cold night alarm** | A meter of our own for each half, with a relay for 80% ([ICD-13](ICD-13-cold-night-alarm.md)) | Alarm chains | Wakes people | Counts as low | Electrical |
| Cells' voltages, current, temperatures | Data, isolated from the frame | Controls | Load steps, message | Charge counts as low | Controls |
| Cut-off open or welded | Auxiliary contact | Electrical, controls | Lamp | Counts as welded | Electrical |

**What still lights the way out and sounds the alarm.** Nothing here may hang on either half of the house battery. Planned on paper, **no exit light is chosen and none of this was tried in the dark.**

| | Power | Comes on | If it fails |
| --- | --- | --- | --- |
| **Exit lights:** two at each bed window, door, the stairs **and the bath window, twelve** (SYS-006: 10 lux on the floor, 90 minutes) | **A battery for each lamp.** Not the alarm batteries. **No lamp found has that, is rated for gas, is light and charges from 12 or 24 V.** Nearest: Moflash SD40IS with a small battery of its own in a box outside the gas, not worked out ([page](../reports/gate-3/exit-lights-sirens.md)) | **All together, with any alarm that sends people out, before anything else is cut,** and by themselves when their feed goes. Never by a server | The second lamp at the same way. **10 lux is still to be shown: SYS-006 unmet.** The parts list has ten since 1570e0a (gate4/buying-order) |
| **A light over each outside step** | Its own battery | With every alarm | New, asked by the anchors study; not in the parts list |
| **Room lamps,** 24 V | The two halves | **The gas alarm does not switch them off:** a lamp that burns on makes no spark, the switch would. They go out with the half that feeds them. Nobody touches a switch | Exit lights |
| **Siren 1** in the rooms, second sounder at the bed (candidate: MEDC DB5, 12 V; its loudness with our tone still to be shown) | Alarm battery | Battery gas, water in the case, a half off for no known cause, each by its own contact | Siren 2 |
| **Siren 2** at the bed (the same) | The bed alarm's own battery | The same three, **by a second contact, not through siren 1** | Siren 1 |
| **Smoke and carbon monoxide alarms,** linked | Each its own battery | By themselves; battery gas can hold much carbon monoxide, but **do not count on them for it** | The others |
| **Sensors at the batteries and in the pipes** | Alarm battery, or the feed ahead of the cut-off | | A lost signal counts as an alarm |

- **Order, by wire:** sirens and exit lights first, fans and heaters at once, inverters and the half's cut-off last. A test passes only if the way out is never dark, not even for a second.
- **Everything that stays on stands in the gas too.** A light that switches on in gas must be rated for gas. Burning all night avoids the spark of the switch, not that of a broken wire. Barriers, relays, alarm batteries and the battery's cut-off, which sparks itself, sit in boxes where the gas does not come. **Those boxes have no place yet.** A fire engineer has to judge it.

**Whatever product comes brings its own battery guard.** If it tells its faults by data only, our own wired sensors are the only alarm by wire, and they have no place yet (N-53).

## 5. When something fails

| Fault | House does | People do |
| --- | --- | --- |
| **A cell fails** | Section 4, first line. **The alarm may name where the battery burns, never a side as free:** wind from behind takes both sides (`gas-in-wind.md`) | Out, away from the battery, then crosswise to the wind, far away. Never back in before the fire service says so (SAF-45). **People at the table sit above it: they leave first** |
| **The gas lights at the outlet or inside** | Nothing more can be done | The same. That is why the case and the duct must be shown to hold or open the right way |
| **A half switches itself off, no known cause** | That half dark: it may be the first sign. **An alarm on both sirens is on the wiring sheets and in the program, still to be built and tried (N-52).** The tie is never closed by itself | **Everybody up and out. Nobody sleeps there until the cause is known** |
| **Both off,** cause still unknown | Alarms, and exit lights on a battery in each lamp. Both fans are dead | **As a battery alarm: everybody out at once, no airing, no waiting** |
| **Hit from below, grounded, flooded, a burst tyre, a wheel fire** | **No sensor notices a blow yet: open.** Heat and water sensors at the batteries, and sensors at hubs and tyres, warn in the cab | **Stop, get away, park outdoors 40 m from people and houses, nobody in it.** A crushed cell can burn hours or days later. Not charged until a trained person has opened and checked it. Guard looked at before every trip |
| **Duct blocked,** by day or in the night after the test | **Nothing notices, and there is no other relief. Open danger, section 1, point 3** | Blow test every evening, a look after every snowfall. **Neither covers the night** |
| Tank or pipe leaks beside it | Leak sensor: water off | If the case is wet inside: everybody out, house parked away from others, nobody goes back until a technician has opened it |

## 6. What proves it

None run. The maker's papers cover the module alone. **Tray, duct, fire floor and guard are ours, and so is every proof of them.**

| Check | Passes if |
| --- | --- |
| One cell heated until it fails, in a real module, then a whole half | No second cell follows, or the gas and heat of all that follow are inside what case, duct and floor were made for. Litres, seconds and hydrogen fluoride measured |
| Case and duct with real gas, lit on purpose | Nothing opens but the relief; nothing toward the floor |
| Fire test of pack, floor and rail together, 30 minutes | SAF-01, and the rail still carries |
| Battery gas alarm at night, one half dead, then the other, then the alarm battery flat, then one exit light dead | At least one siren of 75 dBA at the pillow, and 10 lux on both ways out without a dark moment |
| Smoke test of the parked house, wind from four sides and calm | Which ways out stay clear, by name |
| Shake, drop onto the guard, pressing from below, dip in salt water, frost and heat | By the road thread's list; then opened and looked at |
| Table of single faults: each wire of section 4 broken, shorted, crossed A with B | No fault is silent; no frozen or hot half is charged |
| Half switched off at full solar and full load, 20 times | Voltage stays under the lowest rating on that half |
| Earth, case to bar | 0.1 ohm or less, dry and wet |

**These tests need a laboratory, money and a fire engineer. Only the owner decides that.** Until they are done nobody sleeps above or in front of it.

## Open, and who answers

- **Pack:** only from the maker, once the owner says yes to asking: drawing, towed house, moisture, fire test report. Until then its own answers count, ASSUMED (`reports/gate-3/floor-battery-own-answers.md`, gate2/floor-pack).
- **Gas:** inside of the case, duct, outlet, the gap under the floor.
- **Cells:** does a second cell follow; litres, seconds, poison; minutes of warning.
- **Road** (`reports/gate-3/battery-guard.md`, `floor-pack-road.md`): how a blow is noticed; the press test; deepest water.
- **Trailer:** rails at the cross tubes, 8 mm lower. **Plumbing:** tray round the drinking tank, tried with water. **Shell:** gas-tight floor. **Electrical:** the proof that the maker's contactor is open, fuse, clamp.

## Checks

**Third version (DEC-055, 2026-12-25):** one separate reader looked at sizes, weight, leads and the fixing list, **not at gas and fire;** 9 findings, worked in. The worst: DEC-055 had moved on while this sheet was written, and the leads' place was called the only one. These corrections still need a second reading.

The values of 05:02 and 05:03 UTC (product open, start button, exit lights, night block of the duct, guard and shield) came after the review below and were checked by a second helper, 10 findings, worked in. The worst: water in the case and a half dropping out reached no siren; the rule for dead fans sent people to a window beside a venting battery; the exit lights stood only at the doors a battery fire takes away. These corrections still need a second review.

The first version, for wall units, had one separate review with 9 findings; the lines taken over from it carry them. One separate review of this version by a Claude helper, 10 findings, worked in. The worst: the alarm left heaters and switches running that can light the gas; it named a clean side, which does not exist; the cut-off itself could spark among the cells; a duct was written as if it helped against a blast. The corrections still need a second review.
