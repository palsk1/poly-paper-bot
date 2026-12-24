#!/usr/bin/env python3
"""Gap 4: Rule 1's gaps in our own same-second recording. python3 -m gaps.linked_live a|b <live file>
a: Kalshi from the minute recorder (read second known), Polymarket every 2 s from the live file (24 Dec 03:52-06:43 UTC run,
   which had no Kalshi books); b: both sites and Binance every 2 s from the live file (second run)."""
import bisect
import collections
import glob
import gzip
import json
import sys
from statistics import median

from gaps.linked_books import parse
from gaps.linked_poly import fair, pslug


def load(path):
    p, k, s15, bn, reads = collections.defaultdict(list), collections.defaultdict(list), {}, collections.defaultdict(list), []
    now, line = {"P": 0, "K": 0, "B": 0}, {}
    for ln in gzip.open(path, "rt"):
        x = json.loads(ln)
        if x["k"] == "r":
            now[x["w"]] = x["b"]
            if x["w"] == "P":
                reads.append(x["b"])
        elif x["k"] == "P":
            p[x["t"]].append((now["P"], x["b"], x["a"]))
        elif x["k"] == "K" and "," not in x["t"]:
            k[x["t"]].append((now["K"], x["yb"], x["nb"]))
        elif x["k"] == "B":
            bn[x["t"][1:]].append((now["B"], x["p"]))
        elif x["k"] == "km":
            line[x["t"]] = (x["s"], x["cl"])
    return p, k, line, bn, reads


def at(v, t):
    i = bisect.bisect_right([x[0] for x in v], t) - 1
    return v[i] if i >= 0 else None


def basis(line, px):
    """middle of (round's start price / Binance at that second) per coin."""
    g = collections.defaultdict(list)
    for tk, (s, cl) in line.items():
        if "15M" in tk and s:
            c = tk[2:5]
            q = px(c, cl - 900)
            if q:
                g[c].append(s / q)
    return {c: median(v) for c, v in g.items()}, {c: len(v) for c, v in g.items()}


def main(mode, path):
    p, k, line, bn, reads = load(path)
    looks = []                                   # (time, {(coin, close): [(strike, bid, ask)]})
    if mode == "a":
        sp, rounds = {}, collections.defaultdict(list)
        cur = {}
        for f in sorted(glob.glob("bt_cache/rec_linked/rec-20261224-*.gz")):
            for ln in gzip.open(f, "rt"):
                x = json.loads(ln)
                if x["k"] == "spot":
                    sp[x["t"]] = x["px"]
                elif x["k"] == "kbook":
                    rounds[x["t"]].append(x)
        px = lambda c, t: next((sp[u][c + "USDT"] for u in range(int(t) - 5, int(t) + 60) if u in sp), None)
        for t in sorted(rounds):
            g, tk = collections.defaultdict(list), 0
            for x in rounds[t]:
                cur[x["tk"]] = (t, x)
            for t0, x in cur.values():
                q = parse(x["tk"])
                if q and q[1] == "D" and q[3][0] == "T" and t - t0 < 200 and q[2] > t:
                    g[q[0], q[2]].append((float(q[3][1:]), x["yb"][0][0] if x["yb"] else 0.0, 1 - x["nb"][0][0] if x["nb"] else 1.0))
                    tk = max(tk, x["t"] + x.get("rt", 0) if t0 == t else 0)
            if tk:
                looks.append((tk, g))
    else:
        px = lambda c, t: (at(bn[c], t + 2) or (0, None))[1]
        for t in reads:
            g = collections.defaultdict(list)
            for tk, v in k.items():
                q = parse(tk)
                if q and q[1] == "D" and q[3][0] == "T" and q[2] > t:
                    z = at(v, t + 0.5)
                    if z and t - z[0] < 60:
                        pass
                    if z:
                        g[q[0], q[2]].append((float(q[3][1:]), z[1][0][0] if z[1] else 0.0, 1 - z[2][0][0] if z[2] else 1.0))
            looks.append((t, g))
    bs, nb = basis(line, px)
    print("Kalshi looks", len(looks), "Polymarket reads", len(reads), "price gap Kalshi / Binance", bs, nb)
    slugs = {s: pslug(s) for s in p if pslug(s) and pslug(s)[3] == "hour"}
    ed, hit = [], collections.defaultdict(list)
    for t, g in looks:
        if not reads or not reads[0] <= t <= reads[-1]:
            continue
        for s, (c, K, cl, _) in slugs.items():
            if (c, cl) not in g or cl - t < 60 or c not in bs:
                continue
            fr, b = fair(g[c, cl], K * bs[c]), at(p[s], t)
            if fr is None or not b:
                continue
            for side, q, f in (("yes", b[2], fr), ("no", [[1 - z[0], z[1]] for z in b[1]], 1 - fr)):
                if q and q[0][1] >= 5 and 0.02 <= q[0][0] <= 0.98:
                    e = f - q[0][0] - 0.01 * q[0][0] * (1 - q[0][0])
                    ed.append(e)
                    if e > 0.05:
                        hit[s, side].append((t, q[0][0], q[0][1], round(f, 3)))
    ed.sort()
    print(len(ed), "offers compared; cheap by (dollars): middle", round(ed[len(ed) // 2], 3) if ed else None, "| 2c+", sum(e > .02 for e in ed), "| 3c+", sum(e > .03 for e in ed), "| 5c+", sum(e > .05 for e in ed))
    for (s, side), v in sorted(hit.items(), key=lambda z: z[1][0][0]):
        ep, st = [], None                        # stretches
        for h in v:
            if st and h[0] - st[-1][0] <= (100 if mode == "a" else 5):
                st.append(h)
            else:
                st = [h]
                ep.append(st)
        for st in ep:
            t0, p0 = st[0][0], st[0][1]
            life = next((r - t0 for r in reads if r > t0 and ((lambda q: not q or q[0][0] > p0 + 1e-9)(
                at(p[s], r)[2] if side == "yes" else [[1 - z[0], z[1]] for z in at(p[s], r)[1]]))), None)
            print(f"  {int(t0) % 86400 // 3600:02d}:{int(t0) % 3600 // 60:02d}:{int(t0) % 60:02d} {s[:44]:44s} {side:3s} offer {p0:.3f} fair {st[0][3]:.3f} shares {st[0][2]:.0f}; gap seen {len(st)} looks / {st[-1][0] - t0:.0f} s; offer itself stood {life if life is None else round(life)} s")


if __name__ == "__main__":
    main(*sys.argv[1:3])
