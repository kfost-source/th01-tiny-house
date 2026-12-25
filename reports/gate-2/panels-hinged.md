# Solar panels hinged to the house

2026-12-25. For HZ-71 and DEC-039. The loose ground panels may not be connected with today's wiring (`loose-panels.md`), and six roof panels alone leave the house on outside power most days. So: can more panels hang on the house, with leads that never come off? Everything is still to be built, tested, bought or asked. CALCULATED by `electronics/ground-panels/hinged.py`; inputs in `hinged.yaml`, many ASSUMED. Full tables: `hinged.md`.

## Answer

1. **No moving panels. Six fixed on the roof stay the design** (DEC-039, closed this way with the coordinating role and the roof mounts thread).
2. **Four more is the sensible number. Two designs are level, and neither is shown to work:** W4, four panels that swing over the roof edge on arms, level all the way (ten work out, six in), and T4r, two short sliding trays (ten out, five in; `panels-on-the-house.md`).
3. **Power, a year:** W4 +52 to 59% over six fixed panels, +41% in windy Minneapolis, if in only for wind (gusts from 10 m/s). With a harder reading of the wind +32 to 56%. In on every workday as well, still +13 to 18%.
4. **Weight:** W4 about 181 kg over six fixed panels (156 to 231), so about 41 kg **more** than the 140 kg loose set (16 to 91). An earlier 137 kg was wrong: it was matched to the trays, not built up. **The mounts thread then sized frames, arms and locks:** W4 155 to 177 kg, L4 155, T4r 165 to 177 ([latches-and-hinges.md](https://github.com/kfost-source/th01-tiny-house/blob/gate2/latches-and-hinges/reports/gate-2/latches-and-hinges.md)). Use theirs. Each 10 kg costs about 2 points at the scale check.
5. **They must be in whenever nobody is home:** none comes near the hold the rule asks at 45 m/s. For people out at work the gain is then 13 to 18% for W4, 5 to 10% for T4r, and L4 loses.
6. **It does not make the house fully self-powered.** Electrical's simulation, passed on to us and not reviewed, still needs outside power on 97 to 175 days a year with four more panels and on 45 to 156 with eight, against 279 to 338 with six in all.
7. **If one is drawn later:** the sliding tray T4r with four rails, because its panel stays caught when a part breaks (mounts thread, a judgement). W4 does not fit on the door side as drawn.

## Five ways compared

| Way | Four | Six | Eight | Verdict |
|---|---|---|---|---|
| **1. Hinged at the far wall, folded flat** | One leaf makes the body 2,442 to 2,468 mm wide; the limit is 2,438 | the same | the same | **Out: too wide.** 18 mm are free, a stiff leaf needs 22 to 48. It would also hang over front door, kitchen window and a bed window while driving |
| **2. Awning from wall or roof edge** | Folded down the wall: too wide, as 1. Folded up onto the roof: it becomes way 4 | sun side: garden dark (94% at noon in December, Denver) | the same | **Only as part of 4** |
| **3. Rear or front wall** | No room: rear wall two at most, and they lie over the rear way out; front wall of the deck one | no | no | **Out for four or more.** All weight of a front panel sits on the hitch |
| **4. Double on the roof, turned out sideways** | **W4 +181 kg, L4 +137, tips at 21.5 m/s empty** | W6 +271 kg, 20.4 m/s. Over both bed windows, 113 kg on the hitch | L8: +339 kg, 19.0 m/s, two leaves in a row | **Not now, see the answer. Six and eight: no** |
| **5. Rigid earthed ground frame, wired in metal pipe** | 55 kg of panels and 20 to 60 of frame | more | more | **Out: a broken panel is in reach.** One hand on it, one on the house: up to 122 V, 244 mA, after one failure. The earthed frame does not help. Leads that never come off also leave no place to stow it |

Weights are over six fixed panels. "Tips" is the gust that starts to tip the empty, unstrapped house in severe wind factors; the bare house tips at 23.9.

**Also looked at:** better panels in place of moving ones. [AIKO 485 W](https://aikosolar.com/wp-content/uploads/2024/06/Neostar-3S_Plus_54_AIKO-A-MCE54Db-460W-485W.pdf) glass panels (1,762 x 1,134 mm, 24.5 kg): six fit round the skylight, 13% more power for about 60 kg more. [Sunman's 520 W](https://www.solarasiapower.com/sunman-flexible-solar-panel-520w-technology-high-effciency) is larger, not better (19.3%). Not worth it.

## Four panels: three ways to move them

Places: sun 2, far 2, far 3 and rear. None over a bed window, almost none over the deck. All at 75% of the label (ASSUMED), no snow, no trees, sun wall to the south.

| | **W4. Swing over, level** | L4. Turn over like a book | T4r. Slide out |
|---|---|---|---|
| Panels working out / in | **10 / 6** | 10 / **2** (sun 1 and far 1, if wired as a pair) | 10 / 5 |
| kg over six fixed | **181 (156 to 231)** | 137 (121 to 185) | 138 (122 to 187); 165 to 177 with a stiff frame |
| On the hitch, over six fixed | +37 | +28 | about +50 |
| Empty house tips, out / while one moves, m/s | 21.5 / 21.5 | 21.5 / **20.6** (19.8 in harder wind) | 21.1 / 21.1 |
| kWh a year, in for wind only: Denver, Minneapolis, Seattle, Phoenix, Atlanta (six fixed: 3,450, 2,730, 2,530, 4,100, 3,230) | 5,260, 3,860, 3,910, 6,510, 4,900 | 5,180, 3,460, 3,910, 6,680, 4,760 | 5,350, 3,850, 3,990, 6,690, 4,970 |
| Also in for three outings a week | 4,820, 3,610, 3,600, 5,960, 4,510 | 4,240, 2,920, 3,260, 5,530, 3,960 | 4,780, 3,520, 3,600, 5,980, 4,480 |
| Also in on all workdays | **3,990, 3,100, 2,980, 4,830, 3,760** | 2,530, 1,860, 1,950, 3,170, 2,390: **less than six fixed** | 3,720, 2,860, 2,790, 4,530, 3,510 |
| December, kWh a day, wind only (six fixed: 4.4, 2.2, 1.6, 6.1, 4.9) | 6.7, 3.0, 2.4, 9.6, 7.1 | 7.0, 2.8, 2.5, 10.3, 7.0 | 7.0, 3.1, 2.5, 10.0, 7.3 |
| Main open question | No room for its arms on the door side; locks, shaft and drive | Drive for a 180° turn, feet that latch by themselves | Rails shade fixed panels, perhaps one to two panels' worth, not counted |

**How W4 works.** Two arms of 0.60 m at each end of a panel, their feet 0.30 m apart. The arms swing 130°, never flatter than 25°. The panel rides 0.25 m over its feet, rises to 0.60 m and comes down outside the wall, face up and level. The linkage was checked and works, and the two arms do not collide.

- **The feet must stand inside the roof edge,** at about y 1.95 and 2.25 m on the door side, and the arms then join the panel 0.155 m off its middle. Placed evenly, the outer foot would stand 122 mm outside the wall.
- **Door side: no room as drawn.** Four sets of arms need about 160 mm along the roof; 145 are free, and the mounts study wants 95 of those for itself. One long unit of two panels with three sets of arms and one drive might fit. Sun 2 and rear have room.
- **It needs more than arms:** a stop and an uplift catch at both ends, a stiff shaft from end to end (else the far end sags about 0.15 m), and **four corner locks for the road and storms.** The arms can never hold those loads.
- **Shade:** the raised panels take 0.3 of a panel a year from the fixed ones and 0.5 in December, sun wall to the south, and more facing other ways (reviewer, hour by hour). Counted here.
- **Skylight stays free.** The sun-side panel takes 6 to 7% of the garden window's direct sun a year and 1 to 3% in December (reviewer).
- **Ways out.** Panels hang over the **front door** (0.75 of its 0.76 m), the rear way out and the bath escape window, 3 m up or more: **all three ways out of the lower room.** Only the bed windows are clear. Nothing blocks a door while nothing breaks. Needed: a warning before each move, and a stop that works from the ground, the ladder and the roof.
- **On the road:** in and locked, inside the body's width, top about 3.7 m, limit 4.11.
- **One person:** press and watch, about a minute a panel (ASSUMED). The loose set takes 24 minutes to set out.

## Wind

| Gust that starts to tip the unstrapped house, m/s | Bare | Four out | Harder wind at the wall top |
|---|---|---|---|
| Empty (4,500 kg) | 23.9 | 21.5 | 20.3 |
| Lived in (5,715 kg) | 26.9 | 24.2 | 22.8 |

- **Rule proposed:** a wind sensor brings the panels in from 10 m/s gusts, all at once, and all are in by 14 (mounts thread). They go out again an hour after the wind drops. Forecast over 15 m/s, snow, driving, or anyone on the roof: in and locked. **With nobody home the house must read the forecast itself; if it cannot, the panels stay in.**
- **Time:** one after another takes about four minutes. A squall can rise from 10 to over 20 m/s in that time, so all four must be able to move together, or the rule starts lower.
- **If one sticks out:** the worst arm of W4 carries about 3 kN at 22 m/s and up to 4.5 to 5 in harder wind, if both ends are locked. Locked at one end only: 4.6 and 7.1. One M8 insert holds 3.0 kN (ASSUMED, untested), so each foot needs several. Stuck and over 15 m/s forecast means leave.
- **Drive:** its own supply and a hand crank reached from the ground. Bringing a panel in at 22 m/s takes about 0.6 to 0.9 kNm; 6 kg for the drive is ASSUMED.
- **Still to be shown:** the raised second layer at road speed and in a 45 m/s storm (about 14 kN of lift on the locks of all four, reviewer, by hand). The mounts study finds even one layer still to be shown to hold (SAF-08), and counts 5.7 to 8.3 kN of pull on one panel at 49.2 m/s, held twice, on a stiff back with a support at least every 205 mm. That thread now sizes arms and locks. The feet must go into the roof frame, never into a panel.

## What could still shock someone

Leads run in the roof's earthed metal pipe; at each hinge a short metal hose. No plug, no lead lower than 3 m.

| What fails | What a person gets |
|---|---|
| **One:** plus lead rubs through at the moving joint | It touches the earthed hose. With the bond whole nothing in reach is live. **The device must open plus and minus and stay off;** one that cuts only plus can leave the frame at 116 to 122 V. None is confirmed yet (HZ-59) |
| **One:** minus lead rubs through | Nobody is hurt, **nobody notices, and the device may miss the next fault.** Only an insulation test before each start finds it |
| **One:** an arm, foot or drive breaks | The panel may swing down the wall to about 2.0 m above the ground (W4) or 2.4 (L4), **within reach, at face height, over a door or window.** Not yet live. If it is cracked as well: up to 122 V, 244 mA |
| **One:** a panel cracks | Live parts 3 m up, out of reach from the ground. On a ladder, with the other hand on the house: up to 122 V, 244 mA |
| **Two:** lead on the metal, and the bond from frame to battery minus broken | The house metal stands at up to 122 V against battery minus. The same as for the roof panels |
| **Any:** a lead tired by bending makes an arc | **Fire on the roof over sleeping people** |

**Conditions for any version:** a second catch between panel frame and roof, apart from arms and drive, that alone holds the panel level at 22 m/s; a separate flexible bond wire across each joint, not only the hose; a cable proven for the number of bends; a shutdown unit on each panel; arc detection.

Electrical's two watched bonds, insulation test before start and no work on the roof in daylight apply here too.

## A portable power station, stopped half way

Asked for first, then replaced by this study. Short finding, review still due: a 1 kWh station (10.6 kg) with one 200 W, 22 V folding panel (6.5 kg) brings very roughly 0.5 kWh a day, against the 26 to 30 the full garden needs. At 28 V a wet hand on each wire still gives up to about 57 mA, over the 40 at which a hand may lock on, but far under 240. It also puts a second lithium battery in the house. Not recommended.

## What was checked

- **Two separate reviews.** The first (12 findings) threw out our first choice, L4. We answered with W4. The second (10 findings) looked only at W4: the idea works, but it is about 45 kg heavier than we said, does not fit on the door side as drawn, shades the roof, covers the front door, and is still to be shown to be better than the trays. All acted on; the corrections still need a second review.
- **Confirmed by the reviewer:** tipping, weights as entered, energy, places, and that way 1 is too wide.
- **Hand sums:** `tests/test_hinged.py`, 7 tests.
- **Still to be run:** CAD, clash check, road loads, mass roll-up, power tests. No shared number was changed.

## Next

1. Nothing to draw now. The six fixed panels need their mounts (roof mounts thread).
2. Electrical: two watched bonds and a two-pole cut-off, for the six fixed panels as well.
3. Food and power: count six panels.
