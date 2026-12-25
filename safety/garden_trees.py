# SPDX-License-Identifier: GPL-3.0-or-later
"""Fault trees for the garden and the dosing machine: what must go wrong together before a person is hurt.   python safety/garden_trees.py   writes garden-trees.svg and prints the shortest ways.
Tables of logic, made at a desk (ASSUMED). No odds: nobody has data for them. today=True marks something that is already so, because nothing is shown yet against it."""
import itertools, textwrap
from pathlib import Path
AND, OR = "AND", "OR"


def E(text, row="", today=False): return dict(text=text, row=row, today=today)
def G(kind, text, *kids): return dict(kind=kind, text=text, kids=kids)


RINSE = E("No 15 minutes of running water beside it", "FM-D22", today=True)
TREES = {
    "Acid blinds an eye": G(AND, "Acid blinds an eye", RINSE, G(OR, "Acid gets into an eye",
        G(AND, "Bottle change", E("Coupler or bottle sprays or drips", "FM-D01"), E("No goggles")),
        G(AND, "Leak wiped up", E("Tube or bottle leaks into the tray", "FM-D03"), E("No goggles")),
        G(AND, "Child or visitor", E("Cabinet or acid box left unlocked", "FM-D02"), E("Coupling or cap opened")))),
    "Garden water at a drinking tap": G(OR, "Garden water at a drinking tap",
        G(AND, "By hand: wrong hose", E("Hoses mixed up in a repair or move; same thread", "FM-D17"), E("No dye test or look afterwards: only proposed", today=True)),
        G(AND, "By hand: wrong jug", E("Jug or drinking tank filled from the wand or feed tank", "FM-D18"), E("No label, or not read", today=True)),
        G(AND, "Back through the pipes", E("Nutrients run back into the machine's own tank"), E("Its overflow is blocked", "FM-D16"), E("Its inlet valve is stuck open", "FM-D16"), E("Feed line sucks back"),
          E("Overflow of the feed tank T-501 is blocked"), G(OR, "Refill of T-501 stays open", E("Valve XV-104 stuck"), E("Level switch stuck")), E("Drinking line loses its pressure")),
        G(AND, "Caught water, no plant food (M-27)", E("Overflow of the feed tank T-501 is blocked", "FM-W18"), G(OR, "Refill of T-501 stays open", E("Valve XV-104 stuck"), E("Level switch stuck")), E("Drinking line loses its pressure"))),
    "Germs from the garden make a person ill": G(AND, "Germs from the garden make a person ill", G(OR, "Germs get in",
        E("Ill person or dirty hands", "FM-G02"), E("Seed carries germs", "FM-G03"), E("Dirty water in a loop", "FM-G01"), E("Loop food or leftovers kept too warm", "FM-G16")), E("Nothing shows them", today=True),
        G(OR, "Eaten without killing them", E("Eaten raw: the rule to cook first is only proposed", today=True), E("Three clean tests, yet germs on the roots; then eaten raw", "FM-G01")))}


def cuts(t):
    """All smallest sets of events that are enough. Events that are already so today are left out of the count."""
    if "kids" not in t: return {frozenset() if t["today"] else frozenset([t["text"]])}
    parts = [cuts(k) for k in t["kids"]]; found = set().union(*parts) if t["kind"] == OR else {frozenset().union(*c) for c in itertools.product(*parts)}
    return {c for c in found if not any(o < c for o in found)}


def leaves(t): return [t] if "kids" not in t else [x for k in t["kids"] for x in leaves(k)]


def draw(path):
    """One tree above the other, each from left to right: the outcome, the gates, the events."""
    W, H, GAP, X = 250, 40, 8, 290; out, y = [], 58
    def box(x, y, t, fill, edge, bold=False):
        lines, b = textwrap.wrap(t, 38), ' font-weight="600"' if bold else ""; out.append(f'<rect x="{x}" y="{y}" width="{W}" height="{H}" rx="4" fill="{fill}" stroke="{edge}"/>')
        for i, l in enumerate(lines): out.append(f'<text x="{x + 8}" y="{y + H / 2 + 4.5 + 14 * (i - (len(lines) - 1) / 2)}"{b}>{l}</text>')
    def walk(t, depth, y):
        x = 20 + depth * X
        if "kids" not in t: box(x, y, t["text"], "#fdeccb" if t["today"] else "#ffffff", "#b06a00" if t["today"] else "#8a8a86"); return y, y + H + GAP
        top, mids = y, []
        for k in t["kids"]: m, y = walk(k, depth + 1, y); mids.append(m)
        me = (mids[0] + mids[-1]) / 2; box(x, me, t["text"], "#e6eef8", "#2a5d9c", depth == 0); jx = x + W + 20
        out.append(f'<path d="M{x + W} {me + H / 2}H{jx}M{jx} {mids[0] + H / 2}V{mids[-1] + H / 2}' + "".join(f"M{jx} {m + H / 2}H{x + X}" for m in mids) + '" fill="none" stroke="#52514e"/>')
        word = "all" if t["kind"] == AND else "any"; out.append(f'<rect x="{jx - 14}" y="{me + H / 2 - 9}" width="28" height="18" rx="9" fill="#52514e"/><text x="{jx}" y="{me + H / 2 + 4}" text-anchor="middle" fill="#fff" font-size="11">{word}</text>')
        return me, max(y, top + H + GAP)
    for t in TREES.values(): _, y = walk(t, 0, y); y += 34
    head = '<text x="20" y="26" font-size="15" font-weight="600">What must go wrong together</text><text x="20" y="44">"all": every box on the right is needed. "any": one is enough. Orange: already so today, because nothing is shown against it.</text>'
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {20 + 4 * X} {y}" font-family="system-ui, sans-serif" font-size="12.5" fill="#0b0b0b"><rect width="100%" height="100%" fill="#fcfcfb"/>{head}{"".join(out)}</svg>\n', encoding="utf-8")


if __name__ == "__main__":
    for name, t in TREES.items():
        c = sorted(cuts(t), key=lambda s: (len(s), sorted(s))); print(f"{name}: {len(c)} ways, shortest needs {len(c[0])}")
        for s in c: print("  ", len(s), " + ".join(sorted(s)))
    draw(Path(__file__).with_name("garden-trees.svg"))
