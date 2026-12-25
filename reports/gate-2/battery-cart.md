# The battery cart, on paper

> **Closed by the owner on 2026-12-25:** lithium in wall units, always on board. Kept as a record; see [batteries on board](battery-on-board-units.md).

2026-12-25. **DRAFT for a decision, not a design to build from. Hand sums; no drawing, no prototype, no fire test.** Why carts at all: [four ways on one page](battery-choice.md).

## The weakest point

**It protects people only if somebody rolls both units out at every stop, every time, tired, in rain and in the dark.** While a unit is under the floor, nothing protects those above it. A warning can remind; it cannot stop a fire.

**And no distance is shown to be enough.** 5 m is the least we plan with. By the fire thread's rough sums gas falls to a quarter of its burning limit at about 5.8 m in light wind and about 16 m on a calm night. **Poison reaches further:** carbon monoxide about 1,000 ppm at 4 m and still 170 at 10 m; hydrogen fluoride may be worse and is still unknown. **So 10 m where there is room, and the longer cable as the normal one.**

**Shock: only with a new earthing design.** Electrical's first judgement (still to be calculated, review still due) is **no** to a cart on a plain cable from the house, see "Shock" below.

**The next weakest:** the carts clash with the diesel heater in layout's newest plan, do not yet fit well under the frame, and they put 23.6% on the hitch against 21% allowed.

**Two of our own demands pull against each other.** For shock, electrical would rather have the batteries on the trailer's own frame. For fire, no place on the house studied so far lets everybody out. No design we have meets both.

## The cart in short

Two carts, one for each half of the battery. The unit **lies on its back all the time,** as the maker recommends, so nobody has to tip 136 kg upright. That is **not** the position of the fire test (upright on a wall), and we do not know on which side the gas leaves.

| | | |
| --- | --- | --- |
| Size with the unit | 1,150 x 500 x 387 mm, wheels at the two ends | ASSUMED |
| Weight, one cart ready to roll | about 160 kg | ASSUMED |
| **Everything together** | **410 kg,** 48 more than today's lists | ASSUMED, part by part in `cart.py` |
| House | about 5,506 kg, 164 under the limit | CALCULATED |
| Money | two units and two gateways about $9,250; the rest perhaps $2,500 to 4,000, so about $11,700 to 13,200 | first SOURCED, rest a guess |

The earlier pages say 370 kg "or more". This is the more: drive wheels, plugs in boxes, contactors, alarm battery, thicker cable.

## 1. Where they ride

**Both ahead of the wheels, across the middle line, at about x 1,110 to 1,610 and 1,620 to 2,120.** The plan is free there once the old battery box is gone; cross-members are still to be checked. **But climate reports that the diesel heater now stands there:** x 1,950 to 2,600 in layout's newest plan, exhaust to the sun side at x 2,100. The second cart as drawn hits it.

**The heater has no place beside the carts.** The fire thread wants it back behind the wheels (ICD-12 section 7, branch `gate3/battery-carts`). Layout finds that it hits the grey water tank there and that its exhaust would end near the rear glass door (`gate2/interior-short`, af72790). Beside the carts with 0.17 m is **refused.** The strip outside the rail is the carts' way out.

**So the carts keep these places only if the house has no diesel heater.** On the plan both then fit, and the low power box can stay (it ends at x 1,100, the first cart begins at 1,110). It saves about 26 kg. Nobody may sleep while it runs or on battery heat in frost anyway. **But then nothing heats when both heat pumps fail or it is too cold for them,** DEC-017 and SAF-22 ask for the heater, and SYS-006 for heat for 24 hours. Climate must judge. If the heater must stay, **the carts have no place.**

**Older proposal:** both carts move forward to about x 760 to 1,260 and 1,280 to 1,780. That leaves only about 0.17 m to the heater instead of the 1.0 m climate asks (ASSUMED value). So instead of distance:

- **A hard-wired lock:** the heater cannot run while a cart is in its bay, and never while driving.
- **Before a cart comes in,** the heater has been off for a set time, and its case and exhaust are measured cold enough. Values open.
- **A shield** of steel and mineral wool between them, open to the ground so it holds no gas. Fuel tank and line stay out of the carts' bay.
- **Price:** the low power box (x 100 to 1,100) blocks the first cart's way out and must move or shrink; about 0.3 m further forward adds roughly 0.4 points on the hitch. And with a cart stuck in its bay in frost there is no heater, so nobody stays, which is the rule anyway.

If the heater finds no room behind the wheels, carts and heater do not fit together.

| Place | Room | Sideways | Hitch | |
| --- | --- | --- | --- | --- |
| **Both ahead, middle line** | Free in the plan between waste tank and axle | 0 | **23.6%** | **best on paper** |
| One ahead, one behind | Heater and fuel must move, no place found | 0 | about 22% | second |
| At the sides, outside the rails | Low power box, steps and chemical box in the way; on edge only | up to 74 mm to the sun side | up to 24.3% | no |
| In the truck | About 380 kg of payload left, plus the hitch load that already uses it | none | less | no: too heavy, and the truck cannot leave alone |

- **Getting out:** a lift lowers the cart, then it rolls out sideways to the sun side under the frame rail. **Only 59 mm are left there on flat ground, 14 with a 45 mm jacket on, none where the ground bends by 1 in 20.** Sheet and jacket come off first. A rut, a soft tire or a house not standing level can jam it or crush a hand. **In the bay itself only 5 to 10 mm are left over the cart, unless its wheels hang below 300 mm above the road.** So the cart must get flatter or the frame higher. The rail's height comes from an older frame file.
- **Hitch:** 23.6% with the axles 5.67 m behind the pin, about 22.0% at the 5.55 m of the interior plan. For 21% they go to about 5.48 m. **That falls short when belongings lie at the front wall.** The sway thread ran 361 kg at 5.48 m: 1,115 kg on the hitch, but 1,251 to 1,289 with belongings in front, limit 1,250 (SIMULATED, review still due). With our 410 kg, hand sums on its figures: 1,264 to 1,302 at 5.48 m, 1,225 to 1,263 at 5.43, **1,185 to 1,224 at 5.38.** New hitch rule (provisional): at most 1,225 kg on the scale and at least 18.8%, no longer 21%. **The sway thread now finds 5.44 m** (5.41 to 5.47 allowed) for 410 kg at x 1,615, with a packing rule: at most half the belongings at the front wall and at most half at the rear wall. (CALCULATED from the parts list, review still due; the earthing parts are not in it.) This replaces our sums above. There the wheel cover then takes some of the second cart's way out. Moved forward as in the older proposal it needs 5.38 m with nothing to spare. What this does to driving and tipping is being run again. The trailer thread plans plates for 5.3 to 5.7 m, but has not run the frame's strength for that. At 5.48 m the wheel cover begins only about 20 mm behind the second cart's way out; at 5.38 it reaches about 80 mm into it. (The 22.0% on the earlier page was for one cart behind the wheels and 370 kg.)
- **Two locks for each cart on the road.** If the lift let go, 160 kg would fall into traffic.
- **Guard:** stones, spray and salt from the truck's wheels hit this place. A plate ahead of it must not close the bay, or gas collects.

## 2. Two heavy carts or more small ones?

A common British guide for one person: about 200 N (men) or 150 N (women) to start a load, 100 and 70 N to keep it moving ([HSE](https://hse.gov.uk/MSd/pushpull/assessment.htm)). It is not a safe limit.

| Push needed, N (CALCULATED, rolling resistance ASSUMED) | Hard ground | Short grass | Grass, 1 in 20 up | Soft lawn | Soft lawn, 1 in 20 up |
| --- | --- | --- | --- | --- | --- |
| **Two carts of 160 kg** | 31 | **157** | **235** | **314** | **392** |
| Three or four of 80 to 110 kg | 16 to 22 | 78 to 108 | 118 to 162 | 157 to 216 | 196 to 270 |
| Six of 60 kg | 12 | 59 | 88 | 118 | 147 |

- **Smaller is much easier, but we have no battery for it.** Discover's unit is one piece of 136 kg. Packs of about 45 kg exist: today's EG4 is not for outdoors, Epoch's outdoor pack has no published fire test, and others lost all cells.
- Six carts also mean six trips, twelve plugs, six covers, and room for six with 2 m between them.
- **So: two carts, each with a small electric drive** and a brake that holds when let go. **Whether it grips is still to be shown:** on wet grass one driven wheel pulls perhaps 235 to 314 N (ASSUMED grip), and grass uphill already needs 235. Both ends may need driving, or boards to roll on. Going downhill, nobody stands below the cart. If it sticks or fails, one person must not push it on grass or uphill: two people, or a winch, which is neither designed nor weighed.
- **Should an outdoor pack of 5 kWh with a good fire test appear, change to it.**

## 3. Living with it

**Arriving, one person, about 12 to 15 minutes (ASSUMED, still to be tried). Everybody stays out of the house until both units stand outside.** Choose the spot, park level, chock the house. Then for each cart:

1. Switch off that half: solar, hookup and truck charging, inverter. Unplug.
2. Open both road locks. Lower the cart, nobody under or below it.
3. Roll it out. Brake, chocks, anchor.
4. Plug in, switch on, put on shade or jacket.

**Leaving is the same backward, and nobody is in the house once the first cart is back under it.** On the road cart B stays on a short fixed socket in its bay for garden pumps, refrigerator and controls; cart A is off; no charging and no inverter.

**Must be built in, not only written down, and is still to be designed:** the pilot contacts stop every charger and the inverter of that half, not only the switch on the cart, so the house side of the plug is dead too; a soft start when plugging in; an alarm in the cab if a lock is open, a cart is missing or a cable is still plugged in.

**The two halves run apart, so while one cart moves the other still feeds its half:**

| Off for about 6 minutes | Without | What still runs |
| --- | --- | --- |
| Half A | One fan, server, room climate unit, water heater, room sockets; **the water valve shuts, so no water** | Garden pumps, refrigerator, other fan |
| Half B | **Garden and water pumps,** refrigerator, hob, kitchen sockets, dosing machine, dehumidifier, garden climate unit | The other fan; water until the pressure tank is empty |

- **Garden:** an hour without pumps harms nothing on a wet mat, says the garden thread (ASSUMED there).
- **Alarms have their own battery** of about 20 Ah at 12 V in the control design. **Escape lights do not yet:** in the load list they hang on the two halves. They need their own, and the size must be worked out again.

| Subject | Choice on paper | Open |
| --- | --- | --- |
| **Distance** | 10 m where there is room, at the least 5, from every door, window and air inlet; 2 m between carts; no trees, tents, dry grass, truck or fuel near | No distance proven |
| **Cable** | 13 m for 10 m distance, two wires of 35 mm² (about AWG 2). At 80 A it loses 2.1%, at 125 A 3.3%. 8 m for the least distance: 1.3 and 2.0%. The weight counts 8 m; 13 m add about 4 kg a cart | Loss of an average day is far smaller |
| **Plug** | Two small pilot contacts break first and open the switch on the cart, then the main pins part without current. Such plugs [exist](https://www.mouser.com/datasheet/2/22/ds_sbs-1668190.pdf) for 110 A at most; it is not rain-proof, so it sits in a box | A larger one for 125 A; electrical chooses |
| **Short circuit** | Fuse on the cart before the cable; one unit gives up to 7.2 kA | Fuse to be chosen |
| **Shock** | Under 60 V between the wires. **But the house frame may stand at up to 122 V with one earth fault (HZ-59).** The maker asks to tie the unit's case to earth, so the case on the lawn could carry it | **A plain cable is refused; see below** |
| **Tripping** | Bright rubber cover where people walk; lay it away from both doors and all ways out | Handbook |
| **Sun** | A white sheet 150 mm above the unit, sloping, open on all four sides | Phoenix: cells 46 to 53 °C in shade, stops at 55 |
| **Frost** | Jacket of 45 mm mineral wool from the first cold nights in October to the end of May in the north; see below | Gas side unknown; jacket not in any test |
| **Theft** | Chain to a ground anchor; the pilot contact doubles as alarm when the cable is pulled | Slows a thief, does not stop one |
| **Ground** | Slope at most 1 in 20, chocks both ways, four feet; never in a hollow, where water and gas stay | Soft ground |
| **Wind** | The bare cart does not tip in a 45 m/s gust, but it slides: 718 N against about 630 N of friction. **With the sun sheet on it can lift, slide and nearly tip.** So: anchor always, one that also holds against lifting, and the sheet off before a storm | CALCULATED, not reviewed by the wind thread |
| **Rain** | Case is IP65. Bottom at least 80 mm above ground; not in standing water | Flood: leave, do not wade to the carts |

### Shock

With the unit's case tied to the house frame, the cart on the lawn stands at the frame's voltage while a person stands on wet grass. A ground rod does not cure it and no fuse trips. **Electrical could accept a cart only with all of this** (first judgement, not calculated or reviewed):

- The case tied to its own cart frame and rod, never to the house. **Whether the maker accepts that is unknown.**
- Battery minus no longer tied to the house frame, or an isolating converter between cart and house.
- A closed, insulating cover; plugs that cannot be touched or pulled under load; a Class T fuse at the battery.
- A watch on the insulation that opens both poles at both ends.

**The one way electrical finds worth drawing:** the whole 48 V side loses its tie to the frame and is watched; the first fault opens both poles at both ends. Its parts: about 22 kg and $1,000 to 1,500 a cart without the battery (guess), so with the rest about $14,000 to 16,000 in all. Three things can end it: the maker's rule about the case, the solar controllers, US rules.

**Our sum, a guess, close to that:** cable about 13 kg a cart (electrical) instead of our 7, so 12 kg more; covers, rods and watch perhaps 5 kg. **About 427 kg in all.** With isolating converters perhaps 25 kg and $3,000 to 6,000 more, and a few percent of all energy. None of it is in the 410 kg, the money or the hitch above.

### Cold

One unit takes no charge while its cells are below 4 °C, not even in full sun. It still gives power down to -25 °C. SIMULATED with three years of weather, in shade, own heat 7 W, foam-like jacket with one long side only a loose cloth for the gas (`cart.py --winter`); still to be reviewed, still to be measured:

| | Bare: days a year with cells under 4 °C | Last such day in spring | Warmer, kWh a year for one unit, bare / in jacket | Jacket, worst 72 hours |
| --- | --- | --- | --- | --- |
| Minneapolis | 169 | 30 April to 18 May | 425 / 49 | 3.6 kWh |
| Denver | 174 | 29 April to 24 May | 278 / 23 | 2.5 |
| Seattle | 72 | 13 to 20 April | 64 / 2 | 1.5 |
| Atlanta | 59 | 21 March to 9 April | 60 / 3 | 1.0 |
| Phoenix | 12 | 30 January to 3 March | 5 / 0 | 0 |

- **Jacket and the unit's own 250 W warmer together, neither alone.** In the jacket one unit needs about 55 W on average at -20 °C; bare it would need 420, more than the warmer has.
- **It must not hold gas:** mineral wool, which does not burn; one side only a loose cloth that lifts easily; open to the ground. That side must be the one where the gas comes out, **and we do not know which it is.**
- **Who and when:** the person who rolls the carts out, as the last step. On when the night forecast is below 5 °C, off when nights stay above 10. In Minneapolis and Denver that means October to the end of May. Left on, it brings the cells above 42 °C in Phoenix from July. So the house should say "jacket on" and "jacket off" from the cells' temperature.
- **The trap: the warmer runs from the unit only while it is at least half full.** Below that it waits for a charger. So in frost the house keeps both units above half: it drops garden lamps and hob first.
- **Too cold to charge:** the house runs on what is stored; the charger feeds the warmer first. In the jacket that takes about 75 minutes from 0 °C and 3 hours from -10, so a short winter day loses much of its sun. Half empty, cold and no sun: hookup, or leave. Below -20 °C forecast nobody sleeps there anyway.

### Fire or gas at a cart

Windows shut, fans off, out by the door away from the carts, crosswise to the wind, far away. **Nobody goes to the cart.** Storm or flood: people first, the carts stay behind.

## 4. Forgotten, or no place to roll out

**One rule: a unit under the house means nobody in the house.** Not for a night, not for a nap at a rest stop.

| Case | What the house does | What people do |
| --- | --- | --- |
| **Forgotten, no alarm** | A switch in each bay feels the unit. House parked: loud signal, red lamp at the door and at the bed, message to the phone. Only lights, alarms, fans on low, frost heaters and garden pumps run; climate units, hob and charging stay off. **It never locks a door** | Everybody out first. One person rolls it out |
| **Gas, smoke or heat alarm, hissing, smell, a hot or swollen unit** | **Fans stop at once,** loud signal | **Do not touch, lower, unplug or roll the unit. Do not go under the house.** Out by the way farthest from the units: the rear way out or a bed window, because **the front door is right above the first cart.** Shut windows only if it costs no time. Far away, crosswise to the wind; call the fire service |
| **Too windy, too steep, mud, no 5 m free** | As forgotten | Do not sleep there. Drive on or sleep elsewhere |
| **Drive or lift broken** | As forgotten | Do not sleep there |
| **"Just hookup tonight"** | No way round it: an unplugged battery under the floor can still burn | Do not sleep there |

**Switching the battery off is not enough.** A cell damaged on the road can fail hours later with everything off. **On the road** nobody is in the house, and an alarm in the cab says stop and get away.

If the bay switch itself fails, the signal must come on, not stay silent. That needs its own test.

## 5. What a real test must show

Cheap things first; they can end the idea before money goes into a fire test.

| Step | Must show | Rough price |
| --- | --- | --- |
| **1. Ask the maker** | Towing allowed; vehicle version the same inside; where gas leaves, how fast, how much hydrogen fluoride | Free. Needs Kurt's yes |
| **2. Dummy cart** with 136 kg of sand | One person, wet grass, 1 in 20, dark, ten times out and back in 15 minutes each; passes under the rail | $500 to 1,500 |
| **3. Forgetting test** | The signal comes in every one of 30 tries, also with a broken wire | little |
| **4. Smoke trial** | Harmless smoke let out at the cart in light wind and calm; what reaches doors and inlets. Shows paths, not poison | $200 to 1,000 |
| **5. Shake and salt** | Two units after road shaking and salt still tight and sound | $10,000 to 30,000 |
| **6. Fire test outdoors,** at a laboratory | A full unit on its cart, on its back, with shade, and once with jacket; one cell driven to fail; gas lit and not lit. No flying parts; the second cart 2 m away does not catch; gas, carbon monoxide and hydrogen fluoride measured at 5 and 10 m | $40,000 to 100,000 or more |
| **7. Forgotten under the floor** | How long people have to get out | as much again |

Prices for 1 to 5 are guesses. For 6 one [trade page](https://sunlithenergy.com/ul-9540a-test-method-battery-energy-storage/) gives $25,000 to 60,000 for a test of whole units and $40,000 to 100,000 or more for an installation. **Steps 5 to 7 together may cost $90,000 to 230,000, about a fifth to a half of the $430,000 to 440,000 now estimated for the whole house.** An own fire test is therefore unlikely; the realistic way is a maker's test that covers this use, read by a fire engineer.

## What Kurt would be saying yes to

- Two loads of 160 kg out and in at every stop, 12 to 15 minutes each way, with a motor.
- No sleeping where they cannot stand 5 m away. That rules out many small campsites and any night at a rest stop.
- A distance that is reasoned, still to be proven.
- A new earthing design still to be drawn.
- A jacket on both from October to May in the north.

If the answer is no: [battery-if-no-carts.md](battery-if-no-carts.md).

## Checks

`python sim/battery-box/cart.py`; `tests/test_battery_neck.py`. One separate review by a Claude helper, eight findings, worked in: a person was sent to a unit without asking whether it burns, unplugging was missing, the sun sheet in wind, the space under the frame, poison left out. **The corrections and the whole part on cold still need a second review.** The shock part, the new hitch figures and the heater part came later and still need a review. Questions to climate (pipes), trailer (rail, frame) and layout (space, way out) are open.
