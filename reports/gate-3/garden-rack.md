# A light rack for the garden

2026-12-25. Paper design by hand sums; no CAD, no FEM, nothing built or bought. `python garden/rack.py` gives every number, [garden/rack_parts.csv](../../garden/rack_parts.csv) is the parts list.

**Result: 117 kg instead of the 155 kg in the weight list, 38 kg (84 lb) less.** The honest range is 105 to 140 kg: weights of tube and sheet are SOURCED, but lamps' clips, gutters, inserts and "not listed" are ASSUMED. The goal of 135 kg is met at the likely value, not at the top of the range. Price about 4,100 USD, 1,640 of it lamps.

![The rack from the walkway](garden-rack.svg)

## What the 155 kg were

| In the weight list | kg | This design | kg |
| --- | --- | --- | --- |
| Root trays with vines above | 90 | Trays, rails, posts, vine gutter, top rail | 31.7 |
| High shelves | 30 | Three shelves with gutters and a clear front | 25.9 |
| Low shelves | 20 | Three shelves, watered by hand | 15.6 |
| Lamps, fixings | in the above | Eight bars of 100 W, clips; corner plates, inserts | 17.5 |
| First mushroom box | 15.5 | Unchanged, not designed here | 15.5 |
| Not listed | 0 | 12% | 10.9 |
| **Together** | **155.5** | | **117.1** |

**Not in either number, and still in the weight list on their own:** wet clay and roots 35 kg, plants 15, water in channels 8, the garden's glass front 30, tanks 25, third mushroom box 10. Nobody has drawn the glass front either.

## Three ways compared

| | Weight of frames and trays | For | Against |
| --- | --- | --- | --- |
| Slotted aluminium profile | about 10 kg more (ASSUMED) | Easy to change | Slots hold wet dirt and slime |
| Stainless wire shelves | about 25 kg more (ASSUMED) | Bought ready | Water drips through; trays still needed |
| **Closed tube and pans that carry themselves** | as above | Smooth, few parts, light | Pans must be folded by a shop |

## How it is built

- **Pans:** folded aluminium 1.27 mm, 35 or 60 mm rim, three thin ribs below. They carry themselves from end to end, so shelves need no beams. Without ribs the floor of a tray would sag 21 mm and hold a puddle; with them 0.2.
- **Liner:** food-contact HDPE, 1.6 mm. **The plant food water never touches metal, and the liner lifts out for scrubbing.** Aluminium anodised, tube ends capped. Copper in the plant food eats bare aluminium, so a scratched pan has to be looked at.
- **Gutters:** at both ends of each high shelf and at the front and back of each tray, an outlet of 25 mm in each corner. **Water enters in the middle of a shelf and runs both ways.**
- **Frame:** tube of 1 inch, front rail and its feet 1 1/2 inch, wall 1/8 inch.
- **Bolts:** stainless M6 in pairs with nylon washers, so that steel and aluminium do not eat each other.
- **Two front posts** stand in the gaps beside the drinking water tank, at x = 2,165 and 3,245 mm. The rail runs at 505 mm, just above the tanks.
- **Low shelves** come off with four nuts, so that the dosing machine can roll out. They stay off the nutrient loop: water cannot run back from there across the walkway.

Growing area 3.0 m²: high shelves 1.46, low shelves 1.03, one leaf tray 0.5; the gutters cost 0.27. The plan needs 2.5 for leaves and 0.5 for shoots, so **nothing is left over.** Two more trays hold the roots.

## Does it hold on the road?

Loads of SAF-08: 3 g up and down, 0.8 g forward, 0.5 g sideways, 1.5 times on yield, one of two fixings open.

| Part | Times what the road asks (1.5 needed) |
| --- | --- |
| **Front rail with a whole post gone** | **2.0** |
| Pan of the high shelves | 4.1 |
| Front rail as built | 4.2 |
| One bolt left at a post | 6.0 |
| All other parts | 6.4 and more |

**The tube is stronger than needed.** Thinner tube would save about 5 kg, but this wall thickness is easier to bolt and dents less.

**The weak point is not the rack but the house wall,** a thin skin on foam. Each insert must hold, 1.5 times included and one open:

| Insert | Force |
| --- | --- |
| Floor, under a front post, pulled up | 1,294 N |
| Wall, high shelves, up or down | 584 N |
| Wall, back rail, up or down | 462 N |
| Wall, high shelves, pulled out | 415 N |
| Wall, vine gutter | 155 N |

Nobody has shown that the wall holds this. **Needed from the shell study:** potted inserts with a 100 x 100 x 2 mm plate behind the skin, and a pull test.

## What is not shown

- Years of shaking: only single hard bumps are checked. Bolts can work loose; look at them before each move.
- Joints as drawn by a shop, holes, and the left end of the front rail, which needs a hold at the mushroom cupboard.
- **No bar lamp was found that fits a 1.0 m or 0.7 m shelf;** the chosen one is 1,148 mm long. The same weight per watt is ASSUMED.
- Aluminium in warm wet garden air for years. The liner and the washers are the answer on paper only.
- The floor plan is a first version. The weights are not put into `params/th01.yaml`; that is for the requirements and weight threads.

## Next

CAD of the rack on Kurt's computer; pull test of an insert; choose shorter lamps; the third mushroom box and the glass front.

**Sources, read 2026-12-25:** [1 in tube](https://speedymetals.com/p-4681-1-sq-wall-sq-tube-6063-t52-aluminum.aspx), [1 1/2 in tube](https://speedymetals.com/p-4678-1-12-sq-wall-sq-tube-6063-t52-aluminum.aspx), [thin tube, weight only](https://www.metalsdepot.com/aluminum-products/aluminum-square-tube), [aluminium sheet](https://speedymetals.com/p-1938-005-5052-h32-aluminum-sheet.aspx), [HDPE sheet](https://www.usplastic.com/product/1-16-x-48-x-96-hdpe-sheet/46010), [lamp](https://trimleaf.com/products/photontek-100w-full-spectrum-supplemental-led-light-bar). Yield strengths are usual handbook values, not read off a data sheet.
