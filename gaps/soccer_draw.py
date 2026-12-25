#!/usr/bin/env python3
"""Control: buy the draw 20-28 h before the planned kick-off at Kalshi's real offer + fee, every listed game (dr.json.gz).
One look a game: the hourly price closest to 24 h before. No volume filter; the old filter is shown beside it."""
from soccer_look import *


def bets(D, lo=15, hi=50, gap=99, worse=0, no=False, v=0):
    B = []
    for tk, d in D.items():
        if d["v"] < v or d["res"] not in ("yes", "no"):
            continue
        c = [r for r in d["c"] if 20 * 3600 <= d["ko"] - r[0] <= 28 * 3600 and r[1] is not None and r[4] is not None and 0 < r[1] < r[4] < 100]
        if not c:
            continue
        r = min(c, key=lambda r: abs(d["ko"] - r[0] - 86400))
        if not lo <= r[4] <= hi or r[4] - r[1] > gap:
            continue
        won = (d["res"] == "yes") != no
        b = buy({"lg": d["lg"], "code": tk}, r[0], 100 - r[1] if no else r[4], won, extra=worse)
        b.update(mid=(r[1] + r[4]) / 2, gap=r[4] - r[1])
        B.append(b)
    return B


if __name__ == "__main__":
    D = S.rj("dr.json.gz", {})
    print("draw markets", len(D), "with prices", sum(1 for d in D.values() if d["c"]))
    b = bets(D)
    if b:
        print("middle", round(sum(x["mid"] for x in b) / len(b), 2), "draws won per 100", round(100 * sum(x["pay"] > 0 for x in b) / len(b), 2), "gap", round(sum(x["gap"] for x in b) / len(b), 2))
    for n, k in (("draw 15-50c, all games", {}), ("1c worse", {"worse": 1}), ("middle gap 3c or less", {"gap": 3}), ("22-32c", {"lo": 22, "hi": 32}), ("No instead", {"no": True}),
                 ("only final volume 1,000+ (cheating)", {"v": 1000}), ("only final volume 10,000+ (cheating)", {"v": 10000}), ("only 100,000+ (cheating)", {"v": 100000})):
        print(summ(n, bets(D, **k)))
