# Two Powerwall-style units: is there a place from which everybody still gets out?

2026-12-25. The owner wants about 27 kWh of lithium in wall units, no lead. Asked by the coordinator: front wall, rear wall, truck bed, carts at 5 to 10 m. Judgment and hand sums on published papers read through a page reader; nothing tested, nobody contacted. Not a fire engineer's word. Older studies: `open-unit.md` (branch gate3/battery-carts), `battery-rules.md`, `battery-place.md`.

**Since then (04:25 UTC, passed on by the coordinator) the owner has decided that the batteries stay on board at all times.** Carts and a home stand are out. The places on board follow in [battery-on-board.md](battery-on-board.md).

**Result: no place is shown from which everybody gets out. On the house: no. The least bad is away from the house, 10 m or more, and even there gas can reach the house on a calm night.** A tested wall unit is clearly better than any box of ours. It does not make a place right by itself.

| Place | Everybody out, two asleep over the truck included? | Verdict |
| --- | --- | --- |
| **Front wall,** under or beside the raised bed | No. The sleepers' two windows, their floor or their wall are the nearest things to the unit. One fire can take both windows | **No.** No product changes that |
| **Rear wall, outside** | Still to be shown. Nobody has to pass the unit, but its gas can reach the front door (2.9 m) and the sun-side bed window (5.7 m), and the far one (5.9 m) is at the edge | **No for this plan.** The glass door is 0.23 m away (0.91 asked). Moved aside it meets the dosing machine or the kitchen |
| **Truck's bed, hitched** | No. It stands under the sleepers' floor, between both windows and ladders | **No** |
| **Truck's bed, truck parked 10 m away** | As a cart at 10 m. But the truck is then neither car nor warm refuge, and driving to the shop takes the battery along | **No.** The space under the neck is 43 cm high, a unit 61 at the least, and the least sticker leaves 86 kg (`wall-units.md`, battery cart thread). About 380 kg on its own legs, only with some trucks (battery cooling thread, being checked) |
| **Carts, 10 m or more** | Flame no longer decides. Gas and poison along the ground do | **Best on fire alone. Escape still to be shown,** and only if done at every stop. 5 m, our older figure, is too little for one fast cell |
| **Fixed upright at the home site, 10 m or more away** | As the cart, without the daily work | **Nearest to the use it is made for,** still not the tested wall. Helps only there |

## What must be true, place by place

**Rear wall, only with another floor plan.** Outside it is about 2.42 m wide, the glass door's hole 0.76 m near the middle.

1. One unit at one side, the door at the other: 0.61 + 0.91 + 0.76 = 2.28 m, exactly the width that is there, before any frame. The dosing machine and the kitchen stand in the way of a moved door. **Two side by side do not fit.** One above the other is forbidden for the Powerwall, and no fire test of such a pair was found for others. The hitch would carry it, about 19% (battery cooling thread), before belongings.
2. Nothing else that opens near it: today the kitchen window (0.44 m from the corner), the hood's outlet (0.83 m) and the heat pump.
3. Our own shield of 30 minutes behind it. The unit's test wall reached 55 to 75 °C; our foam softens near 75. That holds for a small failure only.
4. A guard against a crash from behind, and the maker's written yes to towing.

**Carts, truck at a distance, fixed post.**

1. Distance to every door, window and inlet, tent and **neighbour's bed:** 10 m at the least, more where there is room. Neighbours sleep unwarned: tell them on arrival where the units stand. Where 10 m are not free, it does not work.
2. Nobody goes out toward it. The bed window on the far side first. Then crosswise to the wind, far away.
3. Upright and dry, on ground that does not burn. **The two units 2 m apart:** no paper shows that one on fire leaves the other alone. All reaches below are for one unit.
   **The battery alarm stops the diesel heater, the heat pumps and all fans:** gas collects under the floor, where the heater stands.
4. The cable: its own design against electric shock. Units with their own inverter give house voltage, others 48 V. Electrical has refused a plain cable to a cart.
5. Forgotten under or beside the house it is the worst place of all. The house must notice and run only lights and alarms.

6. **Stand and truck 10 m apart too:** a burning truck, 8 MW assumed, gives 9 kW/m² at 5 m and 2.2 at 10 (battery cart thread).

## How far does its gas reach?

**Discover's 16 kWh wall unit,** the one whose maker names trailers and whose figures are public: 4 of 16 cells, 881 L in all, one cell 220 L. **Powerwall 3:** 2 of 26 cells, **gas not published**; taken by energy from Discover's, 115 L a cell, 230 L for two (ASSUMED). Reach to a quarter of the burnable limit, `open_unit.py`, CALCULATED:

| What fails | Still air | Light wind straight at the door |
| --- | --- | --- |
| Discover, four cells over 5 minutes, as tested | 3.1 m | 3.7 m |
| Discover, one fast cell, 30 s | 1.9 m | 5.8 m |
| Powerwall 3, two cells over 5 minutes | 2.0 m | 1.9 m |
| Powerwall 3, one fast cell, 30 s | 1.6 m | 4.2 m |
| Powerwall 3, two fast cells, 30 s | 2.0 m | 5.9 m |
| Powerwall 3, four fast cells, 30 s | 2.5 m | 8.4 m |

- On a calm night with a slight drift about 2.7 times as far: 11 to 16 m for the fast cells. **So 10 m is a plan, not a safe distance.** Even the tested slow failure then reaches 10 m.
- **Poison may decide, not burning:** hydrogen fluoride from Discover's four cells at 10 m in light wind, 127 to 2,122 ppm (`open_unit.txt`, wide guess). 30 ppm counts as a danger to life (from memory).
- **What a whole unit does when all its cells go is in no paper we read for these two.** 

## What a UL 9540A result proves, and what not

| It shows | It does not show |
| --- | --- |
| With one cell heated on purpose, how many follow. [Powerwall 3](https://www.solarelectricsupply.com/media/sparsh/product_attachment/PW3_UL9540a.pdf): 2 of 26, iron phosphate | That more cannot follow after a crash, shaking, water, salt, frost or a wrong charge. The test starts at one place in a new, dry, still unit |
| No flame outside, cloth over it not charred, no flying parts, no blast | That the gas is harmless. It comes out unburnt and can collect under a floor or in a room |
| Wall 55 °C at most, units 25 mm apart did not catch | The same on a wall of thin glass fibre and foam |
| A basis for a code officer to allow smaller distances | A permit, a pass mark for people's escape, or any distance to a window |

The [edition of March 2026](https://www.energy-storage.news/ul9540a-new-edition-of-key-bess-fire-safety-standard-establishes-new-precedent/) adds a test with a whole unit on fire. **Ask every maker for that one:** the guide above is by the edition of 2019.

**Tested types fail in use too.** 10,500 Powerwall 2 were [recalled in November 2025](https://cpsc.gov/Recalls/2026/Tesla-Recalls-Powerwall-2-AC-Battery-Power-Systems-Due-to-Fire-and-Burn-Hazards-Risk-of-Serious-Injury-or-Death): 22 overheated, five burned, nobody was hurt. **And "passed" does not mean little gas:** the [Pytes V12](https://cdn.currentconnected.com/2025/10/24162136/Pytes-V10-V10-Battery-UL-9540A-Certification.pdf) passed with all 16 cells gone and 5,620 L of gas (battery cooling thread).

**The maker's own words:** Powerwall 3 is "[not designed nor warrantied for non-stationary applications](https://www.geogreenpower.com/wp-content/uploads/2026/06/Powerwall-3-Owner-Manual-EN-US.pdf)" and may not hang in [living or sleeping space](https://www.solarelectricsupply.com/media/sparsh/product_attachment/PW3_Design_Guide.pdf). It works from -20 to 50 °C, and Tesla writes "[Fully off-grid systems are not supported](https://energylibrary.tesla.com/docs/Public/EnergyStorage/Powerwall/3/SystemDesign/en-us/GUID-3E19662A-E501-47DB-81AE-E9EC19735B8B.html)". **So a real Powerwall is out for a house that runs by itself, wherever it hangs;** another make in the same style is meant below. On a towed house or a cart its test therefore speaks for another use.

## What would turn the no into a yes?

**On the house no single change does, and all of them together lead only to a burn test.** Our judgment, with hand sums. In kind, for the rear wall:

| Condition | Can it be built? |
| --- | --- |
| No door, window or inlet in the rear part; the rear room gets its second way out in a side wall far ahead | On paper yes. It costs the glass door and the garden's light there |
| Wall behind the units gas-tight, and holding a fire for 30 minutes | Shield G or E on paper, 69 to 116 kg |
| Loud alarm at overheating, not only at gas; fans and flames off | Yes. **Seconds may be all it gives:** the first cell lets its gas out in one go |
| Towing: maker's written yes, guard against a crash | Waits for the maker |
| Gas led off over the roof | **Only in part.** One fast cell, 7 L a second, fits easily through a 125 mm pipe. But the pipe or hood fills with a mixture that burns on the way, and one cell can make 3.8 m³ of it. Open below, the wind blows gas out at the sides; closed, it is the closed box we could not vouch for |
| **Gas and poison miss at least one way out, in every wind** | **This one fails last** |

**Why the last one fails.** The house is about 7.4 m long, so no way out is farther than 6 m from the rear. Gas at a quarter of the burnable limit, our mark, reaches 5.8 m from one fast cell and 11.6 from four. **Poison is worse:** at 5.7 m in light wind, four cells in 5 minutes stay under 30 ppm of hydrogen fluoride only if they give off 0.9 g a kWh or less; one fast cell 0.4; on a calm night about 0.1. We count with 12 to 200, from tests of other cells, some of them burning; **Corrected at 04:35 UTC:** cells that did not burn gave 16 or 36 in one study, so a unit with 0.1 is hardly to be found. For these units themselves no paper we read gives it.

**So the single thing to ask a maker or a laboratory: litres, seconds and hydrogen fluoride of a failing unit.** One cell only, slow, and about 0.1 g a kWh or less would make the rear wall of another floor plan worth a burn test. Without that figure nothing helps on the house. Off the house the same figure decides whether 10 m are enough.

## How likely is it?

**"Not shown to let everybody out" does not mean "likely".** Published figures, turned into a year for this house. Different things are counted in each line, so read them as sizes, not as a ranking.

| Danger | Published | For this house, a year |
| --- | --- | --- |
| **Battery unit starts a fire, standing still at a house** | [0.0049% a system a year](https://www.ess-news.com/2024/12/09/fire-home-energy-storage-systems-risk-study-aachen-rwth-university-study-germany/), Germany: 56 fires in a year among some 1.6 million, which gives 0.0035; the article does not explain the gap. From press reports. **Left out: fires from the battery's own electronics, human error, gas without fire.** So too low for us | Two units: **about 1 in 10,000, or more** |
| A bad batch | Powerwall 2 recall: 5 fires and 22 overheated among 10,500. Years in use not given | So far, not whole life: about 1 in 1,000 for two |
| **The same unit towed and shaken** | **No figure found,** nor for iron phosphate in trailers | 1 in 10,000 to 1 in 1,000: ten times worse at the top, ASSUMED |
| **Cooking fire the fire service comes to,** electric range | [1,192 a million households](https://www.maine.gov/future/sites/maine.gov.dps.fmo/files/inline-files/nfpa_home_cooking_fires.pdf), USA 2013 to 2017; 5.5 deaths a million. Some 50 small ones for each reported | **About 1 in 800,** before our heat sensor |
| Fire in a recreational vehicle, any cause | [4,200 a year, 15 deaths](https://www.usfa.fema.gov/statistics/reports/where-fires-occur/snapshot-rv-fires.html), among [11.2 million households](https://www.consumeraffairs.com/automotive/rv-ownership-statistics.html) that own one | About 1 in 2,700. They are used 3 to 4 weeks a year; lived in all year it is more, how much is unknown |
| **Death on the road** | [1.10 a 100 million miles](https://www.nhtsa.gov/press-releases/traffic-deaths-2025-early-estimates-2024-annual), USA 2025, all vehicles, everybody killed | 5,000 miles (ASSUMED): **about 1 in 18,000.** Towing is probably worse, no figure found |
| **Rolling 160 kg out and back, two units, every stop** | No rate found | Crushed foot, strained back, runaway on a slope: **in our judgment by far the likeliest injury of all,** seldom deadly |

What follows:

1. **A cooking fire is roughly ten times likelier than a battery fire** of a unit that stands still. Hob sensor and alarms come first in any case.
2. **But a battery fire at the bed's windows can take every way out at once.** A cooking fire leaves some. That is why a rare thing still rules out a place.
3. **Carts trade a rare deadly danger for a daily small one,** and work only if done every time. A fixed stand removes the daily one; the rare one remains, and 10 m is still to be shown to be enough. That speaks for the home site, not for its safety.
4. **If nobody got out, the worst case,** two people and one fire in 10,000 years would mean about four times the deaths of the road figure; at the assumed worst for a towed unit, about 36 times. Many such fires would hit while people are awake or away, so the true figure is lower, how much is unknown. **Rare, and still possibly the biggest deadly danger here if the unit stands at the bed.** The owner can weigh it; we do not call it acceptable.

## Advice

1. **Do not hang it on this house,** neither in front nor behind.
2. **If the house mostly stands at one place: two units fixed upright there, 10 m or more away and 2 m apart,** and the house runs on them as on a hookup. On the road it then needs a hookup.
3. **If it must run by itself anywhere: carts,** with a unit whose maker allows it, at 10 m or more. Discover names trailers but warns of "excessive" vibration. Products: battery cooling thread, `battery-wall-units.md` (coming).
4. **The question for the owner was:** must it run without a hookup everywhere, or mainly at one home site? Answered: the batteries stay on board.
5. **Ask for one figure before anything is bought:** litres, seconds and hydrogen fluoride of a failing unit.

## Still to be shown

Everything by test. **Reviewed** by one separate reviewer, 6 findings, all acted on; the worst: 5 and 10 m called good on paper against this page's own table, and a rear wall called possible that does not fit. The two sections on what would change the no and on how likely it is had a second reviewer, 5 findings, all acted on: the worst made the danger look smaller than the road. The corrected text still needs a second review. Gas and poison of this unit. Weights, hitch, cables and cold: other threads. The post at a home site is this page's idea, not yet looked at by anyone else.
