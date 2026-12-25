# SPDX-License-Identifier: GPL-3.0-or-later
"""Outside of the house: how hot the skin gets, what color does for cooling, and a drawing of the choices.   python interior/outside/outside.py
Hand sums only; nothing measured. Writes results.txt and outside.svg."""
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
C = yaml.safe_load((HERE / "outside.yaml").read_text(encoding="utf-8"))
INK, SOFT, GLASS, LEAF, DARK, UNIT = "#26302b", "#6b746e", "#a9bcbd", "#7f9a6c", "#3c4a43", "#f7f7f4"
K = .078                       # px per mm


def skin(reflect, place="west wall"):
    """Highest skin temperature in light wind and nearly calm air; the little heat that goes inward is left out."""
    h = C["heat"]; return [h["air"] + (1 - reflect) * h["sun"][place] / f for f in h["film"]]


def cooling(reflect):
    """kWh a day that sun on walls and free roof brings indoors, and the electricity to remove it."""
    h = C["heat"]; m, s = h["roof_free"]
    heat = (1 - reflect) / h["film"][0] * (h["walls_sun_kwh"] * h["u"]["wall"] + m * s * h["u"]["roof"]); return heat, heat / h["cop"]


def least_reflect(place="west wall", limit="foam_limit"):
    """Least share of the sun a dirty skin must send back so that the foam behind it stays under its limit in nearly calm air."""
    h = C["heat"]; return 1 - (h[limit] - h["air"]) * h["film"][1] / h["sun"][place]


def results():
    out = [f"{n:22} reflects {r:.2f} | wall {skin(r)[0]:.0f} / {skin(r)[1]:.0f} C | roof {skin(r, 'roof')[0]:.0f} / {skin(r, 'roof')[1]:.0f} C | heat {cooling(r)[0]:.2f}, electricity {cooling(r)[1]:.2f} kWh a day" for n, (r, _) in C["heat"]["reflect"].items()]
    l = C["lamps"]; return out + [f"least reflectance when dirty: wall {least_reflect():.2f}, roof {least_reflect('roof', 'roof_foam_limit'):.2f}", f"door lamps {l['number'] * l['watts'] * l['hours']} Wh a day"]


def draw():
    s, out = C["shape"], []
    text = lambda x, y, t, size=12, color=INK, anchor="start", weight="normal": out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{t}</text>')

    def view(kind, c, ox, oy):
        """kind: far (seen from the door side, truck at the right), sun (truck at the left), rear."""
        flip = kind == "far"
        X = (lambda x: ox + (5250 - x) * K) if flip else (lambda x: ox + (x + 2600) * K) if kind == "sun" else (lambda y: ox + (y + 137) * K)
        Z = lambda z: oy + (2640 - z) * K

        def r(a, b, z0, z1, fill, stroke=INK, extra=""):
            l = min(X(a), X(b)); out.append(f'<rect x="{l:.1f}" y="{Z(z1):.1f}" width="{abs(X(b) - X(a)):.1f}" height="{(z1 - z0) * K:.1f}" fill="{fill}" stroke="{stroke}" stroke-width=".8" {extra}/>')

        def tape(a, b):
            n = max(2, round((b - a) / 230)); [r(a + i * (b - a) / n, a + (i + 1) * (b - a) / n, *s["tape"], ("#b3372c", "#ffffff")[i % 2], "none") for i in range(n)]

        def lamp(x, z):
            r(x - 120, x + 120, z - 30, z, "#f0b84a", "none"); out.append(f'<path d="M{X(x) - 9:.1f} {Z(z):.1f} l-14 75 h46 l-14 -75 z" fill="#f5cf86" opacity=".45"/>')

        def steps(a, b, deep=0):
            for i in range(4): r(a - deep * i, b + deep * i, s["ground"] + (3 - i) * 209, s["ground"] + (4 - i) * 209 - 60, c["low"]); r(a - deep * i, b + deep * i, s["ground"] + (4 - i) * 209 - 60, s["ground"] + (4 - i) * 209 - 35, DARK, "none")

        g = s["ground"]
        if kind == "rear":
            r(-137, 2283, -145, 2560, c["body"]); r(-137, 2283, 2440, 2560, "#f1f0ea"); r(-37, 2183, -445, -145, c["low"]); tape(-130, 2276); r(-87, 2233, *s["guard"], "#8d928e"); [r(a, a + 230, s["guard"][0] + 25, s["guard"][1] - 25, ("#b3372c", "#ffffff")[i % 2], "none") for i, a in enumerate(range(-77, 2200, 230))]
            for a, b in ((-110, 190), (1956, 2256)): r(a, b, 2360, 2410, "#ffffff", SOFT); r(a if a < 0 else b - 50, a + 50 if a < 0 else b, 2110, 2360, "#ffffff", SOFT)
            for y in (63, 2083): r(y - 170, y + 170, g, g + 770, "#2b2e2d")
            y0, y1, z0, z1 = s["openings"]["rear"]["glass door"]; r(y0 - 30, y1 + 30, z0, z1 + 60, c["trim"], SOFT); r(y0, y1, z0, z1, GLASS); steps(y0, y1); lamp((y0 + y1) / 2, z1)
            r(*s["climate"]["rear_y"], UNIT); [r(1540, 2180, z, z + 12, SOFT, "none") for z in range(70, 460, 70)]
            for y in (-90, 2236): r(y - 25, y + 25, 2490, 2520, "#b3372c", "none")
            [r(y - 25, y + 25, 2490, 2520, "#b3372c", "none") for y in (920, 1073, 1226)]; return
        n = s["neck"]; r(*n["x"], *n["z"], c["low"]); r(*s["beam"]["x"], *s["beam"]["z"], c["low"])
        b, d = s["body"], s["deck"]; pts = [(d["x"][0], d["z"][0]), (b["x"][0], d["z"][0]), (b["x"][0], b["z"][0]), (b["x"][1], b["z"][0]), (b["x"][1], d["z"][1]), (d["x"][0], d["z"][1])]
        out.append(f'<polygon points="{" ".join(f"{X(x):.1f},{Z(z):.1f}" for x, z in pts)}" fill="{c["body"]}" stroke="{INK}" stroke-width=".8"/>'); r(*d["x"], 2440, 2560, "#f1f0ea")
        for x in s["wheels"]["x"]: out.append(f'<circle cx="{X(x):.1f}" cy="{Z(s["wheels"]["z"]):.1f}" r="{s["wheels"]["r"] * K:.1f}" fill="#2b2e2d"/><circle cx="{X(x):.1f}" cy="{Z(s["wheels"]["z"]):.1f}" r="{190 * K:.1f}" fill="#b9bdb9"/>')
        tape(b["x"][0] + 10, b["x"][1] - 10)
        for name, (a, e, z0, z1) in s["openings"][kind].items():
            if "hatch" in name: r(a, e, z0, z1, c["body"], SOFT); [r(a + 80, e - 80, z, z + 14, SOFT, "none") for z in range(z0 + 90, z1 - 60, 120)]; continue
            r(a - 60, e + 60, z0 - (0 if "door" in name else 60), z1 + 60, c["trim"], SOFT); r(a, e, z0, z1, c["door"] if "door" in name else GLASS)
            if "garden" in name: [r(x - 14, x + 14, z0, z1 - 150 * (i % 3), LEAF, "none") for i, x in enumerate(range(a + 90, e, 170))]; r(a, e, z0, z0 + 170, LEAF, "none")
            if "bed" in name: r(a + 380, a + 560, z0 - 150, z0 - 100, "#cb3830", "none")
            if "door" in name: r(e - 130, e - 90, 950, 1150, DARK, "none"); text((X(a) + X(e)) / 2, Z(1500), "1", 15, DARK, "middle", "bold"); steps(a + 50, e - 50); lamp((a + e) / 2, z1)
        f = s["climate"]; r(*f["front"], UNIT); x0, x1 = f["rear_x"]
        if kind == "far": r(x0, x1, 0, 495, UNIT); r(100, 640, -445, -145, c["low"])
        out.append(f'<line x1="{min(X(-2600), X(5250)):.1f}" x2="{max(X(-2600), X(5250)):.1f}" y1="{Z(g):.1f}" y2="{Z(g):.1f}" stroke="{INK}"/>')

    text(30, 34, "Outside of the house: two choices", 20, weight="bold"); text(30, 54, "From the second floor plan without its kitchen window, screens, roof panels and four small wall outlets not drawn. Yellow: the lamps in the heads of the doors.", 11.5, SOFT)
    for i, (name, c) in enumerate(C["choices"].items()):
        y = 88 + i * 330; text(30, y, name, 16, weight="bold")
        for k, x, t in (("far", 30, "Door side"), ("sun", 680, "Sun side"), ("rear", 1330, "Rear")): text(x, y + 20, t, 12, SOFT); view(k, c, x, y + 24)
    (HERE / "outside.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1550 740" font-family="Helvetica, Arial, sans-serif"><rect width="1550" height="740" fill="#fbfaf6"/>' + "".join(out) + "</svg>\n", encoding="utf-8")


if __name__ == "__main__":
    lines = results(); (HERE / "results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8"); print("\n".join(lines)); draw()
