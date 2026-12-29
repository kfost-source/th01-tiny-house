# Digital twin, second version

One simulation in which energy, battery, climate, water, garden and the real control code act on each other. Report: [reports/gate-5/digital-twin.md](../../reports/gate-5/digital-twin.md). Everything is SIMULATED from ASSUMED inputs.

## Run it

```
pip install numba pvlib pandas pyyaml matplotlib
python reports/gate-0/budget_check.py                                     # once, fetches the weather files
git worktree add _scratch/open/dark-days origin/gate1/dark-days           # until that branch is on main
python sim/twin/stories.py            # all, about 5 minutes on 4 cores; or: stories.py weekday 3am coldest dinner heatwave move vt10 vt12 vt23
python sim/twin/fixes.py              # fixes, switch, battery places, 72 hours, water, whole years: about 40 minutes; or one problem: fixes.py heat
python sim/twin/tables.py             # adds the months up to years
python sim/twin/offgrid.py            # a year off the grid, 45 seconds; needs system.yaml with the table `daily` (branch gate2/roof-only-power). Until that is on main: offgrid.py <folder electronics/power of that branch>
python sim/twin/ground.py             # when the ground is wet
python sim/twin/headings.py           # VT-23 over whole years, half a minute
python sim/twin/compare.py; python sim/twin/hand.py; python sim/twin/draw.py; pytest tests/test_twin.py
```

| File | What |
|---|---|
| `bodies/*.yaml` | The trailer body. The owner chose the shorter gooseneck; the others stay for comparison |
| `inputs.yaml` | What no other file holds, which branches are read, **and the settings that are still open:** `battery_place`, `ground_in_use`, `wet_ground`, `moisture_store` |
| `sources.py` | Finds the other models. Reads them, never copies them |
| `physics.py` | The house model of `sim/moisture/house.py`, one step at a time, with machines switched by the controls |
| `twin.py` | The joined house. Replaces the simple rooms of the control thread's house, line by line; a changed line there stops the run |
| `stories.py`, `headings.py`, `compare.py`, `hand.py`, `draw.py` | Cases, whole years, comparison with the older model, hand sums, figure |
| `fixes.py`, `fixes.csv` | One change at a time and then together, with what it costs the people. Also the switch, the battery's place and ten days of every month in five cities |
| `tables.py`, `year.csv` | Days alone and power from outside in a year |
| `final_table.py`, `final_table.csv` | **Replaced for quoting since 2026-12-28 by `reports/gate-2/household-power.md`** (relays 74 W, not 12): the battery of DEC-055 with its temperature limits, corrected standing loads, and one change at a time |
| `offgrid_table.py`, `offgrid_table.csv` | Record: 28.6, 23.6 and 14.3 kWh with older loads |
| `offgrid.py`, `offgrid*.csv` | Normal, saving and hookup days, nights, gardens, one change at a time, months, loads |
| `boards.py`, `boards.csv` | Eight, six, four or two ground boards, from the hourly output of the ground panel study, which is an argument |
| `cooling_lost.py`, `cooling_lost.csv`, `hot_night.csv` | Phoenix with both climate units dead, five hours of the day, from two starting temperatures; and a hot night from the bedtime charge |
| `smoke_cold.py`, `smoke_cold.csv` | Minneapolis, empty house: a false smoke alarm on every very cold night, and the same nights without one |
| `hookup.py`, `hookup.csv` | Outside power with a big, a small lead or no battery. Closed: the owner chose lithium. It still has the older savings |
| `night_gusts.py`, `night_gusts.csv` | How many nights stay inside the wind limits for sleeping, from typical-year airport wind; needs the EPW files named in it |
| `small_loads.py`, `small_loads.csv` | What each extra 0.1 kWh a day costs in days and nights |
| `garden_gap.py`, `garden_gap.csv` | Food's big garden run on this house's battery, step by step; needs branch `gate1/food-choices` beside it |
| `ground.py`, `ground.csv` | Wet ground from the weather files, and the sun lost |
| [switch-rules.md](switch-rules.md) | Proposal for the change-over switch of the room unit |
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

Added after the first runs, to find causes: one battery instead of two halves, room unit on half B, battery full before VT-10, all of the loss as heat in the packs, hood and shower fan apart, dirty water emptied in VT-12.

Since the second round the base case is: shorter gooseneck, six panels fixed on the roof and none on the ground, 30.7 kWh in two halves in shaded outside air, materials that store four times the moisture of the air. When a half is flat, a person at home tries once an hour to start it again. Each start gives the model a little energy it did not have, up to 25% of the use in runs where a half stands flat for weeks, so do not use those for energy, under 1% in all others.
