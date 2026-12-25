# Material of others

What is listed here is outside the project's own [licenses](LICENSES/README.md).

| What | Where | Whose, and terms |
| --- | --- | --- |
| Hourly weather for five cities, 2023 to 2025 | [data/weather/](data/weather/README.md) | NASA Langley Research Center, POWER Project; listed as CC BY 4.0. Short gaps filled, kPa turned into Pa, zipped. The credit NASA asks for stands in that folder |
| Food values | `garden/nutrients_usda.csv`; `garden/dry_store.csv`, read from websites that copy USDA's data | U.S. Department of Agriculture, Agricultural Research Service, [FoodData Central](https://fdc.nal.usda.gov/); public domain, CC0 1.0. The column of daily amounts in the second file is ours |
| Facts about the Nutrient Dosing Machine, a separate project of the same owner | `interfaces/`, `sim/interfaces/` | [Its repository](https://github.com/kfost-source/nutrient-dosing-machine): design CERN-OHL-P 2.0, programs MIT, texts and pictures CC BY 4.0, one symbol file CC BY-SA 4.0. No file of it is copied here; `sim/interfaces/dosing_cases.cpp` is built against a clone |
| License texts | [LICENSES/](LICENSES/) | CERN, the Free Software Foundation and Creative Commons; unchanged |

**Programs and packages** are used here; their copies stay with their makers. Names and versions: `requirements.txt` and `tools/toolset.lock.json`. Each has its own license.

**Brand and product names** in the parts list and the reports belong to their owners. Naming them says nothing about whether they know or support this project. Prices and sizes are single facts, with a link to the source.

**Left out on purpose:** makers' drawings, 3D models, photos and data sheets, and the texts of standards. We link to them. If you find something that should be left out, please open an issue.

## The Onshape copy

From version 1.0.0 on there will be a public copy of the CAD model in a free Onshape account ([DEC-051](decisions/DEC-051.md)). Its [terms](https://www.onshape.com/legal/terms-of-use) give every reader wider rights than our license. The model is the same in FreeCAD, Blender and Onshape, so what is barred from there is in none of them: makers' models, library parts, work of contributors whose yes is still missing, and, until the owner has confirmed whose they are, the detailed parts of the Nutrient Dosing Machine. Our own simplified drawings stand for bought parts. See [NOTICE.md](NOTICE.md) and the [list](reports/gate-4/release-licenses.md#the-onshape-copy-for-version-100). **There is no Onshape copy before that version.**
