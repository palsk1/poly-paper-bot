"""Why do three looks win and looks every 5 minutes less? Minute quotes (last 4 h) on the whole history + the real books on the new nights."""
import sys, collections, bisect; sys.path[:0] = ["gaps"]
import killg as K, killg_books as B

class Mins:
    """same face as Books, one-level 'books' from the 1-minute quotes"""
    def __init__(s, ms, start_from_hour=True):
        s.q = {}
        for f in ("KXAAAGASD", "KXAAAGASW", "KXDIESELD"):
            for tk, v in K.L(f"min_{f}.json.gz").items(): s.q[tk] = sorted(v)
        s.h = {m["tk"]: m["c"] for m in ms}; s.fix = {m["tk"]: m["scaled"] for m in ms}
        for tk, v in s.q.items():
            mx = max([z for x in v for z in x[1:3] if z is not None], default=0)
            if mx <= 0.0101 and s.fix.get(tk): s.q[tk] = [[x[0]] + [None if z is None else z * 100 for z in x[1:3]] for x in v]
        s.T = {k: [x[0] for x in v] for k, v in s.q.items()}
    def at(s, tk, t, age=None):
        j = bisect.bisect_right(s.T.get(tk, []), t) - 1
        x = s.q[tk][j] if j >= 0 else None
        h = K.quote(s.h.get(tk, []), t)
        if h and (x is None or h[0] > x[0]): x = h
        if not x: return None
        y, a = round((x[1] or 0) * 1000), round((x[2] if x[2] else 1) * 1000)
        return (x[0], {y: 1e9} if y else {}, {1000 - a: 1e9} if a < 1000 else {}, "")

if __name__ == "__main__":
    ms = [m for m in K.load() if m["s"] != "KXDIESELW"]
    mn = Mins(ms); bk = B.Books()
    c = collections.Counter()
    for m in ms:
        for t in B.every(m, 300):
            b = bk.at(m["tk"], t)
            if not b: continue
            q = mn.at(m["tk"], t)
            if not q: c["no quote"] += 1; continue
            d = max(abs(max(b[i], default=0) - max(q[i], default=0)) for i in (1, 2)); 
            inb = B.book_order(b) is not None
            c[("in band " if inb else "") + ("same" if d <= 1 else "1c" if d <= 10 else "more")] += 1
    print("minute quote v real book", dict(c))
    for nm, sub in (("all", ms), ("before 10 Nov", [m for m in ms if m["close"] < 1794286800]), ("from 10 Nov", [m for m in ms if m["close"] >= 1794286800])):
        for lab, tf, st in (("3 looks", B.hourly, 3600), ("every 30 min", lambda m: B.every(m, 1800), 1800), ("every 5 min", lambda m: B.every(m, 300), 300), ("every 1 min", lambda m: B.every(m, 60), 60)):
            r, _ = B.sim(sub, mn, tf, st, queue=True); r = B.merge(r); K.show(r, f"{nm} {lab}")
