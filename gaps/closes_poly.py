#!/usr/bin/env python3
"""Gap 3, Polymarket stock closes: wait with a bid on the nearly sure side in the last hours. Offline, uses bt_cache/stk
(5-minute steps, no buyer/seller flag). A fill counts only when a later step traded BELOW our bid."""
import collections, math, os, sys
sys.path.insert(0, os.getcwd())
import stocks

ms, tp, D, n, bad = stocks.load()
ev = sorted({(m["end"], m["ev_slug"]) for m in ms.values()})
cut = ev[len(ev) * 2 // 3][0]
import time
print(len(ms), "markets", len(ev), "events", time.strftime("%F", time.gmtime(ev[0][0])), "picking to", time.strftime("%F", time.gmtime(cut)))
SEALED = os.environ.get("SEALED") == "1"


def test(H, lo, hi, below=0.0, hold=1e9):
    g = collections.defaultdict(lambda: [0.0, 0.0]); sig = f = lost = 0
    for k, m in ms.items():
        if (m["end"] >= cut) != SEALED:
            continue
        b = (tp.get(k) or {}).get("b") or []
        t = m["end"] - H * 3600
        p = stocks._price(b, t, 2 * 3600)
        if p is None:
            continue
        yes = p >= 0.5
        q = p if yes else 1 - p
        if not lo <= q < hi:
            continue
        sig += 1
        bid = round(q - below, 3)
        ok = [x for x in b if t <= x[0] < min(m["end"], t + hold) and (x[3] if yes else 1 - x[4]) < bid - 0.0009]
        if not ok:
            continue
        f += 1
        win = (m["final"][0] == 1.0) == yes
        lost += not win
        a = g[m["ev_slug"]]
        a[0] += 10; a[1] += (10 / bid if win else 0) - 10
    C = sum(a[0] for a in g.values()); W = sum(a[1] for a in g.values())
    if not C: return f"{sig} -"
    r = W / C; se = math.sqrt(sum((a[1] - r * a[0]) ** 2 for a in g.values())) / C
    return f"{100*r:+.2f} [{r/se if se else 0:+.1f}] {f}/{sig} lost {lost}"


for lo, hi in ((.8, .9), (.9, .95), (.95, .98), (.98, .9995)):
    for below in (0, .01, .02):
        print(lo, hi, "bid under last price by", below, " | ".join(f"{H}h {test(H, lo, hi, below)}" for H in (6, 4, 2, 1, .5, .25)))
