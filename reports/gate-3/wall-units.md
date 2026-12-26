# Two wall units of lithium: judged by fire in two places

**Truck, frame and stand are out: the batteries stay on board at all times (Kurt, 2026-12-25). MERGED into `reports/gate-3/wall-battery-places.md` (bed fire thread, branch `gate3/false-alarms`). Where the two differ, that page counts.** This one stays only for its sums, which a test repeats.

2026-12-25. **DRAFT, a study for the battery thread. Hand sums, no test of our own; nothing here calls a unit or a place safe.** Kurt decided for about 27 kWh in wall units of the Powerwall kind. Example here: two Tesla Powerwall 3. Method and limits: [open-unit.md](open-unit.md).

**Result:**

- **The truck's bed fails before fire is even asked:** upright the units are too high for the space under the house's neck, and the truck has too little load left. A frame that rides flat and stands up at the site, **10 m or more from house and truck,** is worth a study if its maker allows it.
- **The rear wall: no,** in any version we can sum.
- **A third way, simpler: a fixed stand at the place where the house usually lives.** Units upright on the ground, 10 m or more away, never driven. On fire it is the best of the three. Its price: no big battery elsewhere.
- **First of all the maker's word:** "Powerwall is not designed nor warrantied for non-stationary applications" ([installation manual](https://energylibrary.tesla.com/docs/Public/EnergyStorage/Powerwall/3/InstallManual/BackupSwitch/en-us/GUID-26E80405-695F-49DD-BADB-A56BB880D575.html)). Truck and rear wall both move the unit. **As long as that stands, neither can be chosen with this product,** whatever the fire sums say.

## What the fire test changes

[Tesla's guide to its test](https://www.solarelectricsupply.com/media/sparsh/product_attachment/PW3_UL9540a.pdf), tested in November 2022. **Read through a page reader, not opened by a person.**

| Point | Discover, tested 2025 | Powerwall 3 | What it changes |
| --- | --- | --- | --- |
| Cells that ran away | 4 of 16 | The heated one and one neighbor, of 26 | Fewer cells and less gas in this one kind of failure |
| Flame outside | None | None | Nothing: gas can still find a spark outside |
| Hottest wall | 75 °C | 54.6 °C, 39.1 above the room | On a hot day about 80 °C is thinkable (CALCULATED: 40 + 39). Our foam softens near 75. The shield stays |
| Gas | 684 L that burn | **No litres given** | The distances below rest on a guess |
| Hydrogen fluoride | Not in the text | Not in the text | Unknown, as before |
| Where gas comes out | Stains on one side | Unstated; the module is "semi-open" and leads the gas away | Ask |
| Hottest neighbor unit | Did not catch | 96.3 °C for longer than a moment; one short reading of 173.4 is called a sensor fault. Cells vent at 174 | The next unit stayed whole, 25 mm away |
| Position | On a wall, indoors | On a wall; the guide also calls an indoor floor test representative of standing on the ground outdoors. At most 2° of lean to the side | Good for a unit upright on the ground. Riding flat and shaking are not covered |

**So it is more than the amount of gas, but less than it seems.** Good news in three points: spread stopped early, no flame, a cooler wall. **It is one test with one heated cell.** A crash, water, a charging fault or a fire from outside can start many cells at once, and the unit has its own inverter inside. The module alone did not contain the event; only the whole unit passed. **For planning keep four cells beside two,** until the maker gives litres, time and gas mix.

## Distances

Two cells of 0.52 kWh give about 230 L, carbon dioxide included, if they behave like Discover's (ASSUMED; 180 L would be only the part that burns). `sim/fire/open_unit.py`, light wind of 1 m/s straight at the opening, burning limit 5.8%, a quarter of it 1.4%. SAF-10 allows 1,400 ppm of carbon monoxide on a way out.

| Distance | Two cells in 30 s | Two cells in 5 minutes | Four cells in 30 s |
| --- | --- | --- | --- |
| 3 m | **5.6%, 4,790 ppm** | 0.6%, 480 ppm | **11.3%, 9,580 ppm** |
| 3.7 m | **3.7%, 3,150 ppm** | 0.4%, 310 ppm | **7.4%, 6,300 ppm** |
| 6 m | 1.4%, 1,200 ppm | 0.1%, 120 ppm | **2.8%, 2,390 ppm** |
| 10 m | 0.5%, 430 ppm | 0.1%, 40 ppm | 1.0%, 860 ppm |

| Gas in 30 s | A quarter of the burning limit reaches |
| --- | --- |
| Two cells, 229 L | 5.9 m |
| Four cells, 458 L | 8.4 m |
| Eight cells, 916 L | 11.8 m |

**On a calm night about 2.7 times as far:** 16 m for two fast cells, 23 m for four. The rule behind this is made for 100 m and more; close by it is rough. **Hydrogen fluoride is not in it, and no normal distance downwind can be called safe from it while a cell bursts.**

## 1. In the truck's bed

**What fails before the fire:**

- **Height.** A unit is 1,099 x 609 x 193 mm ([Tesla](https://service.tesla.com/docs/Public/Energy/Powerwall/Powerwall-3-with-Gateway-3-Installation-Manual-NA-EN/GUID-EC527BC7-4750-4425-BBC4-DB8C000339B3.html)). Our [loading plan](../gate-4/loading-plan.md) allows 43 cm in the bed, because the house's neck lies over it and swings in every bend; the newer neck is 86 mm higher, so perhaps 52 cm. Upright neither 1,099 nor 609 mm fits. **Only flat fits, and nothing read allows that.**
- **Floor of the bed.** Side by side flat they are 1.22 m wide without a frame; between the wheel boxes there are 1.28 m. The strip for the coupler, the place for work on the chains and today's load take most of the bed. Still to be drawn.
- **Weight.** Two units weigh 260 kg, the frame perhaps 60 to 100 more (ASSUMED): 705 to 794 lb. The rear axle has 328 to 671 lb left with today's load (loading plan, calculated for bare trucks). **The door sticker is tighter:** at our least sticker of 4,300 lb the plan leaves 86 kg, so 234 to 274 kg would have to leave the truck, or it needs a higher sticker. And the house's own limit counts everything aboard; whether batteries in the truck count there is not for this page.

**By fire, once at the site:**

- **Truck with the units in its bed, parked 10 m away: no.** The truck is the warm vehicle and the way to leave. A battery fire would take both, and the truck's fuel makes the fire far larger: at 8 MW about 9 kW/m² at 5 m, 3.5 at 8, 2.2 at 10 (CALCULATED, size of the fire ASSUMED). Every trip to the shop would also leave the house without power.
- **Frame on the ground, truck gone: only this one.** **10 m or more from the house, and from the truck, a neighbor and any path. Under 10 m: no.** Ten meters are a planning figure for light wind, not a safe distance: four cells on a calm night reach about 23 m, and hydrogen fluoride has no figure. **At any alarm everybody leaves crosswise to the wind and goes far away.**
- Bare ground or gravel, no dry grass, nothing above. 2 m between the two units, or a shield between: 100 mm are the maker's least, and one event must not take both halves. It is let down to the ground, because a frame of 330 kg on high legs tips. Wind, soft ground and the 2° have to be worked out.
- **While hitched nobody is in the house,** as with the carts: the units lie under the bed's floor. That also bars a night at a rest stop, and it has to be a wired warning, not a rule on paper.

**People in the cab on the road:**

- The units would lie less than a metre behind their backs. **Gas from the bed is drawn to the cab's rear window and vents.** The window is fixed or shut with a contact.
- **Wired alarm in the cab** for gas, heat, smoke and for its own broken wire. Then: stop, engine off, everybody out, crosswise to the wind, 100 m away, call the fire service, never open the bed. The house may be lost.
- **Between units and cab** a steel wall with an air gap that holds flame long enough to stop and get out; 5 minutes is a guess. **The hold-downs must keep 260 kg from coming through the cab in a crash;** the usual figure for cargo, 0.8 g, is for braking and not for that. No figure of ours exists.
- Units off and split from the house while driving. The garden's pumps then need another small supply. Rules for carrying batteries this size on the road are still to be looked up.

**Worth studying:** units flat in the bed, off; house unhitched, truck drives to the place, four jacks take the frame, truck leaves, frame goes down and is turned upright. **It hangs on two yeses from a maker: may be driven, may ride flat,** and on a drawing of the bed. And every stop costs that work twice, with 330 kg on jacks.

## 2. On the rear wall

**No.**

- **The glass door beside it is lost as a way out and as a window that holds.** Published rules ask 0.91 m to a door as the least for mounting, and burning gas breaks ordinary glass.
- **Front door at 3 m:** two fast cells bring gas about at the burning limit, and more than three times the carbon monoxide allowed. That is the straight line; the house in between helps by an amount still to be worked out. **With the rear door gone it is the only door.**
- **Bath window at 3.7 m:** far over both limits with fast cells.
- **Sleepers at 6 m** are at the limit with two fast cells in light wind, and over it with four or on a calm night.
- **Crash:** the rear end is where another car hits. Our earlier list says "not there", and that stands.
- **Hitch:** some 330 kg and a shield of about 70 to 116 kg at the very end take load off the hitch, which must keep 18.8%.

**A better version?** Without the glass door, with a shielded wall and units that swing out, crash, heat and light can be argued about. **Gas cannot:** four fast cells need 8.4 m, and the body is about 7.4 m long. So there is none I would call worth studying.

## 3. A fixed stand where the house usually lives

Not asked, found by the review. Two units upright on a base of concrete or gravel, 10 m or more from house, truck and neighbors, a shield or 2 m between them, a guard against cars. The house plugs in by one cable; it carries only a small battery for alarms, lamps and the garden's pumps on the road.

- **What falls away:** driving, riding flat, a crash, the truck's and the hitch's load, forgetting it under the house. The maker's ban on moving use probably too; it must say so. The weight does not count in the house.
- **What it costs:** off the grid only at that place. Elsewhere a hookup, or a night without the big loads. **That changes what Kurt asked for, so it is Kurt's to choose.**
- **What stays open:** 10 m on a calm night, hydrogen fluoride, cold down to -20 °C and below, the cable on the ground, theft, and permission for a fixed installation.

**On fire alone the order is: stand, then frame on the ground, then nothing.**

## Asked of the maker, before any drawing

Litres, mix and time of the gas for each cell; hydrogen fluoride; on which side it leaves; whether the unit may be driven, ride flat, and stand on a frame outdoors; what several failed cells do; what happens after a hard knock. **Nobody has been contacted.**

## Checks

One separate review by a Claude helper, 8 findings, worked in. The worst: the first gas figure left out carbon dioxide and made every distance about a tenth too short, 7.5 m was called worth studying, and the rear wall had a "version" that broke our own limits. The corrections still need a second review. **Decides:** a fire engineer, and the maker in writing.
