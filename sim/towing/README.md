# Towing study (VT-01 and VT-05, first model)

Question, answer and limits: [report](../../reports/gate-1/tongue-load-and-sway.md). Result: **fail at 105 km/h, pass at 88 km/h** for the planned load in the baseline layout.

- `inputs.yaml`: assumed places, tyres, truck, wind and the pass limits. Shared numbers come from `params/th01.yaml`.
- `loads.py`: mass, balance point, tongue load, yaw inertia.
- `linear.py`: flat model, hand formula and the published check case.
- `chrono_sway.py`: 3D model, needs the Python that holds PyChrono 10.0.0.
- `run_all.py`: runs everything and writes `results/` (log, numbers, figure).
- `gooseneck.yaml`, `gooseneck.py`, `gooseneck_gate.py`: the gooseneck house at up to 12,500 lb, [report](../../reports/gate-1/gooseneck-sway.md). They use the live shared numbers.

Load the toolset, then `python sim/towing/run_all.py`. The report's baseline tables need `TH01_PARAMS` set to `reports/gate-0/params-gate0.yaml`; `dosing_machine.py` uses the live file.
