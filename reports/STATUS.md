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

## Gate 1, job 4: legal path (2026-12-24)

- **Result:** build and inspect the house to NFPA 1192, the RV standard. Its legal category, and whether people may live in it, is decided place by place. See `reports/gate-1/legal-path.md`.
- **Decided by the owner:** body width of 2,420 instead of 2,550 mm, now in `params/th01.yaml`, which stays under the federal manufactured-home size test (a housing lawyer should confirm). See `decisions/DEC-004.md`.
- **Unproven:** 7 of 27 rows in `requirements/compliance-matrix.csv` are UNREAD, NFPA 1192 among them. The rest were read as summaries, not word for word. No authority has been asked.
- **Foam walls:** the design basis appears to need no gypsum board, only a tested inside surface. That is not a safety finding: a fire engineer must judge the wall.
- **Next:** read NFPA 1192 (2015 and 2026), then pick an inspector and a first place to park.
