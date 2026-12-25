# What could buy time in a fire?

**Result: no set we found reaches the 3 minutes of SAF-10 in every fire, in either house.** The best buildable set is a sealing bed door, linked alarms, an outward door for each sleeper and slow-burning bedding. After the alarm it leaves sleepers **about 120 s in the gooseneck and 140 s in the bumper-pull** (middle case, five fires that start outside the bed). As drawn they have 33 and 38 s. It weighs about 48 and 46 kg.

- **In the harsh case even this set is not enough:** 42 and 49 s left, 77 and 73 s until the second person is on the ground. Harsh means a fast fire, slow people, a leaky door and heads held high.
- **A fire in the bed still has no way out that our own rule accepts.** No opening in the bed space can be 1 m from the mattress: the farthest point is 0.75 m (gooseneck) or 0.62 m (bumper-pull).
- **The door does the most, and it must be nearly tight.** 180 s in the middle case needs all its cracks together below about 10 cm² (gooseneck) or 14 cm² (bumper-pull). One tested smoke door had about 13. Ordinary doors have 70 to 140. After years on the road: unknown.
- **The second person can be down in 47 or 45 s, not 71 or 68.** That meets the 60 s of SYS-011, except in the harsh case.

This is a hand sum, not a fire model and not a test. No fire program (CFAST, FDS) is installed here, so none was run. **Nothing here shows that a design is safe. A fire engineer must judge.** Times are CALCULATED by `sim/fire/options.py` from ASSUMED and SOURCED inputs in `sim/fire/options.yaml`, full numbers in `sim/fire/options.txt`.

## The options one by one

"Left" is time after the alarm in the worst of the five fires outside the bed. Two numbers: middle / harsh. G = gooseneck, B = bumper-pull.

| Option | Weight, G / B | Price | Power | Left, G (as drawn 33 / −12) | Left, B (as drawn 38 / −11) |
| --- | --- | --- | --- | --- | --- |
| 1. Five linked alarms: room, bed space, bath, power bay, entrance | 2 kg | $486 | own batteries | 43 / 18 | 48 / 19 |
| 1b. Air-sampling detector for battery box and bay | 2 kg | not found | 5.3 W always | not calculated | not calculated |
| 2. Sealing bed door with a flap that shuts | 21.5 / 15.5 kg | not found | 1.3 W, 2 W moving | **111 / 8** | **132 / 14** |
| 3. Slow-burning mattress and bedding | 2 kg | not found | 0 | bed fire only: 11 → 50, not counted | bed fire only: 23 → 71, not counted |
| 3b. Non-burning lining, 3 m² more | 18.5 kg | about £26 a sheet | 0 | 0 s gained | 0 s gained |
| 4. Water mist, water from the house tank | 11.6 kg; own bottle +62 | not found | about 1,300 W for 10 min | 0 s gained without a door | 0 s gained without a door |
| 5. Outward door and ready ladder for each sleeper | 20 / 24 kg | $840 | 0 | same; **on the ground 24 s sooner** (harsh 34) | same; **23 s sooner** (harsh 32) |
| 6. Hob that cuts itself off | 0.5 kg | not found | 1 W | prevents, buys no seconds | the same |

Weights: alarms, detector, ladder, mist pump and heads, board SOURCED; door, exits, bedding, hob sensor ASSUMED. Prices are shop offers, SOURCED (alarms: a sister model). **Door, detector, bedding, hob sensor and mist have no price, so every set costs more than the sum shown.** The parts list has 25 kg for "alarms"; option 1 may already be in it.

## The sets

Seconds left for kitchen / battery box / power bay / entrance / diesel, **middle case**. The rule asks for 180 in sets 1 to 5 and for 214 (G) or 204 (B) as drawn.

| Set | House | Weight | Priced parts | Always on | Left | Harsh, worst fire | Second person down |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 as drawn | G | 0 | 0 | 0 | 37 / 41 / 33 / 41 / 41 | −12 | 71 |
| 0 as drawn | B | 0 | 0 | 0 | 38 / 43 / 40 / 43 / 43 | −11 | 68 |
| 1 alarms and exits | G | 24 kg | $1,326 | 5 W | 47 / 51 / 43 / 51 / 51 | 18 | 47 |
| 1 alarms and exits | B | 28 kg | $1,326 | 5 W | 48 / 53 / 62 / 53 / 53 | 19 | 45 |
| **4 with bed door, bedding, hob cut-off** | G | **48 kg** | $1,326 | 8 W | **124 / 126 / 121 / 126 / 126** | **42** | **47** |
| **4 with bed door, bedding, hob cut-off** | B | **46 kg** | $1,326 | 8 W | **142 / 143 / 142 / 143 / 143** | **49** | **45** |
| 5 the same plus mist and linings | G | 78 kg | $1,326 | 11 W | 124 / 126 / 121 / **211** / 126 | 42 | 47 |
| 5 the same plus mist and linings | B | 76 kg | $1,326 | 11 W | 140 / 142 / 138 / **272** / 142 | 49 | 45 |

- **Who reaches the rule?** In the middle case only the entrance fire of set 5. In the kind case (door cracks of 10 cm², fire high up, heads low) sets 3 to 5 reach it in all five fires, with 204 s or more. We do not lean on that.
- **Bed fire, set 4, for information only:** 44 (G) and 50 s (B) left, 47 and 45 needed, past or beside the fire. Not counted.
- **Bathroom:** 50 to 105 s left with better alarms, 18 to 36 needed. It misses the 3 minutes too. What its own shut door adds is not calculated.

**Recommended: set 4, for whichever trailer is chosen,** and boxes that keep fire outdoors (below). With it the gooseneck weighs about 5,318 kg and the bumper-pull 5,166, 6.2% and 8.9% under the 12,500 lb limit (CALCULATED on the parts lists of branch `gate2/interior-short`; the two chassis figures are not equal, so do not compare them). Leave space for mist, do not buy it yet.

## The bed door: what can go wrong

| Fault | Left, G (middle / harsh) | Left, B (middle / harsh) |
| --- | --- | --- |
| Works as planned (cracks of 30 / 75 cm²) | 121 / 42 | 142 / 49 |
| Flap stuck open | 92 / 38 | 109 / 44 |
| Seal gone (143 cm² of cracks) | 90 / 38 | 108 / 45 |
| Every fire one class faster | 76 / – | 90 / – |
| Door left open | 43 / 18 | 48 / 19 |
| Link dead: only the alarm behind the door rings | 43 / 10 | 46 / 12 |

- **It makes a bed fire worse.** The sleepers are shut in a small room with it: 11 s falls to −2 (G), 23 to 4 (B). So the door may only come together with slow bedding and an alarm in the bed space.
- **Air with the flap shut, fans off, both awake:** 2,000 ppm of carbon dioxide after 11 minutes (G) or 16 (B), 5,000 after about 48 or 74. For people who leave within two minutes that is no obstacle. The way out is their own outward door, not the living room.
- **Flap shut by a false alarm, everybody asleep, fans off:** 2,000 ppm after 16 (G) or 25 minutes (B), and about 19,000 or 14,000 ppm after 8 hours. US workplaces allow 5,000. **Nobody may sleep on like that:** the flap must be seen and opened by hand, and the carbon dioxide alarm must wake people. If only the flap sticks and the bed's own fan still brings 10 L/s from outdoors, it stays near 1,110 ppm.
- **An idea for the fire engineer, not counted:** let that bed fan run on during a fire. Its air would press outward with 16 Pa through 30 cm² of cracks, but only 3 Pa through 75. A fire presses with about 10. An intake that sucks in smoke would turn this into a trap.

## Water, honestly

- **Our pump cannot feed a sprinkler.** The one tested in mobile homes needed 38 L/min and 380 L ([Bill and Kung](https://link.springer.com/article/10.1007/BF01152107)). We have about 5.7 L/min, 15%. The tank would last 5 minutes.
- **High-pressure mist fits our flow:** 5.7 L/min at 90 bar passed its maker's own room tests, starting 51 to 106 s after ignition ([report](https://plumis.co.uk/sites/default/files/2026-07/BS%20EN%2014972%20-17%20Test%20ReportTRBFL2525-1.pdf)). It draws about 55 A at 24 V for 10 minutes. The tank must always keep 57 L for it.
- **It comes too late for sight.** Sleepers in the open room lose sight about 64 to 83 s after ignition (harsh 46), and mist itself takes the sight away ([CSTB](https://iwma.net/fileadmin/user_upload/IWMC_2011/CSTB_Lechene_IWMC_2011_paper.pdf)). RISE judged that people close to the fire have a poor chance unless they leave ([report](https://www.brandskyddsforeningen.se/globalassets/brandforsk/pdf/ansokningar/rise-rapport-2017_40.pdf)).
- **Lithium:** early mist prevented a cell from running away; once started it did not stop it ([one 100 Ah cell](https://mdpi.com/2073-4352/13/9/1346)). **Oil:** mist in a hood put out 1 of 3 fires ([NIST TN 1969](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1969.pdf)). A nozzle in the room reaches nothing inside a box. **Frost:** the makers ask for 4 °C or more. **False release:** up to 57 L in the house; no rate found.

## Keeping fires out

| Fire | What would keep it out | What is left |
| --- | --- | --- |
| Kitchen | Hob that stops before oil burns: no fire in 16 of 16 tests on four hobs, but all 8 on two other hobs burned ([NIST TN 1986](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1986.pdf)) | Towels, boxes, a broken sensor. Rate unknown |
| Battery box | Closed metal box below the floor, vented outdoors, away from the door | Rate unknown. SAF-01 has no test yet |
| Power bay; diesel heater | Bay lined toward the room, vented and served from outdoors. Heater in an outside locker, cans away from every exit | Rates unknown. Lining not tested |
| Bed | Slow bedding, no charging in bed, no smoking | Bedclothes alone can add up to 400 kW |
| Entrance | Nothing charges there, little to burn | Rate unknown |

- **Which are really removed? On paper three: battery, bay, diesel,** if their boxes hold. No box is designed, so the sum still counts them. Two travel trailers lit from underneath had flames all through after about 12 and over 20 minutes ([NIST TN 2292](https://higherlogicdownload.s3.amazonaws.com/SFPE/c2f91981-c014-4bec-97f4-1225586937ac/UploadedImages/NIST_TN_2292.pdf)). That speaks for outside boxes. Smoke inside was not measured.
- **Hob extinguisher:** in 40 NIST tests one wet-chemical type put out all 7 of its fires, 47 to 181 s after they began. The dry powder type put out none and made the air worse. We do not propose a powder canister.
- **US figures:** about 4,200 trailer and motorhome fires a year. 7.7% start at the hob, 9.1% where people sit, **26.2% at engine, axles or wheels** ([USFA](https://www.usfa.fema.gov/statistics/reports/where-fires-occur/snapshot-rv-fires.html)). A wheel or brake fire is not among our six.

## The bed exit

One outward door on each long side at mattress height, 0.66 x 0.81 m, side-hinged, one handle, no lock from inside, ladder always hanging. It starts 2.10 m above the road in the gooseneck and 1.44 m in the bumper-pull, against 2.29 and 1.80 m for the window. In a dark bus test people took 7.6 to 12.3 s each through a window 1.83 m up ([US DOT](https://rosap.ntl.bts.gov/view/dot/39546/dot_39546_DS1.pdf)). We ASSUME a door does as well. A roof hatch or front hatch would not solve the bed fire: it is within 1 m of the mattress too.

## Does the sum agree with real fires?

- **Two real caravans, 7.6 m long:** smoke detectors rang after 30 and 35 s ([Fire Research Note 835](https://publications.iafss.org/publications/frn/835/-1/view/frn_835.pdf)); our first study has 26 to 35. The one without sprinklers passed 150 °C at head height in the middle after about 2.5 minutes. The authors call the time to escape very limited.
- **Alarm places matter more than alarm types:** in NIST's manufactured home an alarm in every room rang 18 to 45 s sooner than one per level, for the two common types ([tables](https://corpora.tika.apache.org/base/docs/govdocs1/293/293295.pdf)). The air-sampling type was no faster there (121 to 138 s). Heat and gas alarms: no times found that fit. A battery gas sensor may ring minutes earlier; found only in a [maker's slides](https://www.ndia.org/-/media/sites/ndia/divisions/manufacturing/documents/nexceris_off-gas_monitoring.pdf).
- **Closed doors work in real houses:** the risk of being overcome was about 2% behind a closed door and 93% in an open bedroom, worst case ([UL study](https://link.springer.com/10.1007/s10694-017-0651-5)). Those rooms are far larger than ours.

## Conflicts with the other designs

- **SAF-14** forbids a tight bed door and wants a fixed gap. The flap needs that rule changed, by both threads.
- **Gooseneck:** needs a new wall across the deck (2.25 m²) and a door only 0.51 m wide over the stairs. Light, cooling and the open look suffer.
- **Outward doors** replace both bed windows: less glass, new frames in the shell, ladders within the road width. Under the bumper-pull's two exits sit the low power box and the chemical box: both must move.
- **SAF-01 and SAF-10:** the battery box is 80 mm (G) or 25 mm (B) from the front door. Diesel cans must also leave the bumper-pull's rear window.
- **Weight:** both houses already miss the 10% reserve; set 4 adds to that. **SAF-44:** the flap and the gas sensor need a place among the four alarm sounds. **M-28** stops the bed fan on smoke.

## Biggest weaknesses

- **Crack area, fire growth and people decide the result, and all three are guesses.** Leakage was measured on building doors, not on a trailer.
- **Smoke behind the door is taken as evenly mixed** (harsh: upper half only). Wind, a door that warps, and a window opened early are only roughly in. **CFAST or FDS, then a real burn with a shaking-tested door, must replace this.** **We count nothing after 7 minutes from ignition,** when a hollow door failed in a furnace test. Battery gas can explode; hydrogen fluoride and cyanide are not in the sum.
- **Sources were read through a page reader that summarises,** some tables garbled. Check them against the originals. All are listed in `sim/fire/options.yaml`. Not reviewed by a second person yet.
