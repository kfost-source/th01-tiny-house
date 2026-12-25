# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Reject params/th01.yaml when a value has no owner, no evidence label, no unit, or breaks its own limits."""
import os, sys
from pathlib import Path
import yaml

LABELS = {"MEASURED", "SIMULATED", "CALCULATED", "SOURCED", "ASSUMED"}
KEYS = {"shown_min", "shown_max", "value", "unit", "owner", "label", "min", "max", "basis"}


class Strict(yaml.SafeLoader):
    """Refuses a name that is typed twice; plain YAML would silently keep the last one."""


def _map(loader, node, deep=False):
    seen = set()
    for k, _ in node.value:
        key = loader.construct_object(k, deep=deep)
        if key in seen:
            raise yaml.YAMLError(f"'{key}' appears twice at line {k.start_mark.line + 1}")
        seen.add(key)
    return yaml.SafeLoader.construct_mapping(loader, node, deep)


Strict.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _map)


def check(tree):
    errors, count = [], 0

    def walk(node, path):
        nonlocal count
        if not isinstance(node, dict):
            errors.append(f"{path}: bare value, needs value/unit/owner/label"); return
        if "value" not in node:
            for k, v in node.items(): walk(v, f"{path}.{k}" if path else k)
            return
        count += 1
        for k in ("unit", "owner", "label"):
            if not node.get(k): errors.append(f"{path}: no {k}")
        if node.get("label") and node["label"] not in LABELS: errors.append(f"{path}: unknown label {node['label']}")
        for k in set(node) - KEYS: errors.append(f"{path}: unknown field {k}")
        v = node["value"]
        if isinstance(v, bool) or not isinstance(v, (int, float)): errors.append(f"{path}: value is not a number"); return
        if "min" in node and v < node["min"]: errors.append(f"{path}: {v} is below its minimum {node['min']}")
        if "max" in node and v > node["max"]: errors.append(f"{path}: {v} is above its maximum {node['max']}")
        for shown, true, wrong in (("shown_min", node.get("min", v if "shown_max" not in node else None), lambda a, b: a < b), ("shown_max", node.get("max"), lambda a, b: a > b)):
            if shown in node and (isinstance(node[shown], bool) or not isinstance(node[shown], (int, float)) or true is None or wrong(node[shown], true)): errors.append(f"{path}: {shown} is softer than the true limit")
        if node.get("label") == "SOURCED" and not node.get("basis"): errors.append(f"{path}: SOURCED needs a basis")

    walk({k: v for k, v in tree.items() if k != "meta"}, "")
    if "meta" not in tree: errors.append("meta block missing")
    return errors, count


def load(path=None):
    return yaml.load((Path(path or os.environ["TH01_PARAMS"]) if path or os.environ.get("TH01_PARAMS") else Path(__file__).with_name("th01.yaml")).read_text(encoding="utf-8"), Loader=Strict)


def load_bumper_pull():
    """The frozen numbers of the old bumper-pull (revision 9), for studies not yet redone for the gooseneck. TH01_PARAMS still wins."""
    return load(None if os.environ.get("TH01_PARAMS") else Path(__file__).resolve().parent.parent / "reports/gate-1/params-bumper-pull.yaml")


def load_long_gooseneck():
    """The frozen numbers of the 8.6 m gooseneck (revision 11), dropped with DEC-036, for studies made for it. TH01_PARAMS still wins."""
    return load(None if os.environ.get("TH01_PARAMS") else Path(__file__).resolve().parent.parent / "reports/gate-1/params-gooseneck-8600.yaml")


if __name__ == "__main__":
    errors, count = check(load(sys.argv[1] if len(sys.argv) > 1 else None))
    for e in errors: print("REJECTED", e)
    print(f"{count} parameters checked, {len(errors)} errors")
    sys.exit(bool(errors))
