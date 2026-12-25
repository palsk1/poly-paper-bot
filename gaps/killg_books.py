"""Rule G on the recorder's real order books (full hour files, all four ladders), with a real queue.
Files: /tmp/killg/rec/*.txt.gz = the kbook / ktrade lines of the ladders, UTC hours 01-04, cut out of the data-YYYYMMDD releases."""
import sys, collections, glob, gzip, json, bisect, datetime as dt; sys.path[:0] = ["gaps"]
import killg as K


def books():
    B, alive, files = collections.defaultdict(list), [], []
    for f in sorted(glob.glob("/tmp/killg/rec/*.txt.gz")):
        first = set()
        for ln in gzip.open(f, "rt"):
            x = json.loads(ln)
            if x["k"] != "kbook": continue
            B[x["tk"]].append((x["t"] + x.get("rt", 0), dict((round(p * 1000), s) for p, s in x["yb"]), dict((round(p * 1000), s) for p, s in x["nb"]), f[-18:-7]))
            alive.append(x["t"])
    for v in B.values(): v.sort(key=lambda z: z[0])
    return B, sorted(set(alive))


class Books:
    def __init__(s):
        s.B, s.al = books(); s.T = {k: [z[0] for z in v] for k, v in s.B.items()}
    def at(s, tk, t, age=420):
        """book known at t; None when the recorder wrote nothing at all in the last `age` seconds or the file is another hour's"""
        i = bisect.bisect_right(s.al, t) - 1
        if i < 0 or t - s.al[i] > age: return None
        j = bisect.bisect_right(s.T.get(tk, []), t) - 1
        if j < 0 or t - s.T[tk][j] > 3900: return None
        return s.B[tk][j]


def book_order(b, lo=850, hi=980):
    yb, nb = b[1], b[2]
    y, n = max(yb, default=0), max(nb, default=0)
    for side, bid, ask, bk in (("yes", y, 1000 - n, yb), ("no", n, 1000 - y, nb)):
        if lo <= bid < hi and bid > 500:
            front = ask - bid >= 20
            px = bid + 10 if front else bid
            return side, px, (0 if front else bk[bid]), bk[bid], bid
    return None


def sim(ms, bk, times, stand, lag=3, rung=25, ladder=150, night=300, queue=True, pull=None, minutes=None, first_only=False):
    """times(m) -> look times. Bid stands `stand` s, or until the next look. Queue ahead must trade first (nobody cancels)."""
    by = collections.defaultdict(list)
    for m in ms: by[K.ny(K.looks(m["close"], "clock")[0]).strftime("%Y-%m-%d")].append(m)
    out, nlook = [], collections.Counter()
    for day, v in sorted(by.items()):
        sp, seen = collections.Counter(), set(); ts = sorted({t for m in v for t in times(m)}); bets = {}
        for t in ts:
            W = []
            wl = collections.Counter()
            for m in sorted(v, key=lambda m: (K.SERIES.index(m["s"]), m["k"])):
                if t not in times(m) or t >= m["close"]: continue
                b = bk.at(m["tk"], t)
                if not b: continue
                nlook[day] += 1
                o = book_order(b)
                if not o: continue
                side, px, ahead, _, bid = o
                if first_only and m["tk"] in seen: continue
                room = min(rung - sp[m["tk"]], ladder - sp[m["ev"]] - wl[m["ev"]], night - sp["N"] - wl["N"])
                n = int(room / px * 1000 + 1e-9)
                if n < 1: continue
                seen.add(m["tk"])
                wl[m["ev"]] += n * px / 1000; wl["N"] += n * px / 1000
                end = min(t + stand, m["close"])
                if pull is not None:   # look again each minute, take the bid away when the best buy fell
                    u = t + 60
                    while u < end:
                        bb = bk.at(m["tk"], u)
                        if bb and max(bb[1 if side == "yes" else 2], default=0) < bid - pull: end = u; break
                        u += 60
                got, q = 0, ahead if queue else 0
                f = None
                for x, c, p in K.sells(m, side, px, t + lag, end, False):
                    if p == px:
                        u = min(q, c); q -= u; c -= u
                    # a sale below our price means everything at ours is gone
                    else: q = 0
                    if c > 0: got += c; f = f or x
                    if got >= n: break
                got = min(n, got)
                m.setdefault("bb", []).append((t, side, px, ahead, n, got))
                if got > 0: W.append((m, side, px, got, f, t, ahead))
            for m, side, px, got, f, t0, ahead in W:
                c = got * px / 1000
                for k in (m["tk"], m["ev"], "N"): sp[k] += c
                w = m["res"] == side
                out.append(dict(tk=m["tk"], s=m["s"], ev=m["ev"], day=day, side=side, cost=c, n=got, win=w, pnl=(got if w else 0) - c, t=t0, px=px, first=f, ahead=ahead, k=m["k"], v=m["v"], join=ahead > 0))
    return out, nlook


def merge(bs):
    o = {}
    for b in bs:
        x = o.setdefault((b["tk"], b["side"]), dict(b, cost=0, n=0, pnl=0))
        for k in ("cost", "n", "pnl"): x[k] += b[k]
    return list(o.values())


def hourly(m, off=0): return [t + off for t in K.looks(m["close"], "clock")]
def every(m, step): a = K.looks(m["close"], "clock")[0]; return list(range(a, min(m["close"], a + 3 * 3600), step))


if __name__ == "__main__":
    ms = [m for m in K.load() if K.ny(m["close"]).strftime("%Y-%m-%d") >= "2026-11-09"]
    bk = Books(); print("rungs with books", collections.Counter(k.split("-")[0] for k in bk.B))
    # do quotes agree?
    c = collections.Counter()
    for m in ms:
        for t in hourly(m):
            b, q = bk.at(m["tk"], t), K.quote(m["c"], t)
            if b and q and t < m["close"]:
                y, a = max(b[1], default=0), 1000 - max(b[2], default=0)
                d = max(abs(y - round((q[1] or 0) * 1000)), abs(a - round((q[2] or 1) * 1000)))
                c[m["s"], "same" if d <= 1 else "1c" if d <= 10 else "more"] += 1
    print("hourly quote v real book", dict(c))
    day_ok = collections.Counter()
    r, nl = sim(ms, bk, hourly, 3600)
    print("nights with looks", len(nl))
    K.show(merge(r), "books, 3 looks, 1h, queue")
    days = set(nl)
    keep = [m for m in ms if K.ny(K.looks(m["close"], "clock")[0]).strftime("%Y-%m-%d") in days and any(bk.at(m["tk"], t) for t in hourly(m))]
    K.show(K.run(keep, "clock"), "hourly quotes, same rungs")
    for off in range(0, 3600, 600): 
        r, _ = sim(ms, bk, lambda m: hourly(m, off), 3600 if off == 0 else 3600); K.show(merge(r), f" 3 looks at +{off//60} min")
    for s in K.SERIES:
        r, _ = sim([m for m in ms if m["s"] == s], bk, hourly, 3600); K.show(merge(r), "  3 looks " + s)
    for st in (60, 300, 600, 1800):
        r, _ = sim(ms, bk, lambda m: every(m, st), st); K.show(merge(r), f"every {st} s, stands till next")
        r, _ = sim([m for m in ms if m["s"] == "KXAAAGASD"], bk, lambda m: every(m, st), st); K.show(merge(r), f"   daily gas only")
    r, _ = sim(ms, bk, hourly, 3600, pull=0); K.show(merge(r), "3 looks, pull when best falls")
    r, _ = sim(ms, bk, hourly, 3600, pull=20); K.show(merge(r), "3 looks, pull when falls 3c+")
