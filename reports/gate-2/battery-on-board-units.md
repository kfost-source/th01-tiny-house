# Two lithium units outside on the house: product, fixing, fire wall, weight

2026-12-25. **DRAFT for the owner's page. Makers' papers read as text, hand sums, ASSUMED parts. Nothing built, burnt, shaken or measured; nobody contacted. Nothing here is called safe.** The owner decided: the batteries always stay on board, and may hang on the outside. The bed fire thread judges the places for getting out (`reports/gate-3/wall-battery-places.md`, then `battery-on-board.md`). This page gives product, fixing, fire wall and weight.

## Answer

- **No outside place is shown to work.** The fire thread's advice up to now: do not hang them on this house, in front or behind. Gas from Discover's four cells can reach 11.6 m if it comes fast, one fast cell on a calm night 11 to 16 m, and poison may reach farther. Every way out is within about 6 m of the rear.
- **The rear wall, fire's least bad place on board so far, also fails on weight balance as counted:** about 500 to 530 kg, 90 to 120 more than the weight list. Only 45 to 75 kg stay under the 5,670 limit, and the hitch carries 18.0 to 18.3% where we ask at least 18.8. With the axles as far back as the plates allow it is 18.5 to 18.7. So weight must also come off the rear, or move forward.
- **Two niches behind the wheels, one unit in each side, keep the balance** (19.3%) and stand away from a crash from behind. About 490 kg. They cut into kitchen and dosing machine, and gas then comes out on the sides where doors and windows are. **Fire has to judge that.**
- **Unit: Discover, 16 kWh, is the best documented one to ask about, not to buy.** The gas figures belong to its house version, the words on trailers to its vehicle version; no paper says they are the same inside. EG4 publishes neither cells nor gas.
- **No arrangement here saves weight.** Fire wall, frame and guards eat more than the lighter units save.

## 1. Which unit

| | Discover 16 kWh | EG4 14.3 kWh | Victron SuperPack NG, six of 5.1 kWh |
| --- | --- | --- | --- |
| Weight | 272 kg | 280 | **246** |
| Cells that ran away, whole unit | 4 of 16 (house version) | **not published** | **no test of a whole pack found** |
| Burnable gas | 684 L | not published | not known |
| Next unit caught? | No, 25 mm apart, upright | "no propagation between units", 152 mm apart | not known |
| Position | **On its back advised,** never back up | "Always" upright | Upright or on its long side |
| Vehicles | RVs and "mobile construction trailers" listed as places; nothing on being towed | Nothing | Brackets for vehicles supplied; "sensitive to mechanical shock" |
| Forbidden outside | Direct sun, **salt spray,** condensation, flooding, "excessive vibrations" | Direct sun, direct rain, standing water | Direct sun, heavy rain |
| Price | two $6,500 to 8,550 | two about $7,700 (the 16 kWh type) | six about $18,400 |

Sources and all other units: [the page on wall batteries](battery-wall-units.md).

**Smaller units do not help on paper.** Four of about 7 kWh, set apart, would limit a fire only if one cannot light the next and each gives little gas. No paper found shows both. Packs of 100 Ah lost 2 to 8 of 16 cells in [published tests](battery-packs.md). Victron's threaded gas outlet is worth a question to the maker, no more yet.

**What the test does not cover for us:** the vehicle version, towing, a lying unit. Upright on a wall is nearest to the test, but the vehicle manual advises lying on the back. Upright at the rear also goes against its limits for salt and vibration, and in Phoenix for heat. **So expect no warranty** ([page on packs](battery-packs.md)).

## 2. Fixing for the road

| Load | What we propose | State |
| --- | --- | --- |
| Weight | A steel platform on the trailer's frame. The units stand on it; **the house wall carries nothing** | EG4 asks for feet that carry the weight; frame not calculated |
| Brakes, bumps | Cradle and two straps for each unit. Our load rule SAF-08 (3 g upward, factor 1.5, one fixing open) gives **6.2 kN** for 140 kg; 8 g sideways about 11; **the 20 g along the road that [battery-place](../gate-3/battery-place.md) asks: 27 kN** | CALCULATED, no drawing |
| Shaking | Rubber feet between platform and cradle | **No maker gives a number.** This needs a shake test or the maker's word |
| **Crash from behind** | 300 mm free of hard things behind the unit, and a guard tied to both frame rails (350 kN, 20 kJ asked). Fuses at the units, cables leaving forward, a cut-off that can be reached with the rear crushed | **Not calculated; 40 kg is a placeholder.** Without the 300 mm a car at 13 to 27 km/h could already reach the battery. Short circuit, gas and fire can come hours later |
| **Salt, stones, rain** | Closed plate below and toward the wheels, open at sides and top; rinse after salted roads | The tires throw spray 0.7 m ahead of the rear wall, and the air behind a house on the road pulls it in. **Discover: salt spray and condensation are ruled out, so no.** EG4: no direct rain or standing water, salt not mentioned. Victron: no heavy rain. A plate lessens it; it does not make the place allowed |
| Sun | Shade 30 to 50 mm off the unit, open top and bottom | Both makers forbid direct sun |
| Heat | Shade and air only. Phoenix: cells about 46 to 53 °C at worst (SIMULATED) against our own limit of 45 | Over our limit; Discover wants air up to 40 °C |
| Frost | A 45 mm foam jacket, about 43 W for each unit at -20 °C. Bare it needs 423 W and the heater has 250 | Not in any fire test. **Below half charge in deep frost Discover can lock itself:** no heat, so no charging, until a charger delivers. The control must keep both above half. **Left on in summer the jacket can bring cells to 57 to 70 °C,** so it needs an alarm |

## 3. The wall toward the house, and the gas

- **Build-up E of the fire thread:** steel, two layers of 20 mm microporous board, steel; 41 mm, 22.6 kg/m², 42 minutes on paper. The lighter G (20.2 kg/m²) holds 26 to 31, and our rule asks 30.
- **Tight means:** one welded steel sheet with turned edges, no cable or pipe through it. Cables leave at the side, outdoors.
- **Size:** an Australian rule quoted in the fire barrier study asks 0.6 m past the units at each side and 0.9 above: 3.8 m², **87 kg in E.** Over the whole rear wall in G about 116.
- **No opening in the rear wall,** neither door, window nor pipe.
- **Gas over the roof: not proposed.** It would add about 50 kg. The height is there, about 640 mm between the panels and the road limit. But a shaft open below lets wind push gas out at the sides; a closed one fills with a mixture that can explode. That is the closed box we already ruled out.
- **So the gas goes into open air right behind the house. This is the danger that stays,** see the Answer.

## 4. Weight, hitch and size

CALCULATED, `sim/battery-box/on_board.py`. Units, fixing, fire wall, stronger frame, guards, cut-off, jackets. **Parts besides units and fire wall are guesses.** The house's own weight, about 5,460 kg with today's battery, is a working figure.

| Place outside | Complete weight, Discover / EG4 | House, Discover | Left under 5,670 | Hitch share as drawn (at least 18.8%) |
| --- | --- | --- | --- | --- |
| Rear wall, fire wall 3.8 m² | 501 / 509 kg | 5,597 kg | 73 kg | **18.3%** |
| Rear wall, fire wall over all of it | 529 / 537 | 5,625 | 45 | **18.0%** |
| One niche in each side, behind the wheels | 490 / 498 | 5,586 | 84 | 19.3% |

Today's battery stands at 412 kg in the weight list. A guard that really works, the new door and the moved heat pump, hood outlet and window are **not** in the sums. **So it is not shown that the house stays under its limit.** Moving the rear heat pump forward helps the hitch a little. Belongings at the front wall add up to about 170 kg on the hitch, so the share changes with packing.

- **Outer width on the road, 2,438 mm at most.** The body has 2,420. Nothing 250 mm deep can hang on a long side without a niche.
- **Niche:** 690 mm are free between wheels and rear end. One unit fits in each, two side by side do not. About 0.4 m of depth goes from the room.
- **Length at the rear wall:** 100 mm of air, the unit and 300 mm to the rear edge make the house about 8.05 m long, 0.25 more than today; 8.6 is the limit.
- **No door beside the units:** two units, 0.91 m of distance and a 0.76 m door need 2.63 m; the wall has 2.42. At the corners, one each, there is even less room between them.
- **Under the floor:** out for now. The gas of four cells can make more air burnable than there is under the house (15 m³ against 11), and between the wheels and the rear end 0.69 m are too short for the deck we had drawn.

## What the change of plan costs

- **The glass door goes, and the rear room must get another way out, in a side wall far ahead of the units.** A fixed window is not one: in a kitchen fire people at the table could be trapped behind the hob, and a cooking fire is roughly ten times likelier than a battery fire (fire thread). **Until layout shows such a door, the rear wall falls.**
- Kitchen window, hood outlet and rear heat pump move away from the units. Garden and table lose light.
- Money not summed.

## What is missing

1. **Fire:** litres, seconds and hydrogen fluoride of a failing unit. Without it no place on the house can even be tried in a burn test.
2. **Road:** a maker's written yes to being towed, and a shake figure.
3. **Frame, crash guard, floor plan:** not calculated or drawn.

Items 1 and 2 need contact with makers, so the owner's yes.

## Checks

`tests/test_battery_wall_units.py`. One separate review, eight findings, worked in: the first version called the rear wall 6 kg heavier than the list, with a fire wall that was too small and a crash space that broke our own rule. The corrected page was not reviewed again.
