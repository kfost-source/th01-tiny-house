| Tool | Check | Kind of proof | Expected | Got | Verdict |
| --- | --- | --- | --- | --- | --- |
| build123d | Volume of a 100x60x20 mm plate with a 20 mm hole, mm3 | known-answer | 113717 | 113717 | PASS |
| FreeCAD | Same plate built in FreeCAD, exported and re-read as STEP, mm3 | known-answer | 113717 | 113717 | PASS |
| Gmsh | Volume of a tetrahedral mesh of a 2x3x4 box | known-answer | 24 | 24 | PASS |
| Blender | Volume of a closed mesh cube, edge 2 | known-answer | 8 | 8 | PASS |
| Bonsai for Blender | Add-on loads and can create an IFC project (1 = yes) | function | 1 | 1 | PASS |
| IfcOpenShell | Write an IFC4 file with one wall and read it back | function | 1 | 1 | PASS |
| CloudCompare | Mean distance of points lying 0.5 above a flat 20x20 plate | known-answer | 0.5 | 0.5 | PASS |
| CalculiX | Tip deflection of a steel cantilever 100x10x10 mm under 100 N, against F L3/3EI + shear, mm | known-answer | 0.191962 | 0.190307 | PASS |
| Code_Aster | Bundled training case forma01a, which checks itself against reference values (failed checks) | known-answer | 0 | 0 | PASS |
| Elmer | Mid-plane temperature of a slab held at 0 and 100 C | known-answer | 50 | 50 | PASS |
| OpenCourant | Rigid-wall force of an elastic bar hitting at 5 m/s, against rho c v A, N | known-answer | 5075.22 | 5077.41 | PASS |
| eLamX2 | Program file is present and the bundled Java starts (1 = yes) | starts-only | 1 | 1 | STARTS ONLY |
| Project Chrono | Free fall of a body for 1 s, m | known-answer | 4.905 | 4.90991 | PASS |
| OpenFOAM | Lid-driven cavity at Re 100, lowest speed on the center line, against Ghia 1982 (-0.2109) | known-answer | -0.2109 | -0.210114 | PASS |
| Microsoft MPI | Same cavity on 4 cores, against Ghia 1982 | known-answer | -0.2109 | -0.210114 | PASS |
| Fire Dynamics Simulator | Heat released by a 50 kW burner, average of 10 to 20 s, kW | known-answer | 50 | 50.0059 | PASS |
| Smokeview | Reports its version (1 = yes) | starts-only | 1 | 1 | STARTS ONLY |
| CONTAM solver | Starts and shows its help (1 = yes) | starts-only | 1 | 1 | STARTS ONLY |
| OpenStudio with EnergyPlus | Bundled example office runs a full year; severe errors reported | function | 0 | 0 | PASS |
| Radiance | Irradiance under a uniform sky of radiance 1 (pi) | known-answer | 3.14159 | 3.14159 | PASS |
| pyradiance | Same uniform sky through the Python version | known-answer | 3.14159 | 3.14159 | PASS |
| Honeybee (energy and radiance) | Room 6.7x2.55x2.4 m: volume, m3, plus both file translators run | known-answer | 41.004 | 41.004 | PASS |
| OpenModelica | x' = -x from 1, value at t = 1 | known-answer | 0.367879 | 0.367879 | PASS |
| Modelica Buildings library | Library loads and one example simulates (1 = yes) | function | 1 | 1 | PASS |
| OMPython | Talks to OpenModelica (1 = yes) | function | 2 | 2 | PASS |
| FMPy | Runs a model exported by OpenModelica: 100 explicit Euler steps of x' = -x give 0.99^100 | known-answer | 0.366032 | 0.366032 | PASS |
| pvlib | Sun height at solar noon, equinox, 40 N (90 - 40 deg) | known-answer | 50 | 49.955 | PASS |
| PySAM | 4 kW fixed array near Golden, Colorado, 2013 weather: kWh per kW-year, against 1,550 typical | known-answer | 1550 | 1550.87 | PASS |
| PyBaMM | 5 Ah cell (Chen 2020) at 1C, capacity to 2.5 V, Ah | known-answer | 5 | 4.93849 | PASS |
| WNTR with EPANET | Head loss, 100 m of 100 mm pipe at 10 L/s, C 130 (Hazen-Williams), m | known-answer | 1.90291 | 1.90552 | PASS |
| PHREEQC | pH of pure water in contact with calcite, closed to air (textbook 9.9) | known-answer | 9.9 | 9.90652 | PASS |
| PhreeqPython | Same calcite water through Python | known-answer | 9.9 | 9.90681 | PASS |
| GreenLight | Built-in tomato greenhouse runs one day; indoor air stays between 10 and 35 C (1 = yes) | function | 1 | 1 | PASS |
| Helios | Area of a 2x3 patch and a triangle, m2 | known-answer | 6.5 | 6.5 | PASS |
| PlantCV | Leaf pixels found in a drawn image (circle, radius 60) | known-answer | 11309.7 | 11289 | PASS |
| EMHASS | Command line answers (1 = yes) | starts-only | 1 | 1 | STARTS ONLY |
| OpenMDAO | Lowest point of the standard paraboloid (-27.333) | known-answer | -27.3333 | -27.3333 | PASS |
| SciPy | First Sobol index of the Ishigami function (0.3139) | known-answer | 0.3139 | 0.313982 | PASS |
| StrictDoc | Exports a requirement to a web page that contains its ID (1 = yes) | function | 1 | 1 | PASS |
| WireViz with Graphviz | Draws a two-wire harness as SVG with the wire label (1 = yes) | function | 1 | 1 | PASS |
| GitBuilding | Builds a small guide as a web page (1 = yes) | function | 1 | 1 | PASS |
| JupyterLab | Runs a notebook without a window and gets 42 | function | 42 | 42 | PASS |
| pytest | Finds one passing and one failing test (passed + 10 x failed) | function | 11 | 11 | PASS |
| ParaView | Surface of a finely drawn sphere, radius 1 (4 pi) | known-answer | 12.5664 | 12.5649 | PASS |
| KiCad | Rule check of a small schematic with one loose resistor finds its open pins (at least 2; 1 = yes) | function | 1 | 1 | PASS |
| Renode | Simulated ARM chip runs four instructions: 20 + 22 | known-answer | 42 | 42 | PASS |
| Gitleaks | Finds one planted fake key | known-answer | 1 | 1 | PASS |
| Git and Git LFS | Large-file rule turns a file into a pointer (1 = yes) | function | 1 | 1 | PASS |
| GitHub command line | Is signed in (1 = yes) | function | 1 | 1 | PASS |
