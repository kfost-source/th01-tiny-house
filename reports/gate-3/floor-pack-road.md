# The floor battery on the road and in weather

2026-12-25. **DRAFT, third state, on paper. Hand sums and first simulations, inputs mostly ASSUMED. Everything is still to be built, hit, burnt or measured, nobody was contacted, and nothing here is called safe or road legal.** Files: `sim/floor-pack-road/`. Pack: the pack thread's draft (`gate2/floor-pack` db2d5bc). Escape and gas: the bed fire and gas threads.

**The guard was simulated in a cloud container, not on the project's computer as the project's rules ask.** Its figures are a first look and must be run again there, see [the runs](#the-guard-runs-to-repeat). The guard drawn now is still to be simulated.

**Question:** can a battery hang under the floor, between the trailer's rails, and live through road, weather and a knock? (SAF-01, SAF-02, SAF-31)

**Answer: by hand sums it stands stones, kerbs and a jack in the wrong place. It does not stand a long tyre fire, and beside a parked house with people asleep that matters more than on the road.**

1. **One piece for each half: two steel tubes across the house, one ahead of the battery and one behind,** carry battery and guard together. If a jack bends a tube, the battery moves with it. The pack thread draws the tubes high, for the side crash; this page also shows them low, which is lighter.
2. **Open on purpose,** so that a failing battery's gas can leave: no closed tray, no board round the battery, no shield under it, no jacket.
3. **What lets gas out lets flames in.** With fire gas of 650 °C under the whole battery its outer cells pass 80 °C after about 5 minutes and 130 °C after about 14. **60 minutes of tyre fire are still to be shown.** The rail lasts 21 to 35 minutes with a shield on both faces, a bare one about one.
4. **A side crash is held to about 19 km/h by a car instead of 30.** No speed is shown from behind.
5. **Weight, with everything found so far: low tubes about 517 kg with EPT and 557 with RoyPow, high tubes about 544 and 584.** Low tubes are adopted provisionally. **400 kg is not reached,** see [High or low](#high-or-low-the-count-so-far).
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
| Shaking for years | First own frequency 30 Hz or more, above wheel hop at 10 to 15. No soft rubber | ASSUMED | The pack thread has 36 Hz with its high tubes. **Not counted for the low tubes;** fatigue not done |
| Pulled along, across, up and down | 20 g, 8 g, 4.5 g with one bolt missing: 36, 15 and 8 kN for 185 kg | Older crash sheet and SAF-08; more than the UN's middle truck | Tubes along the road 237 of 700 N/mm². The angles they hang on, one of four missing: 170 along and 272 across of 355, by hand. Bolts and rail not counted |
| Stone, bolt or rope from below | 150 J on a 30 mm ball, battery untouched | China's test; a snapped anchor test rope stores 134 J | **On the older guard yes:** 11 mm, 47 are there now. Stones under 20 mm fly through the slots, about 10 g and 3 J |
| Jack in the wrong place | 45 kN on 50 x 50 mm, battery untouched. 44 lifts the whole house under its middle, 31 one side at the guard's edge | Separate reader's sum | **By hand yes:** guard 47 kN, edge with rim 34, tube holds 20.0 kNm and needs 15.9. Little to spare, still to be simulated |
| Sliding over a kerb | 30 kN up with 15 along, on 150 x 150 mm | ASSUMED | Older guard yes, 7 mm over 550. The new one is shorter, but slotted |
| Something solid at 55 mph from ahead | A 5 kg draw bar has 1,500 J, enough for 2.1 mm of plain steel. Front lip sloped 30° | Hand sum | On paper; still to be simulated |
| Hit from the side | UN push of 100 kN carried by the rail | UN R100 | The push yes: the rail gives way at about 210 kN. **It takes that over some 50 mm before it cracks, so 10 kJ: a car at 19 km/h, a pickup at 16.** Faster isn't held, whatever the space beside the battery. **New and not shown:** the tubes would pass a push on past the battery, about 590 kN before one buckles, but they sit low and the rail meets them only with its lowest 20 mm |
| Hit from behind | 300 mm of soft room before anything hard, and the rear guard bar | UN R100, borrowed | 591 mm from battery to the back of the guard bar (EPT 611), 514 to the body; from the rear tube 511. See [below](#the-rear-tube). No speed is proven |
| Torn tread, 4 kg | 1,200 J in rubber, spread over 100 mm | Hand sum | The rail stands between. Underside like the ball. Repeated beating still to be studied |
| Wading and hose | The two US water tests | FMVSS 305a | Water of 15 cm stays under the guard (309). The hose hits the battery's own case |
| Flood | 1 m of water for 2 hours, also salt | China's, longer | **No.** Only the battery's own case counts: EPT's IP65 means spray, RoyPow's IP67 a short dip |
| Hot road, 70 °C | Pack warms by less than 1 K an hour | Hand sum | **No:** 3.6 K an hour bare. The cooling loop has to take it |
| Frost, -20 °C | Hold 8 °C with 130 W or less for both | Hand sum | **No.** An open battery has no jacket. The cooling thread has to say what is possible |
| Tyre fire, 60 minutes on both sides | Cells under 80 °C and the battery still hangs | Asked by the bed fire thread | **Unmet:** cells about 5 minutes, rail 21 to 35 |

**The ground:** lowest point about 309 mm. The axle tubes hang at about 309 and the main rails at 395. Behind the last wheel a ramp of 28° clears the battery; the body's own tail touches first, at about 19°. **But with one flat tyre and that wheel pushed up to its stop only about 104 mm are left, less than a 150 mm kerb.** So the guard must be able to slide, not only to miss.

### The gas pipes' guard under the sun-side rail

New place in DEC-055 (`gate2/floor-pack` d0c3a3f): underside 290 mm, room x 4,420 to 4,660. By hand, review still due.

| Change of slope that just touches | Wheels at rest | Wheels pushed up 75 mm |
| --- | --- | --- |
| This guard, from the wheel's middle, 150 mm behind its axle tube | 15.9° | 11.9° |
| The same, counted from the axle tube, the careful way | **14.0°** | 10.4° |
| The rail's tail, careful way | 16.6° | not used |

**So this guard now touches before the tail.** But the front end sets the limit: the raised part meets the truck at about 6° (SAF-28, `gooseneck.md`). At 6° this guard still has 183 mm, 108 with the wheels pushed up.

- **Limit, provisional: no change of slope over 1 inch in a foot, 8 cm in a metre, about 4.7°,** at walking pace. Steeper: don't drive in. This is not a proof for the front: the 75 mm asked there end at 1.5°, so somebody watches the gap between truck and house.
- **Curbs:** 150 mm pass under it with 140 to spare, 65 with the wheels pushed up. **With one flat tire and its wheel on its stop only 85 mm are left:** no curb and no driveway until the wheel is changed.
- **It needs stiff bars.** The pipes lie in a slit: 13 mm above the guard's underside, 9 mm below the rail. A knock that bends the guard presses them against the rail.
- **Shape:** three flat steel bars 8 x 40 on edge, across the road beside and between the pipes, undersides at 290, one of them the front edge; the slotted sheet between them; sloped lips of about 30° in front and behind. One bar takes 10 kN in its middle (293 of 355 N/mm², bends 0.4 mm). About 1.9 kg for the bars.
- **Not a rest for the house and not for a jack.** The 10 kN are our own choice. Fixing to the frame, room for the lips and the clash check are open.
- **After any scrape:** look at it, and blow test the pipes before anyone sleeps in the house.

### The rear tube

**Yes, the rear cross tube is a hard part.** Behind it are 511 mm to the back of the guard bar, 69 less than the 580 mm we asked for. That number was our own rule of thumb, for the battery and with nothing hard between; it is no law and no test value. What it should secure is 300 mm of soft room, and about 410 are left between tube and bar if the bar is 100 mm deep (ASSUMED).

- **High tube (558 to 638 mm):** the bar, from 560 up, would hit it first. It passes the push into the rails, and 20 mm of air are left to the battery.
- **Low tube (336 to 416):** the bar passes over it and meets the battery itself, after about 490 mm. A low bumper meets the tube.
- **If 580 to the tube is kept as a rule,** half B has to go 69 mm forward. It can't: its front tube already stands behind the cross-member at room x 3,703. Then that cross-member would have to be the front tube as well, which gives about 80 mm. For trailer and pack, only if the crash simulation asks for it.

## One piece: tubes, guard and battery

- **Two closed steel tubes for each half,** 80 mm high, 60 wide, 4 thick, strength 700, across the whole width, 565 apart, 336 to 416 mm above the road. The pack thread has the same tubes in the same places, but at 558 to 638 mm; there they carry only the battery, over end plates, and the guard needs holds of its own.
- **They hang on eight steel angles** at the webs of the rails, 100 x 50 x 8. These replace the aluminium angles. With 6 mm and 185 kg they would be at 363 of 355 N/mm² (separate reader).
- **Battery:** on two angles between the tubes, 20 mm of air all round, straps over it. **Guard:** bolted under both tubes, so both its ends are held, in front and at the rear; no clamps on the axle tubes. 47 mm of air up to the battery instead of 20, because no board lies on it any more. Lowest point about 309 mm.
- **Room:** the front bay is 627 mm long and this needs 625. RoyPow and EPT fit the same frame.
- **A jack of 44 kN right under a tube's middle** gives 673 of 700 N/mm² and springs it about 14 mm. The battery goes along; of the 20 mm of air above it 6 remain.
- **Open area of one half:** 0.32 m² beside the guard and 0.10 in its slots, 52% of the underside, and 0.35 m² over each tube to front and rear. For one cell's gas that is enough if both ends stay free (bed fire thread: about 0.04 bar if it lights, 0.27 with the ends shut). For a whole battery everything is still to be shown.
- **Weak point: a hit from the side.** High tubes meet the rail in the middle of its web, low ones only at its lower edge, so the rail may roll over them. If the simulation says so, the tubes go back up and the guard hangs from them on longer angles; that costs an estimated 10 to 20 kg.

### High or low: the count so far

**By hand low tubes pass 100 kN from the side, but with nothing sure to spare; one light strut for each half gives the margin. High tubes fail as drawn and need more steel at the rail. Low is about 27 kg lighter.** Both counted the same way: a 600 mm wide plate pushes on the rail's outside, half on each flange; plastic, aluminium 240 N/mm² with no weld near. Nothing simulated.

| | Low, 336 to 416 mm | High, 558 to 638 mm |
| --- | --- | --- |
| **What fails first** | The rail's upper flange: it bends between the cross-members, 1,100 mm apart | The rail's thin web: the tube pushes through it |
| **At how much, as drawn** | **100 to 174 kN:** 174 if the flange's ends are held fast, 100 if they can turn, and nobody has shown which. First yield at 99 | **About 70 kN** (51 kN a tube by a separate reader, one tube can get 73 of 100). Beside a weld about 33 |
| Next weak place | The tube's end, only 21 mm high on the rail: 90 kN; it gets 50, or 72 if the push comes at 480 mm | The rail rolls, because the tube's middle is 51 mm over the rail's |
| **Lightest cure** | **One strut of 50 x 50 x 3 for each half at the rails' top, 13 kg for both: 135 kN even if the ends can turn. We take it** | **Two steel angles 100 x 50 x 6 at each tube end, one on each side,** as high as the web and tight between both flanges: 150 of 355 N/mm² at 100 kN. Then the rail itself is the limit, about 210 kN by hand. A push low down, 480 mm, also rolls the rail with 12 kNm; the tubes hold that, the bolts aren't summed. One angle isn't enough: it twists |
| Whole battery, EPT / RoyPow, on the pack thread's list of 05:35 (546 / 586) | **about 517 / 557** | about 544 / 584 |
| Open ends for gas | 0.35 m², 0.25 at the end with the strut | 0.27 m² |
| Jack at the guard's edge | Straight into the tube | Over 20 posts |
| MG RS230 | Doesn't fit: its tubes would sit under the rail | Fits with 30 mm of air over the guard |

- **We recommend low for RoyPow and EPT.** The cars' speeds given elsewhere, 14 to 19 km/h, are for a hit at one point and are the worst case for low tubes.
- **We don't count on the joint of floor and rail** to hold the rail's top. If it does, that is reserve.
- **Low against high, kg:** tubes 53.4 against 55.3, steel angles 22.1 against 33.2, frame 24 against 40, guard 34.2 both, posts with heads 0 against 21, struts 12.8 against 0, second holds 4 both, the frame's own cross-member at 3,703 11 against 0. **161.5 against 188.**

**Where the 100 kN come from, and what the rules ask:**

| Rule | Side | For a trailer like ours? |
| --- | --- | --- |
| UN R100, battery test | **100 kN on the battery itself.** We borrowed the number and put it on the rail, so that the battery feels nothing. Only for cars and vans (M1, N1), and the force may be replaced by one from the car's own crash data ([Australian copy of the rule](https://www.legislation.gov.au/F2023L01529/asmade/2023-11-20/text/1/pdf), read in part). The plate of 600 mm is from memory | No, cars and vans with electric drive |
| [UN R73](https://digitallibrary.un.org/record/665146/files/%5BE_%5DECE_TRANS_WP.29_GRSG_2009_18-EN.pdf), side guards of lorries and trailers | **1 kN** on a disc of 220 mm, bending 150 mm at most. For cyclists and people on foot, not for cars | Classes N2, N3, O3, O4 in countries that use UN rules; not the US |
| US side underride | **Nothing.** "There are currently no Federal requirements for side underride guards on trailers" ([notice of 2023](https://www.govinfo.gov/content/pkg/FR-2023-04-21/html/2023-08451.htm)). Tests with cars were run at 35 and 40 mph (56 and 64 km/h); no force is given | Under study for new trailers over 10,000 lb |
| FMVSS 305a | No crash test over 4,536 kg | Trailers not named |

So **100 kN is our own choice,** a hundred times the published side guard for trailers, and far below what a car at 35 mph brings. It stands for "the battery isn't touched in a slow hit", no more. **Low tubes are adopted provisionally** for RoyPow and EPT (coordinator, 05:37 UTC).

- **From the separate reading, taken in for both:** steel angles, never aluminium; a second hold at every tube end that alone carries the half at 4.5 g, 8 kN. A hook inside doesn't work, because the rail's flanges point outward: a strap to a steel cross-member, or right round under the rail from outside, clear of tyre and shield; slots of 12 x 50 mm every 30 mm instead of 20 every 50, so that no rod of 15 mm gets through (open area the same; the prepared simulation still has 20); 185 kg for one half instead of 160.
- **A jack springs the tube 14 mm, and 6 mm above the battery lies the fire floor.** Posts can't lead it to the tube's ends without another beam. So the battery hangs 10 mm lower: 16 mm above it, and 37 or 30 over the guard. After any jack mark: look at the fire floor.

### Tubes high: the pack thread's pick

Tubes at 558 to 638 mm, 80 x 60 x 2.5, guard on hangers below them (`gate2/floor-pack` 76b739d). **Better in a side crash:** the push runs from rail to rail at half the rail's height. One tube buckles at about 400 kN, so 100 kN pass. **On one condition: the tube's end touches the rail's web,** over a thin plastic plate. Then angles and bolts take almost nothing. The 21 N/mm² we gave for the web were wrong: they counted the hollow tube as solid. Its wall presses with 95 N/mm² at 4 mm, and the web bends (separate reader), so it needs the steel angles above, fitted tight. With a gap, angle and bolts would have to carry 100 kN, and they can't.

**High tubes shut the top of both ends.** The tube reaches to 1 mm under the fire floor, so nothing is open over it. Below it 0.27 m² are left at each end with the posts and 40 mm of air over the guard, 0.24 with 20 mm, instead of the 0.35 the bed fire thread counted with. And about 30 litres under the fire floor, between the tubes, have no way out upward. **Counted again by the bed fire thread: still open enough for one cell, about 0.05 to 0.06 bar.** The 30 litres stay burnable, so no plug, joint or switch there.

**Condition in both layouts: the ends stay free.** No drain, cable, box or cover there, and a look for snow, ice and mud before every night.

**Still to be solved: a jack at the guard's front or rear edge, in the middle of the house.** The tube's 461 N/mm² in the pack list holds only if the guard hangs at its corners, and then its edge must bridge 858 mm with 9.4 kNm, without any beam there. Two ways out, about equal in weight:

- **Posts along each tube,** five of 40 x 40 x 3, because a jack pushes them, it doesn't pull: 16 kg instead of 6 for hangers. The tube then needs 4 mm of wall instead of 2.5 (holds 20.0 kNm of 15.9; with 2.5 only 13.1): 17 kg more. **Together about 27.**
- A beam along both edges of each guard, estimated 20 kg or more, and it hangs lower.

**With no board on the guard, RoyPow and EPT have room to spare:** the lowest point is 335 and 332 mm. The guard should hang 20 mm lower, with 40 mm of air instead of 20.

**A thinner guard for the MG RS230** (288 mm high, guard ends at 294): 20 mm high in all instead of 27 bends for good at 30 kN of 45, too weak. With 2.5 mm steel and runners every 80 it holds 48 by hand and costs about 7 kg more. But it is softer, and only 20 mm of air are left. **With 30 mm of air, which the bed fire thread accepts, we agree provisionally:** the older guard moved 13 mm, slots may add some, a guess of 20 at most. The simulation must show less than 25.

## The guard

**Replaced for DEC-055 on 2026-12-25: see [A stronger guard](battery-guard.md).** What follows is the record of the older guards.

**Drawn now:** 2 mm steel of strength 700, 625 x 870 mm for each half, closed runners 25 deep and 40 wide every 100 mm, slots of 20 x 50 mm between them, a flat steel rim of 50 x 6 on both side edges. By hand, with loose ends, it bends for good at 47 kN, at the edge at 34 (16 without the rim). **Bare bars without a sheet would be heavier:** a jack then stands on one bar alone, about 20 kg a half instead of 14.

**What the slots let through:** small stones, wire, spray, and flames from fuel or rubber burning on the road below. Nothing under the battery stops those.

First look at an older guard without slots: one bay of 550 mm between two cross tubes, slow push, plastic, large movements (SIMULATED, CalculiX, `guard.py`).

| Build, runners 25 mm deep | kg/m² | Jack between runners, 45 kN | Jack on a runner, 45 kN | Kerb, 30 kN | Ball, 150 J |
| --- | --- | --- | --- | --- | --- |
| Steel 700, 1.5 mm | 18.9 | 20.6 mm | 14.9 | 10.5 | 13.8 |
| **Steel 700, 2 mm** | **25.1** | **13.1** | **12.0** | **6.8** | **11.2** |
| Steel 500, 2.5 mm | 31.3 | 13.0 | 10.8 | 5.7 | 10.4 |
| Aluminium planks, 5 mm | 21.1 | 13.7 | 10.2 | 5.2 | 9.4 |
| Steel 700, 2 mm, runners 40 deep | 28.1 | 9.5 | 8.3 | 2.5 | still to be run |

- **Given up:** 2.5 mm steel over 770 mm, clamped to the axle tubes (16.4 mm between runners, 14.2 on one, coarse mesh, ends held; 2 mm steel 21.4). Its rear end had nothing to hold it, the clamps hung lower than the guard, and the free edge failed by hand.
- **Not aluminium:** as stiff and 4 kg/m² lighter, but gone in the first minutes of a tyre fire.
- **Ends that can slide** instead of being held fast change little: 13.3 and 12.4 mm over 550 mm with 2 mm steel (`guard-loose.txt`).
- **A finer mesh** (10 mm instead of 14) gives 13.2, 12.3, 7.1 and 11.4 mm for the four cases, at most 5% more (`guard-10mm.txt`).
- **The gap stays air.** Wool or foam there holds salt water and shuts in gas.
- **A dent deeper than 5 mm still means a new guard:** bent steel holds less the second time.
- **Against the hand sum:** a bare sheet pushed in by 150 J gives 7 mm by the membrane rule for 3 mm steel; the model gives 11 for 2 mm with runners that bend as well. The same size.

### The guard runs to repeat

On the project's computer, with CalculiX on the path or its full path in the variable `CCX`. Each writes to `sim/floor-pack-road/rerun/` and prints its own comparison; more than 5% apart is marked.

| After `python sim/floor-pack-road/guard.py` | Compared with | Main values expected, mm |
| --- | --- | --- |
| nothing | `guard.txt` | 2 mm steel: jack 13.1 and 12.0, kerb 6.8, ball 11.2 |
| `10` | `guard-10mm.txt` | 13.2, 12.3, 7.1, 11.4 |
| `14 loose` | `guard-loose.txt` | 13.3 and 12.4 |
| `16 long` | `guard-long.txt` | 21.4 and 17.7; with 2.5 mm 16.4 and 14.2 |
| `14 new` | **still to be run:** the guard drawn now, 2 and 1.5 mm, with its edge | Guess 10 to 20. Pass: nothing torn, under 35 (18 for the MG) |

**Push from the side on the rail,** `python sim/floor-pack-road/side_push.py`: twelve runs, two at a time. **Still to be run;** only mesh and loads were checked. `low` or `high` runs six of them, `write` only writes the input files. It writes `rerun/side_push.txt`.

Each layout is pushed on a plate 600 mm long up to 250 kN, in three places: between the tubes at half height, on a tube at half height, and on a tube at 480 mm over the road. Each line prints PASS or FAIL, movement and strain at 100 kN, the force at first yield, at 25 mm and at tearing, and the forces on the stops.

**Pass:** 100 kN reached, less than 25 mm inward (30 mm are free beside the MG), strain under 4% (torn at 8). The 100 kN is our own choice.

| Layout | By hand, kN | Expected |
| --- | --- | --- |
| Low tubes | 100 to 174 | Near the mark, may fail |
| Low tubes and strut, the design now | 135 or more | Pass |
| High tubes on the bare web | about 70 | Fail |
| High tubes, two steel angles at each end | about 210 | Pass |

**Left out:** welds, bolts and tubes that give, so the runs are too kind there; the house floor on the rail, so they are too strict there. A PASS says nothing about the joints.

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

- **All but the first line are given up.** Board round the battery makes one failed cell take the whole row, and it closes the space gas has to leave by (spread and bed fire threads). The lines stay as a record.
- **Third state:** 25 mm of board on the outer face of each rail along 2.0 m at the wheels and 10 mm on the inner face, both sealed in thin steel or foil because water ruins the board (from memory). No skirt, nothing under or round the battery. The rail hides the battery from the tyre down to 395 mm above the road; the battery's underside is at about 383.
- **Flames come in below the rail and from both ends.** Then the bare line counts, "from below": 80 °C after 5 minutes, 130 after 14, for gas of 650 °C along the whole underside. That is on the bad side. **A tyre fire that isn't put out in minutes must be taken as a battery fire.**
- **No single shield does both jobs.** One that stands off with moving air draws in flames through the same gap; one that shuts itself in heat, with strips that swell, is a closed box again. Neither is shown.
- **The rail.** Bare aluminium beside the tyre reaches 200 °C, where it starts to lose much of its strength, in about a minute by a rough sum. With 25 mm outside, until 200 °C:

| Fire gas on the inside | Inner face bare | Behind 10 mm | Behind 25 mm |
| --- | --- | --- | --- |
| 300 °C | 7 min | 35 | 43 |
| 500 °C | 3 | 26 | 37 |
| 650 °C | 2 | 21 | 32 |

- **So 60 minutes are not reached.** The hanger plates, the end angles and the lower flange are heated too and aren't in the sum. The tubes are steel.
- **If the battery itself burns,** an aluminium tray reached 340 to 490 °C in the spread thread's model. The battery now hangs on steel.
- Plumbing's foamed plastic drain beside the front half and its plastic tank ahead of the axles would feed such a fire.

**A lighter way, for the owner and a fire engineer to judge:** no fire shields, only the warning in the cab. It saves about 19 kg. On the road nobody is in the house, so the people leave the truck and lose the house and the battery. It puts more on helpers and on whatever stands near, and it needs an hour's wait after a hot drive before anybody goes in. **We don't recommend it before the warning is shown to work.**

## The parked house, with people asleep

**A burning wheel is a fire at the wall, not only at the battery.** The wheels stand at room x 2,420 to 4,040, on both sides.

- **How it can start:** a brake or bearing still hot after the drive, dry grass or leaves, a barbecue or a neighbour's fire, arson. How often: still to be found.
- **How high:** about 1.9 m of flame for one tyre and 2.8 for two, tips 1.5 and 2.3 m above the floor (CALCULATED from the 900 kW test; half of it for one tyre ASSUMED). The wall and the garden window above the wheels stand in it.
- **How it gets in: through the windows, long before the floor.** NIST burnt tyres on a real bus ([paper of 2012](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=911549), [first two tests](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=911743), both read through a reader that sums up). Counted from a tyre that burns steadily by itself:

| Outside of the bus above the wheel | Window gave way after |
| --- | --- |
| Plastic fender and glass fibre panel, as built | **4 min 40 s and 6 min 3 s**; a third time 6 min 39 s in the text, 11 min 19 s in the table |
| The same with a steel deflector | 9 min 48 s |
| The same with a coating that swells | 32 min 26 s |
| **Steel fender and panel** | **Not in 41 min.** Stopped because it was 600 °C behind the panel |

- **What that means here:** the windows were laminated double panes and their height over the tyre is not readable, so the minutes don't carry over. The order does: **what is outside above the wheel decides.** Metal alone isn't enough, the wall behind it must not burn. After the window broke, nobody could have survived after 7 minutes near the fire and 11 anywhere inside.
- **Ways out:** the front door ends about half a metre ahead of the door-side front tyre. **With that wheel burning, take the front door as lost.** The bed windows are 3 m and more ahead of the wheels, on both sides: go out on the side away from the fire. The rear glass door is about 0.8 m behind the rear tyres.
- **Then the battery:** it may join in after 5 to 15 minutes, with poisonous gas. So everybody is out and 40 m away first, and nobody looks for the cause.

| What could help | Judgement |
| --- | --- |
| **Bare ground: gravel, stone or concrete, nothing that burns, 1.5 m round the house and under it** | **Yes, first and cheap.** 5 ft is what US fire services ask round any house ([fact sheet](https://tfsweb.tamu.edu/wp-content/uploads/2025/01/FirewiseFactSheetsImmediateNoncombustible-Zone_wLogo.pdf)). It stops grass and leaves, not a hot brake |
| **An hour's wait after a drive, then a hand near each hub, before anybody sleeps** | **Yes.** Costs nothing; the hour is ASSUMED |
| **Hub and tyre sensors stay awake when parked and sound the siren at the beds** | **Yes.** The same sensors as for the cab, and one for hot air beside each wheel, 60 °C: a grass fire doesn't warm a hub |
| Cloth or plastic wheel cover | **No.** It burns |
| Steel cover over each parked wheel | Perhaps, against embers and grass. Useless against a hot brake, and it hides one. The underside must stay open. Still to be worked out |
| Cladding that can't burn above the wheels, and no window there | **Cladding yes,** by the bus tests. The garden window is above the sun-side wheels: for shell and layout |
| Skirt round the parked house | **No.** It would shut in the battery's gas |
| Taking the wheels off | No. It needs stands and costs the way of leaving by truck |

**What tells the people, and how soon?** Not the smoke alarm inside: it comes late, because this fire is outside. A heat sensor in the air does: **one at each of the four wheels and two under each battery half,** above the guard, wired straight to the bedroom siren, with their own small battery and without the home server.

| Air at the sensor | It passes 60 °C after |
| --- | --- |
| 650 °C, full flames | 2 s |
| 300 °C | 5 s |
| 150 °C, a fire growing beside it | 11 s |
| 100 °C | 21 s |

CALCULATED for a thin steel probe that follows the air in 30 seconds (ASSUMED), from 20 °C. With a second reading to confirm: **siren within 30 seconds after hot air reaches it.** That leaves about 4½ minutes until bare cells pass 80 °C and 13 until 130, counted from full flames. A growing fire leaves more. A flame that misses every sensor isn't in this. A silent sensor shows amber, and nobody sleeps in the house until it works.

**Out in time?** By the bed fire thread's page (`wheel-fire-sleepers.md`, `gate3/bed-fire-simulated` 3bd4bac) both are on the ground after 66 to 87 seconds in the middle and 131 at the slowest 1 in 100, through the bed window away from the fire. Against the battery's 4½ minutes that leaves time. **Still to be shown for the garden window over the wheels.** Its rules are part of ours: a siren with its own sound, the window to use lights up by itself, the same signal shuts the bed door, and **without a working sensor at every wheel nobody sleeps in the house.**

### The smallest package against a wheel fire at night

**Not an hour is needed but about 3 to 4 minutes:** 30 s until the siren, 131 s until the slowest are on the ground, 188 until they are 40 m away. Once they are out of the bed window, smoke inside no longer reaches them. So **about 160 s have to be held at the beds.** Hand sums.

| Step | What it does | kg |
| --- | --- | --- |
| **1. Siren from the wheel sensors, and the bed door shuts itself** | Decides, not the glass. After the glass is gone perhaps 3½ minutes remain until nobody could live near the fire: the bus tests' 6 minutes, scaled to our 33 m³ against some 58 (ASSUMED). The shut door is the reserve | 0 to 1, a seal round the door |
| **2. Fire curtain inside the garden window, falls by itself with the siren** | Closes the hole after the glass has gone | about 12 |
| 3. Window off the wheels | Only if a real fire shows that 1 and 2 aren't enough. Costs three quarters of the glass | lighter |

**Decided by the coordinator, provisional: step 1 is adopted.** Step 2 stays the first improvement but isn't in the plan yet: 12 kg, review still due, and garden must say whether the trays can move 40 mm. Step 3 waits for a real fire.

**This is the joint proposal with the windows thread** (`window-over-wheels.md`, `gate2/wind-on-glass` 3633372; its curtain still to be reviewed). By its sums the glass can be gone 124 seconds after full flames of one tyre and after 70 to 80 of two. A steel shutter has no room inside; the curtain needs the root trays 40 mm off the wall.

**In time?** Counting the window as open 60 s after full flames, 60 and about 210 make 270 s, against 161 for the slowest on the ground. That rests on our rough scaling, so it is **still to be shown.** Also still to be shown: how tight the bed door is (DEC-046; SAF-14 still forbids a tight one), whether our own light curtain holds flames, how fast the burning foam wall smokes.

### A steel field on the wall above the wheels

**Worked out, not adopted (coordinator, 05:37 UTC):** by itself it buys nothing while the window beside it breaks first. The idea is a field that can't burn over each wheel pair. Our wall is glass-epoxy over foam, so it stands on the bad side of NIST's test. CALCULATED by hand from ASSUMED values (`hand.txt`).

- **Build:** 0.5 mm stainless steel, 25 mm of rock wool that drains, then the wall's skin. **It must sit in a recess of about 30 mm:** the body is 2,420 mm wide and 2,438 are allowed, so only 9 mm a side are free.
- **Where first:** on both sides from the wheel arch to the garden window's sill, 0.72 to 1.64 m above the road, room x 2,120 to 4,340, and the floor's underside over the tyres. **6.3 m², about 42 kg.** The flame of one tyre reaches about 2.3 m: fields up to 2.6 m, beside the window and on the door side, make it 9.2 m² and 61 kg.
- **Bare steel isn't enough.** With 600 °C behind the panel, as in the test:

| Behind the steel | Foam at its limit of 75 °C after | Wall skin at 300 °C, may light, after |
| --- | --- | --- |
| Air gap only | seconds | about ½ minute |
| 10 mm rock wool | ½ minute | 4 minutes |
| **25 mm rock wool** | **2 minutes** | **12 minutes** |

- **What it buys:** about 12 minutes before the wall behind may light, counted from a hot panel. People need 87 to 131 seconds to the ground. The foam melts early, so the wall is lost, but the people aren't in it.
- **Lighter and thin enough for the 9 mm: a coat that swells in heat, 3 mm, about 23 kg.** In a [laboratory test](https://pmc.ncbi.nlm.nih.gov/articles/PMC5455531) at 50 kW/m² the back of a glass-epoxy sheet reached 180 °C after 166 to 222 s, bare after 76. 1 mm helps little. One of three coats lost its effect after a day in water, and weather wasn't tested. Second choice.
- **The window stays the weak point.** One tyre's flame covers its lower 0.7 m. In [tests](https://link.springer.com/article/10.1007/s10694-024-01656-z) plain glass cracked after about 1 MJ/m², double panes with a plain back pane after 2.5 to 10, with a tempered one after 9 to 17.5. In full flames of 30 to 60 kW/m² (ASSUMED) that is **17 to 33 s, 42 s to 5½ min, and 2½ to 10 min.** Cracked isn't fallen out. Triple glass with a laminated inner pane was not in the tests.
- **For the window, in this order:** 1. no window over the wheels (layout: it would have to end at x 2,120 instead of 3,515); 2. a steel shutter inside, shut every night, 2.8 m² and about 16 kg, which holds flames back after the glass goes, but gets hot; 3. tempered outer pane. An outside shutter has no room for the road.
- **So on the sun side the field alone doesn't show enough time.** On the door side there is no window, and there it does its full work.
- **For shell:** recess, fixing, water behind the steel, cold bridge. **For weight:** 42 kg, with the shutter 58, on a house that is over its limit.

## A warning that reaches the driver

Nobody is in the house on the road, so its own alarm helps nobody. SAF-31 already asks the cab to know within 60 seconds when a tyre is 20% low or a hub is 30 °C hotter than the others or above 110 °C.

| Sensor | Amber: slow down, stop at the next safe place | Red: stop now |
| --- | --- | --- |
| Pressure and heat in each of the four tyres | 10% low | **20% low** (SAF-31) |
| Heat at each of the four hubs, wired | 20 °C over the others | **30 over the others or above 110 °C** (SAF-31) |
| Heat of the air beside each half, 4 a half | 50 °C | **60 °C, or 5 K a minute** |
| Battery's own cell alarm, gas or water at the battery | any fault | **any alarm** |
| Sensor or display silent for 30 seconds | **amber, never "all well"** | |

- **Two ways to the cab:** a wire of its own beside the trailer plug and a radio link; losing one shows amber. Its own small battery. It doesn't run through the home server.
- **A tyre's own sensor doesn't see a hot bearing;** hubs need their own.
- **The hub and tyre sensors are the real warning.** Bare outer cells pass 60 °C about 2 minutes after full flames, so sensors at the battery come late.
- **Red means:** off the road, away from houses, trees and other people. Everybody out, 40 m away and out of the wind, call 911, say "lithium battery". Uncouple only if there is no smoke or flame. Limits, except SAF-31's, are ASSUMED. The guides thread owns the words on the cards.

## Water, salt and years

- **There is no tray any more: the battery's own case keeps water out.** For EPT that is spray only. Plugs need covers of their own; salt and road dirt lie on case and valves. Whether a maker allows that is open.
- **The gas pipe** must not lead rain and dew down to the battery's valves.
- **What failed in real floods:** of [ten flooded electric cars](https://nhtsa.gov/sites/nhtsa.gov/files/2024-02/16180-NSR-231214-003_SAE_Teardown%20Analysis%20of%20Flood-damaged%20Evs-tag.pdf) opened after hurricane Ian, five had water in the main battery space. The ways in were breathers stuck open or pushed out, gaps in the lid's seal, and plugs that weren't locked. So: plugs that lock, and a yearly look at the case's own breather and seal.
- **Metals:** stainless battery case, coated steel tubes and guard, and aluminium rails touch only over plastic pads and sleeves. Rinse from below after salted roads.

## Weight

CALCULATED, both halves together (`hand.txt`), every line once. Pack list: `gate2/floor-pack` db2d5bc, 507 kg with EPT and 527 with RoyPow. It holds our second state in full, 82.9 kg.

| kg | Pack list | Now |
| --- | --- | --- |
| Cross tubes | 43.5 | 47.8, thicker wall |
| Angles at the rails | 13.6 | 22.1, steel, longer, 8 mm |
| Open frames | 40 | 24, their end plates are not needed |
| Guard | 41.4 | 28.3 with slots, 5.9 for the rims |
| Its clamps and rear hangers | 10 | 0, bolted to the tubes |
| Fire board on the guard | 7.1 | 0, it would shut the frame |
| Rail shield, outside | 16.4 | 12.8, no skirt |
| Rail shield, inside | 6.0 | 6.0 |
| Struts at the rails' top | 0 | 12.8 |
| Second holds, frame's own cross-member at 3,703 | 0 | 15.0 |
| Warning in the cab | 2.0 | 2.0 |
| **Together** | **180.0** | **176.7** |
| **Whole battery, EPT / RoyPow** | **507 / 527** | **504 / 524;** with what the pack thread has added elsewhere since, **517 / 557** |

- **Our 455 kg of the second state** held the rail's outer shield once and **not the angles, 13.6.** It also rested on a pack list without cross tubes; so it was too low.
- **The house with everything aboard stays over its limit:** by the pack thread's sum about 5,726 kg with EPT and 5,746 with RoyPow against 5,670. On the road, with belongings in the truck, about 5,583 and 5,603 (weight thread's basis, being renewed).

- **This table is for low tubes.** It compares with the older pack list.

**Can it be 400 kg? No.** With EPT, batteries, box, cables, gas pipes, fire floor and second mouths alone are well over 300, rail shields and cab warning 21, and the parts that hang and guard the battery about 150. Even without any guard it stays far above 400. The way there is fewer parts or a smaller battery: see the pack thread's `floor-battery-ways.md`. That is the owner's choice.

## Tests on the computer still to do, then for real

| | Test | Pass |
| --- | --- | --- |
| Done, first look | Jack, kerb and ball on the older guard; tyre fire in one dimension | above |
| 0 | The five guard runs on the project's computer | see the table there |
| 1 | Tubes, guard, battery and rails together: 20, 8 and 4.5 g with each bolt missing in turn; first own frequency; tubes of 4 and 3 mm | under yield, 30 Hz or more |
| 2 | A jack of 44 kN under one tube, and one wheel 100 mm up | battery case not pressed |
| 3 | Side push of 100 kN and a car at 20 and 30 km/h: does the rail roll over the low tubes? | battery not touched |
| 4 | Rear push on the guard bar, with the bent gas pipes and the rear tube high and low | battery not touched |
| 5 | Life: 80,000 km at 0.20 g, and 0.30 | three times the life |
| 6 | Tyre fire in three dimensions with beams, bolts and pipes | minutes until cells pass 80 °C, until the battery drops, until flames reach the window above |
| 7 | Drop of a draw bar on the front lip | battery not touched |

**Only real tests show:** the ball and the jack on a real guard, shaking, salt mist, hose, a burning tyre beside a loaded frame, and samples of board and skin in fire and after wetting. First without cells.

## What the owner checks

- **Before every night:** both ends of each battery bay free of snow, ice, mud and leaves.
- **Before every trip, 2 minutes with a lamp:** no dent, no drip, no torn skin, drain holes open, all four hubs and tyres green on the cab display.
- **At the first stop after 25 to 50 miles:** hand near each wheel, not on it. One hotter than the rest: don't drive on.
- **Lift only at the painted points on the rails. Never under the battery, its guard, its tubes or the axle tubes.**
- **When parked:** nothing that burns within 1.5 m of the house or under it. Nobody sleeps in it in the first hour after a drive.
- **Once a year, a workshop:** bolts by torque wrench, bent tubes, dents over 5 mm, battery case and plugs, insulation reading, sensor test with a heat gun.
- **Any of these and nobody sleeps, charges or stands near it:** a crash, a hard knock from below, water over the guard, a wheel or brake that smoked, a tyre that burst beside it. It also isn't parked by a house. A trained person opens it, not the owner.

## Settled between the threads

- **Ahead of the wheels is given up.** Better for tread and rear crash, but fire says no: it takes the front door and is 1.8 m from the nearer bed window. The ropes of the anchor test cross there as well.
- **Wider battery, 1,220 mm:** 140 mm are left beside it instead of 296. The rail gives out after some 50 mm, so the proven speed is the same 19 km/h; what is lost is the reserve after that. The side crash alone doesn't rule it out.
- **No board round the battery, open frame:** bed fire thread and coordinator, 05:19 UTC. Our tight shield, the skirt and the board on the guard are gone, and the folding arms with them.

## Open

1. **Trailer:** four low tubes hung from the rail webs; rail shield on both faces; painted lifting points of 28 kN each; the cross-member at 6,140 beside half B. Its newest frame has cross-members at 4,970, 6,140 and 7,100 and no crossed flats.
2. **Pack:** agree to the low tubes; where straps and brackets may hold either battery; the opening it needs; the bend in each gas pipe (a straight one pushes with about 13 kN).
3. **Plumbing:** tank of up to 193 kg just ahead of the front half. In a hard stop it slides over the front axle tube toward the front half: it needs its own stop.
4. **No crash speed, no life and no fire of battery and rail together is shown.** A crash engineer and a fire engineer have to judge.

## Checks

- **First and second state were read separately** (ground anchor thread, hand sums, no run repeated), five findings each. The worst: a jack under one cross tube; fire gas inside the rail; 19 instead of 30 km/h; then no rear hold for the guard, a free edge that fails, a gap used up, clamps lower than the guard, a house over its limit. Guard and battery on common tubes are the answer to the four about the guard.
- **The high tubes were read too, 8 findings** (`open-frame-hanging-review.md`), taken in above. **The side push was read once more** (`three-ways-hanging-review.md`): 100 instead of 174 kN if the flange can turn, stronger angles, no hook inside; all taken in. **The strut, the new weights and the parked house's package are still to be read by anyone but the author.** To look at first: the low tubes in a side crash, and the angles they hang on.
- `tests/test_floor_pack_road.py`: 5 passed.
