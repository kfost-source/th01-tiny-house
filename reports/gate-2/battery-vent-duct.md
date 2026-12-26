# A vent duct for the lead battery, up the rear wall

> **Closed by the owner on 2026-12-25:** lithium in wall units, always on board. Kept as a record; see [batteries on board](battery-on-board-units.md).

2026-12-25. **DRAFT, hand sums: `sim/battery-box/vent_duct.py`. Still to be drawn, tested or shown to be safe; the fire thread still has to judge it.** For the [lead battery box](battery-hookup-box.md) of the hookup version. Places from layout's plan af72790, kitchen window counted as fixed.

**Answer: still to be finished. A duct of 100 mm can carry the gas away, but only with a watched fan. When the duct is blocked or the fan stops, charging must stop. The second way out for the gas and the smoke of a fire are still to be solved.** Hydrogen is so little lighter than air at these amounts that the weather decides which way the air goes.

## Why not without a fan

| 100 mm, still air | Hydrogen in the box |
| --- | --- |
| Normal charging | 0.4% |
| Both strings stuck at 5 A | **1.1%** (0.6% with 150 mm) |
| Both stuck at 20 A | 2.8% |

That holds only if the box is as warm as the air outside. **If the box is a few degrees colder, as on a warm afternoon after a cool night, the draught fails:** the air nearly stands still or creeps backward, and hydrogen builds up. Our simple sum can't say how much, because it gives the whole duct the temperature of the box. In frost the opposite happens: a warm box draws up to about 28 m³ an hour and loses up to 250 W, far more than the warmers can give.

## The design to draw

- **Place: outside on the rear wall, at the sun side corner.** At the sides only 18 mm are left to the legal width. From the high end of the box it rises all the way under the floor to the rear wall, then straight up; about 4 m in all. Whether frame and rear guard leave room is still to be checked. **The rear door opens outward beside it:** its hinge side and full swing must be checked, the duct may not stop it from opening.
- **Size:** 100 mm inside, steel, smooth, tight joints, sealed off from the wall. No flexible hose, no low spot but one.
- **Fan: yes, but not in the gas.** It sits at the low inlet and blows clean outdoor air into the box, about 20 m³ an hour; 2 Pa for the duct alone in still air, much more for wind and inlets. That keeps both strings stuck at 5 A at 0.5%. Inlets on both sides feed the one fan, so one snow bank does not shut it. The price of blowing: every gap in the floor above leaks upward, so that floor must be gas-tight.
- **When it runs:** only while current really flows into a string, and an hour after. Otherwise a narrow opening keeps the natural draught small. In frost the air takes about 180 W at -20 °C **on top of** the 85 W of warmers. Short charging is no way out: at 5 A a refill takes 16 to 24 hours. **So the flow is held at 20 m³ an hour, and the warmers are sized for about 270 W, or there is no charging in frost.** Still to be settled.
- **Rain and snow:** a cap that overhangs, with 10 mm mesh against insects and birds, mouth 0.3 m above the panels.
- **Water in the duct:** moist air drips inside in cold. A tee at the foot of the wall catches it in a closed leg below the run, with a drain. **If the drain freezes and the leg fills, water runs back down into the box.** So the leg must hold a winter day's water, an overflow must open outdoors below the box's own opening, and somebody looks after frost. Ice can also shut the mesh.

## Distances of the mouth

| To | Distance | |
| --- | --- | --- |
| Rear glass door, top corner | about 1.15 m | **Hardly farther than before (1.1 m),** but above the door instead of level with it. Good for hydrogen, which rises; **still to be shown for smoke from burning cases** |
| Rear roof panel | 0.3 m | **Its plugs are nearer than the 1.5 m asked for sparks.** They must move, or the mouth goes higher and folds for the road |
| Skylight (does not open) | about 1.3 m | |
| Kitchen hood outlet | about 2 m | It has a flap; the hood stops at the gas alarm |
| Fresh-air inlet at the bed | over 4 m | Meets the 3 m |
| Height above the road | about 3.77 m, 3.9 with the cap | Under the usual 4.11 m (13 ft 6 in) |

## If it blocks

**Yes, charging must stop, by wire and without the home server.** With everything shut, normal charging could reach a burnable mix in about a quarter of an hour, both strings stuck at 5 A in about 2.4 minutes.

- **A sensor in the duct measures the flow and its direction, not whether the fan turns.** Under 15 m³ an hour for ten seconds, backward flow, or a broken wire: both strings' sources open, loud message.
- **House fans** stay on if only the flow is lost and the hydrogen sensors in the box and indoors work and read low. If the flow **and** a hydrogen sensor are lost, it counts as gas: fans off, everybody out. The fire thread must confirm; its rule was made for a box that vents by itself.
- **Batteries go on gassing for a while after that.** So it needs a second way out when the flow is lost, such as a flap held shut by power. **Its place is still to be solved.** At the door side edge it would end about 1.9 m from the front door, and in a fire smoke could stand at both ways out.
- **Fire is the opposite case: the fan must stop.** Heat or smoke in the box stops fan and charging, without the home server. Whether the flap is then open or shut is for the fire engineer. The duct gets hot if the cases burn: a gap to the wall and nothing behind it that burns, still to be worked out.
- **Ordinary wind can push harder than such a fan:** up to 16 Pa at 5 m/s, 63 at 10. So the fan needs perhaps 50 to 100 Pa, with its flow held at the set value, and a cap tested in wind. A light flap behind it shuts against backward flow, and the fan is still a kind that makes no sparks. After a loss of flow charging waits ten minutes.
- Before charging again: flow back, hydrogen low, and after ice or snow somebody has looked at both ends.
- Once a month the flow alarm is tried by covering the mouth.

## Weight and price

Duct 6 kg, brackets and cap 1.5, fan and sensor 1.5, flap 1: **about 10 kg,** of which 5 are already in the 310 kg. So about **315 kg in all. $300 to 600,** a guess; nothing looked up.

**What it buys:** a known way out for the gas in still air and with snow on one side. **What it does not:** proof for smoke near the rear door. If the fire engineer refuses that, the mouth must go to the front half of the roof edge or the rear door must stop counting as a way out.

**Checks:** one separate review, six findings, worked in: fan and flap make a fire worse, wind beats a small fan, the alarm was too slow, frost costs more heat. The corrections still need a second review.
