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


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
