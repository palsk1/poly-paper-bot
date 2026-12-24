#!/usr/bin/env python3
"""Idea 5, part 1 scoring: wait to sell Yes on player bets. `pick` looks only at games before 25 Nov 2026 (the older
part); `sealed` scores the frozen rule of backtest/gaps/props_rule.md once. Data: bt_cache/pp + bt_cache/gap_props."""
import collections, glob, importlib.util, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, R)
import exam, props  # noqa: E402
_s = importlib.util.spec_from_file_location("gprops", os.path.join(R, "gaps", "props.py"))
gp = importlib.util.module_from_spec(_s)
_s.loader.exec_module(gp)


def load_new():
    out = []
    for f in sorted(glob.glob(f"{gp.OUT}/r_*.json.gz")):
        for t, m in gp.rj(f)["m"].items():
            if m["c"] and m["full"]:
                d = {"c": m["c"], "tr": m["tr"]}
                props.fix_quotes(d)
                out.append({"t": t, "s": m["s"], "f": props.fam(m["s"]), "ev": m["ev"], "S": m["S"], "res": m["res"],
                            "w": m["w"], "open": m["open"], "close": m["close"], "c": d["c"], "tr": d["tr"]})
    return out


def pick():
    rows = gp.load_old()
    print(gp.HEAD)
    base = dict(h0=24, h1=0, lo=.03, hi=.97)
    L = lambda n, rr=rows, **k: print(gp.line(n, gp.sell(rr, **{**base, **k})), flush=True)
    for how in ("join", "in1", "mid", "bid1"):
        L(f"sell Yes, {how}", how=how)
        L(f"buy Yes, {how} (mirror)", how=how, side="yes")
    for s in sorted({r["s"] for r in rows}):
        L(f"in1 {s}", [r for r in rows if r["s"] == s])
    for lo, hi in ((.03, .1), (.1, .25), (.25, .5), (.5, .75), (.75, .97)):
        L(f"in1 Yes {lo}-{hi}", lo=lo, hi=hi)
        L(f"join Yes {lo}-{hi}", lo=lo, hi=hi, how="join")
    for a, b in ((24, 12), (12, 6), (6, 3), (3, 1), (1, .25), (24, 1), (24, 3), (0, -1)):
        L(f"in1 {a}h to {b}h", h0=a, h1=b)
    for a, b in ((.02, .02), (.03, .04), (.05, .10)):
        L(f"in1 gap {a}-{b}", gmin=a, gmax=b)


NFL = ("KXNFLRECYDS", "KXNFLRSHYDS", "KXNFLREC")
A = dict(how="in1", h0=24, h1=3, lo=.25, hi=.90, gmin=.03, gmax=.10)
B = dict(A, gmin=.02)


def load_big(name):
    out, lost = [], 0
    for f in sorted(glob.glob(f"{gp.OUT}/b_{name}_*.json.gz")):
        for t, m in gp.rj(f)["m"].items():
            lost += m["miss"]
            if not m["c"] or not m["full"] or m["miss"]:
                continue
            d = {"c": m["c"], "tr": m["tr"]}
            props.fix_quotes(d)
            out.append({"t": t, "s": m["s"], "f": props.fam(m["s"]), "ev": m["ev"], "S": m["S"], "res": m["res"], "w": m["w"],
                        "open": m["open"], "close": m["close"], "c": d["c"], "tr": d["tr"]})
    print(name, "markets", len(out), "games", len({r["ev"] for r in out}), "lost tapes left out", lost)
    return out


def merged(name):
    """All markets of the three series on one side of the seal, each once."""
    a = {r["t"]: r for r in load_big(name)}
    for r in (gp.load_old() if name == "old" else load_new()):
        if r["s"] in NFL:
            a.setdefault(r["t"], r)
    return list(a.values())


def best_out(b, k=5):
    g = collections.Counter()
    for x in b:
        g[x["ev"]] += x["pay"] - x["cost"]
    top = {e for e, _ in g.most_common(k)}
    return [x for x in b if x["ev"] not in top]


def table(rows, name, R):
    b = gp.sell(rows, **R)
    print(gp.line(name, b))
    print(gp.line(name + ", 1c worse", gp.sell(rows, **R, extra=.01)))
    print(gp.line(name + ", without best 5 games", best_out(b)), flush=True)
    return b


def sealed():
    old, new = merged("old"), merged("new")
    print(gp.HEAD)
    for n, R in (("A", A), ("B", B)):
        table(old, f"{n} picking", R)
        b = table(new, f"{n} sealed", R)
        table(old + new, f"{n} all", R)
        for s in NFL:
            print(gp.line(f"{n} sealed {s}", [x for x in b if x["s"] == s]))
    pas = [r for r in load_new() if r["s"].startswith("KXNFLPASS")]
    print(gp.line("A sealed, passing (extra)", gp.sell(pas, **A)))
    print(gp.line("A sealed, all prices (extra)", gp.sell(new, **dict(A, lo=.03, hi=.97))))


def pot(b, bank=300.0):
    """One real $300 pot, bets in time order, money back 4 hours after the start of the game; skipped without free cash."""
    import datetime as dt
    free, out, day, n = bank, [], collections.Counter(), 0
    for x in sorted(b, key=lambda x: x["t"]):
        for y in [y for y in out if y[0] <= x["t"]]:
            free += y[1]
            out.remove(y)
        if x["cost"] > free or free <= 0:
            continue
        free -= x["cost"]
        n += 1
        end = x["t"] + x["left"] * 3600 + 4 * 3600
        out.append((end, x["pay"]))
        day[gp.D(end - 8 * 3600)] += x["pay"] - x["cost"]
    d = max(1, (max(x["t"] for x in b) - min(x["t"] for x in b)) / 86400)
    v = sorted(day.values())
    print(f"   pot {bank:.0f}: {n} bets, total {sum(v):+.0f}, {sum(v)/d:+.2f} a calendar day over {d:.0f} days, {len(v)} game days, "
          f"worst day {v[0]:+.0f}, one in ten below {v[len(v)//10]:+.0f}")


def after():
    """After the seal was opened: is the edge fading? gaps, middle price against the result, by month. Pots."""
    old, new = merged("old"), merged("new")
    rows, by = old + new, collections.defaultdict(list)
    for r in rows:
        for q in reversed(r["c"]):
            if q[0] <= r["S"] - 3 * 3600:
                if q[1] and q[2] and q[0] > r["S"] - 5 * 3600 and .25 <= (q[1] + q[2]) / 2 < .9 and q[2] - q[1] <= .1001:
                    by[gp.D(r["S"])[:7]].append((q[2] - q[1], (q[1] + q[2]) / 2, r["res"] == "yes", r["ev"]))
                break
    bets = {n: gp.sell(rows, **R) for n, R in (("A", A), ("B", B))}
    print("month | markets 3h before | average gap | gap 3c+ of 100 | middle | Yes came in | A bets, per $100, hour later")
    for k, v in sorted(by.items()):
        n, b = len(v), [x for x in bets["A"] if gp.D(x["t"] + x["left"] * 3600)[:7] == k]
        mk = [x["mark"] for x in b if x["mark"] is not None]
        print(k, "|", n, "|", f"{100*sum(x[0] for x in v)/n:.1f}c | {100*sum(x[0] > .0299 for x in v)/n:.0f} | {100*sum(x[1] for x in v)/n:.1f} | "
              f"{100*sum(x[2] for x in v)/n:.1f} | {len(b)}, {gp.p100(b):+.1f}, {100*sum(mk)/max(1, len(mk)):+.2f}c")
    cut = 1795564800                                             # 25 Nov 2026 00:00 UTC
    for n, b in bets.items():
        print(n, "all"); pot(b)
        print(n, "sealed"); pot([x for x in b if x["t"] > cut])
        print(n, "Sep to 24 Nov 2026"); pot([x for x in b if 1788220800 < x["t"] < cut])
    g = collections.Counter()
    for x in bets["A"]:
        g[x["ev"]] += x["pay"] - x["cost"]
    print("best games", g.most_common(5), "worst", g.most_common()[-5:])
    for u in (10, 25, 50, 100, 200):
        b = gp.sell(rows, **dict(A, usd=u))
        c = sum(x["cost"] for x in b)
        print("bet", u, "really bought", round(c / len(b), 2), "per 100", round(gp.p100(b), 2))


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
