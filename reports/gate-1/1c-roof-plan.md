# Roof plan

**Question (gaps C-02, C-16):** how do panels, skylight, Starlink and vents share the roof, and can the house reach 7 kW?
**Answer:** six light panels laid across the roof give 2.58 kW and still leave a 1.4 m² strip of skylight. With eight loose ground panels the total is 6.0 kW at 214 kg. The brief's 7 kW needs eleven ground panels and 263 kg, over the 240 kg solar budget. CALCULATED.

![The layouts, seen from above](../../sim/roof/roof_layouts.svg)

| Layout | Roof kW | With 8 ground panels, kW | Solar mass, kg | Roof power less crop lamps and skylight heat, kWh/day, year / winter |
| --- | --- | --- | --- | --- |
| R1 light panels, 2 m² skylight | 2.15 | 5.59 | 200 | -2.2 / -4.6 |
| R2 glass panels, 2 m² skylight | 2.64 | 6.08 | 287 | -0.4 / -3.6 |
| R5 light panels, no skylight | 2.58 | 6.02 | 214 | -0.9 / -3.8 |
| R4 glass panels, no skylight | 3.08 | 6.52 | 313 | 0.9 / -2.8 |
| **R6 light panels crosswise, strip skylight** | 2.58 | 6.02 | 214 | -0.8 / -4.0 |

R3, an earlier strip layout, was dropped because R6 does the same job better. The mass column leaves out the skylight itself.

**A skylight is a poor way to feed plants.** Per square meter of roof, the extra light it lands on the trays is 1.3 mol/day with shades in use. A light panel driving lamps lands 5.6. Its worth is the sky view and the feel of the room.

## Ground panels and other fold-outs

| Option | kW | Mass, kg | Setup, minutes (ASSUMED) | Wind |
| --- | --- | --- | --- | --- |
| F1 eight loose panels on ground frames | 3.44 | 130 | 20 | Needs ground anchors. Weights alone would take more than 1,200 kg at 20 m/s, before any safety factor |
| F2 wing at the far roof edge, tilted to the sun | 2.58 | 98 | 5 | Empty house could tip near 21 m/s with it open |
| F3 flat awning over the sun-side glass | 1.29 | 49 | 3 | Could tip near 25 m/s. Shades 8 to 33% of the glass at noon on 21 December, which the brief forbids |

F1 is recommended, with ground anchors and a rule to pack it away before strong wind. The 6.0 kW exists only while all eight panels are set out; packed away, the roof alone gives 2.58 kW. The anchors' mass is not yet in the 214 kg.

**Safety finding:** by simple hand sum the parked house alone could tip in a side wind gust of about 30 m/s when empty, 33 m/s when full, or 36 m/s when full and with no uplift on the roof. No safety factor is included. The brief's wind for parked panels is 45 m/s. The house needs tie-downs to the ground, designed by a structural engineer.

## Inputs

Datasheets opened: Sunman SMF430F, 2,054 x 1,093 mm, 7.3 kg, 430 W, 2,400 Pa. Trina NEG9R.28, 1,762 x 1,134 mm, 21.1 kg, 440 W, 4,000 Pa of uplift. Starlink V5, 384 x 306 mm. ASSUMED: backing and hinges 4 kg/m², panel mounts 2.5 to 3 kg/m², wind force factors 1.3 for the house, 1.4 for panels and 0.7 for roof uplift, 3,660 kg empty and 4,400 kg full, jacks 2.4 m apart, friction 0.5 under the ground frames.

## Checks

The script refuses panels that overlap or leave the roof. Hand sum for R6: 6 x 1,093 + 5 x 10 = 6,608 mm in 6,640 mm, and 6 x 430 W = 2.58 kW. The reviewer found this layout and rebuilt the tipping sums. **At a body width of 2,420 mm** solar power does not change, the strip shrinks to 0.7 m², and the fan and dish no longer fit beside it.

## What this does not cover

Strength of a roof with a 5 m slot in it, walls thicker than 100 mm, which narrow the strip, heat loss of panels glued to a roof, dirt, snow, shade, uplift on each fixing (VT-07), wiring.

**Next:** structures engineer checks the slot. Electrical engineer looks for modules that fit better.
