# Windows, rear glass door and front door

> **Floor plan 5 (2026-12-25, `gate2/interior-short` fffbbb7e): the garden window is shorter.** Hole 1,435 x 1,500 mm, x 1,665 to 3,100, 2.15 m² instead of 2.78. **67 kg (63 to 73) instead of 86,** about $1,500 instead of 1,900 (ASSUMED). The dosing machine moved forward, so the garden's rear end now meets solid wall. The figures below follow the new size; the two sections on reserves keep the old one and say so.

**Question:** which real windows and doors can be ordered, and where must we build the frame ourselves? (SYS-005, SYS-011, SAF-08, SAF-40)

**Answer, provisional (DEC-049).** Garden and kitchen window can be bought. For the three escape windows no public page confirms one that fits, so we build the frame and buy the glass. The two doors are our own because bought ones are 10 to 14 kg heavier each.

| Opening | Choice | Inside pane | Weight | Against the weight list | Heat loss, W/m²K |
| --- | --- | --- | --- | --- | --- |
| Garden window, fixed | bought: [Alpen Zenith ZR-6](https://www.thinkalpen.com/zenith-residential-windows), glass fibre, thin triple glass, outer pane 3.9 mm | laminated | 67 kg | +5 | 0.79 |
| Kitchen window, fixed | the same maker, with a breathing tube | laminated | 16 kg | -1 | 0.88 |
| Both bed windows | **our own frame**, bought triple glass, side hinged, one push | laminated | 31 kg each | +6 each | 1.09 |
| Bath window | the same frame | tempered | 25 kg | 0 | 1.10 |
| Rear glass door | **our own frame**, bought triple glass, push bar, three latches | tempered | 44 kg | 0 | 1.02 |
| Front door | **our own**, a flat foam leaf with push bar, three latches | none | 33 kg | +5 | still to be calculated |

**Windows and rear door together 214 kg (201 to 233), 16 kg over the weight list** (CALCULATED; frame weights of bought products are ASSUMED, no maker publishes them). **Average heat loss 0.97 with the breathing tube, over the 0.9 asked:** our own frames cost warmth. With the bought rear door it would be about 0.92 and 14 kg more.

**One more lighter way:** a tempered instead of laminated inside pane at the garden window saves 19 kg. If it breaks: the pieces are small and dull but fall on whoever sits or works beside it, and into the plants, whose food must then be thrown away; the thin middle pane may leave sharp pieces. For people on the road nothing changes, because the outside pane is tempered either way and drops small pieces when a stone breaks it. It is weaker too: with its 3.2 mm outer pane it reaches 2.2 times the road wind, against 3.3. My advice: keep laminated unless the last 19 kg are needed.

**The bed windows now have one agreed design on paper, latches and flap included.** Whether they count as ways out is for the fire and safety studies to say. No sample is built, and the push at the bar is still to be measured.

![Escape window](../../sim/windows/escape-window.svg)

Numbers: `sim/windows/results.md`, CALCULATED by `windows.py` from `windows.yaml`, where every input has its label. Parts: `sim/windows/parts.csv`. Holes are ASSUMED sizes from the shorter gooseneck's plan. Web pages were read by a page reader on 2026-12-25; no maker was contacted.

## Why we build the escape windows

The rule asks for a way out within 10 s, at 89 N or less, without a key, for an oval of 610 x 432 mm (SYS-011), and for no wet surface in frost (SYS-005). On top of that we want a side hinge, because a sleeper cannot hold a heavy top-hung window up while climbing out. A handle and then a push would be allowed; ours is a flap and then a push. **No page confirms all of this for one product.** Asking the makers could change the answer.

| Real product | Size | Way out | Heat loss, W/m²K | Weight | Price | Why not |
| --- | --- | --- | --- | --- | --- | --- |
| US camper exit windows, for example [Motion Windows](https://www.motionwindows.com/rv-windows/) | any | yes, sold for it | not given | not given | on request | Hinge and heat loss not on the page; to be asked |
| [KCT](https://www.toe-experience.com/expeditionsmobil-echtglas-fenster/kct-fenster/kct-hartglas-fenster/kct-hartglasluke/kct-syslock-schlie%C3%9Fsystem/kct-bullauge/kct-flanschgriff/kct-griffmulde/kct-profi/kct-einbauservice/kct-service/) for expedition trucks, real glass | list up to 1,400 x 600 mm, others to order | not named as one | [1.3](https://fantastischfrei.de/der-grosse-vergleich-der-fenster-im-expeditionsmobil-fenster-im-wohnmobil-1) | [11 to 29 kg](https://www.kctechnik.de/KCT-Katalog.pdf) | €2,850 for 1,000 x 600 | No side hinge and no size of 950 x 800 found. **First fallback for the beds** |
| [EW3](https://www.ew3.de/details-1) | up to 1,400 x 600 mm, others to order | not named | 1.0 in the glass | about 17 kg for 850 x 500 | not given | the same |
| [Outbound](https://www.outbound.eu/products/windows/) | glass up to 990 x 600 mm or 1,700 x 550 | not named | [3](https://fantastischfrei.de/der-grosse-vergleich-der-fenster-im-expeditionsmobil-fenster-im-wohnmobil-1) | 19 kg for 990 x 600 | €976 plus tax | Top hinged, no other sizes, too cold |
| [Arctic Tern](https://campervan-hq.com/products/double-pane-rv-window-550x700mm), acrylic | 550 x 700 mm | not named | not given | 7.5 kg | $778 | Top hinged, opens 60° only, too small |
| [Marvin push-out casement](https://marvin.com/f/1019562/x/95e917107b/adm-ultimate-casement-awning-push-out.pdf) for houses | custom | frame less 157 x 103 mm | still to be read | not given | not given | No spring that swings it open; size table, weight and heat loss could not be read. **Second fallback** |
| Alpen or [Cascadia](https://www.phius.org/products/w-101150) casement for houses | at most 914 mm wide | Alpen by a crank; Cascadia's handle not given | 0.9 | not given | not given | Bed holes are 950 wide; Alpen's casement may not be wider than high |

## Frame, latches and hinges

- **Section:** leaf 34 x 70 mm and fixed frame 30 x 70 mm, each of 3.2 mm glass-fibre sheet glued round a foam bar. The side that opens is slanted by 10 mm, so it cannot jam. Three hollow rubber seals.
- **Dry in frost:** coldest spot inside 15.5 °C at -10 °C outside, dew point 11.6 (SIMULATED as a flat cut, same grid as the shell study, finer grid agrees). In the corners about 14.2 by the shell study's ratio, still dry. The rear door uses the same section; the bought frames and the front door have no such sum yet. The thin triple glass is 1.2 K warmer at the edge than the vacuum glass planned before.
- **Way out:** beds 774 x 712 mm, bath 484 x 1,072 mm (CALCULATED; 32 mm less than at first, because the latches' brackets stand into the way).
- **Glass, agreed with the bed fire study (judgment, not a test):** laminated at the beds, two tempered sheets glued together, meant to hold a sleeper back over a drop of 2.3 m after it breaks. **Still to be shown:** with both sheets broken two tempered sheets on a soft plastic can sag out of the frame (the build plan study's judgment, still to be looked up). The order asks for a stiffer plastic or one heat-strengthened sheet, and a test; until then [bars on the leaf](#holding-a-sleeper-back-without-the-glass) are proposed. The garden window's inner side has the same gap. Tempered at bath and rear door, with a small glass hammer beside each as a last resort. **Breaking glass counts nowhere as a way out:** SYS-011 allows no tools.
  - No hammer at the beds, and on the emergency card: "Breaking this glass does not let you out. If the window is stuck, use the other one."
  - So latches and the second bed window carry the whole load. For a jammed latch there is the red handle, below.
  - Rescuers cannot quickly break in through the bed windows. Mark on the outside which glass is tempered. A fire engineer should judge this.
- **Three car-type latches in two stages on each opening,** at the corners and in the middle, agreed with the latch study (`reports/gate-2/latches-and-hinges.md`, on its own branch). The latch side pulls with 1.4 kN at the windows and 2.1 at the rear door; with an end one open, the middle one carries all of it. **So each latch must hold at least 6.7 kN,** as the latch study assumed: then one latch alone has 3.2 times at the rear door and 3.6 at the windows in the upper case. The bracket it hooks on holds less, 2.0 and 2.4 times (below). The Southco R4-10 named here before breaks at 3.6 kN and is out.
- **Three hinges as well,** because SAF-08 also covers a hinge that opens.
- **With one corner latch or hinge open** the loose corner moves 5 mm at the beds, 11 at the bath; with the middle one open the edge bows 6 at most (CALCULATED; the glass is not counted as a help, the leaf's twist is left out).
- **The rear door's frame was far too soft:** 59 mm. So both of its uprights get two pultruded carbon strips, 8 x 7 mm, just under the sheet on the outer and inner side. Then it is 18 mm, 11 with the middle one open, of 20 allowed (limit ASSUMED). They weigh 0.6 kg. They are narrow because beside the glass there are only 9.6 mm of room, and so that no screw cuts them. They run along the frame, not across, so they add no cold bridge. Twist is left out of the count, so a sample must show the 18 mm.
- **Closing:** three seals may need about 360 N by hand for the last millimetres (ASSUMED in the latch study). So: the softest hollow seals, a pull handle, and a light at the bed that shows "fully shut", because the window is tried every evening after arrival.

**What stops window and doors opening by accident,** agreed with the latch, bed fire and ladder studies:

1. **A red flap over the push bar** that glows in the dark. While it is down it blocks the bar, so two things must happen. Lifted and pushed with one hand, 2 seconds more, plus 1 for the bar at the rear half (planning figures of the bed fire study, ASSUMED).
2. **A cable from the bar to each latch, and a small red pull at each latch that stays drawn,** at bath and doors, so that one person can free all three one after the other when the bar is jammed. **The bed windows have one red handle instead** (next section). An ordinary pull would let a latch catch again. A drawn pull clicks in, shows red, keeps the "fully shut" light off and is pushed back by hand. This is still to be tried. A latch that jams itself keeps bath window or door shut: then another way out is the way.
3. **The second stage of each latch** catches the window about 8 mm further out. It is an extra, not counted as a hold.
4. **No separate catch at 100 mm and no lock outside.** The window would hit such a catch with 15 to 20 kN at speed, and a forgotten lock would shut people in. Both were asked for before and are dropped.
5. **What remains:** the bar is one part that frees all three latches. If the flap breaks or stands open on the road, one bump opens the window. So the flap gets a contact too, and the cab shows it.
6. **Push at the bar 50 to 60 N,** never over 89. This is a rough estimate of the latch study and **must be measured,** also in the second stage, in frost and with the wind pulling.
7. No child sleeps in that bed for now.

**Kept free for the escape ladder** (ladder study): a post to hold on to, fixed to the wall 40 mm behind the window's rear edge in two sockets 0.8 m apart; two flush plates 0.19 m under the sill, and a grab bar inside on each side. The opening leaf reaches at most 5 mm past its shut edge, so it passes the post by about 70 mm (CALCULATED). **No shutter under the roof panels:** cross strips leave no room, and the 29 mm must stay open for cooling.

Each latch gets a contact that says "fully shut" in the cab. Rear and front door get the same flap, cables and contacts. The framed screens come off for the drive until a sample has shown that the fabric stays in.

## A jammed bed window: one red handle

**Answer: it helps, but does not close the gap. About 62 s until the second person is outside (ASSUMED times), 60 asked, 69 to 71 when one climbs through the other window.** Because 62 is a middle value, many cases would still take longer than 60. In calm weather the gas spring swings the freed window open by itself, which could save the last push, 2 s. Waking takes 20 s of it, opening and climbing through 10 each, the ladder 8 (ladder study); a faster ladder is not in sight. **Only a trial in the dark can tell.**

![One handle for a jammed window](../../sim/windows/release.svg)

Each latch hangs on two headed studs in a slide on the window's leaf. The handle draws the three slides by 15 mm through a rod, and they stay drawn. Then the leaf goes, and a stuck latch stays on its striker at the fixed frame. The bar's cables end in pushers on the leaf that only touch the latch, and the contacts pull apart, so nothing ties the leaf to a stuck latch. It works whether bar, cable or latch is jammed (`sim/windows/release.md`, CALCULATED from ASSUMED sizes):

- **Hand force for all three slides together, seals and 18 m/s of wind pulling:** 21 N, 31 with dirty slides. **With 100 kg leaning at the glass edge beside the latches: 41 N, 72 dirty; 89 allowed** (30% lost in rod and lever, ASSUMED). **With the liner worn off it is 102 and fails,** so a worn liner is a broken window. Two people leaning there fail too.
  - What brought it down: slide faces with a bonded, woven PTFE liner on metal (friction 0.10, dirty 0.20, ASSUMED, to be measured, also after months under load), under it hard-coated metal that is unlike the studs', or they can seize; and a longer lever, 14 to 1, so the hand's way is 210 mm instead of 150.
  - **The lever is only a number so far.** No lever or cord drum is drawn for that place; 1 mm of play in it costs 14 mm of the hand's way. The slides need 17 to 18 mm of possible stroke instead of 15.
  - The liner is looked at once a year, and the pull is measured then. Frozen slides are not covered; they sit on the warm side of the seals. **A bent or frozen leaf stays shut with this handle too.** The trial needs somebody weak, one hand, lying on their side.
- **It holds 6.7 kN at each latch,** 2.4 times to yield or more, **if the latch's claw grips between the two studs.** Beside them it would lever: about 15 kN on one stud and more than 89 N at the hand (found by the latch study in the first drawing).
- **Fixing in the leaf:** never in the 3.2 mm sheet alone. Bolts through a plate behind it, or into the solid upright. Still to be worked out, and open for every latch and hinge here.
- **The strikers of all openings are levers too:** the claw sits 46 mm in from the frame's edge. A stainless bracket of 40 x 16 mm (12 before) bears 7.6 kN there, 4.2 times the whole latch side of a bed or bath window in the upper wind case and 3.6 times at the rear door. It adds about 0.2 kg an opening, not in the 201 kg. At a bed window the thicker one is needed for a body: with 3 kN on the flap near the latches 2.3 times to yield, with the thrown body 1.1. So the latch's 6.7 kN is now the weakest known link. Its bolts, some 30 mm apart, would be pulled with about 6.6 kN at 4.3 kN on the claw (hand sum of the latch study), so more now: to be worked out again. The front door needs a thicker one. How the brackets hold in the frame is still to be worked out.
- **Half home:** the "fully shut" light also reads all three slides, and the evening check covers them. That shows that they are shut, not that they still move: draw them once at every long stay.
- **It does not open by itself:** each slide has its own spring, 3 times stronger than a shake of 3 g, rod and loop 2 times, if the loop weighs no more than 60 g, because its mass counts fourteen times; a shaking test must confirm it. The rod can only push, so if it breaks nothing opens, and one failed slide frees one latch only.
- **Pulled on the road, the window would fly open:** nothing holds the leaf at the latch side then, and at the loop the springs put up only about 8 N. **So a pin inside blocks the rod for driving.** It carries a contact: the cab warns if it is out on the road, and at rest the "fully shut" light stays off while it is in. A forgotten pin locks nobody in, because the push bar opens the window as always; only the help for a jam is missing. A contact alone would hold nothing, and a second catch on the leaf would be one more part that can jam in a fire.
- **At rest a child or a sleeper could pull it.** Then the window swings open over a drop of 2.3 m. The cover must need a deliberate move; no child sleeps there for now.
- **Handle and rod are a second single part that frees everything.** So it has its own cover, latched for driving, with a contact to the cab, its own way apart from the bar's cables, and its place at the low end of the rod, 1,515 mm above the house floor: 0.17 m above the mattress, under the smoke and under the bars. The bed fire study asks for that, because somebody who lies on the flap must reach it. **The price: it is now where a sleeping hand or a blanket can reach it,** so the cover must need a deliberate move, and that is still to be drawn. It is a loop to pull, so that it feels different from the bar in the dark.
- **From outside** nothing can be reached: all of it lies inside the inner seal. A wire past the seals is still to be tried.
- **Left behind on the frame:** three latches, 754 mm of way left of 774. They need round covers, so that clothes do not catch.
- Weight 1.1 kg a window.

| Way to free a jammed window | For | Against |
| --- | --- | --- |
| **Latches let go of the leaf, one handle** | frees a jammed bar, cable or latch, not a bent or frozen leaf; leaf stays on its hinges | three slides to build and to test |
| Strikers let go of the frame | the same | a striker that leaves with the leaf hits the seal strip; the way gets about 35 mm narrower |
| The push bar, pushed further, draws the slides | no searching, saves perhaps 3 to 4 s | 48 mm more of push, 69 with the liner worn off; the bar is 45 mm deep. And one jammed bar stops both |
| Hinge pins pulled out | simple | a leaf of 30 kg falls 2.4 m, onto the ladder or a person; on the road a wrong pull loses the window |

**SYS-011 stays unmet, SAF-10 too** (bed fire study, by message): the bed windows are the planned ways out in size, place and way of opening, not shown ones. Missing: the push measured on a sample with frost and wind, trials in the dark, a fire engineer. **Wind limits for sleeping, provisional (anchor study, 2026-12-25): only up to a forecast gust of 8 m/s with six straps, 3 without straps; alarm at a real 12 (8 without straps), everybody out before a real 15.** So the push by hand has to work up to 15; that 89 N still open the window at 18 is a reserve.

## Does anything collide when a window opens fully?

Checked by reading and by a plan-view sum (`sim/windows/clash.md`, CALCULATED): leaf, sun screen, hinge, bar, flap and latch, turned from shut to 105°, against everything that stands still. 3 mm of sag still come off the figures. **Nothing collides if the rules on the right are kept. Two arrangements would have collided.**

| Pair | Least room | Result, and the rule |
| --- | --- | --- |
| Latch and seal strip on the fixed frame | 5 mm | **Collided** with the latch 3 mm from the strip. Rule: 12 mm |
| Latch at the top and gas spring, bath | overlap seen from above | **Collides if at the same height.** Rule: the top latch starts at least 100 mm below the head of the hole, on every window |
| Lifted flap and strikers | bath 5, beds 12, rear door 8 mm | Free, if it stands out no more than 35 mm. Better fold flat |
| Lifted flap and the way out, bath | 457 mm left, 432 asked | Enough; folded flat 484 |
| Push bar and strikers | 15 mm or more | Free, if the bar ends 100 mm before the edge of the hole |
| Sun screen and wall or frame | 6 mm shut, 32 open | Free: it turns with the leaf |
| Sun screen and hinges | 2.9 mm under the screen's frame | **Tight.** Hinge plates on the leaf at most 2.5 mm thick, countersunk; the screen's spacers beside them, not on them |
| Sun screen and latches, bar, flap | other side of the glass | Free. At the rear door no outside handle has a place yet |
| Middle hinge | as the other two | Free, if all three pins are in one line; otherwise the leaf jams |
| Leaf and the ladder's post | 71 mm | Free |
| Leaf and ladder below the sill | about 95 mm at the bath, 125 at the beds | Free: rails end 60 and 90 mm below the sill, the leaf starts 36 above it |
| Latch pulls and the grab bar on that side | 6 mm at the bath | **A hand does not fit.** **Chosen, still to be drawn:** a fixed bar sunk into the bath wall, see [the grip](#the-grip-beside-the-bath-window) |
| Rollers | only at garden window and skylight, which do not open | Free |
| Bed curtain or blind | none drawn at these windows | If one is added, it may not hang over flap, pulls or latches |

Left out: soft seals, screw heads, cables, ice, the open leaf against ground panels, straps, truck and steps. Latch sizes are ASSUMED. A sample must show it.

## The grip beside the bath window

**Chosen, provisional: a fixed bar sunk into the bath wall, flush with it. Nothing folds, nothing sticks out. The level bar under the sill stays as well.**

| Way | In the way out | For | Against |
| --- | --- | --- | --- |
| Bar on the wall, x 1,110 to 1,140 | in front of the last 50 of the hole's 660, 20 beside the clear opening, which ends at 1,090 | simple | hip, coat or a helper's arm catches on it; a hand does not fit past the latch pulls |
| Fold-flat bar | none while flat | full grip | must be found and turned in the dark, may hang loose or freeze up with lime; left open it stands in the way |
| **Bar sunk into the wall** | **none** | **always there, full grip, no moving part** | **70 further from the opening (90 instead of 20), so harder to find for somebody already outside who reaches back;** a slot in a wall of 30, a box behind it, about 43 less in the cupboard there |
| Level bar only | none | lightest | nothing to hold while stepping up onto the cabinet, 450 high, with wet feet |

- **Sizes, mm in the plan's measure:** upright bar of 30, x 1,180 to 1,210, middle at y 165, grip from z 960 to 1,460. Closed box behind it, x 1,180 to 1,255, y 105 to 225, z 930 to 1,490. That leaves 45 for the fingers behind the bar and at both sides.
- **Still to be drawn:** floor plan and ladder page still show the bar on the wall.
- **Cupboard behind:** it loses about 43 x 126 x 566 with a box wall of 3, at its front end, well above the dryer (up to z 610).
- **Clear opening:** stays 484 x 1,072, or 457 with the lifted flap, 432 asked (CALCULATED).
- **Must have:** both ends fixed to solid inlays above and below the slot, which also carry the wall's cut edge; 0.9 kN at each end, times 1.5 (ASSUMED here; the ladder study asks 0.9 at the wall's upper and lower fixing). The box is watertight and its floor slopes to the bath. Bar white or glowing on a dark box, so that it is seen in the dark. No metal through to the frame.
- **Weight:** about 1 kg more than a bar on the wall (ASSUMED).
- **Still to be shown:** the cut wall is still to be calculated, and nobody has tried the grip. It belongs in the ladder's trial, wet and in the dark. If a hand can't find or hold it there, also reaching back in from the ladder, the fold-flat bar comes next. **It does not make the bath window a shown way out.**

## Is the garden's wind factor high enough?

**Yes for the road and for a truck beside it, with everything shut, the shorter window and an outer pane of 3.9 mm. Not for every case:** a very close truck with a window left open as well, in frost, is not covered.

The order sheet asks for 1.6 out and 1.2 in, not for the worst rows below (1.83 out, 1.47 in). Our own pane sum covers those two, but the maker's proof would not. **To be settled before the sheet goes out.**

 1.3 outwards was too low beside a truck, so 1.6 is counted (1.55 for the longer window; a smaller one sees slightly stronger gusts). The pane went from 3.2 to 3.9 mm for the longer window and stays: it costs 3 kg, and 3.2 mm would again fall short in frost with a very close truck or a window left open. That the maker offers it is ASSUMED. Sums: `sim/windows/side-wind.md`, CALCULATED; a separate reviewer checked the first version, found that the worst cases had not been added up. A second one calculated the new pane anew with a different method: the limits hold within 2%; the 7 findings are worked in.

| Case, as a share of the rule's wind pressure | Pull or push | Twice the strength holds up to: new pane | old pane |
| --- | --- | --- | --- |
| Road, 105 km/h and 20 m/s head wind | pull 1.0 to 1.2 | 1.9 to 2.8 | 1.8 to 2.5 |
| A truck overtakes a lane apart in that wind | pull **1.5** | the same: enough | the same: enough |
| A truck overtakes within 0.8 m in that wind | pull **1.8** | enough, 2.1 times at -30 °C | a hair short at -30 °C and high up in the sun, 1.95 to 1.99 times |
| A window or door left open towards the wind while driving | pull **1.7**, with a truck close by about 2.4 | enough alone; **with the truck not enough in frost,** 1.6 to 1.9 times | enough alone; with the truck 1.5 to 1.7 times in frost |
| Parked, 45 m/s straight on the window | push 1.0 | 1.4 to 3.6 | 1.1 to 3.2 |
| The same with a window left open on the far side | push 1.5 | a hair short at -30 °C, 1.97 times | not enough in frost, 1.5 to 1.8 times |

In none of these cases does the sum say that the two strong panes break, as long as the seal is tight. What is lost in the cases marked is part of the double strength that SAF-08 asks. The frost numbers are cautious: they let the two glued inner sheets slide freely. Fully glued, all cases of a truck pass.

**Two weak spots a second reviewer found, now calculated by two methods each** (`sim/windows/thin-pane.md`, sums of shapes and a grid of points, up to 19% apart at the highest loads; not reviewed separately):

1. **The thin middle pane, 1.1 mm.** If both halves of the gap are closed for themselves, it sees 8 MPa at the road wind, 11 with a truck a lane apart, 13 with one very close. Plain glass takes about 23 in a short gust (from memory). So it holds each wind once and the road wind twice (17 to 19), but **not twice at sea level with a truck beside it** (23 to 35) or in a parked storm with a window open (25 to 32). It never touches its neighbours (3.9 mm left at least). If it breaks, the pieces stay between two whole panes: warmth is lost, nobody is hit. **Two cures without weight, to ask the maker:** the thin pane strengthened, or a small opening that joins both halves, then it carries almost nothing.
2. **A failed seal.** The worst leak goes to the room, then the outer pane carries the wind alone: 2.0 to 2.4 times at the road wind, 1.3 to 1.6 beside a very close truck. If the leak goes outdoors, the inner pair has 2.7 to 3.4 and 1.8 to 2.2 times. By these sums it holds, but beside a truck not with the double strength of SAF-08. **So: a garden window that fogs between the panes is replaced before the next long tow; until then never in strong wind or frost.**

**For the towing guide and the storm card (their owners decide):** in strong wind let trucks pass at a full lane's distance; all windows and doors shut before a storm and before every drive.

| Source | Shape, and how far it is ours | What it says (share of the wind's pressure) |
| --- | --- | --- |
| [Building code EN 1991-1-4](https://structuraldynamics.ulb.be/DOS/en.1991.1.4.2005.pdf), table 7.1 | Sharp-edged boxes on the ground, any wind up to 45° from the wall. Like the house when parked; no gap below, no truck ahead | Pull 1.2 (small parts 1.4) on the first 0.5 m behind the edge, 0.8 (1.1) up to 2.4 m, 0.5 behind that. Push 0.8 (1.0) |
| [Test house at Silsoe](https://eprints.soton.ac.uk/493315/1/06-Four_page_paper_for_WES2024_-_CorrectTemplate.pdf), 6 m cube, real size, MEASURED | Sharp box, one place on the side wall, one-hour mean. Shorter than ours, on the ground | Pull 0.70, 0.84 or 0.98, depending on which still pressure one counts from |
| [Lorry box, model 1:6](https://eprints.soton.ac.uk/461214/1/347729.pdf), MEASURED | Sharp box behind a cab, no side wind. **Nearest to ours in front, but seen on the roof, not the side** | The torn-off air lies down again 0.9 to 1.4 m behind the edge at real size. Our glass begins at 1.67 m |
| [Trains that meet](https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/3982/DOT-FRA-ORD-99-11.pdf), partly MEASURED | Long box, 0.76 m apart, closer than two road lanes | Swing 0.4 to 0.8 at the windows; two thirds of it pull, as the report assumes. 0.3 from a blunt nose, given for people 1.0 m beside the track |
| [Car beside a truck](https://www.sciencedirect.com/science/article/pii/S2950601826000102), model 1:16, MEASURED | A car, not a box; wind straight from the side | The side towards the truck goes from 0.06 push to 0.83 pull |

Five more papers on lorries, containers and trains show the sides only as pictures, which could not be read here. **No source has our shape:** the step of the neck, the bed box 2.4 m ahead, the open space below. A wind simulation of our own shape is still wanted before the glass is ordered.

- **Cures compared, for the longer window of 1,850 mm:** outer pane 3.9 mm, 4 kg: chosen. Outer pane 4.8 mm, 9 kg: holds 1.8 down to -20 °C. Both inner sheets thicker too, 12 kg: holds 1.8 everywhere, the way to go if the simulation finds more. A bar in the middle costs light and a new frame, still to be worked out.
- **Counted on top:** pressure inside the house, 0.2 out and 0.3 in, with windows shut.
- **Air:** the older sum took the same air everywhere. Cold air at the sea is 9 to 18% heavier, thin air at 2,600 m 23 to 26% lighter.
- **SAF-08's 20 m/s** is a gust (coordinator, 2026-12-25; the rule still has to say so).

## Fresh air for the kitchen hood

**None of our windows should stand open for it. Recommended: a small flap of its own, 500 x 200 mm, hinged at the top, on the sun side behind the garden window.** Provisional; the climate study decides how much air, how warm and where. The hood takes 95 L/s. All numbers CALCULATED by hand unless marked; still to be reviewed.

| Way in for the air | Gap needed at 6 Pa | Rain | Frost, night, wind | Verdict |
| --- | --- | --- | --- | --- |
| Kitchen or garden window | fixed glass | | | no |
| Bed window | 36 mm | runs in at the top, onto the bed | cold air over the sleepers; the bed door shuts at every smoke alarm and cuts the air off | no |
| Bath window | 34 mm | runs in at the top, over the shower | air only with the bath door open | by hand, awake, dry and calm |
| Rear glass door | 23 mm | runs in at the top, onto the floor | nearest to the kitchen, but anyone can reach in | by hand, awake, dry and calm |
| **Flap of its own** | hole 500 x 200, insect mesh | the flap is its own roof | spring shuts it; no way out touched | **recommended** |
| Round duct with shutter, 200 mm | about 14 Pa | needs a hood outside | the hood gets weaker and louder | second best |

- **Why not a window on a stay:** all windows that open are ways out. A gust of 18 m/s pulls at the edge of the rear door with about 150 N (pull factor 1.0, ASSUMED). A stay that holds this does not give way to the 89 N that a person may need at most, so it would have to be tied into the push bar: a new part in every way out that can jam.
- **What a window can do today:** stand fully open on its gas spring, by day, with somebody awake and the wind under about 11 m/s.
- **The flap:** opens 60°, about 3 kg with frame, mesh, spring and motor (ASSUMED). The motor holds it open; without power, or at a gas or smoke alarm, the spring shuts it. The hood starts only when the flap's contact says "open".
- **Against driving off:** the hood is off and the flap shut without the parked signal; its contact joins the "fully shut" light in the cab, like every window. That is a warning, it does not hold the truck. Shut, it needs a latch for the road and a soft seal. Neither is drawn.
- **Ice:** a frozen flap stays shut, so the hood stays off and says why. Ice while it is open can keep it from shutting: the light must show it, and a hand must be able to pull it shut from inside.
- **Asleep:** nobody cooks, the hood is off, the flap is shut. It is no fresh air for the night; that is the air exchanger's work.
- **Cold:** 95 L/s of air at -10 °C needs about 3.7 kW to reach 20 °C, more than the whole house loses in deep cold (2.8 to 3.2 kW, heat study). In frost: hood on its lowest step and short. The flap does not solve this.
- **Place first looked at, out if a battery sits below it (see "The glass way out in a long side"):** sun-side wall, x 3,850 to 4,350, height 1,950 to 2,150, above the dosing machine; 330 mm to the garden window and to the rear corner. The hood blows out on the other side of the house. **The diesel cans hang on this same wall when parked: they or the flap must move,** and the heater's exhaust leaves on this side too, so heater and hood stay shut out against each other.

## List for the third version of the plan

**Windows, rear door and air flap together 201 kg (189 to 219), without the kitchen window; front door 33 kg on its own line.** Holes, edges, weights and hinge sides: `sim/windows/version-3.md` and `.csv`. The weight list has 181 kg for the same openings at these sizes, so 20 over. The plastic sheet in the laminated glass, 3 kg in all, was missing until 2026-12-25, 04:50 UTC. The wall that closes the kitchen window's hole (0.5 m²) is not in it: it belongs to the wall. The kitchen loses its only daylight of its own.

- **Bath window:** hole from 860 to 2,020. The way then begins 904 above the floor, 914 allowed, so no step is needed. **Reach:** the straight way is through the shower, which covers 360 of the 660. So there: a curtain only, no fixed glass, no shower edge to climb, and 700 mm of free floor before the window. The basin must not stand between the door and the window.
- **Air flap:** 500 x 200, smaller if the climate study needs less air; at half the flow 250 x 200.

## The glass way out in a long side

**Everything in this section is a reserve.** Since 2026-12-25, 04:39 UTC the battery is planned low in the floor (Kurt). The rear glass door stays in its place. **Written for the garden window of 1,850 mm.** With floor plan 5 it ends at x 3,100, 1,033 from the notch of reserve A, so it would no longer have to change.

Reserve A, batteries in a notch in each long side behind the wheels, x 4,133 to 4,823, rear glass door kept. What that place would do to our openings:

| Opening | Distance along the wall to the notch, 914 is the published least | What follows |
| --- | --- | --- |
| Garden window, ends at x 3,515 | **618** | must end at x 3,219: 1,554 wide, about 73 instead of 86 kg, 18% less glass. The project reads the rule as covering fixed windows too |
| Kitchen window, x 3,790 to 4,376 | **above it** | stays out |
| Air flap for the hood, x 3,850 to 4,350 | **above it** | that place is out; an air inlet should be 3 m away, so ahead of x 1,130, or on the far side at the front |
| Rear glass door | about 1.2 m round the corner, as the fire study counts it | stays, for hob and bay fires; not in a battery fire |

914 is a rule for mounting, not a safe distance.

**The light could come back:** a garden window from x 1,600 to 3,219 and 1,700 high, lower edge 600 instead of 800, shows 2.26 m² of glass against 2.28 today, 85 kg. The outer pane then has the same limits as today's (CALCULATED). Whether light that low reaches leaves or only trays is a question for the garden study. A bigger bath window gives the garden nothing.

**Reserve B, batteries on the rear wall, a side door instead of the rear one. Recommended: sun side, x 1,216 to 1,976, opposite the front door. Second choice: far side, x 2,246 to 3,006, where the power bay stands.** The door itself stays as it is: 760 x 1,930, triple glass, own frame, 44 kg. Provisional, CALCULATED by hand from the plan af72790 unless marked, checked by a separate reviewer whose 11 findings are worked in; the hinge side was changed by it. Lengths in mm, x from the front wall.

**What it cannot replace:** the rear door leads away from hob and bay. A door further forward leads past them; with the far bench down only 346 of the aisle is free. **One fire at hob or bay then cuts off everybody behind it from both doors.** **The seats must then stand ahead of hob and power bay, or a person at the table is behind the fire.** That is for the layout to solve before this door counts as a way out.

| | Place 1: sun side, 1,216 to 1,976 | Place 2: far side, 2,246 to 3,006 |
| --- | --- | --- |
| To the rear wall | 2,700 | 1,670 |
| To a battery notch behind the wheels (from x 4,133) | 2,157 | 1,127 |
| Published least distance to doors, 914; the wider rule, 1,524; our fire study's aim, 3,000 | first two met, third not | first met; second only for the rear wall |
| Threshold | on the floor, ends 357 before the wheel box | 175 high from x 2,333: a trip step, five rises outside; the hole must go up to 2,105 to keep 1,780 clear |
| Independent of the front door | outside yes, other side of the house; **inside no** | **no:** same side, 300 beside it. One fire or one wind outside takes both |
| From the table at x 4,450 | about 2.5 m, past hob and bay | about 1.5 m, past the hob |
| Must move | cupboard for cleaning and mushrooms (380 x 600); bath window to x 256 to 916; first 380 of the garden with its two tanks (x 1,610 to 2,162) | the whole power bay (1,180 long), mushroom box, low shelves |
| Garden trays | 19% shorter (1,600 instead of 1,980) | unchanged |
| Garden window | 1,240 instead of 1,850 wide, about 58 instead of 86 kg | unchanged |

**Third way, to compare before either is drawn:** batteries at one rear corner only, the far one, and the way out behind the hob kept: the rear door moved to the sun side, or a sun-side door near x 3,900 to 4,660 in place of the dosing machine (162 kg, must move).

Tried and dropped: x 2,800 to 3,560 on the sun side (takes the best half of the garden, over the wheel box); a door ahead of the front door on the far side (stairs).

- **Bath window with place 1:** it moves to x 256 to 916, into the shower, which ends at 860: the curtain must reach 60 further. That keeps 300 of wall between the holes and gives room for the grab bar beside the latches. The way is then straight through the shower: curtain only, stainless parts. The cabinet is no longer a step. The low power box (x 100 to 1,100) hangs right below this window: a fire there takes this way.
- **Width:** 760 hole, 560 clear, 493 at the bar. Narrower saves little garden and falls under 432 plus a coat's room; wider costs garden.
- **Glass or solid:** glass. A solid leaf would save about 15 to 20 kg (ASSUMED from the front door), but the room then has only the skylight and the garden. Glass is no fire screen: heat from a burning battery can break it.
- **Hinges at the front edge, x 1,216,** as at all our side windows: on the road the wind presses such a leaf shut, hinged at the rear it tears a loose one open. The fire study would like the rear edge, so that the way forward is free. Here the steps lead 750 straight out, past the open leaf. The leaf counts as no screen against gas or heat.
- **Wind:** at the side the pull is higher than at the rear: 1.25 on the road, 1.6 with a truck a lane apart, 1.9 very close (we took 1.4 at the rear). The glass still holds twice the wind at 1.9 down to -10 °C, a little less at -20, 1.9 times at -30. With another opening left open 1.8, with a truck 2.2 to 2.4: then neither glass nor brackets have twice. **The latch brackets must be 14 instead of 12 mm thick:** then 2.2 times, otherwise 1.6. A loose corner moves 22 mm at 1.9, 20 allowed: just over.
- **Handle and stay:** the same push bar, flap, three latches and red pulls as before. The gas spring holds the leaf open up to about 11 m/s; above 18 m/s on that side one push no longer opens it. A hook for standing open longer is still to be drawn.
- **Steps:** floor 837 above the road. Four rises of 209, three treads, 12 kg like the front door's set (ASSUMED), hung on two flush hooks, off for the road. **Without them the door ends in a drop of 837:** the house may not say "ready for the night" before a contact reports them hung.
- **On the road:** leaf 30 behind the face, hooks and hinge plates flush, so the body stays 2,420 wide.
- **Weight:** door unchanged, bracket +0.3 kg; with place 1 the garden window 28 kg less, partly eaten by the wall that replaces it (not counted). The door moves 3.1 m forward: about 24 kg more on the hitch from the door alone; window, cupboard and tanks not counted.
- **Wall:** with place 1 only strips of 256 and twice 300 stay solid between x 0 and 2,276, two of the holes tall. The shell study must say whether that carries.
- **Light:** the rear loses 1.1 m² of glass and has no window of its own left. Place 1: sun side 2.6 instead of 2.3 m², house in all 0.8 m² less. The door's light falls into the aisle, not on plants, unless trays stand beside it.

## The windows in the second version of the plan

*(Old: floor plan 5 has the new garden window, the bath window we asked for and no kitchen window.)*

Read from the second version of the plan, `cad/route/plans/gooseneck-7400.yaml` on branch `gate2/interior-short` (af72790, review still due), by hand. Lengths in mm; x from the front wall, y from the sun side, heights above the lower floor.

| Opening | Hole in the plan | Ours | Fits? | What must change |
| --- | --- | --- | --- | --- |
| Front door | 906 x 2,050 | the same | **yes** | Hinge at the front edge, x 1,040. Hinged at the rear, the open leaf would cover the bay's hatch |
| Rear glass door | 760 x 1,930 | the same | **only with two conditions** | Hinge on the sun side, y 700: hinged at y 1,460 the leaf hits the outdoor unit (y from 1,500, at 100° it needs 1,580). And the sun bench stands in front of 340 of the 760 while it is down, so the way is clear only when it has sprung up and the table is down |
| Garden window | 1,850 x 1,500 | the same | **yes** | The roller's crank must come out where a hand reaches it past plants and garden glass |
| Bed windows | 950 x 800 each | the same | **yes** | Hinges at the front edges, x -2,050 and -1,800. Lowest edge of the way 85 above the mattress: easy to climb, easy to fall out |
| Bath window | 660 x **1,180**, from 920 | 660 x 1,160 | **no** | See below |
| Kitchen window | 586 x 860, **drawn as opening** | the same, **fixed** | **size yes, kind no** | Draw it fixed. It cannot be opened for air, and it is 100 above the hob: with the fire study |
| Skylight | 1,848 x 941 | sun cover made for 1,870 x 1,070 | smaller | Our roller and mat get smaller too, nothing else |

**Bath window, four points:**

1. **Too high.** The way begins 44 above the hole's edge: 964, of 914 allowed (limit as given by the ladder study). A hole from 870 to 2,030, 1,160 high, gives 914. Whether the cabinet of 450 counts as a step is a question for the rule's reader.
2. **The basin stands in front of the cabinet** (y 505 to 865, the cabinet reaches to 500), in a gap of 320 between shower and wall. A person gets to the step only over the basin or through the shower. Swap basin and cabinet, or make the way through the shower on purpose.
3. **The window lies behind the shower for 360 of its 660.** Only a curtain may hang there, no fixed glass. Latches, cables and flap get wet: stainless parts, and a drip edge over them.
4. **No room for a grab bar beside the latches:** 20 to the bath wall. It must go on that wall or above.

Also old in the plan: 36 kg of screens closed by hand (now 20), a ladder at the bench window.

## Things to know before ordering

- **Height above sea.** Sealed glass bulges when the house climbs, and small windows take it worst. The climb counts from the place where the glass was sealed (CALCULATED, gas 20 K warmer too, limit 65 MPa):

| Climb allowed, m | Parked | With the road wind | With twice the road wind |
| --- | --- | --- | --- |
| Garden | over 4,900 | 4,050 | **1,950** |
| Kitchen, if it had no tube | 2,750 | 2,500 | 2,200 |
| Beds | 3,050 | 2,600 | 2,150 |
| Bath | 4,450 | 3,800 | 3,100 |
| Rear door | over 4,900 | 4,800 | 3,500 |

- **So order the garden and bed glass sealed at about 1,600 m.** The likely maker works near that height (ASSUMED, to be asked). Then twice the wind holds up to 3,500 m above the sea in the garden and 3,700 at the beds, and still at sea level in frost (46 of 65 MPa in the garden). **Above 3,500 m the garden window has less than SAF-08 asks,** but more than the wind itself. The first version of this report gave higher limits, because it took the glued sheets as loose; stiff glue pushes more onto the outer pane.
- **Breathing tubes** let the pressure even out, but the argon leaves and air takes its place: the glass goes from 0.69 to 0.92 W/m²K. In all six openings that costs 34 W at -10 °C and lifts the average to 1.13; in the kitchen window alone 2 W. **So: a tube in the kitchen window only,** the others sealed. **No tube in the garden window:** in steady wind the gas would follow and the outer pane would carry nearly all, 1.6 times the road wind. For a home high in the mountains have the glass sealed up there instead. The kitchen's outer pane has 3.6 times alone. Whether a thin tube breathes fast enough for a quick climb is a question for the maker, and so is damp getting in over the years.
- **Conditions of the order:** all strong panes tempered, the laminated ones too.
- **Wind on the road** (49 m/s): SAF-08 asks for twice the strength, and glass counts as a panel (coordinator, 2026-12-25). **On paper every pane has it at the counted pull:**

| | Wind factor outwards | Times stronger than the road wind | Factor at which 2 is reached |
| --- | --- | --- | --- |
| Garden | 1.6 | **3.3** | 2.75 |
| Rear door | 1.4 | **2.5** | 1.85 |
| Bath | 1.7, upper 2.5 | 3.3, upper 2.5 | 3.55 |
| Beds | 1.7, upper 2.5 | 5.1, upper 4.0 | 5.45 |
| Kitchen | 1.3 | 7.3 | 5.80 |

  The wind factors come from the latch study, from memory of a building code: ASSUMED. Inwards it is 1.2. **The garden's factor outwards is now 1.6, from published pressures, with a thicker outer pane;** see "Is the garden's wind factor high enough?". Sealed at 1,600 m and with the real weight of the air, twice the strength is used up at 2.22 outwards and 1.71 inwards at the sea at -10 °C, 1.91 and 1.45 at -30 °C. The rear door has 1.85. The stress comes from a whole-plate sum that also sees corners and edges; it replaces a one-term formula that gave the garden 4.9. The garden pane bulges less than 16 mm. Not covered: how the maker's frame holds its glass, a gas seal that fails (then the garden's outer pane has 1.6 times at the counted pull, 1.3 beside a close truck at -30 °C, the rear door's 1.6), and whether the thin middle pane moves freely, which the maker must say.
- **Shaking:** no maker publishes anything for a house on wheels. VT-24 is still needed.
- **Sun:** 0.47 of the sun gets through the whole garden window, close to the 0.50 of the brief; 0.41 at beds and bath, 0.44 at the rear door.
- **Rear door lock:** it must open by its bar without a tool, since it is the way out in a kitchen fire. A [30 in push bar](https://www.zoro.com/adams-rite-narrow-stile-rim-exit-device-for-aluminum-applications-30-in-dark-bronze-anodized-aluminum-8802-30/i/G216469452/) costs $391 but latches at one point and is made for aluminium doors. So: the same bar, flap and three latches as the escape windows. The summer screen is screwed to the leaf and opens with it.
- **Way through the rear door:** about 560 x 1,780 mm, 493 at the height of the bar.
- **Reserve:** the bought [Cascadia Universal outswing door](https://www.phius.org/products/d-100212), 58 kg, 0.82 W/m²K. Its rating of 1,915 Pa is **less than the road wind,** 0.92 times, so it is a reserve only with the maker's word for more.

## Sun cover for driving in heat

**Question from the climate study:** on a 40 °C day the garden gets too warm on the road; with 5% of the sun it would not.

| Garden window and skylight | Sun let in at noon | Share | Weight | Fitted | Price, ASSUMED |
| --- | --- | --- | --- | --- | --- |
| Nothing | 1,010 W | 100% | 0 | | |
| **Reflecting mats, tight on the inside** | 520 W | **52%** | **1.1 kg** | from the room, about 3 minutes, ASSUMED | $60 |
| Stiff panels outside the garden, mat inside the skylight | 350 W | 35% | 7.1 kg | from a step outside, about 10 minutes | $400 |
| Our own outside rollers, down on the road | 140 W | 14% | 0.3 kg | cranked from the room and with the pole, 1 to 2 minutes | $20 |
| **Rollers down and mats inside** | 75 W | **7%** | 1.4 kg | both | $80 |

(CALCULATED; sun of 400 W/m² on the garden window and 950 on the skylight ASSUMED.)

- **The skylight lets in more than half of it,** and nobody may climb up to cover it. So panels outside the garden window alone help little for their weight.
- **Now: mats.** Bubble foil cut to size, held by a frame of tape or press studs. They halve the sun. A mat on the inside cannot do better: half of the light is caught in the glass on its way in and out. Climate should run its sum with 52%.
- **To get near 5%: rollers that may stay down on the road.** Today they go up above 10 m/s, because their rail screws, one every 150 mm, are too weak for it. Twice the strength at 49 m/s needs one every 40 mm at the garden and every 30 at the skylight, there with a thicker cover strip too (CALCULATED, more screws simply added up; a pull test must confirm it). The fabric is strong enough. But it bulges by 180 to 200 mm, and nobody knows whether it flutters itself to pieces at 55 mph. That needs a sample in the wind first. Until then the rollers stay up on the road.
- The interior study's garden blind is a white cloth deep in the room. It helps less than the mat; not counted.
- **Take mats down at night and in cold:** behind them the glass gets wet (SYS-005). The foil is plastic, fire class C by its [maker's sheet](https://cdn.reflectixinc.com/wp-content/uploads/T62-Reflectix-DB1-Technical-Info-Rev-0612.pdf), and good to 82 °C: keep it away from the hob; interior and safety should agree to it.

## Front door, 818 x 1,986 mm clear

That is 5 mm more each way than the 813 x 1,981.2 mm (32 x 78 in) that the inspection program NOAH asks, by the coordinator's word.

| | Hole in the wall | Weight | One push | Price |
| --- | --- | --- | --- | --- |
| **Our own:** foam leaf 60 mm with the skins of the house wall, 1.2 mm outside and 0.8 inside | 906 x 2,050 mm | **33 kg** (31 to 35) | our own bar | about $900, ASSUMED |
| [Special-Lite AF-200](https://special-lite.com/products/af-200-smooth-composite-fiberglass-door/), glass fibre, any size up to 1,213 x 2,432 mm | 920 x 2,057 mm | 42 kg (34 to 52), ASSUMED | push bar to be asked for | not public |
| House door 36 x 80 in, [Therma-Tru](https://www.lowes.com/pd/Therma-Tru-Benchmark-Doors-Right-Hand-Outswing-Ready-To-Paint-Fiberglass-Prehung-Entry-Door-with-Insulating-Core-Common-36-in-x-80-in-Actual-37-5-in-x-80-5-in/3040803) | about 953 x 2,045 mm, less clear than asked | not given | no | still to be shown |
| Camper doors, [30 x 72 in](https://www.campingworld.com/right-hinge-rv-radius-entry-door-with-screen-door---30-x-72-polar-white-white-window-frame-151948.html) | too low by 150 mm | | | |

**On the road** it needs what the rear door has: three latches of 6.7 kN with own cables, three hinges, a flap over the bar. The wind pulls with up to 3 kN on its latch side (factor 1.7 ASSUMED), so one latch alone still holds twice that. This was missing in the first version; bending of the leaf, dents and the latches' screws are still to be calculated. The clear width counts only if the door opens past 90°, so that leaf and push bar stand clear of the hole.

**For shell:** front door hole 906 x 2,050 mm, inside the 915 x 2,052 mm given before. A bought door would need 920 x 2,057. The rear door stays inside 760 x 1,930 mm.

## Price

About $10,150 ($6,100 to 15,900) for the six openings with freight, without the front door. This is a rough guess: only owners' old forum posts give prices.

## Holding a sleeper back without the glass

**Proposed: four flat bars across the room side of each bed window, fixed to the leaf. They swing out with it, so the same flap and the same push open both. 5.0 kg a window with flap and ribs, 10.0 for both, not in the 201 kg.** Provisional, by hand sums (`sim/windows/bed-guard.md`), nothing built or tried. **It counts only once a sample of the flap over the push bar has held a falling body, see below.**

Why: the glass is still to be shown to hold a person once both inner sheets are broken. The hole begins 41 mm above the mattress on the sun side, 241 above the deck floor on the far side, and the ground is about 2.2 m below.

| Way | Extra weight, both | Opens with the same push | Verdict |
| --- | --- | --- | --- |
| **Four bars on the leaf** | 10.0 kg with flap and ribs | yes | **proposed** |
| Clear plastic sheet in the leaf behind the glass | 11.4 kg if it only lies in its lip (8 mm). 5 mm would be 7, but bends too far unless screwed all round | yes | **runner-up:** no gaps, nothing to mistake for the push bar. But it is 5.7 kg of plastic that burns beside each bed, and scratches |
| Straps or a net on the leaf | under 1 kg, ASSUMED | yes | pulls each upright inwards with about 2.5 kN where a bar presses with 0.5; cloth burns; an arm can tangle |
| Rail on the bed or wall that lifts off | 2 to 3 kg, ASSUMED | **no,** a second move in smoke | out |
| Stiffer plastic between the glass sheets | about 0 | yes | asked for in the order, but it is still glass: counts after a test |
| Fixed bars in the wall | – | **no** | out, shuts the way |

- **Bars:** aluminium tube, flat on the leaf, no weld: first and last 40 x 20 x 3 mm, the two that carry the flap 40 x 25 x 4. Of the lighter ones: One bar alone takes 100 kg leaning on its middle, 2.2 times to yield; it bends 9 mm and has 20 to the glass. A body thrown against it at 1 m/s bends one bar for good; the feet, the plates and their inserts must then still hold, so each is asked for **4 kN.**
- **Places:** middle 1,590, 1,700, 1,885 and 2,015 mm above the house floor, the top one ends 686 above the mattress. Widest free height 145 mm. Lying, sitting and kneeling people meet a bar in front of their middle; somebody who throws the upper body over the top one is not covered.
- **The push bar must not open under a falling body: possible on paper, second version.** The push bar stands 45 mm into the room and 50 to 60 N on it frees all latches, so a flap over it must bear a body.
  - **Flap:** aluminium U, 70 x 25 x 4 mm, over the whole push bar, its face 83 mm into the room. It bears on three upright plates 4 mm thick, and these stand on the second and third bar. The middle one runs in a slot of the push bar.
  - **The bars bend and the push bar does not, because it sits on the leaf. That is why 35 mm stay free between flap and push bar.** Under 3 kN 28 are left, with 100 kg thrown at 1 m/s (6.5 kN, body as hard as wood) about 19. The first version had 8 mm, and a falling body would have pushed the push bar.
  - **3 kN at the worst place:** flap 2.3 times to yield, plate 4.2, the two bars 2.3 (CALCULATED); 2 asked. Screws, hinge, feet and the leaf's sheet under them are still to be worked out; the feet are asked for 4 kN each.
  - **One hand:** hinge along the front top edge, lifts towards the room like a letter box, about 4 N at its lower edge with a clean hinge. Its rims are slotted at the three plates. A small spring and its weight shut it again; it cannot be lifted past 100 degrees, so it never stays up. The hinge is still to be drawn.
  - **Slow, in smoke, in the dark:** two moves with the same hand, lift and push, now 38 mm deeper behind the flap than before. The flap is the only thing that glows and stands out that far. Whether a slow or weak hand finds and does it is **still to be shown;** only a trial can.
  - **What it cannot do: with a body lying on it, it does not lift.** First pull the person off it. The red loop does not need the flap. Tell it on the card, try it with a dummy. Try also whether bedding or an arm sliding upwards lifts it; 4 N is little.
  - The push bar shrinks to 60 mm high and x 487 to 813, so that plates, latch and strikers stay clear. Height free to the bars: 35 mm below the flap, 40 above.
- **Release while somebody leans on it, worst place, 18 m/s:** red loop 72 N with dirty slides, as above. Push bar about 84 N, 45 with nobody leaning and 40 in calm air. For that its lever frees the latches over 20 mm of push instead of 10, which leaves 10 of the 30, and a return spring adds 15 N against opening in sleep. All this rests on the latch study's rough guess of 50 to 60 N; no latch was measured. The bed fire study wanted 50 to 70 N without load; 40 to 45 with a flap over it is what fits under 89 with a person leaning. That study accepts it, on one condition: **no flap, no push bar,** and above 89 N at the red loop nobody sleeps there until the liner is new.
- **Whoever lies against the window falls out with it.** Once the latches let go under a leaning body, leaf and body go out together, 2.2 m down, and the leaf can tear the loop from a helper's hand. So the card says: off the window first, then open. Alone and unable to move, opening still wins over holding in a fire (project lead).
- **Red loop between the glass edge and the lowest bar,** 25 mm of height to the bar, and at least 45 mm out into the room, so that fingers do not jam. **Its rod and the cables must run behind the bars,** in the 20 mm before the glass. Still to be drawn; the program checks heights, not the cables.
- **Mistaken for the push bar in smoke:** the bed fire study counts 3 to 10 s (ASSUMED). If one person in three does it, the share out in time falls from 90 to 88%, in a hard start from 71 to 67; if everybody, to 86 and 59 (its sum, review still due). The smaller, deeper push bar costs about 2 s more to find: 86%, hard start 60. So the push bar alone stands out, glows and feels different, and the bars are plain and dull. That study wants no bar right beside it: 35 mm of height are free below the flap, 40 above. A trial in the dark decides whether that is enough.
- **A child's head:** gaps of 90 to 145 mm lie in the range that rules for children avoid, about 100 to 230 (from memory, UNREAD). No child sleeps or plays in that bed, guests included.
- **Way out:** 753 mm wide instead of 774. The bars lie on the open leaf, not across the climb. They are no handhold, the leaf moves: hold the post.
- **Only with the window shut.** Open, nothing holds anybody back. Nobody sleeps beside an open bed window. It must still open from inside at any time: no tape, board or lock on it. The climate study now wants this window opened wide by hand when a fan has failed: then people stay awake until it is shut again.
- **After any sheet of a bed window breaks:** nobody sleeps there and nobody drives until it is changed. The bars hold a person, not wind, rain or smoke.
- **Review:** a separate reviewer had 8 findings on the first version (three round tubes), all worked in or named here. The worst: a falling body would have opened the window, and the tubes would have cut into the leaf and stood 4 mm from the glass. A second one had 9 on flap and ajar window. The worst: the bars' bend would still have pushed the push bar, and the gap for air was less than half of what we had. All worked in or named here; A third one had 8 on the opening force. The worst: it was counted at the wrong place of the body and too low, and the latch bracket was too weak for a fall. All worked in or named here; these last corrections still need a second review.
- **Still to be shown:** the feet on 3.2 mm sheet; leaf, hinges and latches under wind and person together; rattle on the road; real body sizes; a child, who does not sleep there. The glass test stays wanted.

## Air through the bed window or the wall when a fan is dead: closed

**Closed on 2026-12-25 by the project lead and the climate study. The rule stays: bed fan dead, nobody sleeps there. The window gets no position "a little open".**

- **Window locked ajar:** 100 mm of clear gap means that the leaf's edge stands 194 mm out, because it is 70 mm deep and sits back in the wall. Then it gives about 10 L/s when it is 5 K colder outside (`sim/windows/ajar.md`, CALCULATED), and nothing on a warm, still night. Only one latch would hold instead of three, a new arm would be needed, and somebody must wake to set it.
- **Small flap in the wall over the bed:** in calm weather at equal temperatures nothing flows either. By the climate study one flap of 300 x 300 mm gives 4 L/s at 5 K, two of 450 cm² set 0.8 m apart give 10. It would need its own fan and battery, in effect a third bed fan.
- An open bed window is for people who are awake.

## For ladder and grab bar at the escape windows

- **Solid strip in the lower edge of the holes at both bed windows and the bath window:** glass fibre, 5 mm, glued to both skins (shell study, simulated there, review still due). It lies **outside our sizes:** 950 x 800 and 660 x 1,160 are the finished holes, so the raw cut is 5 mm lower. The strip is a must at all three windows (shell). **Our frame's screws stay clear of it:** at the lower edge the frame is glued, and screwed only into the hole's sides and top; whether that is enough is still to be worked out. The ladder's plates are glued aluminium, 5 mm: beds 100 x 250 above and 120 x 250 below with bolts 160 mm under the hole, bath 100 x 760 (`gate2/ladders-lower-sills`).
- **Bath window with a live house frame:** latches, hinges and spring are metal and can be touched from the ground, so it is not shown as a way out then (ladder study). Plastic caps over hinges and spring and a plastic lip on the leaf's edge would help; still to be drawn. The strikers stay bare, or the latches won't hold.

## Order sheets

Five sheets a shop could quote from, all marked "do not send": `manufacturing/order-sheets/07a` to `07e`, written by `sim/windows/order_sheets.py`. A separate reviewer had 14 findings on the first version, worked in; the build plan study read the new form against version 3 of the floor plan and had 11 more, worked in on 2026-12-25: broken laminated glass that sags, rounded frame corners (a square one would clear the hole by 0.1 mm), wall thickness, safety marks, psf. The hand vent in the front door is gone since then (climate study). **Not in any sheet: skylight pane and power bay hatch.**

## Questions for the makers, when Kurt allows contact

1. **Alpen:** real weight of both windows; an outer pane of 3.9 mm; strength of the thin middle pane; tempered panes and a laminated inner pane; at what height the glass is sealed, and can it be about 1,600 m; does the thin middle pane move freely; how the glass copes with a climb of 3,500 m, with and without a tube; glass units without a frame; frame depth; white on both sides; does the warranty hold on wheels?
2. **Cascadia, for the reserve:** will they sell one door; weight with 3.9 mm glass; clear way; push bar and three latches on it; frame depth; threshold of 20 mm or less; white; price.
3. **KCT, EW3 and Motion Windows:** a side hinge, sale as a way out, heat loss with frame, 950 x 800 mm.

## Still to be proven, and next

Everything is still to be built, ordered and tested, and no price is an offer. Ice and the push at the bar are open; hinges and latches have forces and a pattern, no ordered part.

**Checked four times** by separate reviewers. First: 12 findings, all acted on. Second: the glass calculated anew with a whole-plate sum, tried on a published case (322 mm there, 323 here). It found the panes weaker than written, but above twice the wind, and the climb limits not on the safe side; 8 findings, all acted on. That sum is now `sim/windows/plate.py`, so report and reviewer share one method. Third, on latches, strips and heights: 7 findings, all acted on: strips that did not fit, a latch too weak, doors without a flap, no reserve at the garden. Fourth, on the red handle: 7 findings, all acted on: nothing held the window if it was pulled on the road, cables that tied the leaf to a stuck latch, studs that would bind. **Second review still due:** the changes after that, the collision check, the carbon strips, the front door's latches, the pulls that stay drawn. The heat figures of bought products are the makers' certified ones, turned to our sizes by CALCULATION; the seam between a bought frame and our wall is left out of the count.

First real step, with Kurt's yes: one bed window as a sample, about $1,400.
