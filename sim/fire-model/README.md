# Fire model of plain rooms (VT-14)

**State: 2 of 30 cases have run, both coarse rehearsals; the fine pair that judges the bed door has not.** Nothing here says that anybody gets out.

**What the two runs gave** (SIMULATED on 2026-12-24, read on 2026-12-28 with `read.py`, no second reader yet; all rows in `results.csv`). A slow fire on the bed, head at 1.65 m at a bed window, seconds left after the alarm until a limit of SAF-10 breaks:

| | This model | Hand sum, middle (8 in 10 draws) |
| --- | --- | --- |
| Bed door stands open | 58 | 158 (83 to 230) |
| Bed door shuts | 48 to 52 | 114 (36 to 199) |

**So the model leaves clearly less time than the middle of the hand sum, and less than its whole range with the door open.** At 0.1 m grid it is too coarse to settle that. Until the fine runs exist, plan with the shorter time. With the door shut no limit was reached at the front door within 300 s; there the fire left its plan at 189 s, so later rows do not count.

Plain blocks about the size of the shorter gooseneck: bed over the truck, five steps, sliding bed door. The question is how long people have at the ways out, beside the hand sums in `sim/fire/`, and whether the self-closing bed door helps or harms.

| File | What it is |
| --- | --- |
| `cases.yaml` | Rooms, fires, cracks, alarm, limits and the list of cases, in the order worth running. Every guess is marked |
| `fire_input.py` | Writes one input file per case to `_scratch/fire-model/` |
| `run.py "bed shut"` | Runs one case at low priority. `--check` only lets FDS read the file |
| `read.py` | Times to the limits of SAF-10 and to a skin burn, pressure and force on the door, all beside the hand sum; writes `results.csv` |

## How to read the results

- **The bed door is judged by the fine pair only,** "bed open fine" and "bed shut fine". Both have the same wall and the same cracks; only the door differs. At 0.1 m a small early fire is less than three cells wide, so those runs are rehearsals.
- A run counts until its heat leaves the plan by 20%. After that the fire lacks air, and neither carbon monoxide nor pressure can be trusted.
- The pillow points lie 0.15 m from the edge of the burning area. They say little about the door.
- The force on the door leaves out its closer and seals.

## What it leaves out

Burning walls and furniture, battery gas and blasts, opened windows, moving people except one body in the doorway, melting foam, wind. The garden's glass is left out, so smoke can spread there.

## Review

A separate reader checked the inputs twice before any run: eight points, then five. The worst: the pressure left out the main push on the door, fuel kept coming after the air was used up, and the open case had no wall at all, which would have favoured the open door. All changed; the last five were not read again.
