# How to help

1. Open an issue first for anything larger than a typing mistake.
2. Work on a short branch named after the subsystem and requirement, such as `climate/SYS-004-summer-budget`.
3. Change shared numbers only in `params/th01.yaml`, and give each one an owner and an evidence label.
4. Run `python tools/rebuild.py` before you open a pull request.
5. Say what changed, why, which requirement it serves and where the evidence is.
6. Someone other than the author reviews every change. Safety files also need the safety role.

Write that something was tested, simulated or read only when you did it and can show the output. Where a license forbids passing on supplier models or standards text, link to them instead.

## How we word things

The owner's rule (DEC-060): say what a thing is, what it does and what comes next. Avoid "not" and "never", and the tone that goes with them.

| Instead of | Write |
| --- | --- |
| "not built", "not tested", "not proven" | "Design stage, test planned", "still to be tested", "calculated, proof still to come" |
| "does not meet SAF-25" | "SAF-25 is unmet", or "fails SAF-25", with the number |
| "do not send" | "keep unsent", "sending is forbidden" |
| "not 12 kg" | "14 kg instead of 12" |

The meaning stays exactly as strong:

- A failure is called a failure, with its number. Work that is still ahead is named as still ahead. Nothing may sound safer, more finished or more legal than its evidence.
- A prohibition stays a prohibition: "forbidden", "only", "at most", "nobody sleeps aboard".
- In an emergency the fastest sentence wins. "Do not steer against the swing", "do not make them vomit" and "Never touch bare metal of the house and the ground at the same time" stay as they are. So does the notice "do not build, live in or tow it".
- License texts, quotations, code and result words (PASS, FAIL, NOT RUN) stay as they are.

Many pages are written by programs, and tests look for their phrases. Change the program, its page and its test together, and keep what the test protects. Dated reports in the older wording are changed when they are next edited.

By contributing you confirm that the work is yours, or that you may pass it on, and you agree that it is released under the licenses in [LICENSES](LICENSES/README.md). Where the table names two licenses, you agree to both. Put the license line at the top of a new program and run `python tools/license_check.py`. List material of others in [THIRD-PARTY.md](THIRD-PARTY.md).

**If you add or change a part:** version 1.0.0 will also be put into a free, public [Onshape](https://www.onshape.com/legal/terms-of-use) account, whose terms let every reader use it without restriction and without sharing changes, and sell it. Plan on that being permanent. It is more than our license gives. Write in your pull request "Onshape: yes" or "Onshape: no", and say yes only if all of the work is yours to give. The model is the same in all three CAD programs, so a part without a clear yes has to be drawn anew before version 1.0.0. Texts, programs and calculations are free of this question.
