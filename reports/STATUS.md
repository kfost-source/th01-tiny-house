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

## Conditions for Gate 1

1. Owner answers DEC-002 (dosing machine).
2. Owner agrees with the restated brief in `reports/gate-0/restated-brief-and-gaps.md`.
3. Owner confirms the license table before the first tagged release.

## Next

Crop optimizer, daylight study and roof plan together, see `reports/gate-1-plan.md`.
