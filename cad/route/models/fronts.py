# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Windows, doors, ladder parts and garden together, to see that they do not touch: python cad/route/build.py fronts"""
from spec import Model
from models import garden, ladder_parts, openings


def model(p): return Model("fronts", openings.model(p).parts + ladder_parts.model(p).parts + garden.model(p).parts, ("travel", "home"))
