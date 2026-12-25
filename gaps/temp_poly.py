"""Polymarket daily temperature, waiting on the nearly settled side; picking-days sample from temp.ptapes. No order books in history:
best bid = newest real sale into a bid of the last hour, offer = newest real buy. Research only."""
import bisect, math, datetime as dt, os, sys
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot, temp, temp_lib as L


def rows(which="pick", tag="2025-12-27", life=3600):
    ev = {}
    for e in temp.load(f"pev_{which}").values():
        ev.setdefault(e["day"], []).append(e)
    out, noobs, bad, miss, tot = [], 0, 0, {}, {}
    for f in sorted(os.listdir(temp.D)):
        if not f.startswith("pt_") or f[3:13] not in ev:
            continue
        box, d = temp.load(f[:-8]), f[3:13]
        for e in ev[d]:
            if not e["tz"] or not L.station(e["st"], tag)[0]:
                noobs += 1
                continue
            S0 = dt.datetime.fromisoformat(d).replace(tzinfo=ZoneInfo(e["tz"]))
            S, E = int(S0.timestamp()), int((S0 + dt.timedelta(days=1)).timestamp())
            unit = "F" if "F" in e["ms"][0]["lab"] else "C"
            fin = L.state(e["st"], e["kind"], S, E + 299, tag, unit, groups=False)[0]
            for m in e["ms"]:
                v = box.get(m["cid"])
                lo, hi = bot.wx_bucket(m["lab"])[:2]
                if unit == "F":                                 # the bot keeps edges in C
                    lo, hi = round(lo * 1.8 + 32, 3), round(hi * 1.8 + 32, 3)
                lo, hi = (None if lo is None or lo < -200 else math.ceil(lo)), (None if hi is None or hi > 200 else math.floor(hi))   # bot's edges are half degrees
                if not v or m["y"] not in (0.0, 1.0):
                    continue
                if fin is not None:
                    if ((lo is None or fin >= lo) and (hi is None or fin <= hi)) != bool(m["y"]): miss[e["st"]] = miss.get(e["st"], 0) + 1
                    tot[e["st"]] = tot.get(e["st"], 0) + 1
                    bad += ((lo is None or fin >= lo) and (hi is None or fin <= hi)) != bool(m["y"])
                mk = dict(st="between" if lo is not None and hi is not None else "greater" if hi is None else "less",
                          lo=(lo - 1 if hi is None else lo), hi=(hi + 1 if lo is None else hi))
                # every trade seen from the Yes side: (time, yes price, shares, 1 = someone bought Yes / sold No)
                tr = [(t, p if o == 0 else 1 - p, n, int((sd == "B") == (o == 0))) for t, o, sd, p, n in v["tr"]]
                ts = [x[0] for x in tr]
                for h in range(temp.kfirst_hour(e["kind"]) + 1, 24):
                    t = S + h * 3600
                    i = bisect.bisect_right(ts, t)
                    bd = next((x[1] for x in reversed(tr[:i]) if x[3] == 0 and x[0] > t - 3600), None)
                    ak = next((x[1] for x in reversed(tr[:i]) if x[3] == 1 and x[0] > t - 3600), None)
                    best, now, age, n = L.state(e["st"], e["kind"], S, min(t, E + 299), tag, unit, groups=False)
                    if best is None:
                        continue
                    for side in (1, 0):
                        b, a = (bd, ak) if side else (None if ak is None else 1 - ak, None if bd is None else 1 - bd)
                        if b is None or not .80 <= b <= .985:
                            continue
                        px = round(b + .01, 3)
                        ft, fn, bt, bp = None, 0, None, None
                        for x in tr[i:]:
                            if x[0] > t + life:
                                break
                            if x[0] <= t + 30:
                                continue
                            p = x[1] if side else 1 - x[1]
                            if x[3] != side and p < px - 1e-6:
                                fn += x[2]; ft = ft or x[0]
                            if x[3] == side and bp is None:
                                bt, bp = x[0], p
                        ss = L.side_state(mk, e["kind"], side, best)
                        out.append(dict(t=t, tk=m["cid"], st=e["st"], d=d, kind=e["kind"], h=h, side=side, bid=b, ask=a if a is not None and a > b else None, px=px,
                                        ft=ft, fn=fn, buy=bp, state=ss[0], sl=ss[1], best=best, now=now, win=int(m["y"] == side), us=unit == "F", lab=m["lab"], fee=m["fee"]))
    print("events without readings", noobs, "| buckets where our final number and the result differ", bad, "of", sum(tot.values()), {k: f"{v}/{tot[k]}" for k, v in sorted(miss.items(), key=lambda x: -x[1])[:25]})
    return out


if __name__ == "__main__":
    import pickle
    R = rows()
    pickle.dump(R, open("/tmp/gaptemp/poly_rows.pkl", "wb"))
    print(len(R), R[0])
