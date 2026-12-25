# Owner's handbook, first draft

> **DRAFT. This house is not built and nothing in this handbook has been tested. Do not rely on it.** No fire engineer, electrician, doctor, water specialist or trailer engineer has read it.

Short pages for a tired person. Print the cards, hang them by the front door and one set at the bed.

| Emergency cards | Routines |
| --- | --- |
| **[Which card? On top of all](cards/0-which-card.md)** | [Water: draining, a leak, no hot water](routines/11-water.md) |
| [1. Smoke or fire](cards/1-smoke-or-fire.md) | [Arriving](routines/1-arriving.md) |
| [2. Carbon monoxide](cards/2-carbon-monoxide.md) | [Before driving off](routines/2-before-driving-off.md) |
| [3. Cooling lost](cards/3-cooling-lost.md) | [Every day](routines/3-every-day.md) |
| [4. Heating lost in deep frost](cards/4-heating-lost.md) | [Weekly, monthly, yearly](routines/4-weekly.md) |
| [5. No power at night](cards/5-no-power-at-night.md) | [Winter](routines/5-winter.md) |
| [6. Refrigerant leak](cards/6-refrigerant-leak.md) | [Unhitching](routines/6-unhitching.md) |
| [7. Water that may be unsafe](cards/7-unsafe-water.md) | [Hitching](routines/7-hitching.md) |
| [8. Storm warning](cards/8-storm-warning.md) | [Packing for moving day](routines/8-packing-the-truck.md), [The garden on the road](routines/9-garden-on-the-road.md), [Moving day on a clock](routines/10-moving-day-sheet.md) |
| [9. Stale-air alarm](cards/9-stale-air-alarm.md) | [Shore power](routines/12-shore-power.md), [The diesel heater](routines/13-diesel-heater.md) |
| [10. The house sways, or a tyre bursts](cards/10-sway-or-burst-tyre.md), for the cab | [Ground anchors](routines/16-anchors.md) |
| [11. Somebody is hurt](cards/11-somebody-hurt.md) | [Plant food, acid and probes](routines/14-plant-food.md), [Tap water after a move](routines/15-water-after-a-move.md) |

| Guides, to read at home |
| --- |
| [Quick start: your first trip and first night](guides/1-quick-start.md). **Start here** |
| [Where to park](guides/2-where-to-park.md) |
| [Glass and shades: when to open and close](guides/3-glass-and-shades.md) |
| [End of life: taking the house apart](guides/4-end-of-life.md) |

## Words on these pages

| Word | Means |
| --- | --- |
| Climate unit | One of the two machines that heat and cool the house by electricity |
| 30, 20, 15 A | How much current the post's outlet gives; it stands on the outlet or its breaker |
| Shore power, shore lead | Electricity from a post at the site, and its cable |
| Knob: Home, Winter, Travel, Arrival | The switch that tells the house how to run |
| Loop | One of the garden's three rounds of water: leaves, sun wall, roots |
| Dosing machine | Mixes plant food and acid into the garden's water |
| Neck, raised part | The front of the house that reaches over the truck's bed; the bed is inside |
| Ball, coupler, second latch | The hitch in the truck's bed, the clamp that grips it, and the extra lock |
| Breakaway cable | Pulls the house brakes on if house and truck come apart |
| Legs, rear jacks, prop | Two strong front legs, two light jacks at the rear, one support under the neck |
| Anchors, straps, pull test | Rods screwed into the ground, the chains that hold the house to them, and the pull that shows they hold |
| Trailer brake lever | In the truck's cab: brakes only the house |
| Anti-lock lamp | In the cab. Comes on when the house brakes have a fault |
| READY lamp | In the cab. Lit when the house's own sensors find it ready to drive |
| Chocks | Wedges in front of and behind the wheels |
| Caps on | Covers on anchors that stay in the ground, so that nobody trips |
| Waste tank, grey tank | The two tanks for dirty water |
| Your line (card 4) | The lowest forecast temperature at which you may sleep in the house |
| Inverter, battery half | Machine that makes house power from the battery; one of the battery's two separate parts |
| Guarded button | A button under a cover, so that nobody presses it by mistake |
| Storm watch, storm warning | A storm is possible; a storm is there or close |
| Ground-fault breaker | Cuts the power when it may be flowing through a person |

## For the engineers

- **Every step has its source in a hidden comment behind it.** A rule number (SAF, SYS), a failure (FM), a mismatch (M), or a word for the report: `brief` = the owner's brief, `controls` = branch `gate1/controls`, `water` and `heater` = the gate 1 reports, `interior` = DEC-022, `electrical` = DEC-024, `climate` = climate units and dark days, `dosing` = the dosing machine's user guide, `food` = the garden plan, `sway` = the sway study in the 3D model, through the coordinator, not reviewed, `aid` = published first-aid and storm pages, listed in the second report, `anchors` = the strap bracket study (branch `gate4/strap-bracket`), `windows` = the windows and doors design (branch `gate2/windows-door`), `shell` = the deck and shell study (branch `gate2/deck-shell`), `guides` = the two reports behind the guides and this house's version, [owner's guides](../reports/gate-4/owner-guides.md) and [handbook for the shorter gooseneck](../reports/gate-4/handbook-gooseneck.md), `makers` = published trailer and coupler manuals, listed in the second report.
- **`diesel`** marks every line that goes when the diesel heater drops out of the plan: delete page 13 and look at each line that `grep -rn "diesel" handbook` finds. A test keeps the mark complete.
- **`NO RULE`** marks common advice that stands in no document of this project. Each needs a yes from the right professional.
- **\* provisional. † rests on something nobody has designed, or on rules that disagree.** Those are M-33 to M-55 in the [list of mismatches](../interfaces/mismatches.md).
- Rules follow the safety review of 2026-12-24.
- Still missing from the brief's list of owner documents: the list of protections with their dates (branch `gate3/protections`).
- A separate reviewer read the first version: 20 findings, all acted on. The corrections were not reviewed again.
- `python -m pytest tests/test_handbook.py` checks the warning, the sources and the length of every page.
