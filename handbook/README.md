# Owner's handbook, first draft

> **DRAFT. This house is not built and nothing in this handbook has been tested. Do not rely on it.** No fire engineer, electrician, doctor, water specialist or trailer engineer has read it.

Short pages for a tired person. Print the cards, hang them by the front door and one set at the bed.

| Emergency cards | Routines |
| --- | --- |
| [1. Smoke or fire](cards/1-smoke-or-fire.md) | [Arriving](routines/1-arriving.md) |
| [2. Carbon monoxide](cards/2-carbon-monoxide.md) | [Before driving off](routines/2-before-driving-off.md) |
| [3. Cooling lost](cards/3-cooling-lost.md) | [Every day](routines/3-every-day.md) |
| [4. Heating lost in deep frost](cards/4-heating-lost.md) | [Weekly, monthly, yearly](routines/4-weekly.md) |
| [5. No power at night](cards/5-no-power-at-night.md) | [Winter](routines/5-winter.md) |
| [6. Refrigerant leak](cards/6-refrigerant-leak.md) | [Unhitching](routines/6-unhitching.md) |
| [7. Water that may be unsafe](cards/7-unsafe-water.md) | [Hitching](routines/7-hitching.md) |
| [8. Storm warning](cards/8-storm-warning.md) | [Packing for moving day](routines/8-packing-the-truck.md), [The garden on the road](routines/9-garden-on-the-road.md), [Moving day on a clock](routines/10-moving-day-sheet.md) |
| [9. Stale-air alarm](cards/9-stale-air-alarm.md) | |

| Guides, to read at home |
| --- |
| [Quick start: your first trip and first night](guides/1-quick-start.md). **Start here** |
| [Where to park](guides/2-where-to-park.md) |
| [Glass and shades: when to open and close](guides/3-glass-and-shades.md) |
| [End of life: taking the house apart](guides/4-end-of-life.md) |

## For the engineers

- **Every step has its source in a hidden comment behind it.** A rule number (SAF, SYS), a failure (FM), a mismatch (M), or a word for the report: `brief` = the owner's brief, `controls` = branch `gate1/controls`, `water` and `heater` = the gate 1 reports, `interior` = DEC-022, `electrical` = DEC-024, `climate` = climate units and dark days, `dosing` = the dosing machine's user guide, `food` = the garden plan, `shell` = the deck and shell study (branch `gate2/deck-shell`), `guides` = the two reports behind the guides and this house's version, [owner's guides](../reports/gate-4/owner-guides.md) and [handbook for the shorter gooseneck](../reports/gate-4/handbook-gooseneck.md), `makers` = published trailer and coupler manuals, listed in the second report.
- **`NO RULE`** marks common advice that stands in no document of this project. Each needs a yes from the right professional.
- **\* provisional. † rests on something nobody has designed, or on rules that disagree.** Those are M-33 to M-55 in the [list of mismatches](../interfaces/mismatches.md).
- Rules follow the safety review of 2026-12-24.
- Still missing from the brief's list of owner documents: the list of protections with their dates (branch `gate3/protections`).
- A separate reviewer read the first version: 20 findings, all acted on. The corrections were not reviewed again.
- `python -m pytest tests/test_handbook.py` checks the warning, the sources and the length of every page.
