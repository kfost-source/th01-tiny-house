# The battery's fire floor at the axle hangers' knees

2026-12-29, floor battery. Design stage: CALCULATED by hand from partly ASSUMED inputs; a burn test of this edge comes with the laboratory test of the whole arrangement (PT-45). Belongs to [DEC-055](../../decisions/DEC-055.md) and [DEC-074](../../decisions/DEC-074.md). **The sleeping ban and the ban on starting a battery half stay as they are.**

## In short

1. **The main board of the fire floor keeps its straight edge, without a notch.** Its two long edges move 90 mm inward, to y 480 and 1,666. The loose strip beside it gets wider and makes the room.
2. **Only the two rear knees need the place.** The front ones end at x 2,515, or 2,530 with the axles back; the fire floor starts at 2,584, 54 mm further back.
3. **A closing piece fills the place at each rear knee.** It is made when the axles stand for good, and it comes out again for the yearly look at the bolts.
4. **All four knees need a jacket and all four hangers a cap,** or the bare steel carries heat into the rail and the house floor.
5. **Newer and worse, wins over the minutes on this page:** [the heat through the hangers](rail-heat-at-the-hangers.md) counts the battery's bare tube ends too and finds about 6 minutes at 800 °C with the rail's fire boards and pads on, 2 as drawn without them.
6. **Still unmet: 30 minutes along the rails at the hangers.** On paper the metal at the rail's top, where the house floor is glued on, passes 75 °C after about 9 minutes at 800 °C; before the knees it was 8. The main board's own 30 minutes stay as they were.

## Why the edge moves

| | Edge at y 390, with a notch | **Edge at y 480** |
| --- | --- | --- |
| Main board | 7 mm notch, a cut in its watertight skin | whole |
| Room in front of a knee's foot for a hanger bolt, 90 needed (M16 x 80 with a low head) | 10 | **100** |
| Joint to the nearest battery | 244 | 134 at the lower board |

By the trailer's page the bolts go in from the inside, and the house floor is already on when the axles come. So with the old edge the upper bolts of the hangers beside the fire floor (from x 2,692 on) had no way in. The build plan (R2) draws the shared bolts outward instead; both ways fit now.

## Sizes, house axes, sun side

The door side is the same, mirrored at y 1,073. For CAD: `sim/floor-pack/dec-055.yaml`, `fire_floor`, `fire_floor_joint`, `fire_floor_at_the_rear_knees`.

| Part | x | y | z |
| --- | --- | --- | --- |
| Main board | 2,584 to 3,732 | upper board from 480, lower board from 500 | 648.5 to 689.5 |
| Loose strip | the same | 352 to 480 above, to 500 below | the same |
| Its steel tongue under the main board, 1.5 thick, M5 every 100 | the same | 500 to 530 | 647 to 648.5 |
| Steel of a rear knee in the fire floor's height | 3,397 to 3,541; with the axles moved 3,377 to 3,556 | 352 to 397 | up to 684 |
| **Closing piece** | **3,360 to 3,580** | **400 to 500, straight outer edge** | 648.5 to 689.5 |
| Slot beside the foot, filled | 3,360 to 3,580 | 352 to 400 | the same |
| Cover plate, stainless, 1 thick, cut round hanger, foot and the two upper washers | 3,355 to 3,585 | 352 to 430 | 647.5 to 648.5 |
| Cap on the hangers' tops, microporous board in foil | whole hanger | 353 to 363, at the feet to 382 | 684 to 694 |
| Jacket on each knee, 25 wool in stainless foil; 13 over the rear ears; at the front feet it ends against the rail angle, 18 away, 3 with the axles back | round foot, ears and 70 of the bar | 380 to 515 | 480 to 645 |

## How it is meant to close

On paper; the burn test has to show it.

- **Flame:** two boards with a 20 mm step in the joint. The slot is filled with cut pieces of the cased board where 25 mm or more are free, else with ceramic fibre pressed to half its thickness, in foil. A strip that swells in heat runs along the closing piece's edge. The joints between strip pieces are stepped by 20 as well.
- **The same filling, cover and bead go to every other gap beside steel:** round each bolt head under the strip, along the shims between web, hanger and foot, and into the pocket over each of the four tube ends (y 352 to 400, between the angles). That pocket is packed first, then its strip piece slides in along the road.
- **Gas and spray:** a stainless cover from below with fire-rated silicone all round. Water in the wool ruins it, so foil and bead both count.
- **Water from a broken tank above:** the main board's upper skin laps 25 mm over the strip. It runs down 134 mm or more outside the batteries. At a rear knee it can follow the bar inward to y 644, behind the batteries; a drip edge at the jacket's lower end sends it down before that.
- **Heat:** jacket and cap. The jacket is full of wool, so no gas can collect in it; a drain hole sits at its lowest point.
- **No screw goes through a board.** The M5 hold in the main board's lower skin.

## Heat at a knee

Flat fire from below for 30 minutes, hanger bare below the rail with fire on both faces. A slice of rail as wide as the foot, no heat leaving it sideways and the rail's flange left out, which is careful. Minutes until the rail's web passes 200 °C, the floor's skin over the 15.5 mm gap above hanger and foot 75 °C, and the metal at the rail's top 75 °C:

| | 800 °C: web / skin / rail's top | 1,000 °C |
| --- | --- | --- |
| Hanger behind the rail's 10 mm board, before the knees | 15 / 12 / **8** | 12 / 10 / **7** |
| **Knee's foot bare** | **9 / 5 / 3** | **6 / 4 / 2** |
| **Jacket and cap** | 18 / 23 / **9** | 14 / 20 / **8** |
| The same, jacket only 13 thick | 17 / 23 / 9 | 13 / 20 / 7 |
| Jacket, cap and 25 mm wool on the hanger below the rail too, axle tube left out | over 30 / over 30 / **19** | over 30 / over 30 / **15** |

- **Jacket and cap leave the place no warmer than it was before the knees.** That is all they do.
- **The bigger way for heat is the hanger itself.** It hangs bare below the rail, down to z 195, and leads heat into the aluminium. The house floor is glued to the rail's top, so its foam can soften there long before the fire floor gives way. How far the floor's skin lags behind the metal is outside this sum.
- **This was open before the knees** ("the aluminium rails lead heat round the fire floor"); now it has a number. A cover on the hangers below the rail helps most, and even that leaves the rail's top at 15 to 19 minutes. It would sit on welds that have to be looked at every year, so it needs trailer and fire study together.
- The sum leaves out joints, moving gas, the axle tube's own heat and fire from the tire's side.

## Axles 20 forward and 15 back: yes

| Place | Left over, mm |
| --- | --- |
| Front knee's foot to the rail angle, axles back | **3** |
| 15 mm fitted at the gas outlet, axles forward | 12, or 7 if the axle tube uses up its 5 of tolerance |
| Power plugs, axles back | 17, or 12 |
| Guard to the rear axle tube, axles forward | 17, or 12 |
| Front knee's bar to the front cross tube, axles back | 25 |
| The same with its jacket | 14 |
| Rear knee's bar to the side beam | 41 |

With the axles more than 4 back the rear hanger is cut at x 3,748; the packer starts at 3,750.

## The road guard

Closing piece, jackets and caps stay outside it: the guard spans y 610 to 1,536 at z 280.5 to 317.5, jackets end at y 515 and z 480. Its way down stays free. A jack under it lifts the battery's frame, and these parts hang on the fire floor and the knees. Each rear jacket takes about 0.02 m² of the 0.2 or so that stand open between rail and side beam (rough guess); the fire study has to count that again.

## Open

- The fire study still has to read the whole edge. No product is chosen for strip, bead or jacket.
- Hold-down of the main board against burning gas from below was open before and stays open.
- About 5 kg more, ESTIMATED: jackets 2.6, tongues 0.8, caps 0.8, closing pieces 0.8.
- Build plan, owner "Plan the build": F1 still says 31 mm and one strip cut round the heads; R2 names an 8 mm packer (10 now) and draws bolts outward, the trailer's page puts them in from inside; strips and closing pieces belong between R2 and R3; the yearly bolt look now includes taking off four jackets, two closing pieces and the strip piece ahead of each, 220 long or more. At the other bolts the nuts outside may do.
- **A separate reader** went through geometry, bolts, closing and heat on 2026-12-29 and found nine things, all worked in: among them the rail's top left out of the heat sum, fire on one face of the hanger only, and gaps at tube ends and bolt heads without a filling. These mends are read by the author only.

## Evidence

`sim/floor-pack/knee_notch.py` and `.txt`; `tests/test_floor_pack.py` compares the battery's CAD file with the hangers' files and lowers a battery with the axles at both ends of their play.
