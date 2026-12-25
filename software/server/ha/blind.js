// SPDX-License-Identifier: GPL-3.0-or-later
// A screen that has lost the server keeps its last numbers. This covers them, so that nobody believes an old "all normal".
const cover = document.createElement("div");
cover.id = "th01-blind";
cover.style.cssText = "position:fixed;inset:0;z-index:2147483647;background:#111;color:#fff;font:28px/1.5 system-ui,sans-serif;display:none;align-items:center;justify-content:center;text-align:center;padding:2em";
cover.textContent = "This screen has lost the server. Believe the panel by the door, not this screen. The house works without it.";
const blind = (on) => { if (!cover.isConnected) document.body.append(cover); cover.style.display = on ? "flex" : "none"; };
const within = (promise, ms) => Promise.race([promise.then(() => true, () => false), new Promise((r) => setTimeout(() => r(false), ms))]);
let conn;
async function look() {
  if (!conn && window.hassConnection) window.hassConnection.then((c) => { if (!conn) { conn = c.conn; conn.addEventListener("disconnected", () => blind(true)); } }, () => {});
  blind(!(conn ? conn.connected && (await within(conn.ping(), 5000)) : await within(window.hassConnection || new Promise(() => {}), 10000)));
  setTimeout(look, 5000);
}
look();
