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
| Hardest wall screw, confirmed by the shell for this holder | 1,455 N | 1,600 | 91% |
| Hardest floor screw, confirmed by the shell | 2,482 N | 2,900 | 86% |
| A foot, sum of its four screws, confirmed by the shell | 3,054 N | 3,400 | 90% |
| A wheel sinks | 0.6 mm | 3 | 20% |

**The machine's base tubes** (`sim/dosing-hold/tube_pair.py`), with the holes and sleeves of its wheel screws, book yield 205 N/mm²:

| Mesh, mm | Caster sleeves | Worst, N/mm² | Of yield |
| --- | --- | --- | --- |
| 1.0 | welded in | 149 | 72% |
| 1.5 | left out | 155 | 76% |
| 1.5 | welded in | 150 | 73% |
| 2.5 | welded in | 153 | 75% |

Right at the rims of the holes, without sleeves, the model gives up to 156 (76%).

**Floor:** a foot pulls with 3.1 kN as the sum of its four screws, plate pressing on the floor counted. The shell said yes on 2026-12-28 (`reports/gate-3/shell-open-points.md`, section 4c, branch gate3/shell-open-points) on two conditions: wall plates 250 x 340 x 5 mm, drawn so here, and **6 mm instead of 4 for the floor plate under the rear foot.** That is in the shell's files, not in this branch. With a floor softer or stiffer than assumed the separate reader found 2.95 to 3.39 kN at a foot, so the shell looked at 3.4 and said yes, with that 6 mm plate.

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
| Second hoses round the drain with boot, plug, stars and bead | 0.13 |
| Bracket of the drain valve and sleeve on the return pipe | 0.11 |
| Strips and shims on the tongues, not drawn | 0.05 |
| **Together, 20 in the weight list** | **18.2** |

CALCULATED from the drawing; strips and shims ASSUMED.

## Leak tray, drain valve, return pipe

Added after the garden looked at the holder. Hand sums: `sim/dosing-hold/small_parts.py`.

![Under the machine, sheet and can left out: tray, its rails, the valve's bracket, the trough](dosing-tray.png)

**No acid goes aboard until the leak tape, both second hoses and the boot are in and tried** (garden, section 7 of [its page](garden-draft12.md)).

- **What the tray can hold:** 880 x 393 x 25 mm, aluminium 1 mm, coated inside, no holes. 8.2 L level, 5.6 with the house 1° off along its length. That covers the largest bottle, 4.5 L. **It does not catch the 19 L of the mixing tank, nor a torn drain hose** (16 to 26 L, worst 33, at 7.5 L a minute).
- **So a leak has to stop itself:** there is room for a leak tape round the tray and along its middle, 12 mm wide. Wet at 0.5 L and shut 15 seconds later (both ASSUMED), 2.4 L reach the tray. Wiring designs the circuit; it cuts the machine's 24 V and the drain valve.
- **Second hoses** round both parts of the drain that hang outside the tray, each open over the tray. The upper one begins in a rubber boot over the machine's outlet and the elbow, held by two hose clamps (not drawn). The lower one is closed over the coupling: a tear fills it, and the water runs back into the tray. One more hose clamp holds the lower one (not drawn). 
- **Trough under the coupling,** 440 x 77 x 90 mm, polyethylene, in place of the drip cup of 0.1 L. The coupling (z 99) sits lower than the tray (z 146), so its water cannot run there. The coupling closes both ends by itself; if that fails, 7.5 L a minute run out. Tape's unit 3 s and valve 10 s (ASSUMED): 1.6 L; in 15 s 1.9. **The trough holds 2.8 L level and 2.7 with the house 1° off both ways.** A ledge welded to the can leads what runs down the can into it. It slides out to the walkway under the coupling; two thumb screws hold it to the can. **The leak tape needs a branch in the trough, with a plug that counts as wet when it is pulled.** Its front wall stands higher before the coupling, up to z 168, against splashes and feet. A stream that sprays far along the house could still miss it: try with water (PT-76). Sponge it out before pulling it when it holds water. 0.3 kg, booked with the garden's pipes, not with the mount.
- **Polyethylene sheet in the tray,** so that a scratch does not let acid reach the aluminium. Its soft flap reaches out under the machine's outlets, x 3,205 to 3,250. The tray itself cannot: it has to come out between the legs.
- **It begins at y 257, not at 75 as the garden proposed:** the drawn wheel cover fills that room up to y 252, z 172. An aluminium strip glued on the cover leads drops over its edge, x 3,255 to 4,125. In front of it, x 3,205 to 3,255, a bead of sealant leads water along to the strip. The joints beside the two hooks are sealed; that seal is cut when the tray comes out and set anew. **The shell says yes, glued only: no screw or hole in the cover,** skin sanded, epoxy, each keeper on 40 x 40 mm of glue or more. **They carry the tray only; nobody stands or sets the machine down on them.** A bead 5 mm high along the cover's other edges, open only toward the tray, keeps water from running off elsewhere. The bead is not drawn.
- **Two rails carry it.** Each hooks onto the wheel cover under a glued keeper and hangs in front from the sheet on one M6 screw. Two blocks under the tray grip one rail, so it cannot slide along the house.
- **Room over the can: 16 mm, at the rails only 4.** With one bottle in it the tray's floor sags 7. The rails stand beside the can's screw lid; that lid may stand up at most 4 mm.
- **Taking it out:** uncouple the drain hose and tie it aside; slide out the trough, take off the funnel; can out; cut the seal at the hooks; two screws; tray and rails come forward together. The soft flap folds at the front leg. **Going back in, look that it lies flat again under the outlets,** then seal the hooks.
- **On the road the tray travels empty.**
- **Drain valve:** a bracket under the sheet's lower lip with a strap over the valve. The hose hangs between valve and coupling, 19 cm apart.
- **Return pipe 3532:** the shoe's upper corner is cut 3 x 3 mm and the pipe has a 1 mm sleeve. **1.3 mm are free between sleeve and shoe,** 1.0 before with a bare pipe. If they touch, the sleeve wears, not the pipe. A look at it once a year belongs in the handbook.

## Welds, screws, fitting

- **Welds, throat in mm:** tongues through both walls of the bar 2; block between a tongue's plates 2, none at its inner end, where the first sleeve stands; arm's head along both edges of the bar 2, **none across the stem, because the wheel's plate sits there;** knee sleeves into both walls 2; cap 1; ring of the shoe 2, above, below and toward the machine; rib to the leg's plate 2 on both sides; leg to foot 3, on the inner side of the plate and both sides of the rib. **Bevelled and ground flush** on the outer face of the bars.
- **Screws:** stainless A2-70. Nuts that lock by themselves. Wall and floor screws with thread lock and a paint mark. The two inner screws of each shoe sit behind the machine and are set before it goes in.
- **Fitting:**
  1. Shoes on the wall. Bars onto the machine in the open.
  2. A table at the wheels' height reaches from the walkway to the wheel cover; aluminium strips, 2.5 mm, lie on the cover. The bead of sealant comes after the machine is in, and off before it rolls out. The machine rolls in and the bars slide into the shoes, whose mouths open by 2 mm below and toward the machine. **Condition of the shell: under each wheel an aluminium strip at least 80 mm wide and 1.5 thick,** 120 wide here (x 3,241 to 3,361 and 3,986 to 4,107), because the wheels turn from x 3,321 to 3,281 and from 4,026 to 4,067. **It is needed whenever the machine rolls over the wheel cover, in or out.** Where it crosses the drip strip it is exactly 1.5 thick, because only 3 mm are free there. Rods in.
  3. Wheels turned to where they are drawn. **Only then the legs,** set against the bars from the walkway: past standing legs there would be no room for bars and wheels.
  4. Feet and knees screwed, table lowered and pulled out, sheet on.
- **Taking out:** can, leak tray and the drain hose with its valve first, because the sheet carries them. Then the same backwards. The table takes the weight before the legs come off.
- **Shims above and below the tongues** are steel and are chosen on the real machine, so that no more than 0.1 mm stays open. Otherwise the machine lifts and lands again on hard bumps.

## Read by a separate reader

It read the first version and found the way to floor and wall complete, but nine faults. Worked in: no more notch in the bars at their most loaded place; leg's plate 5 instead of 4 mm with its rib up to the top; four knee screws instead of three, sleeves welded; welds sized; floor pull counted by screws; tongues that bend one plate at a time, with a block between them; tube with its real holes; a way to fit and remove it.

**Its second look:** nothing in the way of the force exceeds its limit by its own sums. Worked in after it: no weld where a wheel's plate sits, legs fitted last, steel shims in place of plastic, shoe's weld counted in both directions, missing welds listed, rib clear of the foot plate's edge. The two wheel rests of the first version went out, because nothing needs them. 

**Its third look,** at leak tray, valve's bracket, shoe's cut and wall plates: no load over its limit. Worked in: tray longer, blocks against sliding, rail clear of the can's lid, no widened mouth where the shoe's corner is cut (it would have broken through), honest steps for taking the tray out. 

**Its fourth look,** at those mends and the leak protection: nothing over its limit, but a tear near either end of the drain missed the tray. Worked in: boot, lower second hose, bead of sealant, wider strips under the wheels, seals in the steps. It then confirmed that the gaps are closed on paper, except at the coupling, which has its trough since. **To try with water on a mock-up:** whether the spill from the lower hose stays inside the tray beside the valve's bracket, whether the boot fits the real outlet (38 mm in one model of the machine, 35 in the lighter one), and how the stiffer double hose handles at the coupling.

## Not shown

- **The machine's own frame on the road.** Its papers have no road load case.
- **Long life and shaking.** All sums are for single hard blows.
- **Holding power of foam and inserts:** the shell's limits are simulated; its pull test is planned.
- **The tools** for getting the machine to its height: a table that can be lowered, and a strip. Not designed.
- **Leak tape, its circuit, its branch into the trough, hose clamps, and the hoses' real sizes.**
- **Fit of the tongues in real tubes:** weld seams inside a tube could be in the way. Measure before making them.

## For the whole-house drawing

- `models/dosing_hold.py` gives the same parts for road and parked, at one height (`raised: 0`).
- `dosing_hold.work(keep, parts)` takes the room of plates, bushes and screws out of the shell. Call it after `shell_points.work`, with the shell's parts and this group's.
- Tried in a copy of draft 12: no overlaps of the holder's 143 pieces with anything in the house, on the road or parked (836 close pairs each).
