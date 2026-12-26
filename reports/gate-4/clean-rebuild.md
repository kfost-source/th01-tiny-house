# Can a stranger rebuild this from GitHub? (VT-25, SYS-018)

2026-12-25.

**Result: now yes on a clean Linux machine, for everything the rebuild command covers. Before today it was no.** SYS-018 is still unmet: it asks for a person outside the team, and for a release, and there is none.

| | Before: `main` at 1275b2c, following the README | After: commit 95709e6, joined with `main` 17aa5fd |
| --- | --- | --- |
| Machine | Fresh cloud container, Python 3.12 | GitHub's own Ubuntu 26.04 machine, Python 3.12.16, nothing of ours on it |
| Steps passed | 10 of 22 (one more not noted) | **25 of 25** (the build plan added three) |
| Time | 93 s | about 2 minutes, and as long again to install |
| Log | Not kept | [run 51702563050](https://github.com/kfost-source/th01-tiny-house/actions/runs/51702563050) |

**What was wrong:** the README did not name build123d, matplotlib, scipy, FreeCAD or Blender, so ten steps failed (scipy had been added by hand). In the container the weather step failed too, but only because that container may not reach NASA. On GitHub's machine the first clean run (commit 3879dcb) fetched the weather by itself and passed too.

**What was changed:** [requirements.txt](../../requirements.txt) with exact versions; the README's rebuild section; a script line that uses stored weather if there is any; and [a workflow](../../.github/workflows/clean-rebuild.yml) that repeats this test whenever the package list, the rebuild script or the weather changes, or by hand.

Tools on the clean machine: FreeCAD 26.3 (`FreeCAD_26.3-Linux-x86_64.AppImage`, SHA-256 `e2028091...6c39b2`) and Blender 5.3.1 (`32949925...c182fe`), straight from their makers.

## Result lines of the clean run

```
parameters     pass   159 parameters checked, 0 errors
tests          pass   19 passed in 1.33s
mass roll-up   pass   frame checked in detail for 4536 kg, less 10%: NOT ENOUGH for 5175 kg, a frame for
power          pass   | Rack | 8 | 8.0 |
power tests    pass   15 passed in 0.26s
layout         pass   layout B front bath: pass
space model    pass   clashes: none
layout tests   pass   19 passed in 35.26s
frame loads    pass   aluminium 10 in channel, 6.1 lb/ft   S 269 cm3, 9.0 kg/m, 1 g 31 N/mm2, 3 g safety
frame mass     pass      frame with coupler and jacks 544 / 642 / 774 kg (budget 420); running gear 311 
frame 3D       pass   bars under the asked safety of 1.5: 0
chassis model  pass   clashes, axles back, wheels up: running gear and exhaust: none
frame joints   pass   joints under the asked safety: 0
chassis tests  pass   10 passed in 45.32s
budgets        pass   Atlanta             19.88                  17.95            7.14              1.31
CAD route rules pass   55 passed in 10.30s
CAD route test parts pass   time: FreeCAD 4 s, all 20 s
CAD equipment  pass   time: FreeCAD 4 s, all 14 s
CAD joints     pass   time: FreeCAD 6 s, all 13 s
CAD equipment weights pass   all four |  |  |  |  |  | 70.6 | 73.5
CAD equipment rules pass   16 passed in 4.13s
requirements   pass   Total execution time ........................................ 4.74s
build plan     pass   build plan: 69 steps, all links good, 18 files up to date
service and set-up pass   service tables up to date
build plan tests pass   16 passed in 4.85s
```

The same run passed every other test in the repository: **343 passed, 6 skipped.** The six need the dosing machine's own project.

**The run before it found a real fault in `main`** ([51700952623](https://github.com/kfost-source/th01-tiny-house/actions/runs/51700952623)): 25 of 25 steps passed on Linux, but 15 tests failed when all tests run together, because two programs are both called `size.py` and one test loaded the wrong one. Each test file passed by itself, so nobody had seen it. Cured in `tests/test_garden_year.py`. `tests/test_names.py` now fails when two files that tests load share a name, and the check on every pull request runs all tests in one go, about 3 minutes instead of a few seconds.

**An earlier run failed** ([51699026368](https://github.com/kfost-source/th01-tiny-house/actions/runs/51699026368)): Blender's download server refused the file, so the rebuild was skipped. The download now tries again up to five times.

"Pass" for the mass roll-up means that the script ran. **It still says that no frame has been checked for the present weight.**

## What this does not show

- **All of it on Windows.** On GitHub's clean Windows machine 22 of 25 steps passed; the three CAD build steps failed because Blender crashed while drawing ([run 51700952623](https://github.com/kfost-source/th01-tiny-house/actions/runs/51700952623)). Its last words before the crash say that OpenGL functions are missing. The same build route has run on the owner's Windows computer (DEC-026), so Windows as such is probably not the cause. **That the missing graphics driver is, is likely but still to be proven:** a trial with software drawing is still to be made. These steps are now marked SKIPPED there, with the reason, and the last line says "NOT a full rebuild".
- **An outsider.** The workflow was written by the team. A person who only has the README may still get stuck.
- **"Every file opens."** CAD files were built and compared, not each opened by hand. Onshape is still to be run.
- **Work on open branches.** Controls, sway, shell, fire, water drawing and others are not in `main`, so nobody can rebuild them from there yet. When they merge, their packages belong in `requirements.txt`.
- **The dosing machine's tests** need a copy of that machine's own project and are skipped without it.
- After a rebuild `chassis/frame3d.txt` and some drawings differ from the stored ones in Git; the numbers are still to be compared one by one.

**Next:** repeat on the release candidate, then ask one outsider with Windows to try with only the README (needs the owner's yes, because it means contacting someone).
