"""Score the written rule (backtest/gaps/temp_rule.md) on the picking days, the sealed days or both. Research only.
python3 gaps/temp_score.py pick | sealed"""
import os, pickle, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import temp, temp_look, temp_sim as T
C = "/tmp/gaptemp"
gap = lambda r: round((r["ask"] - r["bid"]) * 100)
base = lambda r: r["bid"] >= .85 and gap(r) >= 4 and r["state"] == "slack" and r["sl"] >= 1
MAIN = lambda r: base(r) and (12 <= r["h"] <= 17 if r["kind"] == "high" else r["h"] <= 8 or r["h"] >= 19)


def rows(which):
    p = f"{C}/{which}_rows.pkl"
    if not os.path.exists(p):
        os.makedirs(C, exist_ok=True)
        pickle.dump(temp_look.rows(sealed=False) if which == "pick" else temp_look.rows(tag="2026-09-13", sealed=True), open(p, "wb"))
    R = pickle.load(open(p, "rb"))
    for r in R:
        r["ft"], r["fn"] = r["fQ"]
    return R


def bank(R, rule, usd=10, cap=300, back=10):
    """Bids in time order; waiting bids hold their money until filled or pulled (an hour), bets until `back` h after the local day."""
    free, busy, res, left, skip = cap, [], defaultdict(float), {}, 0
    st = temp.wx().load("stations")
    w = temp.wx()
    n = 0
    for r in sorted((r for r in R if rule(r)), key=lambda r: (r["t"], r["tk"], r["side"])):
        for b in [b for b in busy if b[0] <= r["t"]]:
            free += b[1]; busy.remove(b)
        k = r["tk"], r["side"]
        want = min(left.get(k, usd), usd)
        q = int(want / r["px"])
        if q < 1:
            continue
        if free < q * r["px"]:
            skip += 1
            continue
        got = min(q, int(r["fn"]))
        free -= q * r["px"]
        if got < q:
            busy.append((r["t"] + 3600, (q - got) * r["px"]))
        if got:
            S = w.lst_day_start(r["d"], st[r["st"]]["tz"])
            busy.append((S + (24 + back) * 3600, got * r["px"] + got * (r["win"] - r["px"])))
            left[k] = want - got * r["px"]
            res[r["d"]] += got * (r["win"] - r["px"]); n += 1
    days = len({r["d"] for r in R})
    v = sorted(res.values())
    print(f"  bank ${cap}, ${usd} a side: ${sum(v) / days:.2f} a day over {days} days, {n / days:.0f} fills a day, bids skipped for lack of money {skip / days:.0f} a day, "
          f"worst day ${v[0]:.2f}, 1 day in 20 worse than ${v[len(v) // 20]:.2f}, days behind {sum(x < 0 for x in v)}")


if __name__ == "__main__":
    for which in sys.argv[1:]:
        R = []
        for x in which.split("+"):
            R += rows(x)
        print("==", which, len({r["d"] for r in R}), "days")
        T.line(R, "MAIN", MAIN); T.line(R, "second (every hour)", base)
        for u in (3, 5, 10, 25, 50):
            T.line(R, f"MAIN ${u}", MAIN, u)
        for k in ("high", "low"):
            T.line(R, "MAIN " + k, lambda r: MAIN(r) and r["kind"] == k)
        for u, c in ((3, 300), (5, 300), (10, 300), (10, 1000)):
            bank(R, MAIN, u, c)
