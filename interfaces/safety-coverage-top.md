# Which test proves which safety rule

Made by `python interfaces/coverage.py --write` from [safety-coverage.yaml](safety-coverage.yaml); do not edit. 2026-12-24. Judged by hand from the [safety rules](../requirements/safety-and-legal.sdoc), the [hazard list](../safety/hazard-list.md), the [test plan](test-plan.md) and the [parts list](../bom/README.md).

**In short:** of {total} safety rules, **{weak} have no test of their limits:** {none} have none at all, and {words} are only read, in the walk through the handbook (IT-26), which proves no number. {deadly} of those {weak} guard against harm that can kill several people. {both} have neither such a test nor any part. The plan checks the main limits of {most} rules and a piece of {some} more. **No rule has both a full test and all its parts.**

**No rule is proven.** Every test here is a model, a table or a reading. A real test, and often a professional's acceptance, comes later for all of them.

**Why so many holes:** the plan was written for the connections between systems. Trailer, body, fire and electrical safety were left out on purpose. Several of those rules have models in other threads; they are named below, but no page says which run counts as the proof and what makes it fail.

**Corrected on the way:** IT-06, IT-13 and IT-25 had softer or fewer limits than the rules (SAF-14, 21, 22, 34), because the rules were tightened later. The plan follows the rules now; nothing was run against the new limits.

**Counted here:** all rules SAF-01 to SAF-45 and the house rules on single failure, hand control, no internet, leaks and escape (SYS-006 to 009, 011). Not counted: the legal rules LEG, though LEG-01 and LEG-03 (ratings of truck, axles, tyres and lights) also protect people.

## What to do first

1. **Protections that can be dead unnoticed (SAF-41).** The [list](../safety/protections.md) is made. For more than half of it no part is chosen. Draw first what feeds the hard-wired relays and where they fall without power.
2. **Electric shock (SAF-09):** a table of single earth faults with the voltage a person can touch. No device that fits has been found.
3. **Battery (SAF-01, SAF-02):** read the fire test of the example pack. The [fault table](../reports/gate-3/charge-faults.md) for charging in frost is made: both drafts fail.
4. **Heat without cooling (SAF-21):** known to fail, 41 to 49 °C in the model. Find a second means or change the rule.
5. **Fire and ways out (SAF-10, SAF-40, SYS-011):** the [first sum](../reports/gate-3/fire-and-escape.md) is made: neither house gives enough time. [Light steps](../reports/gate-3/fire-options.md) would buy much of it.
6. **Wind when parked (SAF-17):** make the tipping sum the written test; without anchors it is likely to fail.
7. **Trailer rules (SAF-03, 04, 06, 07, 08, 27, 28, 30, 31, 32, 37, 38):** after the choice, name the runs that count. Chains have no sum at all, and by a first sum the brakes may lock a wheel before the house stops short enough.
8. **Scalding (SAF-18):** the [sum](../reports/gate-3/tap-temperature.md) is made: not met, and no change is shown to pass yet.

## Hazards that no rule really covers

| Hazard | Rule named | What is not covered |
| --- | --- | --- |
| HZ-24, stack of ground panels | SAF-08 | Coming loose is covered, blocking the aisle is not (M-43) |
| HZ-30, rear end not seen | SAF-07 | Full lights stand only in the legal rule LEG-03 |
| HZ-56, no water at the taps | SYS-006 | That rule has no limit for tap water |
| HZ-58, sewage or sewer gas indoors | SAF-41 | Only the traps are tested; a full tank is not in the rule |

**Checked** by one separate reviewer, 18 findings, acted on; corrections not reviewed again.
