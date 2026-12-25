# Where can the house batteries stand?

2026-12-25, shorter gooseneck, six packs (271 kg). **DRAFT. Hand sums from ASSUMED places, layers and weights. Nothing drawn in CAD, burnt, built or measured, and no place here is called safe.** Why asked: the [fire barrier study](https://github.com/kfost-source/th01-tiny-house/pull/49) advises against any box under a seat until the blast of battery gas is solved.

> **On hold, 2026-12-25.** The fire thread finds that no closed box of our own can be shown to hold a blast, in any place: the packs block the opening, and the 10 kPa used below is not supported. The search moved to closed units in open air: [battery packs](battery-packs.md). If a locker comes back, the full loop (3.6 W/K) is the working size: **add 6 kg to every locker weight here.** **All temperatures below are too low:** the packs give off more heat than counted; with the losses now assumed the digital twin finds 43.6 °C with the small loop and 39.1 with the full one.

## Answer

**First choice: a gas-tight locker on the sun side at the rear, inside the body's outline, opened only from outdoors.** Nobody is above it, and its whole outer wall can blow out with no frame rail in front. It hardly changes the load on the hitch. **With packs it comes to about 370 kg if four savings hold, 394 if not;** the weight lists carry 362 (91 for box, barrier and cooling). Five points can still stop it:

1. **Table and rear seat are right beside it.** The inner wall must hold heat, gas and pressure. Still to be tested, not approved by anyone.
2. **It does not fit today's plan.** The dosing machine stands there and must change sides with the power bay. At the front end the locker also cuts about 120 mm into the water treatment box and the root trays. Moving it back breaks the 300 mm to the rear edge. Layout must redraw.
3. **Diesel is too near.** The backup heater is drawn right under it, and the box for two diesel cans hangs on the very wall that should blow out. Both must go.
4. **The garden glass begins beside it** and reaches 1.5 m higher. No shield for it is found yet.
5. **It is about 60 mm longer than the wall free of glass** and takes about 40 mm from the table.

## The places

x from the inside of the lower front wall, y from the sun side, mm. Hitch: change against today's place.

| | Who is above or beside | Gas and blast | Way out if it burns | Hitch | Crash | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| **A. Locker, sun side, rear,** x about 3,455 to 4,515, 180 mm above the floor | Above: nobody. **Beside: table and seat** | Whole outer wall, 1,060 x 640 mm, to the sun side | Front door, on the other side, about 2 m from it. Rear window lost | +10 kg | 298 mm to the outer rear edge; **side hit;** over the rear tyres | **1, if layout can clear it** |
| **G. Side boxes outside the rails,** other, narrow packs: four ahead of the wheels, two behind | Above: only the strip along the wall | Outer sides free | **Bath window is right over them.** Front door free from the sun side boxes | +110 | Side hit, tyres near | **2, reserve.** New packs; no fire certificate seen |
| **C. Under the garden, between the rails, ahead of the axles** | Garden, edge of aisle and bath | Only through a hole in the rail, where it bends most | Rear window free; front door about 1.2 m away | +140 | Well protected | 3 |
| **F. Box on wheels that rolls out when parked** | Nobody while it is out | Free on all sides | All free | 0 on the road | As today | 4. 340 kg by hand on grass; useless if not done |
| **B. Behind the wheels under the floor, as now** | **Table, seat and aisle above** | Only through a hole in the rail, and a duct | Front door. Rear window lost | 0 | 331 to 346 mm | Out until blast is solved |
| **D. Outside on the rear wall** | Nobody above | Free to the rear | Beside the rear window | -57 | **First thing hit** | Out |
| **E. Under the neck** | **Bed floor above** | Toward truck and bed | | +270 | | Out: only 330 mm deep |

- **Two smaller places with today's packs** do not work outside the rails: 358 mm are free, a pack is 442 mm wide. Inside, a second locker would take a second wall.
- **G** needs packs like [this one](https://www.vatrerpower.com/products/vatrer-48v-105ah-lithium-golf-cart-battery-for-club-car-200a-bms-4000-cycles-max-10-24kw-power): 559 x 248 x 254 mm, 44 kg, IP67 (SOURCED). The low power box would have to move.
- **Hitch level:** the trailer thread plans 1,125 kg. Our sum starts from an older 17.3%, so use only the differences.
- A moves the balance 44 mm to the sun side and 50 mm up (CALCULATED). With dosing machine and power bay swapped, about 24 mm to the sun side remain (reviewer's sum).

## The locker

**Size:** two stacks of three, about 1,060 x 660 x 640 mm outside, with 46 mm of barrier on the inner sides, 45 mm of foam in the outer wall and a wall between the stacks.

**Weight without packs, CALCULATED from ASSUMED parts:**

| | kg |
| --- | --- |
| Barrier G (steel, blanket, microporous board, steel) on top, back and both ends, 2.2 m² | 45 |
| Fire-side sheet 1.0 mm instead of 0.73, for the push of a blast | 5 |
| Barrier under the packs, 0.7 m² | 12 |
| Wall between the two halves | 9 |
| Steel frame: posts, ribs, two rings, mounts | 34 |
| Outer wall that blows out, trays, vent, detector, fuses, bolts | 18 |
| House wall it replaces | -5 |
| **Sum** | **about 116** |
| Small loop | 7 |

The box under the floor comes to 70 kg by the same kind of sum (`sim/battery-box/box.py`), plus 38 to 65 for the floor's barrier: 108 to 135.

## The lightest honest version

All with packs, all by the same kind of sum (`versions()` in `sim/battery-box/places.py`), ASSUMED, expect 10% either way at least.

| | kg with packs | Against the 362 in the weight lists |
| --- | --- | --- |
| Box under the floor with its floor barrier | 379 to 406 | +17 to +44 |
| Locker, first sum, with small loop | 394 | +32 |
| **Locker, light** | **370** | **+8** |
| Locker, light, narrow vehicle packs | 355 | -7 |
| Side boxes, narrow vehicle packs | 357 | -5 |

| Step to the light one | kg | Condition |
| --- | --- | --- |
| Leave out the wall between the halves | -9 | Nobody can prove today that it holds. Keep 46 mm of room for it |
| Room-side sheet 0.4 instead of 0.73 mm | -6 | The fire-side sheet alone is gas-tight and strong. Barrier G must be judged again with it, and survive shaking |
| No house floor under the locker | -6 | The barrier under the packs stays: rear tyres are below. Shell must agree to the opening |
| Simpler upper ring, lighter mounts | -4 | Trailer thread: at 8 g sideways 26.5 kN pull about 0.64 m above one rail, some 17 kNm. **Still to be checked** |

- **Without packs the light one is about 99 kg.** The target of 91 is missed by about 8. **We see no honest way there with today's packs** without thinning the fire barrier.
- **All sides keep the full barrier.** The front end stands at water treatment box and vines, the rear end at the seat, so blanket alone (8 minutes instead of 15) does not do.
- **Do not change packs for 15 kg yet.** The narrow ones are sealed and made for vehicles, but no fire test certificate was seen, and whether they talk to our inverters is still to be looked at.
- **Side boxes** put 110 kg more on the hitch and stand under the bath window.

## Wall, glass and heat of the locker

**Inner wall.** Welded steel, no hole toward the rooms: cables, tubes and vent leave outdoors first. 1 mm sheet on 40 x 20 mm steel posts every 200 mm carries 10 kPa with 200 N/mm² in the sheet and 46 in the posts (CALCULATED). The push is then 6.8 kN, which the frame must take to the floor. **Which pressure a blast really gives is still unknown;** 10 kPa is a guess for a large light panel. A specialist must set it. Posts that go through the barrier carry heat and must be broken by board.

**Garden glass: open.** Gas at about 970 °C was measured over a burning cell. The locker ends 820 mm above the floor, the glass goes from 800 to 2,300, and flame rises. A wall that swings open does not shield it (a first idea, withdrawn after the review). So it takes fire glass or a closed panel over the full height beside the locker, an outer house wall above it that does not burn, and a strip outdoors where nobody stands. How wide: fire thread. **Not downward:** flame under the house and on dry grass comes back up.

**Two halves.** A wall between three and three packs fits the two electrical halves. It is meant to keep a fire to one half and leave the other for lights and alarms. **Unproven,** and both share one outer wall and one vent until that is drawn.

**Heat.** Six packs, rooms at 28 °C, highest in the Phoenix week with 3 K warmer air / hard case, SIMULATED:

| | Rooms 28 °C | Rooms 30 °C | Room unit dead, rooms 35 °C |
| --- | --- | --- | --- |
| No loop | 42.1 / 44.9 | 43.2 / 46.0 | 45.9 / 48.6 |
| **Small loop, 1.5 W/K** | **36.7 / 38.4** | **38.2 / 39.8** | 41.7 / 43.4 |
| Loop as before, 3.6 W/K | 33.8 / 34.8 | 35.4 / 36.5 | 39.5 / 40.6 |

**The locker needs a loop in Phoenix. Half the earlier size just does;** with rooms at 30 °C it leaves 0.2 °C to the limit of 40. The full size leaves 3.5 for about 6 kg more. A dead loop stops charging. Tubes go outdoors first, never straight through the inner wall. In Minneapolis' coldest three days the locker would settle near 6 °C with rooms at 20, so **it still needs its warmer** to hold 10.

**Service.** From outdoors through the outer wall: packs come out one at a time, 45 kg each, two people. The box under the floor had to be lowered as a whole.

**Below it** are the tyres of the rear axle in part. The barrier under the packs and a tray must keep burning drops off them.

## Checks

- Lever by hand: 341 kg moved 2.33 m forward over 5.67 m is 140 kg, as in the script. `tests/test_battery_places.py`: 4 tests.
- **Reviewed once by a separate reviewer,** a Claude helper and not a person: 10 findings, all worked in. The worst: a lighter version without the barrier under the packs (338 kg, withdrawn), a frame and sheet weighed thinner than their strength sum, collisions and diesel not named, and the glass shield. **The corrections still need a second review.**
- Withdrawn earlier: 38 and 41 °C without a loop.

## Next

| What | Who |
| --- | --- |
| Swap of dosing machine and power bay; 60 mm of glass; 40 mm of table | Layout |
| Beside table and seat: yes or no; panel size, pressure, glass | Fire thread, later a specialist |
| Frame through 180 mm of floor height to the rails | Trailer |
| Heat wave and cold with the locker | Digital twin |
| Only then: the locker in detail | This thread |
