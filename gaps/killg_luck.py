"""Luck, linked rungs, trend, leaks, missing nights, dollars on a $300 bank."""
import sys, collections, datetime as dt, glob, json, statistics as st; sys.path[:0] = ["gaps"]
import killg as K, killg_books as B
ms = K.load()
def fl(v):
    try: return float(str(v).replace("$", "").replace(",", ""))
    except ValueError: return None
def isn(v): return bool(v) and fl(v) is not None
bad = [(m["tk"], m["v"], m["k"], m["res"]) for m in ms if isn(m["v"]) and (fl(m["v"]) > m["k"]) != (m["res"] == "yes")]
print("results that do not match number > rung:", len(bad), bad[:5])
dup = collections.Counter((m["ev"], m["k"]) for m in ms); print("rungs listed twice in one ladder:", sum(v > 1 for v in dup.values()))
b = K.run(ms, "clock")
num = {}
for m in ms:
    if isn(m["v"]):
        num["gas" if "GAS" in m["s"] else "dsl", K.ny(m["close"] - 7300).strftime("%Y-%m-%d")] = fl(m["v"])
def mv(b):
    f = "gas" if "GAS" in b["s"] else "dsl"; d = dt.date.fromisoformat(b["day"])
    x, y, z = (num.get((f, str(d - dt.timedelta(i)))) for i in (0, 1, 2))
    return None if None in (x, y) else (100 * (x - y), None if z is None else 100 * (y - z))
print("-- by the number's move that night (cents)")
for fam in ("GAS", "DIESEL"):
    c = [(x, mv(x)) for x in b if fam in x["s"] and mv(x)]
    for lo, hi in ((-99, -2), (-2, -1), (-1, -.3), (-.3, .3), (.3, 1), (1, 2), (2, 99)):
        K.show([x for x, v in c if lo <= v[0] < hi], f" {fam} move {lo} to {hi}")
    c = [(x, abs(v[0] - v[1])) for x, v in c if v[1] is not None]
    for lo, hi in ((0, .5), (.5, 1), (1, 2), (2, 4), (4, 99)): K.show([x for x, v in c if lo <= v < hi], f" {fam} change from yesterday's move {lo}-{hi}")
print("-- side against the move: with = bet wins if the number stays/falls on falling nights")
w = [(x, mv(x)) for x in b if mv(x) and mv(x)[1] is not None]
K.show([x for x, v in w if (x["side"] == "no") == (v[1] < 0)], " bet with yesterday's direction"); K.show([x for x, v in w if (x["side"] == "no") != (v[1] < 0)], " bet against it")
print("-- worst the number could do to one night's bets")
wc = []; two = collections.Counter()
for d in {x["day"] for x in b}:
    z = 0
    for fam in ("GAS", "DIESEL"):
        g = [x for x in b if x["day"] == d and fam in x["s"]]
        if g:
            ks = sorted({x["k"] for x in g})
            z += min(sum((x["n"] if (v > x["k"]) == (x["side"] == "yes") else 0) - x["cost"] for x in g) for v in [ks[0] - 1] + [k + 1e-6 for k in ks])
    wc.append(z); two[sum(not x["win"] for x in b if x["day"] == d)] += 1
wc.sort(); print(" middle night", round(st.median(wc)), "worst tenth", round(wc[len(wc) // 10]), "worst", round(wc[0]), "| nights by rungs lost", dict(two))
print("-- losers");
for x in sorted(b, key=lambda x: x["day"]):
    if not x["win"]: print(" ", x["tk"], x["side"], x["px"] / 10, f"${x['cost']:.0f}", "number", x["v"], "missed by c", round(100 * (fl(x["v"]) - x["k"]), 2) if isn(x["v"]) else "", K.ny(x["first"]).strftime("%H:%M"), mv(x) and [None if q is None else round(q, 1) for q in mv(x)])
print("-- missing nights")
have = {x["day"] for x in b}
for s in ("KXAAAGASD", "KXDIESELD"):
    evs = {}
    for m in ms:
        if m["s"] == s: evs.setdefault(m["ev"], []).append(m)
    days = sorted(K.ny(K.looks(v[0]["close"], "clock")[0]).strftime("%Y-%m-%d") for v in evs.values())
    allday = [(dt.date.fromisoformat(days[0]) + dt.timedelta(i)).isoformat() for i in range((dt.date.fromisoformat(days[-1]) - dt.date.fromisoformat(days[0])).days + 1)]
    nq = sum(1 for v in evs.values() if all(not K.quote(m["c"], K.looks(m["close"], "clock")[1], 7200) for m in v))
    print(s, "ladders", len(evs), "nights without ladder", [d for d in allday if d not in days], "ladders with no fresh quotes", nq, "nights without any bet", len([d for d in days if d not in have]))
print("-- dollars on $300")
last = max(x["day"] for x in b); print("last night", last)
for r in (10, 25, 50):
    for nm, kw in (("as claimed", {}), ("strict, a quarter reach us, after 10 min", dict(fill="strict", share=.25, start=600))):
        q = K.run(ms, "clock", rung=r, **kw)
        for n in (60, 273):
            f = (dt.date.fromisoformat(last) - dt.timedelta(n - 1)).isoformat(); z = [x for x in q if x["day"] >= f]
            dd = collections.Counter(); oo = collections.Counter()
            for x in z: dd[x["day"]] += x["pnl"]; oo[x["day"]] += x["cost"]
            print(f" ${r} a rung, last {n} days, {nm}: ${sum(dd.values())/n:.2f} a day, worst night {min(dd.values()):.0f}, middle night out ${st.median(oo.values()):.0f}, per100 {100*sum(dd.values())/sum(oo.values()):+.2f}")
print("-- when does AAA print? first reading of the new date (UTC)")
prev = None; seen = []
for f in sorted(glob.glob("/home/user/wt/counts/bt_cache/gasrec/*.jsonl")):
    for ln in open(f):
        if '"k":"gas"' in ln[:12]:
            x = json.loads(ln); k = (x.get("aaa"), x.get("aaa_asof"))
            if k[0] is None: continue
            if prev and k[0] != prev[0]: seen.append(dt.datetime.fromtimestamp(x["t"], dt.timezone.utc).strftime("%H:%M"))
            prev = k
print(sorted(seen))
