# Ground panels carried on the parked house, and when grass counts as dry

2026-12-25. For HZ-71 and DEC-037. Nothing was built, tested, bought or asked. Numbers are CALCULATED by `on_house.py` and `dry_grass.py` in `electronics/ground-panels/`; many inputs are ASSUMED and marked in `on_house.yaml`. Full tables: `on_house.md` and `dry_grass.md` there.

## Answer

**1. The panels do not need to touch the ground.** Best version found: **a flat tray of six panels on slides above the roof, pushed out over the door side** (away from the sun), and the last two panels fixed on the roof. Nothing lies on the grass. The garden window is never shaded. Pushed in, the tray still faces the sky, so the house keeps six working panels in a storm, at night or on the road, against four today.

**2. It is a direction, not a finished design.** It adds about 24 kg (4 to 64) to a house already over its weight, puts about 44 kg more on the truck hitch, and covers the skylight while it is in. The slides, their locks and their hold on the roof are not designed. And the open electrical fault HZ-59 must be solved first.

**3. No version removes the shock danger by itself.** It takes the leads out of reach. One earth fault can still put the house frame at up to 122 V (see "What a person can touch").

**4. A dry-grass rule judged by the hour helps in summer, not in winter.** It brings damp cities from almost nothing to a sixth or a half of the year's sun, and close to nothing in Seattle and Minneapolis from November to February. It is a stopgap, needs about 40 minutes of work a day, and does not make a damaged lead harmless.

| Sun a year, % of eight ground panels at 50° never kept in | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| Whole-day ban (electrical's reading, recalculated here) | 86 | 17 | 3 | 94 | 13 |
| Hour rule: with a hard guess at rain, to none | 65 to 66 | 34 to 51 | 16 to 46 | 74 to 75 | 33 to 61 |
| The same in November to February, with the guess | 40 | 5 | 2 | 61 | 22 |
| **Tray S6, out all day: upper limit** | 90 | 89 | 92 | 95 | 95 |
| Tray S6, kept in for a quarter of the sun | 73 | 73 | 75 | 77 | 77 |

- The last row is a trial value: **the weather files hold no wind**, so the hours the tray must stay in are NOT known. Shade from its own rails on the roof panels and skylight is not counted either.
- The electrical study's whole-day figures (86, 21, 5, 94, 14) agree within 4 points.
- In Denver and Phoenix the hour rule as written is stricter than the whole-day reading, because it also waits for the sun, frost and packing. There a dry morning needs only the check.
- **In December the tray gives only 55 to 61% of tilted panels,** because it lies flat.

Sun for the electrical thread, kWh/m² a year, facing south, no losses:

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
|---|---|---|---|---|---|
| Flat (tray, roof) | 1,785 | 1,396 | 1,314 | 2,132 | 1,645 |
| Tilted 50° (ground, never kept in) | 1,999 | 1,576 | 1,429 | 2,259 | 1,744 |

By month: `electronics/ground-panels/dry_grass.md`, two tables. December, flat, kWh/m² a day: Denver 2.3, Minneapolis 1.1, Seattle 0.8, Phoenix 3.2, Atlanta 2.5.

## What a person can touch

Standing on wet grass, wet hands, one fault, cold bright morning.

| | Within reach from the ground | After one fault | Removes the danger? |
|---|---|---|---|
| Ground panels today, or on low stands or mats | Leads, plugs, panels | Up to 122 V on a cut lead, straight to the person | No |
| Skirt or panels on the sun wall | Panels and wires | The same, on the wall | No |
| Awnings, wings, trays | No solar part (2.7 to 3.5 m up) | Up to 122 V on the house frame, so on ladder, door and steps, until HZ-59 is solved | **Only together with the cure for HZ-59.** That cure is needed for the four roof panels anyway |
| Tray, from the door-side bed window | The underside is about 0.5 m above the window's top | A damaged cable or panel | Only with a guard under the panels and cables there |

## The versions

Every version has two of the eight panels fixed on the roof. "Tips" is the gust that starts to tip the empty house (4,500 kg, ASSUMED), not strapped, severe wind factors; the house alone tips at 23.9 m/s. Weight is against the 140 kg carried for the ground set today.

| | Placed | Lowest live part | Garden window in shadow, noon 21 Dec, Denver | Covers skylight when in | Panels working when in (four today) | Sun, Denver, year / Dec, at best | Tips, m/s | House / hitch, kg | Open or close, one person, ASSUMED (today 24 min) |
|---|---|---|---|---|---|---|---|---|---|
| A6. Awning, sun side, six | 8 | 2.7 m | **94%** | partly | 0 | 98 / 73% | 19.9 | -1 / +17 | 6 min |
| A3. Awning, sun side, three at the truck end | 5 | 2.7 m | 0% | no | 2 | 60 / 43% | 21.7 | -2 / +32 | 4 |
| B6. Tilting wing, door side, six | 8 | 3.4 m | 0% | yes | **0** | 99 / 85% | **15.4** | +2 / +35 | 6 |
| B3. Tilting wing, door side, three at the truck end | 5 | 3.4 m | 0% | no | 2 | 61 / 49% | 18.3 | -1 / +32 | 4 |
| AB. A3 and B3 together | 8 | 2.7 m | 0% | no | 2 | 99 / 79% | 17.2 | +3 / **+69** | 8 |
| C3. Skirt on the sun wall under the sill, three | 5 | **0.4 m, in reach** | 0% | no | 6 | 61 / 48% | 21.3 | -2 / +5 | 8 |
| **S6. Sliding tray, door side, six** | 8 | 3.5 m | 0% | yes | **6** | 90 / 55% | 19.5 | +24 / +44 | 4 (2 to 10) |
| S4. Sliding tray, door side, four | 6 | 3.5 m | 0% | almost no | 5 | 67 / 41% | 20.7 | +15 / +46 | 4 |

- **A6 is out:** the garden is in the dark. **C3 is out:** live parts in reach over wet grass. Struts or stands from the frame are the same thing.
- **B6 was the first choice and failed review.** Its struts must be unpinned at 2.5 to 3.4 m height before it folds. Folding swings it upright, where the empty house tips at about 15 m/s. Folded, it covers every roof panel. The hinge line would carry about 9.4 kN at 15 m/s (reviewer's sum), and the struts land on the door, the bed escape window, the power bay hatch and the kitchen window.
- **AB** places all eight and leaves the skylight clear, but 69 kg more on the hitch is too much, and its folding has B6's problems.
- **S4** is the fallback if the skylight must stay clear: two panels then find no place.
- Three panels lengthwise, 1.09 m deep, would be an easier wing, but still covers most of the skylight, which lies right behind the door-side edge.
- Shade away from noon (reviewer's check, Denver): A3 stays at 0% until about 2 pm and reaches 5 to 18% at 3 to 4 pm in December. Everything on the door side stays at 0% while the sun is on the garden side.

**A shop product, for scale only.** A folding solar awning for campers, up to 1.2 kW, about 16 ft long, was announced in 2021 at $10,000; it closes itself in wind. No weight given. It would sit where A6 sits. ([RVtravel](https://www.rvtravel.com/rv-gadget-10k-solar-awning-promises-1-2-kw-power-1024/), SOURCED; present sale not checked.)

**Times are for one person.** With two, one watches the wing or tray while the other drives it; no time is saved. **Ways out:** A6 hangs over the bath and garden side, all door-side versions over the front door, one bed escape window and the power bay. C3 blocks the bath escape ladder.

## Wind on the tray

- Flat and level, it gives the wind the least to push. There is no upright moment on the way in.
- **Out at 15 m/s:** the empty house stands at 1.3 times that gust before it starts to tip, or 1.7 times the wind force (severe factors). **At 22 m/s it must be in:** the empty house would tip at 19.5, the lived-in one at 21.9.
- The factor 1.2 for a flat tray is ASSUMED for open air. At the top of a wall the push may be harder. With 2.0 the empty house tips at 17.6 m/s, only 1.2 times 15.
- **Rule for the design (provisional):** out only by day, with someone home, forecast gusts under 15 m/s; it starts to come in at a measured 10 m/s. That someone and that 15 m/s are the same as the existing rule for standing without anchors.
- **Slides:** the worst of four rails presses on the roof edge with about 3.3 kN at 15 m/s and 5.9 kN if caught out at 22, and pulls up with 1.3 and 3.9 kN. One M8 insert carries 3.0 kN, itself ASSUMED and untested, so each place needs several. The rails must be two-stage: one plain rail long enough does not fit a 2.42 m roof.
- **Room for the rails is not shown.** Along the 7.4 m roof the panels leave only about 145 mm free in total. Rails must cross above roof panels or the skylight and will shade them somewhat.
- **Stuck out in rising wind** is the new danger. It needs a hand crank that works without power, reached from the ground, and a drill: if it will not come in, leave the house.
- **In, in the 45 m/s storm:** by hand about 22 kN of lift on the whole tray (13.5 m², factor 1.3). The locks and roof fixings must hold that. Not shown.
- With the storm straps on, the house holds more. That case is NOT calculated.

## Electrical danger when wet

- **Better:** nothing to cut, mow over, unplug or step on. All wires fixed, 3.5 m up. US rules ask for guarding, conduit, or jacketed or metal-clad cable above 30 V where people can easily reach, and extra-hard-usage cord on moving arrays ([ECM](https://ecmweb.com/national-electrical-code/code-basics/article/55129999/nec-requirements-for-solar-part-3), SOURCED, trade summary, not the code).
- **Not better:** the voltage, up to 122 V in the cold. A cable worn through at the slides can put it on the house frame. Someone on wet grass touching the ladder or door is then in the path (**HZ-59**). The four roof panels already bring this danger; the tray adds a moving cable to it.
- **Needs, like the roof panels:** a cut-off that opens plus and minus and stays off, a shutdown unit on each panel (weight counted), an insulation check before each start, a guarded cable chain, a bond wire to every metal part.
- Reach is usually given as 2.5 m (ASSUMED; not confirmed in a standard).

## Garden, weight and layout

- **Skylight:** clear while the tray is out. In, it is dark. The brief forbids shading it in the heating season, so on windy or absent winter days the garden loses its sky light and the lamps must make it up. **S6 breaks that line of the brief on those days.** The vines keep the garden window at all times.
- **Weight:** 50 kg (30 to 90) for slides, locks, drive and cable is ASSUMED and decides the result. The aisle is free on the road.
- **Up and forward:** about +59 mm in the centre of gravity and +44 kg (97 lb) on a hitch whose truck is already over its 3,600 lb sticker. Moving the tray 0.8 m to the rear eases that a little.
- With two more fixed panels the roof fan must go into a wall (layout study); hood outlet and dish give way too.
- The tray hangs over the front door, a bed escape window and the power bay. Something falling there blocks a way out, so every slide needs a second stop. Nobody stands under it while it moves.
- Snow must be cleared or melted before it moves. Snow load out is not calculated.

## When grass counts as dry again

**Proposed rule, for the electrical role to adopt or refuse.** Use on the ground only while **all** of these hold. If one is in doubt, it is wet.

1. No rain, snow, sprinkler or hose in the last 24 hours, no frost, no snow lying or melting nearby.
2. The sun has been on that patch for at least two hours, and the air is under 80% humidity.
3. **Press a dry white tissue on the grass and on the soil for 10 seconds** at both ends and in the middle of each lead, and where each board will lie. One damp spot is a no.
4. Check first, then set out. Dry closed shoes, dry hands. Look along every lead and plug before touching any.
5. Pack up when the air passes 80%, at the first cloud of rain, and always an hour before sunset. **Nothing stays out overnight:** leads are live from the first light, on dew.
6. An adult is home and awake. Children, guests and animals stay away.

**What it costs:** about 24 minutes to set out and 18 to pack, on each such day. The sums give 59 days a year in Seattle (hard guess at rain), about 155 in Minneapolis and Atlanta, 319 in Denver and 358 in Phoenix. The last two are too high, because real rain is missing. Few people will do that daily, so the real yield is lower. The soil test may fail on most days in the damp cities.

**What the numbers rest on:** each morning starts wet; 500 Wh/m² of sun with the air under 80% dries the grass (250 to 900 tried: the shares move 7 to 10 points); nothing under 2 °C; one hour lost to setting out, the last to packing. All ASSUMED. Plant researchers often start wet leaves at 90% humidity and call 70 to 90% uncertain ([NC State Climate Office](https://climate.ncsu.edu/blog/2013/10/summer-projects-leaf-wetness-and-its-effects/), SOURCED). **Rain is not in the data.** The guess: two hours at 90% by day or 97% by night count as rain and close the next 24 hours. It takes some fog and dew for rain, so it is hard on Seattle. A tissue is not a measurement of resistance, and soil under dry grass still conducts.

## What comes next

1. Electrical settles HZ-59. Without it neither roof panels nor tray may be touched by wet weather and people together.
2. Hourly wind for the five cities, to know how often the tray stays in.
3. Shell, sway and weight roles: slides, locks at 45 m/s, +59 mm, +44 kg on the hitch, +24 kg on the house.
4. Garden role: skylight dark on windy and absent winter days.

## What was checked

- **Review:** one separate reviewer checked the first version, 12 findings. The largest (the tilting wing cannot fold as drawn and leaves no power) changed the choice to the tray. They confirmed the tipping sums, signs, shade, sun and weight. A second reviewer checked only the tray and the dry-grass rule, 8 findings: rain and winter overstated, the sum looser than the written rule, slide loads too low, no room for the rails, the fan. All acted on; these last corrections were tested, not reviewed again.
- **One finding not taken over:** the first reviewer's lengthwise wing would cover most of the skylight.
- **House alone** tips at 23.9 m/s here, 22 in the shell study, whose body was 8.3 m long.
- **Hand sums:** `tests/test_panels_on_house.py`.
- **Not run:** CAD, clash check, mass roll-up, power tests. No shared number was changed.
