# SPDX-License-Identifier: GPL-3.0-or-later
"""What stands between the house frame and other metal after a solar earth fault, with whole and broken earth links.   python electronics/power/bond.py
Hand sums on ASSUMED resistances. The panels are taken at their full current and full voltage at once, which is worse than real."""
VOC, ISC = 122.0, 43.0          # coldest morning, V; most of one half, A (solar-safety.md, electrical-safety.md)
LINK, BODY = .05, (1000, 500)   # one earth link with its bolts, ohm; dry and wet body, ohm. Both ASSUMED
WATCH = 12.0                    # the watch relay's own isolated supply, V


def frame(links, watch_ok=True):
    """Solar plus lies on the frame. Voltage from frame to battery minus while solar is still connected; links = whole earth links."""
    if links: return dict(volts=min(VOC, ISC * LINK / links), lasts="until the 0.3 A device trips")
    return dict(volts=VOC, lasts="solar is already off, the watch relay fell with the last link" if watch_ok else "nothing ends it: without a link the 0.3 A device is blind")


def body(v): return [round(1000 * v / r) for r in BODY]


if __name__ == "__main__":
    print("| Solar plus on the frame, and | Frame to battery minus, V | Body current dry / wet, mA | How long |\n|---|---|---|---|")
    for t, k in (("both links whole", dict(links=2)), ("one link broken, unnoticed", dict(links=1)), ("both broken, watch relay works", dict(links=0)), ("both broken, watch relay stuck", dict(links=0, watch_ok=False))):
        f = frame(**k); a, b = body(f["volts"]); print(f"| {t} | {f['volts']:.1f} | {a} / {b} | {f['lasts']} |")
