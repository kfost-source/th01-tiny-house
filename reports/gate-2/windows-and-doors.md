# Windows, rear glass door and front door

**Question:** which real windows and doors can be ordered, and where must we build the frame ourselves? (SYS-005, SYS-011, SAF-08, SAF-40)

**Answer, provisional (DEC-049).** Garden and kitchen window can be bought. For the three escape windows no public page confirms one that fits, so we build the frame and buy the glass. The two doors are our own because bought ones are 11 to 15 kg heavier each.

| Opening | Choice | Inside pane | Weight | Against the weight list | Heat loss, W/m²K |
| --- | --- | --- | --- | --- | --- |
| Garden window, fixed | bought: [Alpen Zenith ZR-6](https://www.thinkalpen.com/zenith-residential-windows), glass fibre, thin triple glass | laminated | 80 kg | +1 | 0.78 |
| Kitchen window, fixed | the same maker, with a breathing tube | laminated | 16 kg | -1 | 0.88 |
| Both bed windows | **our own frame**, bought triple glass, side hinged, one push | laminated | 28 kg each | +4 each | 1.09 |
| Bath window | the same frame | tempered | 24 kg | -1 | 1.10 |
| Rear glass door | **our own frame**, bought triple glass, push bar, three latches | tempered | 43 kg | -2 | 1.02 |
| Front door | **our own**, a flat foam leaf with push bar | none | 31 kg | +3 | not calculated |

**Windows and rear door together 219 kg (205 to 239), 4 kg over the weight list** (CALCULATED; frame weights of bought products are ASSUMED, no maker publishes them). **Average heat loss 0.95 with the breathing tube, over the 0.9 asked:** our own frames cost warmth. With the bought rear door it would be about 0.90 and 15 kg more.

**One more lighter way:** a tempered instead of laminated inside pane at the garden window saves 18 kg. If it breaks: the pieces are small and dull but fall on whoever sits or works beside it, and into the plants, whose food must then be thrown away; the thin middle pane may leave sharp pieces. For people on the road nothing changes, because the outside pane is tempered either way and drops small pieces when a stone breaks it. My advice: keep laminated unless the last 18 kg are needed.

**This does not yet open the two blocked ways out.** The bed windows now have a design, glass and a parts list. The latches, the safety catch and a built sample are missing.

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
| [Marvin push-out casement](https://marvin.com/f/1019562/x/95e917107b/adm-ultimate-casement-awning-push-out.pdf) for houses | custom | frame less 157 x 103 mm | not read | not given | not given | No spring that swings it open; size table, weight and heat loss could not be read. **Second fallback** |
| Alpen or [Cascadia](https://www.phius.org/products/w-101150) casement for houses | at most 914 mm wide | Alpen by a crank; Cascadia's handle not given | 0.9 | not given | not given | Bed holes are 950 wide; Alpen's casement may not be wider than high |

## The frame we would build

- **Section:** leaf 34 x 70 mm and fixed frame 30 x 70 mm, each of 3.2 mm glass-fibre sheet glued round a foam bar. The side that opens is slanted by 10 mm, so it cannot jam. Three hollow rubber seals.
- **Dry in frost:** coldest spot inside 15.5 °C at -10 °C outside, dew point 11.6 (SIMULATED as a flat cut, same grid as the shell study, finer grid agrees). In the corners about 14.2 by the shell study's ratio, still dry. The rear door uses the same section; the bought frames and the front door have no such sum yet. The thin triple glass is 1.2 K warmer at the edge than the vacuum glass planned before.
- **Way out:** beds 806 x 712 mm, bath 516 x 1,072 mm (CALCULATED).
- **Glass, agreed with the bed fire study (judgment, not a test):** laminated at the beds, two tempered sheets glued together, so that it still holds a sleeper back over a drop of 2.3 m after it breaks. Tempered at bath and rear door, with a small glass hammer beside each as a last resort. **Breaking glass counts nowhere as a way out:** SYS-011 allows no tools.
  - No hammer at the beds, and on the emergency card: "This glass does not break. If the window is stuck, use the other one."
  - So latches and the second bed window carry the whole load. One jammed latch still shuts that window. **Open.**
  - Rescuers cannot quickly break in through the bed windows. Mark on the outside which glass is tempered. A fire engineer should judge this.
- **Three latches instead of two.** The latch study (`reports/gate-2/latches-and-hinges.md`, on its own branch) finds about 1.4 kN on the latch side of a bed window (1.8 with more margin). With one of two latches open a loose corner opens by 17 mm; whether the glass stands that is not known. A third latch in the middle avoids it and keeps the bath window's long edge straight.
- **Closing:** three seals may need about 360 N by hand for the last millimetres (ASSUMED in the latch study). So: the softest hollow seals, and a pull handle.

**What stops the window opening by accident** (asked for by the bed fire study, drawn as places only, not worked out; latches and catch are being settled with the latch study):

1. A red flap over the push bar that glows in the dark, lifted and pushed with one hand, 2 seconds more at most. Push 50 to 70 N, never over 89.
2. A separate catch that holds the window at a gap of 100 mm or less if a latch lets go by itself. Without it the gas spring may not be used. **Open:** the bar frees latches and catch together, so one knocked or jammed linkage can defeat all of them; and the catch must still let go at 89 N or less when the window already leans on it.
3. A lock for the road, outside and red, that blocks the hooks of the ladder. Nobody can climb up to sleep while it is on.
4. A grab handle inside on the hinge side. No child sleeps in that bed for now.

Each latch gets a contact that says "fully shut" in the cab. The framed screens come off for the drive until a sample has shown that the fabric stays in.

## Things to know before ordering

- **Height above sea.** Sealed glass bulges when the house climbs, and small windows take it worst. The kitchen window reaches the limit of 65 MPa after a climb of about 2,700 m, or 2,150 if it is also 20 K warmer. The bath window takes 4,150 or 3,650, the bed windows 4,400 or 3,850, garden window and rear door above 4,800 (CALCULATED, safe side). Coming down is milder: glass sealed at 1,600 m sees at most 50 MPa, again in the kitchen.
- **Breathing tubes** let the pressure even out, but the argon leaves and air takes its place: the glass goes from 0.69 to 0.92 W/m²K. In all six openings that costs 38 W at -10 °C and lifts the average to 1.11; in the kitchen window alone 2 W. **So: a tube in the kitchen window only,** the others sealed. If the house is to go above 3,600 m, add the bath. Whether a thin tube breathes fast enough for a quick climb is a question for the maker, and so is damp getting in over the years.
- **Conditions of the order:** all strong panes tempered, the laminated ones too.
- **Wind on the road** (49 m/s): SAF-08 asks for twice the strength, and glass counts as a panel (coordinator, 2026-12-25). **On paper every pane now has at least 3.9 times.** The garden pane had 1.7 by a formula for small bulges; it bulges about 11 mm, more than three times its thickness, and then the stretch of the glass carries most of the load. The better formula gives 4.9 (CALCULATED). It leaves out the corners; even if they saw half as much again, 3 remain. No thicker pane, bar or cover is needed for strength. Two things are not covered by this: how the maker's frame holds its glass, and the wind factor of 1.1 for all but the bed windows, which is ASSUMED and being agreed with the roof mount study.
- **Rear door:** its upright bends 14 mm between end latches, about 1 mm with a third in the middle (CALCULATED). Latches and hinges at twice the load wait for the latch study.
- **Shaking:** no maker publishes anything for a house on wheels. VT-24 is still needed.
- **Sun:** 0.49 of the sun gets through the whole garden window, close to the 0.50 of the brief; 0.41 at beds and bath, 0.44 at the rear door.
- **Rear door lock:** it must open by its bar without a tool, since it is the way out in a kitchen fire. A [30 in push bar](https://www.zoro.com/adams-rite-narrow-stile-rim-exit-device-for-aluminum-applications-30-in-dark-bronze-anodized-aluminum-8802-30/i/G216469452/) costs $391 but latches at one point and is made for aluminium doors. Better the same bar and three latches as the escape windows. The summer screen is screwed to the leaf and opens with it.
- **Way through the rear door:** about 560 x 1,780 mm, 493 at the height of the bar.
- **Reserve:** the bought [Cascadia Universal outswing door](https://www.phius.org/products/d-100212), 58 kg, 0.82 W/m²K. Its rating of 1,915 Pa is only 1.17 times the road wind, so it would need the maker's word for 2.

## Sun cover for driving in heat

**Question from the climate study:** on a 40 °C day the garden gets too warm on the road; with 5% of the sun it would not.

| Garden window and skylight | Sun let in at noon | Share | Weight | Fitted | Price, ASSUMED |
| --- | --- | --- | --- | --- | --- |
| Nothing | 1,300 W | 100% | 0 | | |
| **Reflecting mats, tight on the inside** | 670 W | **51%** | **1.3 kg** | from the room, about 3 minutes, ASSUMED | $60 |
| Stiff panels outside the garden, mat inside the skylight | 440 W | 34% | 8.6 kg | from a step outside, about 10 minutes | $400 |
| Our own outside rollers, down on the road | 180 W | 14% | 0.3 kg | cranked from the room and with the pole, 1 to 2 minutes | $20 |
| **Rollers down and mats inside** | 95 W | **7%** | 1.6 kg | both | $80 |

(CALCULATED; sun of 400 W/m² on the garden window and 950 on the skylight ASSUMED.)

- **The skylight lets in more than half of it,** and nobody may climb up to cover it. So panels outside the garden window alone help little for their weight.
- **Now: mats.** Bubble foil cut to size, held by a frame of tape or press studs. They halve the sun. A mat on the inside cannot do better: half of the light is caught in the glass on its way in and out. Climate should run its sum with 51%.
- **To get near 5%: rollers that may stay down on the road.** Today they go up above 10 m/s, because at 45 m/s their rail screws have only 0.7 of the strength needed. A screw every 50 mm instead of 150 gives about 2.1 (CALCULATED, simply three times as many). The fabric is strong enough. But it bulges by 170 mm, and nobody knows whether it flutters itself to pieces at 55 mph. That needs a sample in the wind first. Until then the rollers stay up on the road.
- The interior study's garden blind is a white cloth deep in the room. It helps less than the mat; not counted.
- **Take mats down at night and in cold:** behind them the glass gets wet (SYS-005). The foil is plastic, fire class C by its [maker's sheet](https://cdn.reflectixinc.com/wp-content/uploads/T62-Reflectix-DB1-Technical-Info-Rev-0612.pdf), and good to 82 °C: keep it away from the hob; interior and safety should agree to it.

## Front door, 813 x 1,981 mm clear

| | Hole in the wall | Weight | One push | Price |
| --- | --- | --- | --- | --- |
| **Our own:** foam leaf 60 mm with the skins of the house wall, 1.2 mm outside and 0.8 inside | 901 x 2,045 mm | **31 kg** (29 to 34) | the same push bar | about $900, ASSUMED |
| [Special-Lite AF-200](https://special-lite.com/products/af-200-smooth-composite-fiberglass-door/), glass fibre, any size up to 1,213 x 2,432 mm | 915 x 2,052 mm | 42 kg (34 to 52), ASSUMED | push bar to be asked for | not public |
| House door 36 x 80 in, [Therma-Tru](https://www.lowes.com/pd/Therma-Tru-Benchmark-Doors-Right-Hand-Outswing-Ready-To-Paint-Fiberglass-Prehung-Entry-Door-with-Insulating-Core-Common-36-in-x-80-in-Actual-37-5-in-x-80-5-in/3040803) | about 953 x 2,045 mm | not given | no | not shown |
| Camper doors, [30 x 72 in](https://www.campingworld.com/right-hinge-rv-radius-entry-door-with-screen-door---30-x-72-polar-white-white-window-frame-151948.html) | too low by 150 mm | | | |

Dents and bending of our own leaf are not calculated. The clear width counts only if the door opens past 90°, so that leaf and push bar stand clear of the hole.

**For shell:** front door hole 901 x 2,045 mm for our own, 915 x 2,052 mm at most. The rear door stays inside 760 x 1,930 mm.

## Price

About $10,600 ($6,400 to 16,500) for the six openings with freight, without the front door. This is a rough guess: only owners' old forum posts give prices.

## Questions for the makers, when Kurt allows contact

1. **Alpen:** real weight of both windows; tempered panes and a laminated inner pane; how the glass copes with a climb of 3,500 m, with and without a tube; glass units without a frame; frame depth; white on both sides; does the warranty hold on wheels?
2. **Cascadia, for the reserve:** will they sell one door; weight with 3.9 mm glass; clear way; push bar and three latches on it; frame depth; threshold of 20 mm or less; white; price.
3. **KCT, EW3 and Motion Windows:** a side hinge, sale as a way out, heat loss with frame, 950 x 800 mm.

## Not proven, and next

Nothing is built, ordered or tested, and no price is an offer. Catch, flap, travel lock and ice are open; hinges and latches have forces, no chosen part.

**Checked** by a separate reviewer: 12 findings, all acted on, among them the wind margin, laminated glass kept at the beds, and glass that comes down from a height. Changed after that, on the coordinator's word, and tested but not reviewed: own rear door, tempered bath glass, the formula for large bulges, breathing tubes, sun cover. The heat figures of bought products are the makers' certified ones, turned to our sizes by CALCULATION; the seam between a bought frame and our wall is not counted.

First real step, with Kurt's yes: one bed window as a sample, about $1,400.
