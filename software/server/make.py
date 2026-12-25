# SPDX-License-Identifier: GPL-3.0-or-later
"""Builds what the home server needs from its sources.
    make.py            writes ha/packages/th01_signals.yaml from signals.yaml
    make.py --check    fails when that file is out of date, or a name is not known to the controls
    make.py --out DIR  the whole set, ready to install: programs, Home Assistant files, emergency cards as pages, install.sh"""
import csv, html, json, re, shutil, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; OUT = HERE / "ha/packages/th01_signals.yaml"
sys.path.insert(0, str(HERE))
import bridge as B, may_we as W, read_handbook  # noqa: E402
DEVICE = {"identifiers": ["th01_house"], "name": "House", "manufacturer": "TH-01"}


def signals():
    base = lambda n, s: {"name": s["title"], "unique_id": f"th01_{n}", "state_topic": B.topic(n) if n not in ("todo", "hears", "sleep", "tow") else f"th01/house/{n}", "expire_after": B.OLD_S, "availability_topic": "th01/house/bridge", "device": DEVICE}; sensor, yes = [], []
    for n, s in B.SIG["number"].items(): sensor.append({**base(n, s), "default_entity_id": f"sensor.th01_{n}", **({"unit_of_measurement": s["unit"]} if s["unit"] else {}), "state_class": "measurement", **({"device_class": s["class"]} if "class" in s else {})})
    for n, s in B.SIG["word"].items(): sensor.append({**base(n, s), "default_entity_id": f"sensor.th01_{n}"})
    for n, s in B.SIG["list"].items(): sensor.append({**base(n, s), "default_entity_id": f"sensor.th01_{n}", "json_attributes_topic": B.topic(n) + "/words"})
    sensor.append({**base("todo", {"title": "What to do now"}), "value_template": "{{ value_json.level }}", "json_attributes_topic": "th01/house/todo", "default_entity_id": "sensor.th01_todo"})
    for n, title in (("sleep", "May we sleep here tonight"), ("tow", "May we tow today")): sensor.append({**base(n, {"title": title}), "value_template": "{{ value_json.answer }}", "json_attributes_topic": f"th01/house/{n}", "default_entity_id": f"sensor.th01_{n}"})
    for n, s in {**B.SIG["yesno"], "hears": {"title": "Server hears the house"}}.items(): yes.append({**base(n, s), "default_entity_id": f"binary_sensor.th01_{n}"})
    say = {"HOME": "Home", "SAVER": "Energy saver", "WINTER": "Winter"}
    button = [{"name": f"Ask for {say[w]}", "unique_id": f"th01_ask_{w.lower()}", "default_entity_id": f"button.th01_ask_{w.lower()}", "command_topic": "ask/mode", "payload_press": w, "retain": False, "availability_topic": "th01/house/bridge", "device": DEVICE} for w in B.WORDS]
    told = lambda k, t: {"name": t, "unique_id": f"th01_{k}", "state_topic": f"th01/house/said/{k}", "command_topic": "ask/mode", "retain": False, "availability_topic": "th01/house/bridge", "device": DEVICE}      # the screen shows what the bridge holds, so an answer that has grown old goes out by itself
    tick = [{**told(k, t[1]), "default_entity_id": f"switch.th01_{k}", "payload_on": f"SAY {k} ON", "payload_off": f"SAY {k} OFF", "state_on": "ON", "state_off": "OFF"} for k, t in W.TICKS.items()]
    typed = [{**told(k, t[1]), "default_entity_id": f"number.th01_{k}", "command_template": f"SAY {k} {{{{ value }}}}", "min": t[3], "max": t[4], "step": .1 if k == "s_low" else 1, "mode": "box", "unit_of_measurement": t[5], **({"device_class": "temperature"} if t[5] == "°F" else {})} for k, t in W.NUMBERS.items()]
    button += [{"name": f"Forget all answers, {w}", "unique_id": f"th01_new_{k}", "default_entity_id": f"button.th01_new_{k}", "command_topic": "ask/mode", "payload_press": f"SAY {k} NEW", "retain": False, "availability_topic": "th01/house/bridge", "device": DEVICE} for k, w in (("s", "sleeping"), ("t", "towing"))]
    notify = [{"name": "Say to the bridge", "unique_id": "th01_say", "default_entity_id": "notify.th01_say", "command_topic": "ask/mode"}]
    return "# SPDX-License-Identifier: GPL-3.0-or-later\n# Written by make.py from signals.yaml. Do not edit by hand.\n" + yaml.safe_dump({"mqtt": {"sensor": sensor, "binary_sensor": yes, "button": button, "switch": tick, "number": typed, "notify": notify}}, sort_keys=False, allow_unicode=True, width=160)


def unknown_names():
    """Names that neither signals.csv nor the bus words know."""
    known = {r["name"] for r in csv.DictReader(open(ROOT / "software/control/signals.csv", encoding="utf-8"))}
    return [n for d in B.SIG.values() for n, s in d.items() if s.get("word", n).split(".")[0] not in known]


def page(md, title):
    """The few kinds of Markdown that the handbook uses, as a plain page that needs nothing from outside."""
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S); out, lst = [], None
    def words(t):
        t = html.escape(t.replace("\\*", "&#42;"), quote=False).replace("&amp;#42;", "&#42;"); t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m[2].rsplit("/", 1)[-1][:-3]}.html">{m[1]}</a>' if re.search(r"(cards|routines)/[\w-]+\.md$|^[\w-]+\.md$", m[2]) else m[1], t)
    def end():
        nonlocal lst
        if lst: out.append(f"</{lst}>"); lst = None
    for l in md.splitlines():
        l = l.strip(); m = re.match(r"(\d+\.|-)\s+(\[ \]\s*)?(.*)", l); h = re.match(r"(#+)\s+(.*)", l)
        if h: end(); out.append(f"<h{len(h[1])}>{words(h[2])}</h{len(h[1])}>")
        elif m and l != "---":
            kind = "ul" if m[1] == "-" else "ol"
            if lst != kind: end(); out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{'<input type=checkbox> ' if m[2] else ''}{words(m[3])}")
        elif l.startswith(">"): end(); out.append(f"<blockquote>{words(l[1:].strip())}</blockquote>")
        elif l == "---": end(); out.append("<hr>")
        elif l: end(); out.append(f"<p>{words(l)}</p>")
    end(); return f"<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width'><title>{html.escape(title)}</title><style>body{{font:20px/1.45 system-ui,sans-serif;max-width:42em;margin:auto;padding:1em;background:#fff;color:#111}}li{{margin:.5em 0}}blockquote{{border:3px solid #b00;padding:.5em;margin:0}}input{{width:1.2em;height:1.2em}}a{{color:#0645ad}}</style>" + "\n".join(out) + "\n"


def bundle(out):
    """Everything the installer copies. An existing folder is refused, so that nothing old stays inside."""
    out.mkdir(parents=True); prog = out / "th01/server"; prog.mkdir(parents=True); (out / "th01/network").mkdir()
    for n in ("bridge.py", "link.py", "todo.py", "limits.py", "may_we.py", "backup.py", "signals.yaml"): shutil.copy(HERE / n, prog / n)
    (prog / "limits.json").write_text(json.dumps(read_handbook.built(), indent=1) + "\n", encoding="utf-8")
    for n in ("messages.py", "look.py", "server.nft", "broker.conf", "broker.acl"): shutil.copy(ROOT / "software/network" / n, out / "th01/network" / n)
    shutil.copytree(HERE / "ha", out / "ha"); shutil.copytree(HERE / "system", out / "system"); shutil.copy(HERE / "setup_ha.py", prog); shutil.copy(HERE / "install.sh", out); shutil.copy(HERE / "README.md", out)
    www = out / "ha/www/house"; www.mkdir(parents=True)
    for f in sorted((ROOT / "handbook").glob("*/*.md")): (www / (f.stem + ".html")).write_text(page(f.read_text(encoding="utf-8"), f.stem), encoding="utf-8")
    return out


def main(a):
    read_handbook.built(); text = signals(); bad = [f"not known to the controls: {n}" for n in unknown_names()]
    if "--out" in a: bundle(Path(a[a.index("--out") + 1])); print("home server set: written")
    elif "--check" in a: bad += [] if OUT.exists() and OUT.read_text(encoding="utf-8") == text else ["th01_signals.yaml is out of date: run make.py"]
    else: OUT.write_text(text, encoding="utf-8", newline="\n")
    print("\n".join(bad) or f"home server: pass, {sum(map(len, B.SIG.values()))} signals"); return bool(bad)


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
