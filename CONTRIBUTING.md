# How to help

1. Open an issue first for anything larger than a typing mistake.
2. Work on a short branch named after the subsystem and requirement, such as `climate/SYS-004-summer-budget`.
3. Change shared numbers only in `params/th01.yaml`, and give each one an owner and an evidence label.
4. Run `python tools/rebuild.py` before you open a pull request.
5. Say what changed, why, which requirement it serves and where the evidence is.
6. Someone other than the author reviews every change. Safety files also need the safety role.

Never write that something was tested, simulated or read unless you did it and can show the output. Do not upload supplier models or standards text whose license forbids it: link to them.

By contributing you agree that your work is released under the licenses in `LICENSES/`.
