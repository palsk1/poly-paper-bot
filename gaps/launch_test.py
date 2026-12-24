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


if __name__ == "__main__":
    E = events()
    for f, c in cuts().items():
        x = [e for e in E if e["fam"] == f]
        d = [e for e in x if any(m.get("closed") for m in e["m"])]
        print(f, "events", len(x), "with a finished market", len(d), "picking", sum(e["open"] < c for e in d), "sealed", sum(e["open"] >= c for e in d), "cut", dt.datetime.fromtimestamp(c, dt.timezone.utc))
