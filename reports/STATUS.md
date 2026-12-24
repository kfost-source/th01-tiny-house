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
- The 28 L/day drying limit is too small for humid summers. Job 2 proposes 36 L/day; the shared file is not changed yet.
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

1. Done: the owner chose the current dosing machine (DEC-002).
2. Owner agrees with the restated brief in `reports/gate-0/restated-brief-and-gaps.md`.
3. Owner confirms the license table before the first tagged release.

## Next

Job 2 is done, see the end of this page. Its follow-ups: weigh plant water in the grow trial, measure how much moisture the interior soaks up, choose real machines, and raise the drying limit in the shared file.

## Gate 1, jobs 1a to 1c: crops, daylight, roof (2026-12-24)

- **Daylight:** passes, 94 to 96% of daytime hours against 50%. Plants get much less sun than Gate 0 assumed.
- **Width:** all three studies use the owner's 2,420 mm body (DEC-004, on its own branch until merged).
- **Roof:** 2.15 kW and the brief's 2 m² skylight. The owner chose to keep the skylight and upgrade the panels later (DEC-006), so mounts, cables and solar controllers must allow for better panels. 5.6 kW in total with eight ground panels, 200 kg. The strip skylight chosen first does not work at this width.
- **Crops:** SYS-014 is not met on 6 m². At most about 660 g/day expected, against 800. About 8 m² could reach it in good, dry months. Humid summers and cloudy winters fall far below.
- **Water:** in dry air the plants' water is lost with the ventilation, so a 200 L fill lasts about 2.7 days. Job 2 below brings it back.
- **Dosing machine:** the owner keeps the current one. The mass margin is about 8% by hand sum with the wall study's shell (DEC-002), under the 10% owed at the preliminary design gate. The mass check still shows 9.9%, because the shell, battery and solar lines in the shared file hold their first budgets. A missed margin no longer stops the rebuild at Concept stage; passing the 10,000 lb cap still does.
- **Safety:** the parked house needs ground tie-downs. By hand sum it could tip at about 30 m/s when empty.
- **Files:** `reports/gate-1/`, `garden/`, `sim/daylight/`, `sim/roof/`. Checked by a separate reviewer, 11 findings, then again after the corrections, 12 findings. All acted on or stated in the reports.
- **Unproven:** every yield, care time and layout dimension.

## Gate 1, job 2: heat, moisture and water (2026-12-24)

- **Choice (DEC-007):** a closed garden, a plain dehumidifier, a mini-split and a damper. It catches about 18 L/day. A 200 L fill lasts 3.3 days, against 2.8 with the brief's way of venting.
- **Humidity (SYS-004):** in the band 95 to 99% of hours in all five cities if the interior stores moisture as assumed. With a third of that storage and the best controls tried, 91 to 98%, so not proven.
- **Electricity limits the garden.** Full growing needs 25 to 30 kWh/day. Atlanta must rest crops all year. Minneapolis and Seattle are short in deep winter even in winter mode.
- **Tanks, no reuse:** the 60 L waste tank fills first, in 2.7 days. It needs about 75 to 80 L.
- **Drying size:** 36 L/day and 2.4 L an hour, with 3.5 kW of cooling at the coil. `moisture.removal_capacity` still says 28, because the crop optimizer reads it.
- **More growing area later:** about 2.5 kWh/day per extra square meter of shelves; its water is nearly all caught.
- **Body width:** results are for 2,420 mm, the width the owner chose (DEC-004, branch `compliance/legal-path`), and for the 2 m² skylight with five roof panels (DEC-006). 2,550 mm gives nearly the same. The shared file on this branch still says 2,550; that change comes with the legal path branch.
- **Safety:** if the cooling fails in July, rooms could reach about 41 °C in Atlanta and 50 °C in Phoenix.
- **Files:** `reports/gate-1/2-moisture-heat-water.md`, `sim/moisture/`, `tests/test_moisture.py`. Branch `gate1/moisture-heat-water`, with `gate1/roof-crop-daylight` (fd8a22e) merged in.
- **Checked:** by a separate reviewer, 12 findings, all acted on or stated; not reviewed again after the corrections. Building part cross-checked in EnergyPlus.
- **Unproven:** plant water use, moisture storage, every machine efficiency, all controls. No physical test.
Crop optimizer, daylight study and roof plan together, see `reports/gate-1-plan.md`.

## Gate 1, job 4: legal path (2026-12-24)

- **Result:** build and inspect the house to NFPA 1192, the RV standard. Its legal category, and whether people may live in it, is decided place by place. See `reports/gate-1/legal-path.md`.
- **Decided by the owner:** body width of 2,420 instead of 2,550 mm, now in `params/th01.yaml`, which stays under the federal manufactured-home size test (a housing lawyer should confirm). See `decisions/DEC-004.md`.
- **Unproven:** 7 of 27 rows in `requirements/compliance-matrix.csv` are UNREAD, NFPA 1192 among them. The rest were read as summaries, not word for word. No authority has been asked.
- **Foam walls:** the design basis appears to need no gypsum board, only a tested inside surface. That is not a safety finding: a fire engineer must judge the wall.
- **Next:** read NFPA 1192 (2015 and 2026), then pick an inspector and a first place to park.
## Gate 1, job 5: tongue load and sway (2026-12-24)

- **Result:** the baseline layout fails the sway test at 105 km/h and passes at 88 km/h. A tongue 0.3 m longer passes at 105 for the planned load with little margin, and comfortably at 88. Design towing speed is 88 km/h for now. All cargo at the rear wall makes the swing grow at 105.
- **Files:** `reports/gate-1/tongue-load-and-sway.md`, `sim/towing/`, `decisions/DEC-012.md`, `tests/test_towing.py`.
- **Full-size dosing machine (owner's choice):** place it over the axles. At 2,420 mm body width with the 956 kg shell the mass margin is 8.5%, under the 10% rule.
- **Unproven:** every place, tyre and truck value is assumed. With them varied, 105 km/h does not hold reliably.
- **Next:** the owner accepted 8.6 m overall length, and `overall_length` and `body_front_x` are set; choose a coupler and lights that fit in the 100 mm left; tyre data; repeat with the real layout.
