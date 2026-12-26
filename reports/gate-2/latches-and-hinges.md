# Escape window latches, and panels that move out over the roof edge

**Questions (SAF-08, SAF-17, SYS-011):** what holds a bed window shut at 55 mph and still opens with one push in a fire? Which hinge or slide holds a solar panel best, in and out, and from which gust must it be in?

**Answers, on paper only:**

1. **Windows: hinge at the front edge, three car-type latches at the rear edge (corners and middle), one bar inside.** The latch side pulls with 1.4 kN on the road, 1.8 in the upper case. One latch alone holds 4.9 times that, 3.7 in the upper case. **Two would be strong enough, but the frame could not stand one open latch;** section "Three latches" has the newest frame and the rear door.
2. **Moving panels: keep the six fixed ones, add none now.** Four moving panels cost **155 to 177 kg** instead of 137: the stiff frames were missing. If panels must come in whenever nobody is home, the gain is 22% a year at best, 13 to 18 after the panel study's own review.
3. **If one is drawn anyway: the sliding tray, with four rails.** When a part breaks, its panel stays caught over the roof. That is a judgement about how it fails, not a win on weight.
4. **Moving panels start in at a 10 m/s gust and are all in by 14.**

**Everything is still to be built and tested. SAF-08 and SAF-17 are still to be shown.** CALCULATED by `sim/holds/holds.py` unless marked. Wind on the road is the rule's 49 m/s, pull factor 1.7, upper 2.5, as in `roof-panel-mounts.md`. Two numbers with a slash are these two cases.

This page proposes. The windows belong to branch `gate2/shades-shutters`, the moving panels to `gate2/loose-panels`.

## 1. Escape windows

### Forces for one window

| | Bed, 950 x 800 | Bath, 660 x 1,160 |
| --- | --- | --- |
| Wind on the whole window | 1.9 / 2.8 kN | 1.9 / 2.8 kN |
| **Latch side in all: wind, 0.5 g sideways, seals, gas spring** | **1.4 / 1.8 kN** | **1.4 / 1.9 kN** |
| Each of two latches | 0.7 / 0.9 | 0.7 / 0.9 |
| One latch open: the other carries | 1.4 / 1.8 | 1.4 / 1.9 |
| Worst hinge then, with 3 g up and down | 1.6 / 2.0 | 1.5 / 1.9 |
| Latch side when parked, 22 m/s | 0.55 | 0.58 |

### Weakest point: the leaf's frame twists

With one latch open the loose corner is pulled out and the frame twists. In a bare aluminium frame of 50 x 50 x 3 mm that corner opens **17 mm, 22 in the upper case**, on both windows.

- The leaf stays inside its recess of 30 mm, so the wind does not get behind it. The seal is open there.
- **Glued glass resists the twist, and may crack.** Whether a vacuum pane stands it is unknown. A window maker or a test on a real leaf must say so.
- With both latches shut the free edge should bow 2 mm at most: 3.6 kN m² for the bed, 13.2 for the bath, of 14.6 in this tube. Aluminium conducts heat.
- **Way out if the glass cannot take it:** a third latch in the middle of the edge. Then no single open latch twists the leaf, but three must let go in a fire.

### Three latches, the glass-fibre frame and the rear door

Newest window design (branch `gate2/windows-door`): leaf 34 x 70 mm of glass fibre round foam, bending stiffness about 4 kN m² (its owner's figure), triple glass. **With two latches only the bed window's edge would be stiff enough, and twist would be worse than above. So three.**

| Factor 1.7 / 2.5 | Bed | Bath | Rear glass door, 760 x 1,930, 43 kg |
| --- | --- | --- | --- |
| Latch side in all | 1.4 / 1.8 kN | 1.4 / 1.9 | 2.1 |
| All shut: middle, each corner | 0.9 / 1.1, 0.3 | 0.9 / 1.2, 0.3 | 1.3, 0.4 |
| **One corner open: the middle one carries all** | **1.4 / 1.8** | **1.4 / 1.9** | **2.1** |
| One latch of 6.7 kN then holds | 4.9 / 3.7 times | 4.7 / 3.6 | 3.2 |
| Loose corner opens by | 3 / 4 mm | 9 / 11 | **59** |
| Middle one open: edge bows | 2 / 3 mm | 7 / 10 | **49** |

- **Any two of the three hold with more than the factor of 2 that SAF-08 asks.** Twist and glass are left out; the glass helps.
- **The rear door is too soft in this frame.** For 20 mm at most it needs about 12 kN m². **Answer: a stiffer leaf, not a fourth latch,** because every latch can jam. Two pultruded carbon strips, 8 x 7 mm, just under the sheet on each side (sizes from the window owner, whose reviewer found the first, wider glass strips do not fit beside the glass), give 15.7 kN m² (130 GPa, ASSUMED). With the short edges' load counted the loose corner opens 18 mm and the edge bows 11 (window study), for **about 0.7 kg in all.** The hinge upright gets the same, and three hinges, so that one open hinge is held too. Each latch must hold at least 6.7 kN.

**Two points from the window study's reviewer:**

- **One bar frees all latches, so one knock or jam reaches all.** The flap must block the bar while it is down, so that two things have to happen. Each latch gets its own cable, and **its own small pull at the latch that stays drawn,** because a two-stage latch may catch again, so that a jammed bar still leaves a way: three pulls.
- **Release with the window leaning on the latches.** The gas spring's 320 N act along the window and load the latches with only 43 N. By a rough model of a latch (ASSUMED) the bar needs about 50 N in calm air and 60 at 22 m/s, of 89 allowed. On the road it would be 100. **Must be measured, on the second position too.**

### Wind on each wall, as shares of the road rule's 1.48 kPa

| Opening | Outwards | Inwards |
| --- | --- | --- |
| Beds; bath, because it starts 0.5 m behind the lower body's front corner | **1.7**, upper 2.5 | 1.2 |
| Garden window, kitchen | **1.3** | 1.2 |
| Rear door | **1.4** | 1.2 |

ASSUMED: the first row as on the roof, the others from the US building code's wall values from memory, UNREAD. **At the rear not the road decides but the storm:** the wake pulls with perhaps 0.5, but 45 m/s against a parked house gives 1.6 at its corners, as much as 1.4 on the road. The 1.1 used so far is too low for all three.

### Which side the hinge

**The front edge, towards the truck.** Hinged at the rear, the wind gets behind a loose window and tears it open.

**A front-hinged window can still open on the road** if both latches let go. The gas spring pushes it out. At 55 mph the wind holds it at roughly 20°. **Below about 30 mph it stands wide open, 0.9 m out at 2.3 m height, towards traffic.** So both latches need a contact that shows "fully shut", with a warning in the cab, not only a check before leaving.

**Cost: the push bar sits at the rear half,** and the pillow is at the front end of the bed. The bed fire study must accept that reach, or the sleeper turns round.

### Which latch

| | **Car-type latches, one bar** (two counted) | One rod with two or three rollers | Rubber strip, pane pushed out | Two sliding bolts |
| --- | --- | --- | --- | --- |
| Weight, ASSUMED | about 1.2 kg | about 1.0 | 0.5 | 0.6 |
| Holds with one open | yes: 4.9 / 3.7 | **no: one rod works all** | one hold only | yes |
| Second catch if it slips | **built in**, about 8 mm further | none | none | none |
| Pulls the seals tight | **no: needs a hard pull by hand** | yes | – | no |
| One push opens | yes, a cable or rod to each | yes | pull strip, then push | two hands |
| Stays shut if | one latch or cable jams | the rod jams | rubber ages, freezes | either sticks |

**Chosen: two-stage latches as in truck and car doors,** each with its own cable or rod from the bar. [Sellers offer them with remote release for 1,500 lbf](https://www.mcmaster.com/products/rotary-latches/specifications-met~fmvss-no-206/) (6.7 kN, SOURCED; whether it is a working or a breaking load is unstated). The [US rule for car door latches](https://www.law.cornell.edu/cfr/text/49/571.206) asks 11 and 9 kN shut and 4.5 in the second position (SOURCED).

What this choice needs:

1. **Softer seals and a pull handle.** Three hollow seals at 180 N per metre in all (ASSUMED) need **360 N by hand** for the last millimetres, 390 at the bath. The window study counted 77. People would leave the window on the second catch, where it looks shut. TriMark names [20 to 25 lb of seal load, 50 at most](https://pdf.directindustry.com/pdf/trimark/050-0250-single-rotor-latch-linkage/15812-825391.html) (about 100, at most 220 N) for one of its latches (SOURCED).
2. **The second catch at about 8 mm, not at 100.** The bed fire study first wanted one at 100 mm and has dropped it (`bed-fire.md` on `gate3/bed-fire`). A window that flies 100 mm at speed hits the catch with 15 to 20 kN.
3. **The second catch is an extra, not a hold to count on.** At rest it holds 3.3 / 2.5 times the load. After a jump of 8 mm, stopped within 10 (ASSUMED), 1.8 / 1.4, and under 1 if the stop is springy.
4. **No bolt outside.** A forgotten one locks people in, and the window study had already left it out. The holds of SAF-08 are the latches themselves. What both share is the bar: the flap over it must keep it from moving on the road.
5. **In sleep:** a flap that is lifted first, and 50 to 70 N at the bar (bed fire study). The spring acts along the window and adds only 43 N at the latch side.
6. **In a fire, one jammed latch keeps this window shut.** So: separate cables, a try of every window at each arrival, the second window as the other way out.

**Still a gap:** above 18 m/s of wind against that side, 89 N no longer opens the window (window study). **Release under load, in frost and with ice must be measured;** no maker's figure for the release force was found.

## 2. Panels that move out over the roof edge

Four panels, three ways, from `panels-hinged.md` and `tray.yaml` on that branch. **W4** swings over on two pairs of arms, level. **L4** turns over like a book. **T4r** slides out on two trays of two.

### Weight: a stiff frame was missing

A Sunman panel needs a support every 153 mm (DEC-044). Held only at its corners or by rails, it needs 15 cross tubes and two long beams: **16 kg a panel**, against 6.5 counted. Hinged at five points and locked at five, about 11.

| Over six fixed panels | W4, swing over | L4, turn over | T4r, three rails | T4r, four rails |
| --- | --- | --- | --- | --- |
| As counted there (121 to 187) | 137 kg | 137 | 138 | 138 |
| Stiffer frames, more rail | +38 | +18 | +27 | +39 |
| **Together** | **175 kg** | **155** | **165** | **177** |
| On the hitch, as counted there | +28 | +28 | about +50 | more |
| Panels working when in | 6 | 2 | 5 | 5 |
| Power a year, in for wind only | +46 to 64% | +27 to 63% | +41 to 63%, less the rails' shade | the same |
| Power a year, in on all workdays too | **+17 to 22%** | **-21 to -32%** | +5 to 10%, less the shade | the same |

Power from `panels-hinged.md`, not checked here. The rails' shade, perhaps one to two panels' worth, could eat the tray's whole gain on workdays.

### In, on the road

Each moving panel pulls with 5.7 / 8.3 kN.

| | W4 | L4 | T4r, four rails |
| --- | --- | --- | --- |
| Held by | four corner locks on posts 0.25 m high | five hinges on one edge, five locks on the other | rails all along; locks only against sliding |
| Worst hold with one open | 2.8 / 4.2 kN | **1.3 / 1.9** | 4.0 / 5.8, one rail foot of two open |
| M8 inserts there for a factor of 2.0 | 2 / 3 | 1 / 2 | 3 / 4 |
| Air | **open gap of 0.25 m under a second layer** | flat, 25 to 35 mm | low, over the fixed ones |

One M8 insert in the shell: 3 kN, ASSUMED and untested. The arms of W4 cannot be the road lock: folded they lie at 25° and swing free. **Every moving panel also needs the second hold of DEC-044 on itself,** wires over the panel in case the glue lets go. Nobody has drawn that.

### Out, in a gust

Push factor 1.2 as in that study, 2.0 for harder wind at the wall top. Worst part, kN:

| Gust | | W4, arm | L4, arm | T4r three rails, at the roof edge | T4r four rails |
| --- | --- | --- | --- | --- | --- |
| 10 m/s | whole | 1.1 / 1.4 | 0.6 / 0.7 | 1.0 / 1.2 | 0.5 / 0.7 |
| 15 m/s | whole | 1.7 / 2.5 | 0.9 / 1.3 | 1.5 / 2.1 | 0.8 / 1.2 |
| 22 m/s, stuck out | whole | 3.0 / 4.6 | 1.5 / 2.3 | 2.6 / 3.9 | 1.4 / 2.2 |
| | **one part broken** | **4.8 / 7.4** | **2.5 / 3.8** | **4.1 / 6.2** | **2.4 / 3.6** |

- **W4 is the worst lever:** at 25° the two arms of a pair are only 127 mm apart square to their pull. Feet 0.45 m apart instead of 0.30 would cut the force by a third. If the drive holds one arm only, that arm's foot also takes a bending moment, not sized.
- **When something breaks:** W4 loses its level and swings down the wall, within reach of people. L4 drops against the wall or flips. T4r tilts and stays in its rails (judgement).

### From which gust in

The empty house without straps must keep the 1.5 of SAF-17 against tipping, panels out:

| | Bare house tips at 23.9 m/s (panel study) | at 22 (SAF-17) |
| --- | --- | --- |
| Trays | 17.2 / 16.1 | 15.9 / **14.8** |
| W4, L4 | 17.6 / 16.6 | 16.2 / 15.3 |

- **All in and locked by 14 m/s. They start at 10, all at once.** A squall can go from 10 to 20 m/s in a few minutes. A panel stuck out above 14 is a reason to leave.
- **Nobody home: in.** SAF-17 asks 2.0 at 45 m/s for panels open with nobody there. The worst part would see 5 to 17 kN; no version comes near it. A house that reads the forecast by itself does not meet the rule as written.

### Recommendation

**Keep six fixed panels and draw nothing that moves now.** Reasons: 155 to 177 kg in a house that is short of weight already; +17 to 22% a year at best under SAF-17 as written; and a new way to drop a panel on someone.

**What would change this:** a rule that lets panels stay out in calm, forecast weather with nobody home (requirements), or a much lighter stiff panel. Then T4r with four rails and its shade counted, against W4 with wider feet and a second catch.

## Checks

- Sums: `sim/holds/results.csv`, `tests/test_holds.py`. Forces out at 22 m/s use the panel study's own formula, so their agreement is no second proof.
- **Review:** a separate reviewer found 12 faults, all acted on. The worst: an outside bolt that could lock people in; a frame check that left out twist (22 mm instead of 7); the tray praised as lightest when it is not; the case "nobody home" missing from the power. They recomputed the wind, window and panel forces and found them right. A second reviewer checked "Three latches" and "Wind on each wall" and found the sums right; the code values stay unread, and the new strips still need a review.

## Not covered

- Windows: rust, wear, cable length, whether sold windows take such latches, rear glass door and front door on the road.
- Panels: drive, cable, lightning, snow, the feet's place beside the wires of DEC-044, what the roof edge itself carries, shaking of a raised panel at speed.
