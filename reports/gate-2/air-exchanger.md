# A new fresh-air exchanger

**Recommendation: RenewAire EV Premium S with a small preheater in its outdoor air duct.** The exchanger moves 15 L/s with about 16 W instead of 30, weighs the same as planned (14.5 kg), costs about $1,106 and is in stock. It has no pause for defrosting. The preheater (1 kW at most, about $600, up to 4.5 kg) keeps the core at -10 °C or warmer, so both fans run on at any cold. **Not good enough yet: sound.** Without a silencer the duct is 12 to 15 dBA too loud at the pillow.

Proposal for climate, which owns this choice. Everything is still to be bought, measured or tried in frost.

> **Corrected 2026-12-25 by [quiet-air.md](quiet-air.md):** all fresh air into the rooms instead of 10 L/s to the bed; preheater of another make, set to -7 °C instead of -10, 126 kWh a year in Minneapolis instead of 78; two soft silencers; a way out for the spare fan's air. Where the two differ, the newer one counts.

## What it must do

- Bring 15 L/s of outdoor air (32 CFM), 10 of it to the bed. After any one failure, and in frost, still 7.5 L/s at the bed (SAF-14).
- Bring back heat and moisture. The house model counts 75% and 50%.
- Everything together at most 30 dBA at the pillow (SYS-010).
- Our walls are 137 mm thick.

## Products compared

At about 15 L/s, both ways.

| | Watts | Heat, moisture back | In frost | Weight | Sound | Price, state |
| --- | --- | --- | --- | --- | --- | --- |
| **[RenewAire EV Premium S](https://renewaire.com/wp-content/uploads/2025/04/Submittal-EVPremiumS-ECM-Jun2024.pdf)** | 13 at 28 CFM, 28 at 51; about 16 for us | 74%, 58% [as a whole unit at 24 L/s](https://assets-f02205d260.cdn.insitecloud.net/865a262d843a36c/LIT112-SLBRGREVPremiumCatalog.pdf) | runs on; [maker's specification, not a test: no frost above -23 °C under 40% humidity](https://renewaire.com/wp-content/uploads/2025/06/EVPremiumSMLX-CSI2024.pdf) | 14.5 kg | [46 dBA case, 43 to 73 dBA in the duct](https://assets-f02205d260.cdn.insitecloud.net/865a262d843a36c/LIT112-SLBRGREVPremiumCatalog.pdf), sound power | [$1,106, in stock](https://hvacdirect.com/renewaire-ev-premium-s-energy-recovery-ventilator-130-cfm-120-v.html) |
| [Panasonic FV-12ESC1](https://www.targetsales.com/wp-content/uploads/2025/09/Panasonic-IAQ-Full-Line-Catalog-Sept-2025.pdf) | 21 at 36 CFM; 83 at -25 °C and 66 CFM | 89%, moisture still to be read | less air below -5 °C, [stops in great cold](https://na.panasonic.ca/hubfs/PCI%20-%20Panasonic%20North%20America%20Canada/IAQ/Ventilation%20Resources%20and%20Images/ERV/English%20Resources/Installation-Manual_Operation-Manual_ERV_IntelliBalance_English_Dec_2025_Bill29.pdf?hsLang=en-ca) | still to be found | still to be found | [$1,076, in stock](https://www.supplyhouse.com/Panasonic-FV-12ESC1-Intelli-Balance-120-Elite-Plus-120-Energy-Recovery-Ventilator-ERV-30-120-CFM-Standard-Plug-In-Any-Climate-FV-12ESC1) |
| [Mitsubishi Lossnay VL-100U5-E](https://www.csmtrade.eu/storage/665/02_katalog_lossnay.pdf), on the wall, no ducts | 17 | 80%, moisture still to be read | maker: [stop it below -10 °C if humidity is over 40%](https://www.mitsubishi-electric.co.nz/materials/PRODUCT/Ventilation/VL-100EU5-E/03_Manuals/1_Operation/OM_VL-100(E)U5-E_875HF7601.pdf) | 7.5 kg | 25 dB | 220 to 240 V only, no US seller found |
| [Vents TwinFresh RW1-50-2](https://shop.vents-us.com/products/vents-twinfresh-expert-rw1-50-2-wi-fi-ductless-energy-recovery-ventilator), at least two | 5 to 7 each | up to 93%, moisture no figure | page says both -15 and -20 °C | still to be found | 0.6 sone at 3 m | $779 each; wall of 150 mm |
| Box of our own: [moisture core](https://core.life/wp-content/uploads/2026/02/CORE_Productsheet-F-ERV-366_EN.pdf) 1.7 kg, two [24 V fans](https://img.ebmpapst.com/products/datasheets/DC-centrifugal-fan-RG1251914N-ENU.pdf) at 4.9 W | about 11, ASSUMED | no figure read | it is still to be tried | about 7 kg, ASSUMED | no figure | no price |

**Why the RenewAire:**

- It is the only one read whose maker names a frost limit below -20 °C and lets it run on.
- Its two fans have separate speed dials ([manual](https://renewaire.com/wp-content/uploads/2025/05/EV_PremiumMAN_160083_006_NOV25.pdf)), so the two air streams can be balanced.
- The maker sells a duct heater that its manual names for warming outdoor air ahead of the exchanger.
- It has no drain to freeze and may be mounted in any position.

**The 16 W** lie between two readings of the maker with almost no duct resistance. A silencer, long ducts or a dirty filter raise it, perhaps to 20 or more (ASSUMED).

**What speaks against it:** 120 V, so inverter A must stay on. The box of our own would save about 0.1 kWh a day more and 7 kg, but needs a design, a frost test and a fire check of its own. Worth a second look later, not now.

**Moisture is lost, not gained.** The heat share is a little under what the climate study counts, the moisture share a little over, both at 24 L/s; at 15 L/s both should be better. So the study's result should hold.

## Air at -20 °C and below

**Humidity decides when a core freezes,** and the papers differ:

| Source | Frost starts, or the maker says stop |
| --- | --- |
| RenewAire's specification | under -23 °C at 40% humidity; a guide text, not a test |
| Mitsubishi's manual, paper core | table for indoor air: 40% at -10 °C, 35% at -15, 30% at -20 |
| [A laboratory test](https://www.sciencedirect.com/science/article/abs/pii/S0360544223022880), another core | under -14 °C at 50% and 22 °C |

Our rooms shall have 40 to 60% (SYS-004), and the house model lets them reach 53%. So nobody can promise that the bare exchanger stays free of ice at -20 °C.

**Three ways compared** ([table](../../sim/air-exchanger/exchanger.md), CALCULATED):

| | At -20 °C | At -34 °C | Air stays balanced | Verdict |
| --- | --- | --- | --- | --- |
| **Preheater to -10 °C** in the outdoor air duct | 181 W, then 36 W to reach 16 °C | 435 W | yes, 15 in and 15 out | **choice** |
| Outdoor air at half, the rest straight in by the spare fan | 326 W to reach 16 °C | 453 W | only while both fans run; one dead fan leaves the bed short of air | out |
| Pause to defrost, as the old Panasonic | 0 | 0 | no: almost no fresh air for 47 of 51 minutes below -30 °C | out |

**Preheater:** [RenewAire RH-W, 6 inch, 1 kW, 120 V](https://renewaire.com/wp-content/uploads/2025/06/RH_Duct-Heater_138307_005_OCT20.pdf), with the remote duct sensor the manual asks for in this use. It gives only as much heat as needed, turns down when air is missing, and has two overheat cut-outs, one of them reset by hand. It needs at least 30 CFM; we have 32, so there is almost no margin. From [$600](https://www.positive-energy.com/product/renewaire-rh-electric-duct-heater-for-erv-systems/). A similar one: [S&P DH6](https://www.sylvane.com/products/soler-palau-dh6-120v-inline-duct-heater), $651.

- **Energy:** 78 kWh a year in Minneapolis, 8 in Denver, none elsewhere. In the coldest night there up to 435 W, about 10 kWh a day: **not from the battery. On battery nobody sleeps in the house below -10 °C forecast anyway, on a post not below -15.**
- **It adds to half A,** which already carries too much. Its breaker must allow 1 kW beside the room's climate unit: electrical.
- **Humidity:** hold the rooms at 40% while it is under -10 °C outdoors. Still inside SYS-004, at its lower edge. Climate must say whether the garden allows it.

## When something fails

The existing plan already has a spare outdoor air fan (F2, 24 V, battery half B, own damper), which a relay starts when the exchanger (F1) gives no air for 60 seconds. This proposal keeps that and adds:

| Failure | What must happen | Air at the bed |
| --- | --- | --- |
| Preheater dead | exchanger runs on, warning; ice may build up over hours; then the next line | 10 L/s |
| **Either** of the exchanger's fans dead, ice, or inverter A off | **both** its fans stop, F2 starts, alarm | 7.5 to 10 L/s from F2 |
| F2 dead as well | alarm, hand vent and bed window | by hand |
| Smoke, battery gas | F1, F2 and preheater off and **locked off** until a person resets them | none, everybody leaves |
| Smoke outdoors | F1 and F2 off by hand, 60 minutes at most | none |

- **Both air streams need a sensor.** With only the used-air fan running, the house sucks air in through gaps, perhaps heater fumes. With only the outdoor fan running, damp air is pushed into cold walls.
- **The smoke and gas lock must beat the relay that starts F2.** Otherwise a stop for smoke looks like missing air and starts the spare fan. Controls must show this in a test.
- **F2 alone still pushes 10 L/s in and nothing out.** The air leaves through gaps; and at -20 °C it needs about 430 W to reach 16 °C. Both are open points of today's plan, not solved here.

## Sound

The maker's sound power at about 40 CFM: case 46 dBA; into the rooms 43 dBA through 1.5 m of insulated flexible duct, 73 through a hard one. In a small bed space that is **40 to 43 dBA at the pillow** (CALCULATED, simple formula). All machines together may make 28 (ICD-08). So the bed duct needs a silencer that takes off **at least 15 dBA,** and the unit must hang away from the bed behind a door or panel. No silencer is chosen; about 3 kg ASSUMED. At night it runs at the same 15 L/s, so slowing down is no way out.

## Open

1. Silencer and ducts, then the real watts.
2. **Place:** 571 x 603 x 241 mm, room for the filter door, two ducts of 150 mm. Openings 3 m from the heater's exhaust and the battery vent, above the snow, **not in the front wall and not under the raised floor** (hazard list, HZ-62). Layout.
3. Use on the road: the maker's papers read do not speak about it.
4. A frost test of the real unit with preheater at -20 °C, 40 and 50% humidity.
5. Preheater: no listing mark was found in its manual.

**Checked:** one separate review, 11 findings. It turned the frost plan round: the first version ran the outdoor air at half and is withdrawn. The corrected version still needs a second review.

## Files

`sim/air-exchanger/exchanger.py`, `exchanger.md`, `tests/test_air_exchanger.py`. Its electricity is counted in [daily-power](daily-power.md).
