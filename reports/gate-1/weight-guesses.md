# Which guesses decide the weight, and what we know instead

> 2026-12-25. Status: Concept, not final. The find on skins and foam was rebuilt by a separate reviewer from the plan file, with 632 kg before laps against 624 here. The web sources and the odds were still to be checked. For the next run of `sim/weight/chosen/`; not in its results. Frame, battery and windows are left out: others are working on them.

**Result: counted panel by panel, skins and foam come to about 640 kg instead of 721.** The older figure was scaled from a longer house and never counted again. This find alone lifts the odds of passing the departure check by about 15 points, less glue and narrower ranges by about 5 more (CALCULATED). They only make up for what other parts gained in the meantime.

## The 15 parts, by how much they blur the result

"Share" is the share of all uncertainty apart from the frame.

| | Part | Share | Old, kg | New, kg | Where the new figure comes from |
| --- | --- | --- | --- | --- | --- |
| 1 | **Skins and foam** | 44% | 641 / 721 / 831 | **590 / 640 / 750** | CALCULATED, [`skin_panels.py`](../../sim/weight/chosen/skin_panels.py): 66.4 m² give 624 to 632, plus about 11 for laps. High end: every skin 1.5 mm or thicker. Foam 33 and 48 kg/m³ SOURCED, [10% either way](https://www.boatbuildercentral.com/MSDS/Diab-Divinycell-H-Dec-2020-rev19-IMP.pdf). Skins 1,900 kg/m³; a [dealer's glass-epoxy sheet](https://www.mcmaster.com/product/8667K33/) has 1,910 |
| 2 | Furniture, inner walls, coatings, lamps, bay box | 8% | 164 / 198 / 243 | 172 / 198 / 229 | Rebuilt with the kitchen board (33): ten blocks 132, stairs 26, bay box 25, coatings 14, table 10, shelves 9, lamps 5 are 221 of 231. The rest is trim, ASSUMED. The bed wall with its door, 22, is in the fire steps line |
| 3 | Plants, wet root media, water in channels | 7% | 53 / 86 / 128 | 66 / 86 / 112 | Same parts, but five separate guesses do not all go wrong the same way. No new weight |
| 4 | Glue and resin | 4% | 29 / 52 / 84 | 21 / 37 / 60 | Two faces of 65 m² at [150 to 350 g/m²](https://industry.sika.com/en/home/transportation/structural-adhesives/lamination-adhesivesforsandwichpanel/adhesives-for-the-lamination-of-sandwich-panels-of-caravans-and-motorhomes/sikaforce-712-l7.html) SOURCED for one glue; glue between boards is in line 1 |
| 5 | Cables, fuses, boxes, rack, safety parts | 4% | 132 / 157 / 187 | 135 / 157 / 180 | Electrical counts 207 kg in all, inverters included; the list has 206.5. In review |
| 6 | Frames round openings | 3% | 42 / 63 / 92 | no change | 37.7 m of edge. 1.7 kg/m stays ASSUMED until one is drawn |
| 7 | Hard points, plates, sealant, trim | 3% | 24 / 42 / 71 | no change | Nobody has listed the fixing points |
| 8 | Interior parts nobody has listed | 2% | 0 / 20 / 45 | no change | A reserve by its nature |
| 9 | Heated covers, stone guard, outside doors, wheel covers | 2% | 64 / 81 / 103 | no change | Still to be drawn. Perhaps 10 counted twice with the battery's box |
| 10 | Tanks, pumps, pipes, heater | 2% | 151 / 170 / 188 | no change | Counted by plumbing; no tank maker named |
| 11 | Shower, basin, toilet, fan | 1% | 46 / 60 / 80 | 52 / 60 / 72 | Shower 35 CALCULATED, toilet 10.9 SOURCED; basin with cabinet 14 ASSUMED |
| 12 | Rear guard | 1% | 21 / 35 / 53 | no change | A square steel tube of 102 x 4.8 mm, 2.2 m long, would be 31 without brackets (CALCULATED). Still to be designed |
| 13 | Garden rack | 1% | 115 / 131 / 147 | 90 / 105 / 119 | Garden's own parts list; top shelf and mushroom box dropped |
| 14 | Ground panels with backing | 1% | 100 / 110 / 130 | no change | Backing not proven in wind |
| 15 | Air: exchanger, ducts, fans, mounts | 1% | 67 / 80 / 96 | 74 / 87 / 103 | **Heavier.** Climate's parts list, wall heaters taken out |

**Heavier than thought:** air 7. **Lighter:** garden rack 26 because parts were dropped, skins and foam 81, glue 15.

**A double count found on the way:** the closed clothes cupboard, 12 kg, reported as an addition, is already in the 132 kg of the ten blocks. It must not be added again.

## Weigh these first

1. **One square metre of finished wall panel,** glued and finished. It settles lines 1 and 4, about half of all uncertainty. Cheapest and most useful.
2. One metre of framed window edge with its corner angle (line 6).
3. One planted tray, wet and drained, and one full channel (line 3).
4. One finished cupboard (line 2).
5. The dosing machine on a scale: 162.5 kg is CALCULATED from its files, still to be weighed.
6. The first ground panel with its backing (line 14).

## What could make the find wrong

- **Thicker skins.** 1.2 and 0.8 mm are the least that passed on paper. Every skin at 1.5 mm or more would add about 108 kg to the 632 (the reviewer's sum), and the find would be gone. **So the shell's skin has to be named by a real product.**
- **The plan changes.** Counted from the layout's second version, with the kitchen window closed.
- **The old study checks out:** the same sums give 751 kg for its longer body, where it had 727; 11 of the difference is a firmer floor foam chosen later. So the method does not read low; the old scaling to this house read high.

## Against the layout's own list

The layout's third version (d357b2d) sums to 5,659 kg with everything aboard, this list to 5,649 before the changes above. The groups that differ by more than 5 kg, this list minus the layout's:

| Group | kg | Why |
| --- | --- | --- |
| Glass, doors, screens | +29 | Kitchen window gone there; blind and hinges sit elsewhere |
| Covers, outside doors, small parts | +29 | More small parts here, still to be drawn |
| Climate | +22 | Diesel heater already out there |
| Battery | +12 | Smaller fire barrier there |
| Interior | -30 | Fire board 12, rear steps 12 and food drawers 6 are new there |
| Garden | -24 | Old rack figures plus a remainder there |
| House anchors | -20 | Not on the road any more |
| Water parts | -13 | A remainder of 8 there |
| Shell | -12 | The old guessed stiffener of 25 is still there; both lists hold the old skins and foam |
| Water on the road | -10 | 30 L to drink there, 20 here |
