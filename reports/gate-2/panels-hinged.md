# Solar panels hinged to the house

2026-12-25. For HZ-71 and DEC-039. The loose ground panels may not be connected with today's wiring (`loose-panels.md`), and six roof panels alone leave the house on outside power most days. So: can more panels hang on the house, with leads that never come off? Nothing was built, tested, bought or asked. CALCULATED by `electronics/ground-panels/hinged.py`; inputs in `hinged.yaml`, many ASSUMED. Full tables: `hinged.md`.

## Answer

1. **Not today. Six fixed panels stay the plan until one of the designs below is drawn and shown to hold** and electrical's two watched bonds and a two-pole earth-fault cut-off exist.
2. **Four more is the sensible number, and the version to draw is W4: four panels that swing over the roof edge on two pairs of equal arms, level all the way.** Ten panels work when out. When in, each lies face up over a fixed one, so six still work.
3. **Power, a year:** +56 to 64% over six fixed panels, +46% in windy Minneapolis, if they come in only for wind (gusts from 10 m/s). With a harder reading of the wind +37 to 61%. Brought in on every workday as well, still +17 to 22%.
4. **Weight:** about 137 kg over six fixed panels (121 to 185). Leaving the 140 kg loose set at home pays for it: 3 kg less (19 less to 45 more). Six would be +205 kg, eight +339.
5. **It does not make the house fully self-powered.** Electrical's simulation, passed on to us and not reviewed, still needs outside power on 97 to 175 days a year with four more panels and on 45 to 156 with eight, against 279 to 338 with six in all.
6. **If W4 does not fit on the roof, the fallback is the two short sliding trays T4r** (`panels-on-the-house.md`): the same weight, 2 to 5% less power, but their rails cross and shade fixed panels.

## Five ways compared

| Way | Four | Six | Eight | Verdict |
|---|---|---|---|---|
| **1. Hinged at the far wall, folded flat** | One leaf makes the body 2,442 to 2,468 mm wide; the limit is 2,438 | the same | the same | **Out: too wide.** 18 mm are free, a stiff leaf needs 22 to 48. It would also hang over front door, kitchen window and a bed window while driving |
| **2. Awning from wall or roof edge** | Folded down the wall: too wide, as 1. Folded up onto the roof: it becomes way 4 | sun side: garden dark (94% at noon in December, Denver) | the same | **Only as part of 4** |
| **3. Rear or front wall** | No room: rear wall two at most, and they lie over the rear way out; front wall of the deck one | no | no | **Out for four or more.** All weight of a front panel sits on the hitch |
| **4. Double on the roof, turned out sideways** | **W4 or L4: +137 kg, tips at 21.5 m/s empty** | +205 kg, 20.4 m/s. Over both bed windows, 86 kg on the hitch | L8: +339 kg, 19.0 m/s, two leaves in a row | **Four: yes, as W4. Six: possible, not advised. Eight: no** |
| **5. Rigid earthed ground frame, wired in metal pipe** | 55 kg of panels and 20 to 60 of frame | more | more | **Out: a broken panel is in reach.** One hand on it, one on the house: up to 122 V, 244 mA, after one failure. The earthed frame does not help. Leads that never come off also leave no place to stow it |

Weights are over six fixed panels. "Tips" is the gust that starts to tip the empty, unstrapped house in severe wind factors; the bare house tips at 23.9.

**Also looked at:** better panels in place of moving ones. [AIKO 485 W](https://aikosolar.com/wp-content/uploads/2024/06/Neostar-3S_Plus_54_AIKO-A-MCE54Db-460W-485W.pdf) glass panels (1,762 x 1,134 mm, 24.5 kg): six fit round the skylight, 13% more power for about 60 kg more. [Sunman's 520 W](https://www.solarasiapower.com/sunman-flexible-solar-panel-520w-technology-high-effciency) is larger, not better (19.3%). Not worth it.

## Four panels: three ways to move them

Places: sun 2, far 2, far 3 and rear. None over a bed window, almost none over the deck. All at 75% of the label (ASSUMED), no snow, no trees, sun wall to the south.

| | **W4. Swing over, level** | L4. Turn over like a book | T4r. Slide out |
|---|---|---|---|
| Panels working out / in | **10 / 6** | 10 / **2** (sun 1 and far 1, if wired as a pair) | 10 / 5 |
| kg over six fixed | 137 (121 to 185) | 137 (121 to 185) | 138 (122 to 187) |
| On the hitch, over six fixed | +28 | +28 | about +50 |
| Empty house tips, out / while one moves, m/s | 21.5 / 21.5 | 21.5 / **20.6** (19.8 in harder wind) | 21.1 / 21.1 |
| kWh a year, in for wind only: Denver, Minneapolis, Seattle, Phoenix, Atlanta (six fixed: 3,450, 2,730, 2,530, 4,100, 3,230) | **5,430, 3,990, 4,040, 6,720, 5,060** | 5,180, 3,460, 3,910, 6,680, 4,760 | 5,350, 3,850, 3,990, 6,690, 4,970 |
| Also in for three outings a week | **4,970, 3,720, 3,720, 6,160, 4,660** | 4,240, 2,920, 3,260, 5,530, 3,960 | 4,780, 3,520, 3,600, 5,980, 4,480 |
| Also in on all workdays | **4,130, 3,200, 3,070, 5,000, 3,890** | 2,530, 1,860, 1,950, 3,170, 2,390: **less than six fixed** | 3,720, 2,860, 2,790, 4,530, 3,510 |
| December, kWh a day, wind only (six fixed: 4.4, 2.2, 1.6, 6.1, 4.9) | 7.0, 3.2, 2.5, 10.1, 7.5 | 7.0, 2.8, 2.5, 10.3, 7.0 | 7.0, 3.1, 2.5, 10.0, 7.3 |
| Main open question | Room for arms and feet between the panels | Drive for a 180° turn, feet that latch by themselves | Rails shade fixed panels, perhaps one to two panels' worth, not counted |

**How W4 works.** Two arms of 0.60 m at each end of a panel, on feet 0.30 m apart at the roof edge. The arms swing 130°, never flatter than 25°. The panel rides 0.25 m over its feet, rises to 0.60 m in the middle and comes down outside the wall, always face up and level. Nothing stands upright in the wind.

- **Real tilt and shade:** panels lie level. Riding 0.25 m high, the sun-side one shades up to about half of the fixed panel behind it at noon in December: one of ten, **not counted.** Leaves that hang 20° down would gain about 1% of the year's total.
- **Skylight stays free.** The sun-side panel takes 6 to 7% of the garden window's direct sun a year and 1 to 3% in December (reviewer).
- **Ways out.** Panels hang over the **front door** (0.58 of its 0.76 m), the rear way out and the bath escape window, 3 m up or more. Nothing blocks a door while nothing breaks. Needed: a warning before each move, and a stop that works from the ground, the ladder and the roof.
- **On the road:** in and locked, inside the body's width, top about 3.7 m, limit 4.11. **Not shown:** that arms, feet and drive find room. Only 27 mm are free between panel and roof edge and 10 mm between neighbouring panels; about 145 mm along the roof can be shared out.
- **One person:** press and watch, about a minute a panel (ASSUMED). The loose set takes 24 minutes to set out.

## Wind

| Gust that starts to tip the unstrapped house, m/s | Bare | Four out | Harder wind at the wall top |
|---|---|---|---|
| Empty (4,500 kg) | 23.9 | 21.5 | 20.3 |
| Lived in (5,715 kg) | 26.9 | 24.2 | 22.8 |

- **Rule proposed:** a wind sensor brings the panels in from 10 m/s gusts. They go out again an hour after the wind drops. Forecast over 15 m/s, snow, driving, or anyone on the roof: in and locked. **With nobody home the house must read the forecast itself; if it cannot, the panels stay in.**
- **Time:** one after another takes about four minutes. A squall can rise from 10 to over 20 m/s in that time, so all four must be able to move together, or the rule starts lower.
- **If one sticks out:** the worst arm of W4 carries about 2.9 kN at 22 m/s, up to 4 to 5 in harder wind. One M8 insert holds 3.0 kN (ASSUMED, untested), so each foot needs several. Stuck and over 15 m/s forecast means leave.
- **Drive:** its own supply and a hand crank reached from the ground.
- **Not shown:** the raised second layer at road speed and in a 45 m/s storm (about 14 kN of lift on the locks of all four, reviewer, by hand). The mounts study finds even one layer not shown to hold (SAF-08), and counts 5.7 to 8.3 kN of pull on one panel at 49.2 m/s, held twice, on a stiff back with a support at least every 205 mm. That thread now sizes arms and locks. The feet must go into the roof frame, never into a panel.

## What could still shock someone

Leads run in the roof's earthed metal pipe; at each hinge a short metal hose. No plug, no lead lower than 3 m.

| What fails | What a person gets |
|---|---|
| **One:** plus lead rubs through at the moving joint | It touches the earthed hose. With the bond whole nothing in reach is live. **The device must open plus and minus and stay off;** one that cuts only plus can leave the frame at 116 to 122 V. None is confirmed yet (HZ-59) |
| **One:** minus lead rubs through | Nobody is hurt, **nobody notices, and the device may miss the next fault.** Only an insulation test before each start finds it |
| **One:** an arm, foot or drive breaks | The panel may swing down the wall to about 2.4 m above the ground, **within reach, over a door or window.** Not yet live. If it is cracked as well: up to 122 V, 244 mA |
| **One:** a panel cracks | Live parts 3 m up, out of reach from the ground. On a ladder, with the other hand on the house: up to 122 V, 244 mA |
| **Two:** lead on the metal, and the bond from frame to battery minus broken | The house metal stands at up to 122 V against battery minus. The same as for the roof panels |
| **Any:** a lead tired by bending makes an arc | **Fire on the roof over sleeping people** |

**Conditions for any version:** a second catch that alone holds the panel level at 22 m/s; a separate flexible bond wire across each joint, not only the hose; a cable proven for the number of bends; a shutdown unit on each panel; arc detection.

Electrical's two watched bonds, insulation test before start and no work on the roof in daylight apply here too.

## A portable power station, stopped half way

Asked for first, then replaced by this study. Short finding, not reviewed: a 1 kWh station (10.6 kg) with one 200 W, 22 V folding panel (6.5 kg) brings very roughly 0.5 kWh a day, against the 26 to 30 the full garden needs. At 28 V a wet hand on each wire still gives up to about 57 mA, over the 40 at which a hand may lock on, but far under 240. It also puts a second lithium battery in the house. Not recommended.

## What was checked

- **Review:** one separate reviewer, 12 findings. The first draft chose L4. The reviewer showed that it is no better than the trays, that its drive and feet had no place, that arm loads were 1.6 times too low, and that a broken arm brings a panel within reach. They asked for a version that works when folded. W4 is our answer. **W4 itself and these corrections were tested as sums, not reviewed.**
- **Confirmed by the reviewer:** tipping, weights as entered, energy, places, and that way 1 is too wide.
- **Hand sums:** `tests/test_hinged.py`, 7 tests.
- **Not run:** CAD, clash check, road loads, mass roll-up, power tests. No shared number was changed.

## Next

1. Layout: one section at the roof edge and one plan of arms and feet for W4. If it does not fit, T4r.
2. Shell: what a foot at the roof edge can carry.
3. Electrical: two watched bonds, two-pole cut-off, leads that bend every day; run its simulation with W4's hours.
4. Food and power: count six panels until then.
