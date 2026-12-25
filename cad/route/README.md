# From one parameter file to three CAD models

`params/th01.yaml` and a part script → FreeCAD master → STEP AP242 (→ Onshape) and meshes → Blender. Then the match, clash and mass checks. Reasons: `decisions/DEC-026.md`.

Load the toolset, then:

```text
python cad/route/build.py test_rig              build and check; about 1 to 2 minutes, most of it program start
python cad/route/build.py test_rig --onshape    the same with the upload. Refuses before version 1.0.0
python cad/route/prove.py                       plant faults in real files, show that each is caught
python -m pytest tests/test_cad_route.py        the rules alone, seconds
```

| File | What it does |
| --- | --- |
| `structure.yaml` | Allowed part names, and the budget line each assembly counts against |
| `finishes.yaml` | Look in Blender of each finish, tied to its material. Placeholders |
| `spec.py` | How a part is described, and what is refused |
| `freecad_job.py`, `step_job.py`, `blender_job.py`, `onshape.py` | One program each: build or import, save, open again, measure what was saved |
| `check.py` | All limits, the match check, clash rows, road limits, mass roll-up |
| `models/` | One script per model. `test_rig.py` is the pattern to copy; it is not part of the house. `equipment.py`, `devices.py` and `joints.py` hold loose parts, not yet placed |
| `models/house.py`, `plan.py`, `plans/` | The whole house from one plan file; format in `plans/README.md`. Proven on two made-up bodies only |
| `house_weights.py` | The drawn house beside the plan's weight list, and the load on the hitch |
| `equipment.yaml` | Where each loose part gets its size and weight, and the list of parts without an agreed size |
| `devices.yaml` | The same for parts whose size was published later (parts list in `bom/`): examples, not chosen products. Every guess stands in `assumed` |
| `pictures.py` | Pictures of a built house for looking only: outside, inside, two cuts, blocks named |
| `equipment_weights.py` | Loose parts and joints beside the mass list; writes `cad/parts/*-weights.csv` |

A plain build writes only to `_scratch/cad/<model>/out` and checks the parts against the released list in `cad/parts`. It works in any fresh checkout. A build that stops early leaves `RESULT: NOT FINISHED` in the summary there. Trials with `--set` need their own `--out` folder.

**Releasing:** `python cad/route/build.py <model> --release` copies the files to `cad/freecad`, `cad/step`, `cad/blender` and `cad/parity/<model>`, but only after every check has passed. FreeCAD and Blender files cannot be merged, so Git LFS keeps them read-only until somebody holds their lock. `--release` first looks whether main has newer inputs, then takes the locks (both need the network). It stops if another person or another checkout has them, and never clears the read-only mark itself. The files are swapped all together: if one step fails, the old ones are put back and the message says which locks are still held. `--accept-list` only works together with `--release`. Two builds of one model cannot run at once. Give the locks back after the merge: `git lfs unlock <file>`. `--detail light` is for viewing; released models use `normal`.

## Adding the house

1. Write the plan file, see `plans/README.md`. `models/house.py` draws it with `whole_house` on for every plan that is not a dummy. That turns on the road limits, the weight cap and the full mass budget, and refuses test parts. Parts the script does not know go in `equipment.yaml` or a model script of their own.
2. Give each part its own axes, a material from `params/th01.yaml` or a typed mass with its label, a finish, and interface points where it meets its neighbors.
3. List planned overlaps (a screw in foam) in `allow` with their number, least and most volume, and the reason. Everything else above 1 mm³ is a clash.
4. Give hinged and sliding parts a place in each state in `states`, and the way between in `moves`; `swing()` makes the steps of a hinge.
5. Something that is only set up on arrival gets `None` in `at`. It is then checked for clashes at home but left out of the drawing. Something carried along is drawn where it is stowed.
6. The first run fails for want of a parts list. Read the parts, then run once with `--accept-list --release`. Do that again after every intended change of parts or masses.

A budget line that is only partly drawn counts with its budget or its drawn mass, whichever is larger, so a half-finished model never looks light.

## Onshape

**Nothing is uploaded before version 1.0.0, not even a test part** (owner, DEC-051). The program refuses unless the checkout is a release tag of 1.0.0 or later and `TH01_ONSHAPE_YES` holds that tag, set after the owner's yes. It does not yet write the safety status, the source and the license note into the document; do that before the first upload ([list for the day](../../reports/gate-4/release-licenses.md#the-onshape-copy-for-version-100)).

Needs `ONSHAPE_ACCESS_KEY` and `ONSHAPE_SECRET_KEY` as environment variables. The owner makes the pair in an Onshape account (My account, API keys) with the rights to read and write documents. Never put keys in a file of this project. One run should cost about 13 of the 2,500 calls a year, however many parts there are (CALCULATED from the script, still to be run). **This part is still to be run.** Interface points in Onshape are checked against real corners and hole centers, because loose points may not survive the import. Descriptions, materials and the other part properties are not carried to Onshape yet.
