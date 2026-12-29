# First build plan

> **DRAFT, FOR READING ONLY. BUILDING FROM THIS IS FORBIDDEN.** The house exists only on paper. No drawing is released, no licensed person has read the design, and nothing here has been built or tested. Nothing on this page is called safe, certified or road legal.

**Question:** in what order would the house be built, with which jigs, tools, skills and hours, who must be licensed, where does somebody else look, and what might it cost?

**Answer:** in 84 steps on 11 pages, for the shorter gooseneck the owner chose on 2026-12-25. About **3,300 hours of work**, of which 740 by paid professionals (builders alone about 2,600, range 1,400 to 4,550). With two people at full time and one or two helpers on about 15 days, **about 20 months** (15 to 30). **All bills together about $458,000** (8 of 10 draws between $342,000 and $604,000; [why, and what would be cheaper](why-it-costs.md); [what to do first with real money](first-money.md)), without the builders' own time, a truck, land, or this design work. The build still has to wait.

**Cost is a wide guess, quotes still to come.** The lines with a shop price behind them are a small part. This is one house, built once, with bought panels, a vacuum glass skylight, a dosing machine and paid engineers. A plain owner-built tiny house is reported at $25,000 to 45,000 for its shell materials and $60,000 to 95,000 finished ([Beancount, a bookkeeping blog](https://beancount.io/blog/2026/09/25/pricing-tiny-home-build-true-cogs-lumber-labor-guide.md)).

**Changed on 2026-12-25,** likely values before shipping, tax and reserve: diesel heater and its cans out, -$3,700 and one step (another was added since, for switching on after the ground anchors); kitchen window out, -$1,200; a floor battery (23.6 kWh) for six packs. More visits of an inspector and a second high-voltage test, +$4,000. Windows counted as designed, triple glass in glass-fibre frames instead of vacuum glass, -$4,900; the second climate unit is the same ACiQ. **Newest: both batteries lie side by side in one place low in the floor, between the axle tubes** (`reports/gate-3/floor-pack.md`). The fire floor, gas pipes, guard and the insulated entry steps bring five new steps, about 160 hours of yours, 30 of professionals and one month: $438,000 became $444,000. The welded battery ring (F4) and the smoke door of the bed (I5) are two more, and $3,500 for the battery's ring, tubes, fire floor, guard and pipes was too little: $8,000 by a rough sum. **Together about $457,000 now.** Still without a price: the glass-fibre ladders and entry steps. The battery has no public price, so $11,600 is the price of another one. **No spare heater is counted.** What to do when both climate units stop in frost is with the owner.

**The eight ground panels are cargo only.** The sum still holds them, about $3,500, because the owner wants to keep them, but **no step wires them** (DEC-039). Connecting them is an option, forbidden until the electrical design and a licensed electrician agree in writing; then they get their own steps and step R6 is repeated.

**Places and sizes follow floor plan 5, frozen on 2026-12-25** (`reports/gate-2/plan-5.md`, on branch `gate2/interior-short` until it is merged).

Hours and most prices ASSUMED, sums CALCULATED, ranges SIMULATED with a fixed seed by `plan.py`. Still to do: no quote, no trial build, no drawing to measure from.

- [Every step, inspection point, jig and cost line](results.md)
- **[The order to buy in](buying-order.md)**: the ten things to buy first, and what is forbidden before a test has passed
- [Order sheets](order-sheets/README.md) for those ten, **to be kept unsent**: sizes, what is open and who settles it, papers, checks on arrival
- [Inspection plan](inspection.md): what is measured at every stop, with what, the limit, who signs, what happens if it fails
- [The guide for strangers](../docs/build-guide/index.md), made for GitBuilding
- Service jobs and set-up time: [reports/gate-4/service-and-setup.md](../reports/gate-4/service-and-setup.md)

## The order, and why

1. **Close the open points, choose the legal path, break test pieces** (P1 to P6). Nothing is ordered or cut for the house before everything in the [list before the build](../reports/gate-3/before-the-build.md) is signed. One exception: modules and a tray for the battery's fire test, with the owner's yes.
2. **Frame on six stands, without axles** (T1 to T4).
3. **Body** (S1 to S12): panels, openings, floor, the raised floor over its front legs, walls, big parts in, roof, rear hold-down bars, windows, rain test.
4. **Pipes, wires and air ducts while the walls are open** (W1 to W4, E1, C1, K2, K3). The refrigerant pipes (C6), the power bay (E3), the roof cable entries (E12) and a first high-voltage test (E11) come then too. An outside inspector sees all of it **before I1 closes the walls.** [What must be seen before it is covered](results.md) is checked by `plan.py`.
5. **Garden, dosing machine and controls on their own benches meanwhile** (G1 to G4, D1, K1).
6. **Inside, equipment, garden and bay go in.**
7. **Weigh on the stands, then drill the rails and hang the axles** (R1, R2). Their place depends on the real weight.
8. **The battery's welded steel frame goes in with the frame (F4, T3) and the fire floor on top of it (F1), both from above, before the house floor.** Later the axles bar its way, and it bars the way for the fire floor. Fire boards on the rails only when the hanger bolts are photographed (R3), and each battery is tried as a wooden dummy between the axles; then the gas pipes with their leak test (F2). **Then a second high-voltage test with everything fitted (E5), every protection tried on its real cause (K6), the battery (E6), the guard under it (F3), and only after it the house comes down onto its wheels (R4), with nobody underneath. Then shore power (E9), the move out of the hall (R9) and the sun outdoors (E10);** until then tests run on a temporary supply that the electrician signs (E8).
9. **Refrigerant gas goes in only when the gas fans under both units and the wired alarm work, and only after the second high-voltage test** (C5).
10. **Legs locked, neck prop in, ground anchors pulled, leaving a live house practised and alarms tried before anyone sleeps in it** (R4, R10, R13, R11, I4 before C4). **The insulated entry steps are measured before the first shore power** (R12 before E9). A fire engineer must have allowed sleeping over the battery in writing. **Chlorine out, samples taken, and an eye and skin rinse tried for 15 minutes without power before any acid is opened** (W7 and D5 before D4). The rinse has a place in floor plan 5, no product yet.
11. **Try every protection, weigh on a certified scale, papers, first tow** (R6 to R8).

Orders that would go wrong: axles first (the place is a guess), linings before the open-wall visit (they come off again), house floor before the battery's steel frame and fire floor, that frame welded before the real plug is measured, fire boards before the hanger bolts are seen, acid before the chlorine is gone (poisonous gas), acid before the rinse works, battery lifted while the house is lowered.

## Left open on purpose

These are still being designed, so the steps name them but give no bolts, places or final limits:

| What | Why | Steps |
| --- | --- | --- |
| Steel neck and its joint to the aluminium rail | The first one was too weak; the new one is a frame file (`chassis/frame-v1.yaml`) with our own sums, read by no engineer. Friction and axle clamp open | T1, T2G, T3, S3 |
| Legs, jacks and the prop under the neck | 52 kN a front leg, 28 kN a rear jack, 130 mm of lift to roll a battery in; no real part chosen | S11, R4 |
| Share of the weight on the hitch, and so the axle place | 19.4% with floor plan 5, by calculation; the rules allow 21% at most, the frame 1,225 kg | R1, R2 |
| Ground anchors | Kind, number, test load and the frame for the pull are in review | R10 |
| Battery in the floor, two MG RS230 in one place | Working design with positions; released drawing, maker's yes and a CAD try of the way in from above between the rails still to come, guard on a jack still to be shown | F4, T3, F1, E2, E1, R3, F2, E6, F3 |
| Plates for bolts inside the panels | A list of 248 points, about 77 kg; 11 things ask too much, 23 plates collide, 7 things without a place. **No panel is ordered before that is empty** | S1, S2, I2 |
| Smoke door of the bed | Sketch; 453 mm of stairs left beside it, still to be tried | I5 |
| Indoor climate units | Troughs and closed boxes are both given up; the units hang bare on the rear wall with gas fans under them; gas test and the maker's yes to stacking open | C2, C5 |
| Ladder points, glass-fibre ladders, insulated entry steps | Sketches or nothing; no maker found; strength of the wall still to be shown | S2, S9, I3, R12 |

**Every step with something still to be drawn carries a red mark in the guide;** the list is in [results.md](results.md). No drawing of the house is released, so that mark is only the worst case of a general rule.

**The house is weighed as it travels:** 25 L in all garden storage tanks together with the roots wet, house tanks empty, 120 kg of belongings in the truck (owner's choices of 2026-12-25). The normal trailer with an 8.0 m body was $10,000 cheaper on paper, far less than the uncertainty; its steps are gone from this plan and stay in the older versions.

## Who must be licensed

Electrician, plumber, refrigeration technician, welder, trailer and structural engineers, a fire engineer, a laboratory, and an inspector. Which steps and why: [who must do what](../docs/build-guide/licensed.md). Read so far: federal law wants an EPA 608 certificate for connecting the climate units; Washington State wants licensed electricians and plumbers in a modular tiny home; its paper leaves out RVs, whose wiring must still meet the code. **Every other state is UNREAD.** Where the law would let an owner do it, this plan still asks for the professional.

## Hand estimate against the sum

| | By hand, before | Sum of the steps | Why |
| --- | --- | --- | --- |
| All hours, professionals included | 1,700 | 3,330 | The hand sum left out most of the first page (390, professionals included) and the trials at the end (166, and since then the first move and the anchors). **It was more than 40% too low** |
| All bills | $380,000 (made for the 8.0 m trailer) | $458,000 | Same prices added by hand; the draws lean to the high side, and the neck costs more |

The published figure for a first tiny house is [507 hours](https://thetinylife.com/how-long-does-it-take-to-build-a-tiny-house/). One builder quoted 220 hours and needed 300. So steps guessed one by one are more likely too low than too high.

## What drives the cost

Middle amounts, from [results.md](results.md):

| | |
| --- | --- |
| Parts and materials | $182,200 |
| Chassis: frame, axles, brakes, coupler, legs | $31,500 |
| Licensed trades | $72,800 |
| Tests, inspections, engineers' reviews | $39,200 |
| Tools and jigs | $14,400 |
| Hall rent, 20 months | $52,400 |
| Shipping and tax | $26,100 |
| Reserve for forgotten things | $38,900 |
| **Two owners do all work that needs no licence** | **$457,300** (341,900 to 603,700) |
| Building work, if it is paid at $60 an hour | $172,200 |
| **Everybody is paid** | **$630,500** (455,600 to 861,100) |

**Left out:** most of the 76 real tests, $44,000 to 130,000 for the 44 that have a price, in [the test plan](../reports/gate-4/physical-tests.md) (only $3,000 is counted here), the ball in the truck bed, the truck, the new neck's bent corners, legs with more lift.

The first total is the one quoted everywhere: it always left out the owners' own hours. With a hall of their own, two owners come to about $404,800. "Licensed trades" follows this plan as well as the law: some states may let an owner do part of it.

**Why so much more than the parts list:** that list prices 33 of 44 lines, about $26,800, and has no body panels, windows, frame, furniture, wiring, tanks or dosing machine.

**The five largest guesses,** by how far each alone moves the bills (8 of 10 draws): forgotten things $45,200, the electrician's hours and rate $37,200, hall rent $32,100, the engineers' hours and rate $30,500, shipping and tax $24,000.

Likely values before shipping and tax: body panels $31,600, windows and rear door $9,800, skylight $4,700, dosing machine $18,450, frame metal $18,000, kitchen and furniture $15,000, parts with a shop price $10,100, the two batteries $11,600, everything that holds and guards them $8,000. On top come shipping, tax and forgotten things ($64,700), professionals (about $102,800), and a rented hall ($51,700).

**One module alone:** garden $11,800 (8,400 to 16,500), dosing bay with its machine $26,000 (20,300 to 32,700), controls $9,100 (6,400 to 12,700). Without hall or professionals.

**Prices found, and nine ways to pay less:** [savings.md](savings.md). Three of them lose little and save about $34,100 together; three more that you would notice save up to $23,300. Cheaper stand-ins for special parts: [the guide's list](../docs/build-guide/substitutes.md).

## Panels: bought ready made (DEC-034)

At the likely values bought panels cost $31,600 against $28,300 plus 260 hours at home. That saves about $3,300, or $13 an hour, and brings a hidden risk: a face that failed to stick. Both ranges are wider than the difference.

## What stops a build today

See [the list](../docs/build-guide/blockers.md). The heaviest: the neck joint is too weak and being redesigned, no drawings, weight margin too small, no professional has read anything, people need longer to get out of a fire than they have, a stuck part can let a frozen battery charge.

## Still unknown

- Every hour. None comes from doing the work.
- Panels at $38, frame metal: guesses that carry more than a quarter of the parts cost.
- Whether anyone sells such panels, or 4 in axle tubes with a side bracket, one at a time.
- Whether a hall with a floor and door like this can be rented for such work.
- Repairs, mistakes and a second try. The 15% for forgotten things leaves out a ruined wall.
- The calendar has two builders at full time and no holidays, sickness or late parts beyond the waits named in the steps. Winter nights and hot days are counted as 60 days of waiting; the seasons can make it half a year.
- Rear hold-down bars and roof anchor now have sizes from the shell study (about 7 and 12 kg). The anchor is only a leash; SAF-26 asks for 22 kN when a harness is used, so all roof work is from a scaffold or platform.
- Gas-tight sleeves for the refrigerant pipes: drawn on paper (DEC-035), still to be tried.

**Checked:** by a separate reviewer, 12 findings, all acted on: order of floor and walls on the gooseneck, legs before sleeping, chlorine before acid, second safety valve of the heater, roof anchor, temporary supply, load cells under every support, hold-down bars, release in two parts, helpers and seasons, wind before entering. The corrected version was tested, second review still due. `tests/test_build_plan.py`.

**Checked again on 2026-12-25** after the inspector's list went in: by a separate reviewer, 12 findings, all acted on: two supplies that could meet, burnable gas before the voltage test, people on the house during it, power on while it moves, acid aboard on the road. The corrections were tested, second review still due.

**Rebuild:** `python manufacturing/plan.py`, then `gitbuilding build-html` in `docs/build-guide`. `--check` says whether the pages are up to date.
