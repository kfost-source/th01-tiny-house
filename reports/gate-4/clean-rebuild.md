# Can a stranger rebuild this from GitHub? (VT-25, SYS-018)

2026-12-25.

**Result: now yes on a clean Linux machine, for everything the rebuild command covers. Before today it was no.** SYS-018 is still not met: it asks for a person outside the team, and for a release, and there is none.

| | Before: `main` at 1275b2c, following the README | After: commit 3879dcb |
| --- | --- | --- |
| Machine | Fresh cloud container, Python 3.12 | GitHub's own Ubuntu 26.04 machine, Python 3.12.16, nothing of ours on it |
| Steps passed | 10 of 22 (one more not noted) | **22 of 22** |
| Time | 93 s | 88 s, and about 90 s to install |
| Log | Not kept | [run 51698308170](https://github.com/kfost-source/th01-tiny-house/actions/runs/51698308170) |

**What was wrong:** the README did not name build123d, matplotlib, scipy, FreeCAD or Blender, so ten steps failed (scipy had been added by hand). In the container the weather step failed too, but only because that container may not reach NASA. GitHub's machine fetched the weather by itself.

**What was changed:** [requirements.txt](../../requirements.txt) with exact versions; the README's rebuild section; a script line that uses stored weather if there is any; and [a workflow](../../.github/workflows/clean-rebuild.yml) that repeats this test whenever the package list, the rebuild script or the weather changes, or by hand.

Tools on the clean machine: FreeCAD 26.3 (`FreeCAD_26.3-Linux-x86_64.AppImage`, SHA-256 `e2028091...6c39b2`) and Blender 5.3.1 (`32949925...c182fe`), straight from their makers.

## Result lines of the clean run

```
parameters     pass   159 parameters checked, 0 errors
tests          pass   19 passed in 1.26s
mass roll-up   pass   frame checked in detail for 4536 kg, less 10%: NOT ENOUGH for 5175 kg, a frame for
power          pass   | Rack | 8 | 8.0 |
power tests    pass   15 passed in 0.18s
layout         pass   layout B front bath: pass
space model    pass   clashes: none
layout tests   pass   19 passed in 39.66s
frame loads    pass   aluminium 10 in channel, 6.1 lb/ft   S 269 cm3, 9.0 kg/m, 1 g 31 N/mm2, 3 g safety
frame mass     pass      frame with coupler and jacks 544 / 642 / 774 kg (budget 420); running gear 311 
frame 3D       pass   bars under the asked safety of 1.5: 0
chassis model  pass   clashes, axles back, wheels up: running gear and exhaust: none
frame joints   pass   joints under the asked safety: 0
chassis tests  pass   10 passed in 46.19s
budgets        pass   Atlanta             19.88                  17.95            7.14              1.31
CAD route rules pass   55 passed in 11.15s
CAD route test parts pass   time: FreeCAD 4 s, all 15 s
CAD equipment  pass   time: FreeCAD 3 s, all 13 s
CAD joints     pass   time: FreeCAD 9 s, all 18 s
CAD equipment weights pass   all four |  |  |  |  |  | 70.6 | 73.5
CAD equipment rules pass   16 passed in 7.50s
requirements   pass   Total execution time ........................................ 4.40s
```

A second run of the workflow also passed every other test in the repository: **231 passed, 15 skipped** ([run 51699026368](https://github.com/kfost-source/th01-tiny-house/actions/runs/51699026368)). In that run the rebuild itself was skipped, because Blender's download server refused the file; the download now tries again up to five times.

@@FINAL@@

"Pass" for the mass roll-up means that the script ran. **It still says that no frame has been checked for the present weight.**

## What this does not show

- **Windows.** The project is made on Windows, the clean run was Linux. Nobody has tried a clean Windows computer.
- **An outsider.** The workflow was written by the team. A person who only has the README may still get stuck.
- **"Every file opens."** CAD files were built and compared, not each opened by hand. Onshape was not run.
- **Work on open branches.** Controls, sway, shell, fire, water drawing and others are not in `main`, so nobody can rebuild them from there yet. When they merge, their packages belong in `requirements.txt`.
- **The dosing machine's tests** need a copy of that machine's own project and are skipped without it.
- **Weather offline.** No copy is stored; [data/weather](../../data/weather/README.md) says where it comes from and how to add one. If NASA changes past values, budgets may shift a little.
- After a rebuild `chassis/frame3d.txt` and some drawings differ from the stored ones in Git; the numbers were not compared one by one.

**Next:** repeat on the release candidate, then ask one outsider with Windows to try with only the README (needs the owner's yes, because it means contacting someone).
