# Sealed lead battery at 48 V: products

> **A record only, not a plan.** On 2026-12-25 the owner decided for about 27 kWh of lithium in wall units, no lead. Kept so that nobody searches again.

> **On paper only. Nothing chosen, bought or asked.** For the version of the house that lives at a hookup. The design is the battery thread's: `battery-if-no-carts.md` and `battery-hookup-box.md` on branch `gate2/battery-box`. Read on public pages on 2026-12-25, some of them stored copies.

**Answer: batteries, a charger, a gas sensor and a meter exist as products. Four things do not fit yet:**

1. **5 A a string is less than the battery makers ask for.** Power-Sonic recommends 0.1 to 0.3 times the capacity, so 11 A or more; Lifeline's manual at least 0.2 when the battery is cycled deeply. Charged more slowly for years it may lose life. Two others state only an upper limit. So: more air through the box and a higher limit, or a battery whose maker accepts 5 A in writing (a question to a maker needs the owner's yes).
2. **No voltage guard that fits was found.** The nearest ends at 60 V by its maker's sheet, but charging in frost may need 61 to 62 V (CALCULATED); and it switches back by itself, where the design asks for a reset by hand.
3. **No warmer for direct current was found.** Those read run on 120 V, so in an outage in frost nothing warms the battery.
4. **It costs about twice the $3,100 planned.** Eight of the cheapest battery with a V-0 case, which is out of stock, and the guards come to about $6,100, without box, meters and warmers (CALCULATED). The proposed battery has no price yet.

## Batteries, 12 V. Four make one string of 48 V

| | Ah | kg | Size, mm | Case | Charge | Temperature | Price each |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Discover DT12-100XS](https://discoverbattery.com/products/search/dt12-100xs-f12m8) | 110 | 32.0 | 395 x 110 x 286 | V-0 | upper limit only | use -40 to 50 °C, **charge -10 to 50**, store -20 to 60 | not found |
| [CSB TPL121000TFR](https://csb-battery.com/wp-content/uploads/2026/03/CSB-Datasheet-TPL121000TFR-01312026.pdf) | 110 | 34.8 | 390 x 105 x 280 | V-0, UL 1973 and 1989 | at most 30 A | use -15 to 50, charge -15 to 40 | [$639, back order](https://canadianbatterystore.ca/?p=11386), currency not clear |
| [Power-Sonic PGFT-12V110H, fire-retardant version](https://www.power-sonic.com/?p=5042) | 106 | 31.5 to 34.5 | 394 x 110 x 286 | V-0, UL 1989 | **11 to 32 A advised** | charge -20 to 40 | [$252, out of stock](https://nextsecuritycorp.com/fr/products/pgft-12v110h-m6-fr-power-sonic) |
| [EnerSys PowerSafe 12V100FC-FT](https://www.batterystore.com/?p=83632) | 100 | 31.0 | not read | V-0 | not read | not read | $617, out of stock |
| [Victron AGM 110, BAT412101084](https://www.solar-electric.com/victron-energy-12v-110ah-agm-deep-cycle-battery.html) | 110 | 32 | 330 x 171 x 220 | the shop says "ABS fireproof"; no rating found | at most 22 A | not read | $296 |

- **Working proposal: Discover DT12-100XS,** the only one read whose sheet allows *discharge* down to -40 °C. **That does not protect a part-empty one:** half full it freezes at about -25 °C. Stored only down to -20, charged not below -10. So the box must be warmed all the same. Its charging voltage is 58.8 V a string. Reserve: CSB, with the best papers.
- **Four weigh 126 to 139 kg, eight 252 to 278,** without box. The plan's 155 and 300 kg leave 16 to 29 and 22 to 48 kg for box, trays and guards.
- **They are slim, with terminals in front.** Eight side by side with 10 mm between them are about 0.95 m x 0.40 m, 0.29 high. The place on paper is 0.61 x 1.08 m: one row fits across it with about 65 mm at each end; two rows of four, 0.47 x 0.80 m, also fit. Foam, tray, guards and air must go into what is left. CALCULATED; not checked with the layout.
- They are made for standby. Many deep discharges are not their job, and no page speaks of a trailer's shaking.

## Charger, one for each string

| | Current | Temperature | Price | Doubt |
| --- | --- | --- | --- | --- |
| [Mean Well NPB-450-48](https://trcelectronics.com/products/mean-well-npb-450-48) | 6.8 A by its size, **above the 5 A limit;** less only by a screw | -30 to 70 °C, less in heat, UL 62368-1 | $179, to order | **its voltage can be set up to 80 V, so a wrong setting overcharges: the second cut-off is a must.** Set at 57.6 V, Discover asks 58.8. Corrects for cold only while floating, 0 to 40 °C. 1.02 kg ([maker's manual](https://www.meanwell.com/Upload/PDF/NPB,NPP-E.pdf)) |
| [Quick Charge OB48-5](https://chargingchargers.com/quick-charge/ob48-5.html) | **5 A at most by its size** | not read | $212 to $239, built to order | 6.4 kg; no correction for temperature and no UL listing mentioned |
| [Victron Smart IP43 48/13](https://www.epochbatteries.com/products/victron-smart-ip43-charger-48v-13a-psc481350095) | 13 A, 3.3 by setting | -20 to 60 °C | $468, in stock | the limit is only a setting; no US listing seen; 2.7 kg |
| [Tycon TP-BC48-120](https://www.tyconsystems.com/products/tp-bc48-120/6026428000003329577) | about 2.5 A | -30 to 55 °C | $45 | slow: about 40 hours for a string |

**No charger read has 5 A held by its size, a listing and a correction for cold together.** These limit only the hookup.** The solar controllers and the truck's charger found for this house give more than 5 A a string; the inverters charge too. Either their charging is locked out for good, or each needs its own limit. Not solved here.

## Second cut-off and sensors

| For | Product | What was read | Price | Doubt |
| --- | --- | --- | --- | --- |
| Voltage too high or low | [Macromatic VWE048D](https://macromatic.com/product/vwe048d/), nearest, **does not fit yet** | upper limit 36 to 60 V by the [maker's sheet](https://macromatic.com/wp-content/uploads/901-0000-367.pdf) (its product page says plus or minus 50% of 48), lower limit 75 to 95% of the upper; -28 to 65 °C, UL mark | $83, in stock | 60 V may trip in normal charging in frost. **Resets by itself:** needs a latch reset by hand. Its lower limit must not keep a flat battery from being charged. Contacts 8 A at 30 V DC. No second relay of another make found |
| Too much current in a string | [Carlo Gavazzi DIB01CD485A](https://ie.farnell.com/carlo-gavazzi/dib01cd485a/current-monitoring-relay-spdt/dp/4300428) | 0.1 to 5 A direct, 10 with its shunt; delay 0.1 to 30 s; UL | €221, 7 in stock | supply at most 48 V, so feed it from 24 V; only to -20 °C. Discharge current passes too: whether it stands that is open |
| Contacts that open | Gigavac GV200QA-1, already in the project | 48 V coil, UL; 16 weeks | $196 each; two in series for each source and each string, so twelve | the relays above may switch only up to 30 V DC: a 24 V relay between, which can stick too, or the version with a 24 V coil |
| Burnable gas, two steps | [**Macurco HD-6**](https://usa.alphacontrols.com/products/hd-6-hydrogen-detector) | hydrogen, two levels that can be set, UL 2075, 12 to 32 V DC, -30 to 70 °C, sensor 10 years | [$664, in stock](https://www.surveillance-video.com/security-hd-6.html) | **whether it goes down to 0.4% (a tenth of the burning limit) was not found.** For room air, not for a box with acid |
| Current and middle voltage | Victron BMV-712, one for each string | 6.5 to 70 V, -40 to 50 °C | not read | middle voltage *or* temperature, not both: a separate heat sensor |
| Heat in the box | Sensata Klixon M2, already in the project (E-17) | opens at 40 °C | in the list | rating for direct current as there |
| Warmers | [Zerostart blankets](https://phillipsandtemro.com/wp-content/uploads/2025/06/PTI_LIT0043P_Battery-Heaters_0525.pdf), 50 to 160 W | **120 V only;** own switch on at 16 °C, off at 27 | not read | too warm a switch: a frost stat in front |

Ruled out: Eagle Eye HGD-2000 and HGD-5000 (steps fixed at 1 and 2%, only -10 to 40 °C); Phoenix EMD-SL-V-UV-300 and Gavazzi DUA52C748 (made for voltage that is too low).

## Money, eight batteries

| | |
| --- | --- |
| Eight Power-Sonic at $252 | $2,019 |
| Two Mean Well | $359 |
| Two voltage relays | $165 |
| Two current relays, €441 | about $500 (ASSUMED rate) |
| Twelve Gigavac: two in series, for hookup, sun and truck, for two strings | $2,354 |
| Gas sensor | $664 |
| **Together** | **about $6,100** |

With CSB instead, batteries alone are about $5,100 if its price is in dollars. Not in it: vented box with ducts and foam that does not burn (no ready one was read; sheet metal work), meters, warmers, fuses, cables, crash straps, limits for sun and truck.

## Checked

A separate reviewer read the main pages again: 10 findings on this page, the page of parts at risk and the pump, all worked in, not reviewed again. The worst here: a voltage relay that ends too low, four contactors where twelve are needed, and trust in -40 °C for a battery that freezes when half full.

## Not found or not read

A ready-made box; a direct-current warmer; the lowest step of the gas sensor; a second make of voltage relay; the Discover battery's price; any word on shaking on the road.
