# The dosing machine's rejected water gets its own can

2026-12-25, [DEC-057](../../decisions/DEC-057.md), provisional. `python garden/acid/reject_can.py`. Acid SIMULATED with the machine's own unchanged program, 296 runs with 32 faults; the can CALCULATED. Nothing built or tried, no chemical-safety expert has read it.

**Result: nothing from the dosing machine runs straight into the dirty tank any more.** Its drain hose ends in a closed can with baking soda. A person empties the can by a hand valve, and only when a strip shows pH 7 or more. The machine itself stays unchanged.

**Why:** acid in old dirty water can release hydrogen sulfide, a deadly gas ([plumbing's page](../gate-2/dryer-water-and-acid.md)).

## How much acid can come

| Case | Acid left over, of the bottle's 1 L | Water at one go |
| --- | --- | --- |
| No fault | None; pH 5.4 or more | up to 3 L |
| Bottle ten times too strong | 35 mL's worth of our acid | 22 L |
| **Fine acid pump stuck on, and a person presses OK again and again** | **All of it, up to half in one go, partly at pH 1** | 23 L |
| **Main acid pump stuck on, and a person presses OK** | **Nearly all, 0.93 L, in one go, pH 1.4** | **26 L** |
| Power cut in a large batch (machine's own limit) | None | **33 L** |

The machine's simulator forgets acid that is pumped while nothing flows. We let it reach the mixing tank, the careful reading; a separate reader found this gap. In very soft water such acid did not come out in the simulated day: **after an acid alarm it can still sit in the machine.**

So the can must take 33 L at any time, and the soda must match the whole bottle.

## The can

- **50 L inside.** At **15 L** a float switch cuts the feed pump P-501 by wire: no new batch begins, 35 L are free.
- **At 46 L a second float cuts the machine's 24 V,** because its own pumps can go on emptying it after the feed has stopped. An overflow above that ends in the floor tray with the leak sensor, never in the dirty tank.
- **The hand valve closes by itself** when it is let go. **A switch on it cuts the machine's 24 V while it is not shut,** so nothing can run through it unseen.
- **120 g of baking soda, dissolved in 1 L of water, after every emptying.** The whole bottle needs 84 g. About 15 kg a year.
- **Air pipe to the outside,** wide, falling all the way, with a screen, away from the climate units' air inlets. The whole bottle gives off up to 24 L of carbon dioxide; if ice blocks the pipe, the lid must lift before the can bulges.
- **The hose ends above the highest water,** never in it. Can and pipes of polyethylene, nothing of metal.
- **It is never lifted:** full it weighs about 55 kg. Valve, then plumbing's trap, then the dirty tank. The garden tray joins below the valve and keeps its own way out.
- **Place, for layout to decide:** under the sun bench, x 4,300 to 4,660, **y 690 to 1,100, about 505 high** with 100 for valve and trap below it. The trap needs 150, so the can has a groove in its underside, 130 wide and 50 high, along y; the 3 L it takes are won back by 25 mm more height. That bench would be 60 mm longer to the door side and 55 higher; the strip y 600 to 680 stays free for the dosing machine's rear foot. The machine pumps its rejects up (about 1.4 bar by its simulator). On the road the can is empty.
- **Label:** "Rejected plant food. May hold acid. Baking soda first. Empty only when a strip shows pH 7 or more. Never add acid, chlorine or vinegar. Acid in a drain or dirty tank: everybody out, doors open, call from outside, say: possible hydrogen sulfide."

**Emptying, every three days, about ten minutes:**

1. **Machine off.** Goggles and gloves on. Window open or fan on, lid open, wait until nothing foams, face not over the opening.
2. **Stir first,** then dip a clear cup and test it with a strip for pH 5 to 9. Acid can lie in layers.
3. **Under 7:** add 120 g, dissolved, slowly. Stir, leave the lid open, stir and test again after an hour. **Still between 6 and 7: only stir and wait,** the gas has to leave. Do not add more and more soda. Just after a whole bottle of acid the water stands near 6 and rises to 7 by itself (CALCULATED).
4. **7 or more:** look whether the dirty tank has room, hold the valve open until the can is empty, let go.
5. Fresh soda in, lid shut, machine on. Write down the date.

- **After any acid alarm, and before every new bottle of acid:** test, empty and put in fresh soda, because 120 g are enough for one bottle only.
- **Before cleaning** (about 40 L) empty it, and put in fresh soda. The cleaner can bleach the strips, so test before it, not after. At 15 L the feed stops: empty again and go on. The same for each measuring of new water (27 L).
- **Once a month** rinse it with water against slime, never with chlorine.

**Rules:** no soda in the house, no feeding. No can, no acid aboard. Only 1 N acid.

## Other ways

| Way | Why not |
| --- | --- |
| Back into the loops, thinned | Wrong mix; water from cleaning holds peroxide |
| A bed of limestone in the hose | A crust of gypsum can stop it, and nobody sees that |
| A pH probe that opens the valve by itself | One wrong probe sends acid into the tank |
| Straight into the dirty tank with soda there | Nobody can tell how much is left, and the gas is made in that very tank |

## Not shown

- **The valve that closes by itself:** plumbing found no plastic one with a spring in one search, and metal is no choice for acid. A separate spring on a plastic valve's handle is the likely way.
- That a person really tests each time. With soda in the can even a skipped strip normally sends no acid; a skipped strip **and** forgotten soda after a fault does.
- That soda and a sudden stream of acid mix well without stirring.
- Floats, valve and its switch are on no drawing or wiring plan yet. Nor is the can's fixing: about 55 kg when parked, 3 kg on the road.
- **Checked** by a separate reader, nine findings, four serious, all worked in; the corrections were not read again.
