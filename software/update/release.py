# SPDX-License-Identifier: GPL-3.0-or-later
"""Signed releases for the controllers: make one, check one, and decide whether a controller may take it now.
Runs on the laptop that is plugged into a controller by cable. The controller checks the signature again by itself, see device.py.
    release.py key NAME                      new key pair; the private half never goes near the repository
    release.py sign KEYFILE manifest.json    writes manifest.json.sig
    release.py check manifest.json PUBKEY..  exit code 0 only when the signature and every file are right"""
import hashlib, json, re, sys
from pathlib import Path
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization as S
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
ORDER = ("TRV", "GWY", "GDN", "PWR", "CLM", "WTR", "PNL")      # least harm first; GWY is the gateway to the home server. PNL last, because it looks over the shoulder of WTR and TRV
REST_DAYS = 7                                            # ASSUMED: this long between WTR and PNL, so that a mistake in the leak rules never sits in both
raw = lambda pub: pub.public_bytes(S.Encoding.Raw, S.PublicFormat.Raw)
digest = lambda b: hashlib.sha256(b).hexdigest()


def pack(m): return json.dumps(m, sort_keys=True, separators=(",", ":")).encode()
def manifest(number, images, bus=1, bus_oldest=1, strike=()):
    """images: {controller: (hardware name, bytes)}. `number` only ever goes up. `bus` is the version of the messages, `bus_oldest` the oldest one still understood.
    `strike`: public keys (hex) that no controller trusts any more once this release is confirmed."""
    return {"project": "TH-01", "number": number, "bus": bus, "bus_oldest": bus_oldest, "strike": sorted(strike), "images": {c: {"hardware": h, "size": len(b), "sha256": digest(b)} for c, (h, b) in images.items()}}


def signed_by(m, sig, trusted):
    """The trusted key (raw bytes) that signed this, or None."""
    for k in trusted:
        try: Ed25519PublicKey.from_public_bytes(k).verify(sig, b"TH-01 release\0" + pack(m)); return k
        except (InvalidSignature, ValueError): pass
    return None


def sign(m, key): return key.sign(b"TH-01 release\0" + pack(m))


def right_image(m, sig, trusted, controller, hardware, image, floor=0):
    """What the controller asks before it writes and at every start. Returns a reason to refuse, or None."""
    who = signed_by(m, sig, trusted)
    if not who: return "signature is not from a trusted key"
    gone = m.get("strike", [])
    if not isinstance(gone, list) or any(not isinstance(k, str) or not re.fullmatch("[0-9a-f]{64}", k) for k in gone): return "keys to strike off are not written as they must be"
    if who.hex() in gone: return "a key cannot strike itself off"
    if m.get("project") != "TH-01": return "made for something else"
    x = m["images"].get(controller)
    if not x: return "no image for this controller"
    if x["hardware"] != hardware: return "made for other hardware"
    if len(image) != x["size"] or digest(image) != x["sha256"]: return "file damaged or swapped"
    if m["number"] < floor: return "older than the oldest release still allowed"
    return None


def not_now(house, controller, m):
    """What the laptop tool asks about the house before it starts. Returns all reasons to wait. Unknown counts as a reason."""
    g, why = house.get, []
    if g("knob") != "MAINT": why.append("turn the knob to Maintenance")
    if g("parked") is not True: why.append("the house must stand still")
    if g("alarms") != 0: why.append("clear every alarm first")
    if g("latched") != 0: why.append("a leak, smoke or carbon monoxide latch is still set")
    if not (g("battery") or 0) >= .5: why.append("battery under half")
    t = g("t_out")
    if t is None or not -10 <= t <= 32: why.append("too cold or too hot outdoors to risk an hour without heating or cooling")
    if g("person_at_panel") is not True: why.append("somebody must stand at the panel")
    if g("asleep") is not False: why.append("not while anybody sleeps")
    if g("spare_on_hand") is not True: why.append("have the spare controller within reach")
    v = g("versions") or {}; bus = g("bus") or {}
    if set(v) != set(ORDER) or None in v.values(): why.append("a controller does not say which release it runs")
    if "on_trial" not in house: why.append("unknown whether a program is on trial")
    if g("on_trial"): why.append(f"{g('on_trial')} is still on trial: one at a time")
    if any(b < m["bus_oldest"] or m["bus"] < o for b, o in bus.values()) or set(bus) != set(ORDER): why.append("the others would not understand it")
    if controller not in ORDER: why.append("unknown controller")
    elif v:
        before = [c for c in ORDER[:ORDER.index(controller)] if c in m["images"] and (v.get(c) or 0) < m["number"]]
        if before and m["number"] > (v.get(controller) or 0): why.append(f"first {before[0]}")
        if controller == "PNL" and "WTR" in m["images"] and m["number"] > (v.get("PNL") or 0) and not (g("days_since_wtr") or 0) >= REST_DAYS: why.append(f"wait until WTR has run it for {REST_DAYS} days")
    return why


def main(a):
    if a[:1] == ["key"] and len(a) == 2:
        k = Ed25519PrivateKey.generate(); f = Path(a[1])
        if f.exists() or Path(a[1] + ".pub").exists(): sys.exit("file exists already")
        f.touch(mode=0o600); f.write_bytes(k.private_bytes(S.Encoding.PEM, S.PrivateFormat.PKCS8, S.BestAvailableEncryption(input("password for the key: ").encode()))); Path(a[1] + ".pub").write_text(raw(k.public_key()).hex() + "\n"); return
    if a[:1] == ["sign"] and len(a) == 3:
        import getpass
        k = S.load_pem_private_key(Path(a[1]).read_bytes(), getpass.getpass("password for the key: ").encode()); Path(a[2] + ".sig").write_bytes(sign(json.loads(Path(a[2]).read_text()), k)); return
    if a[:1] == ["check"] and len(a) >= 3:
        f = Path(a[1]); m = json.loads(f.read_text()); keys = [bytes.fromhex(Path(p).read_text().strip()) for p in a[2:]]; sig = Path(a[1] + ".sig").read_bytes(); bad = [] if signed_by(m, sig, keys) else ["signature is not from a trusted key"]
        if not m.get("images") or set(m["images"]) - set(ORDER): bad.append("no images, or images for unknown controllers")
        for c, x in m.get("images", {}).items():
            img = f.parent / f"{c}.bin"; r = right_image(m, sig, keys, c, x["hardware"], img.read_bytes() if img.exists() else b""); bad += [f"{c}: {r}"] if r else []
        print("\n".join(bad) or "release is good"); sys.exit(bool(bad))
    sys.exit(__doc__)


if __name__ == "__main__": main(sys.argv[1:])
