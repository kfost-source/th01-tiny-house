# Handbook for the shorter gooseneck, and hitching (2026-12-25)

**Result:** the older pages now describe the trailer the owner chose, and there are pages for unhitching and hitching. **Nobody can hitch up by them today:** the coupler, its second latch, the chains, the breakaway switch, the front legs and their pads are still to be chosen. Nothing was tried on a real trailer. The house is still to be built.

## What changed in the older pages

| Page | Before | Now | Why |
| --- | --- | --- | --- |
| Card 1 | Window over the sun bench, battery under the front door | Front door, two bed windows, rear window, bath window. Smoke at the rear may be the battery | Plan of the shorter gooseneck (branch `gate2/interior-short`). The battery is **meant** to go behind the wheels, still to be drawn |
| Card 4, Winter | Sleep under -20 °C on shore power with two heaters | No sleeping on battery under a forecast low of 10 °C. On shore power, with both battery halves full at bedtime, not under -15 °C (both climate units), -5 (room unit alone), not in frost with the garden unit alone | The diesel heater never runs while people sleep; CALCULATED by climate, 2026-12-25. The battery limits -10 and 0 °C were withdrawn the same day: the battery switches the units off at 35% and 25% instead of 20%. Through the coordinator; the repeat review (03:59 UTC) made it stricter: 10 °C on battery, because garden lamps, dehumidifier and water heater can empty it at night until a wired lock keeps them off; after the post fails under 2 hours of heat with a half-full battery, so leave at once; wake people at 80% battery, when a unit stops and at 16 °C at the bed; no electric heater at night on a 30 A post. Open: no alarm is designed that wakes people when the post fails (N-43 in `interfaces/disagreements-2.md`) |
| Card 5, Winter | Every window but the bed's stays shut while the heater runs | Rear and bath window stay shut, except to escape | Exhaust drawn 2.6 m from the bath window, 3 m asked |
| Card 8, Before driving off | Switch off and unplug the ground panels | Only while dry. Wet or dewy: do not touch, keep away | Proposed DEC-037: up to 116 V with a broken earth wire (CALCULATED there). **What to do with wet panels before a storm is unsolved** |
| Arriving | One list | Three parts: before entering, before sleeping, next day | SYS-002 |
| Before driving off | A highest hitch load and a band of shares | 18.8% at least, 2,700 lb (1,225 kg) at most, both shown on the scale; both waste tanks and the drinking tank empty; speeds for forecast gusts | From the sway study (pull request 46) through the coordinator; hitch figures reviewed there, wind figures **still to be reviewed** |
| Before driving off, quick start | Wind steps from 22 mph | Stricter steps, **written only on card 10,** so that a change touches one place: do not set off over 22 mph (10 m/s) of gusts, do not tow over 26 (12 m/s, rounded down), table of 04:10 UTC from sway's corrected runs, SIMULATED, second check still running; bends slowed before they begin; brake, don't swerve | Sway study, 3D model, SIMULATED, through the coordinator on 2026-12-25, **still to be reviewed** |
| Before driving off | 55 mph only | Wet road 35 mph, 30 in every bend; anti-lock lamp: brake gently | Provisional, from the coordinator on 2026-12-25 (sway study); the bend figure is still to be found in a report here. SAF-04 names no speed. A rule for dry bends follows |
| Before driving off | Not everything at the front wall | Over the truck 100 kg at most, bed and lining counted; at the rear wall 134 kg | SAF-05 for the front, stricter than the 135 kg the coordinator gave for either wall. The rear is provisional from the coordinator, no report here. Confirmed 2026-12-25 (sway, CALCULATED, review still due): at most half of 270 kg, 135 kg, at either end; our pages stay stricter |
| Before driving off | Straps off after coupling | Straps off **before** the legs move | The legs must lift the house to clear the ball and for the lift test; tight straps would pull against them. Our own reasoning, no source |
| Every day | 22 °C "and sunny" | Warm season and 22 °C | The control rule |
| Towing pages | Draft warning only | "Nobody can tow by this page yet" on top | Parts and hitch load are open |
| Before driving off | 12 L of sealed water in the cab | 20 L in the truck, 12 of it sealed | Provisional, from the coordinator |
| Arriving, Hitching | | Prop under the neck whenever someone sleeps there; it and the rear jacks go before the front legs move | Provisional, from the coordinator. The build plan still says "no neck prop" |
| Unhitching | | Rear jacks, 20 kN each or more | Provisional, from the coordinator |
| Arriving | | No acid box opened before the eye rinse is filled and tried | SAF-15, which goes further: no acid aboard until the rinse is shown to work |
| Winter | Diesel cans 1 m from exits | 3 m from every way out | Provisional, from the coordinator; SAF-42 still says 1 m |
| Quick start | | Truck: single rear wheels, rating 13,500 lb at most, door sticker 4,300 lb or more | Provisional, from the coordinator |

**The owner's weight plan (chosen 2026-12-25, "mild").** 120 kg of belongings, table, seats and cords ride in the truck; the house water is drained and filled on arrival; **the garden keeps its water and its plants** (the owner changed this the same day; the mild plan first drained it). The weight of that water is not in the odds the owner was shown for the mild plan. **Later that day the owner decided:** the storage tanks are pumped down to 25 L, the roots stay wet and the pumps go on; about 33 kg of water stay on board, provisional until pumps are shown to draw from tanks that low. The new page [Packing for moving day](../../handbook/routines/8-packing-the-truck.md) has the list. SOURCED from our own lists: 120 kg the owner's choice; table and seats 11 + 6 + 4 kg (`interior/short/masses six panels.csv`); house anchors 46, panel anchors 8, cans 8 and water 20 kg (`gooseneck-weight.md`, DEC-028, branch `gate1/weight-gooseneck`). Sum 223 kg, without cords, ladders, chocks, ramps, pads and prop, which still has to be weighed. **Now in the [loading plan](loading-plan.md),** which replaces this sum: 429 kg. **Open:** how the garden travels (lids, pumps, lamps), which the garden-year thread works out; what its moving water does to weight, balance and hitch load.

**Answer of the thread that wrote the old pages:** nothing held back, additions taken in (first sound, kitchen smoke, battery smoke that has stopped, frozen battery, panels switched off from inside). It still has to check the straps-off order as a sum; the trailer thread should. Its new list numbers M-56 (hitch), M-57 (wet panels) and M-58 (battery box vent) come with branch `gate3/fire-barrier`; the pages can name them after that merges.

Arriving also takes in, from the set-up study (branch `gate4/fast-setup`, 5530b8d, read only as the coordinator's summary): chocks after ramps, 10 minutes of airing and carbon monoxide under 9 ppm after the truck ran, vents last, about 42 and 69 minutes for one person (ASSUMED; whether prop and rear jacks are in them is still unknown).

## Hitching: what makers say

SOURCED, read on 2026-12-25 as text by a reading tool, not page by page: [Big Tex](https://www.bigtextrailers.com/wp-content/uploads/2023/06/warranty-manual.pdf) (3.2.3), [Atwood gooseneck couplers](https://manualmachine.com/atwood/gooseneckcouplers/1456314-user-manual), [a gooseneck operations manual, maker not named](https://irp.cdn-website.com/23edfc43/files/uploaded/Gooseneck_Operations_Manual-2024.pdf) (3.3.1), [B&W adapter](https://www.bwtrailerhitches.com/cdn/shop/files/RVGN31XX_pn_3150-530_05_27_2026.pdf). [PJ](https://pjtrailers.com/wp-content/uploads/2024/03/pj_trailers_owners_manual-2.pdf) and [Featherlite](https://www.fthr.com/wp-content/uploads/2023/02/Featherlite-Trailers-Enclosed-Owners-Manual-23.pdf) could be read only in part.

| Point | Makers | Our page |
| --- | --- | --- |
| Untie before or after raising the coupler | Big Tex and the unnamed manual: plug, cable, chains **first**. Atwood and B&W: **after** the coupler is clear | After. The house stays tied until it stands alone. The price: somebody could drive off still tied, so the page has a last look for that |
| Lift test | Big Tex and the unnamed manual: truck's rear up 1 inch, no more. Atwood: 3 to 4 inches | 1 inch |
| Chocks | Atwood: four, in front and behind, both sides. Big Tex: block the tyres | The same as Atwood |
| Legs | Big Tex: pin fully in **before** jacking; springs can snap the leg up | The same |
| When it is locked | Atwood: its coupler locks fully only when the jacks are up | A second look after the legs are up |
| Chains | Big Tex, unnamed manual: never to the ball or its support | The same |
| Breakaway test | Pin out, try to pull forward, pin back at once; never tow with it out | The same, with the chocks out, or they would hide a dead brake |
| Gentle pull against held brakes | None of the four. From [an RV magazine](https://www.rvtravel.com/campfire-fifth-wheel-tug-test-1063/), legs 1 to 2 inches off the ground | Added, because SAF-27 asks for a pull test |
| Alone or two people | No maker says how | Common sense, marked `NO RULE` |

**Our design does not have yet:** a coupler to SAE J2638 with a locked second latch (SAF-28); two chains and their truck anchors (SAF-32); the breakaway switch and its battery; the plug and the anti-lock lamp in the cab (SAF-04); front legs (26 kN worst case each, so 52 kN by SAF-16) and pads; ramps, and how to come off them when hitching; chain anchors that a hand reaches from the side of the truck bed; a way for one person to see the ball from the seat; settled hitch limits; the anchor pull-test force.

**For the trailer thread:** the lift test loads the legs with part of the truck as well. The neck meets the tailgate at about 6 degrees, so the tailgate goes down before the truck moves in or out.

## Swaying house and burst tyre: what makers say

Read on 2026-12-25 through a reading tool, most as stored copies. The model's results come from the sway study through the coordinator, **still to be reviewed**.

| Source | Swaying trailer | Lever for the trailer brakes |
| --- | --- | --- |
| [Ford towing sheet, 2022](https://www.ford.com/cmslibs/content/dam/brand_ford/en_us/brand/cpo/pdf/2022_Ford_Super_Duty_Pickup_Towing_Info_Oct20.pdf) | "Do not apply the tow vehicle brakes" | **Yes,** by hand |
| [Ford Super Duty manual, 2015](https://www.manualowl.com/am/Ford/2015-F450%20Super%20Duty%20Crew%20Cab/Manual/8229?page=204) | The page on what to do was not readable | **Warns:** "Misuse, such as application during trailer sway, could cause instability" |
| [Mopar, for Ram](https://www.mopar.com/en-us/blog/trailering-basics-part-2.html) | Ease off, hold the wheel straight, "Do not slam on the brakes" | **Yes** |
| [Airstream](https://support.airstream.com/hc/en-us/articles/360030840992) | Foot off, steer as little as possible, truck brakes only if a collision threatens | **Yes,** "gently and progressively"; practise first |
| [Toyota manual, 2011](https://www.manualsdir.com/manuals/746438/toyota-2011-tundra.html?page=274) | Grip firmly, steer straight, ease off gradually, no vehicle brakes, never speed up | Says nothing |
| [Chevrolet 3500 manual, 2014](https://www.manualowl.com/am/Chevrolet/2014-Silverado%203500%20HD%20Crew%20Cab/Manual/8112?page=361) | Slow down to a safe speed, then check trailer and truck | Not seen on that page |
| [U-Haul](https://www.uhaul.com/Tips/Towing/Trailer-User-Instructions-122) | Foot off, wheel straight, no steering, no braking, never speed up | Its trailers mostly have none (ASSUMED) |

**Changed 2026-12-25, 06:03 UTC (sway, PR 46, d6107ff, SIMULATED; its corrections not yet read by a second person):** dry bends never over 40 mph instead of 45; at gusts of 9 to 10 m/s 15 mph under the yellow sign; on the way to shelter, up to 12 m/s, 15 mph in every bend instead of 25. Water left before setting off at most 4 L drinking, 3 L front, 2 L rear instead of 8, 5 and 3. On paper they run that empty if the house is level to 2° or better and no hole is blocked (`tanks-run-dry.md`, branch `gate2/quick-drain` 4ae34c8).

**Changed 2026-12-25, 03:56 UTC, after sway's second review (SIMULATED):** no longer "hold the wheel still", which can take the driver off the road, but small, slow movements; lever firmly, on a straight road only, never on ice, let go if the house slides; a tyre that bursts in a bend: brake smoothly and follow the bend, because a locked wheel puts even a slow driver 0.8 to 1.5 m off the line. "Firmly" goes further than Airstream's "gently"; the card says so and lets the truck's own manual decide.

So the first report that Airstream speaks against the lever was wrong: it speaks against the **truck's** brakes. **Burst tyre:** only [Michelin's page for cars](https://www.michelinman.com/auto/auto-tips-and-advice/car-emergencies/tire-blowout) was readable: no hard braking, firm grip, straight on. It wants the foot kept on the pedal briefly before easing off; that is for a car's own tyre, so the card says "slowly off". No maker's page about a trailer tyre was read.

## The whole handbook, read once more (2026-12-25)

All 24 pages, by the author and then by a separate reviewer: 17 findings, acted on, second review still due. The worst: a ladder promised at every window; "stay hitched" for an anchor that fails after unhitching; setting out in gusts of up to 31 mph; ramps with no way off them.

## Anchors, after the strap bracket study (2026-12-25)

From `reports/gate-4/strap-bracket.md` on `gate4/strap-bracket`, on paper: only six anchor places can exist on this house, so wherever ten were asked for (wet, soft, rain coming) the pages now say nobody sleeps there. The pull test is no longer described as a pull against the house; it needs a tripod and a line under the house (first design, `anchor-stand.md`). New: measure for stray voltage before the first and the last strap (first judgement of the electrical thread, review still due). Truck and clock now count six.

## Ten-second test of the emergency cards (2026-12-25)

Question: would somebody who has never seen the house do the right thing within ten seconds? Two separate readers, one after the other; 8 and 13 points, all acted on. A third reader then checked the whole change against the newest rules: 15 points, acted on, second check still due; the worst: two hours to pack where the rule says leave now, and a sagging chain tightened with the power on.

| Would have gone wrong | Now |
| --- | --- |
| A hiss without smoke led to the fire card, which says press the red switch; that stops the fans that clear the gas | Smoke: card 1. Smell or hiss: card 6, no switch |
| Woken in bed, the guest reads "front door" first | In bed: own bed window, first line |
| Unknown alarm, somebody hurt, water on the floor: no card | Cards 0 and 11, water page |
| Air alarm: a dizzy guest waits at the window | Dizzy: out, first line |
| Dark house with the diesel heater running: opens the window beside the exhaust | Out instead |
| "Your line" and ten steps in the cold | Guest or unsure: wake all, go somewhere warm |
| "Turn the drain handle", which does not exist; hot water at the outlets | Ten steps, everybody 2 m away first |

### Where the first-aid and storm lines come from

Read on 2026-12-25 through a reading tool, some as stored copies. No doctor has checked the card.

| Line on cards 8 and 11 | Source |
| --- | --- |
| Never touch a person on live current; power off, or a dry object of cardboard, plastic or wood; see a doctor afterwards | [Mayo Clinic](https://www.mayoclinic.org/first-aid/first-aid-electrical-shock/basics/art-20056695), which moves the source away. **Pushing the person is the electrical thread's line, not Mayo's** |
| Burn: cool water at least 10 minutes, no ice; on the side if breathing normally; left as found after a neck, back or hip injury; pressure on bleeding; eye rinse at least 15 minutes | [American Heart Association](https://cpr.heart.org/en/resuscitation-science/first-aid-guidelines/first-aid) |
| Burn: no butter, when to call | [American Red Cross](https://www.redcross.org/take-a-class/resources/learn-first-aid/burns), which gives 5 to 20 minutes |
| Chest: at least 2 inches, 100 to 120 a minute, on a firm floor; call first or send somebody | [American Red Cross](https://www.redcross.org/take-a-class/cpr/performing-cpr/hands-only-cpr) |
| Swallowed: do not make them vomit, the number | [Poison Control](https://www.poison.org/first-aid-for-poisonings). It says a little water or milk at once for burning things; the Heart Association says nothing by mouth unless told. So the card says: call, drink only what they say |
| Tornado without a building | [National Weather Service, Marquette](https://www.weather.gov/mqt/tornadotips) |

**Calling or cutting the power first?** No page read answers it. The card puts the power first, because nobody can help before; a second person calls meanwhile. "Gasping is not breathing" and the defibrillator are common teaching, still to be found on the pages read.

## Checked

A separate reviewer walked through both pages as one tired person alone: 12 findings. **Worst: the legs were locked only after the truck had left; the chains could not be reached without going under the neck; nothing said what to do when hitching is broken off; the hitch limit had been raised without a rule.** All acted on. A second round found 8 of 12 fixed and 4 in part, and ten new points, worst: the ladder times were too good, the neck prop would have sent people under the neck, 135 kg over the truck broke SAF-05, and the acid line was weaker than SAF-15. All corrected; a third, short round on the packing list and the water steps found eight more, worst: packing the anchors and window ladders the day before would have left the last night without them. **Those last eight corrections still need a second review.** The reviewer matched Big Tex, Atwood, the unnamed manual in part and the magazine, not B&W, PJ or Featherlite, and could not check the 42 and 70 minutes, the 30 mph or the 135 kg.

The two hitching pages and the other routines may now have 520 visible words instead of 380: the added warnings did not fit. Cards stay at 380.
