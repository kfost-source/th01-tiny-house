# Wind over the nose: input file for a flow simulation

**Question:** how hard does the air pull on the roof panels, the skylight and the walls beside the nose, on the road and when parked? DEC-044 stands on a building's 1.7; nobody has measured a trailer like this.

**State: ready to run, still to be run.** In the cloud only a trial was made: OpenFOAM 2412, 132,000 cells, 20 steps, to see that every step starts and that the result can be read. **Its numbers mean nothing.**

## Run it on the project's computer

```text
python sim/nose-wind/case.py ahead              writes _scratch/nose-wind/ahead
cd _scratch/nose-wind/ahead
blockMesh
surfaceFeatureExtract
snappyHexMesh -overwrite                        one core
checkMesh                                       must end with "Mesh OK"
decomposePar                                    8 parts; change system/decomposeParDict for fewer cores
mpiexec -n 8 potentialFoam -parallel
mpiexec -n 8 simpleFoam -parallel
cd ../../..
python sim/nose-wind/case.py ahead --read       pull on each panel and the skylight
```

Write the case anew before meshing again: old fields no longer fit.

| Run | What | Order |
| --- | --- | --- |
| `ahead` | SAF-08: 49.2 m/s from the front, pickup 1.0 m ahead | 1 |
| `ahead-fine` | the same on a finer grid: results must stay within 10% | 2 |
| `parked-side`, `parked-corner` | 45 m/s from the sun side and at 45 degrees, no truck | 3 |
| `gust-from-side` | 55 mph with 20 m/s across | 4 |
| `ahead-round` | nose with an added 300 mm rounded cap | 5 |

Size: `ahead` has 3.6 million cells; meshing took 10 minutes on one core here, and the mesh check ended with "Mesh OK" and no failed check. The solving time is still unknown: plan with several hours on 8 cores (ASSUMED).

## Hand estimate, to be compared

- A flat face that meets the wind throws it over the roof's sharp front edge. The flow comes back to the roof after 0.6 to 1.5 times the face's height, and up to there the mean pull is 0.9 to 1.3 of the gust's pressure ([Akon and Kopp 2016](https://research.birmingham.ac.uk/files/94163103/Akon_Kopp_Mean_pressure_distributions_and_reattachment_lengths_Journal_of_Wind_Engineering_and_Industrial_Aerodynamics_2016.pdf), houses in a wind tunnel, SOURCED).
- Our raised part is 1.81 m high, open below, partly behind the cab. Counting half to all of that height: **0.5 to 2.7 m of strong pull** (CALCULATED).
- **So expect, mean: the two front panels -0.8 to -1.3; the second pair -0.2 to -0.6; the skylight, 4.2 m back, -0.1 to -0.3.**
- With wind across the house the long roof edge does the same: the skylight, 0.23 m from the sun-side edge, then lies in the strong strip, -0.9 to -1.3.
- A rounded nose of 300 mm should halve the front pull or better (ASSUMED).

## How to use the result

- It is the **outer** pull, a mean over time. The gap under a panel has its own pressure, which this model leaves out. Peaks right behind the edge are higher than any steady run shows.
- **Alarm: a mean pull of 1.0 or more on the hardest 150 mm strip.** Short peaks near a sharp edge are commonly 1.5 to 2 times the mean (judgement), so such a strip has already used up DEC-044's 1.7. Our own estimate, 0.8 to 1.3, lies right there: **expect the front panels to need the upper case, or a rounded nose.**
- **No result of this steady run can prove the 1.7** or be used to take strips out. That needs a time-dependent run or a wind tunnel. This kind of model is weak where the air breaks away.
- Not in the model: wheels, legs, panels, curb, outdoor units, tow frame, ups and downs of the wind. Pickup and its place ASSUMED. The house is `gooseneck-7400.yaml` of `gate2/interior-short`, a first version.
