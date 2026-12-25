# Controls version 1, kept for the digital twin

The twin joins the control program line by line. **All its published results were made with version 1 of the controls.** Version 2 (`software/control/`, `sim/controls/`) changed most of the lines the twin holds on to: alarms end only by a person, no diesel heater, sleeping limits, more stop relays.

So the twin still runs version 1, from here: `logic_1.py`, `settings.yaml` and `house_1.py`, as they were at commit 677c5636. **Nobody should build or load this version.** Shared numbers are still read from `params/th01.yaml`.

**Open:** join the twin to version 2 and run everything again. Until then no result of the twin says anything about version 2.
