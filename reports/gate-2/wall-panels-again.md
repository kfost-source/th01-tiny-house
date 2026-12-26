# Solar panels on the sun wall, looked at again

2026-12-25. Electrical's year run shows that a house without a garden, with all savings, still takes 730 to 1,860 kWh a year from outside. The strongest help fixed to the house was 1.5 kW on the sun wall. So: do the reasons of DEC-039 against wall panels still hold? Everything is still to be built, tested, bought or asked.

## Answer

**1.5 kW does not fit. 400 W find room on layout's new plan, 1.18 m from the bath window and 3.49 m from the bed window.** With the wall to the south and the clear sheet they need for safety, they save about 150 to 240 kWh a year from outside: about a fifth to a third in Denver, Atlanta and Phoenix, 11 to 12% in Minneapolis and Seattle. They weigh at least 32 kg.

**Do not add them.** Room was one reason of DEC-039 and is only partly gone. Shock and fire stand, and two new ones came up: **no mounting we drew stays inside the legal width, and the box for diesel cans hangs 20 mm below the panels.** Proposal: DEC-039 stays. Keep the place free if that costs nothing, and look again only if the wall gets narrower there anyway.

## What fits

Layout's plan `gate2/interior-short` af72790, review still due. The bare wall is 12.9 m², but in strips. Panels of 100 W, the small size, 20 mm gaps:

| | Watts | Catch |
| --- | --- | --- |
| Every place a panel can go | 800 | beside and under both escape windows, and where the box for diesel cans hangs |
| Without that box's place | 700 | still at the escape windows |
| **0.91 m from bath and bed window** | **400** | one over the wheel opening, three behind the garden window. **These three are only 0.86 m from the rear glass door, round the corner,** and stand one above the other up to 3.2 m, right over the can box |

- 0.91 m is borrowed from a mounting rule for batteries. No rule was found that gives a distance for panels; a [European guide](https://cfpa-e.eu/app/uploads/2022/05/CFPA_E_Guideline_No_37_2025-F_1.pdf) only says they must meet what the rest of the wall must meet.
- The 800 and 700 W are the reviewer's own packing sum; with no gap at all at the openings 100 W more.
- **To check with layout:** where the hand-closed window screens go when open, and that nothing else is planned there. The red switch seems to have moved below the floor; if it hangs on the wall, it does not touch these four.

## What they bring

SIMULATED with electrical's own hourly program, no garden, all savings, half to each battery half. "Real" adds what electrical left out: flat sun angles and heat.

| Outside power, kWh a year | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Six roof panels | 836 | 1,855 | 1,307 | 733 | 1,042 |
| plus 400 W, real, wall south | 648 | 1,613 | 1,141 | 474 | 777 |
| **the same behind the clear sheet, 10% less light (ASSUMED)** | **665** | **1,637** | **1,158** | **500** | **802** |
| wall turned 45 degrees, mean of both ways | 682 | 1,641 | 1,164 | 489 | 790 |
| wall turned 90 degrees | 738 | 1,696 | 1,207 | 540 | 833 |
| south, trees up to 20 degrees | 690 | 1,665 | 1,186 | 515 | 817 |
| plus 1 kW, real, south | 447 | 1,333 | 925 | 247 | 461 |
| plus 1.5 kW, real, south (does not fit) | 354 | 1,165 | 788 | 156 | 274 |

- **December, 400 W:** 1.2 kWh a day in Denver, 0.6 Minneapolis, 0.5 Seattle, 1.3 Phoenix, 1.1 Atlanta. Turned 90 degrees less than half; behind trees 0.1 in Seattle.
- **No city closes,** not even with 1.5 kW.
- The first panels are worth most: 400 W save a third to under half of what 1.5 kW would.
- **Awnings:** none is planned. Screens over the panels, the box for the cans and the open rear door would each shade one. **One panel out of the row can stop it altogether:** the other three give 53 V when hot, and the controller needs about 65. Not counted.
- All four in one row can feed only one half. On A the result is the same within 7 kWh; on B Denver saves 41 less.

## Weight, width, wiring, price

| | |
| --- | --- |
| Weight, ASSUMED but the panels | panels 7.6 kg, glue 2.8, shutdown units 2.0, pipe and leads 5, controller 5: 22 kg. Clear sheet of 3 mm: 10 kg more. **At least 32 kg;** spacers, the sheet's frame and the sensor are not in it |
| Against the weight plan | about 6 points of the odds at the scale (10 kg cost about 2) |
| Width, limit 2,438 mm (DEC-004), body 2,420 | glued flat with the box on the front: **2,441, too wide.** On strips with the box behind: **2,441, with the sheet 2,444.** None fits |
| Row of four | **117 V** on the coldest morning (at most 122), 71 V at work when hot (at least 65): fits, just |
| Price | [Sunman 100 W](https://www.solar4rvs.com.au/100w-frameless-earche) without price; [Renogy 100 W](https://www.renogy.com/products/100-watt-12-volt-black-division-lightweight-monocrystalline-solar-panel) $140, 2.4 kg, also fits in size. All parts about $1,200, ASSUMED |

A gap also helps against heat: glued flat, the foam's limit of 75 °C was passed in calm air ([first study](panels-on-the-walls.md)). But a gap is a chimney in a fire.

## Do the old reasons hold?

| Reason in DEC-039 | Now |
| --- | --- |
| **Little fits, all within 1 m of an escape window** | **Partly gone:** 400 W, but not for the rear door |
| **Fire** | **Holds.** [A thin plastic-faced panel on a wall](https://www.fm.com/-/media/project/publicwebsites/fm/files/resources/research-technical-reports/2025_agarwal_bipv_fire_performance_evaluation_public_release_format_final.pdf) carried fire to the top of 16 ft in about a minute, as two walls facing each other. In [another test](http://www.diva-portal.org/smash/get/diva2:1825865/FULLTEXT01.pdf) glass panels over a gap let fire climb 3.2 m in 8 minutes. Our wall burns too. Sunman's [guide for walls](https://cdn.shopify.com/s/files/1/0608/9431/4648/files/Installation_an_Fassaden.pdf) covers only its 430 W panel. Renogy's "Class A" is the shop's word, and roof classes say little about a wall. One panel sits right over a tyre, **three stand right over 20 L of diesel** when the house is parked |
| **Shock** | **Holds, and is worse:** four in a row instead of two, see below |
| **Stones, washing** | **Holds.** The panel over the wheel gets the most. The 100 W panel passed 35 mm ice at 39.5 m/s by its [sheet](https://www.roobuck.com.au/wp-content/uploads/Documents/Product-Brochures/Solar-Lights/Sunman-eArc-100W.pdf); road gravel is still to be tested |

**Shock, with everything else whole:** a stone cracks a panel, someone with wet hands touches it and the house: **up to 117 V, 234 mA** (500 ohm, worst case). The 30 mA sensor would cut that, but no product is chosen. After it trips, the cracked panel alone still gives up to 29 V, 59 mA: over the 40 mA at which a hand may lock on. If the sensor is dead, nothing stops it. So it needs sheet **and** sensor **and** shutdown units.

**Rule read:** the [US code](https://www.electricallicenserenewal.com/Electrical-Continuing-Education-Courses/NEC-Content.php?sectionID=383) (2017, read as a summary) wants solar wires over 30 V within easy reach guarded, or in pipe or armoured cable. It does not say what holds for the panel's face. The [shutdown rule](https://electricai.app/nec/690-12) allows 80 V inside the array after 30 seconds and 30 V outside. Whether either binds a towable house is open.

## What would open the door

1. **A wall fire test** of this panel, with its gap and sheet, on our own wall piece.
2. **A 30 mA sensor chosen and tried,** also in rain, and a sheet that holds against a hammer and gravel.
3. **Width:** the wall 15 mm or more further in at that place, or another legal limit, which is the owner's choice.
4. **The can box moved** to another wall. It then also makes room for a fifth panel.

**For its weight** it brings 5 to 8 kWh a year for each kg, about as little as the panels that move (6 to 13). A plug at the campsite covers the same without weight.

## Checked

- `electronics/ground-panels/wall_fit.py` (places, distances, volts, weight), `wall_year.py` and `wall_year.csv` (year run; needs electrical's branch `gate2/roof-only-power`), `tests/test_wall_fit.py`. With 1.5 kW and electrical's own losses the run gives the same December as their table.
- **Review:** one separate reviewer, 10 findings, all worked in: the width sum, the diesel box, the light lost in the sheet, the row that stops with one shaded panel, the rear door, and a saving that was counted twice. Confirmed with own code: places, wall energy in Denver, Seattle and Phoenix, volts, currents, weight. The corrections still need a second review.
- Still to be run: CAD, clash check, mass roll-up. Web sources were read through a tool that sums pages up. No shared number was changed.
