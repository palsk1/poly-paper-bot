#!/usr/bin/env python3
"""Gap 7, the offline part: load the fetched coin-launch markets and test rules on the real trades.
Everything opened on or after a family's CUT is sealed: load() refuses to hand it out unless sealed=True."""
import calendar
import datetime as dt
import glob
import gzip
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != HERE]
sys.path.insert(0, os.path.dirname(HERE))
DIR = os.path.join(os.path.dirname(HERE), "bt_cache", "gap_launch")
DAY = 86400


def T(s):
    if not s:
        return None
    s = str(s).replace(" ", "T").replace("Z", "").split("+")[0].split(".")[0]
    return calendar.timegm(time.strptime(s, "%Y-%m-%dT%H:%M:%S"))


def fam(title):
    s = title.lower()
    for k, r in (("fdv", r"fdv above|fdv one day after|fdv.* one day after|market cap \(fdv\) one day"),
                 ("sale", r"(public )?(sale|raise) total|total commitments|committed to the"),
                 ("ipo", r"ipo.*closing market cap"),
                 ("date", r"(launch|release|issue) a (token|coin)|airdrop.* by|airdrops (by|in)|token launch (wen|by)")):
        if re.search(r, s):
            return k
    return None


def events():
    ev = json.load(gzip.open(f"{DIR}/events.json.gz"))["ev"]
    out = []
    for e in ev.values():
        f = fam(e["title"])
        if not f:
            continue
        op = [T(m.get("acceptingOrdersTimestamp") or m.get("startDate") or m.get("createdAt")) for m in e["m"]]
        op = [x for x in op if x]
        if not op:
            continue
        out.append(dict(e, fam=f, open=min(op)))
    return sorted(out, key=lambda e: e["open"])


def cuts():
    """Opening time of the event two thirds down each family's list (events with a finished market only)."""
    c = {}
    for f in ("fdv", "date", "sale", "ipo"):
        o = [e["open"] for e in events() if e["fam"] == f and any(m.get("closed") for m in e["m"])]
        c[f] = o[len(o) * 2 // 3]
    return c


def project(e, m):
    s = e["title"]
    if e["fam"] == "date" and re.match(r"(solana )?airdrops", s.lower()):
        s = m.get("groupItemTitle") or m["question"]
    s = re.sub(r"\(.*?\)|\$", "", s)
    s = re.sub(r"(?i)^(will|when will|what day will|total commitments for|over [\w,.$]+ (committed to|bidders in))( the)?\s+", "", s)
    s = re.split(r"(?i)\s+(fdv|launch|airdrop|perform|release|issue|token|ipo|public|market cap|raise)\b", s)[0]
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def load(sealed=False, with_open=False):
    """Finished two-way markets with their real trades: [{m, e, fam, proj, open, closed_t, yes (0/1/None), fee, tr}].
    tr = [(time, price of Yes, dollars of shares, True if the hurried side sold Yes / bought No)]"""
    C = cuts()
    tp = {}
    for p in sorted(glob.glob(f"{DIR}/tapes_*.json.gz")):
        tp.update(json.load(gzip.open(p)))
    out = []
    for e in events():
        if (e["open"] >= C[e["fam"]]) != sealed:
            continue
        for m in e["m"]:
            if e["fam"] == "date" and " not " in m["question"].lower():
                continue
            fin = None
            if m.get("closed"):
                o = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
                if o not in ([1.0, 0.0], [0.0, 1.0]):
                    continue
                fin = int(o[0])
            elif not with_open:
                continue
            x = tp.get(m["id"])
            if not x:
                continue
            tr = [(t, px if oi == 0 else 1 - px, sh, (oi == 0) == (sd == "S")) for t, oi, sd, px, sh in x["t"]]
            out.append({"m": m, "e": e, "fam": e["fam"], "proj": project(e, m), "id": m["id"], "q": m["question"], "yes": fin, "fee": m.get("fee") or 0.0,
                        "open": T(m.get("acceptingOrdersTimestamp") or m.get("startDate") or m.get("createdAt")),
                        "closed_t": T(m.get("closedTime")) or T(m.get("endDate")), "end": T(m.get("endDate")), "tr": tr, "cut": x["cut"]})
    return out


MON = {m: i + 1 for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"))}


def deadline(k):
    """The promised last moment, read from the question (the site's own end date is often years later). End of that day, 05:00 UTC."""
    q = k["q"].lower().replace("?", " ")
    y0 = time.gmtime(k["open"]).tm_year
    mm = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*"
    end = lambda y, m, d: calendar.timegm((y, m, d, 0, 0, 0)) + DAY + 5 * 3600

    def yr(m, d, y):
        if y:
            return end(int(y), m, d)
        t = end(y0, m, d)
        return t if t > k["open"] + 5 * DAY else end(y0 + 1, m, d)
    x = re.search(r"\bq([1-4])\s*(20\d\d)?", q)
    if x:
        m = int(x.group(1)) * 3
        return yr(m, calendar.monthrange(y0, m)[1], x.group(2))
    x = re.search(rf"(by|before|until|on)\s+{mm}\.?\s*(\d{{1,2}})(?:st|nd|rd|th)?\b(?:,?\s*(20\d\d))?", q)
    if x:
        t = yr(MON[x.group(2)], int(x.group(3)), x.group(4))
        return t - DAY if x.group(1) == "before" else t
    x = re.search(rf"(by|before|in)\s+(?:the end of )?{mm}\b\s*(20\d\d)?", q)
    if x:
        m = MON[x.group(2)]
        if x.group(1) == "before":
            t = yr(m, 1, x.group(3))
            return t - DAY
        return yr(m, calendar.monthrange(y0, m)[1], x.group(3))
    x = re.search(r"(in|by end of|before|by the end of|by)\s+(20\d\d)", q)
    if x:
        return end(int(x.group(2)) - (x.group(1) in ("before", "by")), 12, 31)
    return None


def last(k, t, fresh=2 * DAY):
    """Price of Yes known at t: middle of the newest trade on each side if both are there, else the newest trade."""
    b = a = None
    for x in reversed(k["tr"]):
        if x[0] >= t:
            continue
        if x[0] < t - fresh:
            break
        if x[3] and b is None:
            b = x
        if not x[3] and a is None:
            a = x
        if a and b:
            break
    if not (a or b):
        return None
    if a and b:
        return (a[1] + b[1]) / 2
    return (a or b)[1]


def buy(k, t, yes, extra=0.01, W=7200, stake=10.0, near=0.10, pp=None):
    """Buy at the worst price the hurried buyers of our side paid in the next W seconds, + extra + fee."""
    xs = [x for x in k["tr"] if t <= x[0] < t + W and x[3] != yes]
    if not xs:
        return None
    px = max(x[1] for x in xs) if yes else 1 - min(x[1] for x in xs)
    if pp is not None and px - (pp if yes else 1 - pp) > near:
        px = min(px, 0.99)
    c = min(0.995, px + extra)
    sh = stake / c
    win = k["yes"] == (1 if yes else 0)
    return {"ev": k["fam"] + ":" + k["proj"], "t": t, "cost": stake + sh * k["fee"] * c * (1 - c), "pay": sh if win else 0.0, "px": px, "pp": pp, "k": k,
            "room": sum(x[2] * ((1 - x[1]) if not yes else x[1]) for x in xs), "days": (k["closed_t"] - t) / DAY, "yes": yes}


def per100(b):
    s = sum(x["cost"] for x in b)
    return 100 * sum(x["pay"] - x["cost"] for x in b) / s if s else 0


def ev_eq(b):
    """per $100 with every project counted the same"""
    g = {}
    for x in b:
        g.setdefault(x["ev"], []).append(x)
    return sum(per100(v) for v in g.values()) / len(g) if g else 0, len(g)


NOW = T("2026-12-24T00:00:00")
RULE = dict(lo=.20, hi=.80, dmin=20, dmax=90)
TRIES = 1000


def dated(sealed, with_open=False):
    """Launch / airdrop 'by a date' markets whose promised date has passed (so late Yes and No are counted alike)."""
    K = [k for k in load(sealed, with_open) if k["fam"] == "date"]
    for k in K:
        k["dl"] = deadline(k)
    return [k for k in K if k["dl"] and (with_open or (k["dl"] < NOW and k["yes"] is not None))]


def first(K, lo, hi, dmin, dmax, no=True, step=DAY, extra=.01, W=DAY, minage=3600, fresh=2 * DAY):
    """Look once a day from an hour after opening (or dmax days before the date); buy the first time Yes is at lo..hi."""
    out = []
    for k in K:
        t = max(k["open"] + minage, k["dl"] - dmax * DAY)
        while t < min(k["closed_t"] or NOW, k["dl"] - dmin * DAY):
            p = last(k, t, fresh)
            if p is not None and lo <= p < hi:
                z = buy(k, t, not no, extra, W, pp=p)
                if z:
                    out.append(z)
                    break
            t += step
    return out


def pot(b, bank=300, size=25, room=True):
    """A real pot: bets in time order, only free cash, at most what really traded on our side that day."""
    b = sorted(b, key=lambda x: x["t"])
    cash, op, pn, n, held, worst = bank, [], 0.0, 0, 0.0, {}
    for x in b:
        for o in list(op):
            if o[0] <= x["t"]:
                cash += o[1]
                op.remove(o)
        s = min(size, cash, x["room"] if room else 1e9)
        if s < 5:
            continue
        r = s / x["cost"]
        cash -= s
        end = x["k"]["closed_t"] + DAY
        op.append((end, x["pay"] * r))
        g = x["pay"] * r - s
        pn, n, held = pn + g, n + 1, held + s * (end - x["t"]) / DAY
        d = time.strftime("%Y-%m-%d", time.gmtime(end - DAY))
        worst[d] = worst.get(d, 0) + g
    days = (max(x["k"]["closed_t"] for x in b) - b[0]["t"]) / DAY
    return {"profit": pn, "bets": n, "days": days, "a_day": pn / days, "avg_out": held / days, "worst_day": min(worst.values())}


def line(nm, b):
    if not b:
        return print("|", nm, "| 0 |")
    b = sorted(b, key=lambda x: x["t"])
    h = len(b) // 2
    pr = {}
    for x in b:
        pr[x["ev"]] = pr.get(x["ev"], 0) + x["pay"] - x["cost"]
    top = sorted(pr, key=lambda v: -pr[v])[:5]
    f = lambda v: f"{'+' if v >= 0 else '-'}${abs(v):.2f}"
    print(f"| {nm} | {len(b)} | {len(pr)} | {sum(x['pay'] > 0 for x in b)} | {f(per100(b))} | {f(per100(b[:h]))} | {f(per100(b[h:]))} | "
          f"{f(per100([x for x in b if x['ev'] not in top]))} | {sum(x['days'] for x in b) / len(b):.0f} |")


def run(sealed):
    import exam
    P = dated(False)
    sets = [("picking dates", P)] + ([("sealed dates", dated(True))] if sealed else [])
    if sealed:
        sets.append(("all", P + sets[1][1]))
    print("| what | bets | projects | won | per $100 | first half | second half | without best 5 projects | days held |\n|---|---|---|---|---|---|---|---|---|")
    for nm, K in sets:
        b = first(K, **RULE)
        line(nm, b)
        line(nm + ", 1c worse", first(K, **RULE, extra=.02))
        line(nm + ", 3c worse", first(K, **RULE, extra=.04))
        line(nm + ", Yes instead", first(K, **RULE, no=False))
    for nm, K in sets:
        b = first(K, **RULE)
        print("\n" + nm, "pot $300:", {k: round(v, 2) for k, v in pot(b).items()})
        c = exam.score(b, "coin launch dates: No", tries=TRIES, log=False, quiet=True)
        print({k: c.get(k) for k in ("bets", "groups", "per100", "lo100", "hi100", "floor100", "verdict")})


def kalshi():
    """The same rule on Kalshi's launch / airdrop date markets, at the real hourly offers + 1c + fee."""
    d = json.load(gzip.open(f"{DIR}/kalshi.json.gz"))
    n = won = 0
    P = C = 0.0
    for t, m in sorted(d["m"].items()):
        c = d["c"].get(t) or []
        f = 100 if 0 < max([x[2] or 0 for x in c] or [0]) <= .0101 else 1      # quotes stored 100 times too small
        x = re.search(r"-(\d\d)([A-Z]{3})(\d\d)", t)
        if not x:
            continue                                                            # celebrity coins, no date ladder
        dl = calendar.timegm((2000 + int(x[1]), MON[x[2].lower()], int(x[3]), 5, 0, 0))
        for now in range(int(max(m["open"] + 3600, dl - 90 * DAY)), int(min(m["close"], dl - 20 * DAY)), DAY):
            q = [z for z in c if z[0] <= now]
            b, a = ((q[-1][1] or 0) * f, (q[-1][2] or 0) * f) if q else (0, 0)
            if 0 < b and a < 1 and a - b <= .25 and .2 <= (a + b) / 2 < .8:
                p = 1 - b + .01
                fee, win = .07 * p * (1 - p), m["res"] == "no"
                P, C, n, won = P + (1 - p if win else -p) - fee, C + p + fee, n + 1, won + win
                print(t, "bought No at", round(p, 2), "won" if win else "LOST")
                break
    print(f"{n} bets, {won} won, per $100 {100 * P / C:+.2f}")


def open_now():
    """Open date markets 20-100 days from their date with Yes in the middle: what $25 of No costs on the real book."""
    B = json.load(gzip.open(f"{DIR}/books.json.gz"))
    for e in events():
        for m in e["m"] if e["fam"] == "date" else ():
            b = B.get(m["id"])
            o = T(m.get("acceptingOrdersTimestamp") or m.get("startDate") or m.get("createdAt"))
            if m.get("closed") or not o or " not " in m["question"].lower() or not b or not b["bids"] or not b["asks"]:
                continue
            dl = deadline({"q": m["question"], "open": o})
            left = (dl - b["t"]) / DAY if dl else -1
            y, a = b["bids"][0][0], b["asks"][0][0]
            if 20 <= left <= 100 and .2 <= (y + a) / 2 < .8:
                sh = co = 0.0
                for p, s in b["bids"]:
                    x = min(25 - co, (1 - p) * s)
                    co, sh = co + x, sh + x / (1 - p)
                print(f"{left:.0f} days | {m['question']} | Yes {y:.2f} / {a:.2f} | ${co:.0f} of No costs {co / sh:.2f} a share")


if __name__ == "__main__":
    if sys.argv[1:2] in (["kalshi"], ["open"]):
        {"kalshi": kalshi, "open": open_now}[sys.argv[1]]()
        sys.exit()
    if sys.argv[1:2] == ["run"]:
        run(sys.argv[2:3] == ["sealed"])
        sys.exit()
    E = events()
    for f, c in cuts().items():
        x = [e for e in E if e["fam"] == f]
        d = [e for e in x if any(m.get("closed") for m in e["m"])]
        print(f, "events", len(x), "with a finished market", len(d), "picking", sum(e["open"] < c for e in d), "sealed", sum(e["open"] >= c for e in d), "cut", dt.datetime.fromtimestamp(c, dt.timezone.utc))
