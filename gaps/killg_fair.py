"""Same nights, same rungs, same real books: what do the frequent looks buy that the three looks do not? And harder queue versions."""
import sys, collections; sys.path[:0] = ["gaps"]
import killg as K, killg_books as B
if __name__ == "__main__":
    ms = [m for m in K.load() if K.ny(m["close"]).strftime("%Y-%m-%d") >= "2026-11-09"]; bk = B.Books()
    a = B.merge(B.sim(ms, bk, B.hourly, 3600)[0]); f = B.merge(B.sim(ms, bk, lambda m: B.every(m, 300), 300)[0])
    ka = {(x["tk"], x["side"]) for x in a}; kf = {(x["tk"], x["side"]) for x in f}
    K.show([x for x in f if (x["tk"], x["side"]) in ka], "5-min bets also in 3 looks"); K.show([x for x in f if (x["tk"], x["side"]) not in ka], "5-min bets only there")
    K.show([x for x in a if (x["tk"], x["side"]) not in kf], "3-look bets only there")
    for nm, r in (("3 looks", a), ("5-min", f)):
        print(nm, "losers", [(x["tk"], x["side"], x["px"] / 10, round(x["cost"]), "queue", x["ahead"], K.ny(x["t"]).strftime("%H:%M"), "number", x["v"]) for x in r if not x["win"]])
    # all 60 start minutes of the three looks
    tot = []
    for off in range(0, 3600, 300):
        r = B.merge(B.sim(ms, bk, lambda m: B.hourly(m, off), 3600)[0]); tot.append(100 * sum(x["pnl"] for x in r) / sum(x["cost"] for x in r))
    print("3 looks, 12 start minutes:", [round(x, 1) for x in tot], "average", round(sum(tot) / 12, 2))
    # strict on the books: only sales below our price
    for m in ms: m["tr0"] = m["tr"]
    old = K.sells; K.sells = lambda m, s, p, t0, t1, st: old(m, s, p, t0, t1, True)
    K.show(B.merge(B.sim(ms, bk, B.hourly, 3600)[0]), "books, only sales below us"); K.sells = old
    # bids on the books that were never filled, and how often a rival steps in front
    c = collections.Counter()
    for m in ms: m.pop("bb", None)
    B.sim(ms, bk, B.hourly, 3600)
    for m in ms:
        for t, side, px, ahead, n, got in m.get("bb", []):
            top = 0
            for u in range(t + 60, t + 3600, 60):
                z = bk.at(m["tk"], u)
                if z: top = max(top, max(z[1 if side == "yes" else 2], default=0))
            k = "in front" if not ahead else "joined"; c[k] += 1; c[k + ", bought"] += got > 0; c[k + ", someone bid higher within the hour"] += top > px
            c["not bought and lost" if not got and m["res"] != side else "x"] += 1
    print(dict(c))
