# TH-01: a tiny house for two that grows food, on paper

> **CONCEPT. Do not build, live in, sleep in or tow anything from these files.**
> Nothing has been built. Nobody has tested any part of the house, and no licensed engineer, electrician, plumber or fire specialist has read the design. There are no plans to build from here. The build plan and the build guide are drafts.

TH-01 is an open design for one towable house for two people. It is meant to grow food inside, make and store electricity, reuse some of its water and run much of itself, and to weigh no more than 12,500 lb (5,670 kg). The trailer is a short gooseneck with the bed over the truck. This page describes the files as of 2026-12-25.

## What does not work, or is not shown yet

We keep a list of [56 things that must be true before anyone sleeps in the house or tows it](reports/gate-4/before-people.md). By our own sums **29 fail, 21 are not shown and 6 hold in part. None is proven.** The worst, not all:

**Sleeping in it**

- **Fire.** People have too little time to get out, and a fire in the bed can block both ways out.
- **Battery.** No box or place has been shown to keep its fire and poisonous gas away from the people inside.
- **Fresh air at the bed** fails if snow or leaves block the shared air intake.
- **Refrigerant.** A leak from the climate units can reach 46 to 60% of the burnable limit at the floor. Our rule allows 25%.
- **Heat.** With the cooling dead in a hot summer, the rooms reach 41 to 49 °C (106 to 120 °F). People must leave.
- **Cold.** If the power or both climate units fail in frost, there is no other heat. People must leave.
- **One broken part is enough.** 72 of the 116 single failures we looked at hurt somebody or stop something people need.
- **Electric shock.** No earth-fault device that fits was found. The loose solar panels may not be connected outdoors.
- **Storm.** The ground straps fail our rule: on paper they do not hold the 45 m/s (100 mph) it asks for, and soft ground is too weak. Today's frame has places for only two of the six.

**Towing it**

- **The joint between neck and frame is too weak** and is being redesigned.
- **Braking** from 55 mph (88 km/h) fails on a wet road, and on a dry one with one brake dead.
- **A strong side gust** at that speed can lift a wheel, and **a burst tyre** in a curve can throw the house out of its lane.
- **If the coupler opens,** the safety chains can break. On uneven ground the raised part can hit the truck.
- **Weight.** About 5,460 kg, 3.7% under the limit, and only if belongings and gear ride in the truck and the drinking water is filled on arrival. We ask for 10%. Nothing has been weighed.

**Living in it**

- **It does not live from its own sun.** Six roof panels fall short over a year in all five US cities studied, even without the garden.
- **It grows less than we want:** on the six roof panels alone about 320 g of food a day over the year, more than half of it mushrooms; with outside power for the lamps about 690 g. The goal is 800 g from March to October. All yields are assumed.
- **There is no complete house in CAD, no drawing to build from, no final floor plan and no complete parts list.**

More: [risk register](safety/risk-register.md), [hazard list](safety/hazard-list.md), [open mismatches between the parts](interfaces/status.md).

## Why nobody may build it and sleep in it today

Any one of these is enough:

1. **Our own sums say people could die in it,** by fire, gas, heat, shock or on the road.
2. **The parts do not fit together yet.** Some reports still describe older trailers and floor plans. Where two files differ, trust neither.
3. **Nothing was tried.** None of the [25 computer tests](reports/gate-4/virtual-tests.md) has passed in full, and none of the [45 real tests](reports/gate-4/physical-tests.md) has started.
4. **Nobody qualified has signed anything.** What needs a professional is in [SAFETY.md](SAFETY.md).

## How far each thing is

| | What it means here | Examples |
| --- | --- | --- |
| **Worked out** | Written down and added up by hand or by a small program, mostly from assumed inputs | Rules with limits, weight, plumbing, wiring sums, [order of building](manufacturing/README.md), [owner's handbook](handbook/README.md) |
| **Simulated** | A computer model ran. No model has been compared with a real house | Humidity and heat over a year, daylight, sway, frame strength, control rules |
| **Only assumed** | Our best guess | Crop yields, most part weights, how fast people get out, most working times and costs |
| **Measured** | Nothing of the house | – |

Numbers carry a label: MEASURED, SIMULATED, CALCULATED, SOURCED (from a maker or a publication) or ASSUMED. A number without one is a guess. Much of the work was made with an AI program, and its reviews too.

## Where to start reading

| If you want | Read |
| --- | --- |
| The whole picture | [Gates 1 to 5: what exists, what is missing](reports/gates-1-to-5.md) |
| What was done on each part | [Status](reports/STATUS.md), a log with new and old entries |
| Why something was chosen | [decisions/](decisions/), one file each |
| The rules and their limits | [requirements/](requirements/), and [which check covers which rule](requirements/traceability.md) |
| The shared numbers | [params/th01.yaml](params/th01.yaml). Its trailer is still an older, longer one |
| One part | [chassis](chassis/), [layout](layout/), [interior](interior/), [garden](garden/), [water](water/), [climate](climate/), [electronics](electronics/), [software](software/), [CAD of single parts](cad/), [parts list](bom/). Chassis, layout and some CAD files show older trailers |
| The models behind the results | [sim/](sim/) |
| To help | [CONTRIBUTING.md](CONTRIBUTING.md). Found a danger? Open an issue with the Safety report form |

## Run the checks yourself

You need [Git LFS](https://git-lfs.com) and Python 3.12. From a copy of this repository:

```sh
python -m pip install -r requirements.txt
python tools/rebuild.py --quick
python -m pytest tests -q
```

For everything, install [FreeCAD 26.3](https://github.com/FreeCAD/FreeCAD/releases) and [Blender 5.3.1](https://download.blender.org/release/Blender5.3/). Put the full paths of `freecadcmd` and `blender` in the environment variables `TOOL_FREECADCMD` and `TOOL_BLENDER`, then run `python tools/rebuild.py`. On Linux, FreeCAD must be unpacked first and Blender needs a few system libraries; [this workflow](.github/workflows/clean-rebuild.yml) has the exact commands. The tests take several minutes; do not run them as root.

**A pass means that the files agree with each other and the sums repeat. It does not mean that the house works.** An earlier, shorter version of the full rebuild, 25 steps, passed on a clean Linux machine on 2026-12-25; no clean run of today's longer one is written down yet. On GitHub's Windows machine Blender crashes, so three CAD steps are skipped there. Nobody outside the team has tried it: [report](reports/gate-4/clean-rebuild.md).

## Licenses

| What | License |
| --- | --- |
| Hardware: CAD, drawings, diagrams, shared numbers, parts list | CERN-OHL-S 2.0 |
| Programs | GPL 3.0 or later |
| Texts, pictures and films | CC BY-SA 4.0 |
| Build plan and build guide | CC BY-SA 4.0 or CERN-OHL-S 2.0, as you choose |
| Programs that draw parts | CERN-OHL-S 2.0 or GPL 3.0 or later, as you choose |

The licenses let you use, change and sell our files and what is made from them. **That is a permission about copying, not a word about danger: do not build, live in or tow it.** Whoever passes on a changed version shares the changes under the same license. Texts and pictures need credit. There is no warranty. The line in a file counts first, then [REUSE.toml](REUSE.toml); details are in [LICENSES](LICENSES/README.md). The weather data (NASA) and food values (USDA) are not ours and have their own terms: [material of others](THIRD-PARTY.md). There is no Onshape model yet.
