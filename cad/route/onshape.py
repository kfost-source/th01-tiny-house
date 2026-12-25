# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Upload the STEP file to a public Onshape document and read back what Onshape made of it, for the match check.

NOT YET RUN AGAINST ONSHAPE: there is no login on this computer. Written from the public API guide (onshape-public.github.io/docs, read 2026-12-24);
the guide does not show the answers of a STEP import or of FeatureScript, so expect small corrections at the first run.
Needs an API key pair in the environment variables ONSHAPE_ACCESS_KEY and ONSHAPE_SECRET_KEY. Keys never go into a file of this project.
The whole model costs about 13 calls of the 2,500 a year, no matter how many parts it has. cad/onshape/calls.json counts them.
"""
import json, math, os, re, subprocess, time
from pathlib import Path
BASE = "https://cad.onshape.com/api"
SCRIPT = """function(context is Context, queries) {
  const s = function(x) { const v = x / millimeter; const w = floor(v); return toString(w) ~ "+" ~ toString(round((v - w) * 1e6)); };
  const p = function(q) { return s(q[0]) ~ "," ~ s(q[1]) ~ "," ~ s(q[2]); };
  var out = [];
  for (var b in evaluateQuery(context, qBodyType(qEverything(EntityType.BODY), BodyType.SOLID))) {
    const x = evBox3d(context, { "topology" : b, "tight" : true });
    var t = "TH01BODY|" ~ p(evApproximateCentroid(context, { "entities" : b })) ~ "|" ~ toString(evVolume(context, { "entities" : b }) / millimeter ^ 3) ~ "|" ~ p(x.minCorner) ~ "|" ~ p(x.maxCorner) ~ "|";
    for (var v in evaluateQuery(context, qOwnedByBody(b, EntityType.VERTEX))) { t = t ~ p(evVertexPoint(context, { "vertex" : v })) ~ ";"; }
    t = t ~ "|";
    const e = qOwnedByBody(b, EntityType.EDGE);
    for (var c in evaluateQuery(context, qUnion([qGeometry(e, GeometryType.CIRCLE), qGeometry(e, GeometryType.ARC)]))) { t = t ~ p(evCurveDefinition(context, { "edge" : c }).coordSystem.origin) ~ ";"; }
    out = append(out, t ~ "|END");
  }
  return out;
}"""


def strings(x):
    """Every text inside an answer, however it is nested."""
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for v in x.values(): yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)


def bodies(answer):
    num = lambda t: float(t.split("+")[0]) + float(t.split("+")[1]) * 1e-6; pt = lambda t: [num(c) for c in t.split(",")]; pts = lambda t: [pt(q) for q in t.split(";") if q]; out = []
    for t in strings(answer):
        m = re.fullmatch(r"TH01BODY\|(.*?)\|(.*?)\|(.*?)\|(.*?)\|(.*?)\|(.*?)\|END", t)
        if m: out.append(dict(near=pt(m[1]), size=float(m[2]), box=pt(m[3]) + pt(m[4]), corners=pts(m[5]), centers=pts(m[6])))
    return out


def join(job_id, parts, mass, fs):
    """Names from the parts list, volume and center from the mass answer (meters), box and points from FeatureScript; bodies are paired by center and volume."""
    B = bodies(fs); M = mass["bodies"]; out = []; left = list(range(len(B)))
    for q in parts:
        m = M[q["partId"]]; c = [1000 * x for x in m["centroid"][:3]]
        if not left: raise SystemExit("Onshape: more parts than measured bodies")
        k = min(left, key=lambda i: math.dist(c, B[i]["near"]) + 100 * abs(B[i]["size"] / (m["volume"][0] * 1e9) - 1)); left.remove(k); b = B[k]
        if math.dist(c, b["near"]) > 1: raise SystemExit(f"Onshape: no measured body for {q['name']}")
        out.append(dict(name=q["name"], volume=m["volume"][0] * 1e9, cg=c, box=b["box"], solids=1, closed=q.get("bodyType", "solid") == "solid", corners=b["corners"], centers=b["centers"]))
    if left: raise SystemExit("Onshape: measured bodies without a part")
    return dict(tool="Onshape", job=job_id, parts=out)


def released(tag, yes):
    """Nothing goes to Onshape before version 1.0.0 is tagged and the owner has said yes to that very tag (DEC-051): what is public there cannot be taken back."""
    m = re.fullmatch(r"v(\d+)\.\d+\.\d+", tag or "")
    return bool(m) and int(m[1]) >= 1 and yes == tag


def tag_here():
    r = subprocess.run(["git", "describe", "--tags", "--exact-match"], cwd=Path(__file__).parent, capture_output=True, text=True); return r.stdout.strip()


class Client:
    def __init__(self, ledger):
        import requests
        k = [os.environ.get(n) for n in ("ONSHAPE_ACCESS_KEY", "ONSHAPE_SECRET_KEY")]
        if not all(k): raise SystemExit("Onshape: MISSING the API key pair. Set ONSHAPE_ACCESS_KEY and ONSHAPE_SECRET_KEY (made at cad.onshape.com, My account, API keys, by the owner). Nothing was uploaded.")
        if not released(tag_here(), os.environ.get("TH01_ONSHAPE_YES")): raise SystemExit("Onshape: NOT BEFORE VERSION 1.0.0 (DEC-051). This must be a checkout of the release tag, and TH01_ONSHAPE_YES must hold that tag, set after the owner's yes. Nothing was uploaded.")
        self.s = requests.Session(); self.s.auth = tuple(k); self.s.headers["Accept"] = "application/json;charset=UTF-8; qs=0.09"; self.ledger = ledger

    def __call__(self, method, path, **k):
        r = self.s.request(method, BASE + path, timeout=300, **k); year = time.strftime("%Y"); n = json.loads(self.ledger.read_text()) if self.ledger.exists() else {}
        if r.status_code < 400: n[year] = n.get(year, 0) + 1; self.ledger.write_text(json.dumps(n) + "\n")
        if not r.ok: raise SystemExit(f"Onshape: {method} {path} answered {r.status_code}: {r.text[:300]}")
        return r.json()


def run(job, step, folder, client=None):
    folder.mkdir(parents=True, exist_ok=True); call = client or Client(folder / "calls.json"); f = folder / f"{job['model']}.json"; doc = json.loads(f.read_text()) if f.exists() else None
    if not doc:
        r = call("POST", "/v10/documents", json=dict(name=f"TH-01 {job['model']}", isPublic=True)); doc = dict(did=r["id"], wid=r["defaultWorkspace"]["id"]); f.write_text(json.dumps(doc) + "\n")
    d = f"/d/{doc['did']}/w/{doc['wid']}"; name = f"{job['model']}-{job['id']}.step"
    with open(step, "rb") as fh: t = call("POST", f"/v6/translations{d}", data=dict(formatName="", flattenAssemblies="true", translate="true", yAxisIsUp="false"), files=dict(file=(name, fh, "application/octet-stream")))
    wait = 4
    while t["requestState"] == "ACTIVE": time.sleep(wait); wait = min(wait * 2, 120); t = call("GET", f"/v9/translations/{t['id']}")
    if t["requestState"] != "DONE" or not t.get("resultElementIds"): raise SystemExit(f"Onshape: import {t['requestState']}: {t.get('failureReason')}, elements {t.get('resultElementIds')}")
    if len(t["resultElementIds"]) != 1: raise SystemExit("Onshape: expected one Part Studio")
    e = t["resultElementIds"][0]; parts = call("GET", f"/v6/parts{d}/e/{e}"); mass = call("GET", f"/v6/partstudios{d}/e/{e}/massproperties", params=dict(massAsGroup="false")); fs = call("POST", f"/v6/partstudios{d}/e/{e}/featurescript", json=dict(script=SCRIPT, queries=[]))
    names = {x["id"]: x["name"] for x in call("GET", f"/v6/documents{d}/elements")}; mark = re.search(r"-([0-9a-f]{16})", names.get(e, "")); leg = join(mark[1] if mark else None, parts, mass, fs); (folder / f"{job['model']}-measured.json").write_text(json.dumps(leg, indent=1) + "\n", encoding="utf-8", newline="\n"); return leg
