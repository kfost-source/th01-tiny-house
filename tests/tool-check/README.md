# Tool check, 2026-12-24

**Question:** does each engineering program on the project computer give a right answer, not just start?
**Answer:** 45 of 49 checks pass. Four programs are only shown to start: **eLamX2, Smokeview, CONTAM and EMHASS**. Do not rely on those four until each has solved a known example. Results are in [results.md](results.md). The raw log is kept off this repository, because it shows the layout of a private computer. Running the script makes a new one.

31 checks compare with a hand calculation or published value. 14 do a real job without a numeric reference.

## What went wrong on the way

The first run had 6 failures. Two were faults in the shared tool setup, four were faults in our checks.

| Tool | First result | Cause | What we did |
| --- | --- | --- | --- |
| CalculiX | Would not start | The shared loader leaves out the folder that holds `libarpack.dll` | Added the folder inside our check only. **The shared loader still needs the fix** |
| OpenCourant | Engine would not start | It picks up another tool's copy of an Intel library | Put its own libraries first inside our check only. **The shared loader still needs the fix** |
| OpenCourant | Force of 0.18 N instead of 5,075 N | The record holds impulse, not force | Use the slope: 5,077 N |
| FMPy | 0.5% off exp(-1) | The exported model steps with explicit Euler | Compare with 0.99^100, which is what that method must give |
| Renode | Script still to be found | It cannot open a file whose path has spaces | Pass the commands directly |
| Bonsai, CONTAM | No result | Our check did not enable the add-on, and looked for the wrong text | Corrected |

**Also noted:** the Radiance inside OpenStudio is an NREL build from 2016. It gives the exact answer for a uniform sky, but newer daylight methods may be missing.

## Run it again

Load the toolset, set `ENGINEERING_TOOLS` to its `TOOLS.json`, then `python tests/tool-check/check_tools.py`, or name single cases. The full run takes several minutes.
