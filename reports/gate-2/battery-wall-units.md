# Two Powerwall-style batteries: which ones, and where

2026-12-25, first page. **DRAFT. Makers' papers read as text through a reader program, and hand sums. Nothing bought, built, burnt or measured; nobody contacted. Nothing here is called safe.** The owner decided on 2026-12-25: about 27 kWh of lithium in Powerwall-style units, off-grid as well as at a hookup. The lead way is closed.

> **Later the same day the owner decided: "The batteries must stay on board the tiny house somewhere at all times."** So carts, the truck's bed and a stand at a home site are closed. This page stays as the record of products, fire tests and places. What comes next: the best arrangement on board.

## Answer at this point

1. **Not the Powerwall itself.** By Tesla's [owner's manual](https://energylibrary.tesla.com/docs/Public/EnergyStorage/Powerwall/3/OwnerManual/Print/en-us/Powerwall-3-Owner-Manual-EN-US.pdf) it is still to be designed nor under warranty for uses that move, and "Fully off-grid systems are not supported" ([design page](https://energylibrary.tesla.com/docs/Public/EnergyStorage/Powerwall/3/SystemDesign/en-us/GUID-3E19662A-E501-47DB-81AE-E9EC19735B8B.html)).
2. **No place on the house is shown to let everybody out,** also not with a wall unit that passed a fire test. The fire thread judges the places in `reports/gate-3/wall-battery-places.md`.
3. **Best documented wall unit: Discover, 16 kWh.** Its **house version** has a full report with gas amounts. Its vehicle version, MOBILE, is not named in that report.
4. **Victron SuperPack NG has a threaded outlet for its gas,** the only one we found. **An idea to check with the maker, not a way yet.**

## Wall units, from the makers' papers

| | Tesla Powerwall 3 | Discover MOBILE | EG4 WallMount outdoor | FranklinWH aPower 2 | Pytes V10 / V12 |
| --- | --- | --- | --- | --- | --- |
| Energy, one unit | 13.5 kWh | 16 | 14.3; newer one 16 | 15 | 10 / 11.8 |
| Weight, one unit | 132 kg | 136 | 140 | 162 | still to be looked up |
| Size, mm | 1105 x 609 x 193 | 900 x 465 x 247 | 916 x 566 x 232 | 1149 x 750 x 300 | still to be looked up |
| **Vehicle or trailer** | **forbidden** | RVs and "mobile construction trailers" listed as places; **nothing on being towed;** not with "excessive vibrations", salt spray or condensation | not mentioned; "residential" | not mentioned; no moving without consent | still to be looked up |
| Off-grid | **not supported** | yes, through our inverters | yes, through our inverters | yes; own control box | through inverters |
| Fits our 48 V and 120 V design | no, 120/240 V | yes | yes | no, 120/240 V | 48 V |
| Extra box | Gateway or switch | translator, $350 | none found | aGate or meter controller | |
| Works at | -20 to 50 °C | air 4 to 40 °C asked, heater inside | charge 0 to 50, heater inside | -20 to 50 °C | |
| Position | wall or floor | on its back advised | upright, feet carry it | level | wall |
| Price, one unit | $11,500 to 16,500 installed | $4,273; house version [$3,248](https://ressupply.com/batteries-and-enclosures/discover-energy-helios-ess-52-48-16000-battery) | 16 kWh: $3,835 | still to be looked up | |

Sources: Tesla [data sheet](https://energylibrary.tesla.com/docs/Public/EnergyStorage/Powerwall/3/Datasheet/en-us/Powerwall-3-Datasheet.pdf), [price page](https://www.solargenadvisor.com/tesla-powerwall-3-cost/); Discover [manual](https://discoverbattery.com/s4x_files/resources/dlm-16000-48v.pdf), [shop](https://www.solar-electric.com/discover-dlm-16000-48v-16kwh-48v-314ah-battery.html); EG4 [manual, 14.3 kWh](https://eg4electronics.com/wp-content/uploads/2024/04/EG4-14.3kWh-PowerPro-WallMount-AW-Manual.pdf), [shop, 16 kWh](https://www.currentconnected.com/product/eg4-wallmount-314ah-allweather-lithium-battery); Franklin [data sheet](https://www.franklinwh.com/document/apower-2-datasheet), [manual](https://www.franklinwh.com/document/franklinwh-system-user-manual-agate-1_3--apower-2), [warranty](https://www.franklinwh.com/document/franklin-home-power-fhp-limited-warranty-for-end-users-en).

## Their fire tests: "passed" does not mean little gas

One cell is heated on purpose until it bursts.

| | Cells that ran away | Burnable gas | Hottest wall | Strongest heat | Flame outside | Paper |
| --- | --- | --- | --- | --- | --- | --- |
| Powerwall 3 | 2 of 26; the module alone did not hold the event | **not given** | 54.6 °C | not noted | none | [maker's summary](https://www.solarelectricsupply.com/media/sparsh/product_attachment/PW3_UL9540a.pdf) |
| Discover, house version | 4 of 16 | **684 L** | 75 °C | 7.1 kW/m² on the next unit | none | [full report](https://discoverenergysys.com/s4x_files/resources/830-0106-helios-ul9540a-3batt-testreport.pdf) |
| **Pytes V12** | **all 16,** over about an hour | **5,620 L** | 119 °C | 26 kW/m² on the wall | none | [full report](https://cdn.currentconnected.com/2025/10/24162136/Pytes-V10-V10-Battery-UL-9540A-Certification.pdf) |
| EG4 | not given | not given | not given | not given | not given | [one-page statements](https://bigbattery.com/wp-content/uploads/2024/08/EG4-LL-WallMount-280Ah-UL9540A-Test-Verification.pdf); the manual asks for 80 m³ of room air without ventilation |
| Franklin | not given | not given | below limit | not given | none | [summary](https://www.franklinwh.com/document/ul-9540-a-report-summary-and-installation-guidance-for-apower-2) |

**Three papers with details show no flame outside the case; EG4 and Franklin publish too little to judge.** So never buy on the word "passed" alone.** Pytes met the listed marks with eight times Discover's gas. None of the papers read covers a unit that is towed, lying down or crashed, and none says how much hydrogen fluoride comes out.

## Batteries whose papers name vehicles

| | Discover DLP-E-48V | Lithionics 51 V 315 Ah | **Victron SuperPack NG 51.2 V** |
| --- | --- | --- | --- |
| For about 30 kWh | 6 units, 300 kg | 2 units, 274 kg | **6 units, 246 kg** |
| Vehicle words | "Designed to ... SAE J3060 Heavy Duty Vibration Level 3" | "UL 1973 Certified for Motive Applications" | brackets for vehicles supplied; also "sensitive to mechanical shock"; car rule for radio noise only (ECE R10) |
| Fire test of the whole unit | none found | none found | none found; **cells only, approval of the whole battery "pending"** |
| **Gas outlet** | still to be found | still to be found | **safety valve with 3/4 inch thread; gas to be led outside** |
| Cold | says charging from -20 °C, cells from 0 °C; heater inside | charge from 0 °C, 140 W heater on 12 V | charge blocked under 0 °C, heater inside |
| Weather | IP65 | IP66, upright only | IP65, never upside down; keep from heavy rain and direct sun |
| Alarm by wire | data link | app; contact still to be found | one wire can drive a relay at **low charge** if set in the app; the fault wire may not drive a relay itself; **no fire or gas signal** |
| Price | still to be found | on request | $3,060 each, about $18,400 |
| Paper | [data sheet](https://discoverbattery.com/s4x_files/resources/dlp-e-48v-data-sheet.pdf) | [data sheet](https://lithionics.com/wp-content/uploads/51V-315Ah-Lithium-Ion-Battery-Module-Data-Sheet.pdf) | [manual](https://www.victronenergy.com/upload/documents/Lithium_SuperPack_NG/219778-Lithium_SuperPack_NG-pdf-en.pdf), [shop](https://www.solar-electric.com/victron-energy-lithium-superpack-51-2v-100ah-ng.html) |

**So it does come down to a choice.** Wall units have fire papers, and vehicles are at best listed as a use. Vehicle batteries have some words on shaking or a gas outlet, but no fire paper of the whole unit was found. Discover MOBILE stands between the two.

## The places again

Complete weights, with fixing, shield, guards, cables and switches. CALCULATED from ASSUMED parts; the weight list now holds 412 kg.

| Place | Complete weight | Hitch | Judgement |
| --- | --- | --- | --- |
| Front wall over the truck | 397 to 419 kg | **29%** | **Out:** weight, and beside the bed windows |
| Rear wall outside | 397 to 419 kg | 19 to 20% | **Fails as drawn.** Glass door, 0.91 m of distance and two units side by side need 2,629 mm; the wall has 2,420. One above the other fits, but no fire test of that was found, and the heat pump must move. The glass door is no way out in that fire, and a crash from behind hits the batteries |
| Carts, 10 m or more away | 427 kg | 23.6%, or axles forward | **Closed by the owner.** Was the least bad on fire; at 10 m our rough sums still give 170 ppm of carbon monoxide or more |
| Truck's bed | 379 kg in the truck, 15 on the house | must lie between 1,006 and 1,159 kg | **Closed by the owner, and still to be shown to work:** too heavy unless 239 kg of tools and belongings move to the house; people ride just ahead of the batteries; a fire takes the truck they would leave in |
| Six vehicle packs behind the wheels, gas hose | 387 to 409 kg | about 20% | **Only an idea,** see below. Fire still has to judge it |

- **No way on the house saves the hoped-for 100 kg.** Two bare units weigh 272 kg, but the heat shield alone is 69 to 91.

## Leading the gas away: an idea to check with the maker

- **From the manual:** a 3/4 inch threaded outlet for a gas fitting; in a closed space the gas is to be led outside; valve and outlet must stay clear at all times. **No length and no back-pressure is given, and a long hose is our idea.**
- **How much gas one pack of 100 Ah gives is still unknown.** With Discover's behaviour about 280 L in all. Other 100 Ah packs in [our list](battery-packs.md) lost 8 of 16 cells and gave about 260 to 640 L that burn. With Pytes V12's behaviour about 2,400 L, more than a whole Discover unit. **Smaller packs are still to be shown to mean less gas.**
- **Pressure in 1 m of 20 mm pipe:** about 0.3 kPa at the test's pace, about 2 for one cell in 30 seconds, **about 75 for one cell in 5 seconds, and over 300 with Pytes' amount of gas. A flat metal case will hardly hold that.** What it does hold, and when the valve opens, is still unknown.
- **What can defeat it:** gas leaving through the case or plugs; flame running back through the pipe; packs on one pipe pushing gas into each other; a pipe crushed or frozen shut. And its end must be where nobody breathes it.
- **First step that could throw it out:** ask the maker for the cell's gas figures, the valve's opening pressure and whether a pipe may be fitted; then burn one pack with its pipe on. A good result allows the next tests (neighbour packs, lit gas, blocked pipe, several cells). **It does not show that the place is safe.** Both need the owner's yes.

## Signals the night alarm needs

No unit read here has a documented plain contact for its charge. Discover and EG4 give it over a data link (Discover through its translator box); Victron gives one signal at low charge and an app. **So plan our own wired battery meter for each half,** and our own gas detector, as today. "Not found" means still to be found in the pages read. Whether one half may feed both climate units is electrical's question.

## Checks

`python sim/battery-box/wall_units.py`; `tests/test_battery_wall_units.py`. Truck figures from `sim/loading/plan.yaml` of the main branch. One separate review, ten findings, worked in; the corrections still need a second review. The reader program gives text only: a person must open the papers before money is spent. Prices and the EG4 and Franklin columns were not checked by the reviewer.
