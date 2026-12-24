# Roof plan

**Question (gaps C-02, C-16):** how do panels, skylight, Starlink and vents share the roof, and can the house reach 7 kW?
**Answer:** on the 2,420 mm wide body, five light panels give 2.15 kW beside the brief's 2 m² skylight, the fan and Starlink. With eight loose ground panels the total is 5.6 kW at 200 kg. The brief's 7 kW needs twelve ground panels and about 265 kg, over the 240 kg solar budget. CALCULATED.

![The layouts, seen from above](../../sim/roof/roof_layouts.svg)

| Layout | Roof kW | With 8 ground panels, kW | Solar mass, kg | Roof power less crop lamps and skylight heat, kWh/day, year / winter |
| --- | --- | --- | --- | --- |
| **R1 light panels, 2 m² skylight** | 2.15 | 5.59 | 200 | -2.2 / -4.6 |
| R2 glass panels, 1.8 m² skylight | 2.64 | 6.08 | 287 | -0.4 / -3.6 |
| R5 light panels, no skylight | 2.58 | 6.02 | 214 | -0.9 / -3.7 |
| R4 glass panels, no skylight | 3.08 | 6.52 | 313 | 0.9 / -2.7 |
| R6 light panels crosswise, 0.7 m² strip skylight | 2.58 | 6.02 | 214 | -0.8 / -3.9 |

**Why the choice changed:** on a 2,550 mm body R6 kept a 1.4 m² strip and won. At 2,420 mm its strip is only about 145 mm wide, less with the thicker walls now proposed, and the fan and dish no longer fit.

**What the skylight costs:** one panel, 0.43 kW, or 3 to 74 g/day of harvest as a season average, depending on city. That is by comparison with crops run on the R6 roof. Atlanta in July can no longer carry 15 crops. The heat and water study, still preliminary, finds about 1.5 kWh/day less solar power and more hot hours in Phoenix.

R3, an earlier strip layout, was dropped because R6 did the same job better. The mass column leaves out the skylight itself.

**A skylight is a poor way to feed plants.** Per square meter of roof, the extra light it lands on the trays is 1.2 mol/day with shades in use. A light panel driving lamps lands 5.6. Its worth is the sky view and the feel of the room.

## Ground panels and other fold-outs

| Option | kW | Mass, kg | Setup, minutes (ASSUMED) | Wind |
| --- | --- | --- | --- | --- |
| F1 eight loose panels on ground frames | 3.44 | 130 | 20 | Needs ground anchors. Weights alone would take more than 1,200 kg at 20 m/s, before any safety factor |
| F2 wing at the far roof edge, tilted to the sun | 2.58 | 98 | 5 | Empty house could tip near 21 m/s with it open |
| F3 flat awning over the sun-side glass | 1.29 | 49 | 3 | Could tip near 25 m/s. Shades 8 to 33% of the glass at noon on 21 December, which the brief forbids |

F1 is recommended, with ground anchors and a rule to pack it away before strong wind. The 5.6 kW exists only while all eight panels are set out; packed away, the roof alone gives 2.15 kW. The anchors' mass is not yet in the 200 kg.

**Safety finding:** by simple hand sum the parked house alone could tip in a side wind gust of about 30 m/s when empty, 33 m/s when full, or 36 m/s when full and with no uplift on the roof. No safety factor is included. The brief's wind for parked panels is 45 m/s. The house needs tie-downs to the ground, designed by a structural engineer.

## Inputs

Datasheets opened: Sunman SMF430F, 2,054 x 1,093 mm, 7.3 kg, 430 W, 2,400 Pa. Trina NEG9R.28, 1,762 x 1,134 mm, 21.1 kg, 440 W, 4,000 Pa of uplift. Starlink V5, 384 x 306 mm. ASSUMED: backing and hinges 4 kg/m², panel mounts 2.5 to 3 kg/m², wind force factors 1.3 for the house, 1.4 for panels and 0.7 for roof uplift, 3,660 kg empty and 4,400 kg full, jacks 2.4 m apart, friction 0.5 under the ground frames.

## Checks

The script refuses panels that overlap or leave the roof. Hand sum for R1: three panels lengthwise take 3 x 2,054 + 2 x 10 = 6,182 mm of 6,640, two rows take 2 x 1,093 + 10 = 2,196 mm of the 2,420 mm width, and 5 x 430 W = 2.15 kW. The reviewer rebuilt the tipping sums. Files ending in `_2550` hold the earlier body width.

## What this does not cover

Walls thicker than 100 mm, heat loss of panels glued to a roof, dirt, snow, shade, uplift on each fixing (VT-07), wiring.

**Next:** structures engineer checks the skylight opening. The side awning and roof wing must fold inside the 2,438 mm limit that DEC-004 sets, fenders and lamps included. Electrical engineer looks for modules that fit better.
