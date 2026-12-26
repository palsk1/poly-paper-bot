#!/usr/bin/env python3
"""Gap 4 (a): pairs of Kalshi crypto bets with the same end and the same settle number that must pay $1 (or $2),
priced on our recorder's real books with sizes. python3 gaps/linked_books.py <folder of linked_rec.py extract>"""
import collections
import datetime as dt
import glob
import gzip
import json
import math
import re
import sys

MON = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}
KR = re.compile(r"^KX(BTC|ETH|SOL|XRP|DOGE|BNB|HYPE|NEAR|ZEC)(D|15M|E|MAXH|MINH)?-(?:[A-Z]+-)?(\d\d)([A-Z]{3})(\d\d)(\d\d)(\d\d)?-(.+)$")


def parse(tk):
    m = KR.match(tk)
    if not m:
        return None
    coin, kind, y, mo, d, h, mi, s = m.groups()
    et = dt.datetime(2000 + int(y), MON[mo], int(d), int(h) % 24, int(mi or 0), tzinfo=dt.timezone.utc)
    off = 5 if et >= dt.datetime(2026, 11, 1, 1, tzinfo=dt.timezone.utc) else 4
    return coin, kind or "R", int(et.timestamp()) + off * 3600, s


def fee(n, p):
    return math.ceil(round(7 * n * p * (1 - p), 6)) / 100


def top(b, side):
    """(price, size) to BUY side now."""
    q = b["nb"] if side == "y" else b["yb"]
    return (round(1 - q[0][0], 4), q[0][1]) if q else None


def scan(files, strikes, max_age=0):
    out, looks = [], collections.Counter()
    for f in files:
        cur = {}
        rounds = collections.defaultdict(list)
        for ln in gzip.open(f, "rt"):
            x = json.loads(ln)
            if x["k"] == "kbook":
                rounds[x["t"]].append(x)
        for t in sorted(rounds):
            for x in rounds[t]:
                p = parse(x["tk"])
                if p:
                    cur[x["tk"]] = (x, p)
            g = collections.defaultdict(list)
            for tk, (x, p) in cur.items():
                if p[2] > t and t - x["t"] <= max_age * 60 and (p[2] - t) <= 3 * 3600:
                    g[p[0], p[2]].append((x, p))
            for (coin, cl), bs in g.items():
                up = []            # (strike, book, kind): Yes when the end is above the strike
                mx, mn = [], []
                for x, (_, kind, _, s) in bs:
                    if kind == "D" and s[0] == "T":
                        up.append((float(s[1:]), x, "D"))
                    elif kind == "15M" and x["tk"] in strikes:
                        up.append((strikes[x["tk"]], x, "15M"))
                    elif kind in ("MAXH", "MINH"):
                        k = int(s) / (100 if coin in ("BTC", "ETH") else 100)
                        (mx if kind == "MAXH" else mn).append((k, x, kind))
                up.sort(key=lambda z: z[0])

                def pair(a, sa, b, sb, name):
                    looks[name] += 1
                    p, q = top(a, sa), top(b, sb)
                    if not p or not q or p[0] + q[0] >= 1:
                        return
                    n = int(min(p[1], q[1], 300))
                    if n < 1:
                        return
                    c = n * (p[0] + q[0]) + fee(n, p[0]) + fee(n, q[0])
                    out.append(dict(t=t, cl=cl, coin=coin, name=name, a=a["tk"], sa=sa, b=b["tk"], sb=sb, pa=p[0], pb=q[0], n=n,
                                    win=round(n - c, 2), drt=abs((a["t"] + (a.get("rt") or 0)) - (b["t"] + (b.get("rt") or 0)))))
                for i in range(len(up)):
                    for j in range(i + 1, len(up)):
                        if "15M" in (up[i][2], up[j][2]) or j == i + 1:
                            nm = "15-minute + hourly" if up[i][2] != up[j][2] else "hourly rung + rung"
                            pair(up[i][1], "y", up[j][1], "n", nm)
                for k, x, _ in mx:                     # highest in the hour above k is Yes whenever the end is above k
                    c = [u for u in up if u[0] >= k]
                    if c:
                        pair(x, "y", c[0][1], "n", "hour high + end")
                for k, x, _ in mn:
                    c = [u for u in up if u[0] <= k]
                    if c:
                        pair(x, "y", c[-1][1], "y", "hour low + end")
    return out, looks


if __name__ == "__main__":
    import kcrypto as kc
    st = {}
    for c in ("BTC", "ETH", "SOL", "XRP", "DOGE", "BNB", "HYPE", "NEAR", "ZEC"):
        for d in ("bt_cache/kc", "bt_cache/khr/kc15"):
            for m in kc.rjson(f"{d}/markets_KX{c}15M.json.gz") or []:
                st[m["t"]] = m["strike"]
    files = sorted(glob.glob(sys.argv[1] + "/*.gz"))
    if len(sys.argv) > 2:
        files = [f for f in files if sys.argv[2] <= f.split("rec-")[1][:8] <= sys.argv[3]]
    out, looks = scan(files, st)
    print(len(files), "hour files", dict(looks))
    by = collections.defaultdict(list)
    for o in out:
        by[o["name"]].append(o)
    for nm, v in by.items():
        for lab, w in (("before fees under $1", v), ("after fees", [o for o in v if o["win"] > 0]), ("after fees, read within 1 s", [o for o in v if o["win"] > 0 and o["drt"] <= 1]),
                       ("after fees, 1 s, 3+ min left", [o for o in v if o["win"] > 0 and o["drt"] <= 1 and o["cl"] - o["t"] >= 180])):
            print(f"{nm:22s} {lab:32s} {len(w):5d} looks, {len({(o['a'], o['b']) for o in w}):5d} pairs, sum ${sum(o['win'] for o in w):8.2f}, contracts middle {sorted(o['n'] for o in w)[len(w) // 2] if w else 0}")
        for o in sorted([o for o in v if o["win"] > 0 and o["drt"] <= 1], key=lambda o: -o["win"])[:8]:
            print("    ", dt.datetime.fromtimestamp(o["t"], dt.timezone.utc).strftime("%d %b %H:%M"), (o["cl"] - o["t"]) // 60, "min", o["a"], o["sa"], o["pa"], "|", o["b"], o["sb"], o["pb"], "n", o["n"], "win", o["win"], "drt", o["drt"])
