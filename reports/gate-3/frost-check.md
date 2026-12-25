# Can one fault still charge a frozen cell? Check of the new electrical arrangement

**DRAFT, 2026-12-25. Safety side's check of electrical's `gate1/solar-safety` at 3fabbbd (`electrical-safety.md`, sections 1 and 8, and `guard-supply.md`), an unmerged draft. Logic and hand sums; everything is still to be built and tested. An electrician must judge.**

**Result**

1. **Can any single fault still charge a frozen cell? Through the main chargers no, on paper. Through side ways yes.** One shorted diode in the gas detector's feed lets one half charge the other past every lock. One shared timer or one shared cable would undo both loops. All can be closed on paper.
2. **Is there one part whose failure takes heat and charging away together? Yes, two:** a false gas alarm, whose fan blows the warm box cold while charging is stopped, and, away from shore, the box warmer if there is only one.

SAF-02 stays **unmet** until these are closed and the three bench tests electrical names are done.

## What holds

- **Two stops per charger, two frost switches of two kinds, two loops.** Our own [fault study](charge-faults.md) tried the same arrangement as design P: 90 single faults, none charges a cell below 3 °C, nor with the tie closed. That run is our design, not electrical's text; the differences are below.
- **Not trusting the inverter's stop input** is right. Two contactors in its shore feed replace it.
- **The hand-reset cut-out at 40 °C** closes the stuck warmer.
- **Heat ahead of the locks on shore** is right: a false frost alarm costs charging, not heat.

## Single faults that come back

| Where | What goes wrong | Fix |
| --- | --- | --- |
| **Gas detector's feed** | It comes from both halves ahead of the contactors, one small fuse and one diode each. If one diode shorts, the fuller half charges the other, up to the fuse, past loops, key and red switch. Nobody sees it | Two diodes in line per feed with a yearly test, or two isolated converters |
| **The four-hour wait** | The table says the other loop still waits; the parts list counts **one timer** per half. If it serves both loops and sticks, both let a pack charge that is warm outside and colder inside. With the switches at 6 °C the core is frozen only if it lags by more than 6 K | Two timers, one per loop. Electrical must say what feeds them |
| **Wiring of the loops** | Still to be drawn. If both run in one cable, one chafe that joins both to plus keeps every stop from acting | Two cables by two ways, no shared plug, terminal or relay base |
| **Own/other switch** | Electrical says it breaks before it makes. **If** a pole can still stick and join both outputs, one inverter can charge the other's packs from the 120 V side, where no frost stop sits | Name the switch; its sheet must rule that out |
| **Key switch, tie closed** | Two contacts on one shaft: a broken cam can leave both closed on the half that is locked off | Linked contacts, and a test each time the tie is used |
| **T2 on one pack only** | If T1 sticks, a colder pack elsewhere is not seen | Cold-chamber test of the box first; then place T2, or one per pack |
| **12 V batteries** of alarms and diesel heater | Charged from the house; no frost stop is stated and no type | Name the type. If lithium, each needs its own frost stop |

**The start supply:** where it is kept apart from the bus is still to be drawn. Its diode alone does not show it.

**Two chargers that no loop stops** stay as rules only: neighbour packs in one half, and a generator plugged into a house socket.

## One part that takes both away

| Part | On shore | Away from shore |
| --- | --- | --- |
| **Gas detector, false alarm** | Stops charging and starts the box fan. At -20 °C and 10 L/s the box falls from 10 to 4 °C in about 2 hours, faster than the warmer can heat (CALCULATED by the reviewer) | The same |
| **The box warmer, if only one** (the drafts say both "one per half" and "its own warmer") | The shore warmer is a second one | Both halves lose all charging, the sun too, once the box is under 4 °C. **Getting back needs 6 °C and four hours more, with a dead warmer** |
| Shore inlet, main breaker, miswiring guard | Heater 2, shore warmer and shore charging go together. Sun, diesel heater and heater 1 stay | no effect |
| Red switch | Everything, on purpose | The same |

**Hours until a box without warmer cools from 10 °C** (gooseneck's box, 620 x 1,406 x 392 mm, 30 mm foam, 300 kJ/K, CALCULATED on ASSUMED values):

| Outside, the packs' own heat | To 4 °C, house at 21 °C / house cold | To 0 °C, the same |
| --- | --- | --- |
| -20 °C, 8 W | 10 / 6.5 | 18 / 12 |
| -20 °C, 30 W | 17 / 9 | 38 / 18 |
| -10 °C, 8 W | 18 / 11 | 41 / 22 |
| -10 °C, 30 W | never / 22 | never / 79 |

Steel ribs through the foam make these shorter.

- **Fix for the warmer: one per half, fed from its own half, each strong enough alone at -30 °C,** each with thermostat, 40 °C cut-out and heat fuse. They also drain the battery; electrical must count it.
- **The "box cold" lamp at 5 °C leaves 1 to 4 hours at -20 °C. It should come at 7 to 8 °C and sound.** What to do stands on a printed card.
- **Fix for the false gas alarm is not ours alone:** gas must always win. A second detector of another kind may confirm it before the fan runs for hours; a fire engineer must agree.
- **Flat and cold at the same time** has no way back without shore or the truck. The handbook must say so before winter.

## Asked of electrical

Diodes of the detector feed. Two timers and their supply. Two cable ways. Two warmers, said clearly. The own/other and key switches by name. Where T2 sits. The type of the 12 V batteries. Alarm at 7 to 8 °C. And one figure: is the box held at 10 °C, as written here, or at 7 °C?

## Still to be checked

Hot stop and voltage clamp (in review there), real switching spread, what a contactor does at -30 °C. **Checked** by a separate reviewer, 9 findings, acted on: the detector feed, the gas fan and the times for a cold house came from there. The corrections still need a second review.
