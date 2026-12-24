"""Kalshi daily high/low, late in the day: one row per (market, side, hour look). Picking dates only by default. Research only."""
import bisect, datetime as dt, os, pickle, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import temp, temp_lib as L


def quote(q, ts, t):
    i = bisect.bisect_right(ts, t) - 1
    return q[i][1:] if i >= 0 else (None, None)


def fills(tr, side, t0, t1, px, strict):
    """(first time, contracts) sold into our bid at px (1/1000 dollars) on a side in (t0, t1]."""
    n, first = 0, None
    for ts, yp, c, tk in tr:
        if ts <= t0:
            continue
        if ts > t1:
            break
        if tk == side:                      # the taker bought our side: not selling into us
            continue
        p = yp if side else 1000 - yp
        if p < px or (p == px and not strict):
            n += c
            first = first or ts
    return first, n


def rows(tag="2025-12-27", seal=temp.SEAL, sealed=False, life=3600, cans=None):
    w = temp.wx()
    kst, st, km = w.load("kalshi_stations"), w.load("stations"), temp.load("skm")["m"] if sealed else w.load("kalshi_markets")
    out = []
    for f in sorted(os.listdir(temp.D)):
        if not f.startswith(("sk_", "sd_") if sealed else "kt_"):
            continue
        box = temp.load(f[:-8])
        if f.startswith("sd_"):
            box = {k: v for b in box.values() for k, v in b.items()}
        for s in kst:
            kind = "low" if "LOW" in s else "high"
            for m in km.get(s, []):
                v = box.get(m["t"])
                if not v or not v["q"]:
                    continue
                d = w.kday(m["e"])
                if (d >= seal) != sealed:
                    continue
                S = w.lst_day_start(d, st[kst[s]]["tz"])
                qt = [x[0] for x in v["q"]]
                for h in range(temp.kfirst_hour(kind) + 1, 31):
                    t = S + h * 3600
                    if t >= m["close"]:
                        break
                    b, a = quote(v["q"], qt, t)
                    if b is None or a is None or a <= b:
                        continue
                    best, now, age, n = L.state(kst[s], kind, S, min(t, S + 86400 + 300), tag)
                    for side in (1, 0):
                        bid, ask = (b, a) if side else (1 - a, 1 - b)
                        if not .80 <= bid <= .985:
                            continue
                        gap = round((ask - bid) * 100)
                        px = round(bid * 1000) + (10 if gap >= 2 else 0)
                        ft, fn = fills(v["tr"], side, t + 30, t + life, px, gap < 2)
                        ss = L.side_state(m, kind, side, best) if best is not None else (None, None)
                        # a careful bot: pulls the bid when the thermometer eats the slack, or (60 s late) when the offer has come down 3c
                        cut = t + life
                        if ss[0] == "slack" and ss[1] >= 1:
                            ts, _ = L.station(kst[s], tag)
                            for j in range(bisect.bisect_right(ts, t - L.LAG), bisect.bisect_right(ts, t + life - L.LAG)):
                                z = L.side_state(m, kind, side, L.state(kst[s], kind, S, min(ts[j] + L.LAG, S + 86400 + 300), tag)[0])
                                if z[0] != "slack" or z[1] < 1:
                                    cut = max(t, ts[j] + L.LAG)
                                    break
                        cq = t + life
                        for j in range(bisect.bisect_right(qt, t), bisect.bisect_right(qt, t + life)):
                            bb, aa = v["q"][j][1:]
                            x = aa if side else (1 - bb if bb is not None else None)
                            if x is not None and x <= ask - .0295:
                                cq = v["q"][j][0] + 60
                                break
                        fT = fills(v["tr"], side, t + 30, cut, px, gap < 2)
                        fQ = fills(v["tr"], side, t + 30, min(cut, cq), px, gap < 2)
                        f15 = fills(v["tr"], side, t + 30, min(cut, t + 900), px, gap < 2)
                        out.append(dict(t=t, tk=m["t"], s=s, st=kst[s], d=d, kind=kind, h=h, side=side, bid=bid, ask=ask, px=px / 1000,
                                        ft=ft, fn=fn, fT=fT, fQ=fQ, f15=f15, state=ss[0], sl=ss[1], now=now, best=best, age=age, n=n, win=int((m['res'] == 'yes') == bool(side))))
    return out


if __name__ == "__main__":
    r = rows()
    pickle.dump(r, open("/tmp/gaptemp/rows.pkl", "wb"))
    print(len(r), r[0])
