# The floor battery on the road and in weather

2026-12-25. **DRAFT, second state after a separate reading. Hand sums and first simulations, inputs mostly ASSUMED. Nothing was built, hit, burnt or measured, nobody was contacted, and nothing here is called safe or road legal.** Files: `sim/floor-pack-road/`. Pack: the pack thread's draft (`gate2/floor-pack`). Escape and gas: the bed fire and gas threads.

**The guard was simulated in a cloud container, not on the project's computer as the project's rules ask.** So its figures are a first look (CalculiX from the Ubuntu package) and must be run again there: `python sim/floor-pack-road/guard.py`, then `10`, `14 loose` and `16 long`.

**Question:** can a sealed battery hang under the floor, between the trailer's rails, and live through road, weather and a knock? (SAF-01, SAF-02, SAF-31)

**Answer: on paper it stands stones, kerbs, a jack in the wrong place, water and frost. Not shown: a side hit by a car faster than about 19 km/h, any speed from behind, and a tyre fire of an hour.**

1. **Place:** one half between the axle tubes, one behind the rear one (coordinator's working choice). Weak point: tyres stand on both sides.
2. **The guard hangs on the frame and never touches the battery.** 2.5 mm of strong steel with 25 mm runners, clamped to the axle tubes, 20 mm of air above it.
3. **Fire shields stand on the frame, not on the battery,** with air moving between. A shield tight round the battery would keep a failing cell's heat in and set off the whole row (spread thread, SIMULATED).
4. **A bare aluminium rail beside a burning tyre is lost in minutes, and then the battery drops.** That endangers the whole house, with or without a battery. With shields on both faces the rail lasts 21 to 35 minutes if fire gas gets inside, not the 60 asked.
5. **Weight: these parts come to about 80 kg, 50 of them already in the pack list.** It grows by about 29, from 425 to about 455 kg. The house is at its limit.
6. **After any crash, hard knock, flood or fire near it: nobody in the house, no charging, 40 m away, until a trained person has opened it.**

## Which rules look at this, and which don't

**No vehicle battery rule we found is written for a trailer without its own motor.** We use them as a yardstick, not as proof.

| Rule | Covers a trailer like ours? | What we take from it | How well read |
| --- | --- | --- | --- |
| **FMVSS 305a**, US, from 2027 and 2028 | **No.** Cars, multipurpose vehicles, trucks and buses with electric drive over 60 V DC ([S3](https://www.law.cornell.edu/cfr/text/49/571.305a)). Trailers aren't named, and ours is 48 V. Over 4,536 kg it asks **no crash test** of a vehicle, except school buses (S5.2, S5.3) | Water of 10 to 15 cm for 500 m at 20 to 24 km/h (S14.2). Hose of 11.9 to 13.2 L/min from 3.0 to 3.2 m for 3 minutes (S14.1). Insulation checked wet and 24 hours later. **Warning to the driver within 3 minutes of a battery heat event, for at least 5 minutes** (S13) | Page read through a reader that sums up |
| The same, final rule's [preamble](https://www.govinfo.gov/content/pkg/FR-2024-12-20/html/2024-28707.htm) | | Says shaking and heat cycling are left to the transport rules for dangerous goods. No fire for one hour after a crash test | First 100,000 characters of a stored copy |
| **UN R100**, 02 series | **No.** Categories M and N with electric drive; trailers (O) aren't named ([text](https://eur-lex.europa.eu/eli/reg/2015/100/oj)) | Shaking 7 to 50 Hz, 10 m/s² up to 18 Hz, 3 hours. Heat and cold 60 and -40 °C, 5 times. Pulse along the road 20 to 28 g for cars, 10 to 17 for middle trucks, 6.6 to 12 for heavy ones; across 8 to 15 or 5 to 10. Push of 100 kN. Flame 70 seconds direct, 60 behind a screen | The same way. **The newer 03 series could not be opened: UNREAD** |
| **GB 38031-2025**, China, from July 2026 | Drive batteries of electric vehicles; trailers not seen | **The only one with a blow from below: 150 J, a 30 mm ball, three hits,** then no leak, fire or explosion. Salt water of 3.5% for 2 hours | Second hand: a [paper by AVL](https://www.avl.com/sites/default/files/2025-10/gl_pte_en_whitepaper_regulation_gb38031-2025_web_10.25.pdf) and a [preview](https://www.chinesestandard.net/PDF.aspx/GB38031-2025). Mass of the ball and the places not in them; [a study](https://www.mdpi.com/1996-1073/19/12/2826) used 10.1 kg at 5.5 m/s |
| **SAE J2464** | A test manual, not a law | Nothing taken | **UNREAD.** Only [Sandia's own manual](https://www.sandia.gov/app/uploads/sites/213/2022/06/SNL-Abuse-Testing-Manual_July2017_FINAL.pdf), which cites it: salt water for 2 hours at full charge, push up to 100 kN |

**What still binds a trailer:** the general rules for brakes, lights, tyres and, over 10,000 lb, the rear guard. Those are the legal thread's. A tidy result here gives no permission of any kind.

## Limits for the pack and its hanging

x behind the hitch pin, z above the road, mm. "Yes" means on paper.

| What happens | Our limit | From | Met? |
| --- | --- | --- | --- |
| Shaking for years | First own frequency 30 Hz or more, above wheel hop at 10 to 15. No soft rubber | ASSUMED | Pack thread: 48 Hz with one arm missing, hand sum. Fatigue not done |
| Pulled along, across, up and down | 20 g, 8 g, 4.5 g with one bolt missing: 31, 13 and 7 kN for 160 kg | Older crash sheet and SAF-08; more than the UN's middle truck | Bolts and arms yes: one arm missing 199 of 240 N/mm² (pack thread) |
| Stone, bolt or rope from below | 150 J on a 30 mm ball, tray untouched | China's test; a snapped anchor test rope stores 134 J | **Yes,** 11 mm |
| Jack in the wrong place | 45 kN on 50 x 50 mm, tray untouched. 44 lifts the whole house under its middle | Separate reader's sum | **Yes once,** 16 mm of 20 with 2.5 mm steel. Not after an earlier dent. **Not shown:** 31 kN at the guard's free edge |
| Sliding over a kerb | 30 kN up with 15 along, on 150 x 150 mm | ASSUMED | Guard yes, 7 mm over 550. Steel axle tubes yes, about half of yield. Clamps on the tubes not drawn |
| Something solid at 55 mph from ahead | A 5 kg draw bar has 1,500 J, enough for 2.1 mm of plain steel. Front lip sloped 30° | Hand sum | On paper; not simulated |
| Hit from the side | UN push of 100 kN carried by the rail | UN R100 | The push yes: the rail gives way at about 210 kN. **It takes that over some 50 mm before it cracks, so 10 kJ: a car at 19 km/h, a pickup at 16.** Faster isn't held, whatever the space beside the tray |
| Hit from behind | 300 mm of soft room, and the rear guard bar | UN R100, borrowed | 559 mm to the body (pack thread). No speed is proven |
| Torn tread, 4 kg | 1,200 J in rubber, spread over 100 mm | Hand sum | The rail stands between. Underside like the ball. Repeated beating not studied |
| Wading and hose | The two US water tests | FMVSS 305a | Water of 15 cm stays under the guard (about 311) |
| Flood | 1 m of water for 2 hours, also salt | China's, longer | Lid must stand 16 kPa inward: 10 from cooling, 6 from depth. That is 10.6 kN on 0.66 m² |
| Hot road, 70 °C | Pack warms by less than 1 K an hour | Hand sum | Yes on paper: 0.2 with 25 mm of foam or board, 3.6 bare. With 20 mm on the frame and air between: not summed |
| Frost, -20 °C | Hold 8 °C with 130 W or less for both | Hand sum | **Open again.** 125 W with 25 mm of foam round the tray, but a jacket keeps a failing cell's heat in as well. Bare cases cost far more |
| Tyre fire, 60 minutes on both sides | Cells under 80 °C and the tray still hangs | Asked by the bed fire thread | **Not shown** |

**The ground:** lowest point about 311 mm. The axle tubes hang at about 309 and the main rails at 395. Behind the last wheel a ramp of 29° clears the battery; the body's own tail touches first, at about 19°. **But with one flat tyre and that wheel pushed up to its stop only about 106 mm are left, less than a 150 mm kerb.** So the guard must be able to slide, not only to miss.

## The guard

First state: one bay of 550 mm between two cross tubes, slow push, plastic, large movements (SIMULATED, CalculiX, `guard.py`).

| Build, runners 25 mm deep | kg/m² | Jack between runners, 45 kN | Jack on a runner, 45 kN | Kerb, 30 kN | Ball, 150 J |
| --- | --- | --- | --- | --- | --- |
| Steel 700, 1.5 mm | 18.9 | 20.6 mm | 14.9 | 10.5 | 13.8 |
| **Steel 700, 2 mm** | **25.1** | **13.1** | **12.0** | **6.8** | **11.2** |
| Steel 500, 2.5 mm | 31.3 | 13.0 | 10.8 | 5.7 | 10.4 |
| Aluminium planks, 5 mm | 21.1 | 13.7 | 10.2 | 5.2 | 9.4 |
| Steel 700, 2 mm, runners 40 deep | 28.1 | 9.5 | 8.3 | 2.5 | not run |

- **Second state, chosen: 2.5 mm steel of strength 700, runners 25 deep, over 770 mm.** The pack's cross tubes are gone, so the guard is clamped to the steel axle tubes, and behind the rear half to the cross-member that moves anyway. Simulated on a coarse mesh with ends held: 16.4 mm between runners and 14.2 on one at 45 kN; 2 mm steel gives 21.4 and is out. By hand, with loose ends, it bends for good at about 49 kN, 2 mm at 40.
- **A jack right under one axle tube:** 226 of 345 N/mm². An aluminium cross tube of 140 x 60 x 4 would yield there (308 of 240, separate reader).
- **Not aluminium:** as stiff and 4 kg/m² lighter, but gone in the first minutes of a tyre fire.
- **Ends that can slide** instead of being held fast change little: 13.3 and 12.4 mm over 550 mm with 2 mm steel (`guard-loose.txt`). Over 770 mm this wasn't run, nor was a free side edge.
- **A finer mesh** (10 mm instead of 14) gives 13.2, 12.3, 7.1 and 11.4 mm for the four cases, at most 5% more (`guard-10mm.txt`).
- **The gap stays air.** Wool or foam there holds salt water. Water leaves through drain holes in the guard, never in the tray.
- **A dent deeper than 5 mm means a new guard:** a stone and then a jack together pass the 20.
- **Against the hand sum:** a bare sheet pushed in by 150 J gives 7 mm by the membrane rule for 3 mm steel; the model gives 11 for 2 mm with runners that bend as well. The same size.

## A tyre or brake on fire beside it

One dimension, 950 °C at the sides and 650 below for 60 minutes, both sides at once, then cooling; cells start at 35 °C (SIMULATED, `tyre_fire.py`; flame and boards ASSUMED). Two truck tyres burning alone gave [about 900 kW](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/PB95257390.xhtml) in a test of 1995 (abstract read). In a NIST burn of trailers, tyres [burst about 2 to 4 minutes after they caught fire](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2292.pdf), one with a jet of flame 2 m long. How long one burns was in neither.

| Round the tray | Outer cells at most, side | Reach 80 °C after | Reach 130 °C after | From below |
| --- | --- | --- | --- | --- |
| Nothing but the metal | 333 °C | 3 min | **6 min** | 231 °C |
| Mineral fibre board 25 mm | 196 | 16 | 31 | 113 |
| Mineral fibre board 40 mm | 149 | 26 | 51 | 87 |
| Aerogel blanket 25 mm | 138 | 30 | 59 | 80 |
| Aerogel blanket 40 mm | 97 | 54 | never | 61 |
| Microporous board 15 mm | 101 | 42 | never | 74 |
| **Microporous board 25 mm** | **74** | **never** | **never** | **58** |

- **This table is for a shield tight round the tray, and that is given up.** The spread thread ran it: one failing cell then takes the whole row. With the shield on the frame, 20 to 30 mm off and open at both ends, the row stays whole in its model and the neighbour reaches 156 °C on average; without any shield 151. The cells' temperature in a tyre fire hasn't been simulated for the new layout.
- **Second state:** 25 mm of board on the outer face of each rail, 2.0 m along the wheels, with a skirt down to the guard; 20 mm of board on top of the guard; 10 mm on the rail's inner face. Water ruins this board (from memory), so each piece is sealed in thin stainless steel or foil. Air moves from front to rear between shields and tray. **Flames can enter at those open ends.**
- **The rail.** Bare aluminium beside the tyre reaches 200 °C, where it starts to lose much of its strength, in about a minute by a rough sum. With 25 mm outside, until 200 °C:

| Fire gas on the inside | Inner face bare | Behind 10 mm | Behind 25 mm |
| --- | --- | --- | --- |
| 300 °C | 7 min | 35 | 43 |
| 500 °C | 3 | 26 | 37 |
| 650 °C | 2 | 21 | 32 |

- **So 60 minutes are not reached.** The hanger plates, the arms and the lower flange are heated too and aren't in the sum. The arms are aluminium: steel, or shielded as well.
- **If the battery itself burns,** its aluminium tray reaches 340 to 490 °C (spread thread, SIMULATED). The module must hang on steel.
- Plumbing's foamed plastic drain beside the front half and its plastic tank ahead of the axles would feed such a fire.

**A lighter way, for the owner and a fire engineer to judge:** no fire shields, only the warning in the cab. It saves about 30 kg. On the road nobody is in the house, so the people leave the truck and lose the house and the battery. It puts more on helpers and on whatever stands near, and it needs an hour's wait after a hot drive before anybody goes in. **We don't recommend it before the warning is shown to work.**

## A warning that reaches the driver

Nobody is in the house on the road, so its own alarm helps nobody. SAF-31 already asks the cab to know within 60 seconds when a tyre is 20% low or a hub is 30 °C hotter than the others or above 110 °C.

| Sensor | Amber: slow down, stop at the next safe place | Red: stop now |
| --- | --- | --- |
| Pressure and heat in each of the four tyres | 10% low | **20% low** (SAF-31) |
| Heat at each of the four hubs, wired | 20 °C over the others | **30 over the others or above 110 °C** (SAF-31) |
| Heat of the air beside each tray, 4 a tray | 50 °C | **60 °C, or 5 K a minute** |
| Battery's own cell alarm, gas or water in the tray | any fault | **any alarm** |
| Sensor or display silent for 30 seconds | **amber, never "all well"** | |

- **Two ways to the cab:** a wire of its own beside the trailer plug and a radio link; losing one shows amber. Its own small battery. It doesn't run through the home server.
- **A tyre's own sensor doesn't see a hot bearing;** hubs need their own.
- **The hub and tyre sensors are the real warning.** Without a shield the outer cells pass 60 °C about 2 minutes after full flames, so tray sensors come late.
- **Red means:** off the road, away from houses, trees and other people. Everybody out, 40 m away and out of the wind, call 911, say "lithium battery". Uncouple only if there is no smoke or flame. Limits, except SAF-31's, are ASSUMED. The guides thread owns the words on the cards.

## Water, salt and years

- **Sealed tray, with a breather and a water sensor.** It breathes about 2.7 L a day and can collect up to 15 g of water a year: a drying cartridge, changed yearly. The breather sits high and holds against 16 kPa of water; whether one part can do both isn't shown.
- **Never open downward for gas or water.** The gas duct has a disc at the pack, so that rain and dew in the pipe don't reach the cells.
- **What failed in real floods:** of [ten flooded electric cars](https://nhtsa.gov/sites/nhtsa.gov/files/2024-02/16180-NSR-231214-003_SAE_Teardown%20Analysis%20of%20Flood-damaged%20Evs-tag.pdf) opened after hurricane Ian, five had water in the main battery space. The ways in were breathers stuck open or pushed out, gaps in the lid's seal, and plugs that weren't locked. So: breather screwed in, one unbroken seal, a leak test after every opening, plugs that lock.
- **Metals:** stainless skin, coated steel guard and aluminium rails touch only over plastic pads and sleeves. Rinse from below after salted roads.

## Weight

CALCULATED, both halves together (`hand.txt`). Pack list: EPT 48 V in the split place, 425.3 kg, `gate2/floor-pack` cf9a31d.

| | In the pack list | Second state | Change |
| --- | --- | --- | --- |
| Guard | 19.8 | 41.4 | Heavier steel, longer bays |
| Clamps and hangers of the guard | not counted | 7.0 | ASSUMED |
| Fire shield round the trays | 30.7 | 0 | Moves to the frame |
| Board on top of the guard | | 7.1 | Lower shield and guard are one plate |
| Outer face of both rails with skirt | | 16.4 | One shield for rail, arms and tray |
| Inner face of both rails | | 6.0 | |
| Warning in the cab | not counted | 2.0 | ASSUMED |
| **Together** | **50.5** | **79.9** | **+29: 425 becomes about 455 kg** |

**Where weight can still go,** not worked out: guard only as wide as the tray plus a lip and 2 mm between closer runners (about 5 kg); the rail shield's steel skin as the outer plate of the arm bolts (1 to 2); no fire shields at all, see above (30). The rear guard bar is in the frame's list.

## Tests on the computer still to do, then for real

| | Test | Pass |
| --- | --- | --- |
| Done, first round | Jack, kerb and ball on the guard; tyre fire in one dimension | above |
| 0 | All guard runs again on the project's computer, also 770 mm with loose ends and 31 kN at a free side edge | tray not touched |
| 1 | Tray, arms and rails together: 20, 8 and 4.5 g with each bolt missing in turn | under yield, seal gap under 0.2 mm |
| 2 | The rails twist by one wheel 100 mm up: does the tray's seal open? | the same |
| 3 | Side push of 100 kN and a car at 20 and 30 km/h, arms folding | tray not touched |
| 4 | Rear push on the guard bar, with the bent gas pipes | tray not touched |
| 5 | Life: 80,000 km at 0.20 g, and 0.30 | three times the life |
| 6 | Tyre fire in three dimensions with beams, bolts and pipes | cells under 80 °C, tray still hangs after 60 minutes |
| 7 | Drop of a draw bar on the front lip | tray not touched |

**Only real tests show:** the ball and the jack on a real guard, shaking, salt mist, hose and 1 m of water, a burning tyre beside a loaded frame, and samples of board and skin in fire and after wetting. First without cells.

## What the owner checks

- **Before every trip, 2 minutes with a lamp:** no dent, no drip, no torn skin, drain holes open, all four hubs and tyres green on the cab display.
- **At the first stop after 25 to 50 miles:** hand near each wheel, not on it. One hotter than the rest: don't drive on.
- **Lift only at the painted points on the rails. Never under the battery, its guard or the tubes.**
- **Once a year, a workshop:** bolts by torque wrench, dents over 5 mm, seal and breather, drying cartridge, insulation reading, sensor test with a heat gun.
- **Any of these and nobody sleeps, charges or stands near it:** a crash, a hard knock from below, water over the guard, a wheel or brake that smoked, a tyre that burst beside it. It also isn't parked by a house. A trained person opens it, not the owner.

## Settled between the threads

- **Ahead of the wheels is given up.** Better for tread and rear crash, but fire says no: it takes the front door and is 1.8 m from the nearer bed window. The ropes of the anchor test cross there as well.
- **Wider battery, 1,220 mm:** 140 mm are left beside it instead of 296. The rail gives out after some 50 mm, so the proven speed is the same 19 km/h; what is lost is the reserve after that. The side crash alone doesn't rule it out.
- **The arms must fold in a side hit.** They carry 11.8 kN each across the road with one missing; fold at 15 kN over 100 mm or more. Two of them then push the half with about 19 g. The margin of 1.3 is thin.
- **Shield on the frame, not on the tray:** settled with the spread thread, 05:09 UTC.

## Open

1. **Trailer:** rail shield; painted lifting points of 28 kN each; cross-member at x 6,410 and the crossed flats at z 565 run through the trays; may the guard be clamped to the axle tubes; tubes 50 or 150 mm ahead of the wheel centre.
2. **Pack:** arms that fold at 15 kN and are not aluminium in a fire, the bend in each gas pipe (a straight one pushes with about 13 kN).
3. **Plumbing:** tank of up to 193 kg just ahead of the front half. In a hard stop it slides over the front axle tube toward the front half: it needs its own stop.
4. **No crash speed, no life and no fire of tray and rail together is shown.** A crash engineer and a fire engineer have to judge.

## Checks

- **One separate reading of the first state** (ground anchor thread, hand sums, no run repeated): five findings, all taken in. The worst: a jack under one cross tube makes it yield; the guard's ends were held too well; the rail's hour in the fire rested on cool air inside; the side crash speed was 30 instead of 19 km/h; the weight wasn't set against the house's limit.
- **This second state has not been read by anyone but the author.**
