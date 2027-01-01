"""sealed.py: a pack that only who has the key can open.
  seal IN OUT             IN is a file or a folder. OUT is closed
  open IN FOLDER          what was in it lies in FOLDER after that
  play IN OUT COMMAND...  opens IN into a new folder and runs COMMAND there, without the key. What it prints and what it
                          leaves in the folder "said" goes into OUT, closed. Of what it prints only lines such as
                          "COUNT 12 green" are shown. Ends the way COMMAND did
The key is in the variable PACK_KEY, or in the file that PACK_KEY_FILE names, and never on a command line.
In a closed pack: a word, 32 bytes that say whether anything was changed, and what "openssl enc" made of a tar.xz"""
import hashlib, hmac, io, os, re, shutil, subprocess, sys, tarfile, tempfile
WORD, TURNS = b"SEALED1\n", 600000
def key():
    k = os.environ.pop("PACK_KEY", "")
    f = os.environ.pop("PACK_KEY_FILE", "")
    if not k and f: k = open(f).read()
    k = k.strip()
    if len(k) < 43: sys.exit("there is no key")
    return k
def tool():
    for p in (shutil.which("openssl"), r"C:\Program Files\Git\usr\bin\openssl.exe", r"C:\Program Files\Git\mingw64\bin\openssl.exe"):
        if p and os.path.exists(p): return p
    sys.exit("there is no openssl")
def ssl(k, data, *way):
    r = subprocess.run([tool(), "enc", *way, "-aes-256-cbc", "-md", "sha256", "-pbkdf2", "-iter", str(TURNS), "-salt", "-pass", "env:PACK_PASS"], input=data, capture_output=True, env=dict(os.environ, PACK_PASS=k))
    if r.returncode: sys.exit("openssl ended with %d" % r.returncode)
    return r.stdout
def mark(k, data): return hmac.new(hashlib.pbkdf2_hmac("sha256", k.encode(), b"sealed: changed?", TURNS), data, "sha256").digest()
def seal(k, src, out):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode="w:xz") as t:
        for n in sorted(os.listdir(src)) if os.path.isdir(src) else [""]: t.add(os.path.join(src, n) if n else src, n or os.path.basename(src))
    data = ssl(k, b.getvalue())
    with open(out, "wb") as f: f.write(WORD + mark(k, data) + data)
def unseal(k, src, folder):
    s = open(src, "rb").read(); n = len(WORD); data = s[n + 32:]
    if s[:n] != WORD or not hmac.compare_digest(s[n:n + 32], mark(k, data)): sys.exit("this pack isn't closed with this key, or it was changed")
    with tarfile.open(fileobj=io.BytesIO(ssl(k, data, "-d")), mode="r:xz") as t:
        t.extractall(folder, **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))     # it is ours, see mark
def play(k, src, out, command):
    top = tempfile.mkdtemp(prefix="p-"); unseal(k, src, top); said = os.path.join(top, "said"); os.makedirs(said, exist_ok=True); code = 1
    try:
        with open(os.path.join(said, "printed.txt"), "wb") as f:
            p = subprocess.Popen(command, cwd=top, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            for l in p.stdout:
                f.write(l)
                if re.fullmatch(rb"COUNT( \d+ (green|red|suites|missing))+\r?\n", l): print(l.decode().strip(), flush=True)
            code = p.wait()
    finally:
        seal(k, said, out); shutil.rmtree(top, ignore_errors=True)
    return code
if __name__ == "__main__":
    a = sys.argv[1:]; k = key()
    if len(a) == 3 and a[0] == "seal": seal(k, a[1], a[2])
    elif len(a) == 3 and a[0] == "open": unseal(k, a[1], a[2])
    elif len(a) > 3 and a[0] == "play": sys.exit(play(k, a[1], a[2], a[3:]))
    else: sys.exit(__doc__)
