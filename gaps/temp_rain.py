"""Kalshi daily rain in 22 cities (KXRAIN): buy or wait on the nearly sure side late in the day. python3 gaps/temp_rain.py pick|sealed. Research only."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import temp, temp_look as K, temp_sim as T


def rows(which):
    w, out = temp.wx(), []
    for tk, v in temp.load("rt_" + which).items():
        m, qt = v["m"], [x[0] for x in v["q"]]
        E, d = m["close"], w.kday(m["e"])
        for h in range(5, 24):                       # hour of the local standard day
            t = E - (24 - h) * 3600
            b, a = K.quote(v["q"], qt, t)
            if b is None or a is None or a <= b:
                continue
            for side in (1, 0):
                bid, ask = (b, a) if side else (1 - a, 1 - b)
                if not .85 <= bid <= .985:
                    continue
                gap = round((ask - bid) * 100)
                px = round(bid * 1000) + (10 if gap >= 2 else 0)
                cq = t + 3600
                for j in range(len(qt)):
                    if t < qt[j] <= t + 3600:
                        bb, aa = v["q"][j][1:]
                        x = aa if side else (1 - bb if bb is not None else None)
                        if x is not None and x <= ask - .0295:
                            cq = qt[j] + 60
                            break
                ft, fn = K.fills(v["tr"], side, t + 30, min(cq, t + 3600), px, gap < 2)
                # buying now: what buyers of this side really got within 15 minutes at the offer or at most 1c above it
                got = [x for x in v["tr"] if t + 30 < x[0] <= t + 900 and x[3] == side and (x[1] if side else 1000 - x[1]) <= ask * 1000 + 10.5]
                out.append(dict(t=t, tk=tk, st=tk.split("-")[-1], d=d, kind="rain", h=h, side=side, bid=bid, ask=ask, px=px / 1000, ft=ft, fn=fn, nb=sum(x[2] for x in got),
                                win=int((m["res"] == "yes") == bool(side))))
    return out


if __name__ == "__main__":
    R = rows(sys.argv[1])
    print(len(R), "looks", len({r["d"] for r in R}), "days")
    g = lambda r: round((r["ask"] - r["bid"]) * 100)
    B = [dict(r, px=r["ask"] + .07 * r["ask"] * (1 - r["ask"]) + .005, ft=r["t"], fn=r["nb"]) for r in R if r["ask"] <= .985]
    for n, X in (("wait", R), ("buy", B)):
        T.line(X, n + " both sides", lambda r: 1)
        for s in (0, 1):
            T.line(X, f"{n} side {'Yes' if s else 'No'}", lambda r: r["side"] == s)
        for a, b in ((5, 9), (10, 13), (14, 18), (19, 23)):
            T.line(X, f"{n} No h{a}-{b}", lambda r: r["side"] == 0 and a <= r["h"] <= b)
        for G in (2, 4):
            T.line(X, f"{n} No gap>={G}", lambda r: r["side"] == 0 and g(r) >= G)
        T.line(X, f"{n} No bid 90+", lambda r: r["side"] == 0 and r["bid"] >= .9)
