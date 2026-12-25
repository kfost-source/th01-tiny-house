# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Garden rack and garden front together, to see that they do not touch: python cad/route/build.py garden"""
from spec import Model
from models import garden_front, garden_rack


def model(p): return Model("garden", garden_rack.model(p).parts + garden_front.model(p).parts)
