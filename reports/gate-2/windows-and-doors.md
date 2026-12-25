# Windows, rear glass door and front door

**Question:** which real windows and doors can be ordered, and where must we build the frame ourselves? (SYS-005, SYS-011, SAF-08, SAF-40)

**Answer, provisional (DEC-049).** Three openings can be bought. For the three escape windows no public page confirms one that fits, so we build the frame and buy the glass.

| Opening | Choice | Weight | Against the weight list | Heat loss, W/m²K |
| --- | --- | --- | --- | --- |
| Garden window, fixed | bought: [Alpen Zenith ZR-6](https://www.thinkalpen.com/zenith-residential-windows), glass fibre, thin triple glass | 80 kg | +1 | 0.78 |
| Kitchen window, fixed | the same maker | 16 kg | -1 | 0.88 |
| Bath window, both bed windows | **our own frame**, bought triple glass, side hinged, one push | 28 to 29 kg each | +4 each | 1.10 |
| Rear glass door | bought: [Cascadia Universal outswing door](https://www.phius.org/products/d-100212), thinnest glass, push bar | 58 kg | **+13** | 0.82 |
| Front door | **our own**, a flat foam leaf with push bar | 31 kg | +3 | not calculated |

**Windows and rear door together 238 kg (220 to 265), 24 kg over the weight list** (CALCULATED; the frame weights of bought products are ASSUMED, because no maker publishes them). Average heat loss about 0.90 against 0.9 asked, up to 0.92 with a steel spacer in the glass.

**Lighter ways, together about 47 kg less:**

- Rear door in our own frame: 15 kg less, more than twice the sun. It bends 14 mm between end latches, so it needs a third one, and nobody has tested such a door.
- Tempered instead of laminated inside panes: 18 kg less at the garden window, 14 at the three escape windows. Safety decides: laminated glass holds a person or a stone back after it breaks.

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
- **Dry in frost:** coldest spot inside 15.5 °C at -10 °C outside, dew point 11.6 (SIMULATED as a flat cut, same grid as the shell study, finer grid agrees). In the corners about 14.2 by the shell study's ratio, still dry. The bought frames, rear door and front door have no such sum yet. The thin triple glass is 1.2 K warmer at the edge than the vacuum glass planned before.
- **Way out:** beds 806 x 712 mm, bath 516 x 1,072 mm (CALCULATED).
- **Glass:** outside tempered, inside two tempered sheets glued together, so the pane still holds a sleeper back after it breaks. Breaking the glass is not counted as a way out: SYS-011 allows no tools, and in summer the framed screen is in front.
- **Three latches instead of two.** The latch study (`reports/gate-2/latches-and-hinges.md`, on its own branch) finds about 1.4 kN on the latch side of a bed window (1.8 with more margin). With one of two latches open a loose corner opens by 17 mm; whether the glass stands that is not known. A third latch in the middle avoids it and keeps the bath window's long edge straight.
- **Closing:** three seals may need about 360 N by hand for the last millimetres (ASSUMED in the latch study). So: the softest hollow seals, and a pull handle.

**What stops the window opening by accident** (asked for by the bed fire study, drawn as places only, not worked out):

1. A red flap over the push bar that glows in the dark, lifted and pushed with one hand, 2 seconds more at most. Push 50 to 70 N, never over 89.
2. A separate catch that holds the window at a gap of 100 mm or less if a latch lets go by itself. Without it the gas spring may not be used. **Open:** the bar frees latches and catch together, so one knocked or jammed linkage can defeat all of them; and the catch must still let go at 89 N or less when the window already leans on it.
3. A lock for the road, outside and red, that blocks the hooks of the ladder. Nobody can climb up to sleep while it is on.
4. A grab handle inside on the hinge side. No child sleeps in that bed for now.

Each latch gets a contact that says "fully shut" in the cab. The framed screens come off for the drive until a sample has shown that the fabric stays in.

## Things to know before ordering

- **Height above sea.** Sealed glass bulges when the house climbs, and small windows take it worst. The kitchen window reaches the limit of 65 MPa after a climb of about 2,700 m, or 2,150 if it is also 20 K warmer; the rear door after 3,600 or 3,050, the bath window after 3,400 or 2,900, the bed windows after 4,400 or 3,850, the garden window above 4,900 (CALCULATED, safe side). Makers of truck windows name such limits too. Alpen writes that its glass suits high altitudes; ask how. Coming down is milder: glass sealed at 1,600 m sees up to 50 MPa in the kitchen window at sea level in frost. **Conditions of the order:** all strong panes tempered, the laminated ones too, and a thin breathing tube in the kitchen window. The tube lets the argon out over time, which costs some warmth.
- **Wind on the road** (49 m/s): SAF-08 asks for twice the strength on outside panels. Kitchen, bath and beds have more than four times. **Two miss it on paper:** the garden pane has 1.7, by a rough formula that is too strict for so large a pane, and the rear door's rating of 1,915 Pa is only 1.17 times the wind. Ask the makers for their load tables. Whether SAF-08 counts glass as a panel is for safety to say.
- **Shaking:** no maker publishes anything for a house on wheels. VT-24 is still needed.
- **Sun:** 0.49 of the sun gets through the whole garden window, close to the 0.50 of the brief; 0.41 at beds and bath; only 0.18 at the bought rear door.
- **Rear door lock:** the maker's page names a multi-point lock, not a push bar. A separate [30 in push bar](https://www.zoro.com/adams-rite-narrow-stile-rim-exit-device-for-aluminum-applications-30-in-dark-bronze-anodized-aluminum-8802-30/i/G216469452/) costs $391, needs 2 in of frame and is made for aluminium doors. It latches at one point only. Whether the maker allows it on this door is open.
- **Way through the rear door:** about 550 x 1,770 mm, 483 at the height of the push bar, with ASSUMED frame parts, because the maker's drawing is not public.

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

About $12,400 ($7,500 to 19,500) for the six openings with freight, without the front door. This is a rough guess: only owners' old forum posts give prices. The rear door alone may be a third of it.

## Questions for the makers, when Kurt allows contact

1. **Alpen:** real weight of both windows; tempered panes and a laminated inner pane; how the glass copes with a climb of 3,500 m; glass units without a frame; frame depth; white on both sides; does the warranty hold on wheels?
2. **Cascadia:** will they sell one door; weight with 3.9 mm glass; clear way; push bar and three latches on it; frame depth; threshold of 20 mm or less; white; price.
3. **KCT, EW3 and Motion Windows:** a side hinge, sale as a way out, heat loss with frame, 950 x 800 mm.

## Not proven, and next

Nothing is built, ordered or tested, and no price is an offer. Catch, flap, travel lock and ice are open; hinges and latches have forces, no chosen part.

**Checked** by a separate reviewer: 12 findings, all acted on, among them the wind margin, laminated glass kept at the beds, and glass that comes down from a height. The corrected version was tested, not reviewed again. The heat figures of bought products are the makers' certified ones, turned to our sizes by CALCULATION; the seam between a bought frame and our wall is not counted.

First real step, with Kurt's yes: one bed window as a sample, about $1,400.
