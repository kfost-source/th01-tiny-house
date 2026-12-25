# What could buy time in a fire?

**Result: no set we found gives the 3 minutes of SAF-10 in every fire, in either house.** One set of cheap and light steps brings sleepers from about 35 to 40 s after the alarm to **about 95 to 120 s in the gooseneck and 110 to 140 in the bumper-pull,** and cuts the time two people need from about 70 to **50 s.** It weighs about 28 and 26 kg.

- **In the harsh case the set is not enough.** Then 18 and 19 s are left and 80 and 77 are needed. Harsh means a fast fire, slow people, a leaky door and heads held high. A door that shuts within 5 s gives 37 and 45.
- **For a fire in the bed there is still no way out to rely on.** Slow-burning bedding gives a chance, no more.
- **The bed door gives the most seconds and the most trouble.** It must be nearly tight: 180 s in the middle case needs all its cracks together below about 10 cm² (gooseneck) or 14 (bumper-pull). One tested smoke door had about 13, ordinary doors 70 to 140.

This is a hand sum, not a fire model and not a test. No fire program was run for it: this was cloud work, where none is installed. **Nothing here shows that a design is safe. A fire engineer must judge.** Times are CALCULATED by `sim/fire/options.py` from ASSUMED and SOURCED inputs in `sim/fire/options.yaml`; full numbers in `sim/fire/options.txt`.

## The steps, best value first

G = gooseneck, B = bumper-pull. Seconds for the worst of the five fires outside the bed, middle case, harsh in brackets.

| Step | Weight, G / B | Price | Power | What it gives |
| --- | --- | --- | --- | --- |
| 1. **A ready ladder at each bed window, and both people go at once,** each through their own | 0 / 4 kg | still to be found | 0 | On the ground 21 / 20 s sooner (31 / 28) |
| 2. **Five linked alarms:** room, over the bed, bath, power bay, entrance | 2 kg | $486 | own batteries | 10 s more (30) |
| 3. **Slow-burning mattress cover and bedding; no outlet or charger within reach of the bed** | 2 kg | still to be found | 0 | Bed fire: 39 / 48 s more |
| 4. **Hob that cuts itself off** | 0.5 kg | still to be found | 1 W | Fewer fires, no seconds |
| 5. **Bed door that stands open and shuts itself at the alarm** | 22 / 16 kg | still to be found | 3 W | 76 / 92 s more on top of step 2 (0; 19 / 26 if it shuts in 5 s) |
| 6. Air-sampling detector for battery box and bay | 2 kg | still to be found | 5.3 W | Still to be calculated |
| **All six** | **28.5 / 26.5 kg** | $486 and six parts without a price | 9.3 W | See the sets |

**Steps 1 to 4 cost under 9 kg and need no other change in the plan.** Do them whatever is decided about the door. Weights of alarms and detector are SOURCED, the others ASSUMED. The sum leaves out the metal battery box, the bay lining and the heater locker, which are still to be designed.

**Looked at and left out:** outward doors in place of the windows (20 / 24 kg, $840, only 3 s better than step 1); water mist (11.6 kg, below); 3 m² of non-burning lining (18.5 kg, 0 s, although it may slow a fire we cannot model).

## The sets

Seconds left for kitchen / battery box / power bay / entrance / diesel, **middle case**. The rule asks for 180, and 214 (G) or 204 (B) as drawn.

| Set | House | Weight | Priced parts | Always on | Left | Harsh, worst fire | Second person down, middle / harsh |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 as drawn | G | 0 | 0 | 0 | 37 / 41 / 33 / 41 / 41 | −12 | 71 / 111 |
| 0 as drawn | B | 0 | 0 | 0 | 38 / 43 / 40 / 43 / 43 | −11 | 68 / 105 |
| 1 alarms and ladders | G | 4 kg | $486 | 5 W | 47 / 51 / 43 / 51 / 51 | 18 | 50 / 80 |
| 1 alarms and ladders | B | 8 kg | $486 | 5 W | 48 / 53 / 50 / 53 / 53 | 19 | 48 / 77 |
| **4 all six steps** | G | **28 kg** | $486 | 9 W | 121 / 123 / 119 / 123 / 123 | **18** | 50 / 80 |
| **4 all six steps** | B | **26 kg** | $486 | 9 W | 140 / 141 / 140 / 141 / 141 | **19** | 48 / 77 |

- **Why "95 to 120" and "110 to 140" above:** the table lets the leaked smoke spread through the whole bed space. If it stays in the upper half and the house is tighter, the reviewer's runs give 94 to 104 (G) and 109 to 120 s (B).
- **SYS-011, 60 s until the second person is down:** met in the middle case, not in the harsh one. **With a child or an injured person** it takes about 80 s with outward doors by the reviewer's run, more by window: unmet.
- **Bathroom:** 50 to 105 s left with better alarms, 18 to 36 needed. It misses the 3 minutes too.
- **Weight:** the gooseneck would come to about 5,300 kg and the bumper-pull to 5,150 on the parts lists of `gate2/interior-short`; the weight thread has newer sums.

## The bed door that shuts itself

**How it works.** It stands open day and night, held by a magnet with its own battery. **Any alarm lets it go,** and a closer swings it shut. An earlier idea, to leave it open when the alarm over the bed rings first, was dropped after the second review: nobody can be sure which alarm rings first, and one dead alarm would leave the door open in a kitchen fire.

| | Kind | Middle | Harsh |
| --- | --- | --- | --- |
| Door shut every evening, left in G / B | 204 / 272 | 121 / 142 | 42 / 49 |
| Stands open, shuts itself (5, 10, 20 s) | 191 / 263 | 119 / 140 | 18 / 19 |
| Needs 20 s in every case | 163 / 241 | 116 / 138 | 18 / 19 |

- **Fresh air:** while it stands open the bed gets air as behind today's curtain, and its own fan goes on. No fixed gap and no flap are needed. It also works when nobody thinks of it. **Limit for the test: shut within 10 s of the alarm.** Building rules allow 10 s just to begin closing ([IBC, explained](https://idighardware.com/2025/11/decoded-fusible-links-and-smoke-activated-hold-opens/)), so this must be asked for.
- **After a false alarm, or when the magnet's battery is empty,** the door is shut and no fan may run. Two people awake pass 2,000 ppm of carbon dioxide after 11 (G) or 16 minutes (B), asleep after 16 or 25; 5,000 after 46 minutes at the earliest. After a night about 25,000 or 17,000 ppm, which harms.
- **How a sleeper notices.** First: a switch on the door with its own battery drives a **low voice sounder of 520 Hz and a bed shaker,** again and again until a window is open or the door is latched open. It waits while a smoke alarm sounds. The low tone woke 92% of people hard of hearing, the usual high one about 57%, a shaker about 80%, a flashing light 27% ([study](https://hearingreview.com/inside-hearing/research/current-smoke-alarms-unable-to-wake-millions-of-hard-of-hearing)). Independent back-up: the carbon dioxide alarm at the bed, 2,000 ppm, own battery, same low tone. Both use the "no fresh air" sound of SAF-44, not a fifth one.
- **What people do: open a bed window wide within 10 minutes. Never the door first:** the fire may be real and an alarm dead. The door is opened only after a look for smoke, and latched open, because the closer shuts it again. It must not open by itself: a silent alarm may be a burnt one.
- **Nobody locked in or caught:** no lock, no latch, only a soft catch; a push of 22 N or less opens it from both sides (ASSUMED); it closes slowly, stops at a hand, has a finger guard and a window to see through. No force limit for a child is found yet. The way out is the window, not this door.
- **What can go wrong,** left in G / B, middle: seal gone 90 / 108; does not shut 43 / 48; every fire one class faster 72 / 87. A bag in the doorway means "does not shut": the monthly test must close it.
- **SAF-14 must be changed:** it forbids a tight bed door. The requirements thread has written stricter words. From this study three changes to them are proposed: it shuts at **any** smoke alarm, not only one outside the bed space; its own sounder uses the "no fresh air" sound and waits while a smoke alarm sounds; and people open a bed window first, the door only after a look for smoke.
- **Can pressure hold it shut?** 22 N at the handle holds against about 63 Pa on the gooseneck's door and 37 Pa on the bumper-pull's (CALCULATED, 0.70 and 1.20 m², hinged at one side, closer not counted). The bed fan at its full 40 Pa needs 14 and 24 N, so **in the bumper-pull that alone is too much.** A fire in a tight house may press harder; still to be calculated. That is one more reason why the window is the way out. Loose bedding in the doorway is still to be solved.

### Which kind of door, now that it is drawn

**Result: the gooseneck can take a door that slides, with seals, and keeps most of its 76 s. In the bumper-pull a sliding door does not fit; there we advise a door hinged into the passage.** Whether it shuts and how tight it is both count: above about 60 cm² of cracks tightness matters little, below 30 it matters most. Seconds left, worst of five fires, shut 10 s after the alarm. First figure new, second worn to twice the leak and at 200 °C, which is severe: up to a minute after the alarm the smoke is about 40 to 60 °C.

| Door | Crack area, G / B | Middle, G | Middle, B | Smoke stays in the upper half, G / B | Harsh, G / B |
| --- | --- | --- | --- | --- | --- |
| Hinged, seals all round | 7 to 43 / 10 to 59 cm² | 219 to 111 | **231 to 122** | 139 to 94 / 150 to 105 | 54 to 38 / 60 to 42 |
| **Sliding, seals all round** | 16 to 92 / 22 to 127 cm² | **142 to 96** | 152 to 108 | 114 to 82 / 126 to 94 | 46 to 33 / 51 to 38 |
| Swings both ways, 3 mm open at the floor | 22 to 125 / 27 to 156 cm² | 129 to 91 | 144 to 105 | 107 to 77 / 121 to 90 | 43 to 32 / 49 to 37 |
| Sliding barn door, no seals, 5 mm gaps | 189 to 377 / 260 to 520 cm² | 85 to 77 | 98 to 90 | 72 to 65 / 85 to 78 | 31 to 29 / 36 to 33 |
| No door, or it does not shut | open | 43 | 48 | still to be calculated | 18 / 19 |
| *Needed: second person on the ground* | | *50* | *48* | *50 / 48* | *80 / 77* |

- **Leak limit, provisional: 30 cm² for all cracks together,** the fixed wall beside the door included, measured at room heat after a shaking test. That is what "119 s and 140 s" above rest on. A new sliding door passes it cold (16 / 22 cm²), but at 200 °C it would leak 46 / 63. No leak area passes the harsh case.
- **Between the two houses:** with the same kind of door the bumper-pull is about 10 to 15 s ahead in the middle case, 3 to 6 in the harsh one. The gooseneck has the easier door to build in; the bumper-pull pays with its passage. Fire picks no clear winner.
- **Sources:** hinged: limit and tests of smoke doors (O27, O28). Sliding: **one** sealed wooden door, new, 28 cm² for 1.22 x 2.13 m, 2.9 times as much at 200 °C (O29); per metre of edge taken over for our size, and the same heat factor put on the other sealed doors (ASSUMED). Swinging both ways: no tested figure found. Areas CALCULATED.

**Which way the fire pushes decides the rest** (reviewer's run, bed space at outdoor pressure, 30 cm²): middle case 6 Pa at 50 s after the alarm, 46 at 100 s; harsh about 107 at 30 s. A real bed space leaks too, which lowers this.

- **Gooseneck: slide along the fixed wall, on the bed side.** The wall is 1.64 m long, the leaf about 0.56, and its parking place is free. It does not swing over the stairs. **The fire pushes the leaf off its seals,** so guides must hold it to the wall over its whole height. Never a door that swings over the stairs, so none that swings both ways.
- **Bumper-pull: hinged, opening into the passage.** The fire presses it shut. Price: the passage is 554 mm with the door standing open, against 594 now and our rule of 600; letting the leaf 40 mm into the outside wall would win that back. **Not hinged into the bed space:** a closer that gives way to 22 N is overcome at 37 Pa, about 93 s after the alarm in the middle case and 17 s in the harsh one. A sliding leaf has 30 mm between mattress and wall on one side and the bath wall on the other.
- **22 N is still to be shown for any of them.** Sliding, at 10 Pa and 3 degrees of tilt: 12 N in the gooseneck; at 40 Pa 25 N, rollers and seals not counted. The tested sliding door needed 27 N to close. Hinged into the passage, 37 Pa hold it shut against 22 N. So a rescuer or a child may not get it open while a fire presses: once more, **the way out is the window.**
- **What a sliding door does worse:** a sock in the guide or bedding stops it, about 0.3 m from the mattress; the road shakes it; it must shut out of level too.
- **Checked** by a separate reviewer, 7 findings, acted on. FDS 6.11.2, a fire program, is on the project's own computer; the CAD thread plans a simple run to check these hand sums. It is still to be run.

## A fire in the bed

**There is no way out here to rely on.** With slow-burning bedding both people may get out, but only if the fire stays small, starts away from both and leaves both windows free. Then 0 to 20 s are to spare in the middle case.

| Seconds after the alarm over the bed, middle case | Gooseneck | Bumper-pull |
| --- | --- | --- |
| Time to get out, both at once, through both windows / one after the other through one | 42 / 59 | 42 / 57 |
| Ordinary bedding: smoke limit / too hot half a metre from the flames | 21 / 6 | 33 / 8 |
| Slow bedding, door open: smoke limit / too hot at half a metre | 60 / 70 | 81 / 63 |
| Slow bedding, door shut: smoke limit | 44 | 50 |
| Slow bedding that grows as in one NIST bedclothes test, door open | 47 / 51 | 67 / 47 |
| Harsh, slow bedding: smoke / too hot / needed | 50 / 60 / 65 | 71 / 53 / 65 |

CALCULATED; the flames are a point that sends out 30% of its heat, limit 2.5 kW/m² (ASSUMED). One window in turn and the NIST growth are the second reviewer's runs. **A quarter metre from the flames it is too hot after 22 (G) or 15 s (B), and the sum lets nobody move before 20 s:** whoever lies where it starts is burnt.

- **The 1 m rule still calls the windows lost,** because no opening in the bed space can be farther than 0.75 m (G) or 0.62 m (B) from the mattress. A fire engineer must rule.
- **What removes most of it:** in US homes 6,400 fires a year begin in mattress or bedding, with 290 deaths. Smoking and open flame start 36% of them and cause 66% of the deaths ([CPSC](https://www.cpsc.gov/s3fs-public/2021-to-2023-Residential-Fire-Loss-Estimates-Annual-Fire-Loss-Report.pdf)). So: no smoking, candle or charging in the bed space, no outlet or heater there. The other 64% is not broken down.
- **Mattress:** US ones must already resist an open flame; after that rule deaths in bed fires started by flames fell by 67 to 82%, depending on the method ([NIST](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2092.pdf)). Fires from cigarettes did not fall. So ask for a smoulder test as well (for example BS 7177, whose limits are still to be read). Bedclothes alone can still add up to 400 kW.
- **What remains:** the person beside whom it starts, a child or a helpless person, burning clothes, smouldering without flames (carbon monoxide before heat, still to be calculated), and ordinary blankets brought in later.

## Water, honestly

- **Our pump cannot feed a sprinkler.** The one tested in mobile homes needed 38 L/min and 380 L ([Bill and Kung](https://link.springer.com/article/10.1007/BF01152107)), and it kept those rooms livable in all eight tests. We have about 5.7 L/min, 15%. The tank would last 5 minutes.
- **High-pressure mist fits our flow:** 5.7 L/min at 90 bar passed its maker's own room tests, starting 51 to 106 s after ignition ([report](https://plumis.co.uk/sites/default/files/2026-07/BS%20EN%2014972%20-17%20Test%20ReportTRBFL2525-1.pdf)). It draws about 55 A at 24 V for 10 minutes. The tank must always keep 57 L for it.
- **We found no gain in sight without a door; what mist does to a fire in kitchen, bay or battery box is unknown to us.** If it held all five fires, the sum would pass 200 s everywhere, but that is a hope, not a result.
- **It comes too late for sight.** Sleepers in the open room lose sight about 64 to 83 s after ignition (harsh 46), and mist itself takes the sight away ([CSTB](https://iwma.net/fileadmin/user_upload/IWMC_2011/CSTB_Lechene_IWMC_2011_paper.pdf)). RISE found survivable conditions in its small room, except very near the fire ([report](https://www.brandskyddsforeningen.se/globalassets/brandforsk/pdf/ansokningar/rise-rapport-2017_40.pdf)).
- **Lithium:** early mist prevented a cell from running away; once started it did not stop it ([one 100 Ah cell](https://mdpi.com/2073-4352/13/9/1346)). **Oil:** mist in a hood put out 1 of 3 fires ([NIST TN 1969](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1969.pdf)). A nozzle in the room reaches nothing inside a box. **Frost:** the makers ask for 4 °C or more. **False release:** up to 57 L in the house; no rate found.

## Keeping fires out

| Fire | What would keep it out | What is left |
| --- | --- | --- |
| Kitchen | Hob that stops before oil burns: no fire in 16 of 16 tests on four hobs, but all 8 on two other hobs burned ([NIST TN 1986](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1986.pdf)) | Towels, boxes, a broken sensor. Rate unknown |
| Battery box | Closed metal box below the floor, vented outdoors, away from the door | Rate unknown. SAF-01 has no test yet |
| Power bay; diesel heater | Bay lined toward the room, vented and served from outdoors. Heater in an outside locker, cans away from every exit | Rates unknown. Lining still to be tested |
| Bed | Slow bedding, no charging in bed, no smoking | Bedclothes alone can add up to 400 kW |
| Entrance | Nothing charges there, little to burn | Rate unknown |

- **Which are really removed? On paper three: battery, bay, diesel,** if their boxes hold. No box is designed, so the sum still counts them. Two travel trailers lit from underneath had flames all through after about 12 and over 20 minutes ([NIST TN 2292](https://higherlogicdownload.s3.amazonaws.com/SFPE/c2f91981-c014-4bec-97f4-1225586937ac/UploadedImages/NIST_TN_2292.pdf)). That speaks for outside boxes. Smoke inside is still to be measured.
- **Hob extinguisher:** in 40 NIST tests one wet-chemical type put out all 7 of its fires, 47 to 181 s after they began. The dry powder type put out none and made the air worse. We do not propose a powder canister.
- **US figures:** about 4,200 trailer and motorhome fires a year. 7.7% start at the hob, 9.1% where people sit, **26.2% at engine, axles or wheels** ([USFA](https://www.usfa.fema.gov/statistics/reports/where-fires-occur/snapshot-rv-fires.html)). A wheel or brake fire is not among our six.

## Does the sum agree with real fires?

- **Two real caravans, 7.6 m long:** smoke detectors rang after 30 and 35 s ([Fire Research Note 835](https://publications.iafss.org/publications/frn/835/-1/view/frn_835.pdf)); our first study has 26 to 35. The one without sprinklers passed 150 °C at head height in the middle after about 2.5 minutes. The authors call the time to escape very limited.
- **Alarm places matter more than alarm types:** in NIST's manufactured home an alarm in every room rang 18 to 45 s sooner than one per level, for the two common types ([tables](https://corpora.tika.apache.org/base/docs/govdocs1/293/293295.pdf)). The air-sampling type was no faster there (121 to 138 s). Heat and gas alarms: no times found that fit. A battery gas sensor may ring minutes earlier; found only in a [maker's slides](https://www.ndia.org/-/media/sites/ndia/divisions/manufacturing/documents/nexceris_off-gas_monitoring.pdf).
- **Closed doors work in real houses:** the risk of being overcome was about 2% behind a closed door and 93% in an open bedroom, worst case ([UL study](https://link.springer.com/10.1007/s10694-017-0651-5)). Those rooms are far larger than ours.

## Conflicts with the other designs

- **SAF-14** as above. **M-28** stops the bed fan on smoke. **SAF-44:** the shut door and the gas detector need a place among the four alarm sounds.
- **Gooseneck:** the door needs a new wall across the deck (2.25 m²) and is only 0.51 m wide over the stairs. Light, cooling and the open look suffer. The bumper-pull has the wall already.
- **Bed windows are the way out,** so nothing may stand under them: the bumper-pull has its low power box and chemical box there. Snow, wind and travel locks at the windows are still to be worked out.
- **SAF-01 and SAF-10:** the battery box is 80 mm (G) or 25 mm (B) from the front door. The full fire test of the pack is not public; the tester's summary says one heated cell drove a second into runaway and that the whole unit still needs a test (electrical thread). **So a battery fire beside the front door counts as possible.** Moving battery or hob away from that door is still to be compared and should be.
- **A planned pad cooler at the bed** blows outdoor air in. It must stop in a fire and in smoke outdoors.

## Biggest weaknesses

- **Crack area, fire growth and people decide the result, and all three are guesses.** Leakage was measured on building doors, not on a trailer that shook on the road. Slow growth of "slow bedding" is an assumed class.
- **CFAST or FDS, then a real burn with a shaking-tested door, must replace this.** Worth a case there: a roof hatch that opens at the alarm. In the same sum it gives minutes in a bed fire, which we do not believe without a model.
- **We count nothing after 7 minutes from ignition.** Battery gas can explode; hydrogen fluoride and cyanide are not in the sum.
- **The alarm priced here** is made for 40 to 100 °F, not for a cold power bay, and is sold as a 120 V model with a back-up battery. Another type is needed there.
- **Sources were read through a page reader that summarises.** All are listed in `sim/fire/options.yaml`.
- **Checked** by one separate reviewer, 8 findings, acted on: outward doors gave almost nothing over two windows with ladders. The door that stands open and the bed fire were checked in a second review, 6 findings, acted on: any alarm now shuts the door, and the bed fire was painted too kindly. The last corrections still need a second review.
