"""Attacks on rule G with the hourly quotes and the whole trade lists."""
import sys, collections; sys.path[:0] = ["gaps"]
import killg as K
ms = K.load()
def S(name, **k):
    b = K.run(ms, k.pop("mode", "clock"), **k); K.show(b, name); K.show([x for x in b if K.sealed(x)], "   sealed"); return b
if __name__ == "__main__":
    b = S("base")
    S("strict (only sales below us)", fill="strict")
    S("only after 10 min", start=600)
    S("a quarter of contracts", share=.25)
    S("strict + quarter + after 10 min", fill="strict", share=.25, start=600)
    S("quote at most 60 s old", max_age=60)
    S("in front only (no joining)", joinok=False)
    for i, h in enumerate((9, 10, 11)): S(f"only the {h} pm look", which=(i,))
    print("month"); 
    for mo in sorted({x["day"][:7] for x in b}): K.show([x for x in b if x["day"][:7] == mo], " " + mo)
    for lo, hi in ((860, 900), (900, 930), (930, 950), (950, 970), (970, 990)): K.show([x for x in b if lo <= x["px"] < hi], f" price {lo/10}-{hi/10}")
    for s in ("yes", "no"): K.show([x for x in b if x["side"] == s], " side " + s)
    # filled v unfilled bids
    c = collections.Counter()
    for m in ms:
        for t, (side, px, join, n, got) in m.get("bids", {}).items(): pass
    K.run([m for m in ms if not m.pop("bids", None) or 1], "clock")
    r = collections.defaultdict(lambda: [0, 0, 0.0])
    for m in ms:
        for t, (side, px, join, n, got) in m.get("bids", {}).items():
            k = "none" if got == 0 else "part" if got < n else "full"
            r[k][0] += 1; r[k][1] += m["res"] != side; r[k][2] += px / 1000
    for k, v in r.items(): print("bids", k, v[0], "lost", v[1], "avg price", round(v[2] / v[0], 3), "won in 100", round(100 - 100 * v[1] / v[0], 1))
