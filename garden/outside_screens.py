# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden with screens outside the glass instead of the inside shades of the first studies. Import it and the house model uses them. (DEC-021)

Rule of the climate work: the garden window stays open while cooling works; in the hot season (over 25 C outdoors in the last 7 days) skylight and other glass are covered above 22 C and pass 15%.
outside_screens.csv: share of the crops' sun lost by city and month, SIMULATED by the climate work, not reviewed yet. It replaces the loss of the inside shades (up to 78% for vines in the hot months), it is not added to it."""
from pathlib import Path
import numpy as np, pandas as pd
import spare_weight as W
from spare_weight import H

LOST = pd.read_csv(Path(__file__).with_suffix(".csv")).set_index(["site", "month"]); PASS = 0.15; old_forcing = H.forcing


def crop_sun(site, a=H.A):
    D = pd.read_csv(H.ROOT / "sim/daylight/layout_crop_light.csv"); D = D[(D.site == site) & (D.layout == H.K.CHOSEN) & (D.shades == "open")].set_index("month"); q = LOST.loc[site]
    return D.vines_mol * (1 - q.vines_lost_share), D.trays_mol * (1 - q.trays_lost_share)


def forcing(site, plan="full", a=H.A):
    d = old_forcing(site, plan, a | dict(shade_pass=1.0)); down = np.where((d.temp_air.rolling(168, min_periods=1).max() > 25) & (d.temp_air > 22), PASS, 1.0); g = H.glass; k = H.val("sun", "shgc_south") * a["glass_angle_dirt"]
    window, rest, sky = d.south * k * g("south", True), d.south * k * (g("south") - g("south", True)) * down, d.flat * k * H.SKY_M2 * down
    d["sun_garden"] = window * a["stay_window"] + sky * a["stay_sky"]; d["sun_room"] = window + rest + sky - d.sun_garden + k * down * (d.east * g("rear") + d.north * g("far")); return d


H.crop_sun, H.forcing = crop_sun, forcing
