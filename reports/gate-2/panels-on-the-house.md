# Ground panels carried on the parked house

2026-12-25. For HZ-71 and DEC-037. Nothing was built, tested, bought or asked. Numbers are CALCULATED in `electronics/ground-panels/on_house.py` from `on_house.yaml`; many inputs are ASSUMED and marked there. Full tables: `electronics/ground-panels/on_house.md`.

## Answer

**The panels do not need to touch the ground.** The best place found is a wing of six panels hinged at the roof edge on the **door side**, away from the sun, tilted up toward the sun, with the last two panels fixed on the roof. No lead or plug lies on the grass, and neither the garden window nor the skylight is shaded while it is open. It weighs about the same as today's ground set.

**It is a direction, not a solution yet.** Three things stand in the way:

1. **Wind on the whole house.** Tilted up at 40°, it brings the gust that starts to tip the empty, unstrapped house down from about 24 to about 15 m/s. So it may stand tilted only in light wind, lie flat in moderate wind, and must be folded well before 22 m/s.
2. **When folded it covers the four roof panels, the skylight and the roof fan.** On a windy day most of the solar power is gone, not only the wing's.
3. **An open electrical fault (HZ-59).** After one earth fault the house frame could stand at 116 to 122 V. Someone on wet grass touching the ladder or door would then be in the path. This is already true of the four roof panels. The wing adds to it and does not cure it.

**Until these are settled, the ban on wet and dewy ground stays.**

## The versions

Sun side means the garden side, parked facing south. "Eight today" is eight ground panels tilted at 50°.

| | A6. Awning, sun side, six + two on the roof | A3. Awning, sun side, three + two on the roof | **B6. Wing, door side, six + two on the roof** | B3. Wing, door side, three + two on the roof | C3. Skirt on the sun wall below the sill, three + two on the roof |
|---|---|---|---|---|---|
| Panels placed | 8 | 5 | **8** | 5 | 5 |
| Lowest live part above the ground | 2.7 m | 2.7 m | **3.4 m** | 3.4 m | **0.4 m, in reach** |
| Garden window in shadow, noon 21 Dec, Denver | **94%** | 0% | **0%** | 0% | 0% |
| Garden window in shadow, noon, equinox and June | 100% | 0% | **0%** | 0% | 0% |
| Folded, it covers the skylight | yes | no | **yes** | no | no |
| Sun against eight today, Denver, year / December | 98 / 73% | 60 / 43% | **99 / 85%** | 61 / 49% | 61 / 48% |
| Gust that starts to tip the empty house, tilted (house alone 23.9 m/s) | 19.9 | 21.7 | **15.4** | 18.3 | 21.3 |
| The same, lying flat | 19.5 | 21.3 | **19.5** | 21.3 | 21.3 |
| Worst strut at 15 / 22 m/s, tilted | 1.6 / 3.4 kN | 1.6 / 3.4 kN | **3.5 / 7.5 kN** | 3.5 / 7.5 kN | 1.8 / 3.8 kN |
| House weight, change (range) | -1 kg (-11 to +19) | -2 (-8 to +9), three panels still loose | **+2 (-11 to +24)** | -1 (-8 to +11), three still loose | -2 (-8 to +9), three still loose |
| Load on the truck hitch, change | +17 kg | +32 | **+35 (+29 to +44)** | +32 | +5 |
| Centre of gravity | +50 mm | +31 | **+51 mm** | +31 | +31 |
| One person, open (ASSUMED; today 24 min) | 6 min | 4 | **6 (3 to 12)** | 4 | 8 |
| Verdict | Out: puts the garden in the dark | Only half the panels | **Best, with conditions** | Safer in wind, half the panels | Out: live parts within reach over wet grass |

Tilt: A 20°, B 40°, C 35°. Six is the most that fit side by side along the 7.4 m roof edge (6.6 m).

**Also looked at, not calculated:** struts or stands from the frame are the skirt again, low and in reach, and in the way of the wheels, the low power box, the bath escape ladder and the heater exhaust. Panels upright on the wall find only about 1.8 m of wall without a window on the sun side, part of it by that exhaust. An awning over the rear or front end meets the rear escape window or the truck. All eight fixed on the roof: only two more places are free.

**A shop product exists, for scale only.** A folding solar awning for campers, up to 1.2 kW and about 16 ft long, was announced in 2021 at $10,000. It folds itself in about 30 s and closes itself in wind. The article gives no weight or wind limit. It would sit where version A sits. ([RVtravel](https://www.rvtravel.com/rv-gadget-10k-solar-awning-promises-1-2-kw-power-1024/), SOURCED, 2021; present sale not checked.)

## Sun against panels lying flat on the ground

In Denver eight flat panels would catch 90% of the tilted set over the year and 55% in December. So B6 tilted beats flat ground panels by about 10% over the year and by about half in December. **Lying flat, B6 equals flat ground panels.** The loss is in winter, when power is shortest and wind may keep it flat. No wind records were available here, so the number of flat or folded days is NOT known.

The wing points where the house points. Ground panels can be turned to the sun; the wing cannot. Parked with the door side to the south, it should lie flat.

## Wind

Method: the shell study's own two sets of wind factors, on the present 7.4 m body, with the wing's push added in its worst direction. House alone: 23.9 m/s here against 22 in the shell study, whose body was 8.3 m long.

| B6, gust that starts to tip the unstrapped house, m/s | Flat | 20° | 40° |
|---|---|---|---|
| Empty (4,500 kg, ASSUMED), severe factors | 19.5 | 16.8 | 15.4 |
| Lived in (5,715 kg), severe factors | 21.9 | 18.9 | 17.3 |
| Empty, milder factors | 24.3 | 20.8 | 19.1 |

**Working rule for the design (provisional), house not strapped:**

| Gust forecast or measured | Wing |
|---|---|
| Up to 10 m/s | May be tilted (load 2.4 times under the tipping point, empty, severe) |
| 10 to 15 m/s | Flat (1.7 times under) |
| Over 15 m/s, at night, or nobody at home | Folded and latched on the roof |
| 22 m/s | Folded. **It does not hold tilted at 22 m/s:** the empty house would be over its tipping point |

- **It has to fold by itself.** A gust front does not wait for a person. A wind sensor, a drive that also works with the main power off, and a last-resort latch that lets the wing drop flat are all missing.
- **The shell.** One strut foot could see 3.5 kN at 15 m/s tilted. One M8 insert carries 3.0 kN, itself ASSUMED and untested. So each foot needs a plate with several inserts, or a post down to the frame. The folded wing's latches and their uplift in a storm are not calculated.
- This trades one danger for another: a shock hazard for a tipping hazard. Folding must be as dependable as the electrical fix it replaces.

## Electrical danger when wet

- **Better:** nothing on the grass to cut, mow over, unplug or step on. Everything is hard-wired, 3.4 m up. US rules for solar above 30 V where people can easily reach ask for guarding, conduit, jacketed or metal-clad cable, and for moving arrays an extra-hard-usage cord ([ECM](https://ecmweb.com/national-electrical-code/code-basics/article/55129999/nec-requirements-for-solar-part-3), SOURCED, a trade summary, not the code).
- **Not better:** the voltage. Pairs of panels still make up to 122 V in the cold. A cable worn through at the hinge can put it on the frame, which is HZ-59.
- **Needs, like the roof panels:** the cut-off that opens plus and minus and stays off, a shutdown unit on each panel, an insulation check before each start, a cable loop at the hinge that cannot be pinched, and one bond wire to every metal part of the wing.
- **Height of reach** is usually given as 2.5 m (ASSUMED, not confirmed in a standard). The awnings clear it by 0.2 m only.
- Compared with DEC-037's 6b: no 26 kg, no 29% loss of power, no converter that nobody sells. But 6b leaves 29 V after a fault and this leaves 122 V, out of reach.

## Weight and the truck

Today's set is carried at 140 kg: panels and backs, stands, road anchors, storage, leads. B6 with the two roof panels comes to about the same. The aisle becomes free on the road. **But the weight moves up and forward:** about +51 mm in the centre of gravity and +35 kg (77 lb) on the hitch, where the truck is already over its 3,600 lb sticker. Putting the lift gear at the rear and the wing 0.8 m further back would take off some of it. That needs the sway and weight work, not this sum. Those figures rest on 28 kg (15 to 50, ASSUMED) for hinges, struts, latches, lift and cable.

The folded wing must stay under 4.11 m on the road; 0.7 m is free. The roof fan must move or keep an opening, and the hood outlet and dish must give way to the two fixed panels.

## New problems it brings

- It hangs over the **front door**, the main way out. A wing that falls or burns blocks it.
- It hangs over people. Two independent latches and struts are needed, and nobody may stand under it while it moves.
- Snow: the tilted wing sheds toward the roof; a flat one holds it. No snow load is calculated.
- Folded, it faces down: the skylight is dark and the roof panels are off. A tray that **slides** out would keep its cells up and give power when stowed, but still covers the skylight. Not calculated; probably heavier.

## What comes next

1. Electrical settles HZ-59 first. Without it, neither the roof panels nor the wing can be used by someone standing on wet grass.
2. Hourly wind records for the five cities: how many hours tilted, flat, folded. If the wing is folded for much of the winter, B3 or nothing is better.
3. Shell and frame: hinge line, strut feet, latches at 45 m/s folded.
4. Sway and weight: +51 mm and +35 kg on the hitch.
5. Fire: the wing over the front door.

## What was checked

REVIEW_PLACEHOLDER
