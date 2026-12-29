# What holds the dosing machine

2026-12-28, DEC-089. Drawn and calculated, nothing built.

**The dosing machine is now fixed to floor and wall, on the road and when parked, by a holder that stays on.** In house draft 12 it hung in the air when parked: its platform was a line in the weight list and was never drawn, and the clash check cannot see a part that touches nothing. The web demo showed the same.

![The machine in its holder, holder in orange](dosing-held-walkway.png)

![The holder alone](dosing-holder-alone.png)

## How the force goes

1. **Down:** four steel arms under the 10 mm steel plates of the machine's wheels.
2. **Up, sideways and along the house:** eight tongues in the open ends of the machine's four base tubes. Nothing is drilled or changed on the machine.
3. **Arms and tongues sit on two hollow steel bars,** one at each end. Each bar ends in a closed shoe on the sun-side wall and on a leg at the walkway.
4. **Four M8 screws hold each shoe and each foot.** A sheet between the legs braces them and keeps feet off the pipes.

`python cad/route/dosing_hold_fit.py` follows this chain piece by piece and stops when a part hangs in the air. It is new and is run by the tests.

## Strength

Loads of SAF-08: 3 g up or down, 0.8 g forward, 0.5 g rearward or sideways, each alone, and all together at 60%. Factor 1.5. **Any one arm, tongue, rod, sheet corner or screw open.** SIMULATED with book values for the steel (ASSUMED), checked by hand sums.

| What | Most | Limit | Used |
| --- | --- | --- | --- |
| End bars | 180 N/mm² | 235 | 77% |
| Legs | 195 N/mm² | 235 | 83% |
| Leg's plate at a knee screw | 207 N/mm² | 235 | 88% |
| Arms | 121 N/mm² | 235 | 51% |
| Tongues' plates, steel S355 | 240 N/mm² | 355 | 68% |
| Hardest weld (arm to bar) | 163 N/mm² | 235 | 69% |
| Hardest knee screw | 4,186 N | 9,882 | 42% |
| Hardest wall screw, limit still to be confirmed | 1,455 N | 2,400 | 61% |
| A wheel sinks | 0.6 mm | 3 | 20% |

**The machine's base tubes** (`sim/dosing-hold/tube_pair.py`), with the holes and sleeves of its wheel screws, book yield 205 N/mm²:

| Mesh, mm | Caster sleeves | Worst, N/mm² | Of yield |
| --- | --- | --- | --- |
| 1.0 | welded in | 149 | 72% |
| 1.5 | left out | 155 | 76% |
| 1.5 | welded in | 150 | 73% |
| 2.5 | welded in | 153 | 75% |

Right at the rims of the holes, without sleeves, the model gives up to 156 (76%).

**Floor:** a foot pulls with 3.1 kN as the sum of its four screws, plate pressing on the floor counted. The floor drawing has 2.51. With the new number its rules still hold (6.3 kN for two near pulls, 7.3 with all neighbours).

## Weight

| Part | kg |
| --- | --- |
| Two end bars | 3.37 |
| Eight tongues | 2.47 |
| Four arms under the wheel plates | 1.60 |
| Two legs | 2.43 |
| Two foot plates | 0.95 |
| Shoes on the wall | 0.92 |
| Plates and bushes in the wall; those in the floor are the shell's | 2.58 |
| Screw drive of the bars; now two rods | 0.58 |
| Diagonal between the legs; now a sheet | 0.94 |
| Screws, nuts and sleeves | 0.52 |
| Leak tray with its two rails | 1.33 |
| Bracket of the drain valve and sleeve on the return pipe | 0.11 |
| Strips and shims on the tongues, not drawn | 0.05 |
| **Together, 20 in the weight list** | **17.9** |

CALCULATED from the drawing; strips and shims ASSUMED.

## Leak tray, drain valve, return pipe

Added after the garden looked at the holder. Hand sums: `sim/dosing-hold/small_parts.py`.

![Under the machine, sheet and can left out: tray, its rails, the valve's bracket](dosing-tray.png)

- **Leak tray:** 830 x 393 x 25 mm, aluminium 1 mm, coated inside against acid, no holes. It holds 7.8 L level and 5.4 with the house 1° off along its length; the largest bottle is 4.5.
- **It begins at y 257, not at 75 as the garden proposed:** the drawn wheel cover fills that room up to y 252, z 172. A strip on the cover leads drops over its edge into the tray. **A thin bead round the rest of the cover is still to be agreed with the shell.**
- **Two rails carry it.** Each hooks onto the wheel cover under a glued keeper and hangs in front from the sheet on one M6 screw. With one bottle in it the tray's floor sags up to 8 mm between the rails; 16 are free over the can. To take it out: can out, two screws, tray and rails come forward together.
- **On the road the tray travels empty.**
- **Drain valve:** a bracket under the sheet's lower lip with a strap over the valve. The hose hangs between valve and coupling, 19 cm apart.
- **Return pipe 3532:** the shoe's upper corner is cut 3 x 3 mm and the pipe has a 1 mm sleeve. **1.3 mm are free between sleeve and shoe,** 1.0 before with a bare pipe. If they touch, the sleeve wears, not the pipe. A look at it once a year belongs in the handbook.

## Welds, screws, fitting

- **Welds, throat in mm:** tongues through both walls of the bar 2; block between a tongue's plates 2, none at its inner end, where the first sleeve stands; arm's head along both edges of the bar 2, **none across the stem, because the wheel's plate sits there;** knee sleeves into both walls 2; cap 1; ring of the shoe 2, above, below and toward the machine; rib to the leg's plate 2 on both sides; leg to foot 3, on the inner side of the plate and both sides of the rib. **Bevelled and ground flush** on the outer face of the bars.
- **Screws:** stainless A2-70. Nuts that lock by themselves. Wall and floor screws with thread lock and a paint mark. The two inner screws of each shoe sit behind the machine and are set before it goes in.
- **Fitting:**
  1. Shoes on the wall. Bars onto the machine in the open.
  2. A table at the wheels' height reaches from the walkway to the wheel cover; a 2.5 mm strip lies on the cover. The machine rolls in and the bars slide into the shoes, whose mouths open by 2 mm. Rods in.
  3. Wheels turned to where they are drawn. **Only then the legs,** set against the bars from the walkway: past standing legs there would be no room for bars and wheels.
  4. Feet and knees screwed, table lowered and pulled out, sheet on.
- **Taking out:** the same backwards. The table takes the weight before the legs come off.
- **Shims above and below the tongues** are steel and are chosen on the real machine, so that no more than 0.1 mm stays open. Otherwise the machine lifts and lands again on hard bumps.

## Read by a separate reader

It read the first version and found the way to floor and wall complete, but nine faults. Worked in: no more notch in the bars at their most loaded place; leg's plate 5 instead of 4 mm with its rib up to the top; four knee screws instead of three, sleeves welded; welds sized; floor pull counted by screws; tongues that bend one plate at a time, with a block between them; tube with its real holes; a way to fit and remove it.

**Its second look:** nothing in the way of the force exceeds its limit by its own sums. Worked in after it: no weld where a wheel's plate sits, legs fitted last, steel shims in place of plastic, shoe's weld counted in both directions, missing welds listed, rib clear of the foot plate's edge. The two wheel rests of the first version went out, because nothing needs them. These last mends are read by their author only.

## Not shown

- **The machine's own frame on the road.** Its papers have no road load case.
- **Long life and shaking.** All sums are for single hard blows.
- **The wall's 2.4 kN a screw** comes from another plate size; the shell's owner still has to confirm it for this plate.
- **The tools** for getting the machine to its height: a table that can be lowered, and a strip. Not designed.
- **Leak tray and valve's bracket** came after the separate reader and are checked by their author and the fit check only.
- **Fit of the tongues in real tubes:** weld seams inside a tube could be in the way. Measure before making them.

## For the whole-house drawing

- `models/dosing_hold.py` gives the same parts for road and parked, at one height (`raised: 0`).
- `dosing_hold.work(keep, parts)` takes the room of plates, bushes and screws out of the shell. Call it after `shell_points.work`, with the shell's parts and this group's.
- Tried in a copy of draft 12: no overlaps of the holder's 132 pieces with anything in the house, on the road or parked (610 close pairs each).
