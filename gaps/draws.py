#!/usr/bin/env python3
"""Soccer draws on Polymarket's FULL game list (24 Dec 2026, rule in backtest/gaps/draws_rule.md). Needs gaps/soccer.py pmlist first.
  probe gap_draws_fetch_<k>_<n>_<mins>   prices around the kick-off (slice k of n) -> h_<k>.json.gz
  probe gap_draws_tape_<k>_<n>_<mins>    the first real buys after the decision, random games -> t_<k>.json.gz
  python3 gaps/draws.py score            the tables (offline)"""
import collections, glob, gzip, json, math, os, sys, time, zlib
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H)]
import soccer as S
DIR = "bt_cache/gap_draws"
T0 = time.time()


def rj(p, d=None):
    try:
        with gzip.open(os.path.join(DIR, p), "rt") as f:
            return json.load(f)
    except Exception:
        return d


def wj(p, o):
    os.makedirs(DIR, exist_ok=True)
    with gzip.open(os.path.join(DIR, p), "wt") as f:
        json.dump(o, f, separators=(",", ":"))


def games():
    """slug -> kick-off, draw market, its volume, result (1 / 0 / None = no clean answer)"""
    out = {}
    if not glob.glob(os.path.join(S.DIR, "pm_2*.json.gz")):
        import subprocess
        subprocess.run([sys.executable, "store.py", "pull", S.DIR], env=dict(os.environ, STORE_TAG="gap-store-soccer"))
    for fn in sorted(glob.glob(os.path.join(S.DIR, "pm_2*.json.gz"))):
        for s, g in json.load(gzip.open(fn, "rt")).items():
            m = next(x for x in g["m"] if x["d"])
            ko = S.its((m.get("gs") or g["start"] or "").replace(" ", "T").replace("+00", "Z").replace("ZZ", "Z"))
            p = [float(x) for x in m["p"]]
            if ko and m["tk"]:
                out[s] = {"ko": ko, "c": m["c"], "tk": m["tk"][0], "v": m["v"], "vall": g["v"], "fee": m["fee"], "y": p[0] if p and p[0] in (0.0, 1.0) else None,
                          "ot": [x["tk"][0] for x in g["m"] if not x["d"] and x["tk"]], "lg": s.split("-")[0]}
    return out


def fetch(k="0", n="1", mins="200"):
    import backtest
    G = games(); have = rj(f"h_{k}.json.gz", {})
    todo = [s for s in sorted(G) if zlib.crc32(s.encode()) % int(n) == int(k) and s not in have]
    print("games", len(G), "to read", len(todo), flush=True)

    def one(s):
        g = G[s]; a, b = g["ko"] - 32 * 3600, g["ko"]
        for i in range(3):
            try:
                h = backtest.v2_history(g["tk"], start=a, end=b, bucket_seconds=3600)
                how = "h"
                if not h:
                    h, how = backtest.v2_history(g["tk"], start=a - 86400, end=b), "raw"
                return s, {"how": how, "p": [[int(t), p] for t, p in h][-400:]}
            except Exception as e:
                err = str(e)[:80]; time.sleep(1 + 3 * i)
        return s, err
    bad = collections.Counter()
    for i in range(0, len(todo), 400):
        with ThreadPoolExecutor(8) as ex:
            for s, r in ex.map(one, todo[i:i + 400]):
                if isinstance(r, dict):
                    have[s] = r
                else:
                    bad[r] += 1
        wj(f"h_{k}.json.gz", have)
        print(i + 400, "empty", sum(1 for v in have.values() if not v["p"]), "raw", sum(1 for v in have.values() if v["how"] == "raw"), dict(bad.most_common(2)), f"({time.time() - T0:.0f}s)", flush=True)
        if time.time() - T0 > float(mins) * 60:
            print("out of time, run again"); break


def tape(k="0", n="4", mins="200", sample="2000"):
    """Random games (hash order, volume never looked at): every trade of the draw market from 24 h to 12 h before the kick-off."""
    import informed
    G = {s: g for s, g in games().items() if g["y"] is not None}
    pick = sorted(G, key=lambda s: zlib.crc32(("x" + s).encode()))[:int(sample)]
    todo = [s for i, s in enumerate(pick) if i % int(n) == int(k)]; have = rj(f"t_{k}.json.gz", {})

    def one(s):
        g = G[s]; a, b = g["ko"] - 86400, g["ko"] - 43200; cur, out = None, []
        for _ in range(200):
            q = {"condition_id": g["c"], "limit": 500}
            if cur:
                q["cursor"] = cur
            for i in range(4):
                try:
                    r, cur, _x = informed.trades_page(q); break
                except Exception:
                    time.sleep(1 + 3 * i)
            else:
                return s, None
            ts = []
            for x in r:
                t = float(x.get("timestamp") or 0); t = t / 1000 if t > 1e11 else t; ts.append(t)
                if a <= t <= b:
                    yes = str(x.get("outcome", "")).lower() == "yes"; p = float(x["price"])
                    out.append([int(t), p if yes else round(1 - p, 4), float(x["size"]), 1 if (str(x.get("side", "")).upper() == "BUY") == yes else 0])
            if not cur or not r or min(ts) < a:
                return s, out
        return s, None
    todo = [s for s in todo if s not in have]
    for i in range(0, len(todo), 100):
        with ThreadPoolExecutor(6) as ex:
            for s, r in ex.map(one, todo[i:i + 100]):
                if r is not None:
                    have[s] = r
        wj(f"t_{k}.json.gz", have); print(i + 100, len(todo), len(have), f"({time.time() - T0:.0f}s)", flush=True)
        if time.time() - T0 > float(mins) * 60:
            break


def bets(G, P, hours=24, extra=.02, lo=.15, hi=.50, fee=None):
    out, miss = [], collections.Counter()
    for s, g in G.items():
        h = P.get(s)
        if g["y"] is None:
            miss["no clean result"] += 1; continue
        if h is None or not h["p"]:
            miss["no price"] += 1; continue
        t = g["ko"] - hours * 3600
        a = [x for x in h["p"] if t - 12 * 3600 <= x[0] <= t]
        if not a:
            miss["no price at that hour"] += 1; continue
        if not lo <= a[-1][1] < hi:
            miss["price outside 15-50c"] += 1; continue
        t2 = min(t + 3600, g["ko"] - 60); b = [x for x in h["p"] if x[0] <= t2][-1][1]
        p = min(.99, max(.01, b + extra)); f = (g["fee"] or 0) if fee is None else fee
        c = p + f * p * (1 - p)
        out.append({"s": s, "lg": g["lg"], "ko": g["ko"], "v": g["v"], "vall": float(g["vall"] or 0), "q": a[-1][1], "p": p, "y": g["y"], "cost": 1.0, "pnl": g["y"] / c - 1})
    return out, miss


def line(n, b, key="s"):
    if not b:
        return f"| {n} | 0 | | | | |"
    g = collections.defaultdict(lambda: [0, 0])
    for x in b:
        k = x["s"] if key == "s" else time.strftime("%Y-%m-%d", time.gmtime(x["ko"])); g[k][0] += x["pnl"]; g[k][1] += x["cost"]
    C = sum(v[1] for v in g.values()); r = sum(v[0] for v in g.values()) / C; se = math.sqrt(sum((p - r * c) ** 2 for p, c in g.values())) / C
    return f"| {n} | {len(b)} | {100 * sum(x['q'] for x in b) / len(b):.1f}c | {100 * sum(x['y'] for x in b) / len(b):.1f} | {100 * r:+.2f} | {100 * (r - 1.645 * se):+.2f} to {100 * (r + 1.645 * se):+.2f} |"


def score():
    G = games(); P = {}
    for f in glob.glob(DIR + "/h_*.json.gz"):
        P.update(json.load(gzip.open(f, "rt")))
    for v in P.values():        # TRAP: the last point of every series is the FINAL result (1.00 or 0.00), stamped up to 12 h before the kick-off
        v["p"] = v["p"][:-1]
    fine = {s: v for s, v in P.items() if v["how"] == "h"}      # older games only have a price every 3 or 12 hours
    print("games", len(G), "with prices", sum(1 for s in G if P.get(s, {}).get("p")), "how", collections.Counter(v["how"] for v in P.values()))
    hd = "| | Bets | Listed | Draws per 100 | Per $100 | Luck range |\n|---|---|---|---|---|---|"
    B, miss = bets(G, P); print(dict(miss)); print(hd)
    for e in (0, .01, .02, .04):
        print(line(f"all games, {e * 100:.0f}c worse", bets(G, P, extra=e)[0]))
    print(line("same, 2c worse, one day = one bet", B, "d"))
    print(line("same, 2c worse, today's fee on every game", bets(G, P, fee=.05)[0]))
    print(line("same, only games with hourly prices", bets(G, fine)[0])); print(line("same, only 3- or 12-hourly prices", bets(G, {s: v for s, v in P.items() if s not in fine})[0]))
    for h in (6, 1):
        print(line(f"{h} h before, hourly prices only, 2c worse", bets(G, fine, h)[0]))
    cut = S.its("2026-11-10T00:00:00Z"); feb = S.its("2026-02-15T00:00:00Z")
    print(line("before 15 Feb 2026", [b for b in B if b["ko"] < feb])); print(line("15 Feb to 9 Nov 2026 (the old test's months)", [b for b in B if feb <= b["ko"] < cut])); print(line("from 10 Nov 2026", [b for b in B if b["ko"] >= cut]))
    live = [b for b in B if b["ko"] >= cut]; mine = {c["event_slug"] for c in json.load(open("state/tracks.json"))["soccer_draw"]["closed"]}
    print(line("from 10 Nov, games the card bought", [b for b in live if b["s"] in mine])); print(line("from 10 Nov, games it did not", [b for b in live if b["s"] not in mine]))
    print("\nThe leak: same bets by what the draw market traded IN THE END"); print(hd)
    for n, a, b in (("under $1,000", 0, 1e3), ("$1,000 to 3,000", 1e3, 3e3), ("$3,000 to 10,000", 3e3, 1e4), ("$10,000 to 50,000", 1e4, 5e4), ("$50,000+", 5e4, 1e12), ("$3,000+ = the old list", 3e3, 1e12)):
        print(line(n, [x for x in B if a <= x["v"] < b]))
    print("\nBy whole-game volume"); print(hd)
    for n, a, b in (("under $10,000", 0, 1e4), ("$10,000 to 100,000", 1e4, 1e5), ("$100,000+", 1e5, 1e12)):
        print(line(n, [x for x in B if a <= x["vall"] < b]))
    print("\nBy price"); print(hd)
    for a, b in ((.15, .22), (.22, .27), (.27, .32), (.32, .5)):
        print(line(f"{100 * a:.0f} to {100 * b:.0f}c", [x for x in B if a <= x["q"] < b]))
    print("\nBy month"); print(hd)
    for m in sorted({time.strftime("%Y-%m", time.gmtime(x["ko"])) for x in B}):
        print(line(m, [x for x in B if time.strftime("%Y-%m", time.gmtime(x["ko"])) == m]))
    T = {}
    for f in glob.glob(DIR + "/t_*.json.gz"):
        T.update(json.load(gzip.open(f, "rt")))
    if T:
        q = {b["s"]: b for b in B}; r = []; no = 0
        for s, tr in T.items():
            if s not in q:
                continue
            x = next((t for t in sorted(tr) if t[3] == 1), None)
            if not x:
                no += 1; continue
            r.append((s, x[1]))
        print("\nReal first buys: random games in the band", len(r) + no, "no buyer in 12 h", no); print(hd)
        d = sorted(p - q[s]["p"] + .02 for s, p in r)
        for e in (0, .01, .02):
            o = []
            for s, p in r:
                p = min(.99, p + e); f = G[s]["fee"] or 0; c = p + f * p * (1 - p); o.append(dict(q[s], pnl=G[s]["y"] / c - 1))
            print(line(f"first real buy, {e * 100:.0f}c worse", o))
        print("first real buy minus the chart: middle", round(100 * d[len(d) // 2], 2), "c, average", round(100 * sum(d) / len(d), 2), "c")


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
