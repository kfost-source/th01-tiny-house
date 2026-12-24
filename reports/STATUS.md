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

1. Done: the owner chose the current dosing machine (DEC-002).
2. Owner agrees with the restated brief in `reports/gate-0/restated-brief-and-gaps.md`.
3. Owner confirms the license table before the first tagged release.

## Next

The moisture, heat and water model (job 2 in `reports/gate-1-plan.md`), using the results below.

## Gate 1, jobs 1a to 1c: crops, daylight, roof (2026-12-24)

- **Daylight:** passes, 94 to 96% of daytime hours against 50%. Plants get much less sun than Gate 0 assumed.
- **Width:** all three studies use the owner's 2,420 mm body (DEC-004, on its own branch until merged).
- **Roof:** 2.15 kW and the brief's 2 m² skylight. The owner chose to keep the skylight and upgrade the panels later (DEC-006), so mounts, cables and solar controllers must allow for better panels. 5.6 kW in total with eight ground panels, 200 kg. The strip skylight chosen first does not work at this width.
- **Crops:** SYS-014 is not met on 6 m². At most about 660 g/day expected, against 800. About 8 m² could reach it in good, dry months. Humid summers and cloudy winters fall far below.
- **Water:** in dry air the plants' water is lost with the ventilation, so a 200 L fill lasts about 2.7 days. Job 2 must solve this.
- **Dosing machine:** the owner keeps the current one. The mass margin is about 8% by hand sum with the wall study's shell (DEC-002), under the 10% owed at the preliminary design gate. The mass check still shows 9.9%, because the shell, battery and solar lines in the shared file hold their first budgets. A missed margin no longer stops the rebuild at Concept stage; passing the 10,000 lb cap still does.
- **Safety:** the parked house needs ground tie-downs. By hand sum it could tip at about 30 m/s when empty.
- **Files:** `reports/gate-1/`, `garden/`, `sim/daylight/`, `sim/roof/`. Checked by a separate reviewer, 11 findings, then again after the corrections, 12 findings. All acted on or stated in the reports.
- **Unproven:** every yield, care time and layout dimension.
