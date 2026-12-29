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
| Hardest wall screw, confirmed by the shell for this holder | 1,455 N | 1,500 | 97% |
| Hardest floor screw, confirmed by the shell | 2,482 N | 2,600 | 95% |
| A foot, sum of its four screws, confirmed by the shell | 3,054 N | 3,100 | 99% |
| A wheel sinks | 0.6 mm | 3 | 20% |

**The machine's base tubes** (`sim/dosing-hold/tube_pair.py`), with the holes and sleeves of its wheel screws, book yield 205 N/mm²:

| Mesh, mm | Caster sleeves | Worst, N/mm² | Of yield |
| --- | --- | --- | --- |
| 1.0 | welded in | 149 | 72% |
| 1.5 | left out | 155 | 76% |
| 1.5 | welded in | 150 | 73% |
| 2.5 | welded in | 153 | 75% |

Right at the rims of the holes, without sleeves, the model gives up to 156 (76%).

**Floor:** a foot pulls with 3.1 kN as the sum of its four screws, plate pressing on the floor counted. The shell said yes on 2026-12-28 (`reports/gate-3/shell-open-points.md`, section 4c, branch gate3/shell-open-points) on two conditions: wall plates 250 x 340 x 5 mm, drawn so here, and **6 mm instead of 4 for the floor plate under the rear foot.** That is in the shell's files, not in this branch. **Nothing is left over at the feet:** with a floor softer or stiffer than assumed the separate reader found 2.95 to 3.39 kN, so the shell is asked for 3.4.

## Weight

| Part | kg |
| --- | --- |
| Two end bars | 3.37 |
| Eight tongues | 2.47 |
| Four arms under the wheel plates | 1.60 |
| Two legs | 2.43 |
| Two foot plates | 0.95 |
| Shoes on the wall | 0.93 |
| Plates and bushes in the wall; those in the floor are the shell's | 2.38 |
| Screw drive of the bars; now two rods | 0.58 |
| Diagonal between the legs; now a sheet | 0.94 |
| Screws, nuts and sleeves | 0.52 |
| Leak tray with its two rails | 1.45 |
| Liner and leak tape of the tray | 0.28 |
| Second hose round the drain with plug and star | 0.08 |
| Bracket of the drain valve and sleeve on the return pipe | 0.11 |
| Strips and shims on the tongues, not drawn | 0.05 |
| **Together, 20 in the weight list** | **18.2** |

CALCULATED from the drawing; strips and shims ASSUMED.

## Leak tray, drain valve, return pipe

Added after the garden looked at the holder. Hand sums: `sim/dosing-hold/small_parts.py`.

![Under the machine, sheet and can left out: tray, its rails, the valve's bracket](dosing-tray.png)

**No acid goes aboard until leak tape and second hose are in and tried** (garden, section 7 of [its page](garden-draft12.md)).

- **What the tray can hold:** 880 x 393 x 25 mm, aluminium 1 mm, coated inside, no holes. 8.2 L level, 5.6 with the house 1° off along its length. That covers the largest bottle, 4.5 L. **It does not catch the 19 L of the mixing tank, nor a torn drain hose** (16 to 26 L at 7.5 L a minute).
- **So a leak has to stop itself:** there is room for a leak tape round the tray and along its middle, 12 mm wide. Wet at 0.5 L and shut 15 seconds later (both ASSUMED), 2.4 L reach the tray. Wiring designs the circuit; it cuts the machine's 24 V and the drain valve.
- **Second hose** round the upper part of the drain, closed above, open over the tray, because that part hangs outside it.
- **Polyethylene sheet in the tray,** so that a scratch does not let acid reach the aluminium. Its soft flap reaches out under the machine's outlets, x 3,205 to 3,250. The tray itself cannot: it has to come out between the legs.
- **It begins at y 257, not at 75 as the garden proposed:** the drawn wheel cover fills that room up to y 252, z 172. An aluminium strip glued on the cover leads drops over its edge; its joints beside the two hooks are sealed. **The shell says yes, glued only: no screw or hole in the cover,** skin sanded, epoxy, each keeper on 40 x 40 mm of glue or more. **They carry the tray only; nobody stands or sets the machine down on them.** A bead 5 mm high along the cover's other edges, open only toward the tray, keeps water from running off elsewhere. The bead is not drawn.
- **Two rails carry it.** Each hooks onto the wheel cover under a glued keeper and hangs in front from the sheet on one M6 screw. Two blocks under the tray grip one rail, so it cannot slide along the house.
- **Room over the can: 16 mm, at the rails only 4.** With one bottle in it the tray's floor sags 7. The rails stand beside the can's screw lid; that lid may stand up at most 4 mm.
- **Taking it out:** uncouple the drain hose and tie it aside; take off drip cup and funnel; can out; two screws; tray and rails come forward together.
- **On the road the tray travels empty.**
- **Drain valve:** a bracket under the sheet's lower lip with a strap over the valve. The hose hangs between valve and coupling, 19 cm apart.
- **Return pipe 3532:** the shoe's upper corner is cut 3 x 3 mm and the pipe has a 1 mm sleeve. **1.3 mm are free between sleeve and shoe,** 1.0 before with a bare pipe. If they touch, the sleeve wears, not the pipe. A look at it once a year belongs in the handbook.

## Welds, screws, fitting

- **Welds, throat in mm:** tongues through both walls of the bar 2; block between a tongue's plates 2, none at its inner end, where the first sleeve stands; arm's head along both edges of the bar 2, **none across the stem, because the wheel's plate sits there;** knee sleeves into both walls 2; cap 1; ring of the shoe 2, above, below and toward the machine; rib to the leg's plate 2 on both sides; leg to foot 3, on the inner side of the plate and both sides of the rib. **Bevelled and ground flush** on the outer face of the bars.
- **Screws:** stainless A2-70. Nuts that lock by themselves. Wall and floor screws with thread lock and a paint mark. The two inner screws of each shoe sit behind the machine and are set before it goes in.
- **Fitting:**
  1. Shoes on the wall. Bars onto the machine in the open.
  2. A table at the wheels' height reaches from the walkway to the wheel cover; a 2.5 mm strip lies on the cover. The machine rolls in and the bars slide into the shoes, whose mouths open by 2 mm below and toward the machine. Where the drip strip lies on the cover, the roll-in strip is 1.5 mm thick. Rods in.
  3. Wheels turned to where they are drawn. **Only then the legs,** set against the bars from the walkway: past standing legs there would be no room for bars and wheels.
  4. Feet and knees screwed, table lowered and pulled out, sheet on.
- **Taking out:** can, leak tray and the drain hose with its valve first, because the sheet carries them. Then the same backwards. The table takes the weight before the legs come off.
- **Shims above and below the tongues** are steel and are chosen on the real machine, so that no more than 0.1 mm stays open. Otherwise the machine lifts and lands again on hard bumps.

## Read by a separate reader

It read the first version and found the way to floor and wall complete, but nine faults. Worked in: no more notch in the bars at their most loaded place; leg's plate 5 instead of 4 mm with its rib up to the top; four knee screws instead of three, sleeves welded; welds sized; floor pull counted by screws; tongues that bend one plate at a time, with a block between them; tube with its real holes; a way to fit and remove it.

**Its second look:** nothing in the way of the force exceeds its limit by its own sums. Worked in after it: no weld where a wheel's plate sits, legs fitted last, steel shims in place of plastic, shoe's weld counted in both directions, missing welds listed, rib clear of the foot plate's edge. The two wheel rests of the first version went out, because nothing needs them. 

**Its third look,** at leak tray, valve's bracket, shoe's cut and wall plates: no load over its limit. Worked in: tray longer, blocks against sliding, rail clear of the can's lid, no widened mouth where the shoe's corner is cut (it would have broken through), honest steps for taking the tray out. **Not looked at again since: these mends, the second hose, sheet, flap and room for the tape.**

## Not shown

- **The machine's own frame on the road.** Its papers have no road load case.
- **Long life and shaking.** All sums are for single hard blows.
- **Holding power of foam and inserts:** the shell's limits are simulated; its pull test is planned.
- **The tools** for getting the machine to its height: a table that can be lowered, and a strip. Not designed.
- **Leak tape, its circuit and the hoses' real sizes.**
- **Fit of the tongues in real tubes:** weld seams inside a tube could be in the way. Measure before making them.

## For the whole-house drawing

- `models/dosing_hold.py` gives the same parts for road and parked, at one height (`raised: 0`).
- `dosing_hold.work(keep, parts)` takes the room of plates, bushes and screws out of the shell. Call it after `shell_points.work`, with the shell's parts and this group's.
- Tried in a copy of draft 12: no overlaps of the holder's 139 pieces with anything in the house, on the road or parked (816 close pairs each).
