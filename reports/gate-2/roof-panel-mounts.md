# What holds the six roof panels

**Question (SAF-08, VT-07, list point N-12):** do the roof panels stay on at 55 mph, in our wind rule and in a parked storm, and which fixing does it for no extra weight?

**Answer:** fixed as the maker asks, no: about **0.95 against the 2.0 we ask.** The weak part is the thin panel between its supports, not the glue or the roof. **The proposal is three times as many supports, much lighter ones, and a net of thin steel wires over the panel:**

- 15 glass-fibre strips across each panel, made as part of the roof, so **no bolt and no hole in the roof**;
- the panel glued to them with the maker's kind of silicone;
- thin stainless wires over the panel, tied down beside it, meant to keep it aboard if the glue lets go. **This second hold is an idea so far, still to be shown.**

**Count with 2.05 at the measured wind factor and 1.39 at the upper one** (corrected 2026-12-25). They take off the 1.5 that a sister model's manual names between test and design load. The table's 3.1 and 2.1 hold only if the maker's 2,400 Pa is a design load, which still has to be confirmed. **With one inner glue line open the counting figures are 1.03 and 0.70: in the upper wind the panel would then let go,** and only the wires would be left. All six weigh about **85 kg with their mounts, 1 kg over the 84 in the budget,** before the wire fittings are chosen. It is a hand estimate that stretches one maker's test, **not a pass.** Real panels must be pulled until they fail before any goes on the roof.

Files: `sim/roof-mounts/mounts.py`, `results.csv`, DEC-044. CALCULATED unless marked. Everything is still to be built and measured. Web documents were read through a text service, not page by page.

## 1. The wind: 1.4 was too low

Pull on a panel lying parallel to a flat roof, as a share of the gust's pressure:

| Source | Value | How far it fits |
| --- | --- | --- |
| Our roof plan | 1.4 | ASSUMED, no source |
| [James Cook University, TS821](https://www.jcu.edu.au/cyclone-testing-station/documents/Final_CTS_Report_TS821_-20111222.pdf), wind tunnel | **1.7** at worst, first panel at the gable end; 1.2 in the middle | SOURCED, net of the pressure below. House 10 x 21 m, pitch up to 10°, gap 100 to 200 mm; ours is about 30 |
| US code ASCE 7-16, section 29.4.4 | About 1.4 at an edge, 1.7 to 1.8 in a corner; **times 1.5 where a panel's end is exposed: 2.1 to 2.7** | Method and limits [SOURCED](https://shop.iccsafe.org/media/wysiwyg/material/9002S161-Sample.pdf); the roof values **from memory, UNREAD** |
| Roof of a real [mobile home, NBS 1977](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir77-1289.pdf) | No number could be read | Warns that a narrow strip along the front edge gets by far the strongest pull |

**1.7 is the working value, 2.5 the upper one.** For driving no measurement on a trailer like this was found, so the building's value stands in (ASSUMED). The nose stands high above the cab with a sharp front edge.

| Gust on the panel | Pull at 1.7 | At 2.5 |
| --- | --- | --- |
| **SAF-08: 105 km/h and 20 m/s head wind** | **2.52 kPa, 5.7 kN a panel** | 3.70 kPa, 8.3 kN |
| 55 mph (our limit) and 20 m/s | 2.07 kPa | 3.05 kPa |
| Parked, 45 m/s | 2.11 kPa | 3.10 kPa |

**Not all six panels are alike.** The code calls an end exposed when it is far from the roof's edge and more than 1.22 m from the next panel. "Sun 2" has 2.2 m of skylight behind it, so it is. The two front panels lie at the sharp edge, the crosswise one at the rear edge. The two in the middle of the far row are better off, but get the same 15 strips: with 12 they reach only 1.6 at the upper wind, and one open line would then let go (0.79).

**Distance to the edge:** the code wants about 70 mm (twice the height). As drawn the front and rear panels have about 10 mm, the sides 27. Free moves: front panels back by 60 mm, rear one forward by about 35, sun-side row in by 45, far row in by 20. The far side (47 mm) and the rear (45 mm) still miss it.

## 2. The panel: 2,400 Pa may be a test load

- The [2024 manual](https://energus.com.au/wp-content/uploads/2025/03/SMF-Installation-Manual-2024B-AU.pdf) gives -2,400 Pa for this model with at least five supports, so 493 mm apart. It does not say whether that is a test or a design load.
- The [newest manual](https://sunmanafrica.co.za/wp-content/uploads/2026/11/SMF-Installation-Manual-EN-2026A_1.pdf), for a sister model, says "Test Load = Design Load x 1.5". If that holds here too (ASSUMED), the design load is 1,600 Pa and every factor below shrinks by a third.
- **Closer lines help.** The load on each metre of glue falls with the distance, the bending of the panel with its square. Only the first is counted: 2,400 Pa x 493 / distance. It assumes that the panel's edge or skin does not tear first. **And it assumes that the maker tested the panel on lines.** If it was glued flat for the 2,400 Pa, this sum has no ground at all. The study of stronger panels (`reports/gate-2/stronger-roof-panels.md`, on its own branch until merged) found a sign of that for another maker's glass panel. Only the maker or a pull test can tell.
- The maker's [guide for vans and boats](https://master-instruments.com.au/files/battery_information/sunman_rv_marine_flexible_panel_installation_guide_2023.pdf), for three smaller models, also has a line between every row of cells and **two at each end**, over a 15 mm gap. So the idea is the maker's own; the 430 W panel is not on that guide's list.

| Under each panel | Distance | Factor at 1.7 | With 3 g on top | One inner line open | At 2.5 | Glue at 1.7 |
| --- | --- | --- | --- | --- | --- | --- |
| 5 supports, maker's way | 493 mm | **0.95** | 0.92 | 0.48 | 0.65 | 1.4 |
| 12 strips | 204 mm | 2.31 | 2.22 | 1.15 | 1.57; one open **0.79** | 3.3 |
| **15 strips, chosen** | 153 mm | **3.08** | 2.97 | 1.54 | **2.09**; one open 1.05 | 4.4 |

All for SAF-08. The chosen 15 at 55 mph: 3.74; parked in 45 m/s: 3.68. With the 1.5 of section 2 taken off, the chosen row reads 2.05 and 1.39. **The two strips 70 mm apart at each end** are there because an end that comes loose bends most: with the first line open the second still gives 2.5, or 1.7 at the upper wind.

## 3. What holds what

| Joint | If it is whole | If it is gone, over the whole panel |
| --- | --- | --- |
| **Glue, panel to strips.** [Sikasil SG-20](https://industry.sika.com/content/dam/dms/fi01/d/sikasil-sg-20.pdf), design tension 0.17 MPa for passing loads (SOURCED). The maker names "SG-20s": to be confirmed that it is the same | 4.4, or 3.0 at the upper wind | **The wires are meant to hold.** The wire alone, in a steady wind: 1.5 kN of pull, 3.5 on its [breaking load of 5.15 kN](https://www.s3i.co.uk/1x19.php) (SOURCED) and 1.7 on the half of it where such wire starts to deform; 2.7 and 1.35 at the upper wind. **The first and last wire carry 263 mm of panel instead of 153, so they are 3 mm thick:** 2.4 kN, 3.1 and 1.5; 2.4 and 1.2 at the upper wind. **Ends, flapping, sliding and air under the lifted panel are still to be shown.** It rises about 40 mm: stop at once |
| **Strips to roof.** Glass-fibre hats, 25 mm high, feet laminated to the outer skin over their whole length | About 78 on average on the foam's 1.1 MPa for [H45](https://www.boatbuildercentral.com/MSDS/Diab-Divinycell-H-June-2020-rev19-SI.pdf), at the upper wind | **Nothing else holds.** 15 separate strips; with one gone 1.5, or 1.05 at the upper wind. They count as part of the roof, like its skin |
| **Wires to roof.** 12 across, one in each wide space between two strips, so 153 mm apart (170 before 2026-12-25 would have met the strips), and 2 lengthwise that hook the ends, so that the panel cannot slide out forward. They end low down, at a flat strip laminated to the roof along each side, **not on the hat strips**: a wire on a hat's end would peel it off (about 1 to 3 instead of 78) | Still to be shown. Each end takes about 1.5 kN sideways and 0.2 kN up, the end wires 2.4 and 0.4 | The glue holds |

**Is that "two separate fixings" of SAF-08?** For the panel **not yet**: the wires must first be shown to hold it, 0.8 g forward and 0.5 g sideways included. For the strips no. The skin of the roof on its foam holds panels, strips and wires together, so its pull test and a tap test each year decide.

**The roof plate itself:** the joint study found 6.9 at 1.61 kPa of lift for a slice **without the skylight** (SIMULATED). Scaled: about 4.4 at 2.52 kPa, 3.0 at 3.70. With the skylight's opening it is still to be worked out.

## 4. Heat

Still air, 45 °C, full sun, light heat model with ASSUMED values:

| | Panel | Roof skin |
| --- | --- | --- |
| Over the gap, making power | 78 °C | 71 °C |
| **Over the gap, battery full or panel switched off** | **87 °C** | **77 °C** |
| Glued flat, switched off | 97 °C | 97 °C |

The foam's maker allows 70 °C all the time and up to 85 °C at an outside skin. **So flat is out, and the gap is over the first limit on the worst day.** The panel's own limit is 85 °C in the van guide: over by about 2. Strips run across the house, so the gap stays open at both sides; insect mesh only, no closed cover. A light roof skin helps. To be measured.

**Growing with heat:** strips and roof are the same material, so they do not fight. The panel's own growth is unknown. If it is like plain plastic, its ends move about 4 mm over 70 °C. On a 4 mm glue line that is too much: the glue may tear from heat alone. **So the lines near the ends are 6 mm thick or more,** and the maker must give the number.

## 5. The options

| Fixing | Beyond the panel, each | All six with panels | Dollars for six | Change one panel | Finding |
| --- | --- | --- | --- | --- | --- |
| Maker's way: 5 aluminium tubes, glued | 3.2 kg | 63 kg | 750 | Saw the glue, 2 h, a week of curing | 0.95. No second hold |
| 10 aluminium tubes, 8 bolts, end bars | 7.3 kg | 87 kg | 1,300 | 3 h, a week | First idea, **dropped in review:** nothing holds if the top glue goes; bars and tubes bend too far; 48 holes in the roof |
| **15 glass-fibre strips, glue and wires** | **6.9 kg** | **85 kg** | **2,400** | Undo the wires, saw the glue, 3 h, a week. Strips stay | **3.1, or 2.1 at the upper wind.** Second hold still to be shown |
| Glue straight on the roof | 0.6 kg | 47 kg | 250 | Skin may tear | Too hot, no second hold |
| Panel on a stiff tray, 8 latches | About 11 kg | 108 kg | 2,400 | **15 min** | Tray and latches still to be designed; 5.7 kN on eight latches |
| Glass panels in frames on clamps | About 17 kg | 145 kg | 1,500 | 20 min | 1.6 of 4,000 Pa. Too heavy |
| Strips of twin-wall plastic (maker's van guide) | About 3 kg, ASSUMED | 62 kg | 500 | As above | Its strength is given nowhere |

Weights CALCULATED from sizes; the chosen one counts 30 g for each wire end (ASSUMED), but no foam wedge, sleeves or spacers: **85 kg may become 90.** **Dollars and times are ASSUMED**; there is no quote.

**Changing a panel** means a week without driving while the glue cures (7 days at 20 to 45 °C, SOURCED). On a trip a bad panel is switched off and stays on. The 2024 manual says "Do not re-glue the modules": whether a **new** panel may go on cleaned strips is a question for the maker.

## 6. What to draw

1. Hat strips of glass fibre, 1.0 mm thick, 25 mm high, 20 mm flat top, 20 mm feet each side, as wide as the panel. First strips 40 and 110 mm from each end, the rest evenly between. The crosswise panel turns with its strips.
2. Glue 10 mm wide and 4 mm thick, held by spacers, on the whole length; 6 mm for the first three lines from each end. Total height about 30 mm.
3. The wires run where the cells leave gaps, not where the strips are. [The data sheet](https://www.vvsg.be/system/files/2025-02/SMF430F-12X12UW.pdf) has 144 half cells, so the rows are about 84 or 168 mm apart; the drawing is missing. A wire over cells costs power. Clear sleeves against sawing.
4. Each wire set cold to about 250 N (ASSUMED) with a screw at one end, so that a hot day does not slacken it. Check by pressing: a sag that is measured, not "looks loose". The low side strips need about 45 mm beside the panel; the far side has 47. **Beside the skylight the wires do not fit as drawn in layout 3** (found 2026-12-25): from the skylight's curb to the roof's edge there are 1,153 mm. The panel takes 1,093 and the wires' ends 45 on each side, together 1,183, so **30 mm are missing;** 50 if the 70 mm to the edge are kept too, and the interface sheet's 30 mm to the curb are then used by the wires. A skylight 30 to 50 mm narrower, 0.06 to 0.10 m² less glass, would do. Between the two rows, with 70 mm to both edges, 94 mm are left for 90. What to do there: section 7.
5. No sharp front: a sloped foam wedge on the roof ahead of the first panel, open at the sides. Not counted in the numbers.
6. A coloured mark on each end line, seen from the ladder. A wire past its sag limit or a mark that moved: do not drive.
7. Lightning and earth: the wires are metal and need electrical's answer.

## 7. Beside the skylight: 35 mm narrower, no hooks

**Decided 2026-12-25 (coordinator, provisional): the skylight becomes 35 mm narrower, about 0.07 m² less glass.** The wires then end low on the roof as on the other side, with 47 mm for the 45 they need. No hooks, no extra weight. The leads go through openings in the strips' webs. What follows on hooks is the record of the way not taken.

Only the panel "far 3" lies beside it. In the CAD 12 mm are free between panel and curb; a wire's end needs 45. The wiring study proposed a flat steel hook round the panel's edge, its foot laminated to the roof under the panel (`reports/gate-3/wiring-plans.md`, branch `gate3/wiring-plans`). It would have needed four changes:

| | Proposed | Here |
| --- | --- | --- |
| Foot, along the wire | 120 mm | **160 mm,** with holes for the resin. Pull on the foam falls by almost half |
| How it is laid | On the roof's skin, glass fibre over it | **Before the hat strips' feet, one lay-up,** the glass fibre reaching at least 20 mm past the foot on both sides. The foot alone leaves only 6 mm a side between the strips' feet |
| Plate | 5 mm | 5 mm for the ten inner wires, **6 mm for the first and last,** which carry 1.7 times as much panel |
| Wires | every 170 mm | **follow the strips, every 153 mm.** Agreed |

**12 hooks, all on this one panel, about 9 kg with their glass fibre** (8.6 of steel, CALCULATED). The six panels would have come to about 94 kg, 99 with all fittings, against 84.

| SAF-08, the panel's glue gone | Wire pulls | Plate | Foam under the heel, 1.1 N/mm² at least |
| --- | --- | --- | --- |
| Inner hook, wind 1.7 / upper 2.5 | 1.5 / 1.9 kN | 2.7 / 2.1 times to yield | 0.18 / 0.24 N/mm² |
| End hook | 2.4 / 3.1 kN | 2.4 / 1.8 | 0.30 / 0.39 |

- **The weak place is the heel.** There the foot pulls hardest, and there no glass fibre can lie over it, because the plate stands up. The even wedge in the sum hides that; peeling may be several times worse. **Only a pull test can tell.**
- **Room:** 7 to 8 mm of 12 at the inner hooks, 9 at the end ones. So 3 to 5 mm are left for a crooked panel, its growth and dirt. Tight. Ice between hook and curb is still to be looked at.
- Still unknown: shade of the 20 mm lip on cells, and how steel hooks and wires are earthed (electrical).
- **The two lengthwise wires do not fit either:** between two panels in a row the layout leaves 10 mm. One pair over the whole row, tied down at its front and rear, would do; then nothing but the cross wires stops one loose panel from sliding against the next. Still to be shown.

**The leads' lane, also asked by wiring** (a 40 mm gap in every strip of the far row): **not as drawn.** It takes 4% of the glue, so 2.05 becomes 1.98 and, with one inner line open, 1.03 becomes **0.99, less than the wind.** It also makes 30 new strip ends a panel, where peeling starts. Rather leave the strip's top and its glue whole and cut an opening of about 40 x 18 mm through its two webs, with a rubber sleeve; the leads are threaded in before the panel is glued. To be drawn and tried with the pull test.

## Still to be shown

- **The test that decides:** panel on its strips on real roof, air bag from below, pulled **until it fails**. Aim 7.4 kPa (twice the upper wind), at least 5.1. At least three samples, one of them aged by heat and shaking. Then the same with the glue cut, on wires alone, pushed forward and sideways too.
- **One strip with the leads' openings** (40 x 18 mm through both webs) in the same pull test, the first inner strip, where the load is highest. Look at the glue and the webs beside the opening: neither is calculated.
- **The wires' low end:** the flat strip along the roof's edge, one end wire pulled across until it fails. Aim 6.2 kN, twice an end wire in the upper wind.
- The real pull at this nose on the road and at the skylight's end: a flow simulation, then 1.7 to 2.5 can shrink to one number.
- 80,000 km of flutter, water standing at the strips, the wires' humming and wear, hail with a wire on the panel.
- The insurer's lab [FM](https://www.fm.com/-/media/project/publicwebsites/fmglobal/documentum-new/data-sheet-individual/01-construction/fmds0115.pdf) has approved no glued flexible panel yet.
- The maker's yes for glass fibre under its glue, for this panel on a vehicle, and for wires: its van guide says "Do not place anything on the modules, even for a moment". Nobody has been asked. **If it says no to wires, the second hold is open again.**
- Ground panels, screens, skylight and dish, which VT-07 covers too.

**Review:** a separate reviewer found 12 faults in the first design (aluminium tubes and bolts). The worst: its bolts held the tubes, not the panel. The design was changed for that. A second look at the new design found 8 more: wires on the strips' ends would have peeled them off, the panel could have slid out forward, 12 strips were too few. All were worked in; this last version still needs a second review. The corrections of 2026-12-25 came out of the study of stronger panels and a second look at the fit; they still need a review separately, and neither was section 7.
