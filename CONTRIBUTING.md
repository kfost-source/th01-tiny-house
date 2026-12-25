# How to help

1. Open an issue first for anything larger than a typing mistake.
2. Work on a short branch named after the subsystem and requirement, such as `climate/SYS-004-summer-budget`.
3. Change shared numbers only in `params/th01.yaml`, and give each one an owner and an evidence label.
4. Run `python tools/rebuild.py` before you open a pull request.
5. Say what changed, why, which requirement it serves and where the evidence is.
6. Someone other than the author reviews every change. Safety files also need the safety role.

Write that something was tested, simulated or read only when you did it and can show the output. Where a license forbids passing on supplier models or standards text, link to them instead.

By contributing you confirm that the work is yours, or that you may pass it on, and you agree that it is released under the licenses in [LICENSES](LICENSES/README.md). Where the table names two licenses, you agree to both. Put the license line at the top of a new program and run `python tools/license_check.py`. List material of others in [THIRD-PARTY.md](THIRD-PARTY.md).

**If you add or change a part:** version 1.0.0 will also be put into a free, public [Onshape](https://www.onshape.com/legal/terms-of-use) account, whose terms let every reader use it without restriction and without sharing changes, and sell it. Plan on that being permanent. It is more than our license gives. Write in your pull request "Onshape: yes" or "Onshape: no", and say yes only if all of the work is yours to give. The model is the same in all three CAD programs, so a part without a clear yes has to be drawn anew before version 1.0.0. Texts, programs and calculations are free of this question.
