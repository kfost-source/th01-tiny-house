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

From the pack thread, 04:47 UTC, first version: `sim/floor-pack/pack.yaml`, branch gate2/floor-pack, 471623c. **Hand sums, not reviewed.** x from the inside of the front wall, z above the road, millimetres.

| | Value | Tag | Owner |
| --- | --- | --- | --- |
| Working module, **not chosen** | RoyPow MBmax14.3H, 16 cells of 280 Ah, 800 x 465 x 247, 112 kg, 14.3 kWh, IP67. One for each half | As sent by the pack thread, not opened here. Its file quotes a DNV approval: no spread from cell to cell | Pack |
| Two sealed trays | 848 x 509 each, 40 apart; together x 1,690 to 2,538, y 544 to 1,602, ahead of the wheels | CALCULATED | Pack |
| Heights, from the top | Underside of the house floor 697; fire floor 672 to 697; **open air 652 to 672;** top of the lid 652; module 389 to 636; tray underside 378.5; 25 of air; guard 308.5 to 353.5 | CALCULATED | Pack |
| Lowest point | 308.5; 300 is the limit, so 8.5 left | CALCULATED | Trailer |
| Weight | 347 kg with everything but the gas filter; the guard counted as a 4 mm plate only. The weight list holds 412 for the old box | ASSUMED apart from the modules | Pack, weight |
| Gas | The module's own valves join one duct for each half, out at the rear end x 2,538, to the rear wall and above the roof. Nothing shared | Concept | Gas |
| Relief, burst | 2 to 3 and 10 kPa, **not checked against the lid** | From the gas thread | Gas, pack |
| Fire floor | A board of its own under the house floor, no hatch, no hole | Concept | Shell; weight: pack |
| Mounts | Two cross beams between both rails, four mounts for each half. Loads 20 g along, 8 g sideways, 4.5 g up and down (road thread) | Not calculated | Pack, trailer |
| Cables | Leave at the front end, x 1,690. Fuse and contactors in the tray, **room not shown** | Concept | Pack, electrical |
| Service | Each half comes down through the guard, about 160 kg, on a lift table | Concept | Pack |
| Cooling | By itself, says the maker | Not judged | Battery cooling |

**Open in it:** axle spacing, the crossed parts at z 565, one module alone at 48 V.

**Where these sizes do not fit this sheet yet:**

1. **The fire floor is 25 mm thick, with 10 mm of board inside the lid; build-up E is 41,** and only E has a sum over 30 minutes. This stack needs a heat sum of its own.
2. **The 20 mm of open air above the lid** let flame and gas run along the floor. Only with a second tight steel sheet, ember mesh and swelling strips, or filled.
3. **Fuse and contactors in the tray** can light gas there. The pack's file has a tight bay of 60 mm for them; that it is gas-tight toward the module, and big enough, is not shown.
4. **40 mm with a board between the halves:** nobody has shown that one burning half leaves the other whole. Until then every gas sum takes both.
5. **Above the pack people stand,** and the front door is about 1.25 m away (`blast-vent.md`, place C, almost the same spot). The outlet above the roof at the rear helps only as long as lid, valves and duct hold.

## 2. Line by line

| Line | What crosses | Rule | Owner | State |
| --- | --- | --- | --- | --- |
| **Load path** | Weight, 3 g up and down, 0.8 g forward, 0.5 g sideways, 1.5, one fixing open (SAF-08). The fire thread wishes 20 g along the road | Hung on both rails by the pack's own frame. **Never on the floor panel, and the pack is no part of the trailer's frame:** taken out, the frame is as stiff as before | Pack, trailer | Not calculated |
| **Frame twist** | The rails twist on the road | Mounts let the frame twist without bending the case or opening its seal | Pack, trailer | Not calculated |
| **Heat to the frame** | A burning pack between aluminium rails | Aluminium loses strength from about 150 °C (ASSUMED). Shield toward each rail, or a proof that the house stands until everybody is out | Pack, trailer | Not studied |
| **Rear crash** | A car's front hits at just this height | 300 mm free behind it, guard on both rails | Road, trailer | A placeholder of 40 kg |
| **Side crash** | The wheels do not cover the whole length | ○ | Road | New |
| **Stones, kerb, grounding** | From below | Guard with a gap, so that a dent in the guard does not reach a cell; ○ depth of dent allowed | Road | New |
| **Jack, legs, straps** | Somebody lifts at the wrong place; ground straps run below | Marked lifting places away from the pack; no strap touches it at any angle | Road, trailer, anchors | New |
| **Tyre burst, hot brake** | From the wheels | Steel plate toward them | Road | Not drawn |
| **Water, salt, washing** | From outside | Case tight; drain holes in the guard, not in the case. **A tight case breathes with the weather and collects its own water:** a breather with a membrane that ends in the gas duct, never under the floor, and a water sensor at the lowest point. Breather and duct mouth lie higher than the deepest water the road thread allows: ○ | Pack, gas, road | New |
| **Tanks and drains beside it** | A cracked tank, a wet joint | No tank, joint or drain above it. A tray and a slope that lead water away, frost included (SAF-35). Tank warmers never touch the case | Plumbing, pack | New. **Tanks and pack want the same bays** |
| **Floor above** | Fire and gas toward the rooms | **Gas-tight floor over the whole pack and 0.6 m past it: no hole, hatch, cable, pipe, screw or duct through it.** 30 minutes under 60 °C, tested with a person's load on top | Shell, fire | Not drawn. Glued seams and wheel covers beside it count too |
| **Air gap** | Between pack and floor | Filled, so that no gas can gather. Open to outdoors only with a second tight steel sheet, ember mesh and swelling strips (`fire-barrier.md`). Never a closed hollow space | Gas, pack | **To be chosen** |
| **Inside of the case** | Gas that lights before it leaves | Gas must have a short free way to the relief opening, past the cells. The case holds the pressure of ○ or opens at ○ | Gas, pack | **The question that decides the design** |
| **Gas duct** | Hot, burnable, poisonous gas and sparks. **Slow gas only, no blast** | Steel, own way to outdoors, outside the rooms, no other pipe in it. One for each half, or a flap that cannot let gas from one half into the other. Water, ice, insects, mud and a parked snow bank must not shut it, and somebody can see that. No fan in it or among the cells until a fire engineer decides | Gas | ○ size; way in section 1 |
| **Outlet** | The same, outdoors | Not under the floor. Not within 3 m of an air inlet (SAF-14), not within 1 m of a way out (SAF-01): **both are least figures, not safe distances** | Gas, fire, layout | ○ |
| **Main cable** | About 125 A at 48 V | Plus and minus together, in closed pipe along a rail, up to 5 m; to 10 m thicker (electrical). Enters the house where no fire of the pack reaches it | Electrical | ○ way |
| **Fuse** | Short circuit | As near to the cells as it can be, **but not among them:** see the next line. Breaks the full current at 60 V DC. One for each half; the short lead before it has double insulation | Electrical, pack | ○ current |
| **Room for everything that can spark** | A fuse, a cut-off or a relay that opens in gas can light it, and the first alarm opens the cut-off just then | Fuse, cut-off, relays and battery guard in a compartment of their own, gas-tight toward the cells, open to outdoors. **Nothing that can spark sits among the cells** | Pack, electrical | New |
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
- **Too hot also opens the disconnect** (SAF-02), not only the charging: a second, higher heat contact opens that half's cut-off without software.
- **Insulation that burns counts in the fire sums.** Mineral or ceramic first.

## 4. Signals

**Every lost signal counts as the dangerous case.** No safety function uses the data line, the server or the network.

| Signal | How | To | The house does | Lost | Owner |
| --- | --- | --- | --- | --- | --- |
| **First sign of a failing cell** | Gas sensor or pressure switch **inside each half's tray,** two of different kinds, and heat contacts on the module's case. They see a failing cell only once the module lets something out; the module's own warning comes by data. They run on the alarm battery, or on one fused, isolated converter for each half ahead of the cut-off, marked "live after switch-off": gas can come after the switch-off | Alarms by wire, controls | "Battery, get out." **By wire, everything off that blows or can spark: all fans, both climate units, dehumidifier, hob, all electric heaters, both halves' pack warmers, charging, then inverters and that half's cut-off.** Alarms and exit lights stay on | Counts as alarm if the data or that half is lost too. Alone: loud, everybody up, nobody sleeps there until mended | Cells, pack; alarms: electrical |
| **Battery gas in the house** | Detectors at the fresh-air inlet and low in the rooms above the pack | The same | "Gas, get out", the same things off | **Counts as gas** | Climate |
| Relief opening or duct has opened | Contact or tear wire | The same | As the first sign | Counts as open: not ready to leave, message | Gas |
| Frost lock, hot lock | Plain thermostats, two loops each; hot at 40 to 42 °C | Electrical | No charging | No charging | Pack, electrical |
| Water in the case | Two points at the lowest place | Controls, lamp | **Both halves stop charging, everybody out.** A cut-off does not make wet cells dead | Counts as wet: message, nobody sleeps there | Pack |
| Blow from below | Tear wire or dent mark on the guard | Cab, departure check | Lamp, "stop and look" | Not ready to leave | Road |
| **Charge for the cold night alarm** | A meter of our own for each half, with a relay for 80% ([ICD-13](ICD-13-cold-night-alarm.md)) | Alarm chains | Wakes people | Counts as low | Electrical |
| Cells' voltages, current, temperatures | Data, isolated from the frame | Controls | Load steps, message | Charge counts as low | Controls |
| Cut-off open or welded | Auxiliary contact | Electrical, controls | Lamp | Counts as welded | Electrical |

**The module brings its own battery guard.** Whether it tells a fault by a plain contact is not known (N-53).

## 5. When something fails

| Fault | House does | People do |
| --- | --- | --- |
| **A cell fails** | Section 4, first line. **The alarm may name where the battery burns, never a side as free:** wind from behind takes both sides (`gas-in-wind.md`) | Out, away from the battery, then crosswise to the wind, far away. Never back in before the fire service says so (SAF-45). **People at the table sit above it: they leave first** |
| **The gas lights at the outlet or inside** | Nothing more can be done | The same. That is why the case and the duct must be shown to hold or open the right way |
| **A half switches itself off, no known cause** | That half dark, alarm at the bed too: it may be the first sign. The tie is never closed by itself | **Everybody up and out. Nobody sleeps there until the cause is known** |
| **Both off,** cause not known | Alarms, exit lights on the alarm battery. Both fans are dead | **As a battery alarm: everybody out at once, no airing, no waiting** |
| **Hit from below, grounded, flooded, a burst tyre** | Lamp, if the tear wire notices | **Stop, look from the side, park outdoors away from houses, nobody sleeps in it.** A crushed cell can burn hours or days later. Not charged until it was opened and checked |
| Duct blocked by snow, mud, a nest | Nothing notices unless the gas thread finds a way | A look before every departure and after every snowfall |
| Tank or pipe leaks beside it | Leak sensor: water off | If the case is wet inside: everybody out, house parked away from others, nobody goes back until a technician has opened it |

## 6. What proves it

None run. The maker's papers cover the module alone. **Tray, duct, fire floor and guard are ours, and so is every proof of them.**

| Check | Passes if |
| --- | --- |
| One cell heated until it fails, in a real module, then a whole half | No second cell follows, or the gas and heat of all that follow are inside what case, duct and floor were made for. Litres, seconds and hydrogen fluoride measured |
| Case and duct with real gas, lit on purpose | Nothing opens but the relief; nothing toward the floor |
| Fire test of pack, floor and rail together, 30 minutes | SAF-01, and the rail still carries |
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
- **Road:** guard, side crash, jack, water.
- **Trailer:** rails, bays, legs. **Plumbing, layout:** which tanks move. **Shell:** gas-tight floor. **Electrical:** cut-off, fuse, clamp, battery guard.

## Checks

The first version, for wall units, had one separate review with 9 findings; the lines taken over from it carry them. One separate review of this version by a Claude helper, 10 findings, worked in. The worst: the alarm left heaters and switches running that can light the gas; it named a clean side, which does not exist; the cut-off itself could spark among the cells; a duct was written as if it helped against a blast. The corrections were not reviewed again.
