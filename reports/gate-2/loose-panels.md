# The eight loose solar panels: a lead cut in sunshine, lighter panels, and how dry is dry

2026-12-25. For HZ-50, HZ-71, DEC-037. A desk study. Everything is still to be built, tested, bought or asked. Numbers are CALCULATED by `electronics/ground-panels/cut_lead.py`; all tables in `cut_lead.md` there. Body 500 ohm, bare feet, coldest morning (-34 °C), so currents are worst cases.

## Answer

1. **No way found makes the loose panels good enough on the ground, wet or dry.** We propose a stricter rule: **no loose panels connected anywhere outdoors with today's wiring,** not on grass, gravel or asphalt.
   - Battery minus is joined to the house frame. A hand on a damaged plus lead and the other on the house closes the circuit without any soil: 244 mA, even on dry asphalt.
   - Dry grass does not protect either: about 61 mA through a barefoot person. A hand may lock on from about 40.
2. **The wet-ground ban should not be loosened for mornings that dry by noon.** The grass dries, the soil under it does not.
3. **Most promising: panels that float** (joined to neither battery, frame nor soil) **and one low voltage on each lead.** One bared wire then drives next to nothing. **But a lead cut right through bares both wires, and then floating does not help:** 75 mA at 48 V on wet topsoil, 300 mA at 193 V. So the lead must also be guarded, or its two wires laid apart.
4. **No complete set of parts exists today.** Three candidates are below. Each has a blocker. DEC-037's 29 V route is still the only one that meets the project's 30 V.
5. **A sensitive current sensor is a second line only.** It notices a cut lead in about 0.1 to 0.25 s and never sees a hand across both wires.
6. **Lighter panels exist:** a folding 400 W panel of 11.2 kg. Eight save about 20 kg (0 to 20), and two in a row drop from 122 to 97 V. That meets the 18 kg target if shops deliver that version.

**What this means:** the eight loose panels weigh 140 kg with their gear and, for now, may not be connected. The six fixed on the roof are not touched by this rule, but need electrical's guarded leads. Whether the eight stay aboard is settled by Kurt; this is a new fact for that choice.

## What notices a lead cut in sunshine

Today battery minus is earthed, so an insulation tester cannot work while the system runs.

| Way | What it sees | How fast | What it misses | One more failure |
|---|---|---|---|---|
| **Ring sensor round plus and minus together** ([Bender RCMB301](https://www.bender.de/fileadmin/content/Products/d/e/RCMB300-series_D00372_D_XXEN.pdf), from 10 or 30 mA) and double contactors ([12 ms](https://cdn.shopify.com/s/files/1/0607/9699/3689/files/gv200.pdf)) | Current that comes back through soil | 92 ms at five times its limit, 202 at twice, 252 at once its limit (longest times) | A hand across both wires. Anything below its limit. A bared minus wire, almost always | Sensor dead or a contactor welded: 122 V stays on the person |
| **Pilot wire in the sheath** | Cable cut through, plug pulled | About 30 ms (ASSUMED) | A nick that bares one wire and leaves the pilot whole | Pilot shorted to itself: sees nothing |
| **Shutdown units at the panels** ([Tigo TS4-A-F](https://ressupply.com/documents/tigo/TS4-A-F_Data_Sheet.pdf)) | Nothing by themselves; they stop when their signal stops | "Under 30 s" | Far too slow for a person. A cut panel keeps its own voltage | Unit stuck on: its panel stays live |
| **Isolated converter, so the panels float** (F, G) | Nothing has to act for **one** bared wire | At once | **A lead cut through, with one end in wet soil.** A hand across both wires | Isolation broken **and** a wire bared: 48 V (G) or 193 V (F) against earth, unless the tester has stopped it |
| **Insulation tester while running**, possible only when floating ([Bender isoPV425](https://www.bender.de/fileadmin/content/Products/d/e/isoPV425_D00028_D_XXEN.pdf), [isoUG425](https://www.bender.de/fileadmin/content/Products/d/e/isoUG425_D00220_D_XXEN.pdf)) | The first bared wire, before a second one matters | isoPV up to 10 s; isoUG up to 1 s, made for 12 to 120 V | Equal faults on both wires (its maker says so for the isoUG) | Tester dead: the panels still float, but the first fault stays unnoticed |

**On "it must cut at the panel end too": yes.** Cutting both wires at the house is enough only for one bared wire with everything else sound. With both ends of a cut lead bare, or a second leak at the panels, today's 122 V still drives up to 189 mA. Only units at the panels end that, and those found need up to 30 s. That is why low voltage and a lead that cannot be cut matter more than fast switching.

**The 30 mA figure:** solar inverters without isolation must switch off within 300 ms for a sudden step of 30 mA, 150 ms for 60 and 40 ms for 150, as [an inverter maker quotes it](https://solis-service.solisinverters.com/en/support/solutions/articles/44002027352-application-note-for-external-rcd-selection) for its units built to IEC 62109-2. The standard itself is UNREAD. The sensor above meets the first step, the second only when set to 10 mA, and **the third not at all** (92 ms against 40).

## One failure and two failures

Person barefoot on wet topsoil or moist soil (10 and 100 ohm-metre). mA through the body.

| What fails | Today (122 V) | E. Today with sensor | F. Isolated controller (193 V) | G. Microinverters at the house (48 V) |
|---|---|---|---|---|
| **One:** plus lead bared, touched | **187 to 237, stays** | The same for about 0.1 s | Next to nothing | Next to nothing |
| **One:** the same, other hand on the house | **244, stays, on any ground** | The same for about 0.1 s | Next to nothing | Next to nothing |
| **One:** lead cut through, plus end touched, minus end in the soil | **187 to 237, stays** | 62 to 189, stays at the sun end | **99 to 300, stays** | 25 to 75, stays |
| **One:** lead cut through, both ends touched | **244, stays** | **244, stays** | **387, stays** | 97, stays |
| **One:** panel broken, wet | As a bared lead | As a bared lead | One panel across the break: up to 97 | The same |
| **One:** plug pulled in sun | Arc, live ends | Pilot opens it first | 193 V arc | Small arc |
| **Two:** bared lead, protection dead | Nothing protects today | **187 to 237, stays** | Tester dead: still floats | Tester dead: still floats |
| **Two:** first bared wire unnoticed, then the other touched | As one | As one | **up to 387** | up to 97 |
| **Two:** isolation broken and lead bared | does not apply | does not apply | 193 V and the battery's 57 V to earth | 48 V, or 120 V AC until the breaker acts |

- "Next to nothing" needs every other leak to earth above about 98 kilo-ohm for F and 24 for G (2 mA). Wet panels and long wet leads can fall below that, so each floating circuit needs its own insulation tester.
- The charge stored in wet panels gives a jolt at most (reviewer: about 0.01 J).
- Over 40 mA is the project's "cannot let go" band, over 240 "electrocution". How a very short direct-current shock acts is still to be found in a source we could read.
- At 29 V (DEC-037's route 6b) a lead cut through still gives about 45 mA on wet topsoil and 15 on moist soil. The cut lead was missed there as well.

## The candidates and what blocks them

**G. Each folding panel alone, four isolated [APsystems EZ1-LV](https://www.solar-electric.com/lib/wind-sun/APsystems_Microinverter_EZ1-LV_Datasheet.pdf) units in a box at the house.** Lowest voltage that floats: 48 V. 4.2 kg and $299 each, UL 1741. About +17 kg (14 to 42).

- **Blocker: the maker allows 3 m of lead from the panel** ([quick guide](https://www.solar-electric.com/lib/wind-sun/APsystems_EZ1-LV_Quick_Installation_Guide.pdf), read by the reviewer). The design needs 15.
- **Blocker: made for the public grid.** Its papers say nothing of battery inverters. It holds only 58.8 to 61.2 Hz, at most two units together. [Victron's method](https://www.victronenergy.com/live/ac_coupling:start) slows such units by raising the frequency, but not with factory settings.
- It needs an open-by-default contactor on each half for frost, over-voltage, shore power and the red switch. All four units on one inverter would be 3,200 W against its 2,400. They cannot restart a dead house.
- What its earth-fault circuit joins to earth is unstated, so "floats" is still to be shown.
- **97 mA across both wires misses the project's 30 V aim.**

**F. [Victron SmartSolar MPPT RS 450/100](https://www.victronenergy.com/upload/documents/Datasheet-SmartSolar-MPPT-RS-EN-.pdf), an isolated solar controller.** 7.9 kg, [$1,219](https://www.solar-electric.com/victron-smartsolar-mppt-rs-450-100-mc4-charge-controller.html), about -14 kg (-15 to +7) with folding panels. It is the cleanest electrically and the lightest.

- **Blocker: it starts only at 120 V, so four panels in a row, 193 V.** A cut lead can kill.
- It reports a fault under 100 kilo-ohm and **keeps charging**, so a separate tester and contactors must stop it. It feeds one battery half only. No US listing read.

**E. Today's wiring with sensor, contactors and pilot wire.** About -17 kg with folding panels, +3 with today's. **Blocker: a cut lead stays live, and the sensor is slower than the rule.**

**Still to be studied, found by the reviewer:** ordinary controllers into a small floating 24 V battery, then isolated 24 to 48 V units. All direct current, one 24 V-type lead for each panel, no grid unit. Perhaps 30 kg. It could be the missing piece for DEC-037's 29 V route.

**The lead decides in every case.** Plus and minus in two separate jackets, laid apart, so that one cut bares one wire only; or a steel-wire jacket with an earthed screen. Off the grass along the wall, never where a mower goes. Plugs at the house 1 m up in a box that opens only with the switch off; panel plugs raised in a closed cover; no plug that fits another panel's plug. No ready set was found.

## Lighter panels

| | Weight each | Eight against today's 110 kg | One / two in a row, cold | Price | How it stands | Weak point |
|---|---|---|---|---|---|---|
| Today: Sunman 430 W on honeycomb backs | 13.75 kg | 0 | 61 / 122 V | still to be read | Separate stands and anchors | Too much voltage for G |
| Sunman 430 W tied to a glass-fibre tube frame | about 11.9 (ASSUMED) | -15 (-20 to -6) | 61 / 122 | | The same | Soft panel may flutter; nobody makes it |
| Sunman 430 W on 6 mm board, [glass-fibre skins](https://plascore.com/composite-panels/base-panels/) | about 13.6 | -1 | 61 / 122 | | The same | Today's back is already nearly that light |
| **[Renogy 400 W folding](https://www.renogy.com/products/400w-lightweight-portable-solar-suitcase)** | **11.2 (older version 13.7)** | **-20 (-20 to 0)** | **48 / 97** | [$517](https://store.solarcellzusa.com/products/renogy-400w-lightweight-portable-solar-suitcase), older version | Built-in legs, flat or about 45° | 7% less power; **aluminium frame and legs, against the project's "no metal" condition**; no UL listing seen; **wind blows it over** |
| [EcoFlow 400 W folding](https://www.rei.com/product/215419/ecoflow-400w-portable-solar-panel) | 16 | +18 | still to be read | still to be read | Its case | Heavier |

- **The target of 18 kg is met only if the 11.2 kg version is what a shop delivers.** Two shops still show 13.7 kg, which saves nothing. Weigh one before counting on it.
- The folding panel has a fibre-glass back and a plastic film; whether any glass is used is not stated clearly.
- Folded it is about 0.71 x 0.82 m. Eight make a stack about 0.6 m high instead of filling the aisle.
- **Wind:** [a user review by the maker](https://www.renogy.com/blogs/user-story/400w-lightweight-portable-panel-review) says gusts from behind can blow it over. Today's 15 kg of anchors stay counted, and the project's rules stay: in before 15 m/s. Still to be calculated for its thin legs.
- Its warranty is 3 years, so expect to replace them. About $4,100 for eight at the shop price.
- Six loose panels instead of eight would save a quarter of the weight and of the sun: Kurt's option, not our plan.

**All together, against today's ground set, with folding panels:** E -17 kg (-18 to +5), F -14 (-15 to +7), G +17 (+14 to +42). Jackets, testers and boxes are ASSUMED.

## When does the ground count as dry?

**It cannot make today's wiring good enough,** because a hand on the house closes the circuit without any soil. As one condition among others, for a later design, it should be measured, not felt: two metal discs of 16 cm, each with a full water can on it, 1 m apart, read with an earth-resistance meter that uses alternating current.

| Ground | Typical ohm-metre | The discs would read | Current through a barefoot person at 122 V |
|---|---|---|---|
| Wet topsoil | 10 | 0.1 kilo-ohm | 237 mA |
| Moist soil | 100 | 0.6 | 187 |
| **Dry soil, dry grass** | 1,000 | 6 | **61** |
| Wet washed gravel | 5,000 | 31 | 15 |
| Wet asphalt | 10,000 | 62 | 8 |

Soil figures are averages [listed from IEEE 80](https://elek.com/articles/typical-soil-resistivity-tables/), gravel and asphalt [from the same firm](https://elek.com/articles/surface-material-resistivity/) (2,000 to 10,000 for wet gravel, 10,000 and more for wet asphalt); SOURCED at second hand. **Wet concrete is as bad as wet soil (21 to 100).**

- **A mark for 122 V would be 23 kilo-ohm at three places,** for at most 20 mA (half the lock-on band, ASSUMED). **Dry grass reads about 6 and fails.** The mark covers someone standing. Someone sitting would still get about 35 mA; children are not covered.
- Dry closed shoes help a lot, but nobody can promise shoes on every child, guest or dog. We do not count them.
- The tissue check in the earlier report finds dew. It does not show that the soil protects anyone. **We withdraw it as a permission.**
- Discs and mark are our proposal. No standard for such a check on grass was found.

**Damp mornings that dry by noon.** Counting the hours after the grass dries would raise the usable share of the ground sun from 17 to 34 to 51% in Minneapolis, from 13 to 33 to 61% in Atlanta and from 3 to 16 to 46% in Seattle (earlier hour-by-hour sum). **We advise against it:** the soil is still moist, and one failure still drives far more than a hand can let go. If a floating low-voltage set with a guarded lead is ever proven, dew matters little and most of the sun comes back in every city.

## Still to be proven

1. That any of the candidates can be bought, joined and accepted. Three blockers above.
2. The guarded lead and its plugs: still to be designed.
3. The folding panel in wind, and that shops deliver the 11.2 kg version.
4. A cut wet lead, tried with a test resistor in place of a person.
5. Which voltage across both wires is acceptable. A licensed electrician decides.

## Next

- Electrical: judge the stricter rule, and the floating 24 V battery idea.
- Requirements: the stricter rule for SAF-09 and HZ-71.
- Power and food: count the loose panels as not connected until this is solved.
- Weight: lighter panels are worth buying only once a way to use them is proven.

## What was checked

- **Review:** one separate electrical reviewer, 10 findings. The first draft recommended G. The reviewer showed that a cut lead defeats floating, that G breaks its maker's 3 m limit, and that a hand on the house needs no soil. The answer was turned round. These corrections were tested, second review still due.
- **Hand sums:** `tests/test_cut_lead.py`, 6 tests.
- **Sources** were read through a tool that sums pages up. Check each figure on the sheet before use.
- **Still to be run:** CAD, mass roll-up, power tests. No shared number was changed.
