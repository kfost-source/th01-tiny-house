# SPDX-License-Identifier: GPL-3.0-or-later
"""Backup and restore of the home server: settings, accounts, screens and history, in one encrypted file that is tried before it counts.
    backup.py make    HOME FOLDER KEYFILE [--stick FOLDER]     nightly; HOME holds what to keep
    backup.py try     FILE KEYFILE                             opens it, checks every file and the history, leaves nothing behind
    backup.py restore FILE KEYFILE EMPTY_FOLDER                the programs must be stopped
The key file holds the password of the backups. It is also on paper in the house, never on the stick."""
import hashlib, io, json, os, re, shutil, sqlite3, sys, tarfile, tempfile, time
from pathlib import Path
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MAGIC, PIECE = b"TH01BACKUP1\n", 1 << 20
SKIP = re.compile(r"(^|/)(home-assistant_v2\.db(-wal|-shm)?|.*\.log(\..*)?|__pycache__|deps|tts|\.cache)(/|$)")
DB = "ha/home-assistant_v2.db"
NAME = re.compile(r"house-(\d{8})-(\d{6})\.bak")


class Sealed(io.RawIOBase):
    """Writes encrypted pieces. Each knows its number and whether it is the last, so that none can be cut off, swapped or left out unseen."""
    def __init__(self, f, secret): self.f, self.salt, self.n, self.buf = f, os.urandom(16), 0, b""; self.key = ChaCha20Poly1305(derive(secret, self.salt)); f.write(MAGIC + self.salt)
    def writable(self): return True
    def write(self, b):
        self.buf += bytes(b)
        while len(self.buf) > PIECE: self.piece(self.buf[:PIECE], 0); self.buf = self.buf[PIECE:]
        return len(b)
    def piece(self, b, last): c = self.key.encrypt(self.n.to_bytes(11, "big") + bytes([last]), b, None); self.f.write(len(c).to_bytes(4, "big") + c); self.n += 1
    def finish(self): self.piece(self.buf, 1)


def sha(f):
    """In pieces: the history can be larger than the memory."""
    with open(f, "rb") as h: return hashlib.file_digest(h, "sha256").hexdigest()
def derive(secret, salt): return Scrypt(salt=salt, length=32, n=2**15, r=8, p=1).derive(secret)
def secret_of(f):
    s = Path(f).read_bytes().strip()
    if len(s) < 16: raise SystemExit("the backup password is shorter than 16 letters")
    return s


def opened(src, secret, dst):
    """Decrypts into the open file dst. Raises ValueError when anything is wrong."""
    with open(src, "rb") as f:
        if f.read(len(MAGIC)) != MAGIC: raise ValueError("not a backup of this house")
        key = ChaCha20Poly1305(derive(secret, f.read(16))); n = 0
        while True:
            size = int.from_bytes(f.read(4), "big"); c = f.read(size)
            if not size or size > PIECE + 16 or len(c) != size: raise ValueError("cut short")
            for last in (0, 1):
                try: dst.write(key.decrypt(n.to_bytes(11, "big") + bytes([last]), c, None)); break
                except InvalidTag: pass
            else: raise ValueError("wrong password, or damaged")
            n += 1
            if last:
                if f.read(1): raise ValueError("something was added")
                return


def copy_db(src, dst):
    """A whole copy of the history while Home Assistant goes on writing."""
    a = sqlite3.connect(f"file:{src}?mode=ro", uri=True, timeout=30); b = sqlite3.connect(dst)
    with b: a.backup(b, pages=2000, sleep=.01)
    b.execute("pragma journal_mode=delete"); a.close(); b.close()


def good_db(f):
    d = sqlite3.connect(f)
    try: return d.execute("pragma integrity_check").fetchone()[0] == "ok"
    except sqlite3.DatabaseError: return False
    finally: d.close()


def unpack(src, secret, folder):
    """Into an empty folder, with every check. Returns the list of files."""
    with tempfile.TemporaryFile(dir=folder) as t:
        opened(src, secret, t); t.seek(0)
        with tarfile.open(fileobj=t) as tar: tar.extractall(folder, filter="tar")
    lst = json.loads((folder / "files.json").read_text())
    for n, h in lst.items():
        if sha(folder / n) != h: raise ValueError(f"{n} is damaged")
    if DB in lst and not good_db(folder / DB): raise ValueError("the history is damaged")
    return lst


def attempt(src, keyfile):
    with tempfile.TemporaryDirectory(dir=Path(src).parent) as t: return len(unpack(src, secret_of(keyfile), Path(t)))


def keep(folder, stamps, days=7, weeks=5, months=12):
    """Which to keep: the last of each of the newest days, weeks and months."""
    out = set()
    for count, by in ((days, "%Y%m%d"), (weeks, "%G%V"), (months, "%Y%m")):
        seen = {}
        for s in sorted(stamps): seen[time.strftime(by, time.strptime(s, "%Y%m%d-%H%M%S"))] = s
        out |= set(sorted(seen.values())[-count:])
    return out


def tidy(folder, spare=""):
    """`spare`: the one that `th01-server back` needs."""
    names = {"-".join(m.groups()): f for f in folder.iterdir() if (m := NAME.fullmatch(f.name))}; stay = keep(folder, names)
    for s, f in names.items():
        if s not in stay and f.name != spare: f.unlink()


def onto(final, stick):
    if not os.path.ismount(stick): raise OSError("not plugged in")
    d = stick / "th01"; d.mkdir(exist_ok=True); p = d / (final.name + ".part"); shutil.copyfile(final, p)
    with open(p, "rb") as h: os.fsync(h.fileno())
    if sha(p) != sha(final): p.unlink(); raise OSError("it gives back something else than was written: replace it")
    os.replace(p, d / final.name); tidy(d)


def mark(folder, name, text): f = folder.parent / name; f.write_text(text + "\n"); f.chmod(0o644)      # outside the locked folder, so that the bridge can see how old it is


def make(home, folder, keyfile, stick=None):
    home, folder = Path(home), Path(folder); folder.mkdir(parents=True, exist_ok=True, mode=0o700); secret = secret_of(keyfile)
    for f in folder.glob("*.part"): f.unlink()                                      # left by a pulled plug
    if shutil.disk_usage(folder).free < 3 * sum(f.stat().st_size for f in home.rglob("*") if f.is_file() and not f.is_symlink() and folder not in f.parents) + 50e6: raise SystemExit("not enough room for a backup")
    final = folder / time.strftime("house-%Y%m%d-%H%M%S.bak"); part = final.with_suffix(".part"); lst = {}
    with tempfile.TemporaryDirectory(dir=folder) as t, open(part, "wb") as raw:
        out = Sealed(raw, secret)
        with tarfile.open(fileobj=out, mode="w|") as tar:
            for f in sorted(home.rglob("*")):
                n = f.relative_to(home).as_posix()
                if f.is_symlink() or not f.is_file() or folder in f.parents or SKIP.search(n): continue
                b = f.read_bytes(); lst[n] = hashlib.sha256(b).hexdigest(); i = tar.gettarinfo(f, n); i.size = len(b); tar.addfile(i, io.BytesIO(b))
            if (home / DB).exists():
                c = Path(t) / "db"; copy_db(home / DB, c); lst[DB] = sha(c); i = tar.gettarinfo(c, DB); s = (home / DB).stat(); i.uid, i.gid, i.mode = s.st_uid, s.st_gid, 0o600
                with open(c, "rb") as h: tar.addfile(i, h)
            b = json.dumps(lst).encode(); i = tarfile.TarInfo("files.json"); i.size = len(b); tar.addfile(i, io.BytesIO(b))
        out.finish(); raw.flush(); os.fsync(raw.fileno())
    count = attempt(part, keyfile); os.replace(part, final); mark(folder, "last-good", final.name); before = folder / "before-update"; tidy(folder, Path(before.read_text().strip()).name if before.exists() else ""); said = f"backup: {count} files, tried"
    if stick:
        try: onto(final, Path(stick)); said += ", also on the stick"; mark(folder, "last-stick", final.name)
        except OSError as e: said += f". NOT on the stick: {e}"                      # the backup on the disk is good all the same
    print(said); return final


def restore(src, keyfile, folder):
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True)
    if any(folder.iterdir()): raise SystemExit("the folder is not empty: move the old one aside first")
    try: n = len(unpack(src, secret_of(keyfile), folder))
    except (ValueError, KeyError, OSError, tarfile.TarError) as e:
        for f in folder.iterdir(): shutil.rmtree(f) if f.is_dir() else f.unlink()
        raise SystemExit(f"not restored: {e}")
    (folder / "files.json").unlink(); print(f"restored: {n} files")


def main(a):
    if a[:1] == ["make"] and len(a) in (4, 6): make(*a[1:4], stick=a[5] if len(a) == 6 else None)
    elif a[:1] == ["try"] and len(a) == 3:
        try: print(f"good: {attempt(a[1], a[2])} files")
        except (ValueError, KeyError, OSError, tarfile.TarError) as e: raise SystemExit(f"NOT GOOD: {e}")
    elif a[:1] == ["restore"] and len(a) == 4: restore(*a[1:])
    else: raise SystemExit(__doc__)


if __name__ == "__main__": main(sys.argv[1:])
