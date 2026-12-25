# Everything that protects people, and how to find a dead one

**DRAFT for a house that is still to be built. No test here has been tried, no time measured.** Made from [protections.csv](protections.csv) by `python safety/protections.py --write`; change the CSV, not this page.

**In short:** {total} protections that can fail without anybody noticing. **For {none} of them no part is chosen or designed,** so today nothing could be tested. {monthly} belong in the monthly round, together about {minutes} minutes if each takes what we ASSUME. {nobody} cannot be tested at all, or are still to be built.

- **What to look for first:** [the protections without a part, most dangerous first](missing-parts.md), with examples and prices for ten.
- **Why:** SAF-41 asks for a list with a test, an interval and an end date for each. A smoke alarm chirps when its battery is empty; most of the others say nothing.
- **A monthly round of more than an hour will not be done for long** (our judgement). Whatever can test itself or tell when it is dead should: valves and the second fan by a plain weekly timer, contactors by a linked lamp. The rest should shrink to one walk of 15 minutes; that is a goal, not yet a design.
- **First to design:** how the hard-wired relays get their power and where they fall without it (P-53). Many protections hang on them, and no drawing shows it.
- **One round, not many tests:** pressing the smoke alarm's button should also stop the fans and shut the bed door. The alarm's test signal must therefore work the relays too. Not every alarm does that: a condition for choosing one.
- **A test must not take protection away.** Alarms, lights and the bed's air stay on while something else is tested, and every test ends with a look at "all back on automatic" (P-52).
- **A test button is not a full test.** On a smoke or gas alarm it checks horn, battery and electronics, not whether the sensor still smells anything. That is why these parts also have an end date.

Labels: intervals for alarms and ground-fault breakers and the 12 months for the rest are the limits of SAF-41 (ASSUMED there). SOURCED: S1 to S5 below. All other tests, times and intervals are ASSUMED.

