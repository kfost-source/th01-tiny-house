# Behind the owner's guides

> **Concept. Nothing here is measured, and no professional has read the guides.** Written 2026-12-25 for the **shorter gooseneck**, which the owner chose that day. `sim/owner-guides/guides.py`, `handbook/guides/`, `tests/test_handbook.py`.

**Question:** what do quick start, parking guide, glass and shade schedule and end-of-life plan (brief 8.3, 4.13) have to say, and how much of it can be said today?
**Answer:** all four exist as drafts. They can be read; following them has to wait: the places of switches, the anchors, the leg pads, the ladders, the screens and the night shutters are still to be designed.

## Where each figure comes from

| Figure in the guides | Label | Source |
| --- | --- | --- |
| 55 mph; 35 mph on a wet road | owner's decision; **provisional** | DEC-030; coordinator, 2026-12-25, braking runs still to be reviewed |
| 35 minutes until people may enter, 146 more before sleeping, 3.4 hours to pack | ASSUMED minutes, added up | `reports/gate-4/service-and-setup.md`, gooseneck. The 5 hours of daylight are those 3.0 plus 2 to spare (our choice). Sunset in mid-October about 18:20 to 19:00 (reviewer) |
| Water for about 3 days | SIMULATED | Twin, VT-12: 184 usable litres at 64.5 a day, 2.8 days. Refilling every second day is our choice. Branch `gate5/digital-twin` |
| On battery no sleeping under a forecast low of 10 °C. Both battery halves full at bedtime. On shore power only with a forecast low of -15 °C or warmer with both climate units, -5 °C or warmer with the room unit alone, 10 °C or warmer with the garden unit alone or none. Replaces the plain -20 °C, 2026-12-25 | CALCULATED by climate, **still to be reviewed, provisional** | through the coordinator; climate's report follows |
| Ground panels only when dry | provisional | Coordinator, until electrical shows a fix for a broken earth wire at up to 116 V |
| Everybody out before 15 m/s, alarm at 12; sleeping up to a forecast of 8 m/s with six straps on; without straps awake by day, unhitching and practice only up to a forecast of 6 | CALCULATED, provisional (`gate4/way-out-after-slide` e7a8c49) | SAF-17 |
| Slope 3%, 6° between truck and house, 26 kN on one front leg | ASSUMED, CALCULATED, SIMULATED | SYS-002; `reports/gate-1/gooseneck.md`; `neck-frame.md` on `gate1/neck-frame`, 20 mm out of level |
| 7.8 m behind the hitch | CALCULATED from ASSUMED sizes | `reports/gate-2/finalists.md` on `gate2/interior-short`, climate unit at the rear counted |
| Row of ground panels 17 x 2 m | CALCULATED | 8 x 2.054 m = 16.4 m and gaps; 2 m of depth ASSUMED |
| Garden window on the driver's side | from the plan | Door on the curb side, garden opposite. Left faces south when the nose points west |
| 90% of the best winter sun within 30° | SOURCED | The brief, quoting [NREL](https://www.nrel.gov/docs/fy01osti/29236.pdf); still to be opened by us |
| Up to 1.8 kWh a day for a wrong heading | SIMULATED | `sim/twin/headings.csv` on `gate5/digital-twin`: 1.2 to 1.8 for north, full crops, five cities. Ground panels stay south |
| Screens down over 22 °C, in over 10 m/s, warm season 25 °C within 7 days | ASSUMED limits | `software/control/settings.yaml` on `gate1/controls` |
| Outside the warm season: screens down by hand when rooms pass 25 °C | ASSUMED | Our advice. The control draft does nothing with the screens then |
| Weights at the end of life | ASSUMED, added up | `masses six panels.csv` on `gate2/interior-short`; frame 1,570 kg by hand from the chassis work, 1,225 in that list. Rounded |
| Alarms 10 years, extinguisher 12 | SOURCED there | `safety/protections.csv` on `gate3/protections` |

## Screens, month by month

`sim/owner-guides/screens.csv`: the control rule run over every hour of 2023 to 2025 in five cities. CALCULATED. Share of days on which the screens go down in daylight, %:

| | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Seattle | 0 | 0 | 0 | 1 | 15 | 13 | 57 | 58 | 27 | 3 | 0 | 0 |
| Minneapolis | 0 | 0 | 1 | 4 | 39 | 80 | 98 | 91 | 82 | 15 | 0 | 0 |
| Denver | 0 | 0 | 0 | 4 | 30 | 78 | 99 | 99 | 87 | 35 | 0 | 0 |
| Atlanta | 0 | 0 | 0 | 50 | 84 | 100 | 100 | 99 | 100 | 77 | 26 | 0 |
| Phoenix | 5 | 32 | 47 | 91 | 99 | 100 | 100 | 100 | 100 | 99 | 70 | 53 |

**Hand check:** Phoenix averages about 36 °C in July, so the screens should be down all day: 100% and 13.0 daylight hours. Seattle's warmest July hours average 23 °C, so about half the days: 57%.
**Left out:** wind. The weather files have none, so days when the wind keeps the screens in are counted as screen days.

## Glass schedule, shorter gooseneck

Finished holes, from `interior/short/plan.py` on `gate2/interior-short`. ASSUMED sizes. An opening window loses 70 mm on each side.

| Window | Side | Hole, mm | m² | Opens | Way out | Outside screen |
| --- | --- | --- | --- | --- | --- | --- |
| Garden | driver's | 1,850 x 1,500 | 2.78 | no | no | only when cooling is lost |
| Bath, frosted | driver's | 660 x 1,160 | 0.77 | yes | yes | over 22 °C |
| Bed | driver's | 950 x 800 | 0.76 | yes | yes | over 22 °C, opens with the window |
| Bed | door side | 950 x 800 | 0.76 | yes | yes | the same |
| Kitchen | door side | 586 x 860 | 0.50 | still to be settled | no | over 22 °C |
| Rear | rear | 1,150 x 1,030 | 1.18 | yes | yes | the same |
| Skylight | roof | about 1,650 x 1,210 | 2.0 | still to be settled | no | over 22 °C |
| **All** | | | **8.75** | | | |

- **Asked of the glass:** 0.9 W/m²K or less for the whole window, 0.50 or more of the sun's heat through on the sun side (brief 4.13). No product is chosen.
- **Night shutters:** the brief asks for them, the weight list holds 32 kg, no drawing has them. By hand, 9 m² of glass at 0.9 W/m²K with a shutter of 0.6 m²K/W (ASSUMED) would lose 2.8 W/K less: 1.2 kWh of heat in a 14-hour night at 30 K. Behind them, as behind blinds, the glass gets colder and wetter; the joints study finds the skylight corner wet when air stands still.

## Sun, trees and power

`sun_heights.csv` is plain geometry: noon height is 90° less latitude, plus or minus 23.4°. The tree distance keeps the sun on ground level from 10 to 14 o'clock solar time on 21 December, for a row of trees running east to west. `shaded_place.csv`, winter (December to February), eight ground and six roof panels, kWh a day (CALCULATED):

| | Open | Trees to 30° in the south | Roof panels alone, open |
| --- | --- | --- | --- |
| Seattle | 8.0 | 4.0 | 2.5 |
| Minneapolis | 11.8 | 6.5 | 3.7 |
| Denver | 18.4 | 11.4 | 5.9 |
| Atlanta | 17.4 | 14.0 | 5.8 |
| Phoenix | 22.8 | 18.7 | 7.4 |

- **Winter need:** the house model uses about 19 kWh a day in a Minneapolis January with few crops (SIMULATED, old floor plan), more than the 11.8 it gets. Hence "shore power" in the guide.
- **In wet or snowy winters the ground panels stay packed under today's rule,** and the last column is what is left. That makes the fix for the ground panels worth more than any choice of place.
- **Tree losses are at least these:** the bright sky behind the trees is left in.
- The sun files are averages over tens of kilometres. Fog and mountains of one valley are left out of them.

## End of life: what we looked up

Read on 2026-12-25 through a page reader, some as stored copies. US only.

- **Batteries:** household waste and recycling bins are forbidden for them; for large ones ask the maker or the installer ([EPA](https://www.epa.gov/recycle/used-lithium-ion-batteries)). Damaged ones are banned from flying and need special packing ([EPA](https://www.epa.gov/hw/lithium-ion-battery-recycling-frequently-asked-questions)).
- **Refrigerant:** knowingly letting it out is against the law, HFCs included ([EPA](https://www.epa.gov/ods-phaseout/homeowners-and-consumers-frequently-asked-questions)). A licence is needed for work that opens the circuit.
- **Solar panels:** some count as hazardous waste and others are exempt, even of one model. EPA was still working on a simpler rule on 30 September 2026 ([EPA](https://www.epa.gov/hw/end-life-solar-panels-regulations-and-management)). Whether the frameless type in our parts list is accepted anywhere is **still unknown**.
- **Glass fibre:** a pilot in Rhode Island turned 60 to 100 t of boats into feed for cement ([CompositesWorld](https://compositesworld.com/news/rhode-island-launches-fiberglass-recycling-initiative)). No outlet for glass fibre glued to foam was found. So about 1 t of the house has no good end.

**What the design could still do:** bolt wherever glue can be avoided; mark each panel with its foam and glue; keep the battery packs and the climate units removable in one piece; put gas type and amount on each unit. Shell, electrical and climate decide.

## Where the handbook and today's rules disagree

**Later the same day:** the older pages were corrected, see [handbook for the shorter gooseneck](handbook-gooseneck.md). The list stays as the record of what was wrong. Points 3 and 5 are still open in part: no way to switch off wet panels, no anchor force.

Left unchanged here, because those pages belong to another thread:

1. Cards and routines still describe the longer house: a window over a sun bench, a battery under the front door.
2. Card 4 and the winter page allow sleeping on shore power in any cold. The newer rule stops at -25 °C.
3. The arrival page sets up ground panels without asking whether the ground is dry. **No page says how to switch them off once it is wet,** and card 8 and the departure page order just that. Electrical has to answer.
4. "Before driving off" has no wet-road speed, and its hitch figures are the longer house's (1,167 kg at most; the present plan is 1,125, or 1,256 with belongings at the front wall).
5. **No page says how and when to unhitch,** and none gives the force or the way of the anchor pull test.
6. The arrival page puts the anchors before entering; the set-up study lets people enter first on a calm dry day. It needs three parts: before entering, before sleeping, next day.
7. Every day: screens down at 22 °C "and sunny"; the control rule looks only at the season and leaves out the sun.

The quick start names the ones that can hurt somebody, in a table at its top. That table goes once the pages are corrected.

## Checked

A separate reviewer followed the quick start as a first-time owner and recomputed the tables: 21 findings. **The verdict on the first version: a first-time owner fails to get through it.** Worst: the fire card shows another house, window practice before the house stands firm, ground panels left live on wet ground, no unhitching steps, no figure for the anchor test. What lies in our pages is corrected; what lies in older pages is flagged as above. **Even now the honest result for a first-time owner is "stop":** no hitch figures, no anchor figure. Sun heights, tree distances, all 60 screen months, the shaded place and the quoted sources agreed. The corrections were tested, second review still due. Still to be checked by the reviewer: the web links and the frame weight.

## How much must a stranger read before the first night? (2026-12-25)

**Before: 11 cards and 10 other pages, about 10,000 words, most of an hour's reading, on the evening itself. Now: one page of ten lines, [First evening](../../handbook/cards/12-first-evening.md).** The cards are read at home and looked up when something happens. Whoever sets the house up still needs the arrival pages, by daylight. In the dark, in rain, or too tired, the page's answer is: stay hitched, sleep elsewhere.

| Cards | Merge or drop? |
| --- | --- |
| 1 fire, 2 carbon monoxide, 6 gas | **Keep apart.** All say "out", but fire wants the door shut behind you, carbon monoxide wants it left open, and the red switch is only for visible smoke or fire |
| 3 heat, 4 cold | Keep apart: other limits, other order |
| 8 storm | Keep. Better split later: forecast on one side; strap alarm, moved house and tingle on the other |
| **5 dark at night, 9 stale air** | **Can become one:** same first act, same rule to stay awake. The daylight half of 5 then goes to the shore power page |
| 7 water | Can leave the bedside set and go to the water pages |
| 10 towing | Belongs in the truck, away from the bed |
| 0, 11, 12 | Keep |
| 13 live or moved house, 14 acid in a drain, new since | Keep |

So twelve cards would hang at the bed instead of fourteen, and no safety rule is lost. **Still to be merged:** the home server and the tests read these pages by name. Judgment of the author and one separate reader; no real stranger has tried it.

## The evening design of 2026-12-25 in the handbook

Branch `gate5/owner-guides`, on main cd2afce6. Every step is on paper; everything is still to be tried.

| Point | What the pages say now | Source |
| --- | --- | --- |
| Towing | Hitch scale 1,070 to 1,225 kg with the house level, else the house stays parked. Front wall and bed deck empty, stairs emptied first. 5 mph bends to shelter stood on card 10 already | `../gate-2/sway-88.md` |
| READY lamp | What keeps it dark. Lit proves nothing yet: the program checks none of it itself | SAF-50 |
| Steps | Both sets hung, locked, pins seen, stepped on before anybody sleeps; one person at a time; whoever needs help on steps sleeps elsewhere; 2.8 m clear behind the house | SAF-40, HZ-75 |
| Battery trips | New page 18: START, wait for its lamp, BOX; flash table; one try. It takes the place of "all hands off" | `../gate-3/wiring-plans.md` |
| Cold | Card 4 had 0 and +5 °C before this round; no page allows -5 or +2 °C | card 4 |
| Lifting | Jack only on the painted spot of the battery's plate; the fire floor is looked at after every lift | `../gate-3/battery-guard.md`, version 3 |
| Garden air | Climate units and exchanger dry; until the gas test nobody stays aboard while a unit dries | `../gate-3/garden-dryer.md` |
| Bed windows in wind | Above 10 m/s the ladders are for fire, smoke, gas, strange smell or hissing, and carbon monoxide | SAF-01, SAF-23, SAF-49 agree |

**One separate reader (Claude, a second program run, no person) asked which line is most likely to hurt somebody:** 13 real findings and 2 doubts, all worked in. Worst: the flash table let owners restart a battery half after heat or gas. Others: a page about storms that seemed to say its wind lines do not count today, a jack ban that pointed at the wrong guard, chocks packed away before the battery start, a drive to the scale before anything was weighed. The corrections still need a second reading.

**For the owners of the designs to settle**

1. **Wiring:** two lamps are called READY, the one in the START button and the one in the cab. **Settled: FULL in the START button, READY in the cab.**
2. **Wiring:** its flash table allows a start after "heat in the bay, gas" once the cause is gone. The page is stricter, by SAF-45 and SAF-50. **Settled the same evening: the wiring table now says the same as the page, and SAF-45 forbids the restart.** **The lock is drawn** (`../gate-3/wiring-plans.md`, "The lock").
3. **Wiring:** shore plug before the start (page 12) or last (wiring plans). Who reads the frame's voltage after the outside start is open as well; the page asks for it. **Settled: plug first, then half A, then B, meter after each; after the outside start the person who pressed reads it.**
4. **Wiring:** its text puts the person at the red switch under the neck. The page lets them stand beside the corner only; the reach is still to be tried. **Settled: the wiring plans say the same now.**
5. **Layout:** the rear steps ride in the aisle, where the two crates stand, and the last person out has no steps at either door. The front steps have no place in the truck. **Settled on paper (DEC-062): the last person leaves by the front steps, which come off last. The places in aisle and truck are still open.**
6. **Shared numbers:** the 10 m/s limit for the window ladders stands in no rule. SAF-40 is the place, exception included. **Settled: it stands in SAF-40.**
7. **Shared numbers, fire:** a blackout nobody switched now sends everybody out (card 5), by the wiring plans; until now people stayed awake beside an open window.

## Catching up with everything merged by 2026-12-27 (2026-12-28)

Branch `gate5/owner-guides-2`, on main c2ab1f71 and on the interior's branch `gate2/plan-5-places` bb86aa15. 44 pages. Every step is on paper; everything is still to be tried.

| Point | What the pages say now | Source |
| --- | --- | --- |
| Steps at both doors | New pages 19 (hanging), 23 (taking off, stowing) and 21 (living with them): landing rail on right after its flight and off right before it; door open on its stay as the landing's other railing; a small child only in an adult's hand until a net hangs; plastic sleeves looked at every year. The last person leaves by the front steps | `../gate-2/door-steps.md` |
| Lifting under the battery | Was in already: the fire floor is looked at after every lift. New: gas pipe test left undone means nobody stays aboard | `../gate-3/battery-guard.md` |
| Testing an alarm | New page 20, for a switch still to be built: once silent, press the reset, then turn the switch back, ten minutes of listening, reset | SAF-45, DEC-064, `software/control/alarm_test.py` |
| 3 °C rule, "too cold outside" | Were in on card 4, quick start, parking and winter page. The winter page has the rule on top now, and the cleaning of the dosing machine follows it | `meltwater.md`, ICD-13 |
| Hot water | Forbidden until the trial at the tap: water page, arriving, quick start, card 7, pages 3, 4, 15, guide 5. The heater stays empty | `../gate-3/wiring-hot-lock.md` |
| No tap until the reset | Card 7 and the water page name every state in which the water lamp is kept dark | the same |
| Plumbing's nine places | Six were in. New: both hoses in summer too, drip water at the site, one climate unit out (card 3, with the gas leak first, because a stopped unit is also its sign) | `../gate-3/plumbing-three-points.md` |
| Packing page (**first state; newest in the section "The stand for the steps" below**) | Rear axle counted again, about 4,050 of 4,100 lb (CALCULATED); **heights provisional** until measured on a real truck: front steps, arms, table in the bed, boxes A and C gone; landing rails, front beam and two folding stools on the cab's rack, 66.8 of 75 kg; nothing on the folded steps in either place, crates on the floor behind the rear ones. New picture `sim/loading/truck-with-steps.svg`; `plan.yaml`, `truck.svg` and `house.svg` still hold the load before. Leg pads beside the jack, rinse tub and two folding cans on the crates. Crates and chairs weigh 30.5 kg; the page said 25 and had left the chairs out | `../gate-2/plan-5-places.md`, `../gate-2/storage.md`, DEC-084 |
| Dosing machine | Pages 3, 14 and 17 say it at the start: both climate units off, gas fans seen running. **The sign at the machine's screen is for the dosing owner** | legal's finding of 2026-12-28, branch `compliance/legal-page-finish`, still to be merged |
| Gas leak at the rear wall | Card 6: the units' own fans stop, the gas fans run on; way out by front door or bed window, the rear glass door only when the front way is blocked. Both signs for that door. Page 21: flames 3 m from the outdoor units (ASSUMED), rear steps empty at the tray alarm. Pages 3, 4, 14, 17: both units off, short visits | climate's `rear-wall-leak.md`, section 8, branch `gate3/climate-leak-paper` 1f9fbabc, still to be merged |
| Electrician's checks | Page 4: cold switches and garden floats twice a year, twin stop wires every year, bar and own padlock at the rear boxes | wiring's `wiring-last-points.md`, branch `gate3/wiring-last-points` 4f9cab82, still to be merged |
| Baking soda, eye rinse water | Page 17: 120 g into half a litre is a stir, for only 48 g dissolve at 20 °C (SOURCED, [96 g a litre](https://www.sciencemadness.org/smwiki/index.php/Sodium_bicarbonate), a hobby chemists' table); cup rinsed into the can. New page 22: the water of an eye rinse goes into two folding cans, 12 L each, for a collection point; the dirty tank is forbidden for it. The garden agrees to folding cans with conditions, all on the page; their trial comes before any acid. The rejected plant food keeps its way into the dirty tank at pH 7 or more | garden's `garden-draft12.md` and `dosing-rejects.md`, branch `gate3/garden-tank-stand` e59484a9, still to be merged |
| Dirty tanks, draining | 2.3 days with two canisters, because taps rest at 75% of the front tank's grey side (guide 5, page 3). Page 11: draining 8.5 minutes in gloves with linked handles, 11.2 with slow hands, 14.2 with single knobs, shower pan and pump, all CALCULATED by hand sums; order of the steps follows plumbing's list. Page 5: two cups through the heater's drain box. **SAF-22 stays unmet** | plumbing's `plumbing-open-points.md`, branch `gate3/plumbing-draft13` 44308753, still to be merged |
| Pipe behind the dosing machine | Page 9, with a pointer on page 4: after the first drive and every year a look with lamp and mirror at the sleeve of return pipe 3532 and the shoe's paint marks. Whether a mirror shows them is for the mock-up. What to do when a mark has turned is our addition, the garden's word is due | garden's note of 2026-12-29, branch `gate3/machine-hold` 609c2e44 |
| The can's way out | Page 17: coupling, hose, drip cup and funnel before the can is pulled, 4 mm under the rails, hollow round the lid dried first; the reverse on the way in. Cleaning and "new water" moved to page 14. The drip cup's drops go into the can before the strip test; more than a few drops mean a leaking coupling, machine off | `dosing-rejects.md`, branch `gate3/garden-tank-stand` 883a126a; `gate3/machine-hold` ff5f3af4 |
| Moving-day clock | The steps have minutes of their own, 20 to take off and 20 to hang (ASSUMED). 100 miles, two people: 18:16 instead of 17:36. Arrive 6 hours before sunset, one with a helper 7 | `../../sim/moving/results.md` |

**One separate reader (Claude, a second program run, no person), before the packing page was changed: 30 findings and 7 doubts. A second one over the mends and the packing page: 12 findings, worst the meter read after somebody had already stepped down, and test gear fetched from under the raised part.** All 30 are worked in, or stand below where another page's owner has to act. Worst: somebody sent over front steps before they were latched, steps handled before the frame was measured, a stopped climate unit treated as a blocked drain although it is also the sign of a gas leak. Of the doubts, the flash code, the shower head and the dark lamp are in. **A third reader, over the packing and steps pages of 2026-12-28 (late evening): 10 findings, worst the flight held by two people with no hand left for the latches, the stop bar out of reach from the ground, and front steps packed before the strap gear that lies under them. All ten are worked in or named below.** **The mends of the second reading, and climate's, wiring's and the garden's rows, are read by their author only, and so are the mends of the third.**

**For the owners of the designs to settle**

1. **Requirements:** nineteen alarms, each with ten minutes of listening, take 3¾ hours, by day, after every move. With that nobody arrives and sleeps on the same day. One shared listening time stands in SAF-45 as a proposal with conditions, out of force.
2. **Requirements:** the standing of SAF-40 still says that the landing has no handrail, and 2.2 to breaking; `door-steps.md` has the rail and 2.9.
3. **Steps:** the landing rail's posts and beam are metal and stand in reach on the way out of a live house. Card 13 says to pass them without touching. Insulate them, or show that they are insulated.
4. **Steps:** the door's stay and the net are still to be drawn. Who opens two latches while two people hold 55 kg? Whoever straps the flight down in the aisle has 26 mm of room on each side.
5. **Wiring:** one word on the panel for "water lamp kept dark, no tap", apart from "lamp failed".
6. **Interior, loading:** the strap gear and battery driver are needed first at a new place, and lie now under the front arms; the rest lies under box D. So the pages pack them once the straps are off, before the truck backs under, and take the arms off first on arrival. The folded front steps stand 4 mm under the neck's lowest swing with ASSUMED heights: measure on a real truck. The four pads for the front legs are back at the curb side beside the jack, in first reach (interior, bb86aa15). Is the rear door's plate a piece of its own (plan-5-places) or part of the flight (door-steps)?
7. **Steps:** boards behind the treads: 171 mm are open between two of them, a small child fits through.
8. **Winter page:** it drains an empty house only for a forecast under -15 °C, the water page after three days away. Older than this round.
9. **CAD, interior:** two tests of `test_parts_library.py` (living, door_steps) fail, and fail the same way on 9905cc00 alone: the parts library drew table, stools and steps at their places before DEC-084. **Settled:** the interior's bb86aa15, joined here, mends both.
10. **Fire:** card 1 sends people awake in a battery fire to the rear glass door when the front door is blocked; climate's sign now says the same for gas, at once and upright under the leak trays. For the fire engineer to agree.
11. **Interior:** crates stay at home until their straps are sized and something stops them. What carries tub, cans, holders and the rail's beam then? And door-steps.md draws plate and flight as one piece, plan-5-places.md packs a plate of its own: the pages leave it out of the list of loose parts until this is settled.
12. **Steps, interior:** the clock of the moving day has 20 minutes for taking off and 20 for hanging both flights. Two stop bars with eight bolts, four blocks and five straps came later and have no minutes yet: a trial with cardboard and sand bags gives them.
13. **Interior, windows:** the glass door has to open and shut from the ground, with its latches checked from inside. ASSUMED until chosen.
14. **Steps, interior, from the reader of 2026-12-28:** who opens pins and latches while two people hold 55 kg; how one person at each end gets the flight over a sill 0.85 m up; whether the four blocks can come out before it; whether both feet of the front stop bar can be reached with the packet in place; a place for the front handrail's posts and all foot panels. Page 23 forbids taking a flight off until a trial has shown the first.
15. **Garden, settled 2026-12-28:** page 22 rinses tub and pump with twice half a litre, at most 12.5 L go into each can, and the cans go out one at a time with shut caps, the empty tub first. New from the garden's reader: a pH strip before pumping, a tray under the filling cans, a loose rain cover outdoors. The strip reads 6 or more, with no upper limit, because spare baking soda alone gives a little over 8 (from memory; the garden agrees). The sheet under the cans: 0.5 mm polyethylene, about 900 x 500, 0.2 kg (ASSUMED), inside the folded tub.

## The stand for the steps (2026-12-29)

On `gate3/collect-after-124` 094eb6be, after the interior's DEC-092 (`../gate-2/steps-on-and-off.md`). **The stop stays, for hanging as well as for taking off:** nobody does either until the stand has passed trials 1 to 7, the front flight trial 8 too, and shell has said yes. The pages show the order those trials will test.

| Page | What it says now |
| --- | --- |
| 23, taking off | A stand with a winch takes 42 kg before a latch opens; strip of paper as the sign, cords clipped on last, blocks, belts, painted mark. Crates between two stop bars, two belts, four loops, straps at 60 kg of pull at most, **two crossed and a third straight along the house over the steps and over the crates each** (y 1,090, shell's be29d809, `../gate-3/shell-open-points.md` section 4e: with one strap lost nothing lifts), 20 mm free to the rear wall. Both people outside; one goes in by the front door |
| 19, hanging | The stand carries, two long boards under the wheels, hook 1 opens only when every wheel stands. Handrail named |
| 8, packing | 512 kg (1,129 lb); rack 74.2 of 75 kg; rear axle 4,160 lb left at least, weighed with a full tank; highest places one by one; ground boards on the front steps |
| 6, 7, 10, 21 | Front steps out of the truck only after boxes and boards; the two long ladders are the slide and go on the rack last; box F goes in after the steps; push the glass door until its stay clicks |

**Wiring's lines, added the same night (`gate3/wiring-post-and-relays` 4fc5989e, `reports/gate-3/wiring-post-and-relays.md`, still to be merged):** the shore plug's hatch is shut right after plugging in (page 12) and looked at in the evening round (page 3); ice off the sill with a broom before anybody bends there (pages 5, 12); the doorway fan's button (card 3); five monthly tries at the dosing machine (page 20, linked from 17), and its lamp after a blackout (page 17). For wiring: page 20 lets the 9 L float stop the feed pump alone, as its section 5 draws it, while its list of tries asks for machine, valve and lamp as well. These lines are read by their author only.

**A separate reader (Claude, a second program run, no person): 15 findings, worst a height limit up to 6 cm too generous on the packing page, ladders on the rack while they are needed as a slide, and a hook that opened before the wheels stood.** Worked in or listed here; the mends are read by their author only.

**Open, for the interior**

1. **Settled by the interior (378c700d):** without the crates the rear handrail (1,005 long) has no place, so both crates always ride along, empty or full. Pages 8 and 23 say it. Driving with them stays forbidden until the pull test.
2. How hands take boards and foot panels off, and put blocks and belts on, while the flight hangs on the stand: the pages say from the side, winch at rest.
3. Can the one on the ground reach the rear stop bar at x 3,834, about 0.8 m inside the door?
4. Where the two stand while the flight is turned in the truck's bed.
5. The stand's minutes: the interior now gives 95 for taking both flights off and 90 for hanging them (`../gate-2/steps-on-and-off.md`), against 20 and 20 in the clock of 18:16. The review of the moving day decides first; until then page 10 says the steps need more.
6. **Settled by the interior:** one landing plate, part of the folded flight; the loose one was a leftover.

Points 4, 12 and 14 above are answered on paper by the stand, apart from the trial.

## Solar panels on the roof only (2026-12-29)

On `gate3/solar-on-roof` ddf641e4, after the owner's decision DEC-093. **The ground panels are out of card 8, pages 1, 2 and 10, guides 1, 5 and 6, the moving-day clock and the service counts.** The evening before a move takes 2 hours 10 in place of 2 hours 50: 24 minutes for the panels, 15 for the dosing machine's bolts, since its holder stays on. The day itself stays at 18:16 for 100 miles. One person alone: set-up 3.2 hours in place of 3.6, pack-down 3.0 in place of 3.4. Every minute ASSUMED.

Page 17 read with the new trough: its water goes into a cup with a sponge **before** the trough comes off, then into the can. Read by its author only.

**A separate reader's findings, passed on by the shared numbers thread, mended the same night on 349bf375:** the leak tape's plug on page 17 (out before the trough, in before the reset) and on page 20 (tape in the tray, tape in the trough, plug, each on its own); the ban on panels on the ground back in guide 5 (SAF-09); what to do when the hitch is too light on page 2; 87 kg of solar panels in guide 4. **Bedtime on a post, second state of the same night:** the evening decides early. A half under 90% at 20:00: leave then. The reading at 22:00, after the last hot water, only confirms; short even then: into the vehicle and leave.

The mark at 20:00 is PROVISIONAL and SIMULATED (`../../sim/controls/evening_mark.py`, nights with a coldest hour from -5 to +10 °C). On a weak or a good post, of the nights that showed 90% at 22:00 none had less than 89% at 20:00. **The price: with the full garden few nights pass.** Denver 57 of 207 on a good post, Phoenix 77 of 110, Minneapolis 4 of 152, Atlanta 3 of 136, Seattle none of 259. **And 90% at 20:00 is no promise:** at 22:00 it still holds on 48 to 95% of such nights on a good post in four cities; Seattle has almost none. Waiting until midnight would pass 146 of 152 in Minneapolis, at the price of leaving at midnight when it fails. The cure is climate's next try, the water heated before dinner. Read by their author only.

## Rear steps out of use (2026-12-29)

**The rear steps stay out of use until a new design has passed its trials.** The outdoor climate units moved 60 mm toward the sun side (climate, `../gate-3/units-inside-width.md` at 01da80ca on `gate3/units-inside-width`, section 3). On paper the landing's handrail now runs 19 mm into them and the stand 35 mm (CALCULATED by climate, read here).

**What follows today: nobody sleeps, cooks or plugs in,** because the pages ask for steps at both doors before each of these. That rule stays as strict as before.

| Page | Now |
| --- | --- |
| 19, 23, 21 | Box at the top: rear flight stays off; the front one's order stays, itself stopped until the stand's trials |
| Signs, page 21 | Inside one sign in place of the gas sign, which returns with the new steps: no steps, a drop of 3 ft (0.85 m), use the front door; blocked: bar off, jump clear, feet together, walk on upright. Outside: keep off |
| Cards 1, 6 | The rear glass door stays the last way when the front is blocked, now with the drop named. Card 13 says how to jump and names the bar |
| 1, 4, guides 1 and 6, first page | "Stopped" or "new design" beside each line that asks for the rear steps; the red bar stays across the open glass door during work under the units |

**The rear door is outside the count of ways out** (`../gate-3/rear-wall-leak.md`): bed windows, front door and bath window carry that count.

**A separate reader (Claude, a second program run, no person) had ten findings, the worst: the fire card sent people to the rear door without a word on the red bar across it.** Nine are worked in, read by their author only. The tenth, "by the front door" in place of "by a door with steps", is left: the words stay right when the rear steps return.

**Open:** when the front legs fail, the rear doorway may stand higher than 0.85 m (no calculation yet). The red bar has to lift off with one hand from inside, in the dark; it has no drawing yet (interior). Where the rear flight is kept meanwhile: page 19 keeps it out of the house. A jump of 0.85 m past two leak trays 528 mm apart is untried.

**Wind without straps:** shell's limit for the house on its own legs on dry ground is 13 m/s in place of 13.5 (4d959df2, CALCULATED). Less 7 for a wrong forecast it gives 6 as before, and card 8 is stricter: without straps nobody sleeps, and everybody leaves at 8. So only the table in [anchors-or-not.md](anchors-or-not.md) changes.

## Wiring's last answers (2026-12-29)

From `../gate-3/solar-on-roof-wiring.md` and `wiring-post-and-relays.md` (7aa739a9, `gate3/wiring-roof-only`); an electrician still has to judge both.

| Page | Now |
| --- | --- |
| 12 | House end first, hatch shut, hands off; the cord goes into the post only when one sits at the meter and the other stands clear; read before and after the breaker. Hatch found open at night: shore off, breaker off, cord out of the post, then shut it |
| 3 | The hatch is looked at from 3 ft (1 m), hands off |
| 17 | Both plugs at the can out first, 15 seconds, then the coupling; both plugs back last. No lamp, no reset on an ordinary day; a real stop still needs the reset |
| 20 | Six tries: tray and trough one after the other |
| Guide 5 | Table anew |

**Guide 5's table was far too kind and is replaced.** It still held the older count with 27 kWh and more sun: 115 days with outside power in Denver, 150 in Atlanta. Wiring's count with six roof panels and 23.6 kWh gives 182 and 278 without a garden, 258 and 329 with the garden's machines (SIMULATED, `electronics/power/roof_split.csv`, read here line by line, run by wiring). Seattle and Phoenix are 241 and 256, Minneapolis 266. The page now says that half the year or more needs a post, and that a heat wave without one means leaving: in Phoenix three days without a post hold in 44 of 100 starts, 35 with a worn battery.

Read by their author only.

## Cold evenings on a post: the cure (2026-12-29)

**Climate ran the count again and it holds; the cure is three steps** (`../gate-3/cold-evenings.md`, 07cbc7bc on `gate3/cold-evenings`, SIMULATED there, read here). The winter page now has the one that belongs to the people: showers, once hot water is allowed, over by 16:00, dishes done by 19:00, hob at most 30 minutes and off by 19:30 (60 minutes until then fail on every cold night, climate's second reader), no hair dryer or big tool on the sockets from 17:00 to 22:00. Card 4 points to it. **The test at 20:00 and 22:00 keeps its words and its strictness.**

| Nights a year that pass at 20:00 and still at 22:00, good post | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Cold nights | 207 | 152 | 259 | 110 | 136 |
| As planned | 55 | 4 | 0 | 75 | 2 |
| Early showers and the post shared 14 and 10 A (wiring's setting, still to be entered) | 200 | 118 | 211 | 110 | 128 |
| Charged to 100% as well (maker's word still to be read) | 207 | 151 | 259 | 110 | 136 |

**What stays hard:** a weak post, a leaky house or a strong tool every evening still sends people away on many nights, and with the first two steps alone 33 nights in Minneapolis and 48 in Seattle pass at 20:00 and fail at 22:00.

## After a fire (2026-12-29)

SAF-45's new sentence (provisional, shared numbers): **after any fire nobody tows the house or sleeps in it until an engineer has looked at the frame's rails,** since this aluminium stays weaker after it has cooled. It stands on card 1 behind going back in, and on top of the page before driving off. The pages say "any fire" and leave out the rule's 150 °C, because nobody at the house can tell how hot a rail was. The time the heat needs past the fire floor (5 to 6 minutes, CALCULATED elsewhere) stands on no page: every handbook page was searched, and none gives minutes to stay.

## Garden water out of every drain (2026-12-29)

**In force at once (SAF-46, HZ-77): water from the garden's three loops is forbidden in every drain, so a house whose loops are filled stays where it is.** The older pages pumped that water into the kitchen sink on moving morning. Found and changed:

| Page | Was | Now |
| --- | --- | --- |
| 9, garden on the road | three tanks into the kitchen sink | box at the top: forbidden, stays in the loops, house stays; whoever wants to move leaves the loops empty |
| 10 and `sim/moving/day.yaml` | "garden tanks down to 12, 8, 5 L", "sink washed" | "forbidden today"; the minutes are kept for the later way outdoors |
| 2, before driving off | tanks at 25 L | loops filled: stay parked |
| 11 and card 4, frost without heat | garden tanks emptied by hand | only the waste tanks; the loops stay full and may freeze |
| 14, 4, the dosing machine's cleaning and "new water" | tub emptied through the funnel | stopped, because the tub may hold garden water; settled the same night, next section: the tub follows the can, and both are forbidden in every drain |
| Card 14 | acid in a drain | garden water in a drain: the same, everybody out (the guides' own strict reading) |
| Guide 4, end of life | | loops: a water specialist takes that water |

**A separate reader (Claude, a second program run, no person) had eight findings, all worked in, read by their author only. The worst: the weekly page still asked for 20 L of garden water to be changed.** Now the change is forbidden there too; the page on the first day says that a filled house stays; card 0 leads garden water in a drain to card 14; spills go into a closed bucket; the clock for dry taps is ruled out at a leak, bad water, salt, any alarm or after the hot water has shut itself off; adapters give way to a cord for each outlet.

**Open:** the loops' overflow pipes end above the garden's floor tray by `../gate-3/garden-interfaces.md`, while ICD-02 calls it still to be designed. How the loops are changed when they are due: today they have no way out, so nobody should fill them who cannot keep them.

## The post's amperes and dry taps (2026-12-29)

Wiring's words (`wiring-program-wires.md`, da71a300, `gate3/wiring-program-wires`), planned: page 12 says that the panel is told the outlet's number, again after every power cut, and that nobody else sets amperes; 12 A for half A alone on 20 or 15, 14 and 10 A on 30. Card 7 names the wind-up clock in the water bay for dry taps after the control program stopped: leak first, and with a dark water lamp no tap.

## Dosing water, showers and outside hoses (2026-12-29)

After plumbing's page `../gate-3/garden-water-out.md` and the stricter SAF-46. **In force today: no loop is filled, no acid comes aboard, the dosing machine stays off, nobody showers, and outside hoses are touched only while the shore plug is out.**

| Page | Now |
| --- | --- |
| 17, 3, 14, label in for-engineers | the can's and the tub's water is forbidden in every drain and both dirty tanks, also at pH 7; soda and strip stay; later a hand pump into the port at the garden's front (planned) |
| 9, 1, guide 1 | loops stay empty until their own way straight outdoors is built and tried |
| Card 14, found from card 0 | new part "A drain gurgles, or it smells of sewer": the same steps at once: everybody out, doors open, water off only if it is on the way, no stop at a window (SAF-46, FM-W57); afterwards no water into any drain until a plumber has looked at the vents |
| Card 14, 7, page 15, guide 1 | nobody showers before the roof vents of both dirty tanks stand and are tried (FM-W57) |
| 1, 3, card 3, guide 1 | outside hoses and emptying a tank: only with the shore plug out |

| 15 | new list for emptying the dirty tanks: everybody out, breaker off, cord out at the post, garden first, dirty tanks last, valves shut, cord in, panel told again |

**Plumbing keeps the strict line "garden water in a drain: everybody out"** (bae47473): a litre adds little, yet nobody can see how much acid came with it. Rinsing hands or a harvested plant is outside it. The cleaning tub follows the can's rule: 120 g of soda, hand meter 7 or more, hand pump, 1 L of clean water.

**A separate reader (Claude, a second program run, no person): eight findings, worked in, read by their author only.** The worst: frost draining and emptying the tanks with the shore plug still in; weekly pages that still ran the dosing machine.

**Open:** draining in frost with the plug out also ends the heat, so it is the last job before leaving. The unused shower pipe is settled below. An electrician decides on outside work on the house's own power.

**Second round, from the shared numbers thread's reader:** page 12 now says 12 A for each half, 14 and 10 only later and by the program (DEC-096), and forbids setting amperes by hand. Page 8 names the newest packing list (421 kg, `loading-plan.md`) at its top and says that the house's weight holds only with the crates' things and both chairs in the truck; its own lines are the older list with the front steps, whose heights and small parts were shortened. Pages 19, 21 and 23 name DEC-097 as the design that replaces the old flights.

**The unused shower pipe (plumbing's answer, 2026-12-29, on paper, for a water specialist to confirm):** every 3 days 1 L cold through the shower, head low inside a bucket so that nobody breathes spray, bucket poured outdoors. About 0.3 L stands in pipe and hose (ASSUMED). Draining is the worse way: it empties the basin's branch too and ends in bottled water only. Page 3 says it, and asks for little water into any drain with the window open, since each litre in pushes a litre of the tank's air out. By the guides' own reading, the minute at each cold tap on card 7 and page 15 goes into a bucket too. SAF-12's automatic flush stays UNMET: this is done by hand.

## Starting the battery: both halves fill together (2026-12-29)

Page 18 follows wiring's `reports/gate-4/wiring-start-and-contacts.md` (branch gate4/wiring-start-and-contacts, df517c7a): both STARTs together, both FULL lamps after about 3 minutes (CALCULATED), dark after 4½ minutes means locked and professional, 45 minutes of waiting after a filling stopped halfway. **On paper; nobody switches on by this page yet.** Two strict readings, confirmed by wiring: with one half locked the other stays off too, and the meter is read between half A and half B. The 2 m to the power bay are wiring's guess (ASSUMED); the inside buttons are about 1 m from the bay's front end (CALCULATED from the drawn places), so the person presses START, steps back, and returns for BOX for a few seconds with the bay's cover shut. An electrician judges that before anybody starts. For the bench trial: both FULL lamps have to be told apart from 2 m. The moving-day clock keeps its longer minutes for the start until a bench trial.
