# Which lamps for the garden shelves

2026-12-25. Paper comparison from published pages, nothing bought or measured. `python garden/lamps.py` gives the numbers. Reviewed separately once; its corrections are in.

**Result: plan with about 2.7 µmol of light per joule from the battery (2.5 to 2.9). The food plan counts on 3.2, which is about 19% too much.** The strip in the rack so far, under a cover, gives 2.4. Two lamps reach 2.7:

- **On the shelves:** a coated LED strip of 480 mm on an open rail, from the 48 V side. It is the only one found that fits.
- **Over the root trays:** a finished 120 V bar of 1.15 m with IP65 gives the same for the same power. **Take that one there,** because it is a finished lamp with a water rating.

**The strip must not go into the wet garden before two things are done:** it needs separated drivers with less than 30 V, and it has to pass a splash and damp test. It has no wet-place rating.

## One high shelf, 1.0 m long

It needs about 141 µmol/s of lamp light: 110 to 130 at the leaves (0.45 m², 14 to 17 mol/m² a day in 16 hours), 85% of the light landing there (ASSUMED). Free length between the posts is 950 mm. "Watts" is for exactly that light, taken from the battery.

| Lamp | Light per joule, maker | From the battery | Watts a shelf | For a shelf: weight, price | Wet place |
| --- | --- | --- | --- | --- | --- |
| **[Crescience FLUXstrip cSpec Enhanced](https://cre.science/en/product-2/fluxstrip-enhanced-2/)**, 480 mm, 23 W | 3.35 at 1.0 A; its table says 3.1 | **2.7 to 2.9** | **52 W** | two: 0.7 kg with rail, about $95 with driver (ASSUMED) | "protective coating against moisture", **no rating** |
| [Crescience FLUXstrip](https://cre.science/en/product/fluxstrip/), white, 12.6 W | 3.13 at 0.65 A | 2.7 | 52 W | four: 1.2 kg, about $160 | none stated |
| Bridgelux strip under a cover, as drawn before | about 2.8 bare (our estimate) | 2.4 | 58 W | two: 0.9 kg, about $60 | our own sealing, not tested |
| [Fluence RAY 22](https://fluence-led.com/wp-content/uploads/2024/08/FLU-SpecSheet_RAY_062024-D.pdf), 559 mm, 40 W, 120 V | 2.33 (measured at 277 V) | 2.2 | 65 W | two: 1.2 kg and power supplies of up to 1 kg each; price not found | damp, not wet |
| [Spider Farmer 2 ft](https://www.spider-farmer.com/collections/led-grow-light/veg-light/glowbar-light/), 585 mm, 20 W, 120 V | at least 2.2 | 2.05 | 69 W | set of four $54 to 62; weight not published | IP65 |
| [AC Infinity S16](https://acinfinity.com/hydroponics-growers/ionbeam-s16-full-spectrum-led-grow-light-bars-samsung-lm301h-evo-16-inch/), four bars of 406 mm, 42 W, 120 V | 3.14 is the LED alone; **none for the lamp** | not known | not known | [1.6 kg](https://hydrobuilder.com/products/ac-infinity-ionbeam-s16-full-spectrum-led-grow-light-bars-4-bar-kit-16-inch), $90 | IP65 |

Too long for a shelf, for the root trays: [Photontek 100 W](https://trimleaf.com/products/photontek-100w-full-spectrum-supplemental-led-light-bar) (1,148 mm, "up to" 2.9, IP65, 1.1 kg, $205): **2.70 from the battery.** [TotalGrow Mezzo](https://trimleaf.com/products/totalgrow-mezzo-100w-44-led-grow-light-bar) (1,118 mm, 2.8, IP66, 1.8 kg, $195) and [Thrive Infinity XE](https://cdn.shopify.com/s/files/1/0504/4713/files/Infinity_XE_Datasheet.pdf) (1,140 mm, 2.8, IP66, 1.7 kg): 2.60.

Also looked at: [Samsung's 561 mm module](https://www1.futurelightingsolutions.com/FutureLightingFiles/Datasheets/LEDDatasheets/Data_Sheet_Horticulture_Module_Rev.1.0.pdf), 2.74 bare and [no longer made](https://www.digikey.com/en/products/detail/samsung-semiconductor-inc/SL-B8R5C9H2AWW/9952090).

**Found but not opened, so "nothing better fits" is not proven:** the sheets of the [Philips production module 3.1](https://www.assets.signify.com/is/content/Signify/Assets/philips-lighting/global/20241004-2240153-signify-production-module-3-1-en-442294409497-eu-v10.pdf), [Arize Life2](https://cdn.currentlighting.com/site/specsheet/HORT144-Arize-Life2-Spec-Sheet.pdf) and [CoolGrow Linear](https://www.horti-growlight.com/en/coolgrow-linear-led-grow-light-bar), and [Crescience's own data sheet](https://resources.cre.science/Datasheets/fluxstrip_enhanced_mk2-en.pdf), which may settle 3.1 against 3.35.

## How the battery figure is made

| Step | Factor | Source |
| --- | --- | --- |
| Inverter, for 120 V lamps | 0.93 | ASSUMED in `electronics/power/system.yaml` on the electrical branch |
| Separated driver, 48 V side in, under 30 V out | 0.90 | ASSUMED, none chosen |
| Cable, 1 A, 4 m, 1.5 mm² | 0.995 | CALCULATED |
| Strip at about 50 °C on its rail, not 25 °C on a bench | 0.97 | CALCULATED |

For planning, the lower of the maker's two figures counts: 3.10 x 0.90 x 0.995 x 0.97 = 2.69. The best case, 3.35, gives 2.91. The 120 V lamps get only the inverter's step, because their figures are for the whole lamp.

**No spare light:** two strips at full current give just the 141 needed. LEDs fade by about a tenth over their life (ASSUMED); then light them longer or add a strip. Thirty strips take about 775 W from the battery at full current, a little over the plan's 760, so they run 2% dimmed.

## Heat

- **In the garden:** all power a lamp takes ends there as heat. For the same light 52 W a shelf now, 58 with the old strip, 65 to 69 with short 120 V bars. The part lost in driver (5 W) or inverter (5 W) stays outside if they stand outside.
- **On the strip:** 8 to 9 of its 23 W become heat at once. A rail of 20 x 20 mm reaches about 45 to 48 °C in air of 28 °C if anodised, 51 to 54 °C if bare; the board a few degrees more (CALCULATED by the reviewer). **So the rail is anodised.** Hot to hold, no burn from a short touch. Good for the LEDs; damp and plant food are the greater danger to them.
- **On the leaves:** light burns them before heat does. 100 mm below one strip there are about 800 µmol/m²/s, against 250 to 290 on average. **Keep leaves 150 mm away** (provisional).

## Voltage: why a separated driver

A plain small driver such as the [RECOM RCDE-48](https://www.farnell.com/datasheets/2883722.pdf) loses less (97% at 45 V out), but it is out:

- **A loose plug or broken strip is enough** to lift its output to the battery's voltage, up to 56.8 V. So is a failed driver.
- It says nothing about the voltage between the lamp's wires and earth, which may be near 50 V in normal running.
- It ends at 60 V, only 3 V above the charging voltage. A spike could take out many at once.

For wet places [30 V of steady direct current](https://iaeimagazine.org/2004/november2004/low-voltage-lighting-systems-operating-at-30-volts-or-less/) is the limit named in the US electrical code's low-voltage rules (as explained in 2004; the present text was not read). **Two ways, for the electrical thread to choose:**

1. **A separated driver:** at least 75 V in, never above 30 V out even with nothing connected.
2. **A plain driver with a cut-off at 28 V,** without software, reset by hand (electrical's proposal). It catches a loose plug if it senses each driver's output on the driver's side of the plug. **It works only with a driver whose lamp minus is the battery minus;** with others a wire can stand 50 V above the frame while the cut-off reads 23 V. It can fail unseen, so it belongs on the monthly test list. The figure would then be about 2.8.

Both need a fuse before each driver and a dry box.

## Not shown

The strip's figure in a second lab; its coating under splashes of plant food; its open plug terminals in damp air; a driver that fits; food plants under this light; how evenly two strips of 480 mm light 1.0 m (set them staggered, one toward each end). Prices are in euro with tax, turned into dollars at 1.17 (ASSUMED), without freight or duty. The strip has one maker, in Germany.

**Cheapest next step:** two strips, one driver, a watt meter and a borrowed light meter, two weeks above a wet tray: about $150. It needs Kurt's yes and is not asked now.
