# How far do gust forecasts miss, and up to what gust can people leave?

2026-12-25. Reading and hand sums for SAF-17, no test, review still due. **Nobody sleeps by this page.** The limits in [anchors-or-not.md](anchors-or-not.md) are not changed by it. Web pages were read through a text service, not page by page.

**Answer:** taking 7 m/s off holds for a good forecast on a night without thunderstorm, and is still to be shown for a raw weather app or a sheltered or exposed place. **People cap the limit at a real 15 m/s, however well the house stands.** 35 mm at the test pull can be measured on site.

## 1. The 7 m/s

**No source found gives the error of the strongest gust of a whole night at one place.** What was read gives the error of single hours:

| Source | Error, m/s | Where |
| --- | --- | --- |
| [Comparison of methods](https://arxiv.org/pdf/2106.09512), table 3 | raw forecast 2.16, on average 0.47 too high; corrected by past misses **1.61** (typical error, root of the mean square; the table prints no unit, we take m/s) | 175 stations in Germany, 0 to 21 hours ahead, 2016 |
| [New York study](https://arxiv.org/pdf/2612.02711) | raw US model HRRR **3.25 to 3.50,** mostly because it says too much; corrected 1.6 to 1.7 | 122 stations, up to 6 hours ahead, 2023 |
| [Gust factor study](https://journals.ametsoc.org/view/journals/wefo/35/3/waf-d-20-0045.1.xml) | the table for 24 hours ahead could not be read | 15 US airports |

**Our step from an hour to a night (SIMULATED, `sim/wind-alarm/night_max.py`, INFERRED, not read anywhere).** The margin that only 2.3% of nights pass, which is what 7 was meant to be:

| Error of one hour | Margin needed |
| --- | --- |
| 1.6, corrected forecast | 3.2 to 4.6 |
| 2.2, raw, Germany | 4.4 to 6.3 |
| 3.4, raw, New York | 6.8 to 9.8, too strict, because most of that error is on the calm side |

- **So 7 holds for the first two rows.** It should not be lowered yet.
- **Not covered:** thunderstorm gusts (nobody sleeps then), strong gusts, which the German study finds harder, and the difference between a place and its nearest station.
- **How it could fall to about 5:** 50 nights of the house's own gauge against one named forecast. Until then the forecast's highest value for gusts counts, never the mean wind.

## 2. Up to what gust can two people leave at night?

| Way | Limit | Basis |
| --- | --- | --- |
| Walking away | adults lose balance at gusts of **20 to 24**; one source names 15 to 20 with older people in it | [table of older studies](https://e-space.mmu.ac.uk/634432/1/2020%20Vita%20et%20al.%20-%20On%20the%20assessment%20of%20pedestrican%20distress%20in%20urban%20winds.pdf), read; originals still to be read |
| Rear door, 0.76 x 1.93 m, wind full on it | 89 N at the edge up to **14**; 101 N at 15, 146 at 18, 217 at 22 | CALCULATED, pressure factor 1.0 ASSUMED. With the wind behind it the same force throws the 44 kg leaf open |
| Front door | about the same, size ASSUMED alike | |
| Bed and bath windows | 89 N up to about **19** | CALCULATED the same way; the latch study says 18 |
| **Ladders** | about **10 to 11** | Britain's safety office: over 23 mph (10.3 m/s) the wind [affects a person's balance](https://www.hse.gov.uk/construction//faq-height.htm), said of roof work. A [ladder dealer](https://www.midlandladders.com/?p=45787) advises 23 to 25 mph. No rule for ladders was found |

- **Real 15 is the most for the doors and steps** (INFERRED): dark, woken from sleep, steps, perhaps wet. Below the 20 at which a steady adult falls, at the edge of what the rear door needs, and at the lowest figure for older people. Tried by nobody.
- **The ladders are not a way out in wind.** They are for fire and smoke. Above about 11 a climb down is worse than the doors. In a fire people still take the nearest way without smoke; fire and wind together stay a risk that no limit here removes.
- So whatever ground and anchors hold: **alarm at 12, everybody out before 15, forecast at most 15 less 7 = 8.** A house that holds more gives a reserve for those who did not get out in time, not more nights.
- **What could raise it:** the five night trials, done once in a measured wind of 10 to 12.

## 3. Can 35 mm be measured at the test pull?

**Yes, with the stand and about $20 more (ASSUMED), if done like this.** The older pass mark in [anchor-stand.md](anchor-stand.md) is 50 mm.

1. The mark must be independent: a straight batten on two pegs, each at least 1 m from the anchor and from the tripod's feet, which press the soil down. Not the house, not the tripod.
2. Two rulers on the anchor's head, up and sideways. **What counts is the way along the strap** (shell): 0.64 x up + 0.77 x sideways at 40 degrees. 20 up and 20 sideways are 28.
3. **Pull to about 1 kN, mark, then the first full pull counts** (shell). A second pull reads less and proves nothing.
4. Read at the full number after one minute, from 3 m away with a phone's zoom or a glass. **Nobody bends over a tight line.**
5. Reading error about 3 mm, batten 2 (ASSUMED). **So pass at 30 instead of 35** (adopted by shell). It must stand still at the end of the minute.

- The stand pulls 15.6 to 17.5 kN in all instead of 14. So the head moves more than under a strap: on the careful side, and some good anchors will fail.
- **A pull on dry ground says nothing about the same anchor after rain.** The figure counts for the ground it was measured on.
- The head can also creep for hours. One minute does not show that.
