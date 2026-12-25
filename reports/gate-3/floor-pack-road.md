# The floor battery on the road and in weather

2026-12-25. **DRAFT. Hand sums and first simulations, inputs mostly ASSUMED. Nothing was built, hit, burnt or measured, nobody was contacted, and nothing here is called safe or road legal.** Files: `sim/floor-pack-road/`. Pack: the pack thread's draft (`gate2/floor-pack`). Escape and gas: the bed fire and gas threads.

**Question:** can a sealed battery hang under the floor, between the trailer's rails, and live through road, weather and a knock? (SAF-01, SAF-02, SAF-31)

**Answer: on paper yes for stones, kerbs, jacks, water and frost, with a guard and a shield. Not shown for a fast crash, and not for a tyre fire as long as the main rails beside the tyres are bare aluminium.**

1. **Place: one half between the axle tubes, one behind the rear one.** It is the working choice of the coordinator. Its weak point is fire: tyres stand on both sides.
2. **The guard hangs on the frame and never touches the battery.** 2 mm of strong steel with 25 mm runners, 20 mm of air above it. A 45 kN jack pushes it up 13 mm in the simulation.
3. **A tyre fire of 60 minutes needs 25 mm of microporous board in sealed stainless steel round each tray.** Then the outer cells stay at 74 °C or less. 25 mm of mineral board would let them reach 196.
4. **The bare rail beside a burning tyre is lost within minutes.** Then the tray drops. That is a danger for the whole house, with or without a battery.
5. **Weight for all this: about 80 kg,** 35 of them the shield, 13 for the frame's rails.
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
| Shaking for years | First own frequency 30 Hz or more, above wheel hop at 10 to 15. No soft rubber | ASSUMED | Pack thread: 41 Hz, hand sum. Fatigue not done |
| Pulled along, across, up and down | 20 g, 8 g, 4.5 g with one bolt missing: 31, 13 and 7 kN for 160 kg | Older crash sheet and SAF-08; more than the UN's middle truck | Bolts yes (6.3 kN each on five). Beams with a bolt missing: open |
| Stone, bolt or rope from below | 150 J on a 30 mm ball, tray untouched | China's test; a snapped anchor test rope stores 134 J | **Yes,** 11 mm |
| Jack in the wrong place | 45 kN on 50 x 50 mm, tray untouched. 44 lifts the whole house under its middle | Separate reader's sum | **Yes once,** 13 mm of 20. Not after an earlier dent |
| Sliding over a kerb | 30 kN up with 15 along, on 150 x 150 mm | ASSUMED | Guard yes, 7 mm. **Its two cross tubes no:** 0.85 of yield. Needs two flat diagonals to the rails |
| Something solid at 55 mph from ahead | A 5 kg draw bar has 1,500 J, enough for 2.1 mm of plain steel. Front lip sloped 30° | Hand sum | On paper; not simulated |
| Hit from the side | UN push of 100 kN carried by rail and tubes | UN R100 | Rail gives way at about 210 kN between tubes 600 apart. At 30 km/h a car needs 78 kN over 326 mm, a pickup 114; **at 50 km/h 217 and 317: not held** |
| Hit from behind | 300 mm of soft room, and the rear guard bar | UN R100, borrowed | 559 mm to the body (pack thread). No speed is proven |
| Torn tread, 4 kg | 1,200 J in rubber, spread over 100 mm | Hand sum | The rail stands between. Underside like the ball. Repeated beating not studied |
| Wading and hose | The two US water tests | FMVSS 305a | Water of 15 cm stays under the guard (311) |
| Flood | 1 m of water for 2 hours, also salt | China's, longer | Lid must stand 16 kPa inward: 10 from cooling, 6 from depth. That is 10.6 kN on 0.66 m² |
| Hot road, 70 °C | Pack warms by less than 1 K an hour | Hand sum | Yes, 0.2 with the board; 3.6 bare |
| Frost, -20 °C | Hold 8 °C with 130 W or less for both | Hand sum | Yes: 125 W with 25 mm of foam, the board does a little better. Losses through tubes and pipes not in it |
| Tyre fire, 60 minutes on both sides | Outer cells under 80 °C | Asked by the bed fire thread | **Tray yes, 74 °C. Rail and tubes no** |

**The ground:** lowest point about 311 mm. The axle tubes hang at about 309 and the main rails at 395. Behind the last wheel a ramp of 29° clears the battery; the body's own tail touches first, at about 19°. **But with one flat tyre and that wheel pushed up to its stop only about 106 mm are left, less than a 150 mm kerb.** So the guard must be able to slide, not only to miss.

## The guard

One bay of 550 mm between two cross tubes, slow push, plastic, large movements (SIMULATED, CalculiX, `guard.py`).

| Build, runners 25 mm deep | kg/m² | Jack between runners, 45 kN | Jack on a runner, 45 kN | Kerb, 30 kN | Ball, 150 J |
| --- | --- | --- | --- | --- | --- |
| Steel 700, 1.5 mm | 18.9 | 20.6 mm | 14.9 | 10.5 | 13.8 |
| **Steel 700, 2 mm** | **25.1** | **13.1** | **12.0** | **6.8** | **11.2** |
| Steel 500, 2.5 mm | 31.3 | 13.0 | 10.8 | 5.7 | 10.4 |
| Aluminium planks, 5 mm | 21.1 | 13.7 | 10.2 | 5.2 | 9.4 |
| Steel 700, 2 mm, runners 40 deep | 28.1 | 9.5 | 8.3 | 2.5 | not run |

- **Chosen: 2 mm steel of strength 700.** Aluminium is 4 kg/m² lighter and as stiff, but it is gone in the first minutes of a tyre fire and wears through sooner when it drags. 1.5 mm uses up the whole gap.
- **Ends that can slide** instead of being held fast change little: 13.3 and 12.4 mm for the chosen build (`guard-loose.txt`). So it doesn't live on the pull of its end bolts.
- **A finer mesh** (10 mm instead of 14) gives 13.2, 12.3, 7.1 and 11.4 mm for the four cases, at most 5% more (`guard-10mm.txt`).
- **The gap stays air.** Wool or foam there holds salt water. Water leaves through drain holes in the guard, never in the tray.
- **A dent deeper than 5 mm means a new guard:** 11 mm from a stone and 13 from a jack together pass the 20.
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

- **If the board lets half as much heat again through, 93 °C.** Over our 80, under 130, where we assume a cell runs away.
- **Water ruins this board** (from memory, the maker's sheet could not be opened). So it is sealed between the tray and 0.8 mm of stainless steel, on all four sides and below. A torn skin is a repair before the next trip.
- **It also does the work of the frost and road foam,** so no foam that burns is needed there.
- **Conflict, open: the shield also keeps heat in.** It lets out only about 0.75 W/m²K. The cell spread thread's model needs about 10 round the tray, or a failing module burns through; with 3 it fails. In daily use a module with 8 W of loss (ASSUMED) runs about 7 K warmer than the air, so in Phoenix it needs real cooling. Other way: the shield stands on the frame, 20 to 30 mm from the tray, with air moving between. Being checked; **don't draw the shield as final.**
- **The module hangs on steel.** If it burns itself, its aluminium tray reaches 340 to 490 °C (spread thread, SIMULATED).
- **Not in the sum:** beams, cables, bolts and gas pipes that lead heat in; the gas pipe is open to the tray's inside.

**The rail.** The aluminium web beside the tyre reaches 250 °C in about one minute by a rough sum, perhaps a few in a real fire; by then it has lost much of its strength. 15 mm of the same board on its outer face and lower flange, 2.0 m long on each side, keeps it under 200 °C for two hours in the same sum: about 13 kg. The tubes that carry tray and guard need the same or must be steel. **Trailer decides; without it the tray's shield is worth only the first minutes.** Plumbing's foamed plastic drain beside the front half and its plastic tank ahead of the axles would feed such a fire.

## A warning that reaches the driver

Nobody is in the house on the road, so its own alarm helps nobody. SAF-31 already asks the cab to know within 60 seconds when a tyre is 20% low or a hub is 30 °C hotter than the others or above 110 °C.

| Sensor | Amber: slow down, stop at the next safe place | Red: stop now |
| --- | --- | --- |
| Pressure and heat in each of the four tyres | 10% low | **20% low** (SAF-31) |
| Heat at each of the four hubs, wired | 20 °C over the others | **30 over the others or above 110 °C** (SAF-31) |
| Heat on the inside of each tray's shield, 4 a tray | 50 °C | **60 °C, or 5 K a minute** |
| Battery's own cell alarm, gas or water in the tray | any fault | **any alarm** |
| Sensor or display silent for 30 seconds | **amber, never "all well"** | |

- **Two ways to the cab:** a wire of its own beside the trailer plug and a radio link; losing one shows amber. Its own small battery. It doesn't run through the home server.
- **A tyre's own sensor doesn't see a hot bearing;** hubs need their own.
- **Time won:** with the shield 48 minutes pass from full flames to 60 °C in the outer cells, without it 2. So the tray sensors come late; **the hub and tyre sensors are the real warning.**
- **Red means:** off the road, away from houses, trees and other people. Everybody out, 40 m away and out of the wind, call 911, say "lithium battery". Uncouple only if there is no smoke or flame. Limits, except SAF-31's, are ASSUMED. The guides thread owns the words on the cards.

## Water, salt and years

- **Sealed tray, with a breather and a water sensor.** It breathes about 2.7 L a day and can collect up to 15 g of water a year: a drying cartridge, changed yearly. The breather sits high and holds against 16 kPa of water; whether one part can do both isn't shown.
- **Never open downward for gas or water.** The gas duct has a disc at the pack, so that rain and dew in the pipe don't reach the cells.
- **What failed in real floods:** of [ten flooded electric cars](https://nhtsa.gov/sites/nhtsa.gov/files/2024-02/16180-NSR-231214-003_SAE_Teardown%20Analysis%20of%20Flood-damaged%20Evs-tag.pdf) opened after hurricane Ian, five had water in the main battery space. The ways in were breathers stuck open or pushed out, gaps in the lid's seal, and plugs that weren't locked. So: breather screwed in, one unbroken seal, a leak test after every opening, plugs that lock.
- **Metals:** stainless skin, coated steel guard and aluminium rails touch only over plastic pads and sleeves. Rinse from below after salted roads.

## Weight

CALCULATED from the sizes above, both halves together.

| | kg |
| --- | --- |
| Shield round both trays, 2.9 m² at 12 kg | 35 |
| Guard, two of 848 x 561 mm at 25.1 kg/m² | 24 |
| Diagonals and bolts of the guard | 6 (4 to 9, ASSUMED) |
| **For the battery** | **65** |
| Rail shields, for the house as well | 13 (10 to 16) |
| Cab warning | 1 to 2, ASSUMED |

Rail shields together with the rest: 79 kg. The rear guard bar is in the frame's list. The board replaces foam and wool the pack list had, about 13.5 kg.

## Tests on the computer still to do, then for real

| | Test | Pass |
| --- | --- | --- |
| Done, first round | Jack, kerb and ball on the guard; tyre fire in one dimension | above |
| 1 | Tray, tubes and rails together: 20, 8 and 4.5 g with each bolt missing in turn | under yield, seal gap under 0.2 mm |
| 2 | The rails twist by one wheel 100 mm up: does the tray's seal open? | the same |
| 3 | Side push of 100 kN and a car at 30 km/h | tray not touched |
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
- **Bays of up to 1,220 mm width** for another battery type leave only about 140 mm at each side instead of 326. Then the side crash row above doesn't hold and must be summed again.

## Open

0. **Shield on the tray or on the frame:** see the conflict under tyre fire.
1. **Trailer:** rail shield; painted lifting points of 28 kN each; cross-member at x 6,410 and the crossed flats at z 565 run through the trays; tubes 50 or 150 mm ahead of the wheel centre.
2. **Pack:** beams with a bolt missing, lid at 16 kPa inward, the bend in each gas pipe (a straight one pushes with about 13 kN).
3. **Plumbing:** tank of up to 193 kg just ahead of the front half. In a hard stop it leans on the front tube.
4. **No crash speed, no life and no fire of tray and rail together is shown.** A crash engineer and a fire engineer have to judge.

## Checks

Not reviewed yet. A separate reader, not the author, is at work.
