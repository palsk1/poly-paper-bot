#!/usr/bin/env python3
"""Gap 8: score rule G (national pump prices) and G2 (states), backtest/gaps/counts_rule.md.
  python3 gaps/counts_final.py [picking|sealed|all] [series ...]"""
import collections
import datetime as dt
import sys

sys.path[:0] = [".", "gaps"]
import counts_lib as L
import counts_wait as W

NAT = {"KXAAAGASD": dt.date(2026, 9, 24), "KXAAAGASW": dt.date(2026, 4, 6), "KXDIESELD": dt.date(2026, 11, 6), "KXDIESELW": dt.date(2026, 11, 9)}


def sized(b, rung=25, ladder=150, night=300):
    r, l, n, out = collections.Counter(), collections.Counter(), collections.Counter(), []
    for x in sorted(b, key=lambda x: (x["t"], x["ev"], -x["p"], x["m"])):
        room = min(rung - r[x["m"]], ladder - l[x["ev"]], night - n[x["day"]])
        if room < .5:
            continue
        k = min(1, room / x["cost"])
        y = dict(x, cost=x["cost"] * k, pay=x["pay"] * k, sh=x["sh"] * k, lad=x["ev"], ev=x["day"])
        for c, q in ((r, x["m"]), (l, x["ev"]), (n, x["day"])):
            c[q] += y["cost"]
        out.append(y)
    return out


def raw(part, series=NAT, usd=300, **k):
    b = []
    for s in series:
        cut = NAT.get(s)
        a = {"until": cut} if part == "picking" else {"since": cut} if part == "sealed" and cut else {}
        b += [dict(x, s=s) for x in W.run(s, {}, usd=usd, **a, **k) if x["left"] <= 3]
    return b


def dollars(b, first=None):
    d = collections.Counter()
    o = collections.Counter()
    for x in b:
        d[x["ev"]] += x["pay"] - x["cost"]
        o[x["ev"]] += x["cost"]
    ks = sorted(d)
    span = (dt.date.fromisoformat(ks[-1]) - dt.date.fromisoformat(ks[0])).days + 1
    return f"${sum(d.values()) / span:.2f} a calendar day over {span} days ({len(ks)} with bets), most out ${max(o.values()):.0f}, average out ${sum(o.values()) / len(ks):.0f}, worst nights {[round(v) for v in sorted(d.values())[:4]]}, lost rungs {sum(x['pay'] == 0 for x in {y['m'] + y['side']: y for y in b}.values())} of {len({y['m'] + y['side'] for y in b})}"


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "picking"
    ser = sys.argv[2:] or list(NAT)
    r = raw(part, ser)
    b = sized(r)
    print(L.line(f"{part} rule", b))
    print("   ", dollars(b))
    for s in ser:
        print(L.line("  " + s, sized([x for x in r if x["s"] == s])))
    print(L.line("  never in front of the line at our price (only lower sales)", sized([x for x in raw(part, ser, strict=True)])))
