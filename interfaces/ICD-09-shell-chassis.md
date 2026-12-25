# ICD-09: shell and chassis

Sources: DEC-018, DEC-027, `chassis/`, hand sums in `sim/interfaces/more_sheets.py`. PROVISIONAL: DEC-031 and `reports/gate-2/deck-shell.md` (`gate2/deck-shell`), `reports/gate-1/neck-frame.md` (`gate1/neck-frame`), plan of `gate2/interior-short`. **The frame is being recalculated:** a review found the neck good for about 32,000 of 80,000 km as drawn. Every load below must be read again when that is done.

Shorter gooseneck: body 7.4 m, about 2.3 m of it over the truck. The shell is one glued box of foam and glass fibre. The frame is steel at the neck and aluminium behind it.

## 1. What holds the shell on the frame

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Glue | Elastic strip 50 x 5 mm on each rail; safety 2.5 in all road cases while whole, 1.6 in the worst twist (2.0 wanted) | SIMULATED | Shell |
| Fixed bolts | 8 M8 a side in blind inserts, **at one place only**: where neck and rail meet. Alone they hold the house lengthwise if the glue is gone | SIMULATED, bolt values ASSUMED | Shell |
| Back-up bolts | M8 in holes slotted **lengthwise**, about 4 per metre on each rail, groups at most 1.2 m apart. About 13 kg | SIMULATED | Holes: chassis. Inserts: shell |
| Rear bars | From each rail 300 mm up the rear wall, 8 bolts, 10 for the severest storm | SIMULATED | Chassis. Not in the weight |
| Bolt value | 3.0 kN allowed, 5 kN/mm stiff | ASSUMED, needs pull tests | Shell |

No bolt goes through floor or wall (cold bridge and leak). Steel, aluminium and glass fibre are kept apart by the glue strip or a washer.

**Plates for everything screwed to walls, floor and roof from inside: one list, [fixing points](fixing-points.md).** They are glued in while the panels are made.

## 2. Loads that cross

| Case | What crosses | State |
| --- | --- | --- |
| 0.5 g sideways, all glue gone | Body moves 12 mm, lowest safety 2.1 | SIMULATED. Without the slotted bolts: 85 mm and failure |
| 0.8 g braking, all glue gone | Only the 16 fixed bolts hold: about **2.1 kN each on average if everything the frame carries hung on them, safety 1.46** on the allowed load. The worst bolt carries more, still to be worked out | CALCULATED; the model gave 1.77 for the floor foam. SAF-37 asks 1.5 on yield. **N-06** |
| 1 g up, all glue gone | Floor foam 1.37 | SIMULATED. SAF-37 asks 1.5 at **3 g**. **N-06** |
| Twist | 5.5 kNm at 0.5 g sideways; 7.4 parked with one front leg 20 mm low; 10.5 with 1 g on top | SIMULATED. **N-07** |
| Bending at the neck corner, 3 g | 30.7 kNm a side in the steel alone, 13 with the shell glued | SIMULATED. Extra life, **not to be counted** for strength (DEC-031) |
| Storm, parked | Ground straps pull on the frame. Through the joint: rear bolts 0.86 of what is wanted | SIMULATED, **N-08** |

## 3. Shape

| Item | Value | Owner |
| --- | --- | --- |
| Openings | 500 mm or more from the step in the wall, 300 mm between two. 2 mm patches at big corners | Shell; interior asks first |
| Rails | Need web brackets or a closed section, because the open rail rolls. This is most of the 12 mm | Chassis |
| Wheel covers | 42 mm of foam at least; the garden tank steps round them | Shell |
| Underside of the floor | About 700 mm above the road, before the axle place is final | Chassis |
| Battery | **Under the floor, two open frames between the rails by the wheels,** hung on the frame; sizes only from [ICD-14](ICD-14-floor-battery.md). The shell owes a floor without a hole over them. **The house floor counts as no fire barrier and, in a fire, as no gas seal** | Pack thread, PROVISIONAL. **N-09** |
| Boxes at the front | Hang on the risers of the neck, not on the wall. 1,447 mm is free, 1,466 was drawn | Chassis, interior |

## 4. Heat, water and corrosion

- Aluminium shrinks about 2.4 mm more than the floor at the far end in the cold. The slots must give at least that in both directions; the glue keeps 2.6 (SIMULATED).
- The floor over the neck beams is only 69 mm thick: a cold place under the bed. Shell checks the dew point again.
- Every insert is potted and sealed. Water in the foam or at the glue is a hidden failure, so the edge of the strip stays visible from below.

## 5. Checks a person can do

Movement marks between rail and floor at four places, looked at before every trip. Bolts visible and checked each year (SAF-37). Marks, and what movement means "do not drive", are still to be drawn: **N-06**.

## When one side fails

| Fault | Shell does | Chassis does |
| --- | --- | --- |
| One glue line fails | Bolts hold; front wall glue may follow (1.30 to 1.36) | Nothing notices. Marks show it. Do not tow |
| All glue gone | 12 mm of movement, knocking | Holds on bolts. Towing on is still to be shown |
| A bolt group loose | 1.7 or better | As above |
| Crack in the neck or a weld | Carries part of it for an unknown time, **and hides it** | Yearly look at the corner and the overlap; the shell must leave them visible |
| One front leg sinks 20 mm | Twisted by 7.4 kNm | Worst leg 26 kN, one lifts. Tilt alarm at 1° (SAF-16). **N-10** |
| Battery fire under the floor | Barrier must hold as long as escape takes | Aluminium rails lose strength early. Still to be studied. **N-09** |
