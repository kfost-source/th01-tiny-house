# Ladders at the bed windows (2026-12-25)

**Recommended to draw: a fire-service wall ladder, 8 ft, aluminium, 6.4 kg (14 lb), rated 750 lb, hung on two locking hooks under each bed window on arrival and left there.** It is far stronger than our load asks and nearly the lightest that reaches the ground. The hooks and grab handles are still to be designed: with them about **8 kg a window (ASSUMED)**, so 8 kg more for both windows than the 4 kg each in the weight now. Everything is still to be tried.

## What it has to do

- Hold **1.5 kN** (337 lb), fixed or tied, ready without tools, in the dark, in frost and 0.5 m of snow (SAF-40, load ASSUMED). A label of 300 lb is 1.33 kN, 11% short.
- Reach the sill, 2.30 m above the road.
- **The wall ends early:** the neck's underside is 1.62 m above the road (CALCULATED, `neck.yaml`), only about 0.7 m below the sill.

## Three real ones

| | **A. Straight, on hooks:** [Duo-Safety 750-A, 8 ft](https://cdn.shopify.com/s/files/1/0565/0720/3649/files/750A.pdf) | **B. Folding:** [Duo-Safety 585-A, 8 ft](https://fire-end.com/products/duo-safety-585-a-folding-ladders) | **C. Rungs fixed on the wall:** [Buyers fold-down steps](https://www.zoro.com/buyers-products-4-38-in-w-powder-coated-steel-folding-step-b2797bpc/i/G6102966/) |
| --- | --- | --- | --- |
| Weight | **6.4 kg** (14 lb); hooks and handles about 1.5 kg (ASSUMED) | 5.9 kg (13 lb); the same hooks | Steps light, weight not on the page. Plates in the foam wall and a swing-down lower part, about 5 kg (ASSUMED) |
| Label load | **750 lb (3.34 kN)**, 2.2 times ours | 300 lb (1.33 kN), **11% short** | 500 lb a step; the wall behind it is the question |
| Reaches the ground | Yes | Yes | **No.** The lowest step sits about 1.7 m up. Needs a lower part nobody sells |
| Ready | Hangs open | Hangs folded, must be opened: 10 s (ASSUMED), and can be left shut | Always aboard, but the lower part must be let down: 5 s (ASSUMED) |
| Two people by one window, from the hand on the window | 45 s one after the other, **38 s** if the second starts while the first climbs down | 55 s, one at a time because of the load | 50 s, one at a time until the wall is shown to carry two |
| One person who needs help, alone on it | 55 s | 65 s | 60 s |
| Helper and helped on it together | Label allows it | **No** | Still to be shown |
| Wind | Pushes sideways with about 0.2 kN at 22 m/s and 0.8 kN at 45, against 0.06 kN of weight: **both hooks must lock and the foot be tied** | Less when folded, the same when open | Hardly any |
| On the road | Off, 2.5 m long, needs a place | Off, 2.7 m long, narrow | Stays on |
| Forgotten? | Possible, the arrival page asks | Possible | Cannot be |

**Times** are CALCULATED from the fire study's ASSUMED values: window open 10 s, through it 10 s (30 with help), down at 0.3 m/s (half that with help). **SYS-011 allows 60 s from the alarm, 20 for waking included.** With those and the crawl from the pillow: by one window and one after the other A takes 66 to 68 s and **misses it,** B 76 to 78. With both on ladder A, 59 to 60, no margin. **Each at their own window: about 51 s. So both windows need a ladder that hangs ready.** One person who needs help takes 76 to 78 s alone, a miss with every ladder here. Nobody has climbed any of them. **Wind:** 0.44 m² of rails and rungs, drag 1.5 (ASSUMED), air 1.225 kg/m³.

**Why not the lightest?** B is 0.5 kg lighter, fails our load and costs 10 seconds or more. C cannot reach the ground.

## The top must end at the sill (added 2026-12-25)

The window study (pull request 59) found that the bed windows open outwards and pass only about 36 mm above the sill, less when a hinge sags. **So ladder, hooks and everything else must end at the sill or below; the older text here, 0.14 m above it, would stop the window from opening.**

- **Way out, to be drawn:** hooks on a pivot 40 mm under the sill, foot on the ground. A ladder of 2.44 m then leans with its foot 0.92 m out from the hooks, about 1.1 m from the wall, 2.5 to 1, 68 degrees (CALCULATED). It also finds its own angle when the ground is higher or lower.
- **If the foot sinks it comes in towards the house,** 13 cm for 5 cm of sinking, 30 for 10, and at 18 cm the ladder hangs upright (reviewer's sum). So it needs a wide foot plate on firm, cleared ground and a tie to a peg or anchor: still to be drawn. In 0.5 m of snow the foot would stand 1.7 m out, far too flat: clear the ground first.
- **A person on the lowest rung pulls the hooks up,** by about a quarter of their weight (reviewer's sum); high rungs press them down. So weight on the low rung tests the foot, not the hooks; the hooks are pulled up by hand. Their strength is still to be proven that way.
- **The stand-off legs touch the wall only when the ladder has swung in.** They stay in the drawing for that case.
- **Or a shorter one,** cut to about 2.2 m to hang upright: no foot to slide, but no ground under it on lower ground. Whether the maker allows cutting is still unknown.
- **Grab handles** beside the window, clear of its wing at 100 degrees: nothing else is left to hold.
- **The bath window** needs the same. The rear window is now planned as a glass door: layout.

> **The ladders are now designed** by the roof panel thread: `reports/gate-2/escape-ladder-design.md` on branch `gate2/escape-ladders`, reviewed there once. It keeps the ladder chosen here and has its own numbers for wall, foot and ground. Where the two differ, that page counts. The list below was its starting point.

## What the hooks must do (for whoever draws them)

For each bed window. Forces CALCULATED from ASSUMED people: two of 100 kg with half as much again for movement, 2.9 kN; the ladder's label is 3.3 kN.

| Must | Number |
| --- | --- |
| Carry the ladder and both people, if the foot has no ground | 3.3 kN down; one side takes 70%. Then the climbers' weight outside the wall pulls the upper fixing out with up to 6 kN on one side, **and only with the legs of the next line;** without them about 11 kN, and the arm bends in side wind ([arm sums](loading-plan.md#a-hook-for-the-bed-ladder)) |
| Two legs on the ladder that rest on the wall when it hangs upright | 650 mm below the hooks, 2.2 kN push on the wall; the wall ends about 700 mm below the sill, so there is hardly any room |
| Hold the ladder down when both stand on the lowest rungs | 0.8 kN **up** in all, foot on the ground (26% of 2.9 kN) |
| Hold it sideways in wind | 0.8 kN at 45 m/s, shared with the tied foot |
| Hold it in when somebody climbs out backwards and pulls | 0.5 kN outwards, a guess |
| Let it swing from upright to 30 degrees out (22 on level ground, 28 where the ground is 10 cm higher), both ways without wear on the wall | hook on a pivot |
| Stay under the opening window | everything at the sill or lower. The window passes about 36 mm above it, less when it sags. Ladder top 40 mm under the sill |
| Fit the wall | sill 2.30 m above the road; the wall ends about 0.7 m below it, so nothing under that to lean on |
| Leave the way out free | no part inside the opening, no sharp edge at the sill |
| Work wet, icy and dirty | no spring that ice can block; opened and shut in thick gloves |

**A half-asleep person must never have to hang it.** Waking up, finding the window and opening it are the fire study's part, not this list's. From inside the house it cannot be done: a ladder of 8 kg and 2.4 m would have to go out through the window. So:

- **It hangs from the evening on, before anyone lies down,** hung from outside by two awake people. No ladder: nobody sleeps there.
- **It shows whether it is locked.** Both locks click shut by themselves under the ladder's weight, and each shows a clear sign **only when it is shut;** dirt, ice or darkness then reads as "not locked". The pull upwards by hand stays. Best also seen from the bed, or by a switch that keeps the house from saying "ready for the night".
- **It cannot be hung wrong:** funnel-shaped sockets, the ladder fits only the right way round, one hook alone holds it until the second is in.
- **In the dark the person only climbs out:** a handle on each side of the window found by touch, clear of the wing at 100 degrees; the first rung lies 0.2 to 0.3 m **out from the wall** and at most about 0.3 m below the sill, so a foot sliding down the wall misses it: its edge glows without power, and people practise the reach. Feet first, face to the wall.
- **Nothing to unlock on the way down.** Locks open only from outside, with two movements, so that a climber's foot cannot open them.
- **On trial (PT-06):** the smaller of the two owners, woken in the dark, in socks, with a rescue line.

**Still to be settled:** which safety factor the wall needs, the leaning case with one hook open, the fixing into foam and frame. That is for the shell study.

## Before it can be used

- **Hooks:** two sockets into the frame under the sill, locks against lifting off and swinging, a tie at the foot. Load cases: 1.5 kN on the worst rung, two people, the pull outward of someone climbing out backwards, the wind above. A label for a leaning ladder says nothing about one that hangs.
- **A grab handle on each side of the window.** The ladder is 2.44 m long and the sill 2.30 m up: there is nothing to hold above the sill. A 10 ft one (7.7 kg) would stand up past it, but its 0.48 m would leave about 0.30 m of the opening, under the 0.33 that SYS-011 asks.
- **Steel points as standard, rubber feet as an option.** Aluminium conducts: never near a live lead.
- **While hitched** the windows stand beside the truck. Ground for the foot is still to be checked: nobody sleeps in a hitched house.
- The rear and bath windows are about 1.8 m up and need one too by the same rule. Only one ladder of 4 kg is in the weight for them.
- The sheet says "750 lb Duty Rated" below three series: ask the maker whether it covers this one. A dealer's catalog gives 750 lb for this series.
- Price: still to be read. Trials with a rescue line come first (PT-06).

**Hook:** two compared in the [loading plan](loading-plan.md#a-hook-for-the-bed-ladder). On the road both ladders ride on a rack over the truck's cab.

## Others looked at

SOURCED from shop or maker pages read by a reading tool on 2026-12-25, several of them undated stored copies.

| Ladder | Label load | Weight | Why not |
| --- | --- | --- | --- |
| [Werner 7108-1](https://acmetools.com/werner-8-ft-fiberglass-type-iaa-straight-ladder-7108-1/051751012606.html), fibreglass, 8 ft, $177 | 375 lb | 9.1 kg | Passes, but 2.7 kg heavier. Does not conduct. **The first version of this page recommended it** |
| [Werner D1508-1](https://acmetools.com/werner-8-ft-type-ia-aluminum-straight-ladder-d1508-1/051751012231.html), aluminium, 8 ft, $150 | 300 lb | 6.8 kg | Load |
| [Vevor telescoping, 10.5 ft](https://www.lowes.com/pd/VEVOR-10-5-ft-Security-Telescoping-Ladder-10-5-ft-Aluminum-Type-1aa-375-lb-Load-Capacity-Telescoping-Shelf-Ladder-Step-Ladder/5014607849) | 375 lb | 8.2 kg | Many small locks for ice and grit; stows 0.77 m long |
| [MOR/ryde SP56-137](https://manuals.online/morryde/ladder/sp56-137/user-manual/1sonw), platform and ladder that slide under a fifth-wheel's raised floor | 300 lb | still to be found | Load. Otherwise a good idea: always aboard. Needs 9 inches over the truck's rails, leaves 5 ([manual](https://www.manualslib.com/manual/1544098/Morryde-Sp56-137.html)) |
| [Modum](https://www.safelincs.co.uk/modum-fold-out-fire-escape-ladder), [US paper](https://nj-expo.com/_data/brochures/saferescape.pdf) | 250 lbf a rung | about 3 kg a metre | Load, and no wall below |
| [JOMY](https://parcelsfolder.portlandmaine.gov/Files/063/063%20%20H009/Building%20Permits/2016-02997%20Amendment%20to%20Commercial/2.%20Documents/Technical-documentation-retractable-ladders_21_1258.pdf) | 1,000 lb a rung | up to 7.5 kg a metre | Heavy, and no wall below |
| [Kidde 468093](https://argo.webstaurantstore.com/kidde-13-2-story-escape-ladder-468093-1-000-lb-capacity/472468093.html), thrown out by hand, now in the parts list | 750 lb a rung | 4.0 kg shipping | Used once. Costs about 25 s more than one that hangs ready (SIMULATED, fire study) |

**Checked** by a separate reviewer, twice. The second time: weights, loads and wind agreed; the times were too good, left out the crawl, and are corrected here. A is "reasonable to draw, not proven best". The corrections still need a second review.
