# Which lamps for the garden shelves

2026-12-25. Paper comparison from published pages, nothing bought or measured. `python garden/lamps.py` gives the numbers.

**Result: a coated LED strip of 480 mm on an open rail, fed from the 48 V battery through its own small driver, gives about 2.95 µmol of light per joule from the battery (2.75 to 3.1). The food plan counts on 3.2, so it should count about 8% less. The strip in the rack so far, under a cover, gives 2.4.** No ready 120 V bar found is better: behind the inverter those with a published figure reach 2.05 to 2.2 if they fit a shelf, and 2.6 to 2.7 if they do not.

**The strip has no wet-place rating. It must pass a splash and damp test before anyone relies on it.**

## One high shelf, 1.0 m long

It needs about 141 µmol/s of lamp light: 110 to 130 at the leaves (0.45 m², 14 to 17 mol/m² a day in 16 hours), 85% of the light landing there (ASSUMED). Free length between the posts is 950 mm. "Watts" is for exactly that light, taken from the battery.

| Lamp | Light per joule, maker | From the battery | Watts a shelf | For a shelf: weight, price | Wet place |
| --- | --- | --- | --- | --- | --- |
| **[Crescience FLUXstrip cSpec Enhanced](https://cre.science/en/product-2/fluxstrip-enhanced-2/)**, 480 mm, 23 W, 48 V side | 3.35 at 1.0 A; its table says 3.1 | **2.86 to 3.09** | **48** | two: 0.7 kg with rail, about $95 | "protective coating against moisture", **no rating** |
| [Crescience FLUXstrip](https://cre.science/en/product/fluxstrip/), white, 12.6 W | 3.13 at 0.65 A | 2.88 | 49 | four: 1.2 kg, about $160 | none stated |
| Bridgelux strip under a cover, as drawn before | about 2.8 bare (our estimate) | 2.4 | 58 | two: 0.9 kg, about $60 | our own sealing, not tested |
| [Fluence RAY 22](https://fluence-led.com/wp-content/uploads/2024/08/FLU-SpecSheet_RAY_062024-D.pdf), 559 mm, 40 W, 120 V | 2.33 | 2.17 | 65 | two: 1.2 kg and power supplies of up to 1 kg each; price not found | damp, not wet |
| [Spider Farmer 2 ft](https://www.spider-farmer.com/collections/led-grow-light/veg-light/glowbar-light/), 585 mm, 20 W, 120 V | at least 2.2 | 2.05 | 69 | set of four $54 to 62; weight not published | IP65 |
| [AC Infinity S16](https://acinfinity.com/hydroponics-growers/ionbeam-s16-full-spectrum-led-grow-light-bars-samsung-lm301h-evo-16-inch/), four bars of 406 mm, 42 W, 120 V | 3.14 is the LED alone; **none for the lamp** | not known | not known | 1.6 kg, $90 | IP65 |

Too long for a shelf, possible only over the root trays: [Photontek 100 W](https://trimleaf.com/products/photontek-100w-full-spectrum-supplemental-led-light-bar) (1,148 mm, 2.9, IP65, 1.1 kg, $205): 2.70 from the battery. [TotalGrow Mezzo](https://trimleaf.com/products/totalgrow-mezzo-100w-44-led-grow-light-bar) (1,118 mm, 2.8, IP66, 1.8 kg, $195) and [Thrive Infinity XE](https://cdn.shopify.com/s/files/1/0504/4713/files/Infinity_XE_Datasheet.pdf) (1,140 mm, 2.8, IP66, 1.7 kg): 2.60. **They take 9 to 13% more power than the strip, but are finished lamps with a water rating: the fallback if the strip fails its damp test.**

Also looked at: [Samsung's 561 mm module](https://www1.futurelightingsolutions.com/FutureLightingFiles/Datasheets/LEDDatasheets/Data_Sheet_Horticulture_Module_Rev.1.0.pdf), 2.74 bare and [no longer made](https://www.digikey.com/en/products/detail/samsung-semiconductor-inc/SL-B8R5C9H2AWW/9952090). Philips' long production modules reach about 3.5, but no sheet with one under 1 m could be opened. That is the one search worth repeating.

## Heat

All power a lamp takes becomes heat in the garden, the light too once leaves absorb it. For the same light the strip brings 48 W a shelf, the old one 58, short 120 V bars 65 to 69. Of these about 5 W stay at the inverter with 120 V bars, and about 3 W in the driver box with the strip.

## How the battery figure is made

| Step | Factor | Source |
| --- | --- | --- |
| Inverter, for 120 V lamps | 0.93 | ASSUMED in `electronics/power/system.yaml` on the electrical branch |
| Driver, 51 V in, 23 V out | 0.94 | CALCULATED: [RECOM RCDE-48-1.05](https://www.farnell.com/datasheets/2883722.pdf) has 97% at 45 V out, and about the same 1.5 W is lost at 23 V |
| Cable, 1 A, 4 m, 1.5 mm² | 0.995 | CALCULATED |
| Strip warmer than on the maker's bench | 0.985 | ASSUMED |

The middle of 2.86 and 3.09 is 2.97; use **2.95**. The range is widened to 2.75 because the maker gives two figures. LEDs also fade: plan the harvest with new lamps and expect up to a tenth less light near the end of their life (ASSUMED).

## For the electrical design

- **One driver for each strip, so the wire in the garden carries 23 V.** For wet places [30 V of steady direct current](https://iaeimagazine.org/2004/november2004/low-voltage-lighting-systems-operating-at-30-volts-or-less/) is the limit named in the US electrical code's low-voltage rules (as explained in 2004; the present text was not read). Two strips in a row on one driver would gain about 3% but put 46 V there.
- **That driver does not separate its output from the battery.** If it fails short, the strip gets up to 56.8 V, in a wet room. Not solved: a cut-off above 30 V or separated drivers is for the electrical thread.
- The driver takes 6 to 60 V, so 56.8 V fits, with little room for spikes. It has no water rating and belongs in a dry box. Price AUD 14.24 each for ten; 56 in stock at the [dealer](https://www.digikey.com.au/en/products/detail/recom-power/RCDE-48-1-05/11307073).
- Thirty strips take about 740 W, within the plan's 760.

## Not shown

The strip's figure in a second lab; its coating under splashes of plant food; its open plug terminals in damp air; food plants under this light; the spread of light from two strips of 480 mm over 1.0 m (set them staggered, one toward each end). Prices are in euro with tax, turned into dollars at 1.17 (ASSUMED), without freight or duty. The strip has one maker, in Germany.

**Cheapest next step:** two strips, one driver, a watt meter and a borrowed light meter, two weeks above a wet tray: about $120. It needs Kurt's yes and is not asked now.
