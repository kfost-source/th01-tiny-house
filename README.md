# TH-01: a self-sustaining tiny house

> **Safety status: Concept. Ideas only. Do not build, live in or tow anything from these files.**
> Nothing has been built or physically tested, and no licensed engineer, electrician or plumber has reviewed it. See [SAFETY.md](SAFETY.md).

TH-01 is an open design for one towable, highly automated tiny house for two people. It grows food inside, makes and stores its own electricity, reuses some of its water, and must stay under 12,500 lb (5,670 kg) with everything aboard.

**Current stage:** Gate 1, requirements: [go with conditions](reports/gate-1/closing.md), with the weight margin still to be won back. There are requirements with pass limits, budgets, hazards and many studies. **The trailer is chosen,** a shorter gooseneck with the bed over the truck, but its neck joint is being redesigned, so there is no final floor plan, frame or drawing of the house. None of the [25 virtual tests](reports/gate-4/virtual-tests.md) has passed in full, and no [real test](reports/gate-4/physical-tests.md) has started.

## What we know so far

- **Weight:** the owner chose the shorter gooseneck and a mild loading plan on 2026-12-25. It is expected to stay under 12,500 lb, but without the 7% reserve we ask for at the middle estimate (CALCULATED from ASSUMED parts, new weights still in review).
- **Known to fail on paper:** time to get out of a fire, heat with the cooling dead, three days without sun, frost protection of the battery. Braking in a wet bend is not shown either way. See the [risk register](safety/risk-register.md).
- The planned 7 kW of solar does not fit. Five roof panels and eight loose ground panels give about 5.6 kW beside the 2 m² skylight.
- Daylight lights the room easily, even without the skylight. The plants get far less sun than first assumed, so lamps do most of the work.
- 6 m² of garden gives at most about 660 g of food a day on assumed yields, short of the 800 g target. About 8 m² could reach it in the best months, but only by venting the garden and losing its water, or with more solar power.
- The owner keeps the full-size dosing machine. See [the weight report](reports/gate-1/weight-savings.md), written for the earlier 10,000 lb limit.
- Closing the garden and catching its moisture returns about three quarters or more of the plants' water. One 200 L fill then lasts about 3.3 days instead of 2.8, because showers and sinks use the rest (CALCULATED).
- Humidity can stay at 40 to 60% in all five cities studied, but only if walls and furniture soak up as much moisture as assumed.
- Electricity limits the garden, not humidity. In humid summers part of the crops must rest, and Minneapolis and Seattle need outside power in winter.

The full list is in [restated brief and gaps](reports/gate-0/restated-brief-and-gaps.md).

## Where things are

| Folder | Contents |
| --- | --- |
| [params/](params/) | Every shared number, with owner and evidence label, and its checker |
| [requirements/](requirements/) | Top-level, safety and legal requirements with pass limits, StrictDoc format, and the compliance matrix |
| [reports/](reports/) | [Status](reports/STATUS.md), gate reports, work plan |
| [decisions/](decisions/) | One file per decision |
| [interfaces/](interfaces/) | How subsystems meet |
| [safety/](safety/) | Risk register, hazard list and question sheets for professional reviews |
| [garden/](garden/) | Crop and nutrient tables, crop optimizer, [planting calendar](garden/calendar.md), recipes, menu, food safety |
| [sim/](sim/) | Daylight and roof studies, heat, moisture and water model |
| [water/](water/) | Water system: parts, connections, diagram and the check that keeps drinking water apart |
| [manufacturing/](manufacturing/) | First build plan: order, jigs, hours, inspection points, licences, cost. Do not build from it |
| [docs/build-guide/](docs/build-guide/) | Draft of the guide for builders, GitBuilding format |
| [tests/](tests/) | Tool checks, automatic tests, grow trial and other real tests |
| [tools/](tools/) | Version lock, privacy check, rebuild script |

## Rebuild everything

You need, on Windows or Linux:

1. **Git with [Git LFS](https://git-lfs.com)**, so that the models and pictures come down whole.
2. **Python 3.12** and the packages in [requirements.txt](requirements.txt).
3. **[FreeCAD 26.3](https://github.com/FreeCAD/FreeCAD/releases) and [Blender 5.3.1](https://download.blender.org/release/Blender5.3/)**. Put the full path of `freecadcmd` in the environment variable `TOOL_FREECADCMD`, and that of `blender` in `TOOL_BLENDER`.

```sh
python -m pip install -r requirements.txt
python tools/rebuild.py
```

It checks the parameters, runs the tests, adds up the mass, repeats the budgets, rebuilds the CAD test parts, equipment and joints, compares the CAD copies, and exports the requirements. `--quick` runs only the first five steps and needs neither FreeCAD, Blender nor weather.

The budgets need three years of hourly weather for five cities. The files are in [data/weather](data/weather/README.md), with their source. What a rebuild on a clean machine really showed is in [the clean rebuild report](reports/gate-4/clean-rebuild.md).

## Evidence labels

Every engineering number is MEASURED, SIMULATED, CALCULATED, SOURCED or ASSUMED. At this stage nearly all are ASSUMED.

## Licenses

Hardware CERN-OHL-S 2.0, software GPL 3.0 or later, documents and pictures CC BY-SA 4.0. The build guide and the programs that draw parts are free under two licenses each. See [LICENSES](LICENSES/README.md) and [material of others](THIRD-PARTY.md).
