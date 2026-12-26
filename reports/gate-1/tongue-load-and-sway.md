# Tongue load, axle place and sway: first model

Gate 1, job 5. Status: Concept. 2026-12-24. Not a safety approval: a trailer engineer must review hitch, axles and brakes.

## 1. Question

Where do the axles go, does the tongue load stay in its limits for three water and cargo cases, and does the house stop swinging after a disturbance at 105 km/h? Serves SYS-001, gap C-12, tests VT-01 and VT-05.

## 2. Answer

- **The baseline layout fails the sway test at 105 km/h (65 mph) and passes at 88 km/h (55 mph).** Loaded as planned, 10.5% of the swing is left after three cycles at 105, and 2.1% at 88 (SIMULATED). The limit is 5%.
- **A tongue 0.3 m longer helps a lot but leaves little margin at 105.** The planned load then leaves 3.5% at 105, but 10% of the cargo at the rear wall already leaves 5.1%. At 88 all but the grossly wrong loads leave 1.4% or less (SIMULATED).
- **The length is settled.** The owner accepted 8.6 m overall. Ball to rear wall is 8.5 m, which leaves 100 mm in total for the coupler and the rear lights (ASSUMED enough, to be checked on the chosen parts).
- **With uncertain inputs, 105 km/h is still to be proven.** Over the guessed input ranges, 71% of combinations meet the limit at 105 with the longer tongue and the planned load, and 99% at 88 (CALCULATED, share of guesses, not a probability). Plan for 88 km/h until tyres and the finished house are measured.
- **Put the axle centre where the loaded tongue is 11.8%**: 5.32 m behind the ball now, 5.65 m with the longer tongue (CALCULATED, ±0.17 m for a balance point that is off by 0.15 m).
- **All cargo at the rear wall is dangerous.** The tongue falls to 8.0%, and at 105 km/h the swing grows until wheels lift (SIMULATED). The longer tongue does not cure this. Towing must be blocked when the measured tongue load is too low: under 11% on the baseline, under 10% with the longer tongue and 88 km/h.
- **A Tesla Cybertruck limits the house to about 9,320 lb** at 11.8%, because its tongue limit is 1,100 lb (SOURCED). At the 10,000 lb cap even 11% uses all of it.

![Swing after a lane change, and tongue load by case](../../sim/towing/results/tongue-and-sway.png)

## 3. Inputs

Masses, sizes and limits come from `params/th01.yaml` revision 1. All places, tyre, truck and wind values are ASSUMED, in `sim/towing/inputs.yaml`. No layout exists yet, so the balance point (4.69 m behind the ball, 1.49 m above the road) is a proposal.

| Input that matters most | Central | Range tried | Who confirms |
| --- | --- | --- | --- |
| Trailer tyre side stiffness, per unit of load | 5.7 /rad (0.10 per degree) | 4.5 to 8.0 | Tyre maker data |
| Yaw inertia of the loaded house | 14,900 kg m² | 0.9 to 1.25 times | CAD mass roll-up, then test |
| Where side wind acts | 40% of body length | 25 to 50% | OpenFOAM, VT-06 |
| Truck | 3,250 kg with two people, 3.45 m wheelbase | to 4,100 kg, 3.70 m | Owner manuals |

| Truck | Tongue limit | Label |
| --- | --- | --- |
| Tesla Cybertruck, standard wheels listed for 11,000 lb | 1,100 lb, and "approximately 10%" of trailer weight advised | SOURCED: [owner's manual](https://www.tesla.cn/ownersmanual/cybertruck/en_ca/GUID-B698C17B-0CCC-4376-9257-2E9118AE1E1C.html), Canada edition; the US page refused access |
| Tesla Cybertruck Long Range | 750 lb, 7,500 lb trailer: cannot tow this house | SOURCED: same page |
| Rivian R1T | 1,100 to 1,155 lb, with a weight-distributing hitch above 5,000 lb | Unconfirmed, third-party pages disagree |
| Silverado EV, Sierra EV | 1,250 lb on the 12,500 lb versions | Unconfirmed, [third-party page](https://towingspecs.com/compare/chevrolet-silverado-ev-vs-gmc-sierra-ev/towing/) |

## 4. Method

1. `loads.py` adds up masses and moments for each case.
2. Hand estimate: the ball held still, the house swinging on its tyres.
3. `linear.py`: flat truck and trailer model, solved for its damping. Used for sweeps.
4. `chrono_sway.py`: 3D model in Project Chrono 10.0.0 with springs, roll, load transfer and tyres that saturate. Disturbances: a sudden lane change (0.38 g at the truck), a 12 m/s side gust, a passing truck.

Pass limit, set before the first run: no more than 5% of the first free swing left after three cycles (damping ratio 0.157 or more). The brief says "dies out within three cycles"; 5% is our reading.

Run it: load the toolset, then `python sim/towing/run_all.py` (about 40 seconds).

## 5. Results

Baseline geometry, axle at 5.32 m. "Left" is the share of the swing after three cycles, following the lane change.

| Case | Mass | Tongue | Share | Left at 105 | Left at 88 | Tongue | Sway at 105 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A. 100 kg water, 270 kg cargo in place | 4,030 kg | 1,048 lb | 11.8% | 10.5% | 2.1% | pass | **fail** |
| B. No water, no cargo | 3,660 kg | 969 lb | 12.0% | 13.2% | 2.6% | at the 12% limit | **fail** |
| C. All tanks full (not allowed on the road) | 4,440 kg | 1,024 lb | 10.5% | 16.7% | 3.0% | pass as upset | **fail** |
| E. Fresh tank used up, others full (not allowed) | 4,240 kg | 981 lb | 10.5% | 23.0% | 3.9% | pass as upset | **fail** |
| U1. 10% of the cargo at the rear wall | 4,030 kg | 1,015 lb | 11.4% | 15.4% | 2.9% | pass | **fail** |
| U2. All cargo at the rear wall | 4,030 kg | 713 lb | 8.0% | grows | 52% | **fail** | **fail at both speeds** |
| U3. All cargo at the front wall | 4,030 kg | 1,373 lb | 15.5% | 2.5% | 0.6% | **fail**, above every truck limit found | pass |
| U4. All cargo at the rear, tanks full | 4,440 kg | 689 lb | 7.0% | grows | 82% | **fail** | **fail at both speeds** |

**Ways to get 105 km/h back.** Highest speed in km/h that still meets the limit, central values (CALCULATED):

| Option | A | B | U1 | U2 | Cost |
| --- | --- | --- | --- | --- | --- |
| Baseline | 101 | 99 | 97 | 76 | Lower speed limit |
| **Tongue 0.3 m longer (chosen)** | 112 | 110 | 108 | 83 | Overall length 8.6 m, 10 kg (ASSUMED) |
| Tyres 25% stiffer | 115 | 113 | 111 | 85 | Needs tyre data that we do not have |
| Tongue share 13% | 111 | 108 | 107 | 82 | 1,155 lb: over the Cybertruck limit |
| Longer tongue and stiffer tyres | 129 | 126 | 124 | 93 | Both of the above |

These speeds come from the flat model at small swings. The 3D lane change is harder, so U1 with the longer tongue just misses at 105.

**With the longer tongue,** swing left after the lane change (SIMULATED):

| Case | Tongue | Left at 105 | Left at 88 |
| --- | --- | --- | --- |
| A | 1,051 lb | 3.5% | 0.7% |
| B | 972 lb | 4.6% | 1.0% |
| C | 1,032 lb | **5.3%** | 1.1% |
| E | 990 lb | **7.1%** | 1.4% |
| U1 | 1,019 lb | **5.1%** | 1.0% |
| U2 | 735 lb | **grows** | **15.0%** |
| U3 | 1,357 lb | 0.8% | 0.2% |
| U4 | 716 lb | **grows** | **20.2%** |

Bold is a fail.

**Water**

- Keep the tanks centred over the axles. Emptying and filling them then moves the tongue only between 11.9% and 10.5%. Tanks at the front give 10.4 to 15.8%, at the rear 12.8 to 7.0% (CALCULATED).
- Water swings sideways at 0.2 to 1.4 Hz and the house at about 0.5 Hz. The 100 kg travel water adds almost nothing in cells up to 0.8 m wide. In half-full tanks 1.2 m wide the swing left rises from about 15% to as much as 48% (SIMULATED). Rule: no free water surface wider than 0.6 m across the house.

**Cargo**

- About 57 kg may move from its planned place to the rear wall before the tongue drops under 11%, and 129 kg before it drops under 10% (CALCULATED).
- Loads that the tongue check would just let through, at 88 km/h (SIMULATED): baseline at 11% leaves 4.1%, baseline at 10% leaves **9.0% (fail)**, longer tongue at 10% leaves 3.6%. So 10% is an acceptable gate only with the longer tongue and 88 km/h.
- One centimetre of balance-point error moves the tongue share by 0.19 points. Make the axle mount adjustable by ±200 mm until the house is weighed.

**Braking**

- If only the truck slows, as with regenerative braking, the house pushes on the ball. Damping for case A at 0.2 g (0.157 needed; CALCULATED, flat model, indicative): baseline 0.074 at 105 and 0.168 at 88, longer tongue 0.119 at 105 and 0.215 at 88. This is the strongest reason for 88 km/h. The trailer brakes must work together with regenerative braking.

**Narrower body.** At the 2,420 mm width proposed in DEC-004, with the same mass: tongue loads do not change, and case A leaves 9.0% at 105 and 1.9% at 88. The least loaded wheel in the lane change keeps 32% of its load instead of 35%. No obstacle to that decision.

**Heavier shell.** The wall core study expects 986 kg (904 to 1,110) instead of the 930 kg budget. The conclusions hold (SIMULATED, `sim/towing/shell_mass.py`). At 986 kg the planned load leaves 11.4% at 105 and 2.2% at 88, or 3.8% and 0.8% with the longer tongue. The axle place moves by under 1 cm. The tongue load rises to 1,066 lb, 34 lb under the Cybertruck limit, and at 1,110 kg to 1,098 lb, with no room left.

**Full-size dosing machine.** The owner chose the current machine, 162.5 kg empty (SOURCED). The results above do not include it: they use the 260 kg garden budget. With the machine, a 155 kg garden, a 316 kg battery and the 986 kg shell, and the longer tongue (SIMULATED, `sim/towing/dosing_machine.py`):

| Machine stands | Left at 105, planned load | Left at 105, 10% of cargo at the rear | Left at 88, both |
| --- | --- | --- | --- |
| At the front, 2.4 m behind the old ball place | **6.3%** | **9.1%** | 1.4 to 1.9% |
| **Over the axles, 5.3 m** | 3.0% | 4.3% | 0.6 to 0.9% |
| At the rear, 7.4 m | 4.5% | **6.3%** | 0.9 to 1.2% |

- Put it over the axles. Travel with it empty: left full it adds 59 kg, and near the front that lifts the tongue load to 1,154 lb.
- Ready-to-tow mass becomes 4,180 kg, a margin of 7.9% to the cap. That is under the 10% rule for this stage (CALCULATED).
- Tongue load is 1,087 lb, 13 lb under the Cybertruck limit. Its fixings and road shock are not covered here: ICD-01 found no fixed mounts.

**Current best estimate: body 2,420 mm wide.** The owner accepted that width (DEC-004), and the wall core study gives a 956 kg shell for it. Same machine, garden and battery, longer tongue, wheels moved inward with the body (SIMULATED):

| Machine stands | Left at 105, planned load | Left at 105, 10% of cargo at the rear | Left at 88, both |
| --- | --- | --- | --- |
| At the front | **5.2%** | **7.6%** | 1.2 to 1.6% |
| **Over the axles** | 2.5% | 3.6% | 0.5 to 0.8% |
| At the rear | 3.8% | **5.3%** | 0.8 to 1.0% |

- Ready to tow 4,150 kg (9,149 lb), margin 8.5%: still about 68 kg short of the 10% rule (CALCULATED). Tongue load 1,079 lb.
- Without the longer tongue, the planned load still fails at 105 (7.5%) and passes at 88 (1.6%).
- The narrower wheel track costs some side grip in reserve: the least loaded wheel keeps 38% of its load in the lane change, against 41% at 2,550 mm.
- This rerun and the 2,550 mm one above were not independently reviewed.
- **Combined numbers (`params/th01.yaml` revision 3, solar 200 kg):** 4,110 kg ready to tow, margin 9.4%, tongue load 1,069 lb. The machine over the axles leaves 2.5% at 105 and 0.6% at 88. This is what `results/dosing_machine.txt` now shows; the tables above were made with 240 kg of solar.

## 6. Checks, including the ones that failed

- **Published case:** critical speed 34.1 m/s in [Vizi and others, IEEE IV 2026](https://doi.org/10.1109/IV66570.2026.11623936), a car with a 985 kg trailer. Flat model 34.75, Chrono 34.20. Within 2%.
- **Hand estimate:** damping 0.291 with a truck that cannot move. The flat model gives the same 0.291 in that case and 0.139 with the real truck. The hand formula flatters the house by a factor of two, because the truck also moves; tyre lag and air force count too.
- **Chrono against the flat model:** within 0.02 in all eight cases. Halving the timestep changes the peak angle by 0.06%.
- **Independent review:** found two errors that had made our first result a pass. The 3D model measured tyre slip at the wrong height, which added false damping, and the shell's yaw inertia was too low. Both are fixed, a test guards the first, and the reviewer's own equations matched the flat model in all seven cases of that version. The reviewer also asked for the braking, tank depth and "fresh tank used up" cases above. A second look confirmed the fixes and led to a more honest longer tongue (the frame grows, 10 kg added), the tongue gate check and the length warning. The final rerun after that second look still needs a second review; its longer-tongue results lie between the two versions the reviewer ran.

## 7. What this does not cover

- **Makes the real house better than shown:** stability control, a sway-damping hitch, a driver who slows down.
- **Makes it worse:** wet road, ruts, worn or soft tyres, downhill speed, a side wind steadier than one gust, truck-only braking in 3D.
- **Either way:** weight-distributing hitch, unequal axle loads, frame twist, real tyre curves.
- Once wheels lift, in U2 and U4, the size of the swing is not reliable. On the baseline it grows after a hard lane change, a gust and a passing truck. With uncertain inputs varied, 35% of combinations grow for U2 even from a tiny disturbance.

## 8. Next

| Action | Owner role |
| --- | --- |
| Choose a coupler and rear lights that fit in the 100 mm left of the 8.6 m overall length | Chassis |
| Get side-stiffness data for the chosen trailer tyre | Chassis |
| Repeat with the real layout and CAD masses | Chassis, CAD |
| Read the Rivian and GM owner manuals, trim by trim | Chassis |
| Add to requirements: no towing under the tongue gate or over the truck's tongue limit; brakes with regeneration; water cells up to 0.6 m | Systems, safety |
| Change the VT-01 upset ceiling: 15% is 1,333 lb at 4,030 kg, more than any truck limit found | Systems |
