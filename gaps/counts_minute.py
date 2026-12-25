#!/usr/bin/env python3
"""Gap 8: does rule G depend on looking exactly on the hour, and what does a faster loop do? Uses 1-minute quotes of the last
4 hours (probe gap_counts_min_...).  python3 gaps/counts_minute.py"""
import sys

sys.path[:0] = [".", "gaps"]
import counts_final as F
import counts_lib as L
import counts_wait as W
import khouse

SER = "KXAAAGASD KXAAAGASW KXDIESELD KXDIESELW".split()


def load():
    out = []
    for s in SER:
        mn = khouse.rj(f"{L.DIR}/min_{s}.json.gz", {}) or {}
        for m in L.load(s):
            c = sorted(mn.get(m["t"]) or [])
            if c:
                hi = max([x[1] or 0 for x in c] + [x[2] or 0 for x in c])
                k = 100 if hi < .0101 and any(.03 < y[1] / 1000 < .97 for y in m["tr"]) else 1
                m["c"] = [[x[0], None if x[1] is None else x[1] * k, None if x[2] is None else x[2] * k, 0] for x in c]
                m["ct"] = [x[0] for x in c]
                m["day"] = str(W.evday(m["ev"]))
                out.append(m)
    return out


def sim(ms, off, every, stand, start=180, strict=False, lo=.85, hi=.98, usd=300):
    b = []
    for m in ms:
        plan = (m["close"] + 1800) // 3600 * 3600                   # 23:59 counts as midnight
        x = plan - start * 60 + off * 60
        while x < m["close"]:
            q = L.quote(m, x, 4 * 3600)
            if q:
                for side, bb, a in (("yes", q[0], q[1]), ("no", round(1 - q[1], 4), round(1 - q[0], 4))):
                    if lo <= bb < hi:
                        fr = a - bb >= .0199
                        p = round(bb + .01, 3) if fr else bb
                        got, _ = L.wait_fill(m, side, p, x + 1, min(x + stand * 60, m["close"]), usd / p, fr and not strict)
                        if got:
                            b.append(dict(L.bet(m, side, p, got, x), day=m["day"], s=m["s"], left=(plan - x) / 3600, front=fr))
            x += every * 60
    return b


if __name__ == "__main__":
    ms = load()
    print("rungs with minute quotes", len(ms))
    for off in range(0, 60, 10):
        print(L.line(f"3 looks at :{off:02d}, stands 60 min", F.sized(sim(ms, off, 60, 60)))[:260])
    for ev, st in ((30, 30), (15, 15), (5, 5), (1, 1), (5, 60)):
        for strict in (False, True):
            print(L.line(f"look every {ev}, stands {st}{', only lower sales' if strict else ''}", F.sized(sim(ms, 0, ev, st, strict=strict)))[:260])
    r = sim(ms, 0, 60, 60)
    print(L.line("newest third of nights (from 24 Sep), on the hour", F.sized([x for x in r if x["day"] >= "2026-09-24"])))
