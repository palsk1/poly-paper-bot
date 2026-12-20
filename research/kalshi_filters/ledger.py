"""Two deterministic paper portfolios. Read only the public reference's bid journal."""
import datetime as dt
import heapq
import json
from collections import Counter, defaultdict

SOURCE = "kc_filter_reference"
CASH = 300.0
UTC = dt.timezone.utc


def stamp(value):
    parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("Missing UTC offset")
    return int(parsed.timestamp())


def journal(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if SOURCE in line and "kmaker_order" in line:
                r = json.loads(line)
                if r.get("track") == SOURCE and r.get("type") == "kmaker_order":
                    yield r


def orders(records, track):
    """Preserve file order within each second. Assign slots before joining outcomes."""
    bids = {}
    for row in records:
        when = stamp(row["ts"])
        side = row["side"]
        price, size = float(row["price"]), float(row["shares"])
        if side not in ("yes", "no") or not .95 <= price < 1 or not 0 < price*size <= 6.000001:
            raise ValueError("Unexpected paper bid")
        key = row["ticker"]
        bid = dict(key=key, when=when, close=(when//900+1)*900, price=price,
                   side=side, size=size, day=dt.datetime.fromtimestamp(when, UTC).date().isoformat())
        if bids.setdefault(key, bid) != bid:
            raise ValueError("Conflicting order")
    ranked = sorted(bids.values(), key=lambda b: b["when"])
    count = Counter()
    for b in ranked:
        slot = (b["close"], b["side"])
        count[slot] += 1
        b["rank"] = count[slot]
    done = {r["ticker"]: r for r in track["closed"]}
    waiting = track["orders"]
    if (len(done) != len(track["closed"]) or set(done) & set(waiting)
            or (set(done) | set(waiting)) - bids.keys()
            or len(bids) != len(done)+len(waiting)+track["unfilled"]):
        raise ValueError("Incomplete order history")
    for b in ranked:
        key = b["key"]
        closed = done.get(key)
        info = closed or waiting.get(key)
        if info and (b["close"] != stamp(info["close"]) or b["side"] != info["side"]
                     or b["price"] != float(info["price"])):
            raise ValueError("Inconsistent source")
        if closed:
            if not (0 < closed["shares"] <= b["size"]+.0001 and
                    abs(closed["pnl"] - (closed["shares"]*closed["exit"]-closed["cost"]-closed.get("exit_fee",0))) < .0002):
                raise ValueError("Invalid settlement")
        b.update(fill=closed, pending=key in waiting)
    return ranked


def select(bids, rule):
    if rule == "98":
        return [b for b in bids if b["price"] >= .98]
    if rule == "two":
        return [b for b in bids if b["rank"] <= 2]
    if rule != "all":
        raise ValueError(rule)
    return bids


def score(bids, rule):
    selected = select(bids, rule)
    cash = CASH
    release = []
    accepted = []
    reserved = 0.0
    peak = 0.0
    for b in selected:
        # Never reinvest a pending win. Release unfilled reservations only after expiry.
        while release and release[0][0] <= b["when"]:
            _, cost, pnl = heapq.heappop(release)
            cash += cost+pnl
            reserved -= cost
        need = b["size"]*b["price"]
        if cash+1e-7 < need:
            continue
        cash -= need
        reserved += need
        peak = max(peak, reserved)
        accepted.append(b)
        if not b["pending"]:
            f = b["fill"]
            at = stamp(f["closed_at"]) if f else b["close"]+60
            heapq.heappush(release, (at, need, f["pnl"] if f else 0.))
    buys = [b for b in accepted if b["fill"]]
    pending = [b for b in accepted if b["pending"]]
    days = defaultdict(lambda: [0, 0, 0., 0.])
    rounds = Counter()
    for b in bids:
        days[b["day"]]
        rounds[b["close"]] += 0.
    for b in accepted:
        day = days[b["day"]]
        day[0] += 1
        f = b["fill"]
        if f:
            rounds[b["close"]] += f["pnl"]
            day[1] += 1
            day[2] += f["pnl"]
            day[3] += f["cost"]
    series = [0.]
    high = dd = 0.
    for t in sorted(rounds):
        v = series[-1]+rounds[t]
        high = max(high,v)
        dd = max(dd,high-v)
        series.append(v)
    return dict(buys=buys, pending=pending, placed=len(accepted), blocked=len(bids)-len(selected),
                no_cash=len(selected)-len(accepted), wins=sum(b["fill"]["exit"]>0 for b in buys),
                partial=sum(b["fill"]["shares"]+.0001 < b["size"] for b in buys),
                fees=sum(b["fill"]["entry_fee"]+b["fill"]["exit_fee"] for b in buys),
                cost=sum(b["fill"]["cost"] for b in buys), net=series[-1], curve=series, days=days, peak=peak,
                locked=sum(b["size"]*b["price"] for b in pending),
                incomplete=sum(b["fill"].get("tape_complete") is not True for b in buys),
                worst=min(rounds.values(), default=0.), dd=dd)
