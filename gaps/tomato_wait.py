#!/usr/bin/env python3
"""Waiting offer on the nearly sure side of a Rotten Tomatoes rung. Local, no network. python3 gaps/tomato_wait.py sweep|..."""
import bisect, collections, os, sys, time
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import tomato_test as X
H = 3600


def sim(F, h0=24, h1=0, lo=.90, hi=.98, rung=25.0, film=1e9, extra=0.0, never=False, ok=None, maxgap=.10, back=2, share=1.0, late=60, sides=(True, False), log=None):
    """All rungs of a film together, hour by hour, so a cap per film holds in time order. never=True: only contracts sold
    strictly below our price count. share: part of the contracts we get. One hourly bid stands from `late` s after the look to the next look."""
    out = []
    for f in F:
        spent, got = 0.0, {}
        for h in range(int(h0), int(h1), -1):
            ev = []
            for m in f["ms"]:
                t = m["close"] - h * H
                if t < m["open"] + H:
                    continue
                q = X.quote(m, t, back=back * H)
                if not q or q[1] - q[0] > maxgap + 1e-9:
                    continue
                g = q[1] - q[0]
                for yes in sides:
                    bb = q[0] if yes else 1 - q[1]
                    front = g >= .02 - 1e-9
                    p = round(bb + (.01 if front else 0), 2)
                    if not lo - 1e-9 <= p <= hi + 1e-9 or (ok and not ok(f, m, t, yes, p)):
                        continue
                    tt = m.setdefault("tt", [x[0] for x in m["tr"]])
                    for k in range(bisect.bisect_left(tt, t + late), bisect.bisect_left(tt, t + H)):
                        _, yp, n, ty = m["tr"][k]
                        if ty != (0 if yes else 1):
                            continue
                        pp = yp / 1000 if yes else 1 - yp / 1000
                        if pp < p - 1e-9 or (front and not never and pp <= p + 1e-9):
                            ev.append((tt[k], n * share, m, yes, p))
            for t, n, m, yes, p in sorted(ev, key=lambda x: x[0]):
                a = got.setdefault((m["t"], yes), [0.0, 0.0, t, m, h])
                if log is not None:
                    log.append((t, n, m, yes, p, f, h))
                n = min(n, (rung - a[1]) / p, (film - spent) / p)
                if n * p < .05:
                    continue
                a[0] += n; a[1] += n * p; spent += n * p
        for (k, yes), (n, c, t, m, h) in got.items():
            if c >= 1:
                out.append({"ev": f["key"], "t": t, "end": f["end"], "cost": c + n * extra, "sh": n, "px": c / n, "pay": n if yes == m["yes"] else 0.0,
                            "win": yes == m["yes"], "m": k, "yes": yes, "h": h, "f": f})
    return out


def bank(F, h0, h1, lo, hi, rung, film, cap=300.0, never=False, extra=0.0, ok=None, back_h=3, **kw):
    """Same offers, all films together in time order with one bank: money comes back back_h hours after the read."""
    ev = []
    for f in F:
        for b in sim([f], h0, h1, lo, hi, rung=1e9, never=never, ok=ok, log=ev, **kw):
            pass
    ev.sort(key=lambda x: x[0])
    got, open_, fs, skipped = {}, {}, collections.Counter(), 0
    for t, n, m, yes, p, f, h in ev:
        out = sum(c for e, c in open_.values() if e + back_h * H > t)
        a = got.setdefault((m["t"], yes), [0.0, 0.0, t, m, h, f])
        want = min(n * p, rung - a[1], film - fs[id(f)])
        c = min(want, cap - out)
        if want >= .5 and c < want - .01:
            skipped += 1
        if c < .5:
            continue
        a[0] += c / p; a[1] += c; fs[id(f)] += c
        open_[m["t"], yes] = (m["close"], a[1])
    B = [{"ev": f["key"], "t": t, "end": m["close"], "cost": c + n * extra, "sh": n, "px": c / n, "pay": n if yes == m["yes"] else 0.0, "win": yes == m["yes"], "m": k, "yes": yes, "h": h, "f": f}
         for (k, yes), (n, c, t, m, h, f) in got.items() if c >= 1]
    B.sort(key=lambda b: b["t"])
    return B, skipped


def usd(B, F):
    d = (F[-1]["end"] - F[0]["end"]) / 86400
    wk = collections.Counter()
    for b in B:
        wk[int(b["end"] // (7 * 86400))] += b["cost"]
    top = sorted(wk.values(), reverse=True)
    pl = collections.Counter()
    for b in B:
        pl[int(b["end"] // 86400)] += b["pay"] - b["cost"]
    return f"   $ a day {sum(b['pay'] - b['cost'] for b in B) / d:.2f} | out in a week: middle {top[len(top) // 2]:.0f} most {top[0]:.0f} | worst day {min(pl.values()):.0f}"


def sweep():
    F = X.films()
    for h0, h1 in ((72, 0), (48, 0), (36, 0), (24, 0), (12, 0)):
        for lo, hi in ((.80, .89), (.90, .95), (.90, .98), (.96, .98), (.85, .98)):
            X.show(f"{h0}-{h1}h {lo}-{hi}", sim(F, h0, h1, lo, hi))
            X.show("      never first", sim(F, h0, h1, lo, hi, never=True))
    for r in (10, 25, 50, 100, 200, 500):
        for never in (False, True):
            B = sim(F, 24, 0, .9, .98, rung=r, never=never)
            X.show(f"24-0 .90-.98 rung ${r} {'never' if never else ''}", B); print(usd(B, F))
    for s in ((True,), (False,)):
        X.show(f"side yes={s[0]}", sim(F, 48, 0, .9, .98, sides=s))
    for g in (.02, .05, .2):
        X.show(f"max gap {g}", sim(F, 48, 0, .9, .98, maxgap=g))


def banks():
    F = X.films()
    for h0 in (24, 36, 48, 72):
        for lo, hi in ((.90, .98), (.90, .96), (.85, .98)):
            for rung, film in ((50, 100), (75, 150), (100, 100), (100, 200)):
                B, k = bank(F, h0, 0, lo, hi, rung, film, never=True)
                X.show(f"bank {h0}h {lo}-{hi} rung {rung} film {film}", B); print(usd(B, F), "skipped fills", k)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
