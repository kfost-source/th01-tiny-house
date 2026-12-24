# TH-01: a self-sustaining tiny house

> **Safety status: Concept. Ideas only. Do not build, live in or tow anything from these files.**
> Nothing has been built or physically tested, and no licensed engineer, electrician or plumber has reviewed it. See [SAFETY.md](SAFETY.md).

TH-01 is an open design for one towable, highly automated tiny house for two people. It grows food inside, makes and stores its own electricity, reuses some of its water, and must stay under 10,000 lb (4,536 kg) with everything aboard.

**Current stage:** Gate 0, kickoff. There are requirements, budgets and a list of problems. There is no house design yet.

## What we know so far

- The baseline mass budget adds up to 4,030 kg ready to tow. Our own recalculation gives 4,114 kg, a margin of 9.3%, or 6.1% if the walls use PET foam (CALCULATED from ASSUMED inputs).
- The planned roof solar does not fit beside the skylight.
- Hot, humid summers may be as hard as dark winters.
- One fill of water lasts about 3 days.

The full list is in [restated brief and gaps](reports/gate-0/restated-brief-and-gaps.md).

## Where things are

| Folder | Contents |
| --- | --- |
| [params/](params/) | Every shared number, with owner and evidence label, and its checker |
| [requirements/](requirements/) | Top-level requirements, StrictDoc format |
| [reports/](reports/) | [Status](reports/STATUS.md), gate reports, work plan |
| [decisions/](decisions/) | One file per decision |
| [interfaces/](interfaces/) | How subsystems meet |
| [safety/](safety/) | Risk register and hazard list |
| [tests/](tests/) | Tool checks, parameter tests, grow trial plan |
| [tools/](tools/) | Version lock, privacy check, rebuild script |

## Rebuild everything

Needs Python 3.12 with `pyyaml`, `pytest`, `numpy`, `pandas`, `pvlib`, `requests` and `strictdoc`.

```sh
python tools/rebuild.py
```

It checks the parameters, runs the tests, adds up the mass, repeats the budgets and exports the requirements. Geometry and CAD parity join it when there is geometry.

## Evidence labels

Every engineering number is MEASURED, SIMULATED, CALCULATED, SOURCED or ASSUMED. At this stage nearly all are ASSUMED.

## Licenses

Hardware CERN-OHL-S 2.0, software GPL 3.0 or later, documents and pictures CC BY-SA 4.0. See [LICENSES](LICENSES/README.md).
