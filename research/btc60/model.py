"""BTC T-60, frozen empirical USD valuation. Public observations only."""
from bisect import bisect_right
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ERRORS = json.loads((ROOT / "errors.json").read_bytes())
if len(ERRORS) != 1282 or ERRORS != sorted(ERRORS):
    raise ValueError("Invalid training distribution")


def fee(p):
    return math.ceil(70 * p * (1 - p) - 1e-8) / 100


def valid(b, at):
    return bool(b and b[0] and b[1] and b[0]+b[1] < 1 and 0 <= at-b[4] <= 2)


def signal(r):
    b = r["first"]
    if not valid(b, r["d"]):
        return None
    z = (r["spot"]-r["strike"]) / (r["strike"]*r["sigma"]*math.sqrt(29))
    chance = (1 + bisect_right(ERRORS, z)) / (2 + len(ERRORS))
    j = int(chance > (1 + b[0] - b[1]) / 2)
    p = round(1-b[j], 5)
    prob = chance if j else 1-chance
    if .1 <= p <= .9 and b[j+2] >= 10 and prob-p-fee(p)/10 >= .02:
        return dict(side="yes" if j else "no", limit=p, probability=round(prob, 8))


def price(r, s, lag):
    at = r["d"] + lag
    b = next((b for b in reversed(r["later"]) if r["d"] < b[4] <= at), None)
    j = int(s["side"] == "yes")
    if valid(b, at) and b[j+2] >= 10:
        p = round(1-b[j], 5)
        if p <= s["limit"]:
            return p


def evidence(tape, s):
    # This can only evaluate retrospective support, never decide a trade.
    yes = s["side"] == "yes"
    def contracts(lo, hi):
        return sum(n for t,p,n,side in tape if lo <= t < hi and side == s["side"]
                   and (p if yes else 1-p) <= s["limit"]+1e-8)
    return {str(w): round(min(contracts(5000-w,5000), contracts(5000,5000+w)), 4)
            for w in (250,1000)}


def score(raw, outcomes, eligible, get_tape):
    usable = 0
    seen = set()
    orders = []
    for r in sorted(raw["rows"], key=lambda x:x["d"]):
        ticker = r["ticker"]
        if ticker in seen:
            raise ValueError("Duplicate market")
        seen.add(ticker)
        if not valid(r["first"], r["d"]):
            continue
        usable += 1
        s = signal(r)
        if not s:
            continue
        fills = {}
        for lag in (1,2,3,5):
            p = price(r, s, lag)
            if p is not None:
                fills[str(lag)] = p
        status = outcomes.get(ticker)
        record = dict(**s, ticker=ticker, time=r["d"], prices=fills,
                      result=status if status in ("yes","no") else None)
        if "5" in fills:
            tape = get_tape(ticker, r["d"])
            if tape is not None:
                record["volume"] = evidence(tape, s)
                record["at_quote"] = evidence(tape, dict(s,limit=fills["5"]))
        orders.append(record)
    return dict(covered=len(seen), usable=usable,
                expected=len(set(eligible) | set(raw["seen"]) | seen), orders=orders)


def trades(row, lag=2, limit=False, volume=None, quantity=10):
    for o in row["orders"]:
        if not o["result"] or str(lag) not in o["prices"]:
            continue
        if volume and o.get("volume" if limit else "at_quote",{}).get(str(volume),0) < quantity:
            continue
        p = o["limit"] if limit else o["prices"][str(lag)]
        gross = round(10*((o["result"]==o["side"])-p),5)
        yield dict(ticker=o["ticker"], side=o["side"], price=p, gross=gross,
                   fee=fee(p), net=round(gross-fee(p),5))
