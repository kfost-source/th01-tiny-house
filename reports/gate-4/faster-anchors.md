# Quicker ways to anchor the house for one person

> **On paper only. DO NOT BUILD FROM THIS.** Every minute is ASSUMED. Nobody has set or pulled one of these anchors for the project, and nothing here is called safe.

**Question:** SAF-17 asks for anchors every night. Ten of them, each pull-tested, cost one person almost five hours of work. What makes that quicker without holding less?

**Answer: about 2 hours 15 minutes instead of 4 hours 45 alone, with the same anchors.** Three changes together: a battery driver turns them, the straps already hang on the house, and one test line lies ready for each pair. The best of all is a place with anchors already in the ground: about one hour. **None of them makes 20 minutes, and a windy arrival still takes hours.** Every step but the testing can shrink; the testing alone is 40 to 80 minutes.

| Way | Alone, ten anchors, minutes | Calm evening, ready for the night: one / two people | Holds in the source (test asks for 14 kN) | In the truck |
| --- | --- | --- | --- | --- |
| Today: plate anchors, present drive machine | 286 | 406 / 233 | 21 kN; 60-inch one in loose sand 26.7 kN | 79 kg |
| Same anchors, battery driver with a bar that takes the twist | 196 | 312 / 187 | the same | 87 kg |
| **The same, with straps hung on the house and a test line ready** | **136** | **249 / 156** | the same | 87 kg |
| Long aluminium screws, battery impact wrench, straps and test line as above | 94 | 206 / 134 | 14.7 kN in firm soil, **8.9 and 4.9 in looser: too weak** | 72 kg |
| **Anchors left in the ground, or eyes in a concrete slab** | **64** | 174 / 119 | 21 kN by rating | 10 kg |
| Fold-out anchors, breaker hammer | 156 | 270 / 166 | 22 kN in normal soil | 45 kg |
| Drill arm on the truck's hitch | 206 | 323 / 192 | as today | 150 kg |

With six anchors, **if the review of the shell study confirms them**, the third line falls to 84 minutes and the fifth to 40.

[All numbers, sources and dropped ideas](../../sim/service/anchors.md). Rebuild: `python sim/service/anchors.py`.

## Recommended

1. **Keep the plate anchor that is rated for manufactured homes.** US rules give it a working load of 14 kN (3,150 lb) and 1.5 times that before it fails ([24 CFR 3285.402](https://www.law.cornell.edu/cfr/text/24/3285.402)). Our pull test asks for the same 14 kN. The length must fit the soil: 48 inches down to class 4a, 60 inches in 4b ([Florida's list](https://www.flhsmv.gov/pdf/dealerservices/anchlist.pdf)).
2. **Turn it with a battery driver whose long bar rests on the ground,** so that no wrist takes the twist. No engine, so the 10 minutes of airing (SAF-23) do not start again. No driver is chosen, and whether one turns this anchor in hard soil is not shown.
3. **Leave the straps on the house, rolled up at the rail.** The buckle, its two-action release and the 10,000 load cycles of SAF-17 stay as they are. The straps then count in the house's weight: about 8 kg (ASSUMED), not in any weight list. That speaks against it while the house is over its limit; without it the way takes 20 minutes longer.
4. **One test line under the house for each pair,** with the hoist and scale in it. Every anchor is still pulled.
5. **At places the owner returns to, leave the anchors in the ground,** with a cap so that nobody trips. Each is still pulled on arrival, because frost and rain change the ground. Only with the land owner's yes, and only after the buried pipes and cables were marked. In flood zones "nothing permanent added" can matter ([legal comparison](../gate-1/legal-three-trailers.md)).
6. **Aluminium screws only as a second kind,** for hard, stony ground. By the maker's own averages the 46-inch one pulls out at 3,300 lb in medium sand and gravel and 2,000 in looser sand ([maker's report](https://americanearthanchors.com/content/Testing%20Reports%20&%20Letters/Penetrator%20Test%20Reports%202018.pdf)); an [independent report](https://www.in.gov/dhs/files/Storage-Express-ESR-4496-ICC-TESTING-REPORT-ON-ANCHORS.PDF) allows only 1,963 to 2,417 lb. The quickest anchor is the weakest one.

## Ground

| Ground | What works | What does not |
| --- | --- | --- |
| Lawn, clay, firm sand | Plate anchors | |
| Loose sand | 60-inch plate anchors | Screws, stakes |
| Stony or hard | Long screws, if they pass the test | Plate anchors |
| Concrete slab | Eyes cast in or bolted, rated 3,150 lb | Everything else |
| Asphalt, rock, deep frost, soft mud | **Nothing here. The house does not stay there overnight** (SAF-17) | |

## Dropped

- **Plates under the truck's wheels:** a wheel presses with about 8 kN. All four together hold less than two anchors, and the truck must stand 10 m clear.
- **Water weights:** about 6 tonnes and 10 hours of filling for the same hold on wet ground.
- **Tent stakes:** two to five for each anchor ([rental association's tests](https://cloud.ararental.org/Portals/0/XF/Education/Marketing/Safe%20Tenting%20Standard%20Microsite%20Assets/TentStakeStudyGuidanceDocument.pdf)).
- **Fewer but stronger anchors:** the number also comes from one strap lost and from the strap's place on the rail. That belongs to the shell study.
- **Fold-out anchors:** strong, light and locked by their own pull, but found no way to take them out again. Ten pieces of steel and wire would stay in the ground at every stop.
- **Drill arm on the truck:** the engine must run at the house and the truck must move to ten places. Hardly quicker, and heavy.

## How each is tested

Every anchor, every arrival: 14 kN for one minute, two opposite ones against each other; the head may move 50 mm at most (US rules allow 2 inches up). One that fails is taken out and set again elsewhere, or the house leaves. Before anyone relies on a kind of anchor:

| What | How |
| --- | --- |
| The kind of anchor | Three pulls to 21 kN (4,725 lb) in each soil, slowly, as in the US rule |
| The driver | Ten anchors in each soil on one battery charge, by the smaller of the two owners |
| The minutes | Three timed evenings by one person, one of them wet and dark |
| Anchors that stay | Pulled again after a winter |

A first try, one rented driver and four anchors in real ground, would replace the largest guesses. It costs money, so it needs the owner's yes.

## Not known

- **Every minute.** Sources name "15 to 30 minutes" for one large turned anchor ([a contractor](https://www.vbinc.ca/blog-post/shipping-container-anchoring-ontario/)); no source found times small ones. If ours take that long, nothing is gained.
- Nothing is counted for an anchor that fails its test or meets a stone. Each costs about 13 to 28 minutes more.
- The lowest force each strap must hold belongs to the shell study, which is still in review. 14 kN comes from there.
- Soil after days of rain. The rated anchors are listed by soil class, not by how wet it is.
- Storm anchors for 45 m/s are not looked at.

**Next:** the shell study confirms force and number; then one trial in real ground.
