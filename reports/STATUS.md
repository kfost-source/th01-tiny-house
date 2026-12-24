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

## Gate 1, job 5: tongue load and sway (2026-12-24)

- **Result:** the baseline layout fails the sway test at 105 km/h and passes at 88 km/h. A tongue 0.3 m longer passes at 105 for the planned load with little margin, and comfortably at 88. Design towing speed is 88 km/h for now. All cargo at the rear wall makes the swing grow at 105.
- **Files:** `reports/gate-1/tongue-load-and-sway.md`, `sim/towing/`, `decisions/DEC-012.md`, `tests/test_towing.py`.
- **Full-size dosing machine (owner's choice):** place it over the axles. At 2,420 mm body width with the 956 kg shell the mass margin is 8.5%, under the 10% rule.
- **Unproven:** every place, tyre and truck value is assumed. With them varied, 105 km/h does not hold reliably.
- **Next:** settle the 8.5 m overall length, which the longer tongue passes slightly; then set `body_front_x` to 1,800 mm after the running studies are merged; tyre data; repeat with the real layout.
