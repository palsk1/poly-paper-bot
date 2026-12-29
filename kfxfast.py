"""Fast looks for the paper tracks kc_maker_fxmetal (Jan, 2 Dec: "let's do it but let's continue from that card")
and kc_maker_mid_fast (Jan, 3 Dec: "Go": the lower bar of kc_maker_mid with the real bot's looking speed, on crypto)
and kc_maker_fxmetal_nolast (Jan, 3 Dec: kc_maker_fxmetal without bids in the last 1.5 minutes, backtest/fxloss.md)
and kc_maker_oil, kc_maker_fxmetal_nosmall, kc_take_natgas (Jan, 7 Dec: "All three", backtest/kstocks.md; the last
one buys from a real seller instead of waiting, bot.kmaker_take)
and kc_maker_oil_26 (Jan, 7 Dec: "Twin card at 2.6": kc_maker_oil with the cushion bar at 2.6, backtest/oilskip.md)
and kc_maker_temp, kc_maker_temp_slow (Jan, 7 Dec: "Build both paper cards": Kalshi's hourly temperature rounds, the
cushion on Kalshi's free per-thermometer feed and on its slow finished number, bot.kmaker_wz, backtest/wxhour.md).
and kc_maker_safe_usd_10m_fast (Jan, 8 Dec: kc_maker_safe_usd_10m's rule, 90c+ from 10 minutes left, at 15-s looks; with it
and kc_maker_mid_10m_fast (Jan, 8 Dec: kc_maker_mid_fast's 1.5 bar with the same 90c, 10-minute window); with them
the loop's looking stretch starts 10 minutes before each close instead of 5.5; every card still checks its own window).
and kc_maker_jump (Jan, 24 Dec: the real bot's bid with the cushion measured on the jumpier of the last 10 minutes and
the last hour, bar 1.8, backtest/kjump.md)
and kc_maker_fx_hold (29 Dec, Jan asked for "earns more, loses less": currency pairs, the cushion must have held for
30 seconds, backtest/fxhold.md)
and kball_late (Jan, 25 Dec: the late basketball bid, kball.py), which has its own clock: a thread that runs the whole time.
All ride in the same job, each with its own file and its own thread, so nothing new runs on GitHub.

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
import kball

TRACK = "kc_maker_fxmetal"
DIR = os.path.join(bot.STATE, "kfx_fast")
PENDING = os.path.join(DIR, "pending.json")
TRACKS = dict(bot.KMAKER_FAST)      # card -> its file of bids; one thread per card in every look
EVERY_S = 15
KEEP_H = 3           # bids older than this drop out of the file: watch books them within ~20 min, and 3 h stays
                     # under the 300 tickers the card keeps in "done" (at most 10 series x 12 windows = 120)


def load(path=None):
    try:
        with open(path or PENDING) as fh:
            d = json.load(fh)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def save(d, path=None):
    path = path or PENDING
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(d, fh, indent=1, sort_keys=True)
    os.replace(tmp, path)


def quiet_log(ev):
    # bot.log_event writes state/events.jsonl, which this job doesn't own: an unstaged file there would stop the
    # git pull --rebase in git_save. Print only.
    print("EVENT", json.dumps(ev, sort_keys=True))


def look(d, track=TRACK, clear=True):
    """One look with the card's own rule. Returns the new bids (also added to d["orders"])."""
    bot.log_event = quiet_log         # never touch state/events.jsonl from this job
    if clear:
        bot._kmaker_spot.clear()      # these caches are meant for one 5-minute run; here every look needs fresh prices
        bot._kmaker_kidx.clear()
        bot._kmaker_wx.clear()
    orders = d.setdefault("orders", {})
    fake = {track: {"orders": {}, "done": list(orders), "cash": 1e9, "unlimited": True, "positions": {},
                    "peak_open_cost": 0.0, "skipped_no_cash": 0, "closed": [], "deposited": 0.0, "refills": 0}}
    bot.kmaker_place(fake, [track])
    new = fake[track]["orders"]
    for tk, o in new.items():
        o["fast"] = True
        orders[tk] = o
    d["last_look"] = bot.iso()
    d["looks"] = d.get("looks", 0) + 1
    return new


def look_all(ds):
    """One look for every card at the same time (one thread each; they read different markets and price feeds).
    A card whose look fails is skipped this time. Returns the number of new bids."""
    from concurrent.futures import ThreadPoolExecutor
    bot.log_event = quiet_log
    bot._kmaker_spot.clear()
    bot._kmaker_kidx.clear()
    bot._kmaker_wx.clear()

    def one(n):
        try:
            return len(look(ds[n], n, clear=False))
        except Exception as e:     # one bad look must not end the job
            print(f"look failed for {n}: {e!r}")
            return 0
    with ThreadPoolExecutor(len(ds)) as ex:
        return sum(ex.map(one, list(ds)))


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
    names = [n for n in TRACKS if n in bot.CFG["tracks"] and not bot.CFG["tracks"][n].get("stopped")]
    rs = [bot.rules_for(n) for n in names]
    lo = min(r.get("min_minutes_left", 0.75) for r in rs)
    hi = max(r.get("max_minutes_left", 5.5) for r in rs)
    end = time.time() + float(minutes) * 60
    ds = {n: load(TRACKS[n]) for n in names}
    ball = kball.start(end - 30)             # basketball runs on its own clock in its own thread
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
        n, looks, slow = 0, 0, 0.0
        while time.time() < stop:
            t0 = time.time()
            n += look_all(ds)
            looks += 1
            slow = max(slow, time.time() - t0)
            time.sleep(max(0.0, EVERY_S - (time.time() - t0)))
        last = bot.iso(bot.dt.datetime.fromtimestamp(close, bot.dt.timezone.utc))
        for name, d in ds.items():
            d["last_window"] = last
            trim(d)
            save(d, TRACKS[name])
        print(f"{last}: {n} new bid(s), {looks} looks, slowest {slow:.1f} s, in the files: "
              + ", ".join(f"{name} {len(d.get('orders', {}))}" for name, d in ds.items()))
        if ball:
            save(ball.snapshot(), kball.PATH)
        git_save()                     # once a window, so watch books them within ~20 minutes
    for name, d in ds.items():
        save(d, TRACKS[name])
    if ball:
        save(ball.snapshot(), kball.PATH)
    git_save()


def once():
    bot.log_event = quiet_log
    for name, path in TRACKS.items():
        new = look(load(path), name)
        print(f"{name}: {len(new)} bid(s) now: " + ", ".join(f"{tk} {o['side']} {o['price'] * 100:.1f}c" for tk, o in new.items()))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "once"
    if cmd == "loop":
        loop(*(sys.argv[2:3] or [340]))
    else:
        once()
