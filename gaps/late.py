#!/usr/bin/env python3
"""Gap hunt idea 1 (24 Dec 2026): late in a live game, wait with a buy offer on the side that is far ahead.

  probe gap_late_live_<minutes>    how late are the free score feeds? (ESPN and Kalshi's own, against Kalshi's price)
  probe gap_late_plays_<sport>     every play of every finished game: [wall time, period, clock left, away, home]
  probe gap_late_new_<sport>       the same for games after 26 Nov (+ Kalshi minutes), into bt_cache/gap_late/new/
  probe gap_late_trades_<sport>    every real trade late in the game
Data bt_cache/gap_late/ (release gap-store). Research only, no orders. Report backtest/gaps/late.md.
"""
import collections
import gzip
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bot
import stages
import yesno

DIR = "bt_cache/gap_late"
T0 = time.time()
rj, wj, its = stages.rj, stages.wj, stages.its
kget = yesno.kget


def clock_s(c):
    """'7:32' or '32.4' -> seconds left in the period."""
    try:
        s = str(c or "")
        if ":" in s:
            a, b = s.split(":")
            return round(int(a) * 60 + float(b), 1)
        return float(s)
    except Exception:
        return None


# ---------------------------------------------------------------- plays
def one_game(sport, gid):
    j = stages.ejson(f"{stages.ESPN}{stages.SPORTS[sport][0]}/summary?event={gid}")
    out = []
    for p in stages._plays(j):
        w, n = its(p.get("wallclock")), (p.get("period") or {}).get("number")
        c = clock_s((p.get("clock") or {}).get("displayValue"))
        a, h = p.get("awayScore"), p.get("homeScore")
        if w and n and c is not None and a is not None and h is not None:
            out.append([w, n, c, int(a), int(h)])
    out.sort(key=lambda x: (x[0], x[1], -x[2]))
    return out


XDIR = f"{DIR}/new"          # games after the 26 Nov fetch of stages.py, same file layout


def plays(sport, new=False):
    path = f"{DIR}/plays_{sport}.json.gz"
    have = rj(path, {}) or {}
    if not new:
        os.system(f"STORE_TAG= python3 store.py pull bt_cache/stg/{sport}")
    root = XDIR if new else "bt_cache/stg"
    games = rj(f"{root}/{sport}/espn_games.json.gz", {}) or {}
    match = rj(f"{root}/{sport}/match.json.gz", {}) or {}
    ids = sorted({v[0] for v in match.values()} - set(have))
    print(sport, "games", len(games), "matched to Kalshi", len(match), "to fetch", len(ids), flush=True)

    def go(g):
        try:
            return g, one_game(sport, g)
        except Exception as e:
            return g, None
    bad = 0
    with ThreadPoolExecutor(8) as ex:
        for i, (g, r) in enumerate(ex.map(go, ids)):
            if r is None:
                bad += 1
            else:
                have[g] = r
            if i % 500 == 499:
                wj(path, have)
                print(f"  {i + 1}/{len(ids)} bad {bad} ({(time.time() - T0) / 60:.0f} min)", flush=True)
    wj(path, have)
    print(sport, "done", len(have), "bad", bad, "empty", sum(1 for v in have.values() if not v), flush=True)


def new_games(sport, days=30):
    stages.CACHE = XDIR
    stages.SPORTS[sport] = stages.SPORTS[sport][:3] + ((),)
    stages.fetch_sport(sport, days)
    plays(sport, True)


# ---------------------------------------------------------------- real trades late in the game
def tape(tk, a, b):
    """Every trade in [a, b]: [unix, yes price in 0.1c, contracts, 1 = the hurried side bought YES]. None = could not be read."""
    import khouse
    out, note = [], ""
    for path in ("/markets/trades", "/historical/trades"):
        cur = None
        for _ in range(150):
            p = {"ticker": tk, "min_ts": int(a), "max_ts": int(b) + 1, "limit": 1000, **({"cursor": cur} if cur else {})}
            for i in range(5):
                try:
                    r = kget(path, p)
                    break
                except Exception as e:
                    note = str(e)[:100]
                    if "404" in note:
                        r = {}
                        break
                    time.sleep(2 + 3 * i)
            else:
                return None
            got = r.get("trades") or []
            out += [x for x in map(khouse.trade_row, got) if x]
            cur = r.get("cursor")
            if not cur or not got:
                break
        if out:
            break
    out.sort(key=lambda x: x[0])
    return out


def trades(sport, maxmin=200):
    """Trades of both markets of each game from the first minute a side is at 85c+ and 1+ cushions ahead in the last part."""
    os.environ["GL_NOSEAL"] = "1"
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import late_tab
    if not os.path.isdir(f"bt_cache/stg/{sport}"):
        os.system(f"STORE_TAG= python3 store.py pull bt_cache/stg/{sport}")
    want = []
    for g in late_tab.games(sport):
        R = late_tab.rows([g], sport, 30, 1200)
        R = [r for r in R if r["z"] >= 1]
        if R:
            want.append((g["ev"], g["yes"]["t"], R[0]["t"] - 60, R[-1]["t"] + 600))
    want.sort()
    print(sport, "games with a late sure side", len(want), flush=True)
    bad = n = 0
    for i in range(0, len(want), 300):
        fn = f"{DIR}/tr_{sport}_{i // 300:03d}.json.gz"
        have = rj(fn, {}) or {}
        todo = [w for w in want[i:i + 300] if w[0] not in have]
        if not todo:
            continue
        with ThreadPoolExecutor(8) as ex:
            for w, tr in zip(todo, ex.map(lambda w: tape(w[1], w[2], w[3]), todo)):
                if tr is None:
                    bad += 1
                else:
                    have[w[0]] = {"a": w[2], "b": w[3], "tk": w[1], "tr": tr}
                    n += len(tr)
        wj(fn, have)
        print(f"  {i + len(todo)}/{len(want)} trades {n:,} bad {bad} empty {sum(1 for v in have.values() if not v['tr'])} ({(time.time() - T0) / 60:.0f} min)", flush=True)
        if time.time() - T0 > maxmin * 60:
            break


# ---------------------------------------------------------------- live feed delay
LIVE = {"nba": "basketball/nba", "nhl": "hockey/nhl", "ncaamb": "basketball/mens-college-basketball", "nfl": "football/nfl"}
KS = {"nba": "KXNBAGAME", "nhl": "KXNHLGAME", "ncaamb": "KXNCAAMBGAME", "nfl": "KXNFLGAME"}


def live(minutes):
    import datetime as dt
    end = time.time() + minutes * 60
    log = gzip.open(f"{DIR}/live_{int(time.time())}.jsonl.gz", "wt") if os.makedirs(DIR, exist_ok=True) is None else None
    last = {}

    def put(kind, key, val):
        if last.get((kind, key)) != val:
            last[(kind, key)] = val
            log.write(json.dumps([round(time.time(), 1), kind, key, val]) + "\n")
    # Kalshi milestones of today
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=5)).strftime("%Y-%m-%dT%H:%M:%SZ")
    ms, cur, types = [], None, collections.Counter()
    for _ in range(20):
        r = kget("/milestones", {"limit": 500, "category": "Sports", "minimum_start_date": since, **({"cursor": cur} if cur else {})})
        rows = r.get("milestones") or []
        for m in rows:
            types[m.get("type")] += 1
            ev = [e for e in (m.get("primary_event_tickers") or []) + (m.get("related_event_tickers") or []) if e.split("-")[0] in KS.values()]
            st = its(m.get("start_date"))
            if ev and st and st < time.time() + minutes * 60:
                ms.append({"id": m["id"], "type": m.get("type"), "ev": ev[0], "start": st})
        cur = r.get("cursor")
        if not cur or not rows:
            break
    print("milestone types", dict(types), "\nours", len(ms), ms[:5], flush=True)
    evs = sorted({m["ev"] for m in ms})
    mk = {}
    for e in evs:
        try:
            for m in kget("/markets", {"event_ticker": e, "limit": 10}).get("markets") or []:
                if not m["ticker"].endswith("-TIE"):
                    mk.setdefault(e, m["ticker"])
        except Exception as x:
            print(e, str(x)[:80])
    print("markets", len(mk), flush=True)
    shown = 0
    n = 0
    def espn(lg):
        try:
            return lg, stages.ejson(f"{stages.ESPN}{LIVE[lg]}/scoreboard" + ("?groups=50&limit=400" if lg == "ncaamb" else ""))
        except Exception:
            return lg, None
    ids = [m["id"] for m in ms]
    tks = sorted(mk.values())
    def klive(i):
        try:
            r = kget("/live_data/batch", {"milestone_ids": ids[i:i + 50]})
            return r.get("live_datas") or r.get("live_data") or []
        except Exception as e:
            return str(e)[:200]
    def kpx(i):
        try:
            return kget("/markets", {"tickers": ",".join(tks[i:i + 90]), "limit": 100}).get("markets") or []
        except Exception:
            return []
    with ThreadPoolExecutor(8) as ex:
        while time.time() < end:
            t = time.time()
            fe = [ex.submit(espn, lg) for lg in LIVE]
            fk = [ex.submit(klive, i) for i in range(0, len(ids), 50)]
            fp = [ex.submit(kpx, i) for i in range(0, len(tks), 90)]
            for f in fp:
                for m in f.result():
                    put("px", m["ticker"], [m.get("yes_bid_dollars"), m.get("yes_ask_dollars")])
            for f in fk:
                r = f.result()
                if isinstance(r, str):
                    if n < 3:
                        print("live_data", r, flush=True)
                    continue
                for ld in r:
                    d = dict(ld.get("details") or {})
                    if shown < 4 and d:
                        shown += 1
                        print("LIVE", json.dumps(ld)[:1500], flush=True)
                    put("kl", ld.get("milestone_id"), {k: v for k, v in d.items() if not isinstance(v, (list, dict)) and "id" not in k})
            for f in fe:
                lg, j = f.result()
                for e in (j or {}).get("events") or []:
                    c = e["competitions"][0]
                    s = c.get("status") or {}
                    if (s.get("type") or {}).get("state") != "in" and ("es", e["id"]) not in last:
                        continue
                    tm = {x["homeAway"]: x for x in c["competitors"]}
                    lp = ((c.get("situation") or {}).get("lastPlay") or {})
                    put("es", e["id"], [lg, tm["away"]["team"].get("abbreviation"), tm["home"]["team"].get("abbreviation"), s.get("period"),
                                        s.get("displayClock"), tm["away"].get("score"), tm["home"].get("score"), lp.get("id"), str(lp.get("text"))[:60], (s.get("type") or {}).get("state")])
            n += 1
            if n % 60 == 0:
                print("round", n, "keys", collections.Counter(k[0] for k in last), f"{time.time() - t:.1f}s", flush=True)
                log.flush()
            time.sleep(max(0, 4 - (time.time() - t)))
    log.write(json.dumps([0, "meta", "ms", ms]) + "\n")
    log.write(json.dumps([0, "meta", "mk", mk]) + "\n")
    # plays with wall clocks of every game seen
    pl = {}
    for (k, g), v in list(last.items()):
        if k == "es":
            try:
                pl[g] = one_game(v[0], g)
            except Exception as e:
                print("plays", g, str(e)[:80])
    log.write(json.dumps([0, "meta", "plays", pl]) + "\n")
    log.close()
    print("saved; games", len(pl))


def rungs(sport, n=350, start=0, kinds=("SPREAD", "TOTAL")):
    """Spread and total rungs of n blindly picked games: minutes + trades of the last 12 game minutes."""
    import hashlib
    import tennis
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import late_look
    if not os.path.isdir(f"bt_cache/stg/{sport}"):
        os.system(f"STORE_TAG= python3 store.py pull bt_cache/stg/{sport}")
    sig = {"nba": 2.0, "ncaamb": 1.75, "ncaawb": 1.9}[sport]
    gs = sorted(late_look.games(sport), key=lambda g: hashlib.sha1(g["ev"].encode()).hexdigest())[start:start + n]
    for kind in kinds:
        ser = f"KX{sport.upper()}{kind}"
        evs = stages.k_events(ser, 420)
        want, nog = [], 0
        for g in gs:
            ms = evs.get(ser + "-" + g["ev"].split("-", 1)[1])
            k = next((i for i, r in enumerate(g["plays"]) if 0 < r[1] <= 720), None)
            if not ms or k is None:
                nog += 1
                continue
            w, left, lead, _ = g["plays"][k]
            z0 = sig * (left / 60 + .25) ** .5
            code = g["yes"]["t"].rsplit("-", 1)[1]
            tot = {r[0]: r for r in g["tot"]}
            full = {"nba": 2880}.get(sport, 2400)
            proj = g["tot"][k][1] * full / max(60, full - left)
            for m in ms:
                x = re.search(r"(\d+(?:\.\d+)?)", m["w"][::-1])
                line = float(x.group(1)[::-1]) if x and kind == "SPREAD" else None
                if kind == "TOTAL":
                    x = re.search(r"(\d+(?:\.\d+)?)", m["w"])
                    line = float(x.group(1)) if x else None
                if line is None:
                    continue
                if kind == "SPREAD":
                    sfx = re.sub(r"\d+$", "", m["t"].rsplit("-", 1)[1])
                    sg = 1 if sfx == code else -1
                    L = sg * lead - line
                else:
                    sg, L = 0, proj - line
                if 2 <= abs(L) / z0 <= 5:
                    want.append({"t": m["t"], "g": g["ev"], "line": line, "sg": sg, "res": m["res"], "w": m["w"], "a": w - 120, "b": g["plays"][-1][0] + 300})
        print(ser, "games without rungs", nog, "rungs to fetch", len(want), want[:3], flush=True)

        def one(r):
            m = tennis.k_minutes(ser, r["t"], r["a"], r["b"])
            return r, m, (tape(r["t"], r["a"], r["b"]) if m else [])
        out = []
        with ThreadPoolExecutor(8) as ex:
            for r, m, tr in ex.map(one, want):
                out.append({**r, "mins": m, "tr": tr})
                if len(out) % 500 == 0:
                    print(" ", len(out), sum(1 for o in out if o["mins"]), f"{(time.time() - T0) / 60:.0f} min", flush=True)
        # later parts go INTO the first file (part = where they start): the shared store takes no new file names when full
        fn = f"{DIR}/rungs_{sport}_{kind}.json.gz"
        old = rj(fn, []) or [] if start else []
        new = {o["t"] for o in out}
        wj(fn, [o for o in old if o["t"] not in new] + [{**o, "part": start} for o in out])
        print(ser, "saved", len(out), "with minutes", sum(1 for o in out if o["mins"]), "unread tapes", sum(1 for o in out if o["tr"] is None), flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "live":
        live(float(a[1]))
    elif a[0] == "new":
        for s in a[1:]:
            new_games(s)
    elif a[0] == "trades":
        for s in a[1:]:
            trades(s)
    elif a[0] == "rungs":
        rungs(a[1], int(a[2]), int(a[3]) if len(a) > 3 else 0, tuple(a[4:]) or ("SPREAD", "TOTAL"))
    elif a[0] == "plays":
        for s in a[1:]:
            plays(s)
