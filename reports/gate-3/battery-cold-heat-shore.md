# The battery too cold, too hot, and shore power in a fire

2026-12-25, electrical. For two MG RS230, one a half, in an open frame under the floor (DEC-055). Simulated or counted by hand; nothing built or measured. Where the makers say nothing the careful answer is taken and marked ASSUMED.

**In short**
1. **Cold costs little if a warmer lifts each battery to 3 °C before the sun comes.** No water loop needed for charging.
2. **Heat: the sun may go on carrying the house while the hottest cell is between 40 and 45 °C; above that every charger is cut** and the house lives on what is stored.
3. **Shore power counts as lost when the battery is off.** So one climate unit and one fan get a direct way round the inverters.
4. **Yes, a smoke alarm should cut shore power, in the inlet box outside.** That cures a live frame from a broken site earth, **not from a site earth that is itself live.** No check at the site proves that one away, so **no bed window counts as a way out without insulated ladder and caps.**

## 1. Cold

Data sheet: charging 0 to 55 °C, discharging -20 to 55. No lower current near 0 °C is given. SIMULATED, three years, off-grid mode, no garden, kWh a year missing (`electronics/power/frost_charge.py`):

| City | No cold limit | No warmer | Warmed to 3 °C when the sun comes | Held at 3 °C day and night | Held at 10 °C |
| --- | --- | --- | --- | --- | --- |
| Denver | 700 | 961 | 755 | 819 | 1,047 |
| Minneapolis | 1,620 | 2,017 | 1,751 | 1,870 | 2,148 |
| Seattle | 1,105 | 1,117 | 1,110 | 1,116 | 1,286 |
| Phoenix | 464 | 464 | 464 | 464 | 478 |
| Atlanta | 744 | 791 | 753 | 762 | 848 |

- **Chosen: warm to 3 °C, ready at sunrise, not all night.** The warmer starts about 3 hours before sunrise so that the cells follow the case (time ASSUMED). The true cost lies between the third and fourth column.
- **Warmer: 500 W a battery, from the battery itself** (it may give power down to -20 °C). 95 kg take about 26 Wh a degree; the case loses about 5.5 W a degree in wind (both ASSUMED). From -20 °C: about 0.7 kWh. Pads: 1 kg a battery is about 0.33 m² at 3 kg/m² (ASSUMED), so 0.15 W per cm²; the bottom has 0.25 m², so they go up one side too. **A loose pad can pass 100 °C: each has its own heat cut-out.**
- **Charging opens only when the coldest cell, read by the maker's box, is above 1 °C, and our own switch on the case is above 3 °C.** Two different things that must both agree.
- With the frame shielded from wind the cost is about halved. It must not be closed: gas has to get out.
- Careful side: the house model's own frost heating already holds an older, warmer battery box; that is not taken out, so part of the heat is counted twice.

## 2. Heat

| Hottest cell | What happens |
| --- | --- |
| up to 40 °C | Normal |
| 40 to 45 °C | **Soft limit:** the solar controllers are held so that the battery takes nearly nothing; they carry the running loads. Alarm lamp at 42 °C |
| 45 °C at the cell, by the maker's own contact, **or 42 °C at our switch on the case** | **Hard stop of all chargers** by wire, free again at 43 or 38. 45 and 43 are the default limits in MG's manual; the setting "Performance" stays off. Garden, hot water and hob off. "Leave today" (cooling study) |
| 53 °C | Everybody out (cooling study) |
| 55 °C | The battery stops giving power |

**Our case switch stays at 42 °C.** It was set 45 less 2 for the warmer core and 1 for its own error, so at 45 it would allow cells of about 48. It may move up only when the difference between case and cells has been measured. In the cooling study's hard case it stops charging in Atlanta on up to 55 days a year.

**Does the soft limit work? ASSUMED yes, still to be proven.** Victron's staff write that the limit makes room for what the inverter draws, but only roughly and slowly; its manual does not say it for a limit of zero. A small error does no harm here: up to 45 °C the cells may still be charged. **If it fails, the hard stop acts and the house lives on what is stored.**

**How long is that?** At the 15 A that half A draws in Atlanta's worst 3 hours, about 4.5 hours from half full to 20% (CALCULATED).

SIMULATED, stop at 42 °C, air under the house 8 °C above the weather by day, kWh missing a year: Phoenix 1,334 with all chargers cut, **743 with the sun still carrying the loads;** Atlanta 789 and 760; the other three cities 1 to 4 apart. With a stop at 45 °C instead: Phoenix 973 and 609, Atlanta 751 and 750. This model runs cooler than the cooling study's, so its days are fewer; the cooling study's days count.

**Lasting current:** 100 A is the size of wires and fuses, not a lasting load. The house's worst 3 hours draw 32 A on half A (Minneapolis, heating) and 15 A in the hot cities (SIMULATED, hourly means, no garden). **For heat take 54 A for one hour, then 35 A.**

## 3. Shore power with the battery switched off

**Count on no.** Victron's manual says the inverter stops at a discharge limit of zero when it runs alone, and is silent about shore power. Users report losses. **And our own hard stop opens the shore contactors of both inverters, so the answer is no by our own wiring.**

**Cure: the direct shore panel, ahead of the inverters, gets one 15 A circuit for the rooms' climate unit** through its locked changeover, **and a small 24 V supply for the fresh-air fan and controls.** It works with both batteries off. Off the grid there is no such way: then people leave.

Alarms and exit lights keep batteries of their own: both halves can stop on the same afternoon.

## 4. When fire can make the frame live

The ladder study's reading is right, with additions.

| State | Frame against the soil | Faults needed |
| --- | --- | --- |
| Shore, site earth good, fire burns live onto the frame | Low, **but a charred, weak fault may never trip the breaker** | does not stay long only with an earth-fault switch at the inlet, **now a must** |
| **Shore, site earth broken,** the same | **up to 120 V, no breaker trips** | broken earth and the fire |
| **Shore, site earth itself live** (wrongly wired post, broken neutral) | **up to 120 V, also without a fire** | one, at the site |
| Generator or truck outlet | as shore, if that source touches the soil. One without a bond between neutral and earth trips nothing at the first fault | |
| Battery only | No way back through the soil, **if the inverter joins neutral and earth by itself after the cut: test it** | a second fault |
| Solar by day | Depends on the solar fault guard | not at night |

A broken earth without a fire can also give a tingle, from filters in the machines.

## 5. May a smoke alarm cut shore power? Yes

- **With charged batteries nothing people need goes dark:** the house goes over to them. **With both batteries off or empty the cut stops the climate unit, the fan and the lights on the direct panel.** In smoke that is accepted: everybody is leaving. **So sirens and exit lights, those at the bed too, need cells of their own.** The bed door shuts without power (DEC-056); the bed fan stops anyway.
- **Both poles, live and neutral, by two contactors in a row, held closed by current.** One welded contactor does not matter, **if it is found: each reports by its own contact whether it opened,** in the evening test and at every cut. The wire of the smoke contact is watched for breaks and shorts. Broken wire or lost supply: shore is cut, and the "shore power gone" alarm calls.
- **It also cuts the direct shore panel.** It comes back only by hand, by a person awake, after the alarm is clear.
- **Where: in the inlet box outside, before any wire enters the house.** The cable from the post to the inlet stays live. So: inlet box of plastic, away from both doors, the bed windows and the ladders (as far as the plan allows, not placed yet), cable led away from the house.
- **After the cut a wire that burns onto the frame belongs to our own inverters, and they have no way back through the soil.**
- **What it does not cure: a live site earth.** The earth wire is not switched, as usual. Therefore:
  1. **The guard at the inlet checks the post before it closes and all the time after,** and an earth-fault switch sits beside it.
  2. **New: the alarm board watches the frame's voltage against a small rod in the soil.** Limits as in [night-and-touch](night-and-touch.md): **5 V alternating or 12 V direct.** The rod stands at least 2 m from anchors, legs and the post's own rod; its wire is tested by the board itself.
  3. **At the alarm the board opens shore by itself and goes on measuring. If it still says "frame live": stay inside, touch nothing outside, call the operator of the site. Residents do not pull the plug.** With fire or gas at the same time: out, over the insulated steps.
  4. **A low reading means "no alarm", never "safe".** It reads near zero with a broken earth and no fault yet, with a rod too near the anchors, and it changes with the neighbours' load. So the earth is also tested by itself at every arrival.
- **For the ladder study: no bed window counts as a way out against a live frame without insulated ladder and caps over the wall metal, whatever the post.** A post can turn live after its check, a smoke alarm can be dead, a contactor welded, and the cut leaves a live earth connected. The cut and the watch make it rarer; they do not replace the caps. In a fire people use the window anyway.
- **Leaving a house with a live frame.** People stay inside, except in fire or gas: then out at once by the nearest way without smoke, whatever the meter says. **Never touch bare metal of the house and the ground at the same time. Down the insulated steps, hand on the insulated rail, onto the ground, then let go and don't reach back. Then short steps for the first 3 m, and touch no strap, chain or leg. Only if the steps are missing: let go of everything and jump, feet together.** At the wind alarm also out by the insulated steps. That steps and rail insulate when wet is still to be tested.
- Larger remedy, not taken: an isolating transformer in the inlet, as on boats, ends both cases. Rough weight 25 to 35 kg (ASSUMED); the house has hardly any weight left.

**Open:** guard and contactors by name; what the electrical code for trailers says about each point.

Reviewed by a separate reader (Claude): 7 findings, all worked in. The worst: the first version sent people out to a live post, and counted the bed windows. The corrections still need a second reading.

## 6. Economy setting of the inverters

Agreed with one condition: **off whenever somebody sleeps on battery,** and only after a test with climate units, exchanger and every contactor coil on 120 V. A coil that drops out in the pauses could open the night lock or a changeover.

## 7. The battery's fuse, its leads and its gas

- **Fuse: a Class T of 125 or 150 A at 125 V DC in a holder with ignition protection** (SAE J1171 and ISO 8846 by a [dealer's page](https://www.delcity.net/store/fuses-fuse-accessories/holders-circuit-taps/class-t-ignition-protected/), cover fastened; maker's sheet still to be read). Such a fuse is closed and filled with sand and breaks 20 kA by the maker's page for the 225 A size; ours can give 6.6.
- **That proof is for petrol vapour.** Battery gas is mostly hydrogen and lights more easily. So it falls short alone: **the holder sits in a small case of its own, IP67, filled round the holder with sealing compound but for the cover, at the front end, 0.65 m from the gas outlets and lower than the fire floor.** **OPEN, a question for the fire engineer, beside the ban on sleeping over this battery: may this fuse open in battery gas?** Not solved here.
- **It cannot sit where no gas comes:** the first 180 mm of lead would then become metres without a fuse. That is the worse danger.
- **Plugs, service plug and clamp:** never opened under load; the service plug only with the red switch off.
- **Holes for the leads: place a) of ICD-14,** under the power bay, ahead of the frame's cross-member. **None goes through the fire floor,** which begins at x 2,584. y 1,690, between the rails' webs; half A x 2,270 and 2,335, half B x 2,405 and 2,470; signals y 1,755, x 2,300 and 2,437. Each in a steel sleeve with a gas-tight fire seal, half A and half B in separate pipes. It lies inside the 0.6 m round the pack where no hole was wanted; accepted because the other place doubles the length of lead that is always live.

## 8. The smoke door's magnet (DEC-056) and the wheel fire siren

- **Its battery:** 24 V, 340 Wh (7 days at 2 W), charged from the house's 24 V by a small isolated charger; own fuse 2 A at the battery. No other load on it.
- **Bed fan:** a relay on the same line; its contact, held in, carries the fan's supply. Line open: fan off.
- **Wheel fire siren: not a bare contact on a long wire,** since a wire melted together would look healthy. **The siren itself sends 12 V along its own pair, in a pipe of its own away from the battery's leads, to a relay beside the door.** The relay's contact stands in the magnet's line. Wire broken, wire shorted, siren dead or sounding: the relay falls and the door shuts. The siren keeps the 12 V off until somebody resets it by hand.
- The smoke alarms' contacts stand in the line the same way, each over a relay beside the door.
