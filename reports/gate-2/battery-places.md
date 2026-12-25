# Where can the house batteries stand?

2026-12-25, shorter gooseneck, six packs (271 kg). **DRAFT. Hand sums from ASSUMED places, layers and weights. Nothing drawn in CAD, burnt, built or measured, and no place here is called safe.** Why asked: the [fire barrier study](https://github.com/kfost-source/th01-tiny-house/pull/49) advises against any box under a seat until the blast of battery gas is solved.

## Answer

**First choice: a gas-tight locker on the sun side at the rear, inside the body's outline, opened only from outdoors.** Nobody is above it, and its whole outer wall can blow out with no frame rail in front. It hardly changes the load on the hitch. **With packs it comes to 338 kg if five savings hold, 378 if not;** the weight lists carry 329. Four points can still stop it:

1. **Table and rear seat are right beside it.** The inner wall must hold heat, gas and pressure. Not tested, not approved by anyone.
2. **The dosing machine stands there today.** It must change sides with the power bay. Layout is checking.
3. **The garden glass begins beside it.** Flame from the blown-out wall must not reach it.
4. **It is about 60 mm longer than the wall free of glass** and takes about 40 mm from the table.

## The places

x from the inside of the lower front wall, y from the sun side, mm. Hitch: change against today's place.

| | Who is above or beside | Gas and blast | Way out if it burns | Hitch | Crash | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| **A. Locker, sun side, rear,** x about 3,455 to 4,515, 180 mm above the floor | Above: nobody. **Beside: table and seat** | Whole outer wall, 1,060 x 640 mm, to the sun side | Front door, on the other side, about 2 m from it. Rear window lost | +10 kg | 300 mm to the outer rear edge | **1** |
| **G. Side boxes outside the rails,** other, narrow packs: four ahead of the wheels, two behind | Above: only the strip along the wall | Outer sides free | **Bath window is right over them.** Front door free from the sun side boxes | +110 | Side hit, tyres near | **2, reserve.** New packs; no fire certificate seen |
| **C. Under the garden, between the rails, ahead of the axles** | Garden, edge of aisle and bath | Only through a hole in the rail, where it bends most | Rear window free; front door about 1.2 m away | +140 | Well protected | 3 |
| **F. Box on wheels that rolls out when parked** | Nobody while it is out | Free on all sides | All free | 0 on the road | As today | 4. 340 kg by hand on grass; useless if not done |
| **B. Behind the wheels under the floor, as now** | **Table, seat and aisle above** | Only through a hole in the rail, and a duct | Front door. Rear window lost | 0 | 331 to 346 mm | Out until blast is solved |
| **D. Outside on the rear wall** | Nobody above | Free to the rear | Beside the rear window | -57 | **First thing hit** | Out |
| **E. Under the neck** | **Bed floor above** | Toward truck and bed | | +270 | | Out: only 330 mm deep |

- **Two smaller places with today's packs** do not work outside the rails: 358 mm are free, a pack is 442 mm wide. Inside, a second locker would take a second wall.
- **G** needs packs like [this one](https://www.vatrerpower.com/products/vatrer-48v-105ah-lithium-golf-cart-battery-for-club-car-200a-bms-4000-cycles-max-10-24kw-power): 559 x 248 x 254 mm, 44 kg, IP67 (SOURCED). The low power box would have to move.
- **Hitch level:** the trailer thread plans 1,125 kg. Our sum starts from an older 17.3%, so use only the differences.
- A moves the balance 44 mm to the sun side and 50 mm up (CALCULATED). The dosing machine on the door side takes nearly all of the first back.

## The locker

**Size:** two stacks of three, about 1,060 x 660 x 640 mm outside, with 46 mm of barrier on the inner sides, 45 mm of foam in the outer wall and a wall between the stacks.

**Weight without packs, CALCULATED from ASSUMED parts:**

| | kg |
| --- | --- |
| Barrier G (steel, blanket, microporous board, steel) on top, back and both ends, 2.2 m² | 45 |
| Barrier under the packs, 0.7 m² | 12 |
| Wall between the two halves | 9 |
| Steel frame, posts, mounts | 22 |
| Outer wall that blows out, trays, vent, detector, fuses, bolts | 18 |
| House wall it replaces | -5 |
| **Sum** | **about 99** |
| Small loop | 7 |

The box under the floor comes to 70 kg by the same kind of sum (`sim/battery-box/box.py`), plus 38 to 65 for the floor's barrier: 108 to 135. The weight lists carry about 58.

## The lightest honest version

All with packs, all by the same kind of sum (`versions()` in `sim/battery-box/places.py`), ASSUMED, expect 10% either way at least.

| | kg with packs | Against the 329 in the weight lists |
| --- | --- | --- |
| Box under the floor with its floor barrier | 379 to 406 | +50 to +77 |
| Locker, first sum, with small loop | 378 | +49 |
| **Locker, light** | **338** | **+9** |
| Locker, light, narrow vehicle packs | 324 | -5 |
| Side boxes, narrow vehicle packs | 357 | +28 |

What makes it light, and what each step needs:

| Step | kg | Condition |
| --- | --- | --- |
| Leave out the wall between the halves | -9 | Nobody can prove today that it holds. Keep 30 mm of room for it |
| Both ends with blanket only | -5 | Nothing that burns within reach behind them: garden tank at the front, empty corner at the rear. By the barrier study such a build holds about 8 minutes, not 15, **so the fire thread must agree** |
| Room-side sheet 0.4 instead of 0.73 mm | -6 | The fire-side sheet alone is gas-tight and strong. Must survive shaking |
| No house floor below; steel and foam instead | -13 | Shell must agree to the opening |
| Frame reduced to posts and a foot ring | -8 | The sun-side rail runs right under the locker, so its floor carries on the rail. The trailer thread must check 3 g and 8 g |

**Top and back keep the full barrier:** the power bay may hang above, people sit behind. No weight is saved there.

- **Do not change packs for 14 kg.** The narrow ones are sealed and made for vehicles, but no fire test certificate was seen, and whether they talk to our inverters was not looked at.
- **Side boxes are heavier than the light locker,** because three boxes need three of everything, and they put 110 kg more on the hitch under the bath window.

## Wall, glass and heat of the locker

**Inner wall.** Welded steel, no hole toward the rooms: cables, tubes and vent leave outdoors first. 1 mm sheet on 40 x 20 mm steel posts every 200 mm carries 10 kPa with 200 N/mm² in the sheet and 46 in the posts (CALCULATED). The push is then 6.8 kN, which the frame must take to the floor. **Which pressure a blast really gives is not known;** 10 kPa is a guess for a large light panel. A specialist must set it. Posts that go through the barrier carry heat and must be broken by board.

**Garden glass.** Gas at about 970 °C was measured over a burning cell. **Proposal:** hinge the outer wall at its front edge, with stays that stop it at about 100°. Once open it stands as a shield between flame and glass. It must not hit the glass, and its weight slows it. Also needed, whichever way it opens: no glass that can be opened within 1 m, and fire glass or a closed panel for the nearest strip. **Not downward:** flame under the house and on dry grass comes back up.

**Two halves.** A wall between three and three packs fits the two electrical halves. It is meant to keep a fire to one half and leave the other for lights and alarms. **Unproven,** and both share one outer wall and one vent until that is drawn.

**Heat.** Six packs, rooms at 28 °C, highest in the Phoenix week with 3 K warmer air / hard case, SIMULATED:

| | Rooms 28 °C | Rooms 30 °C | Room unit dead, rooms 35 °C |
| --- | --- | --- | --- |
| No loop | 41.9 / 44.5 | 43.1 / 45.7 | 46.2 / 48.7 |
| **Small loop, 1.5 W/K** | **36.1 / 37.5** | **37.6 / 39.1** | 41.5 / 43.0 |
| Loop as before, 3.6 W/K | 33.1 / 34.1 | 34.9 / 35.8 | 39.2 / 40.1 |

So **the locker needs a loop in Phoenix, but half the earlier size does.** Its tubes also go outdoors first, never straight through the inner wall. In Minneapolis' coldest three days it settles near 10 °C by itself with rooms at 20 °C (CALCULATED), so its warmer hardly runs.

**Service.** From outdoors through the outer wall: packs come out one at a time, 45 kg each, two people. The box under the floor had to be lowered as a whole.

**Below it** are the tyres of the rear axle in part. The barrier under the packs and a tray must keep burning drops off them.

## Checks

- Lever by hand: 341 kg moved 2.33 m forward over 5.67 m is 140 kg, as in the script.
- `tests/test_battery_places.py`: 3 tests.
- Heat flow through the barrier uses its layers when cool, from memory. A first sum with a hot figure gave 38 and 41 °C without a loop: **too good, withdrawn.**

## Next

| What | Who |
| --- | --- |
| Swap of dosing machine and power bay; 60 mm of glass; 40 mm of table | Layout |
| Beside table and seat: yes or no; panel size, pressure, glass | Fire thread, later a specialist |
| Frame through 180 mm of floor height to the rails | Trailer |
| Heat wave and cold with the locker | Digital twin |
| Only then: the locker in detail | This thread |
