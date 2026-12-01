"""Fast looks for the paper track kc_maker_fxmetal (Jan, 2 Dec: "let's do it but let's continue from that card").

The main paper bot only looks every 5 minutes, so on Kalshi's 15-minute currency and metals windows it sees each
window's last 5.5 minutes once and misses most chances. The real Kalshi bot looks every 15 seconds. This loop runs
nonstop in its own GitHub job (kfxfast.yml, like kfastlive.yml) and looks every 15 seconds with the SAME rule code
(bot.kmaker_place), then writes each bid it would have made to state/kfx_fast/pending.json.

The watch run (bot.kmaker_fast_merge) books those bids into the existing kc_maker_fxmetal card, so its history and
money carry on. Fills and results are worked out there as before, from Kalshi's real trade list after the close,
counting only trades after the bid's own time. While this loop is alive, watch stops bidding for that card itself;
if the loop is dead for 20 minutes, watch goes back to its own 5-minute looks.

Paper only: it reads Kalshi's public prices and never sends an order.

    python3 kfxfast.py loop [minutes]   # the GitHub job (default 340)
    python3 kfxfast.py once             # one look now, prints what it would bid, saves nothing
"""
import json
import os
import subprocess
import sys
import time

import bot

TRACK = "kc_maker_fxmetal"
DIR = os.path.join(bot.STATE, "kfx_fast")
PENDING = os.path.join(DIR, "pending.json")
EVERY_S = 15
KEEP_H = 3           # bids older than this drop out of the file: watch books them within ~20 min, and 3 h stays
                     # under the 300 tickers the card keeps in "done" (at most 10 series x 12 windows = 120)


def load():
    try:
        with open(PENDING) as fh:
            d = json.load(fh)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def save(d):
    os.makedirs(DIR, exist_ok=True)
    tmp = PENDING + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(d, fh, indent=1, sort_keys=True)
    os.replace(tmp, PENDING)


def quiet_log(ev):
    # bot.log_event writes state/events.jsonl, which this job doesn't own: an unstaged file there would stop the
    # git pull --rebase in git_save. Print only.
    print("EVENT", json.dumps(ev, sort_keys=True))


def look(d):
    """One look with the card's own rule. Returns the new bids (also added to d["orders"])."""
    bot.log_event = quiet_log         # never touch state/events.jsonl from this job
    bot._kmaker_spot.clear()          # these caches are meant for one 5-minute run; here every look needs fresh prices
    bot._kmaker_kidx.clear()
    orders = d.setdefault("orders", {})
    fake = {TRACK: {"orders": {}, "done": list(orders), "cash": 1e9, "unlimited": True, "positions": {},
                    "peak_open_cost": 0.0, "skipped_no_cash": 0, "closed": [], "deposited": 0.0, "refills": 0}}
    bot.kmaker_place(fake, [TRACK])
    new = fake[TRACK]["orders"]
    for tk, o in new.items():
        o["fast"] = True
        orders[tk] = o
    d["last_look"] = bot.iso()
    d["looks"] = d.get("looks", 0) + 1
    return new


def trim(d):
    cut = time.time() - KEEP_H * 3600
    d["orders"] = {tk: o for tk, o in d.get("orders", {}).items()
                   if (bot.parse_iso(o.get("placed")) or bot.now()).timestamp() >= cut}


def git_save():
    if os.environ.get("KFX_NOSAVE"):
        print("KFX_NOSAVE set: not pushing")
        return
    cmd = ("git add state/kfx_fast && (git diff --cached --quiet || (git commit -q -m \"kfxfast: $(date -u +%Y-%m-%dT%H:%MZ)\" "
           "&& for i in 1 2 3 4; do git pull -q --rebase -X theirs origin main && git push -q && exit 0; "
           "git rebase --abort 2>/dev/null; sleep $((i*10)); done; exit 1))")
    r = subprocess.run(["bash", "-c", cmd], cwd=bot.ROOT)
    print(f"saved (git exit {r.returncode})")


def loop(minutes=340):
    bot.log_event = quiet_log
    r = bot.rules_for(TRACK)
    lo, hi = r.get("min_minutes_left", 0.75), r.get("max_minutes_left", 5.5)
    end = time.time() + float(minutes) * 60
    d = load()
    while time.time() < end - 60:
        close = (int(time.time()) // 900 + 1) * 900          # every series closes on the quarter hour
        start, stop = close - hi * 60, close - lo * 60
        if time.time() > stop:
            close += 900
            start, stop = close - hi * 60, close - lo * 60
        if start > end:
            break
        while time.time() < start:
            time.sleep(min(start - time.time(), 5))
        n = 0
        while time.time() < stop:
            t0 = time.time()
            try:
                n += len(look(d))
            except Exception as e:     # one bad look must not end the job
                print(f"look failed: {e!r}")
            time.sleep(max(0.0, EVERY_S - (time.time() - t0)))
        d["last_window"] = bot.iso(bot.dt.datetime.fromtimestamp(close, bot.dt.timezone.utc))
        trim(d)
        save(d)
        print(f"{d['last_window']}: {n} new bid(s), {len(d.get('orders', {}))} in the file")
        git_save()                     # once a window, so watch books them within ~20 minutes
    save(d)
    git_save()


def once():
    bot.log_event = quiet_log
    d = load()
    new = look(d)
    print(f"{len(new)} bid(s) now: " + ", ".join(f"{tk} {o['side']} {o['price'] * 100:.1f}c" for tk, o in new.items()))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "once"
    if cmd == "loop":
        loop(*(sys.argv[2:3] or [340]))
    else:
        once()
