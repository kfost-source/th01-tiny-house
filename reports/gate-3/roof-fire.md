# Fire on the roof: panels, bed windows, skylight

Shorter gooseneck, 2026-12-25. Asked by the coordinator: the maker gives our kind of panel only roof fire class C, the lowest. **CALCULATED** by hand (`sim/fire/roof_fire.py`) from SOURCED formulas and ASSUMED inputs. Everything is still to be tested. Places from layout's plan at 374a64e; the new plan is left out of the count.

**Result: a roof fire is rare, but nobody would notice it, and nothing on the roof stops it today.** Three things delay it, about 7 kg together: a heat cable under the panels that sets off the house alarm, a non-burning collar round the skylight, a drip strip over the ways out. **None of them makes the roof hard to burn. Whether anything light enough does, only a test can say.** Moving the panels a few centimetres from the edge does not help against fire from a window.

## The three questions

**1. Do the bed windows stay usable when the roof burns?** For a while, if somebody wakes. Both front panels lie right above the bed windows, their edges about 0.35 m over the opening. Burning plastic can drip past the window and onto the ladder; how much ours drips is still unknown. **The emergency card stays as it is: out by your own window.** If flames or burning drops are seen there, the other window. The door only if it is not hot and there is no smoke behind it. Nobody goes to look at the skylight first. An earlier draft said "by the door"; the reviewer overturned it, because a sleeper cannot tell a roof fire from a kitchen fire.

**2. And the skylight?** It is the weakest place. Only about 110 mm of roof lies between the nearest panels and its opening, and its curb is foam in glass fibre. How long glass and curb hold is **still unknown.** It lies over the way to the rear glass door and about 0.6 m beside the way to the front door.

**3. How fast does fire get from a burning window up to the panels?** At once, as soon as flames come out of the window. All times from the first real flame:

| Step | Fast fire | Medium fire |
| --- | --- | --- |
| Flames touch the ceiling over the bed and can lick out of an open window (123 to 245 kW) | 51 to 72 s | 103 to 145 s |
| The whole bed space burns (about 320 kW), flames 0.8 m above the roof edge | 83 s | 166 s |
| **Both people on the ground, a window each** | **63 to 73 s** | the same |
| One window jammed, one after the other | 81 to 91 s | the same |

**So in a fast fire flames may leave the window before both are down, and with one window jammed they probably do.** People's times are from the ladder study (`escape-ladder-design.md`, branch gate2/escape-times) plus 10 to 20 s until the alarm (ASSUMED). At the panel's edge the heat is then about 33 kW/m², 10 either way; a thin module of [another make](https://pmc.ncbi.nlm.nih.gov/articles/PMC6119912/) took fire between 20 and 25. Along one panel, 2 m, fire took 11 to 15 minutes in tests at 80 to 120 mm of gap. **Our gap is 30 mm:** nobody measured that. Ten times faster (ASSUMED) would be a little over a minute.

## Why the gap matters

Fire under a panel close to the roof feeds itself: the flame lies flat and heats both. In tests over roof membranes it spread by itself below 110 mm of gap under level panels and still at 120 mm under sloping ones, and tests with plastic sheets ran up to 38 times faster than without a panel ([UK report, 2026](https://assets.publishing.service.gov.uk/media/698df118492ea446ea7f433a/Fire_safety_solar_photovoltaic_panels_full_report_February_2026.pdf), [Kristensen](https://link.springer.com/article/10.1007/s10694-022-01228-z)). **Ours is 30 mm, over a glass-fibre skin on plastic foam.** In those tests fire mostly stopped soon after the last panel where the roof itself did not burn. Ours does. **No safe gap is known for this roof.** Raising the panels is still to be shown to help, and brings more wind and height.

**How often:** about 29 fires a year for each gigawatt on buildings ([interview with the researcher](https://www.firescienceshow.com/060-how-pv-panels-change-the-fire-behaviour-of-roofs-with-jens-kristensen/), sparse data). For our six that is one in about 13,000 years. Shaking and bending on the road may make it worse, by how much is still unknown. So a kitchen or bed fire that climbs out is probably the likelier way.

## What helps

| Measure | Weight | What it does | Verdict |
| --- | --- | --- | --- |
| **Heat cable under all six panels,** along their edges above both bed windows and beside the skylight too; wired to the house alarm and to a relay that opens the panels' circuit | about 1 kg for 40 m ([24 g/m](https://my.fike.com/_fike_docs/Fire_Detection/Linear_Heat/Linear_Heat_Cable/Data_Sheets/P123301_Protectowire_Linear_Heat.pdf)) | May wake somebody. It senses only where it lies. The **138 °C** kind with the weatherproof XCR jacket: good up to 93 °C, and the space under a panel reaches 87 on paper. The 105 °C kind only up to 79 | **Yes,** with a time limit in the fire test |
| **Collar round the skylight,** 0.1 m wide, curb covered too, steel 0.5 mm over 3 mm of mineral felt | 5 kg | Delays flames on the surface. The foam below can still melt and burn | **Yes, as a delay.** A real break needs a core and curb that do not burn |
| **Drip strip** over both bed windows, both doors, bath window: steel angle, 5.5 m, 50 mm wide | about 1 kg | Leads some burning drops aside; still to be tried | **Yes,** as part of the rain gutter |
| Panels switched off by hand from the bed and at the door | in the electrical plan | No power into the fault. The panels themselves stay live in daylight | Ask electrical; also a spark detector in the panels' circuit |
| **Fire-retardant resin in the roof's outer ply, or a coat between the panel strips** | about 5 to 11 kg, ASSUMED | Slows the spread under the panels. **No product found with a class for this skin, foam and gap together** | **Test first,** a piece of roof with a real panel |
| Steel foil 0.1 mm on the roof | 6 to 11 kg | Keeps flame off the resin, not the heat | No: the panel strips cannot be bonded to it |
| Board 3 mm, or mineral wool 60 mm | 23 to 81 kg | Even 50 mm of wool did not save the foam below it in [tests](https://link.springer.com/article/10.1007/s10694-022-01228-z): 250 °C at its surface | No: weight, and not enough |
| Glass panels instead | about 60 kg more, by the mounts study | Less plastic. Fire class depends on the make | No: weight |
| **Panels farther from the roof edge** | 0 | Flames reach 0.8 m above the edge; 45 or 70 mm changes nothing | Not for fire. Leaving the two front panels out would |

Class A, B and C are given to a **panel together with its roof and its gap**, not to a coat of paint. So "a class A layer" cannot simply be bought. Weights of layers are thickness times density, ASSUMED.

## For other threads

- **Mounts:** collar and coat must leave the glued strips alone. Is there 0.2 m to be won at the skylight? The wires over the panels lose strength in fire; that is accepted.
- **Electrical:** relay for the panels' circuit, opened by heat cable and smoke alarm; spark detector; no plug connectors of two makes joined.
- **Windows:** the bed window's leaf swings outward under the drip strip: they must not touch.
- **Handbook:** the card is not changed. To add under "outside": go upwind, do not stand under the roof edge, do not go back in, do not climb up; panels stay live in daylight.

## Still to be shown

- How our panel burns, drips and spreads fire at 30 mm. **The test that decides:** a 1 x 2 m piece of real roof with a real panel, a burning gas flame at its edge, by a fire laboratory. Nobody has been asked.
- How long skylight and curb hold, and when smoke comes in through the roof.
- Wind. It can lay the flames onto the roof.
- The panel maker's own fire data beyond "class C".
- **Smoke outside.** If the panel's cover is a fluorine plastic, it gives off hydrogen fluoride when it burns, and all ways out lie under panel edges. To check: what our cover is made of.
- **Reviewed** by a separate reviewer, 8 findings, acted on. The corrections still need a second review.
