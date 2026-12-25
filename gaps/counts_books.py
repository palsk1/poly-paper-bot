#!/usr/bin/env python3
"""Gap 8: rule G again, but on the recorder's REAL order books of the daily gas ladder (every 5 minutes, from 10 Nov 2026)
instead of the hourly quotes. Bids at the book seen, stands until the next book of the same rung (at most 10 minutes), fills from the trade list.
  python3 -c "import sources; sources.gasrec_fetch()" first, then python3 gaps/counts_books.py"""
import bisect
import collections
import sys

sys.path[:0] = [".", "gaps"]
import counts_final as F
import counts_lib as L
import counts_wait as W
import sources

if __name__ == "__main__":
    _, books = sources.gasrec_load()
    ms = {m["t"]: m for m in L.load("KXAAAGASD")}
    miss, b, ahead = [], [], []
    for t, bk in books.items():
        m = ms.get(t)
        if not m:
            continue
        ts = [x[0] for x in bk]
        for i, (x, yb, ys, nb, ns) in enumerate(bk):
            left = (m["close"] + 60 - x) / 3600
            if not 0 < left <= 3:
                continue
            for side, bid, size, ask in (("yes", yb, ys, 1 - nb), ("no", nb, ns, 1 - yb)):
                if .85 <= bid < .98:
                    fr = ask - bid >= .0199
                    p = round(bid + .01, 3) if fr else bid
                    end = min(m["close"], ts[i + 1] if i + 1 < len(ts) else x + 600, x + 600)
                    ahead.append(size)
                    for strict in (0, 1):
                        got, _ = L.wait_fill(m, side, p, x + 2, end, 2000 / p, fr and not strict)
                        if got:
                            b.append(dict(L.bet(m, side, p, got, x), left=left, front=fr, day=str(W.evday(m["ev"])), strict=strict))
        for h in range(int(ts[0]) // 3600 * 3600, m["close"], 3600):
            i = bisect.bisect_right(ts, h) - 1
            q = L.quote(m, h)
            if i >= 0 and h - ts[i] < 200 and q:
                miss.append(abs(q[0] - bk[i][1]) + abs(q[1] - (1 - bk[i][3])))
    print("rungs with books", len(books), "| hourly quote against the real book at that time:", len(miss), "looks, same (within 1c)", sum(x <= .0101 for x in miss))
    for s in (0, 1):
        B = F.sized([x for x in b if x["strict"] == s])
        if B:
            print(L.line(f"real books, {'only sales below our price' if s else 'rule'}", B), F.dollars(B))
    lo = min(x["ev"] for x in B)
    print(L.line("hourly quotes, same nights", F.sized([x for x in F.raw('all', ['KXAAAGASD'], usd=2000) if x["day"] >= lo])))
    ahead.sort()
    print("contracts already waiting at the best price: middle", ahead[len(ahead) // 2])
