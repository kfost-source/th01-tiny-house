# What feeds the hard-wired protections

2026-12-25. Answers the first gap named in the list of protections that can fail unnoticed. **A concept drawing: no relay is bought or tested, and most have no type yet.** Reviewed once: three missing protections added, two supplies corrected; the corrections still need a review.

![Supplies of the protections](../../electronics/power/guard-supply.svg)

Data: `electronics/power/guard_supply.yaml`. Drawing: `python electronics/power/guard_supply.py`.

**Three rules**

1. **A relay's coil takes its power from the same supply as the thing it cuts.** So there is no moment in which the thing runs and its guard is dead.
2. **A relay must be held in to let the thing run.** A broken wire, a dead sensor or a lost feed switches it off.
3. **What warns people has its own battery,** or the alarm battery, never one half of the house alone.

**What goes dark with each supply**

| Lost | Protections that act | People notice by | People still have |
| --- | --- | --- | --- |
| Half A's bus | Water valves shut, water heater, room unit and the lamps of A off | Panel lamp A dark; water stops | The second bed fan on B, alarms, escape lights, diesel heater |
| Half B's bus | Garden unit, all lamps, feed pump, hood off | Panel lamp B dark | A bed fan on A, water, alarms |
| **Alarm battery** | **All air fans stop** | The no-air alarm at the bed, on its own battery | Smoke and carbon monoxide alarms; a window by hand |
| Diesel heater's battery | Heater off | Cold alarm | Heater 1 from the battery, heater 2 on shore |
| Shore power | Heater 2 and the shore warmer off | The shore-loss siren at the bed, fed by the alarm battery | Diesel heater, or heater 1 from the battery |
| Red switch | Both halves and the direct shore panel dark | It is meant to | Alarms, escape lights, battery gas detector and its box fan |

**Why the gas detector sits ahead of the contactors:** a damaged battery can give gas after the red switch is pulled. So it and the box fan take power from both halves' packs directly, through a small fuse and a diode each. **Those two thin wires stay live after the red switch,** and a label there must say so.

**Still to be solved**

1. **The alarm battery stops the air of the whole house when it dies.** That is the safe side for smoke, but not for sleepers. It is charged from both halves, so its fuse or the battery itself must fail. The no-air alarm must wake people; still air in the closed bed space goes stale in 16 to 25 minutes (fire study).
2. **The alarm battery is a little too small.** The two detectors and their relays need about 0.3 W more (ASSUMED): 168 Wh for 72 hours against 164 when aged. **Take 24 Ah instead of 20, about 0.4 kg more.** The phone unit is not in this sum; the parts list says its battery lasts 24 to 48 hours.
3. The gas detector's fault contact and own consumption are unknown; no type is chosen. If it draws 1 W all the time, a stored battery loses 24 Wh a day.
4. **The bed-door magnet, the hob's own cut-off and five linked alarms** of the fire study are still to be drawn.
5. **The clamps** need a latch and a 2 s timer of their own; not drawn in detail.
6. A relay whose contact welds is not caught by these rules. That needs linked contacts with a lamp, or the yearly tests in [electrical safety](electrical-safety.md), section 5.

**Weight:** about 1 kg of relays, fuses and wire beyond what is counted, ASSUMED.
