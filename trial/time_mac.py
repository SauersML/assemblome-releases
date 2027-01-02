"""time_mac.py PROGRAM : how long a Mac takes for the published program, and where the time goes. Every home is new and empty, the key is invented, its address is a closed port of this machine.
Prints numbers, and for the slow command what macOS's own "sample" saw and which child programs there were. Uses no keychain and no service, and asks no permission."""
import ctypes, json, os, platform, shutil, statistics, subprocess as sp, sys, threading, time
P = os.path.realpath(sys.argv[1]); top = "/private/tmp/timing"; N = int(os.environ.get("ROUNDS", "10")); os.makedirs(top)
made = 0
def place(*a):
    d = os.path.join(top, *a); os.makedirs(d, exist_ok=True); return d
home = place("home")
bare = {"PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "HOME": home, "USER": "nobody-here", "LOGNAME": "nobody-here"}
keyed = dict(bare, ANTHROPIC_API_KEY="not-a-key-only-invented", ANTHROPIC_BASE_URL="http://127.0.0.1:9")
def say(*a): print(*a, flush=True)
def once(args, cwd, env=bare, program=None, most=60):
    t = time.monotonic()
    try: r = sp.run([program or P, *args], cwd=cwd, env=env, stdin=sp.DEVNULL, capture_output=True, timeout=most); end, out, err = r.returncode, r.stdout, r.stderr
    except sp.TimeoutExpired: end, out, err = "late", b"", b""
    return (time.monotonic() - t) * 1000, end, out, err
def row(name, got):
    ms = [round(g[0]) for g in got]
    say("%-44s ms %s | median %d | ends %s | bytes %s" % (name, ms, statistics.median(ms), sorted({str(g[1]) for g in got}), sorted({len(g[2]) for g in got})[:3]))
def why(name, got):   # what it said when it didn't go well, once
    bad = [g for g in got if g[1] != 0]
    if bad: say("    said:", (bad[0][3] or bad[0][2]).decode("utf-8", "replace").replace(top, "TOP").replace("\n", " / ")[:400])

say("macOS", platform.mac_ver()[0], platform.machine(), "cpus", os.cpu_count(), "rounds", N)
c = ctypes.CDLL(None); g = []
for _ in range(3):
    t = time.monotonic(); [c.usleep(25000) for _ in range(80)]; g.append(round((time.monotonic() - t) * 1000))
say("80 times usleep(25000), ms, 2000 would be exact:", g)

w = place("w0")
g = [once(["--version"], w) for _ in range(N)]; row("--version, the first one is the very first", g); why("", g)
first, again = [], []
for i in range(N):
    q = os.path.join(place("copies"), "p%d" % i); shutil.copyfile(P, q); os.chmod(q, 0o755)
    first.append(once(["--version"], w, program=q)); again.append(once(["--version"], w, program=q))
row("--version of a fresh copy, first call", first); row("--version of a fresh copy, second call", again)

g = [once(["--data", place("e%d" % i) + "/data", "settings"], w) for i in range(N)]; row("settings, no home yet", g); why("", g)
g = [once(["--data", place("d%d" % i) + "/data", "doctor"], w) for i in range(N)]; row("doctor, no home yet", g); why("", g)

# A home where somebody lives: begun once, then asleep, then awake.
W = place("lived"); D = W + "/data"; json.dump({"name": "Heron", "agent": {}}, open(W + "/heron.json", "w"))
def wake():
    h = sp.Popen([P, "--data", D, "--recipe=heron.json"], cwd=W, env=keyed, stdin=sp.PIPE, stdout=open(W + "/said.txt", "ab"), stderr=sp.STDOUT); t = time.monotonic()
    while time.monotonic() - t < 30 and h.poll() is None:
        if os.path.exists(D + "/ipc.sock"): break
        time.sleep(0.05)
    say("the house: awake after %d ms, its end so far %s" % ((time.monotonic() - t) * 1000, h.poll())); time.sleep(3); return h
def sleep(h):
    try: h.stdin.write(b"/quit\n"); h.stdin.flush(); h.stdin.close()
    except OSError: pass
    try: say("the house went to sleep with", h.wait(30))
    except sp.TimeoutExpired: h.kill(); say("the house had to be ended,", h.wait())
forms = {"settings": ["--data", D, "settings"], "settings as before a restart": ["--data", D, "--kept", "--asks", "settings"], "status": ["--data", D, "status"], "doctor": ["--data", D, "doctor"]}
def rounds(state, n):
    got = {k: [] for k in forms}
    for _ in range(n):
        for k, a in forms.items(): got[k].append(once(a, D))   # by turns
    for k in forms: row("%s: %s" % (state, k), got[k]); why("", got[k])
sleep(wake()); rounds("asleep", N)
h = wake(); rounds("awake", N)

# Where the time goes: twice, beside an awake house.
def below(pid, seen, stop):
    t0 = time.monotonic()
    while not stop.is_set():
        o = sp.run(["/bin/ps", "-axo", "pid=,ppid=,comm="], capture_output=True, text=True).stdout.splitlines(); kids = {}; name = {}
        for l in o:
            f = l.split(None, 2)
            if len(f) == 3: kids.setdefault(int(f[1]), []).append(int(f[0])); name[int(f[0])] = f[2]
        todo = list(kids.get(pid, []))
        while todo:
            x = todo.pop(); ms = round((time.monotonic() - t0) * 1000); seen.setdefault((x, name[x]), [ms, ms])[1] = ms; todo += kids.get(x, [])
for k in ("settings", "settings as before a restart"):
    f = top + "/sample.txt"; t = time.monotonic(); p = sp.Popen([P, *forms[k]], cwd=D, env=bare, stdin=sp.DEVNULL, stdout=sp.DEVNULL, stderr=sp.DEVNULL); seen, stop = {}, threading.Event()
    th = threading.Thread(target=below, args=(p.pid, seen, stop)); th.start()
    r = sp.run(["/usr/bin/sample", str(p.pid), "20", "5", "-mayDie", "-file", f], capture_output=True, text=True)
    try: p.wait(60)
    except sp.TimeoutExpired: p.kill(); p.wait()
    ms = round((time.monotonic() - t) * 1000); stop.set(); th.join()
    say("== %s, awake, with sample beside it: %d ms, ended %s, sample ended %s" % (k, ms, p.returncode, r.returncode)); say("child programs, first and last seen after ms:", [(n.split("/")[-1], *v) for (_, n), v in seen.items()] or "none")
    if os.path.exists(f):
        L = open(f, errors="replace").read().splitlines()
        a = next((i for i, l in enumerate(L) if l.startswith("Call graph")), 0); z = next((i for i, l in enumerate(L) if l.startswith("Sort by top of stack")), len(L)); e = next((i for i, l in enumerate(L) if l.startswith("Binary Images")), len(L))
        say("\n".join(l[:160] for l in L[a:z][:60])); say("\n".join(l[:160] for l in L[z:e][:25])); os.unlink(f)
    else: say("sample said:", (r.stderr or r.stdout)[:300])

# The ten commands that one story types in a row, each on its own.
ten = ["settings modules.webui.basicAuth", "settings mcpServers.auk.env", "settings mcpServers.reed.env", "settings --nobody", "auth set nobody", "mcp env reed", "mcp add reed", "import check work", "update", "no such thing"]
got = {x: [] for x in ten}
for _ in range(3):
    for x in ten: got[x].append(once(["--data", "data", *x.split()], W))
for x in ten: row("awake: " + x, got[x])
sleep(h); say("DONE")
