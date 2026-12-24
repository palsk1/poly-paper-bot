"""Buy-now control, stale prints, monthly ladders on their last evening (never used), fresh evening of 23 Dec."""
import sys, collections, math; sys.path[:0] = ["gaps"]
import killg as K, killg_books as B
ms = K.load()
def fee(p, n, r=.07): return math.ceil(r * n * p * (1 - p) * 100 - 1e-9) / 100
def taker(ms, qf, lo=850, hi=980, extra=0, h=(0, 1, 2)):
    out, seen = [], set()
    for m in ms:
        lk = K.looks(m["close"], "clock")
        for i in h:
            q = qf(m, lk[i])
            if not q or lk[i] < m["open"] or lk[i] >= m["close"] or m["tk"] in seen: continue
            for side, b, a, sz in q:
                if lo <= b < hi and a + extra <= 990 and b > 500:
                    p = (a + extra) / 1000; n = min(int(25 / p), sz)
                    if n < 1: continue
                    c = n * p + fee(p, n); w = m["res"] == side; seen.add(m["tk"])
                    out.append(dict(day=K.ny(lk[0]).strftime("%Y-%m-%d"), s=m["s"], cost=c, win=w, pnl=(n if w else 0) - c))
    return out
def hq(m, t):
    q = K.quote(m["c"], t)
    if not q: return None
    y, a = round((q[1] or 0) * 1000), round((q[2] or 1) * 1000)
    return [("yes", y, a, 1e9), ("no", 1000 - a, 1000 - y, 1e9)]
if __name__ == "__main__":
    K.show(taker(ms, hq), "buy now at the ask, fee paid"); K.show(taker(ms, hq, extra=10), "  1c worse")
    K.show([x for x in taker(ms, hq) if x["day"] >= "2026-11-09"], "  from 9 Nov")
    bk = B.Books()
    def rq(m, t):
        b = bk.at(m["tk"], t)
        if not b: return None
        y, n = max(b[1], default=0), max(b[2], default=0)
        return [("yes", y, 1000 - n, b[2].get(n, 0)), ("no", n, 1000 - y, b[1].get(y, 0))]
    K.show(taker(ms, rq), "  real books, real size at the ask")
    num = {}
    for m in ms:
        try: num["gas" if "GAS" in m["s"] else "dsl", K.ny(m["close"] - 7300).strftime("%Y-%m-%d")] = float(m["v"])
        except (ValueError, TypeError): pass
    import datetime as dt
    for f in ("gas", "dsl"):
        z = [d for (g, d), v in num.items() if g == f and num.get((f, str(dt.date.fromisoformat(d) - dt.timedelta(1)))) == v]
        print("same number as the day before", f, sorted(z), "of", sum(g == f for g, _ in num))
    # misses of the ladder's own middle guess at 10 pm: is the number ever far off?
    li = K.L("list.json.gz")["markets"]; ev = collections.defaultdict(list)
    for m in ms: ev[m["ev"]].append(m)
    mi = collections.defaultdict(list)
    for e, v in ev.items():
        v.sort(key=lambda m: m["k"]); t = K.looks(v[0]["close"], "clock")[1]; P = []
        for m in v:
            q = K.quote(m["c"], t)
            if q: P.append((m["k"], ((q[1] or 0) + (q[2] or 1)) / 2))
        for (k1, p1), (k2, p2) in zip(P, P[1:]):
            if p1 >= .5 > p2:
                g = k1 + (p1 - .5) / (p1 - p2) * (k2 - k1)
                try: mi[v[0]["s"]].append((round(100 * (float(v[0]["v"]) - g), 2), e))
                except (ValueError, TypeError): pass
                break
    for s, v in mi.items():
        a = sorted(abs(x) for x, _ in v); print(s, "number minus ladder guess at 10 pm, cents: middle", a[len(a) // 2], "worst tenth", a[int(len(a) * .9)], "biggest", sorted(v, key=lambda x: -abs(x[0]))[:5])
    # monthly ladders, last evening only, waiting fee charged
    K.SERIES[:] = ["KXAAAGASM", "KXDIESELMON"]
    mm = K.load(); r = K.run(mm, "clock")
    for x in r: x["pnl"] -= fee(x["px"] / 1000, x["n"], .0175); 
    print("monthly rungs", len(mm), "ladders", len({m["ev"] for m in mm})); K.show(r, "monthly ladders, last evening, fee paid")
    K.show([x for x in r if x["s"] == "KXAAAGASM"], "  gas only")
    print([(x["tk"], x["side"], x["px"], round(x["cost"]), round(x["pnl"], 2), x["v"]) for x in r if not x["win"]])
