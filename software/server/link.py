# SPDX-License-Identifier: GPL-3.0-or-later
"""The serial line between the gateway on the control bus and the home server. One JSON object a line, with a check sum, for example  {"mode":"HOME"}*1a2b3c4d
Both ends use this file. Whatever arrives damaged, too long or half is thrown away in silence; the next line comes a second later."""
import json, os, zlib
FROM_HOUSE, FROM_SERVER = 8192, 200                    # longest line in each direction, bytes


def pack(obj):
    b = json.dumps(obj, separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode(); return b + b"*%08x\n" % zlib.crc32(b)


def unpack(line):
    """The object, or None."""
    body, star, check = line.rstrip(b"\r\n").rpartition(b"*")
    try:
        if not star or check != b"%08x" % zlib.crc32(body): return None
        obj = json.loads(body, parse_constant=lambda x: None)
    except (ValueError, RecursionError): return None
    return obj if isinstance(obj, dict) else None


class Lines:
    """Cuts a stream into lines without ever keeping more than one longest line."""
    def __init__(self, longest): self.longest, self.buf, self.skip = longest, b"", False
    def feed(self, data):
        out = []
        for part in data.splitlines(keepends=True) if b"\r" not in data else data.replace(b"\r", b"").splitlines(keepends=True):
            if not part.endswith(b"\n"): self.buf += part
            else:
                line = self.buf + part; self.buf = b""
                if self.skip: self.skip = False
                elif len(line) <= self.longest: out.append(line)
            if len(self.buf) > self.longest: self.buf = b""; self.skip = True
        return out


class Door:
    """The gateway's side. Reads what the server sends, passes one of three words and the forecast at most, and never waits for the server: what does not fit in the wire's buffer is dropped."""
    def __init__(self, gate, words, weather=lambda now, m: False): self.gate, self.words, self.weather, self.lines, self.dropped, self.wish = gate, words, weather, Lines(FROM_SERVER), 0, False
    def heard(self, now, data, knob):
        """What to put on the bus, or None. `knob` is what the panel reports; not known counts as not AUTO. A wish that comes while the knob is not on AUTO is thrown away: kept, it would change the house days later, when somebody turns the knob back."""
        got = None
        if knob not in ("AUTO", None) and self.wish: self.gate.last = "HOME"; got = "HOME"          # a hand on the knob ends an old wish too: back on AUTO the house starts at Home
        for line in self.lines.feed(data):
            m = unpack(line)
            if m is None or self.weather(now, m): continue                         # a forecast counts with the knob on any mode; `weather.words(now)` has it for the bus
            if knob == "AUTO": got = self.gate(now, m) or got; self.wish |= got is not None
        return {"server_ask": got} if got in self.words else None
    def tell(self, fd, status):
        line = pack(status)
        try:
            if os.write(fd, line) != len(line): self.dropped += 1
        except OSError: self.dropped += 1
