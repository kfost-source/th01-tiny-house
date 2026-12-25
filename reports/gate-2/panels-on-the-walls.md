# Thin solar panels fixed flat on the outer walls

2026-12-25. Asked: could thin panels without glass on the sun wall and the front of the raised bed make more power for less weight than panels that move? Everything is still to be built, tested, bought or asked. CALCULATED by `electronics/ground-panels/walls.py`; inputs in `walls.yaml`, many ASSUMED. Results: `walls.md`.

## Answer

**No, not today.** In one line: two thin panels of 175 W are all that fits free of other parts, about 360 kWh a year in Denver and 380 in Phoenix with the sun wall to the south, for 15 kg (13 to 19), glued on and not cooled from behind; how they burn on our wall is unknown, and the nearest test found is bad.

1. **Fire and escape decide it.** Every place on the sun wall lies within 1 m of an escape window. In a wall test a similar thin plastic-faced sheet carried fire to the top of a 16 ft wall in about a minute, although it had the best roof fire class.
2. **Little fits.** Wheel openings, the red switch and the box for diesel cans take the long strip under the windows.
3. **For its weight it is a light way to add power:** 18 to 26 kWh a year for each kg, against 6 to 13 for the swing-over panels W4 and about 29 to 47 for the six fixed roof panels (reviewer). But only if the house is parked with that wall to the south.
4. **It does not change the picture:** 9 to 11% more than the six fixed panels bring. The house still needs outside power on most days.
5. **What could reopen it:** a wall fire test of that panel on our own wall; at most about 20 V at each panel, or a cover nobody can break; and the layout moving switch and can box.

## Room on the wall

From the layout's plan in `gate2/interior-short` (83a4a1b). The plan 374a64e named to us is not on GitHub, so later changes are not in here.

| Place | Free of openings | Verdict |
|---|---|---|
| Under the windows, truck end | one lying panel, 1,504 x 673 mm | **covers the red switch and start button** |
| Under the garden window | one lying panel | **wheel opening** (x 2.25 to 3.97 m, up to about 0.97 m above the road); no room above it |
| Under the windows, rear | one lying panel | **wheel opening and the box for diesel cans** |
| Behind the garden window | one standing | free; 0.56 m from the rear way out |
| Raised bed, beside its window | one standing | free; 0.25 m from the bed window |
| Front of the raised bed | one 430 W panel | about 310 kWh a year in Denver for perhaps 11 kg (reviewer, rough). About 1 m from both bed windows, on the wall at the sleepers' heads. The only place worth another look, after a fire test |
| Door side | about one lying | about 70 kWh a year when the sun wall faces south |
| Between and above the windows | strips under 0.5 m | none |

- **Width:** 2 mm of panel, 3 to 4 of glue and a connection box about 16 mm high on the front make 2,440 to 2,443 mm; the limit is 2,438. Without the box on the front it fits.
- **Set-up, plugs, gravel:** none to set up, no plug, leads can lie in pipe.

## Power

350 W (the two free places) at 75% of the label (ASSUMED, as for the roof), nothing in front of the wall.

| | Wall, kWh a year, facing south / west or east / north | Wall, December, kWh a day, south / west or east | W4, extra a year / December a day | Wall and W4 together | kWh a year for each kg: wall / W4 |
|---|---|---|---|---|---|
| Denver | 360 / 250 / 130 | 1.0 / 0.4 | 1,810 / 2.3 | 2,180 / 3.3 | 25 / 10 |
| Minneapolis | 300 / 220 / 120 | 0.5 / 0.2 | 1,130 / 0.8 | 1,430 / 1.4 | 20 / 6 |
| Seattle | 260 / 220 / 110 | 0.4 / 0.2 | 1,390 / 0.8 | 1,650 / 1.2 | 18 / 8 |
| Phoenix | 380 / 310 / 130 | 1.3 / 0.5 | 2,410 / 3.4 | 2,790 / 4.7 | 26 / 13 |
| Atlanta | 310 / 240 / 130 | 1.0 / 0.4 | 1,670 / 2.2 | 1,970 / 3.2 | 21 / 9 |

Turned a quarter, the wall loses 18 to 31% of the year and about 60% of December. **Scale check:** 15 kg cost about 3 points (weight thread: 10 kg cost about 2).

## Fire

- **Source:** [FM research report, 2025](https://www.fm.com/-/media/project/publicwebsites/fm/files/resources/research-technical-reports/2025_agarwal_bipv_fire_performance_evaluation_public_release_format_final.pdf): a thin CIGS sheet with 0.4 mm plastic faces on a wall that cannot burn, 360 kW burner at the foot. Top reached in about one minute, 11 MW.
- **What carries over:** it was tested as two walls facing each other 0.5 m apart, which heat each other, with far more panel than ours. **The size of that fire does not carry over. The fast spread up the sheet may.** It is another make than ours.
- **Our panel:** Sunman's flat-roof manual gives roof class C, the lowest, and asks for a fire-resistant roof ([manual](https://cdn.abicart.com/shop/ws65/119665/art55/204096655-6a50aa-Installation_Manual_for_Flat_Roofs_-Silicone.pdf)). A guide for walls exists for one larger model, on rails and after a check of the wall ([guide](https://cdn.shopify.com/s/files/1/0608/9431/4648/files/Installation_an_Fassaden.pdf), read by the reviewer). **No wall fire result was found. Gluing the 175 W panel to a foam wall is covered by nothing we read.**
- **Our wall burns too:** thin glass-epoxy skins on XPS foam. How fast is still unknown.
- **Safer faces lose the weight:** thin glass about 60 kg for four panels, wall cladding that cannot burn 95 to 110 kg and 34 mm thick (reviewer, rough). In the same report 3 to 4 mm glass failed the limit too, at a seventh to a tenth of the plastic sheet's fire; 6 mm glass with fire stops passed.

**A point for the fire thread:** the six roof panels are of the same make. A roof burns differently from a wall, but nobody has checked what they do above two bed windows.

## Heat, stones, life

- **Heat, open:** nothing cools the back, because foam is behind it. The skin reaches 66 to 78 °C in light air, 87 to 97 in dead calm (a hard case). **The foam's limit is 75 °C.** With a full battery all the sun becomes heat, which is left out of the count. An air gap would cool it, but makes the house too wide and gives fire a chimney.
- **Stones:** not tested by anyone we found. A crack is a live edge within reach.
- **Life:** the maker gives 5 to 12 years on the product and 25 on power by model; one shop gives [2 years](https://nohma.com/product/sunman-175w-flexible-solar-panel-earc-monocrystalline-panel/). A user reports about 30% less after three years for a glued panel of unnamed make ([source](https://vanpowercalc.com/en/flexible-vs-rigid-solar-panels-van-roof)), weak evidence. A glued panel cannot be changed without harming the wall skin.

## Products read

| | Power, size | Weight | Volts, open | Price |
|---|---|---|---|---|
| [Sunman 175 W](https://nohma.com/product/sunman-175w-flexible-solar-panel-earc-monocrystalline-panel/) | 1,504 x 673 x 2 mm, 173 W/m² | 3.0 kg | 23.9 | £290, out of stock |
| [Sunman 200 W](https://comparepv.com/panel/sunkean-smf200j-6x10db-e) | 1,172 x 1,026 x 2 mm, 166 W/m² | 2.7 kg | 41.1 | still to be read |
| [MiaSolé FLEX-03N, 110 to 140 W](https://miasole.com/wp-content/uploads/2019/01/flex-03n_2.6m_datasheet_5.pdf) | 2,583 x 348 x 2.5 mm, up to 156 W/m² | 2.6 kg/m² | 36 to 41 | still to be read; the same kind of sheet as in the fire test |

## What one and two failures do

| What fails | What a person gets |
|---|---|
| **One:** a panel cracks within reach, one hand on it, one on the house | **Up to 56 V, 111 mA with wet hands (500 ohm, a worst case). It stays until dark** |
| **One:** the same with each panel on its own converter, 28 V | About 56 mA: still over the 40 at which a hand may lock on. 20 V would meet it |
| **One:** lead rubs through in its pipe | As for the roof panels |
| **Two:** crack, and the bond from frame to battery minus broken | No clear way back through the house until something else joins them |

## What was checked

- **Review:** one separate reviewer, 8 findings. The first draft counted four panels and 700 W; two of those lay over the wheel openings and one over the red switch. It also quoted the fire test without its limits. All acted on; the corrections were tested, second review still due.
- **Confirmed by the reviewer:** energy in all five cities with separate sun sums (within 1%), December, voltage.
- **Hand sums and overlaps:** `tests/test_walls.py`.
- **Still to be run:** CAD, clash check, mass roll-up, power tests. Web sources were read through a tool that sums pages up. No shared number was changed.
