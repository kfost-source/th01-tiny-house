# The garden's flap, what carries the air exchanger, and climate's answers to the plumbing

**2026-12-26. Choice, PROVISIONAL: two small leaves that hang from their upper edge and close on a rubber seat take the place of the two turning blades.** The drawn blades leave 44 cm² open when shut (CALCULATED from the drawing, `sim/moisture/garden_flap.py`). The new flap may leak at most what 1.1 cm² would let through. That is a target; a bench test decides.

- **The flap is only one of the upper openings.** As drawn, at least 1,420 cm² more stay open round the garden's upper panels and end sheets. **They count far more than the flap,** so they are closed in the same step (list below).
- **What the flap does:** it ends the chimney and nothing more. With every upper opening closed, warm garden air stops rising out at the top while room air, with gas or smoke in it, comes in below. **The slot of 866 cm² at the bottom stays open by design and swaps some air both ways by itself.** So the garden is slowed down as a way for smoke and gas; it is no gas-tight room.
- **SAF-25 stays unmet,** and every climate unit's valve stays shut until the smoke and gas tests, as before.
- **Weight: about 1.7 kg more.** The likely sum goes from 5,668 to 5,670 kg, **and with the shared numbers' rounding to 5,671, 1 over the limit.** **Checked since: 8.6 kg of given-up drip troughs were still counted and are out, sum 5,662 (revision 23).**

Heat and damp SIMULATED (`sim/moisture/air_dryer.py`), everything else CALCULATED by hand from mostly ASSUMED inputs. Design stage, nothing measured. **A fresh separate reader found thirteen points, four of them in the flap itself (thin axles, two collisions, a leaf left ajar by a broken link).** All are worked in; these last corrections are read by their author only. Coordinates in mm: x from the front, y from the sun side, z from the floor. This page wins over [drying-duct.md](drying-duct.md) on the fan box, the upper panels and the exchanger's fixing.

## What the gap does

Garden warmer than the rooms, all fans off, air rising through an upper opening and the slot (CALCULATED):

| Upper opening | cm² | 3 K warmer | 10 K warmer |
| --- | --- | --- | --- |
| **New flap, at its target** | 1.1 | under 0.1 L/s | 0.1 L/s |
| Drawn flap, shut | 44 | 1.5 | 2.7 |
| New flap stuck open | 461 | 13.9 | 25.4 |
| **The other upper gaps as drawn** | at least 1,420 | **25.3** | **46.2** |
| None: the slot alone, air in and out through it at once | 0 | up to 1.4 | up to 2.5 |

**So even a perfect flap leaves up to 2.5 L/s of exchange at the slot,** and heavy refrigerant on the floor adds its own push.

## Four flaps compared

| | A. Turning blades with stops all round | **B. Two leaves hung from their upper edge** | C. One large lid hung from its upper edge | D. Three bought round dampers, one for each fan |
| --- | --- | --- | --- | --- |
| Seal | changes sides at the axle; the four axle ends stay open or need glands | **one flat ring for each leaf, all four sides, no axle through it** | one flat ring | the maker's own, with a leakage class on its sheet |
| Room pressure | presses one half shut and the other open | **presses the whole leaf shut;** warm garden air pushes it open with under 1 Pa, which the spring holds 100 times over | presses it shut | no effect |
| One link breaks | blade stays where it is | **leaf is laid on its seat by a small spring of its own, 0.1 Nm; it touches without the full pressure, and its switch reports it** | the same | each has its own drive |
| Depth | 120, as drawn | **135** | about 230, into the room kept for way C | about 250 with fan and drive |
| Weight against the booked 3.4 kg (ASSUMED) | the same | **the same** | the same | 3 to 5 kg more |
| Left open when shut (ASSUMED) | 5 to 10 cm² | **about 1** | about 1 | under 1 |

**B wins:** flat enough, light enough, and its seal is one uncut ring. **D is the way back** if B misses its limit on the bench; it needs weight that is missing today.

**Leakage limit, a design choice:** AMCA class 1, [4 cubic feet a minute for each square foot at 1 inch of water](https://docs.johnsoncontrols.com/bas/r/Johnson-Controls/en-US/VD-1630-Galvanized-Steel-Volume-Control-Damper-Catalog-Page/Leakage-Data/Leakage-Class-Definitions) (SOURCED). For this size: 1.4 L/s at 250 Pa.

## What CAD draws: fan box, version 2

| Part | x | y | z |
| --- | --- | --- | --- |
| Fan box, aluminium 1 mm, outside; every seam sealed | 1,605 to **2,125** | 835 to **970** | 2,190 to 2,350 |
| Three fans of 140, as before | middles 1,680 / 1,825 / 1,970 | 835 to 860 | middle 2,270 |
| **Seat plate,** 1 mm, sealed to the box on all four sides | 1,606 to 2,042 | 879 to 880 | 2,191 to 2,349 |
| Two windows in it | 1,618 to 2,030 | 879 to 880 | 2,203 to 2,259 and 2,281 to 2,337 |
| **Seal:** soft silicone lip, one uncut ring round each window, 7 high, pressed to 5 | 9 wide round the window | 880 to 885 | round each window |
| **Two leaves, shut,** aluminium 1 mm, folded edge of 10 at the bottom towards the rooms | 1,609 to 2,039 | 885 to 886 | 2,194 to 2,268 and 2,272 to 2,346 |
| Their axles, **6 mm** steel, on the room side of the leaves | 1,607 to **2,050** (corrected from 2,060: there the lower axle blocked the rod between 12 and 38 degrees) | 889 | 2,266 and 2,344 |
| Leaves open, 80° | 1,609 to 2,039 | tips and folds to 961 | |
| Partition between leaves and drive, 1 mm, from the seat plate to the grille | 2,042 to 2,043 | 880 to 969 | 2,191 to 2,349 |
| Closed wall between fans and drive, 1 mm, sealed | 2,042 to 2,043 | 836 to 880 | 2,191 to 2,349 |
| Arms on the axles and the rod between them | 2,046 to 2,060 | 875 to 925 | 2,215 to 2,349 |
| Spring drive (block, real size to be checked) | **2,064 to 2,120** | 850 to 920 | 2,215 to 2,325 |
| Grille, fins at 30° to the rear as before | 1,609 to 2,039 | 965 to 970 | 2,197 to 2,343 |

- **Every leaf laps its window by 9 mm on all four sides.** The upper lip moves at most 0.5 mm towards the seat while a leaf turns, inside the 2 mm of the seal (CALCULATED).
- **The axles end on the room side of the seat,** so no axle goes through the seal. **Fan cables leave the fan side through one sealed gland** in the closed wall.
- **Link:** each axle carries its own arm in the drive's room; one rod joins them. The drive's own arm reaches the rod from the side. **Each leaf also has its own small spring, 0.1 Nm:** with a broken link its weight alone would leave it about 4° ajar.
- **The axles are 6 mm thick on purpose.** The drive turns them from one end; a 4 mm axle would let the far end lag by 4.0 mm, more than the lip is pressed. With 6 mm it is 0.8 of 2 (CALCULATED).
- **Two end switches, one on each leaf, at the end far from the drive,** with a contact for "shut" and one for "moved away". Both or neither means a fault. A switch on the drive would miss a broken link.
- **Force:** the leaves' lower edges are hemmed, so that nothing sharp meets the lip. Both seals need about 1.0 Nm, if the lip takes 15 N for each metre (ASSUMED, to be measured on a sample); the drive's spring gives 2.5 ([Belimo TF24](https://www.belimo.com/mam/general-documents/datasheets/en-gb/belimo_TF24_datasheet_en-gb.pdf), SOURCED). A firm bulb seal of 60 N/m would need 4.1 and hold the leaves open: **only a soft lip fits here.**
- **Air:** the windows have 461 cm². 60 L/s pass at 1.3 m/s; the fans turn at 63%, 26 dBA at 1 m, 1.8 W (CALCULATED).
- **Clear of its neighbours:** 30 to way C (y 1,000), 165 to the mixing fans, 1,046 to alarm box 1. The box takes 135 of the aisle's width above 2,190 only. It covers 411 x 135 of the skylight's hole, 3%.
- **On the road and without power both leaves are shut.**

### The other gaps, closed in the same step

| Gap as drawn | cm² | Closed by |
| --- | --- | --- |
| Over the two upper panels, 16 high | about 240 | the upper channel of the interior's study, with its soft strips. **It exists in the study and is still missing in the drawing** |
| Between the entrance sheet (x 1,568) and the ceiling, 42 high over 764 | about 320 | a glued strip of the ceiling's angle or a closed-cell silicone foam strip, screwed to the sheet; the rear end sheet the same way |
| Entrance sheet (starts at y 40) and the wall on the sun side, 40 wide over 408 | about 160 | an angle on the wall, sealed |
| Rear sheets and the same wall, 40 wide, z 1,250 to 2,373 | about 450 | the same |
| Over the rail to the sun wall (top z 2,413) up to the ceiling and the skylight's shaft | at least 206 | sheet or film up into the shaft; draft 10 has only its place |
| Between rail and ceiling where the ceiling is solid, 30 high over 124 | about 40 | the foam strip |
| Edges of the fixed sheet, the 4 mm between the panels, posts | to be drawn | soft strips |

**Test before anybody lives with it:** box alone, both leaves shut, 25 Pa behind them: at most 0.44 L/s. Then the whole garden front with smoke, fans off, garden 10 K warmer. After 1,000 openings the first test again. Once a month the program shuts the flap and looks for both switches.

## The upper panels

**CAD is right: two panels, each 769 wide.** My page's three panels came from an older number. So over the first one, x 1,604 to 2,373, stand from the top:

| Part | z |
| --- | --- |
| Fixed sheet that carries the fan box, 1 mm, all 769 wide. **Its folded upper edge is screwed to the rail's underside, six M5, its front edge to the post, two M5, both sealed; here no channel hangs under the rail,** which would hit the box | 2,182 to **2,372** |
| Upper channel hung under it, 31 deep, 23 wide inside, soft strips, as the study's | 2,151 to 2,182 |
| Film panel, lifts out | 1,957 to **2,166** |

**It lifts 14 and needs 12,** the study's own measure: 15 stand in the channel, 10 in the foot. Before there were 4. The second panel stays as it is, z 1,957 to 2,356, with 16 above it. The fan box itself is screwed to the sheet with eight M5; a 3 g bump pulls with about 0.1 kN in all. **Lift the first panel only with the leaves of the plants pushed aside; the fan box stays.**

## What carries the air exchanger

**The ceiling already has its four plates:** fixing point FP-23, 80 x 80, at x 610 and 1,090, y 300 and 800. What was missing is the piece between plate and exchanger.

- **Two aluminium angles 30 x 30 x 3,** x 595 to 625 and 1,075 to 1,105, y 225 to 885, z 2,410 to 2,440, two M6 into each plate.
- **The exchanger hangs 19 below them** (its top is z 2,391): on one side the maker's hanging bracket, on the other its flange, four M6 with rubber bushes. The maker allows any position, best flat with the door opening down, and fixing by bracket and flange ([manual](https://renewaire.com/wp-content/uploads/2025/05/EV_PremiumMAN_160083_006_NOV25.pdf), SOURCED). **ASSUMED: the flange lies on the side opposite the door, so at the top.** The maker's drawing decides.
- **Tray:** x 560 to 1,140, y 245 to 858, z 2,123 to 2,148, on four wire hooks from the angles. **It is unhooked first; then the filter door swings down.** FP-23 forbids anything fixed below the unit: a tray that comes off by hand respects that.
- **Shelf over the bath:** its floor gets a lift-out hatch of 585 x 621 (x 555.5 to 1,140.5, as house draft 11 draws it) under the unit, and nothing is stored there. The door needs 565 mm below the unit: the curtain rail of the shower stands in it and lifts off by hand ([slot-and-meltwater.md](slot-and-meltwater.md)).
- **Load:** 16.4 kg with tray, angles and half a litre of water: about 0.48 kN a point, 0.77 allowed (scaled from the ceiling's own list). The angles bend to 18 MPa in a 3 g bump (CALCULATED).
- **Kept in mind:** **water in the tray gives a warning only.** The exchanger keeps running: it is the sleepers' fresh air, also in a gas leak.

## Answers to the plumbing page

1. **Under 5 °C outdoors the garden's unit dries alone: yes. It costs nothing** (SIMULATED): in the simulation a second unit gets no call for drying in such cold, so all five cities stay as chosen. **When the garden's unit rests as well, because the rear tank is full, Minneapolis falls to 94.6% and fails the 95.** So the tank is emptied the same day.

   | Hours in the band, even garden light | Atlanta | Denver | Minneapolis | Phoenix | Seattle |
   | --- | --- | --- | --- | --- | --- |
   | As chosen, and with this rule | 95.6 | 98.8 | 95.4 | 95.2 | 99.9 |
   | Garden's unit also stopped under 5 °C, all year | 95.4 | 98.7 | **94.6** | 95.2 | 98.0 |
   | One unit alone dries at any temperature | **94.7** | 98.8 | 95.3 | 95.2 | 99.9 |

   Minneapolis stays at 93.1% at the plants' real light, unmet as before.
2. **Way C** (the spare air duct) with 35 mm less height at the bath end: still possible, with a flattened end piece of the same area. Accepted.
3. **Hose and gutter beside the gas trays:** a hose of 14 mm takes 11 to 16 of 818 cm² and under 1 L/s: 118 L/s stay on paper, 110 asked. Accepted, if it runs along the end of a tray, clear of the fans.
4. **Exchanger's tray:** above.
5. **Meltwater beside the rear door, a danger on a way out. Replaced by [slot-and-meltwater.md](slot-and-meltwater.md): both trays drain into a warmed hose whose mouth lies 3 m away, to be tried in the cold. As written before:** How much is unknown; the tray is sized for 1 L an hour from each unit (ASSUMED). Proposal: one sloping tray under the lower outdoor unit that lets the water fall at its far end, y about 2,280, **820 from the door's opening; the plumbing page and SAF-22 ask 2 m, so this place FAILS that rule** and the water still has to be led on; a lip of 20 on the lower unit's lid keeps the upper unit's water off the door side; a self-regulating heating cable of 1 m, about 25 W, on only while a unit melts its frost; it keeps one channel open at best, as the whole tray would lose 100 to 140 W at -20 °C (reader's sum). About 1.2 kg (ASSUMED). A dead cable would turn the tray into a block of ice, so its current is watched and a fault is reported. **Open:** in long frost ice still grows on the ground at that place. So the owner clears it daily, and the steps stay on the other side. The maker's sheet has to allow the tray.
6. **Flush pump with brushes at x 180, y 49:** yes, on one condition: it hangs on the two relays KSPK1 and KSPK2, which cut it at 3% of the burnable limit. Distance alone helps little, as the exchanger draws room air into the bath. In published tests brushed motors failed to light similar gases; **R-454B itself was missing from those tests** ([gas-leak-fix.md](gas-leak-fix.md)). **A sealed, brushless pump is the better choice** as soon as its weight has room.
7. **Stopping only cooling and drying. Answered since by [the wiring page](wiring-frost-flap.md) (DEC-067): a full drain takes a unit's power only over 10 °C outdoors. An input for "no cooling" is welcome and no longer a must. As written before:** Units of this kind have one power feed and one remote. Some makers sell an adapter for ordinary 24 V thermostat wires ([example, for another maker's units](https://elibrary.tranetechnologies.com/public/residential-hvac/Literature/Installation/DLR-SVN008A-EN_03212026.pdf), SOURCED). There the relay would cut the compressor's call only while cooling is asked. **The chosen unit has to have such an input, and a cut wire has to end in "heating allowed". Until that is shown, a stop by wire takes the whole unit, its heating too,** and SAF-21 and the frost protection have to be judged that way.
8. **Water pipe 200 mm ahead of the units, 60 at two corners:** accepted for air, as such units draw in at the top and blow out below. **The maker's free distances decide;** the pipe has to stay above and clear of the outlet's stream.

## Weight

| | kg |
| --- | --- |
| Fan box, version 2, with seat, leaves, seals, drive, fans, fixed sheet and channel: 3.59 (CALCULATED, small parts ASSUMED); booked 3.4 | +0.2 |
| Film panel 1, shorter | -0.15 |
| Strips and angles for the other upper gaps (ASSUMED) | +0.4 |
| Angles and bolts for the exchanger, about 0.8: inside the 3 kg booked for "collars, tee, grilles, hangers, soft feet" (ASSUMED) | 0 |
| Tray, lip and heating cable at the outdoor units | +1.2 |
| **Together** | **+1.65** |

**So 5,668 becomes about 5,670, and the rounded sum of 5,669 becomes about 5,671: 1 over the limit of 5,670.** Without the outdoor tray it is just under. Hitch: under 1 kg of change.

**Found, for "Keep shared numbers and rules current" to check:** the 87.6 kg of "ducts, fans, air exchanger, mounts" hold 13 kg of "refrigerant sleeves, seals, two drip troughs" (`sim/air-exchanger/air-parts.csv`). `climate/sleeves/results.md` gives the troughs 8.6 of them, `reports/gate-2/air-weight.md` about 4; the split of this line is ASSUMED. Both troughs were given up; the trays with fans that replaced them are booked a second time, 5.3 kg in the line of the gas fans. **Traced and confirmed in revision 23: 8.6 kg are out ([how](../gate-1/gooseneck-weight.md)),** a condensate pump in the same line stays, because its share cannot be split.

## Lists for the others

**CAD:** fan box version 2; upper channel over panel 2 and under the fixed sheet; film panel 1 to z 2,166; strips and angles at both end sheets, the shaft above the rear rail; angles, bolts, tray hooks and hatch at the exchanger; tray and lip at the outdoor units.

**Wiring** (`wiring.yaml`): two end switches of the garden flap, each with its own two contacts and its own inputs ("shut", "moved away"), 24 V; a lamp "garden flap shut" may use both "shut" contacts in series; flap drive on the garden fan's line 436, so that one cut stops the fan and shuts the flap; line 453 keeps the exchanger's fast step alone; flush pump P-402 onto KSPK1 and KSPK2; heating cable at the outdoor units, 25 W, with its current watched; the input of item 7; a water contact in the exchanger's tray, warning only.

**Control program:** garden fan runs only after both leaves report "moved away", and stops first when the flap has to shut. **Flap asked shut and one leaf without "shut" after 30 s, or a leaf with both or neither contact: warning, garden fan locked off.** Monthly flap test. Under 5 °C outdoors, or with a doubtful outdoor sensor, only the garden's unit dries, so the daily change between the units rests. The 30 L/s that the program still draws from the garden for the exchanger go: all its air comes from the bath.

**Shared numbers:** the 1.7 kg, the 4 to 8.6 kg to be checked, `garden_fan` box 135 deep, flap leakage limit 1.4 L/s at 250 Pa. **Failure table:** leaf stuck open, seal torn or lost, link broken, switch stuck at "shut"; heating cable outdoors dead.

**Garden and interior:** strips and channels of the front; film panel 209 high; hatch and empty shelf under the exchanger. **Daylight:** 411 x 135 of the skylight covered. **Shell:** FP-23's text may allow the hand-removed tray. **Guides:** empty the rear tank the same day; clear ice below the outdoor units.

## Still open

1. The seal's real force and leakage: one sample of the lip and one box on a bench.
2. The exchanger's flange side, the outdoor units' free distances, the climate unit's input for "no cooling": makers' drawings.
3. Smoke test with the whole garden front. The bottom slot stays open, so it shows how fast smoke gets in, with the flap shut and stuck open.
