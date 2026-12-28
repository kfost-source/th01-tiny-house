# The garden's last open points for the house drawing

**Newer, and it counts first: [garden after house draft 12](garden-draft12.md)** (feed tank, floor tray, spout, catch tray, weight).

2026-12-25, floor plan 5, main 87362d45. Design stage: CALCULATED by hand and tried in the CAD route's own 3D model, a trial with water still to come. `python garden/open_points.py` gives every number, `python garden/open_points_fit.py` repeats the try in the model (needs build123d). **Since house draft 9 the CAD route draws these places itself, so the try now takes the pipes as drawn: PASS, 0 overlaps, 2026-12-28.** The CAD files, the plan and `params/th01.yaml` are as they were; the changes are listed here for their owners.

**Result:**

1. **Return pipe GRW-DOS-3532 has a new way, 7 mm above the machine's road holder.** The machine and its place stay. In the model today's way shows both overlaps, the new one none.
2. **The two root trays become one tray, tilted 4% to its front corner,** where two outlets drop straight into the root tank. No pipe and no joint above the drinking tank. With the house 3% out of level it still empties; today 13.3 L would stay in it.
3. **The leaf tank is filled only while its pump rests,** by a change-over contact in the wire. A small box inside the tank cuts the loss at a torn seal from 24 L to about 3. **No loop runs before the floor's leak sensor stops its pump by wire, built and tested.**
4. **The upper lamps leave the eye rinse:** 150 mm away in place of 15, at most y 500. **All lamps in the garden run on 28 V now; 120 V is out of it,** because the lower lamps hang below that water bag.
5. **The rack weighs about 98 kg** on the shorter garden ([page](garden-rack.md)). **The garden's top weighs 13.7 kg on paper,** 7.3 of it on the upper beam. The front's frame still holds; **one floor point it shares with a tank ring is over our limit, 5.6 of 5.3 kN, and shell has to solve it.**

**One new conflict, for plumbing and CAD: the drinking water pipes to the kitchen have no room behind the garden's tanks and lines as planned** (section 6).

Measure: x from the front wall, y from the sun wall, z from the lower floor, all in mm.

## 1. The return pipe's new way

The wall shoe reaches up to z 394, the holder's bar to 391, at x 3,249 to 3,265. The pipe has to pass above them and then slip under everything else that runs to the garden. The rack's back rail closes the strip at z 518.

| Four ways | For | Against |
| --- | --- | --- |
| Under the shoe | Lines above stay | Only 11.6% fall left to the wheel cover, 15 are asked |
| Around the shoe toward the room | – | The holder's bar runs from y 6 to 705: closed |
| The near end's pipe down on the garden's side of side wall 1 | One pipe fewer behind the machine | Runs through the feeds' stubs and the garden's rear end |
| **Above the shoe, all lines about 10 to 14 mm higher, the last 89 mm before the wall steeper** | One hole in the wall, order of the lines as before | Gaps of 3 to 4 mm: the lines need a comb that holds them |

**Middle of each line** (tubes, y and all other corners as drawn):

| Line | z at x 3,161, was | **z at x 3,161** | z at x 3,250 | Fall toward the tanks |
| --- | --- | --- | --- | --- |
| Return, far end, 3532 | 367 | **377.5** | **422.0** | 15%, **50% between x 3,250 and 3,161** |
| Return, near end, 3531 | 408 | **420.5** | **465.0** | the same |
| Supply of the high shelf, 3524 | 442 | **455.5** | 497.0 at its rise, x 3,244 | the same |
| Feed, roots, 3521 | 463 | **476.5** | – | 15% |
| Feed, leaves, 3522 | 484.5 | **493** | – | 15% |
| Feed, sun wall, 3523 | 506 | **509.5** | – | 15% |

- **3532:** falls at y 25 from its drop at x 4,132, z 554.3, with 15% to x 3,250, then 50% to x 3,161, then 15% to the tank: x 2,150 at 225.8, x 2,050 at 208.8 (y 50), x 1,950 at 193.8 (y 50).
- **3531:** comes down at x 3,276 to z 478, then along the same shape 43 mm higher.
- **Gaps:** shoe 6.8, back rail 6.4, wheel cover 29.6, line to line 2.6 to 3.7. **A plastic comb at x 3,140 and one at x 3,220** keep the lines apart; still to be drawn.
- **Side wall 1's notch:** z **355 to 497** in place of 345 to 450 (457 drawn), 47 wide as before, so still in the lower piece (cut at z 515). The seal block gets slanting holes for these three lines.

## 2. Root trays

| | Water left with the house 3% out of level, worst way | Joints above the drinking tank | Cost |
| --- | --- | --- | --- |
| Today: two level trays, one outlet | 13.3 L, and the rear tray has no outlet | the one between the trays | – |
| Level, outlets at both front corners | 4.6 L | the one between the trays | A pipe past the feed valves |
| Trays 70 mm higher, sloping gutter below | about 0 | four outlets and the gutter | Rack, leaves, gutter for the vines and front all move |
| Drinking tank 70 mm lower | about 0 | the same | About 40 L of drinking water |
| A small pump in each corner | film | none | Eight strainers that clog, eight pumps in the wet |
| **One tray, tilted 4% along and across** | **0; 6.7 L at 5% out of level** | **none** | Its far corner stands 70 mm higher; the tray is 975 x 780 |

**Chosen: one tilted tray.** All falling pipes stay above the root tank.

| Part | Place |
| --- | --- |
| Tray, one folded pan with one liner | x 2,123 to 3,098, y 0 to 780, rim 60; 5 to 7 mm free on both sides |
| Underside at its four corners | (2,123, 780) **546.1,** (2,123, 0) **577.3,** (3,098, 780) **585.1,** (3,098, 0) **616.3** |
| Flat bar 80 x 3 under its front edge | y 700 to 780, on the front rail, with a hole for outlet 1; the ribs' ends are notched 3 mm for it |
| Eight packers, four on each rail | front rail 3 to 42 mm high, back rail 34 to 73 mm; screwed to rail and pan |
| Three ribs of 25.4 under it | they now run across, y 27 to 756, x middles 2,367, 2,610 and 2,854 |
| **Outlet 1,** 3534 | from (2,140, 720) in the pan's floor to (2,124, 720, 455) |
| **Outlet 2,** new 3539 | from (2,140, 600), lip 12 mm above the floor, to (2,124, 600, 455). Works when the first is blocked |
| Spout in the rim, notch 8 deep and 80 wide | x 2,125 to 2,205, y 780, with a lip that reaches past the front rail to y 803: if both outlets are blocked the tray spills here in front of the tanks. 8 L a minute fit through, the pump gives 3 |
| **Supply,** 3527 | (2,095, 330, 81), (2,095, 330, 500), (1,648, 330, 500), (1,648, 330, **684**), (2,160, 330, 684), (2,160, 110, 684), (3,060, 110, 684), (3,060, 600, 684); drip holes from x 2,160 on |
| Four mesh baskets for the clay, 480 x 380 | they lift out, so that outlets and liner can be cleaned |

- **Room:** 23 mm between the raised corner's rim (z 677) and the vines' gutter; ribs 16 mm above the drinking tank.
- **Both outlets blocked:** about 6 L stand in the tray, then it spills to the floor tray, where the leak sensor stops the pump.
- **Still to be tried:** how evenly water spreads through tilted clay, and whether roots grow into the outlets.

## 3. Leaf tank

**Overfilling.** 4 L come back after a pulse, 8 after a long run. Overflow edge at z 377: 42.5 L, or 41.3 with the inner box below.

| Three ways | Full mark | A batch of 20 L starts at | Lasts then, lamps on | |
| --- | --- | --- | --- | --- |
| Stop low enough for a running pump | 33 L | 13 L | 19 h | Simple, half the reserve |
| Tank and lid 40 mm higher | 38 L | 18 L | 31 h | Feeds, valves and tray outlets move too |
| **Fill only while the pump rests** | **38.9 L** | **18.9 L** | **34 h** | One contact and a timer for each loop |

**Chosen: one change-over contact for each loop gives current either to its pump or to its feed valve, so both together are impossible by wire.** After the pump stops, the valve waits 5 minutes (ASSUMED) until pipes and trays have run back. 20 L take 4 minutes. A rest of 10 minutes is harmless for roots.

**Wiring rule, for controls and electrical:**

1. **The floor's leak sensor sits in the common wire before all three contacts.** Water on the floor takes current from pumps and valves together. So does a dead sensor or a broken wire.
2. **The contact's resting side feeds the pump.** A relay without current can only run the pump, and only while the leak chain is whole. The valve side has the timer in series.
3. **The second float cuts the valve and also the feed permit of the dosing machine,** so its pump P-501 stops too. That covers a valve that is stuck open.
4. A person resets it, after a look at the floor.

**Why it comes first:** the three tanks hold 109 L, the floor tray 45. At 12 L a minute that is under 4 minutes.

| Read with the pump at rest | Sun wall | Leaves | Root tray |
| --- | --- | --- | --- |
| Level unit stops filling | 40 L, z 355 | 38.9 L, z 355 | 30.5 L, z 408 |
| **Second float, shuts the feed valve by wire** | 41 L, z 364 | 39.9 L, z 364 | 31.5 L, z 420 |
| Overflow edge | 42.5 L, z 377 | 41.3 L, z 377 | 33 L, z 439 |

If the timer fails and the pump had just run long, 5.6 L go over the edge into the floor tray (45 L). The floats stand in the middle of a tank's length, where leaning changes them least.

**A torn seal.** Both returns of the high shelf enter below the water.

| Three ways | Lost by itself | |
| --- | --- | --- |
| As drawn | 24 L | |
| Returns welded in one piece from the tank to side wall 1 | seal gone | Tank can come out only with 1.2 m of pipe on it |
| Returns that enter above the water | 0 | Needs z 395 at the tank; with 15% fall 574 at the wall: closed by the rack |
| **A box inside the tank round both ends, open at its top above the overflow edge** | **about 3 L** | Pipes stay full up to side wall 1, as they mostly are today |

**Chosen: the inner box,** new part TH01-WAT-FRS-3507: polyethylene 3 mm, welded to the tank's rear and sun walls and closed below, **x 1,893 to 1,961, y 13 to 95, z 165 to 385,** a pull-out plug in its floor for cleaning. The shelf's supply riser moves aside for it: (1,935, **118**, 73), (1,935, **118**, 408), (1,992, 22, 408) and on. **An air hole of 3 mm in that riser at z 400, inside the tank,** stops the 14 L that a break outside would siphon out. It sprays about 1.4 L a minute back into the tank while the pump runs, a tenth of the flow (reader's estimate). **Two chores come with the box:** pull its plug when the tank is emptied for frost or a scrub, because about 3 L stand in box and pipes; and check that the plug is back before filling, or the loss is 20 L again.

The 3 L are what runs out by itself. **While the pump runs, a torn seal loses the pump's flow too, up to 12 L a minute. So the wiring rule above is a condition for the first run.** Today the sensor stops only the feed ([garden-care.md](../../garden/garden-care.md)).

## 4. Lamps and the eye rinse

The rinse is a bag of 22.5 L at x 2,790 to 3,110, y 250 to 550, z 1,700 to 2,100. The upper 120 V bars hung at y 565 to 745 and x to 2,965, right beside it.

| Five ways | Light | Against |
| --- | --- | --- |
| 120 V bars back to y 500 | same | They run into the bag |
| 120 V bars pushed to the front end | same | 1.2 m reach to x 2,826: into the bag |
| Upper bars below the bag | same | A drip falls on 120 V |
| Strips above, 120 V bars stay below | same | The lower bars reach 175 mm under the bag. A catch tray holds 3.7 L, the bag 22.5 |
| **Light strips at 28 V on both levels** | 1,322 for 1,314 µmol/s | About 7% more power for these lamps, up to 0.3 kWh a day; damp test still to come, as for the shelves |

**Chosen: 28 V everywhere in the garden.** The reader named the fourth way, my first choice, as the biggest mistake on this page. A soaked strip at 28 V from a separated supply blows its fuse; a soaked 120 V bar can kill.

| Lamps over trays and vines | Upper level | Lower level |
| --- | --- | --- |
| Five open rails 20 x 20, 1 m, two 480 mm strips on each, 20 of their 23 W | x **1,640 to 2,640** | x **1,965 to 2,965** |
| Low sides of the rails | y 180, 255, 330, 405, 480 | the same |
| Underside | z 1,820 | z 1,320 |
| Two arms from the front lamp rail, tube 25.4, y 150 to 774 | x 1,700 and 2,580 | x 2,020 and 2,720 |
| A 10 mm rod from each arm's rear end up to the vines' top rail | (y 150, z 1,865) to (y 52, z 2,400) | (y 150, z 1,365) to (y 52, z 2,400) |

- **Four 28 V supplies, seven strips on each,** about 160 of 240 W, separated from everything else, cut-off at 30 V, a fuse of 1.5 A for each strip ([garden-lamps.md](garden-lamps.md)). Supplies, their dry box and all plugs stand outside the garden's glass, above z 700. The small driver of each strip sits in its rail and is part of the damp test.
- **All lamp cables leave at the front end,** away from the bag.
- **A catch tray under the bag for drips,** x 2,775 to 3,100, y 235 to 565, z 1,655 to 1,690. Its hose, 16 mm inside, leaves at the rear end, falls at **(3,142, 560)** between trays and side wall 1 and ends at z 60 over the floor tray, where the leak sensor feels it. Rinse water stays out of the plants' loops.
- **How bag and catch tray are held is open:** 27 kg full, before the window. Hanging them on the vines' top rail is forbidden, it holds 1.7 times the road load and 1.5 is asked. For interior and layout.
- **Water that has rinsed off acid needs its own catch of 25 L (SAF-46),** in front of the glass, where hose and head are. It is still without a place. **Until it stands there, acid aboard is forbidden.**

## 5. The garden's top, weighed on paper

From `interior/front/upper.json` (its own parts list for plan 5, CALCULATED with ASSUMED small parts); the rail from `front.yaml`.

| | kg | On the upper beam |
| --- | --- | --- |
| Two film panels, 769 x 399 | 2.45 | 2.45 |
| Two channels | 0.77 | 0.77 |
| Clear strip in the skylight's shaft | 0.54 | 0.54 |
| Rail under the ceiling, 38 mm tube | 1.85 | 1.85 |
| Two sheets at the rear end | 3.43 | on side wall 1 and the rear post |
| Sheet over the entrance cupboard | 1.36 | on the front post |
| Locks, catches, cords, seals | 2.17 | 0.98 |
| 10% for what is still unlisted | 1.26 | 0.66 |
| **Together** | **13.7 to 13.8** | **7.3** |

**The front's frame holds:** 1.71 times to yield with 7.3 kg on the beam and one floor bolt gone, 1.55 if all of it stood there; that bolt then pulls 2.7 or 3.0 kN, 5.3 allowed on its floor plate. **Together with the tank ring beside it that spot carries 5.6 of 5.3 kN: over our limit, and shell has to solve it.** **1.5 is asked, so nothing may be hung on this beam in addition.** Rails A and B, 1.6 kg, are counted apart. The CAD drawing shows three panels of film; the parts list has two.

## 6. New conflict: drinking water pipes behind the garden

`water/plumbing/plumbing.yaml` leads the cold and the hot kitchen pipe along the sun wall, behind garden tanks and drinking tank and on behind the dosing machine, y under 45, about z 210 to 280 between x 2,100 and 3,220. The garden's plumbing takes that same strip: the long tanks start at y 8, and the far return comes down through z 377 to 226. **They cross at about x 2,100 to 2,700, today's drawing and the new one alike.** The kitchen pipes are still to be drawn, so the clash check could only stay silent.

**My proposal:** the kitchen pipes leave this strip and run along the far wall. Under the ceiling they would hang over the lamps. Plumbing decides, because frost drains and falls belong to them. The garden's lines have no second way: side wall 1, rack, wheel cover and holder close them in.

## 7. For the drawing: what changes, part by part

| Part | Change |
| --- | --- |
| GRW-DOS-3521 to 3524, 3531, 3532 | Heights of section 1; 3524's riser of section 3 |
| GRW-DOS-3527, 3534, new 3539 | Section 2 |
| WAT-FRS-3507, new | Inner box, section 3 |
| Root pans, liners, ribs (GRW-SHV-3001 to 3003) | One tilted tray, packers, flat bar, section 2; hold-down bars, clay and plants tilt with it |
| Lamp bars LED-3421 to 3425, all six | Out; ten rails with strips, arms, rods, section 4 |
| Three change-over contacts with timers, second floats, leak cut in the common wire | For controls and electrical, section 3; the floats stand in the middle of each tank |
| Wiring plan, sheet E6 (`electronics/power/wiring.yaml`) | Line 604, six 120 V bars, goes out. Line 603 gets two supplies and 14 strips for each half, about 320 W |
| Eye rinse | Catch tray and hose, section 4; its support and the 25 L catch are open |
| Side wall 1's notch | z 355 to 497 |
| Garden front, upper panels | Two of 769 x 399 |
| Rack's rear end frame | Wall bolts at x 3,145, z 700 and 2,370; one plate with rail B |

## 8. Number changes for the shared list (entered on 2026-12-25, revision 18)

| | From | To |
| --- | --- | --- |
| Garden rack, dry | about 114 kg | 98 kg (85 to 110) |
| Garden's top | 14 in the front's list, 6.4 on the beam | 13.7 kg, 7.3 on the beam. **In the weight list the line stays 48.4 for front and top:** the rail of 1.85 is counted there with the front (`interior/front/front.yaml`), so adding 13.7 would count it twice |
| Garden tanks, full mark, pump at rest | 41 / 38.5 / 31.5 L | 40 / 38.9 / 30.5 L (sun wall / leaves / roots) |
| Lamps over trays and vines | six bars, 420 W | twenty strips at 28 V, 400 W |
| Catch tray under the eye rinse | – | about 1 kg |
| Food and growing area | – | as entered in revision 17; the root tray loses 0.006 m² |

## What was run

```
AS DRAWN TODAY   pipes and the machine's road holder: 2 overlaps (3532 with bar 2101: 1489 mm3, with shoe 2121: 1174 mm3)
NEW PLACES       holder 0, machine 0, rack 0, tilted tray 0, tray and rack 0, garden front 0, lamps and front 0,
                 lamps, arms and rods 0, rinse and its hose 0, inner box 0, drinking tank 0, pipes among themselves 0
RESULT: PASS 0
```

With the machine raised 8 mm for the road the lines stay clear of it (reader); the three crop stubs then move 8 mm in their seals, still to be tried. Left out of the try: hold-down bars, clay, plants, straps, side wall 1's own two pieces, and everything outside the garden. The CAD thread's clash check of the whole house has the last word.

**Tests on this branch:** the CAD group 214 passed, 1 failed (`test_release_never_clears_the_read_only_mark_itself`, a file lock test that this cloud machine's root account defeats); 52 files that touch the garden or its pages 702 passed, 25 skipped. The control program's tests and some others are left to the check on GitHub.

**Checked by one separate reader,** water near electrics first: twelve findings, all worked in. The largest: 120 V lamps still under the rinse bag, rinse water led into the plants' loop, a wiring rule that was too loose, and the inner box missing from the level sums. The reader confirmed the pipe route, the inner box's way of working, the tray's litres and section 6. The corrections still wait for a second reading.
