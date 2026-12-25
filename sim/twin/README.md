# Digital twin, first version

One simulation in which energy, battery, climate, water, garden and the real control code act on each other. Report: [reports/gate-5/digital-twin.md](../../reports/gate-5/digital-twin.md). Everything is SIMULATED from ASSUMED inputs.

## Run it

```
pip install numba pvlib pandas pyyaml matplotlib
python reports/gate-0/budget_check.py                                     # once, fetches the weather files
git worktree add _scratch/open/controls origin/gate1/controls             # until that branch is on main
git worktree add _scratch/open/dark-days origin/gate1/dark-days           # the same
python sim/twin/stories.py            # all, 3 to 4 minutes on 4 cores; or: stories.py weekday 3am coldest dinner heatwave move vt10 vt12 vt23
python sim/twin/headings.py           # VT-23 over whole years, half a minute
python sim/twin/compare.py; python sim/twin/hand.py; python sim/twin/draw.py; pytest tests/test_twin.py
```

| File | What |
|---|---|
| `bodies/*.yaml` | The trailer body. Two finalists and the old floor plan. A new trailer is a new file here |
| `inputs.yaml` | What no other file holds, and which branches are read |
| `sources.py` | Finds the other models. Reads them, never copies them |
| `physics.py` | The house model of `sim/moisture/house.py`, one step at a time, with machines switched by the controls |
| `twin.py` | The joined house. Replaces the simple rooms of the control thread's house, line by line; a changed line there stops the run |
| `stories.py`, `headings.py`, `compare.py`, `hand.py`, `draw.py` | Cases, whole years, comparison with the older model, hand sums, figure |
| `results.csv`, `headings.csv`, `compare.csv`, `hand.csv`, `series/`, `run.log` | Results |

## Questions and limits, written before the runs

Limits are the table `LIMITS` in `stories.py`: rooms 18 to 28 °C, humidity 40 to 60% in 95% of occupied hours, carbon dioxide at the bed 1,500 ppm, each battery half above 20%, cells 0 to 45 °C, tanks above 0 °C, drinking water at most 25 °C, 12 L of water kept, 2,200 W per inverter. The 24 rules of the control thread's house are watched as well.

| Case | Question |
|---|---|
| weekday | Do two people working from home get a normal day out of it? |
| 3am | Do they sleep on safely when any controller, or all, die at 3 a.m. and nobody acts? |
| coldest | How long does it stay warm, with snow on the panels and without? |
| dinner | Is the air still good with six people on a wet evening? |
| heatwave | Does the locked house stay cool, and does somebody hear of it if not? |
| move | 300 km with one charging stop, set-up in the dark: how long until it is a home again? |
| VT-10 | Humidity under 60% within 60 minutes of showers and dinner, doors closed, rainy day, full garden |
| VT-12 | Days of water for two on one filling |
| VT-23 | SYS-016 and SYS-017 at eight headings |

Added after the first runs, to find causes: one battery instead of two halves, room unit on half B, battery box at 40 °C, battery full before VT-10, heat of the packs 0 and 60 W, hood and shower fan apart, dirty water emptied in VT-12.
