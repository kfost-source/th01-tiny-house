# Outdoor climate units inside the road width

> 2026-12-29, climate, on house draft 13 (898a26cf). Status: design stage, on paper and in the drawing's model. mm, plan axes: x from the front, y from the sun side wall, z from the house floor. **This page wins over [tray-fit.md](tray-fit.md), [meltwater.md](meltwater.md) and [climate-draft12.md](climate-draft12.md) on every y value of the outdoor units.**

**Result: both outdoor units, their trays and valves move 60 toward the sun side. Their widest part then ends at y 2,285, 7 inside the line at 2,292.** That line is the 2,438 of DEC-004, half to each side of the house's middle. In draft 13 the valve covers stood at y 2,345: 53 over, house 2,491 wide. **This blocks the rear steps for now: the landing's handrail and the stand that takes the steps off clash with the units, and both have to be designed anew** (section 3). A separate reader checked mount, trays and pipes: they pass.

## 1. Ways compared

| | Width past the line | For | Against |
| --- | --- | --- | --- |
| **A. Move both by 60 (chosen)** | **7 inside** | any unit up to 785 wide with its valve cover | landing rail and stand clash, section 3 |
| B. Turn the valve side inward | about 7 inside | | valves sit on the right seen from the fan (SOURCED for the Gree example); turned round, the unit would blow at the wall 104 away |
| C. Move by 3 only, buy a unit of at most 732 with its valve cover | 3 inside | wall, landing rail and stand stay | the one drawing found that shows the cover, Gree LIV09HP115V1R32AO, says exactly 732 in all (SOURCED), but uses R-32; the example for R-454B is 720 without a word on the cover, another R-454B unit is listed at about 787 |

C is the way back if a unit with R-454B of that width is found before the wall plates are built in.

**Buying condition: at most 720 for the cabinet and 785 with valve cover, handle and foamed pipes, feet and all.** The 65 for the cover are ASSUMED (57 on the Gree drawing). Measure the real unit before the plates go into the wall: its feet decide the posts.

## 2. Coordinates for the drawing

Data: `cad/route/outdoor_units.yaml`, `climate_draft12.yaml`, `shell_points.yaml`, `house_changes.yaml`; one switch of sides in `models/outdoor_units.py`. All x and z stay.

| Part | Before, y | Now, y |
| --- | --- | --- |
| Units, trays | 1,560 to 2,280 | **1,500 to 2,220** |
| Valve covers | 2,280 to 2,345 | **2,220 to 2,285** |
| Posts under the feet | 1,671 and 2,169 | **1,611 and 2,109** |
| Uprights and their wall bolts (z 60, 480, 760) | 1,671 and 2,125 | **1,655 and 2,109** |
| Stubs beside the arms | corner side, 2,145 to 2,190 | **door side, 1,590 to 1,635;** at the corner the posts go straight through the arms |
| Wall plates, door side | 1,631 to 1,711 twice, 1,611 to 1,731 | **1,615 to 1,695 twice, 1,595 to 1,715** |
| Wall plates, corner (z 0 to 120, 420 to 540, 660 to 860) | 2,024 / 2,064 / 2,024 to 2,144 | **2,008 / 2,048 / 2,008 to 2,144** |
| Tongue, lower and upper tray | 1,815 to 2,100; 2,030 to 2,100 | **1,815 to 2,084; 2,014 to 2,084** |
| Spout and boot of the upper tray | 2,070 | **2,054** |
| Notches, cords' far ends | 2,280; 1,580 and 2,262 | **2,220; 1,520 and 2,202** |
| Rooms pair, down and round the corner | 2,179, then 2,312 | **2,171, then 2,252** |
| Garden pair, the same | 2,249, then 2,312 | **2,236, then 2,252** |
| Drip cap | from 1,560 | **from 1,500** |

**These stay:** lower spout and melt water hole y 1,851, refrigerant holes y 2,020 and 600, pipe coil, gutter, firm foam behind the corner bolts (y 1,960 to 2,146).

**Shell has confirmed** wall, bolts and plates (29 December): bolts 0.91 kN on the road, 1.16 in the storm of 45 m/s; wall at most 0.45 of its limit (SIMULATED by the shell thread; its separate reader is still to come).

## 3. What stands around them

| Check | Result |
| --- | --- |
| Width, all 2,753 parts of the model on the road | widest climate part 2,285, foamed pipes inside it; sun side unchanged |
| Overlaps, everything at the rear wall against units, trays, pipes, mount and plates | none over 20 mm³ (SIMULATED, road state; steps and rail are absent there and judged below). Foamed pipes keep 5.8 to the cabinet, 15 to tray and uprights |
| Corner upright | y 2,089 to 2,129 still lies whole on the corner's angle, which begins at y 2,086: 3 to spare |
| Leak trays | water levels, notch and collars as before within 0.1; at a lean of 3% the rim still stands 7.8 over the water. Lower cord 90 W, upper 84 W, 1 W more each. Time to the notch in the wettest hour 2.9 to 3.0 h, upper 5.7 to 5.6 h (CALCULATED) |
| Airflow | 104 behind the units, 150 between them and the free space in front stay as they were; the near end faces the open air over the landing |
| Pipe bends | same number and radius; the step round the corner gets shorter |
| Service | valves open to the far side as before; trays still slide out to the rear past uprights, boot and pipe |
| Glass door's leaf | swings to y 1,460: **40 free to the units** |
| **Landing's handrail** (y 1,481 to 1,519) | **CLASH, 19 into the units.** Beside the leaf's swing the gap is 40; a rail with room for a hand needs about 91 |
| **Stand that takes the steps off** (DEC-092) | **CLASH, 35 on paper** when it rolls close to the sill: its upright's outer side reaches y 1,535 |
| Water | by the drawing none falls on the landing: notch at the far end, 760 from the door's opening (820 before). The gutter's open end drips 20 beside the trays (80 before); wind is left out |
| Gas leak outdoors | the landing's holders now end 5 beside the units (65 before); the rule of 3 m without flame covers it as before |

**The rear steps stay out of use until both clashes are solved and tried; the handbook and a sign at the door have to say so.** The rear door is outside the count of ways out ([rear-wall-leak.md](rear-wall-leak.md)), yet it is what is left if the front is blocked.

**First ideas, checked by the separate reader, both fail:**

- *Stair rail begun farther in (u 216 in place of 320), the units as the guard beside the landing.* The front cheek of the rail's cage falls to 1.36 (1.5 asked), the post's wall to 2.35 and the crossbar to 2.26 (2.5 asked, CALCULATED with `steps.py`). The rail swings with the links: with the steps at their stop it moves 112 inward, into the units. And the units have no proof as a guard for a falling person.
- *Stand with 740 clear in place of 830.* On ground that slopes 5% its upright leans about 54 at the tray's height; 10 would be free. Today's 25 was too little for that already.

**What the steps' owner has to find:** a hold for the hand between the leaf's swing (y 1,460) and the units (y 1,500), or beyond the units' end at x 5,193, that carries 890 N by itself; a stand that stays lower than the lower unit's arms (z 200) while it is beside them, or lifts from farther out. If both stay unsolved, way C of section 1 brings the old rail and stand back.

**Those files still hold the old place, so their tests pass over a known clash:** `sim/door-steps/steps.yaml` (`unit_v` 480, now 420), `handling.py` (1560, now 1500), `handling.txt`, `reports/gate-2/steps-on-and-off.md` ("25").

## 4. Other parts over the line, for their owners

- Front door's outside handle: y 2,296, **4 over.**
- Weather grilles of hood flap and hood outlet: y 2,295.2, **3 over.** Shell allows them up to 10 deeper in their holes.

With the climate units moved the house still measures 2,442 (y -146 to 2,296) until these three are in.

## 5. Open

- Rear landing's handrail and the stand, section 3: blocks the use of the rear steps.
- Shell's sums (`sim/rear-units/unit_arms.py`, `wall.py`, `shell-rear-units.md` section 6) and the older `meltwater_fit.py` still hold the old y values; shell brings its own up to date.
- Real unit: width with cover, feet, side of the valves, clearances by its manual, maker's yes to two units one above the other.
- The width counts the drawn parts; the built house needs its own measurement, tolerances included. 7 is what is left for them.
- Numbers of the shaker test PT-55 stand for the old mount; it is now its mirror image.

Rerun: `sim/moisture/tray_fit.py`; `tests/test_outdoor_units_cad.py` (needs build123d).
