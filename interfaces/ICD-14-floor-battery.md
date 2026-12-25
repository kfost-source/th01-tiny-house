# ICD-14: battery pack under the floor

2026-12-25, second version. **DRAFT on paper. Nothing is drawn, bought, built or tested, and no fire test exists for such a pack.** The owner's words, passed on by the project lead (04:39 UTC): "Design the battery compartment similar to how an EV would be designed ... plant the battery in the floor down low to reduce center of gravity." **A finished product with the maker's dimensions, no pack of our own** (project lead, 04:49 UTC): two sealed modules, each in a tray of ours. It replaces the sheet for two outside wall units (commit 89427cc, kept as a record there).

**Five threads, one set of sizes.** Pack = "Design EV-style floor battery pack" (lead, owns every size). Gas = "Vent floor battery gas away". Cells = "Stop fire spreading between battery cells". Road = "Protect floor battery on the road". This sheet = "Write how the house systems connect". **○ means: no figure yet, the owner named fills it in.** Nobody uses a size that is not in section 1.

**Four older findings this pack must answer, most dangerous first:**

1. **Its gas has to leave where nobody has to pass.** Four cells of 280 Ah can make about 15 m³ of burnable air; under the house there are about 11. **So nothing opens under the floor.** On a house 7.4 m long no outlet was found that misses every way out in every wind (`reports/gate-3/gas-in-wind.md`, fire thread's `battery-on-board.md`).
2. **A closed box full of cells can burst if its gas lights inside.** Hand sums gave 2 to 5 bar for our earlier boxes, 3.1 to 4.9 for one under the floor, and a duct of 200 x 500 mm still left 2 to 4 (`reports/gate-3/blast-vent.md`). **So a duct is for slow gas and no protection against a blast; without a test with real gas there is no answer.** A strong sealed case like a car's does not settle that; a car's case is not under sleeping people, and is tested.
3. **People stand, sit and cook on top of it.** Floor above under 60 °C for 30 minutes and no gas indoors (SAF-01). Our floor foam softens near 75 °C. The best build-up on paper, E (41 mm, 22.6 kg/m²), keeps its **foam side** under 70 °C for 42 minutes by hand sum, tight against the box, screws and edges not counted. **The 60 °C on top are not shown.**
4. **The road is 300 mm below.** Stones, kerbs, a jack in the wrong place, water and salt reach it first.

What the place is good at: low weight, far from the bed, away from the sun, no hole in a wall.

## 1. One set of sizes

From the pack thread 05:05 UTC (`sim/floor-pack/pack.yaml`, gate2/floor-pack, 80ea6b9; third sizes), the road thread 05:03, the gas thread 04:57 (`reports/gate-3/floor-battery-vent.md`, gate3/floor-battery-vent, bbd71e4) and the cell thread 05:09 (`reports/gate-3/battery-spread.md`, gate3/battery-spread, 98d5598). **Hand sums and models; one review of the pack page, its corrections not reviewed.** x from the inside of the front wall, y from the sun side, z above the road, millimetres.

| | Value | Owner |
| --- | --- | --- |
| Place, provisional | Two bays, outside of the shield: 561 mm along the house, up to 1,220 across, middle at y 1,073 (so y 463 to 1,683). Half A from x 2,709 between the axle tubes, half B from x 3,745 behind the wheels | Pack, trailer |
| Heights, from the top | Fire floor 41 (697 to 656); mineral blanket 20; lid 1; air 5; battery 250 (630 to 380); tray floor 2.5; fire shield 25; air 20; guard 25. **Lowest point 308** | Pack |
| Above the road | 308 mm, 8 more than the limit of 300 | Pack, trailer |
| **Weight** | **At least 410 kg** with the EPT, 436 RoyPow, 469 Expion360; not in it: jacket on the gas pipes, heater, stiffer rails, sensors. The weight list has 412 (N-54) | Pack, weight |
| Lid | 1 mm steel with ribs, 16 kPa: rib 130 of 235 N/mm² | Pack |
| Fuse, cut-off, pre-charge | A box of their own outside the tray, open to outdoors. **Place not drawn** | Pack, electrical |
| Gas duct | 80 mm steel for each half, never joined, under the floor to the rear sun-side corner, x 4,960 and 5,095, y -70, then up, in a jacket of 25 mm (pack thread, 05:09 UTC). **719 mm from the rear glass door's opening, 5 mm from the guard bar, still in the crash zone.** Behind the bar it runs crosswise 0.45 to 0.53 m above the road and needs a cover. The rear door is the second way out, never the first, in a battery fire | Gas, pack |
| Outlet | 1.5 m above the roof panels, folded for the road, no filter. Evening blow test for a blocked or missing pipe; plug test at 1 kPa at each set-up for small leaks; screw cap at the lowest point to drain water. About 42 kg for both halves | Gas |
| Relief | Closed tray, older design: membrane of 2 kPa into the duct of its own half. **Since 05:12 UTC an open frame, the duct on the battery's own valves** (point 3 below) | Gas, pack |
| Blast | A flat tray is no better than the older 2 to 4 bar, so its free space is filled with mineral solid. Inside the module only the maker's test speaks | Gas, pack |
| Mounts | Four short arms a half to the rail webs, z 535 to 615, no cross beams. Loads 20 g along, 8 g sideways, 4.5 g up and down with one missing: 199 of 240 N/mm² for the EPT. Bolts, tray ends and rail webs not checked | Pack, trailer |
| Service | Each half comes down through the guard on a lift table | Pack |

### The product, may still change

**All sizes above follow from this one table.** The project lead may change to a listed RV battery with small cells; then this table and the next are written anew, section 1 is read again, and sections 2 to 6 stay.

**No product is chosen.** Three come near and none has every paper we ask for. Drawn with the EPT.

| What the house needs to know | Must be | EPT 48 V, two (drawn) | RoyPow MBmax14.3H, two | Expion360 Edge, eight |
| --- | --- | --- | --- | --- |
| **Runs alone at 48 V** | Yes, in the maker's papers | Yes by its page | **Not shown:** its brochure starts at two in a row | Yes by its manual |
| Energy, weight bare / with everything | About 27 kWh | 28.6 kWh, 204 / 410 kg | 28.7, 224 / 436 | 24.6, 243 / 469 |
| Size | Fits the bay | 810 x 425 x 250 mm | 800 x 465 x 247 | 558 x 450 x 105 each |
| Cells | Small ones make less gas each | Large, "semi-solid" iron phosphate | 280 Ah iron phosphate | Small round ones |
| **One cell does not light the next** | Published test with numbers | Missing; the ship version passed | Said by its approval, no numbers | Missing |
| **Outlet a duct can be fixed to** | Yes, with its pressure | **Missing** | Yes, pressure not known | **Missing;** manual wants vents |
| Listing an RV inspector expects | UL 1973 or 2054 | Missing | Missing | UL 1973 by its manual |
| Water | Tight, or a tight tray | IP65 | IP67 | Not for water |
| **Fault by a plain contact** | Yes, else only our own sensors | Not known | Data only, as far as read | Not known |
| Towed, closed tray, lying across | The maker's written yes | Not known | Not known | Not known |
| Own heater | Stops above 6 °C, or ours holds 8 to 10 (N-50) | Not known | Not known | Not known |

**Without an outlet on the case there is nothing to fix a duct to:** the gas then fills the tray first, and point 3 below weighs more.

**What a failing battery does, for an ordinary 280 Ah cell and 16 in a half, as in the RoyPow; not for the EPT or Expion360** (cell thread; the inside of the case is ASSUMED):

| | One cell | All 16 cells, one a minute |
| --- | --- | --- |
| All gas | 210 L (measured 165, upper 420), main burst a minute or less | 3,400 L (upper 6,700) |
| Hydrogen fluoride | 14 to 32 g | 230 to 750 g |
| Top of the case | about 140 °C on average | 500 to 560 °C |
| Foam of the house floor, with an older 25 mm board and 40 mm of air | 66 °C | **over 75 °C after 11 to 23 minutes** at one cell each minute or every 5 minutes, **after 4 if all go at once;** later about 370. **This is how long the floor lasts, not time to get out** |
| The other half | | **Withdrawn that it stays under its limit: count both halves as one battery in every gas sum** |

- **Does a second cell follow?** The ship certificate says no for one failed cell. The model agrees with a small margin only; two cells at once, or one missing sheet, take them all. **So the whole half is the case to plan for.**
- **Warning before the first gas: count zero.** Only the module's own voltages and temperatures can give one, and they come as data. One published overcharge test showed fast heating about 6 minutes before; for a crushed cell or one that fails from inside there is nothing. The sensors in the tray see it after the first gas: hydrogen as one kind, pressure or heat of the case top as the other.
- **Gas at the openings, raised outlet, own hand sum, not reviewed:** the plume passes over; the lee of the house decides. With an ASSUMED factor of 3 over an even mixture, one cell in 30 s gives 64 to 144 ppm of hydrogen fluoride at 1 m/s and twice that at half the wind; all 16 cells about 30 to 75 for a quarter of an hour, and twice that at half the wind. **30 s is not the careful case: for a burst of 9 s the gas thread's page gives about 470 ppm for a 280 Ah cell and 167 for 100 Ah. So the raised outlet does not pass.** The fire thread takes 95 ppm in ten minutes as lasting harm and 170 as danger to life. **The factor has no source; a calm night and a fallen or blocked pipe are not covered.**

**Where these sizes do not fit this sheet yet:**

1. **The floor may not stand 30 minutes if a whole half goes.** The figure is for the older 25 mm board; the 41 mm now drawn needs its own run. 60 °C on top is not shown.
2. **Air and barrier, order turned round** (fire thread, 05:19 UTC, after gate3/battery-spread 44ac0c5; its earlier order was the weaker one). From the house floor down: **20 mm of open air, barrier 41 mm, battery;** a second gap below the barrier if there is height. Rail to rail, no screw over the battery. The gap's edges get steel mesh and a strip that swells shut in heat; closed towards the front door. On paper the floor's underside then stays at 75 °C for 30 minutes. **For a tyre fire of 60 minutes the floor is not shown.** Nothing tested. The heights in the table above are older: the pack thread owns them and has the same correction.
3. **OPEN DANGER, HZ-72: the duct blocks at night after the evening test.** Ice, wet snow, a nest, a slipped joint, a crushed low run. Nothing notices, the tray has no other relief, and the lid lifts beside the front door. **Nobody sleeps aboard with this pack.** What pack and fire answer together (05:09 to 05:11 UTC, hand sums, not reviewed):
   - **A second mouth on the same riser,** about 3.6 m up, behind a membrane at 4 kPa, about 3 kg. It covers ice at the top, a slipped joint, a top nobody raised, **not a blocked low run.** It is an emergency mouth: with the wind straight at it 2 to 6 times over the mark at the sun-side bed window.
   - **The blow test repeats itself through the night,** for example every half hour, by a small pump outside the gas path; blocked means bed alarm, everybody out. A pressure watch alone comes too late, since pressure rises only when gas is there.
   - A full second pipe costs about 30 kg and more joints: not now, unless a frost test shows that the low run ices up.
   - **Decided by the project lead, 05:12 UTC, provisional:** no gas-tight tray. An open frame, the duct straight on the battery's own valves, a gas outlet is a must, and nothing opens under the floor, so no weak place either. **It does not close the danger:** with a blocked low run the gas then leaves by the weakest joint under the floor, and the fire thread can show no way out for anybody. The same holds for a battery without an outlet, so the EPT is out unless its maker offers one.
   - **The tray, its lid, membrane, blast filling and weight in the table above are the older closed design.** The pack thread draws the open frame.
4. **Tyres on both sides of both halves,** its weak point: burst tyre, hot brake, stones, axle travel. **The frame's two crossed flats at z 565 run through both bays and carry load;** without them the frame check does not hold until it is run again (trailer).
5. **One half may light the other:** both halves count as one battery in every gas sum, so twice the litres and the hydrogen fluoride of the table. The gas thread's sums are for one cell.
6. **No weight to spare:** the house comes to 5,666, 5,692 or 5,725 kg against 5,670, and each sum is a lower limit.
7. **Side crash:** 296 mm to each rail web with the EPT, 908 mm wide in its shield; 140 only with the Expion360 (pack thread, 05:09 UTC). The road thread sums both.
8. **Shield against a tyre fire, two designs.** Pack and road seal it round the tray, four sides and below. The cell thread says never wrapped round the tray, since it keeps the battery's own heat in: on the frame, with moving air between. The pack lead decides, with the road and cooling threads.

**Ready line for the hazard list,** for the requirements thread, which also has to name HZ-72 in SAF-01 and SAF-41:

| No. | Danger | Who | Harm | Measures | Rules | Specialist |
| --- | --- | --- | --- | --- | --- | --- |
| HZ-72 | The gas pipe of the floor battery blocks at night, after the evening test: ice, wet snow, a nest, a slipped joint, a crushed run. Nothing notices. If a cell then fails, poisonous, burnable gas leaves low under the floor, by a lifted lid or the weakest joint, and no way out can be shown | Occupants asleep, pets, neighbours | 5 | None shown. Studied: second mouth on the riser, blow test repeated through the night with an alarm at the bed, pipe on the battery's own valves in an open frame. **Until one is proven nobody sleeps aboard with this pack** | SAF-01, SAF-41 | Yes, fire |

## 2. Line by line

| Line | What crosses | Rule | Owner | State |
| --- | --- | --- | --- | --- |
| **Load path** | Weight, 3 g up and down, 0.8 g forward, 0.5 g sideways, 1.5, one fixing open (SAF-08). The fire thread wishes 20 g along the road | Hung on both rails by the pack's own frame. **Never on the floor panel, and the pack is no part of the trailer's frame:** taken out, the frame is as stiff as before | Pack, trailer | Not calculated |
| **Frame twist** | The rails twist on the road | Mounts let the frame twist without bending the case or opening its seal | Pack, trailer | Not calculated |
| **Heat to the frame** | A burning pack between aluminium rails | Aluminium loses strength from about 150 °C (ASSUMED). Shield toward each rail, or a proof that the house stands until everybody is out | Pack, trailer | Not studied |
| **Rear crash** | A car's front hits at just this height | 580 mm asked to the back of the guard bar, 586 there, 509 to the body (pack thread): **6 mm to spare, and the gas ducts stand in this zone** | Road, trailer | On paper |
| **Side crash** | The wheels do not cover the whole length | 296 mm free on each side with the EPT, 140 with the Expion360; to be summed again | Road | On paper |
| **Stones, kerb, grounding** | From below | Guard of 2 mm strong steel with runners 25 mm deep, hung on the cross tubes, **never on the tray;** 20 mm of plain air to the tray. It moves 13 mm under a 45 kN jack, 11 under a blow of 150 J. A lasting dent over 5 mm: new guard. The tray: no dent at all | Road | On paper, partly a guess |
| **Jack, legs, straps** | Somebody lifts at the wrong place; ground straps run below | Marked lifting places away from the pack; no strap touches it at any angle | Road, trailer, anchors | New |
| **Tyre burst, hot brake, fire from the road** | From the wheels | Shield on the tray, four sides and below: 25 mm microporous board sealed in 0.8 mm stainless. It takes the place of foam and wool | Road | On paper |
| **Water, salt, washing** | From outside | Case tight; drain holes in the guard, not in the case. **A tight case breathes with the weather and collects its own water:** a breather with a membrane that ends in the gas duct, never under the floor, and a water sensor at the lowest point. The lid stands 16 kPa inward, the breather sits high up, no drain in the tray, holes in the guard (road). Deepest water allowed: ○ | Pack, gas, road | New |
| **Tanks and drains beside it** | A cracked tank, a wet joint | No tank, joint or drain above it. A tray and a slope that lead water away, frost included (SAF-35). Tank warmers never touch the case | Plumbing, pack | New. **Tanks and pack want the same bays** |
| **Floor above** | Fire and gas toward the rooms | **The house floor counts as no fire barrier, and in a fire as no gas seal** (project lead, 05:02 UTC): its foam softens and its glue lets go. Tray, lid, duct and fire floor must do all of it alone. The house floor still has no hole, hatch, cable, pipe, screw or duct over the pack and 0.6 m past it: that helps only while it is cold. **Its underside stays at 75 °C or less for 30 minutes** (project lead, provisional; the foam softens there), its top under 60 °C, tested with a person's load | Pack, fire; the floor without holes: shell | **Not shown** |
| **Air gap** | Between pack and floor | Open air, 20 mm, **between house floor and barrier,** as in section 1, point 2. Never a closed hollow space | Fire, pack | Provisional, not tested |
| **Inside of the case** | Gas that lights before it leaves | Gas must have a short free way to the relief opening, past the cells. The case holds the pressure of ○ or opens at ○ | Gas, pack | Section 1: filled with mineral solid; **not shown** |
| **Gas duct** | Hot, burnable, poisonous gas and sparks. **Slow gas only, no blast** | Steel, own way to outdoors, outside the rooms, no other pipe in it. One for each half, or a flap that cannot let gas from one half into the other. Water, ice, insects, mud and a parked snow bank must not shut it, and somebody can see that. No fan in it or among the cells until a fire engineer decides | Gas | ○ size; way in section 1 |
| **Outlet** | The same, outdoors | Not under the floor. Not within 3 m of an air inlet (SAF-14), not within 1 m of a way out (SAF-01): **both are least figures, not safe distances** | Gas, fire, layout | ○ |
| **Main cable** | About 125 A at 48 V | Plus and minus together, in closed pipe along a rail, up to 5 m; to 10 m thicker (electrical). Enters the house where no fire of the pack reaches it | Electrical | ○ way |
| **Fuse** | Short circuit | As near to the cells as it can be, **but not among them:** see the next line. Breaks the full current at 60 V DC. One for each half; the short lead before it has double insulation | Electrical, pack | ○ current |
| **Room for everything that can spark** | A fuse, a cut-off or a relay that opens in gas can light it, and the first alarm opens the cut-off just then | Fuse, cut-off, relays and battery guard in a compartment of their own, gas-tight toward the cells, open to outdoors. **Nothing that can spark sits among the cells** | Pack, electrical | New |
| **Start again** | After the red switch or a flat battery | **One start button, inside** (project lead, 05:02 UTC). Older drawings have it outside. It never starts a half whose gas, heat or water signal is on | Electrical | Not drawn |
| **Cut-off** | Plus **and** minus of each half | In that compartment, held closed by the stop loop; a welded contact shows. Chargers stop first; the battery follows 0.5 s later. A pull handle a person or the fire service reaches **from the side of the house, without crawling under it** | Electrical, pack | Not chosen |
| **Voltage clamp** | One half switches itself off in full sun | A must (electrical). Between solar controller and cut-off, not in the pack | Electrical | None chosen, **N-52** |
| **Two halves** | | Electrically apart, a wall between them, and **a fire in one does not light the other.** Without that proof both count as one battery in every sum of gas | Pack, cells | ○ |
| **Earth** | Case, guard, shield and duct | Joined to the earth bar at 0.1 ohm or less (SAF-09), by a wire of their own, thick enough for the short-circuit current. Battery minus meets earth at one place only, inside the house | Electrical | Not sized |
| **Warmth and cooling** | Section 3 | | Pack, climate | ○ |
| **Service** | The pack comes out | Lowered on a table, house on its stands; nobody lies under it while it hangs on one fixing. Halves small enough: ○ kg | Pack, build plan | New |
| **Tests** | Protections nobody can see | Every sensor in the case has a test point reached from the side of the house; cut-off and locks are tried before each winter and summer; relief, heat fuses and membrane carry a date for replacement (SAF-41). **What cannot be tested is not counted as a protection** | Pack, electrical | New |

## 3. Frost and heat

- **Aim:** cells at about 8 to 10 °C in winter, by insulation all round and a warmer of our own. Bare cases cost much power: by electrical's review (passed on by the project lead at 04:42 UTC, no page seen here) Denver would miss about 950 instead of 650 kWh a year, Minneapolis 2,120 instead of 1,540.
- **The frost trap (N-50).** If a pack's own heater stops at 5 °C and charging is freed only at 6, a frozen pack never charges again. **The warmer's switch-off point lies above the lock's release point:** charging stops at 4 °C and comes back at 6 (electrical; SAF-02 asks 3 at least), so the warmer holds 8 to 10. The lock is never lowered to fit a heater.
- **A lock on the case can free a frozen core.** The modules are sealed, so our sensors sit on their cases, two of different kinds, and only a cold chamber test can set the wait after frost.
- **Warmer:** thermostat, a hand-reset cut-out at 43 °C and a heat fuse in line (SAF-02), a lamp for "tripped". It must not need the frozen half's own charge. **Both halves share one frost, so with both flat and frozen only a shore lead, the truck or milder weather helps.** No feed from one half to the other without electrical's word: it would be a way past the locks.
- **Heat:** no cell over 45 °C at 50 °C outdoors (SAF-02). Under the floor there is shade, but the road is hot, the insulation keeps the pack's own heat in, and the guard shuts out the wind. The old box needed a liquid loop. **A loop crosses the gas-tight floor nowhere; it goes round outside.** Coolant that leaks into a 48 V pack is a fire of its own: no joint inside the case.
- **Our frost and heat switches stop the chargers only, never the battery contactors** (project lead, 05:02 UTC): a false trip must not make the house dark. The disconnect at too much heat that SAF-02 asks for is the battery's own guard, at its maker's limit. The heat contacts that show a failing cell are another thing: they belong to the alarm of section 4 and do open that half.
- **Insulation that burns counts in the fire sums.** Mineral or ceramic first.

## 4. Signals

**Every lost signal counts as the dangerous case.** No safety function uses the data line, the server or the network.

| Signal | How | To | The house does | Lost | Owner |
| --- | --- | --- | --- | --- | --- |
| **First sign of a failing cell** | Gas sensor or pressure switch **inside each half's tray,** two of different kinds, and heat contacts on the module's case. Hydrogen is one kind, pressure or heat of the case top the other. They see a failing cell only after its first gas; the module's own warning comes by data. They run on the alarm battery, or on one fused, isolated converter for each half ahead of the cut-off, marked "live after switch-off": gas can come after the switch-off | Alarms by wire, controls | "Battery, get out." **By wire, everything off that blows or can spark: all fans, both climate units, dehumidifier, hob, all electric heaters, preheater, water heater, garden lamps, dosing machine, both halves' pack warmers, charging, then inverters and that half's cut-off.** What stays on: next table | Counts as alarm if the data or that half is lost too. Alone: loud, everybody up, nobody sleeps there until mended | Cells, pack; alarms: electrical |
| **Battery gas in the house** | Detectors at the fresh-air inlet and low in the rooms above the pack | The same | "Gas, get out", the same things off | **Counts as gas** | Climate |
| Relief opening or duct has opened | Contact or tear wire | The same | As the first sign | Counts as open: not ready to leave, message | Gas |
| Frost lock, hot lock | Plain thermostats, two loops each; hot at 40 to 42 °C | Electrical | No charging. **The contactors stay closed** | No charging | Pack, electrical |
| Water in the case | Two contacts at the lowest place of each tray, a broken wire counts as wet (pack thread plans them); test point at the side, no place yet | **By wire to both sirens and the exit lights,** then controls and a lamp. Not drawn: until then nobody sleeps aboard | **Both halves stop charging, everybody out.** A cut-off does not make wet cells dead | Counts as wet: message, nobody sleeps there | Pack |
| Blow from below | **Nothing yet;** asked for: tear wire or dent mark on the guard | Cab, departure check | Lamp, "stop and look". Until then a look before every trip | Not ready to leave | Road |
| **Charge for the cold night alarm** | A meter of our own for each half, with a relay for 80% ([ICD-13](ICD-13-cold-night-alarm.md)) | Alarm chains | Wakes people | Counts as low | Electrical |
| Cells' voltages, current, temperatures | Data, isolated from the frame | Controls | Load steps, message | Charge counts as low | Controls |
| Cut-off open or welded | Auxiliary contact | Electrical, controls | Lamp | Counts as welded | Electrical |

**What still lights the way out and sounds the alarm.** Nothing here may hang on either half of the house battery. Planned on paper, **no exit light is chosen and none of this was tried in the dark.**

| | Power | Comes on | If it fails |
| --- | --- | --- | --- |
| **Exit lights:** two at each bed window, door and the stairs, **ten** (SYS-006: 10 lux on the floor, 90 minutes) | **A battery for each lamp.** Not the alarm batteries. **No lamp found has that, is rated for gas, is light and charges from 12 or 24 V.** Nearest: Moflash SD40IS with a small battery of its own in a box outside the gas, not worked out ([page](../reports/gate-3/exit-lights-sirens.md)) | **All together, with any alarm that sends people out, before anything else is cut,** and by themselves when their feed goes. Never by a server | The second lamp at the same way. **10 lux is not shown: SYS-006 not met.** The parts list has 4 |
| **A light over each outside step** | Its own battery | With every alarm | New, asked by the anchors study; not in the parts list |
| **Room lamps,** 24 V | The two halves | **The gas alarm does not switch them off:** a lamp that burns on makes no spark, the switch would. They go out with the half that feeds them. Nobody touches a switch | Exit lights |
| **Siren 1** in the rooms, second sounder at the bed (candidate: MEDC DB5, 12 V; its loudness with our tone not shown) | Alarm battery | Battery gas, water in the case, a half off for no known cause, each by its own contact | Siren 2 |
| **Siren 2** at the bed (the same) | The bed alarm's own battery | The same three, **by a second contact, not through siren 1** | Siren 1 |
| **Smoke and carbon monoxide alarms,** linked | Each its own battery | By themselves; battery gas can hold much carbon monoxide, but **do not count on them for it** | The others |
| **Sensors in the trays** | Alarm battery, or the feed ahead of the cut-off | | A lost signal counts as an alarm |

- **Order, by wire:** sirens and exit lights first, fans and heaters at once, inverters and the half's cut-off last. A test passes only if the way out is never dark, not even for a second.
- **Everything that stays on stands in the gas too.** A light that switches on in gas must be rated for gas. Burning all night avoids the spark of the switch, not that of a broken wire. Barriers, relays, alarm batteries and the battery's cut-off, which sparks itself, sit in boxes where the gas does not come. **Those boxes have no place yet.** A fire engineer has to judge it.

**Whatever product comes brings its own battery guard.** If it tells its faults by data only, the sensors in the tray are the only alarm by wire (N-53).

## 5. When something fails

| Fault | House does | People do |
| --- | --- | --- |
| **A cell fails** | Section 4, first line. **The alarm may name where the battery burns, never a side as free:** wind from behind takes both sides (`gas-in-wind.md`) | Out, away from the battery, then crosswise to the wind, far away. Never back in before the fire service says so (SAF-45). **People at the table sit above it: they leave first** |
| **The gas lights at the outlet or inside** | Nothing more can be done | The same. That is why the case and the duct must be shown to hold or open the right way |
| **A half switches itself off, no known cause** | That half dark: it may be the first sign. **An alarm on both sirens is asked for but not wired (N-52). Today a sleeper may notice nothing.** The tie is never closed by itself | **Everybody up and out. Nobody sleeps there until the cause is known** |
| **Both off,** cause not known | Alarms, and exit lights on a battery in each lamp. Both fans are dead | **As a battery alarm: everybody out at once, no airing, no waiting** |
| **Hit from below, grounded, flooded, a burst tyre, a wheel fire** | **No sensor notices a blow yet: open.** Heat and water sensors of the tray, and sensors at hubs and tyres, warn in the cab | **Stop, get away, park outdoors 40 m from people and houses, nobody in it.** A crushed cell can burn hours or days later. Not charged until a trained person has opened and checked it. Guard looked at before every trip |
| **Duct blocked,** by day or in the night after the test | **Nothing notices, and the tray has no other relief. Open danger, section 1, point 3** | Blow test every evening, a look after every snowfall. **Neither covers the night** |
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

- **Pack:** all ○ of section 1; mounts; water or air; does the module tell a fault by wire; is it listed, as the RV rules ask (`reports/gate-3/battery-rules.md`); do its papers allow towing, a tray without wind, and a duct on its valves.
- **Gas:** inside of the case, duct, outlet, the gap under the floor.
- **Cells:** does a second cell follow; litres, seconds, poison; minutes of warning.
- **Road:** its page (`reports/gate-3/floor-pack-road.md`, gate3/floor-pack-road) is announced; how a blow is noticed; deepest water.
- **Trailer:** rails, bays, legs. **Plumbing, layout:** which tanks move. **Shell:** gas-tight floor. **Electrical:** cut-off, fuse, clamp, battery guard.

## Checks

The values of 05:02 and 05:03 UTC (product open, start button, exit lights, night block of the duct, guard and shield) came after the review below and were checked by a second helper, 10 findings, worked in. The worst: water in the case and a half dropping out reached no siren; the rule for dead fans sent people to a window beside a venting battery; the exit lights stood only at the doors a battery fire takes away. These corrections were not reviewed again.

The first version, for wall units, had one separate review with 9 findings; the lines taken over from it carry them. One separate review of this version by a Claude helper, 10 findings, worked in. The worst: the alarm left heaters and switches running that can light the gas; it named a clean side, which does not exist; the cut-off itself could spark among the cells; a duct was written as if it helped against a blast. The corrections were not reviewed again.
