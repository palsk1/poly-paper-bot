"""The listening boxes keep themselves up to date (Jan, 3 Dec: "Can't I just restart via ntfy" -> "Build it").

For the paper boxes only (combo listener `quoter`, speed check `speedcheck`). Listen only: no key, no orders,
no phone channel. The real-money bots have their own, stricter helper: live/autoupdate.py.

Every 10 minutes (a systemd timer):
  1. Look at GitHub's main branch (a light fetch of the newest commit only, so the big history never slows it).
  2. Nothing new under quoter/? Do nothing. No restart.
  3. New listener code? Test it FIRST in a side folder (its own selftest, offline). Fails -> keep the old code
     running and don't try that same code again.
  4. Passes -> switch to it, restart the services that are switched on, wait 90 seconds. A service that is not
     running fine after that -> go back to the old code and restart again.

It also takes the `git pull` out of the services' start (a small systemd drop-in), because that pull is what
left the boxes silent on 28 Nov and 1-2 Dec. A service now always starts at once on the code it has.

    python3 quoter/autoupdate.py run        what the timer runs
    python3 quoter/autoupdate.py install    one time, by Jan (quoter/autoupdate_setup.sh does it)
    python3 quoter/autoupdate.py status     what happened last
    python3 quoter/autoupdate.py selftest   offline test with a fake GitHub and fake services
"""
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_DIR = os.path.dirname(HERE)
WATCH = ["quoter"]                       # only this folder restarts a listener
SERVICES = {"quoter": "quoter/quoter.py", "speedcheck": "quoter/speedcheck.py",
            "copywatch": "quoter/copywatch.py", "asker": "quoter/asker.py"}   # service -> its program
WAIT_S = 90
PY = sys.executable
STATE = os.path.expanduser("~/.quoter-update.json")
LOCK = os.path.expanduser("~/.quoter-update.lock")

UNITS = {
    "quoter-update.service": """[Unit]
Description=Listening boxes: pick up new code from GitHub (tested first), restart the listeners
After=network-online.target

[Service]
Type=oneshot
User={user}
WorkingDirectory={repo}
ExecStart={py} {repo}/quoter/autoupdate.py run
TimeoutStartSec=1500
""",
    "quoter-update.timer": """[Unit]
Description=Check for new listener code every 10 minutes

[Timer]
OnBootSec=3min
OnUnitActiveSec=10min

[Install]
WantedBy=timers.target
""",
}
DROPIN = "[Service]\n# quoter/autoupdate.py brings new code now; the service starts at once on the code it has.\nExecStartPre=\n"


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def git(*args, check=True, timeout=300):
    r = subprocess.run(["git", "-C", REPO_DIR, *args], capture_output=True, text=True, timeout=timeout)
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()[:300]}")
    return r.stdout.strip()


def systemctl(*args):
    """sudo systemctl ...; returns (exit code, output). Swapped out in the self-test."""
    r = subprocess.run(["sudo", "-n", "systemctl", *args], capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout.strip()


def services_on():
    return [s for s in SERVICES if systemctl("is-enabled", "--quiet", s)[0] == 0]


def health(svc):
    """(running, automatic restarts so far). A service that crashes is restarted by systemd, which counts it."""
    _, out = systemctl("show", svc, "-p", "ActiveState", "-p", "NRestarts")
    v = dict(ln.split("=", 1) for ln in out.splitlines() if "=" in ln)
    return v.get("ActiveState") == "active", int(v.get("NRestarts") or 0)


def restart_and_check(svcs, wait=None):
    """Restart, wait, then check each one still runs and did not crash meanwhile. Returns the ones that failed."""
    before = {}
    for s in svcs:
        systemctl("restart", s)
        before[s] = health(s)[1]
    time.sleep(WAIT_S if wait is None else wait)
    bad = []
    for s in svcs:
        up, n = health(s)
        if not up or n != before[s]:
            bad.append(s)
    return bad


def code_key(rev):
    """One fingerprint of the listener code at a commit."""
    return hashlib.sha1(git("ls-tree", "-r", rev, "--", *WATCH).encode()).hexdigest()[:16]


def load_state():
    try:
        return json.load(open(STATE))
    except (OSError, ValueError):
        return {}


def save_state(st):
    with open(STATE + ".tmp", "w") as f:
        json.dump(st, f, indent=1)
    os.replace(STATE + ".tmp", STATE)


def test_new(rev, svcs):
    """Run the NEW code's self-tests in a side folder. (passed, last lines of the output)."""
    side = tempfile.mkdtemp(prefix="qupd-")
    try:
        arch = subprocess.run(["git", "-C", REPO_DIR, "archive", rev, "--", *WATCH], capture_output=True, timeout=120)
        if arch.returncode:
            return False, arch.stderr.decode()[-300:]
        subprocess.run(["tar", "-x", "-C", side], input=arch.stdout, check=True, timeout=120)
        out = []
        for prog in [SERVICES[s] for s in svcs] + ["quoter/autoupdate.py"]:
            if not os.path.exists(os.path.join(side, prog)):
                return False, f"{prog} is missing in the new code"
            r = subprocess.run([PY, prog, "selftest"], cwd=side, capture_output=True, text=True, timeout=600,
                               env={**os.environ, "DATA_DIR": os.path.join(side, "_d"),
                                    "SPEED_DIR": os.path.join(side, "_s"), "QUPD_NESTED": "1"})
            text = (r.stdout + r.stderr).strip()
            if r.returncode:
                return False, text[-400:]
            out.append(text.splitlines()[-1] if text else "")
        return True, " / ".join(out)
    finally:
        shutil.rmtree(side, ignore_errors=True)


def run():
    """One look. Returns a short plain line about what it did (also kept in the state file)."""
    os.makedirs(os.path.dirname(LOCK), exist_ok=True)
    lock = open(LOCK, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return "another check is running"
    st = load_state()
    git("fetch", "-q", "--depth", "1", "origin", "main", timeout=900)
    old, new = git("rev-parse", "HEAD"), git("rev-parse", "FETCH_HEAD")
    st["checked"] = now()
    if old == new:
        save_state(st)
        return "nothing new"
    key = code_key(new)
    if code_key(old) == key:
        git("reset", "-q", "--hard", new)          # other files moved on; the listeners are untouched
        save_state(st)
        return "nothing new for the listeners"
    if st.get("bad") == key:
        save_state(st)
        return "the newest listener code failed before, still on the old code"
    svcs = services_on()
    ok, text = test_new(new, svcs)
    if not ok:
        st.update(bad=key, what=f"new code {new[:7]} failed its own test, kept the old code", detail=text, at=now())
        save_state(st)
        return st["what"]
    git("reset", "-q", "--hard", new)
    bad = restart_and_check(svcs) if svcs else []
    if bad:
        git("reset", "-q", "--hard", old)
        still = restart_and_check(svcs)
        st.update(bad=key, at=now(), detail="",
                  what=f"new code {new[:7]}: {', '.join(bad)} did not run, went back to the old code"
                       + (f"; STILL NOT RUNNING: {', '.join(still)}" if still else ""))
        save_state(st)
        return st["what"]
    st.pop("bad", None)
    st.update(what=f"updated to {new[:7]}, restarted {', '.join(svcs) or 'nothing (no service switched on)'}",
              detail=text, at=now(), commit=new[:7])
    save_state(st)
    return st["what"]


def sudo_write(path, text):
    subprocess.run(["sudo", "-n", "mkdir", "-p", os.path.dirname(path)], check=True)
    subprocess.run(["sudo", "-n", "tee", path], input=text, text=True, stdout=subprocess.DEVNULL, check=True)


def install():
    if systemctl("is-enabled", "--quiet", "live-update.timer")[0] == 0:
        sys.exit("This is the real-money box: it has its own helper (live/autoupdate.py). Nothing changed.")
    user = os.environ.get("USER") or subprocess.run(["id", "-un"], capture_output=True, text=True).stdout.strip()
    for name, body in UNITS.items():
        sudo_write(f"/etc/systemd/system/{name}", body.format(user=user, repo=REPO_DIR, py=PY))
    for s in SERVICES:
        if os.path.exists(f"/etc/systemd/system/{s}.service"):
            sudo_write(f"/etc/systemd/system/{s}.service.d/no-pull.conf", DROPIN)
    systemctl("daemon-reload")
    systemctl("enable", "--now", "quoter-update.timer")
    on = services_on()
    print(f"Restarting {', '.join(on) or 'no services'} on the newest code, then checking for {WAIT_S} s...", flush=True)
    bad = restart_and_check(on) if on else []
    st = load_state()
    st.pop("bad", None)
    st.update(at=now(), commit=git("rev-parse", "--short", "HEAD"), what="first install")
    save_state(st)
    if bad:
        print(f"SOMETHING IS WRONG: not running: {', '.join(bad)}. Send Claude:  journalctl -u {bad[0]} -n 30 --no-pager")
        sys.exit(1)
    print(f"\nDONE. Running: {', '.join(on) or 'nothing'}. This box now picks up new code by itself, every 10 minutes.")


# ---------------------------------------------------------------- offline self-test
def selftest():
    """A fake GitHub (a local git folder) and fake services. No network, no sudo."""
    global REPO_DIR, STATE, LOCK, systemctl, WAIT_S
    if os.environ.get("QUPD_NESTED"):           # called from test_new inside a selftest: don't nest forever
        print("autoupdate selftest ok (nested)")
        return
    ok = []

    def check(cond, what):
        if not cond:
            raise SystemExit(f"FAILED: {what}")
        ok.append(what)

    root = tempfile.mkdtemp(prefix="qupd-test-")
    origin, server = os.path.join(root, "origin"), os.path.join(root, "server")
    STATE, LOCK, WAIT_S = os.path.join(root, "state.json"), os.path.join(root, "lock"), 0
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t"}

    def sh(*a, cwd):
        subprocess.run(a, cwd=cwd, check=True, capture_output=True, env=env)

    def put(rel, text):
        p = os.path.join(origin, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(text)

    def commit(msg):
        sh("git", "add", "-A", cwd=origin)
        sh("git", "commit", "-q", "-m", msg, cwd=origin)

    good = "import sys\nprint('ok')\n"
    os.makedirs(origin)
    sh("git", "init", "-q", "-b", "main", cwd=origin)
    put("quoter/quoter.py", good)
    put("quoter/speedcheck.py", good)
    put("quoter/autoupdate.py", good)
    put("state/x.json", "1")
    commit("first")
    sh("git", "clone", "-q", "file://" + origin, server, cwd=root)
    REPO_DIR = server
    calls, enabled, broken = [], {"quoter"}, set()

    def fake(*args):
        calls.append(args)
        if args[0] == "is-enabled":
            return (0 if args[-1] in enabled else 1), ""
        if args[0] == "show":
            return 0, f"ActiveState={'failed' if args[1] in broken else 'active'}\nNRestarts=0"
        return 0, ""
    systemctl = fake
    restarts = lambda: [c[1] for c in calls if c[0] == "restart"]

    check(run() == "nothing new" and not restarts(), "nothing new: no restart")
    put("state/x.json", "2")
    commit("state only")
    check(run() == "nothing new for the listeners" and not restarts(), "a state commit never restarts a listener")
    check(git("rev-parse", "HEAD") == subprocess.run(["git", "-C", origin, "rev-parse", "HEAD"], capture_output=True,
                                                     text=True).stdout.strip(), "but the box's copy moves forward")
    put("quoter/quoter.py", good + "# v2\n")
    commit("new listener")
    r = run()
    check(r.startswith("updated to") and restarts() == ["quoter"], "new code: tested, switched, only the switched-on service restarted")
    check("# v2" in open(os.path.join(server, "quoter/quoter.py")).read(), "the new code is on the box")
    put("quoter/quoter.py", "import sys\nsys.exit('boom')\n")
    commit("broken listener")
    calls.clear()
    r = run()
    check("failed its own test" in r and not restarts(), "code that fails its test is never switched to")
    check("# v2" in open(os.path.join(server, "quoter/quoter.py")).read(), "the old code stays")
    check("failed before" in run() and not restarts(), "the same bad code is not tried again")
    put("quoter/quoter.py", good + "# v3\n")
    commit("passes its test but won't run")
    broken.add("quoter")
    calls.clear()
    r = run()
    check("went back to the old code" in r and restarts() == ["quoter", "quoter"], "a service that won't run: back to the old code")
    check("# v2" in open(os.path.join(server, "quoter/quoter.py")).read(), "the old code is back on the box")
    broken.clear()
    enabled.add("speedcheck")
    put("quoter/speedcheck.py", good + "# v4\n")
    commit("fixed")
    calls.clear()
    r = run()
    check(r.startswith("updated to") and restarts() == ["quoter", "speedcheck"], "a later good commit goes through, both services")
    check("ExecStartPre=\n" in DROPIN and "{" not in DROPIN, "the drop-in clears the start-up pull")
    for body in UNITS.values():
        body.format(user="u", repo="/r", py="/p")
    shutil.rmtree(root, ignore_errors=True)
    print(f"autoupdate selftest ok ({len(ok)} checks)")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "run":
        try:
            print(now(), run(), flush=True)
        except Exception as e:  # noqa: BLE001  a failed look must never take a listener down; the timer tries again
            print(now(), f"check failed: {e}", flush=True)
    elif cmd == "install":
        install()
    elif cmd == "status":
        print(json.dumps(load_state(), indent=1))
    elif cmd == "selftest":
        selftest()
    else:
        sys.exit(__doc__)
