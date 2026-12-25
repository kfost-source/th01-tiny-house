# Gooseneck sway, first model (SYS-001, VT-01, VT-05, supports DEC-020)

> **Changed later on 2026-12-24, see `../gate-2/sway-88.md`:** the lowest hitch share is now 18% instead of 17%. The share of varied cases passing at 88 km/h given here (93 to 95% at 17%) is too high: it used the body-roll loss of 105 km/h, and the 3D model left out the weight that shifts when the house leans. All 3D figures here are therefore somewhat too kind. The owner has set 88 km/h (55 mph) as the limit.

**Question.** At up to 12,500 lb (5,670 kg), how do axle place, load on the truck and length affect the sway of a gooseneck house at 88 and 105 km/h, also when it is loaded wrong?

**Answer**
- **The load on the truck decides it.** Planned at 19% of the house's weight, the likely 5,160 kg house passes the sway test at both speeds. In the worst truck and springs tried, 4.8% of the swing is left at 105 km/h and 1.3% at 88. The limit is 5%.
- **17% is a sound lowest share at 88 km/h, on two conditions:** no more than about 100 kg over the truck, and all spare weight on the lower floor. Then at most 4.3% is left.
- **105 km/h is not supported.** 19% only just passes, and 18% and 17% fail. A lowest share near 21% would be needed.
- **A gooseneck with a room over the truck is not steadier by itself.** Moving the ball over the truck's axle helps. The room over the truck spreads the weight out and catches side wind near the front, and that costs more than the ball place gains. The higher share wins it back.
- **Length matters little** once the axles are set for the same share.
- **Design speed stays 88 km/h (55 mph).**

Everything is SIMULATED or CALCULATED from ASSUMED places, tyres and trucks. Everything is still to be measured, and this is not a safety approval.

![Swing left against load on the truck](../../sim/towing/results/gooseneck.png)

## The lowest share, at the numbers of the gooseneck study

Axles set for 19%, then load slid from mid-floor to the rear wall until a scale would read less. Swing left after three cycles, the worst of a sudden lane change, a gust and a passing truck. First number: long bed truck. Second: the worst of a long bed, a short bed, and a short bed with softer trailer springs (1.5 instead of 2.0 Hz). PyChrono; limit 5%, bold is over it.

At **88 km/h**:

| Share | 5,160 kg, 100 kg over the truck | 5,160 kg, 150 kg over the truck | 5,670 kg, 100 kg over, spare weight on the lower floor | 5,670 kg, spare weight over deck and floor |
| --- | --- | --- | --- | --- |
| 19%, as planned | 0.6 to 1.3% | 0.8 to 1.7% | 0.4 to 0.8% | 1.0 to 2.0% |
| 18% | 1.0 to 2.2% | 1.4 to 2.9% | 0.7 to 1.4% | 1.6 to 4.1% |
| 17% | 2.1 to 4.3% | 2.6 to **5.5%** | 1.4 to 2.9% | 3.2 to **6.6%** |
| 16% | 3.1 to **6.7%** | 4.0 to **8.5%** | 2.3 to 4.8% | 4.9 to **10.4%** |

At **105 km/h**:

| Share | 5,160 kg, 100 kg over the truck | 5,160 kg, 150 kg over the truck | 5,670 kg, 100 kg over, spare weight on the lower floor | 5,670 kg, spare weight over deck and floor |
| --- | --- | --- | --- | --- |
| 21% | 0.9 to 1.5% | 1.2 to 2.0% | 0.5 to 0.8% | 1.4 to 2.3% |
| 19%, as planned | 2.6 to 4.8% | 3.5 to **6.5%** | 1.7 to 2.9% | 4.1 to **7.9%** |
| 18% | **5.2 to 9.3%** | **6.6 to 12.7%** | 3.5 to **6.0%** | **7.7 to 15.9%** |
| 17% | **8.1 to 18.3%** | **10.4 to 26.3%** | **5.8 to 11.4%** | **13.1 to 36.1%** |

It takes about 230 kg slid back to lose two points, so nearly all of the 270 kg of cargo at the rear wall.

With tyres, truck, yaw inertia and wind centre varied (256 sets, flat model with the extra damping the big model asks for), 17% at 88 km/h passes in 93% of the sets at 5,160 kg and 95% at the cap, with 100 kg over the truck. The 19% plan passes in 99 to 100%. At 105 km/h the 19% plan passes in 77 to 86%.

## Maps at the cap

Axles set for the share in the first column, spare weight spread over deck and floor (the hard case), ball to rear wall 8.25 m. Swing left at 105 / 88 km/h after a sudden lane change, long bed truck, PyChrono.

| Planned share | Axles behind the ball | As planned | All cargo at the rear wall | All cargo at the rear, tanks full (6,170 kg) |
| --- | --- | --- | --- | --- |
| 12% | 5.10 m | folds / 28.0% | folds / grows | folds / grows |
| 15% | 5.30 m | 38.3% / 6.6% | folds / 16.2% | folds / 19.9% |
| 16% | 5.37 m | 20.5% / 4.2% | 85.6% / 10.0% | grows / 11.6% |
| 18% | 5.51 m | 7.0% / 1.6% | 19.6% / 3.8% | 21.5% / 4.0% |
| 20% | 5.67 m | 2.4% / 0.6% | 6.5% / 1.4% | 6.4% / 1.4% |
| 22% | 5.83 m | 0.8% / 0.2% | 2.2% / 0.5% | 1.9% / 0.4% |
| 25% | 6.09 m | 0.1% / under 0.1% | 0.4% / under 0.1% | 0.3% / under 0.1% |

One point of share is about 70 to 80 mm of axle place. Towing with full tanks puts the house over the cap, so it is a fault case only.

**Length** (flat model, 18% share, 105 km/h): 3.5% left with 7.25 m from ball to rear wall, 2.9% at 8.25 m, 2.5% at 9.25 m and 2.2% at 10.25 m. Weight was held at the cap, although a longer house would weigh more.

## Why the ball place alone does not do it

Flat model, same truck, 5,670 kg, 105 km/h. Each line keeps the change above it.

| Step | Damping ratio | Swing left |
| --- | --- | --- |
| Bumper-pull, 10.8% on the hitch | 0.196 | 2.3% |
| Ball moved over the truck's axle | 0.220 | 1.4% |
| Mass spread as far as in the gooseneck | 0.119 | 10.4% |
| Wind area over the truck | 0.085 | 20.1% |
| 18% on the hitch, with the gooseneck's own balance point | 0.184 | 2.9% |

The size of each step depends on the order, and the bumper-pull's spare weight sits nearer its axles, which favours it. The wind centre is a guess: 40% of the length behind the nose. The 544 kg of spare weight on the deck instead of the lower floor cuts the damping from 0.226 to 0.105. The ball place matters most when the share is too low, but 12% fails either way. The only published test found (Klein, Broen and Schlabach, SAE 2012-01-0237, abstract read, not the paper) agrees on direction: fifth-wheel trailers at 20% are clearly better damped than normal ones, and at 10% much of that is lost. It credits much of the gain to the ball place. Our model credits more of it to the share, for a house with a room over the truck.

## Braking and roll

- Braking in a 0.18 g turn, dry and wet, with wheels that keep rolling: with all brakes, with the house brakes dead and with the house brakes only, the angle between truck and house stays under 1.5 degrees.
- **Locked wheels are the danger.** House wheels locked: the house swings out to 17 degrees on a dry road and 30 to 37 on a wet one. Truck wheels locked: the pair folds to 24 to 34 degrees. The truck needs working ABS, and the house needs brakes that cannot lock, or an answer to this.
- The ball gives no roll hold in the model. In the lane change the lightest wheel keeps at least 33% of its load at the cap.

## Checks

| Check | Result |
| --- | --- |
| Bumper-pull numbers with the changed model file | 4.7% / 1.0%, committed 4.6% / 1.0% |
| Hand formula, ball held still, against the flat model | 0.298 and 0.298 |
| Second hand model, ball over the axle of a truck without mass, against the flat model | 0.181 and 0.181 |
| PyChrono against the flat model, 16 load cases | PyChrono damps 0.031 to 0.037 less, so its numbers are the ones quoted for pass or fail. The reviewer traced the gap to the body rolling on its springs |
| Time step halved | peak angle changes 0.06% |
| Tank water that swings, tanks half full, 0.6 m wide | 4.3% left at 105 with 18% planned, against 7.0% for the planned load: the water replaces spare weight that sat over the truck |

## Independent review

A separate reviewer wrote its own truck and trailer model, which gave the same damping to four digits, and found seven points. All were acted on:

1. Nothing had been placed over the truck. Now 100 kg is, and 150 kg was tried. This withdrew an earlier claim that 18% would do at 105 km/h.
2. The trailer's spring rate was never varied. Softer springs are now part of the worst case.
3. The pass shares used the flat model without its known 0.037 gap. Now they include it.
4. Locked wheels pushed the wrong way in the model. Corrected; the swing out is smaller than first computed.
5. One sentence on length was wrong and is gone.
6. The step table depends on its order. Now stated.
7. A failed number could have been skipped. Now it counts as a failure.

The corrections were tested, second review still due.

## What is still to be shown

- **Tyre side stiffness is the guess most likely to overturn this.** With trailer tyres 20% softer, 17% fails at 105 km/h. At 88 it still passes in the flat model, which the reviewer ran before the 100 kg were added.
- Trailer spring rate, truck tyres and the wind centre are guesses too.
- Hitch friction, axle steer, low tyre pressure, a blown tyre, uneven load side to side, uneven axle load, downhill towing and a driver who steers back are not in the model.
- The truck's own limits for the hitch load belong to the gooseneck study.
- The layout inside is floor plan B squeezed into the lower body. Repeat this with the real layout and CAD masses.

## Proposed values for DEC-020 (not entered in `params/th01.yaml`)

- Plan 19% on the hitch. Lowest share 17%, at up to 88 km/h only.
- At most 100 kg over the truck on the road: bed, bedding, lining and light things, beyond the shell and frame.
- Spare weight goes on the lower floor, near the axles.
- Weigh the hitch load after every change in loading.
- Trailer ride frequency 1.5 Hz or higher.
- Study house brakes that cannot lock. The truck needs ABS.

**Files:** `sim/towing/gooseneck.yaml`, `gooseneck.py`, `gooseneck_gate.py`, `results/gooseneck*`, `tests/test_gooseneck_sway.py`. `chrono_sway.py` gained steady turns and braking.
