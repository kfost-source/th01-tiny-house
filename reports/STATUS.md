# Status

**2026-12-24. Gate 0 (kickoff). Stage: Concept.** Recommendation: **go with conditions** to Gate 1.

## What changed

First work session. The project folder, parameter file, requirements, budgets check, risk register, hazard list, dosing machine interface sheet, tool checks and Gate 1 plan exist.

## Proven

- 45 of 49 tool checks pass (`tests/tool-check/`).
- The brief's budget sums are right (`reports/gate-0/`). Reviewed by someone other than the author.

## Failed or not proven

- Mass margin with the current dosing machine: 9.3%, and 6.1% with PET foam walls. The rule is 10%.
- 3.4 kW of solar does not fit on the roof: 2.6 to 3.0 kW does.
- The 28 L/day drying limit is too small for humid summers.
- eLamX2, Smokeview, CONTAM and EMHASS are only shown to start.
- The shared tool loader stops CalculiX and OpenCourant from starting. The way round it is in the tool check.
- Every yield, mass and energy figure is still an assumption. Several web figures come from search summaries, not from opened datasheets.

## Gate 1, job 3: wall core and shell mass (2026-12-24)

- **Chosen (DEC-005):** XPS foam walls and floor, PVC foam roof, thin glass-epoxy skins. It meets the heat target on foam sheet values.
- **Shell 956 kg expected, 874 to 1,078 kg,** at the 2,420 mm body width the owner chose (DEC-004), against a 930 kg budget. Margin 8.7% with the current dosing machine (fails the 10% rule), 11.5% with the small one.
- **Unproven:** skin thickness, glue, fatigue, cold bridges. No fire lining is in the mass. The recommended legal path does not appear to need gypsum board; another path would, at 270 to 360 kg. Neither chosen foam has a US flame rating on its sheet.
- **Files:** `sim/wall-core/`. Parameter changes are proposed there, not made.
- **Next:** fire engineer's review, foam flame ratings, skin dent tests, cold-bridge model.

## Conditions for Gate 1

1. Owner answers DEC-002 (dosing machine).
2. Owner agrees with the restated brief in `reports/gate-0/restated-brief-and-gaps.md`.
3. Owner confirms the license table before the first tagged release.

## Next

Crop optimizer, daylight study and roof plan together, see `reports/gate-1-plan.md`.
