# ICD-09: shell and chassis

**Brought up to main c2ab1f71 on 2026-12-28** (DEC-031, 055, 062, 072 to 074). Sources: `reports/gate-2/shell-version-1.md` (its section "Rechecked" wins), `shell-rear-units.md`, `frame-v1-1.md`, `axle-hangers.md`, `door-steps.md`, `chassis/frame-v1.yaml`, older hand sums in `sim/interfaces/more_sheets.py`. **Open and dangerous: the axle hangers FAIL their long life: 1.02 of the limit is used at the bolts to the rail, 1.37 with the code's factor. Drawing or building from that page is forbidden until the redesign; build step R2 is stopped (SAF-06 unmet).**

Shorter gooseneck: body 7.4 m, about 2.3 m of it over the truck. The shell is one glued box of foam and glass fibre. The frame is steel at the neck and aluminium behind it.

## 1. What holds the shell on the frame

| Item | Value | Tag | Owner |
| --- | --- | --- | --- |
| Glue | Elastic strip 50 x 5 mm on each rail; lowest road value 2.6 while whole. In the 45 m/s storm its front ends reach their allowed load at 0.24 of that wind | SIMULATED | Shell |
| Fixed bolts | **16 M8 a side at x 4,010 to 4,380 on web brackets** (8 before, too few). Alone they hold the house lengthwise if the glue is gone | SIMULATED, bolt values ASSUMED | Brackets: trailer. Inserts: shell |
| Back-up bolts | M8 in holes slotted **lengthwise**, four each at x 3,600, 3,730, 6,350, 6,600 and 6,890; at the neck 6, 2 and 4 at x 250, 650 and 1,400. **The frame's flanges take no holes from x 2,300 to 6,300 and at the neck** | SIMULATED | Brackets: trailer. Inserts: shell |
| Rear bars | From each rail 300 mm up the rear wall, 8 bolts, 10 for the severest storm | SIMULATED | Chassis |
| Outdoor climate units | Two aluminium uprights at the rear wall, 8.4 kg. **The house travels with the units on only after shaker test PT-55; pull test PT-56 (2.4 kN) for the wall's foam** | CALCULATED | Shell |
| Entry steps | The same hinged flight at both doors; rear one hangs on the frame's holders, the front one rides in the truck. Resistance wet with salt 5,400 ohm of 24,000 asked: **unmet** (DEC-062, DEC-073) | CALCULATED | Trailer |
| Bolt value | 3.0 kN allowed, 5 kN/mm stiff | ASSUMED, needs pull tests | Shell |

No bolt goes through floor or wall (cold bridge and leak). Steel, aluminium and glass fibre are kept apart by the glue strip or a washer.

**Plates for everything screwed to walls, floor and roof from inside: one list, [fixing points](fixing-points.md).** They are glued in while the panels are made.

## 2. Loads that cross

| Case | What crosses | State |
| --- | --- | --- |
| Road, all glue gone, SAF-08 at 60% together | Lowest value 1.9, wall at the bed window | SIMULATED, shell version 1. **N-06** |
| 0.5 g sideways, all glue gone, older frame | Body moves 12 mm, lowest safety 2.1 | SIMULATED. Without the slotted bolts: 85 mm and failure |
| 0.8 g braking, all glue gone, older frame with 16 bolts in all | **2.1 kN each on average, safety 1.46** on the allowed load. That is why there are 32 now, about 1.2 kN each | CALCULATED. SAF-37 asks 1.5 on yield |
| Twist | 5.5 kNm at 0.5 g sideways; 7.4 parked with one front leg 20 mm low; 10.5 with 1 g on top | SIMULATED, older frame. **N-07:** frame version 1 and shell ran together, a run with the web brackets as designed is still to come |
| Bending at the neck corner, 3 g | 30.7 kNm a side in the steel alone, 13 with the shell glued | SIMULATED. Extra life, **not to be counted** for strength (DEC-031) |
| Storm, parked | Ground straps pull on the frame. Severe storm of 45 m/s, empty, all glue gone: 1.36 in the floor foam against 2.0 aimed at; the frame's cross-member behind the neck has 2.13 since frame 1.1 | SIMULATED, **N-08** |

## 3. Shape

| Item | Value | Owner |
| --- | --- | --- |
| Openings | 500 mm or more from the step in the wall, 300 mm between two. 2 mm patches at big corners | Shell; interior asks first |
| Rails | Need web brackets or a closed section, because the open rail rolls. This is most of the 12 mm | Chassis |
| Wheel covers | 42 mm of foam at least; the garden tank steps round them | Shell |
| Underside of the floor | Floor's top 845 mm above the road; the raised floor 1,149 above that. Lowest point of the house: axles, 195 with the thicker tubes and hangers of DEC-074 | Chassis |
| Holes in the floor | Drinking tank's drains, kitchen and garden funnels, frost drains at x 4,560, y 110 (60 mm), heater's drains at x 65, y 1,690. **The overflow's two holes at 4,330/500 and 4,330/180 wait for a look by trailer and shell.** None from x 2,540 to 3,760 | Plumbing asks, shell and trailer agree |
| Floor plates under the garden | 6, 6 and 4 mm with a strip of firmer foam and 37 bushes; 26.9 kg drawn, 25.4 counted | Shell; shared numbers books the rest |
| Battery | **Under the floor between the axle tubes, both batteries in one open frame** hung on two cross tubes; sizes only from [ICD-14](ICD-14-floor-battery.md). The shell owes a floor without a hole over them. **The house floor counts as no fire barrier and, in a fire, as no gas seal** | Pack thread, PROVISIONAL (DEC-055). **N-09** |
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
| One front leg sinks 20 mm | Twisted by 7.4 kNm | Worst leg 26 kN, so 52 kN each are ordered; one lifts. Tilt alarm at 1° (SAF-16). **N-10** |
| Battery fire under the floor | Barrier must hold as long as escape takes | Aluminium rails lose strength early. Still to be studied. **N-09** |
