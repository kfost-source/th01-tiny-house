# SPDX-License-Identifier: GPL-3.0-or-later
"""Runs inside one machine of the simulated network. `serve` answers on many ports, `probe` tries to reach others and prints what it got."""
import asyncio, json, resource, socket, subprocess, sys
TCP = [22, 53, 80, 443, 554, 1883, 1884, 3389, 5353, 8080, 8123, 8883, 9000, 47808]
HAS6 = __import__("os").path.exists("/proc/net/if_inet6")
FAMILIES = ((socket.AF_INET, "0.0.0.0"), (socket.AF_INET6, "::"))[:1 + HAS6]
UDP = [53, 67, 123, 161, 1900, 5353, 41641, 47808, 51820]


async def serve(name):
    async def tcp(r, w): w.write(name.encode()); await w.drain(); w.close()
    class Udp(asyncio.DatagramProtocol):
        def connection_made(self, t): self.t = t
        def datagram_received(self, d, a): self.t.sendto(name.encode(), a)
    loop = asyncio.get_running_loop()
    skip = [int(x) for x in sys.argv[3].split(",") if x] if len(sys.argv) > 3 else []
    for p in TCP:
        if p in skip: continue
        for fam, host in FAMILIES: await asyncio.start_server(tcp, host, p, family=fam, reuse_address=True)
    mine = [(i["family"] == "inet6", i["local"], d["ifindex"]) for d in json.loads(subprocess.run(["ip", "-j", "addr"], capture_output=True, text=True).stdout) for i in d["addr_info"]]
    for six, host, dev in mine:                                # one socket for each address, so that an answer leaves from the address that was asked
        for p in UDP:
            s = socket.socket(socket.AF_INET6 if six else socket.AF_INET, socket.SOCK_DGRAM); s.bind((host, p, 0, dev) if six else (host, p)); s.setblocking(False)
            await loop.create_datagram_endpoint(Udp, sock=s)
    print("ready", flush=True); await asyncio.Event().wait()


async def probe(targets, wait):
    """A refusal counts as reached: a packet that is refused has arrived. Only silence counts as blocked."""
    loop = asyncio.get_running_loop(); gate = asyncio.Semaphore(400)
    async def one(t):
        proto, host, port = t; fam = socket.AF_INET6 if ":" in host else socket.AF_INET
        async with gate:
            s = socket.socket(fam, socket.SOCK_STREAM if proto == "tcp" else socket.SOCK_DGRAM); s.setblocking(False)
            try:
                addr = socket.getaddrinfo(host, port, fam, s.type)[0][4]
                await asyncio.wait_for(loop.sock_connect(s, addr), wait)
                if proto == "tcp": return True
                for _ in range(3):                             # a lost packet on a busy computer must not look like a shut door
                    await loop.sock_sendall(s, b"?")
                    try: await asyncio.wait_for(loop.sock_recv(s, 99), wait / 3); return True
                    except asyncio.TimeoutError: pass
                return False
            except ConnectionRefusedError: return True
            except (OSError, asyncio.TimeoutError): return False
            finally: s.close()
    return await asyncio.gather(*(one(t) for t in targets))


if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_NOFILE, (4096, resource.getrlimit(resource.RLIMIT_NOFILE)[1]))
    if sys.argv[1] == "serve": asyncio.run(serve(sys.argv[2]))
    else: print(json.dumps(asyncio.run(probe(json.load(sys.stdin), float(sys.argv[2])))))
