"""pack.py: closed packs, with the known tool age (github.com/FiloSottile/age). Three steps on a runner:
  tool ARCHIVE SHA256 FOLDER   checks age's own published archive and unpacks it
  open IN SHA256 FOLDER        checks IN, opens it into the new FOLDER. The key comes from PACK_KEY, over age's stdin
  play FOLDER OUT COMMAND...   runs COMMAND in FOLDER; needs no key. OUT is closed for the public key PACK_TO
AGE names the program. PACK_MINUTES is the limit for COMMAND.
COMMAND is given no variable that begins with GITHUB_ or ACTIONS_: they lead to public pages and into the next step.
What COMMAND prints goes to said/printed.txt. Shown are only its lines such as "COUNT 12 green 0 red 0 missing"."""
import hashlib, io, os, re, shutil, signal, subprocess, sys, tarfile, time, traceback
LINE = re.compile(rb"COUNT (\d+) green (\d+) red (\d+) missing\r?")
def sha(path):
    with open(path, "rb") as f: return hashlib.file_digest(f, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hashlib.sha256(f.read()).hexdigest()
def same(path, want):
    if not re.fullmatch("[0-9a-f]{64}", want) or sha(path) != want: sys.exit("RED  the sum is another one, nothing was opened")
def unpack(src, want, folder):
    key = os.environ.pop("PACK_KEY", ""); same(src, want)
    if not key: sys.exit("RED  there is no key")
    r = subprocess.run([os.path.abspath(os.environ["AGE"]), "-d", "-i", "-", "-o", src + ".tar", src], input=key.encode() + b"\n", capture_output=True)
    if r.returncode: sys.exit("RED  the pack can't be opened")
    os.makedirs(folder)
    with tarfile.open(src + ".tar") as t: t.extractall(folder, **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
    os.remove(src + ".tar")
def close(folder, out):
    """Everything in folder, closed for PACK_TO. A file that can't be read is left out and named"""
    b, left = io.BytesIO(), []
    with tarfile.open(fileobj=b, mode="w:xz") as t:
        def put(name, data): i = tarfile.TarInfo(name); i.size = len(data); i.mtime = int(time.time()); t.addfile(i, io.BytesIO(data))
        for top, _, names in os.walk(folder):
            for n in sorted(names):
                p = os.path.join(top, n); name = os.path.relpath(p, folder).replace(os.sep, "/")
                try:
                    if os.path.islink(p) or not os.path.isfile(p): raise OSError("not a plain file")
                    with open(p, "rb") as f: data = f.read()
                except OSError as e: left.append("%s: %s" % (name, e)); continue
                put(name, data)
        put("left-out.txt", "\n".join(left).encode("utf-8", "replace"))
    r = subprocess.run([os.path.abspath(os.environ["AGE"]), "-r", os.environ["PACK_TO"], "-o", out + ".part"], input=b.getvalue(), capture_output=True)
    if r.returncode or not os.path.getsize(out + ".part"): sys.exit("RED  the results couldn't be closed, nothing goes up")
    os.replace(out + ".part", out)
def end(p):
    """COMMAND and what it left behind"""
    if os.name == "nt": subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
    else:
        try: os.killpg(p.pid, signal.SIGKILL)
        except OSError: pass
def play(folder, out, command):
    said = os.path.join(folder, "said"); os.makedirs(said, exist_ok=True); note = open(os.path.join(said, "end.txt"), "w", encoding="utf-8"); good, p = False, None
    bare = {k: v for k, v in os.environ.items() if not k.upper().startswith(("GITHUB_", "ACTIONS_"))}
    try:
        with open(os.path.join(said, "sums.txt"), "w", encoding="utf-8") as f:
            for top, dirs, names in os.walk(folder):
                if top == folder: dirs.remove("said")
                for n in sorted(names): f.write("%s  %s\n" % (sha(os.path.join(top, n)), os.path.relpath(os.path.join(top, n), folder).replace(os.sep, "/")))
        with open(os.path.join(said, "printed.txt"), "wb") as f:
            p = subprocess.Popen(command, cwd=folder, env=bare, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT, start_new_session=os.name != "nt")
            try: code = p.wait(float(os.environ["PACK_MINUTES"]) * 60)
            except subprocess.TimeoutExpired: code = "the time limit"
            end(p); p.wait()
        note.write("COMMAND ended with %s\n" % code)
        with open(os.path.join(said, "printed.txt"), "rb") as f: lines = [m for m in map(LINE.fullmatch, f.read().split(b"\n")) if m]
        for m in lines: print(m[0].decode().strip())
        good = code == 0 and bool(lines) and all(int(m[1]) and not int(m[2]) and not int(m[3]) for m in lines)
    except (Exception, KeyboardInterrupt):
        good = False; traceback.print_exc(file=note)
        if p: end(p)
    note.close(); close(said, out); print("GREEN" if good else "RED"); return 0 if good else 1
if __name__ == "__main__":
    a = sys.argv[1:]
    try:
        if len(a) == 4 and a[0] == "tool": same(a[1], a[2]); shutil.unpack_archive(a[1], a[3])
        elif len(a) == 4 and a[0] == "open": unpack(*a[1:])
        elif len(a) > 3 and a[0] == "play": sys.exit(play(os.path.abspath(a[1]), os.path.abspath(a[2]), a[3:]))
        else: sys.exit(__doc__)
    except (Exception, KeyboardInterrupt) as e: sys.exit("RED  " + type(e).__name__)
