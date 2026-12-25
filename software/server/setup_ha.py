# SPDX-License-Identifier: GPL-3.0-or-later
"""First start of Home Assistant without clicking: makes the owner's account, two everyday accounts for the residents, and joins the message broker.
    python3 setup_ha.py URL BROKER_PASSWORD_FILE      asks for names and passwords, or takes them as one JSON object from standard input with --json
The residents' accounts are ordinary ones: they see the screens and may ask for a mode, but cannot change the server. Nothing is written down here."""
import asyncio, getpass, json, sys
from pathlib import Path
import aiohttp


async def run(url, broker, people, port=1883):
    base = url.rstrip("/"); me = base + "/"; own = people["owner"]
    async with aiohttp.ClientSession(connector=aiohttp.TCPConnector(ssl=False)) as s:      # this same computer, whose certificate we made ourselves
        async def post(path, body=None, form=None, token=None):
            async with s.post(base + path, json=body, data=form, headers={"Authorization": f"Bearer {token}"} if token else {}) as r:
                if r.status >= 300: raise SystemExit(f"{path}: {r.status} {(await r.text())[:300]}")
                return await r.json()
        code = (await post("/api/onboarding/users", {"client_id": me, "name": own["name"], "username": own["username"], "password": own["password"], "language": "en"}))["auth_code"]
        token = (await post("/auth/token", form={"client_id": me, "grant_type": "authorization_code", "code": code}))["access_token"]
        await post("/api/onboarding/core_config", {}, token=token); await post("/api/onboarding/analytics", {}, token=token); await post("/api/onboarding/integration", {"client_id": me, "redirect_uri": me}, token=token)
        flow = await post("/api/config/config_entries/flow", {"handler": "mqtt"}, token=token)
        other = {x["name"]: x.get("default", x.get("description", {}).get("suggested_value")) for q in flow["data_schema"] if q["name"] == "other_settings" for x in q.get("schema", []) if x.get("required")} | {"set_client_cert": False, "set_ca_cert": "off"}      # no certificates needed inside one computer
        done = await post(f"/api/config/config_entries/flow/{flow['flow_id']}", {"broker": "127.0.0.1", "port": port, "username": "app", "password": broker, "other_settings": other}, token=token)
        if done.get("type") != "create_entry": raise SystemExit(f"message broker: {done.get('errors') or done}")
        ws = await s.ws_connect(base.replace("http", "ws", 1) + "/api/websocket"); await ws.receive_json(); await ws.send_json({"type": "auth", "access_token": token}); assert (await ws.receive_json())["type"] == "auth_ok"; n = 0
        async def call(**m):
            nonlocal n
            n += 1; await ws.send_json({"id": n, **m}); r = await ws.receive_json()
            if not r.get("success"): raise SystemExit(f"{m['type']}: {r.get('error')}")
            return r["result"]
        for p in people["residents"]:
            u = (await call(type="config/auth/create", name=p["name"], group_ids=["system-users"], local_only=False))["user"]; await call(type="config/auth_provider/homeassistant/create", user_id=u["id"], username=p["username"], password=p["password"])
            await call(type="person/create", name=p["name"], user_id=u["id"], device_trackers=[])
        await call(type="frontend/set_system_data", key="core", value={"default_panel": "house-screens"})      # our screens are the first page for everybody
        kept = {"mqtt", "backup", "person", "sun", "zone"}; off = {"analytics", "marketplace"}; gone = {}
        for _ in range(40):                                   # the first start adds weather, radio, speech, usage reports and a shop for foreign programs a moment later; all call companies outside
            for e in await call(type="config_entries/get"):
                if e["domain"] in off:                        # part of the program itself: removed, they would be back at the next start, so they are switched off
                    if not e["disabled_by"]: await call(type="config_entries/disable", entry_id=e["entry_id"], disabled_by="user")
                    gone[e["domain"]] = "switched off"
                elif e["domain"] not in kept:
                    async with s.delete(f"{base}/api/config/config_entries/entry/{e['entry_id']}", headers={"Authorization": f"Bearer {token}"}) as r: gone[e["domain"]] = "removed" if r.status < 300 else "NOT removed"
            if off <= set(gone): break
            await asyncio.sleep(1)
        else: print("NOT switched off, look at Settings, Devices and services:", ", ".join(off - set(gone)))
        print("; ".join(f"{k} {v}" for k, v in gone.items()))
        await ws.close()
    print("accounts made, message broker joined. Home Assistant must start once more now: some automations could not start before the broker was joined")


def ask(what): p = {"name": input(f"{what}, name to show: "), "username": input("login name: "), "password": getpass.getpass("password, 12 letters or more: ")}; return p


def main(a):
    if "--json" in a: a.remove("--json"); people = json.load(sys.stdin)
    else: people = {"owner": ask("Owner account, for settings only"), "residents": [ask("First resident"), ask("Second resident")]}
    if any(len(p["password"]) < 12 for p in [people["owner"], *people["residents"]]): raise SystemExit("a password is shorter than 12 letters")
    asyncio.run(run(a[0], Path(a[1]).read_text().strip(), people, int(a[2]) if len(a) > 2 else 1883))


if __name__ == "__main__": main(sys.argv[1:])
