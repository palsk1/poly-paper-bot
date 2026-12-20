"""BTC Down, independent simulation. Prices in dollars per share."""
from collections import defaultdict
from pathlib import Path
import datetime as dt
import json

ROOT = Path(__file__).resolve().parent
STATE = ROOT.parents[1] / "state" / "poly_down.json"
PREVIEW = STATE.with_name("intraday_paper.json")
VERSION = "btc-down-250-v1"
START = dt.date(2026,12,21)


def due(today):
    return [(START+dt.timedelta(days=i)).isoformat() for i in range(min(30,(today-START).days))]


def read(path):
    db = json.loads(path.read_bytes()) if path.exists() else dict(version=VERSION,days={})
    if db["version"] != VERSION:
        raise ValueError("Wrong Down version")
    return db


def thin(row):
    return row["rounds"] < 260 or row["coverage"] < 256 or any(
        o["fills"] and o["result"] is None for o in row["orders"])


def charge(p):
    return 10*p + .5*p*(1-p)


def account(days, up=False, delay=5, mode="book", bank=None):
    # Reserve the order maximum until five minutes after the window, even
    # for misses. When a settlement is missing, never recycle its reserve.
    signals = blocked = missed = pending = buys = wins = 0
    lock = peak_lock = turnover = fees = net = dd = peak = 0.
    open_bets = []
    daily = defaultdict(float)
    last = 0
    for day,row in sorted(days.items()):
        daily[day] = 0.
        for o in sorted(row["orders"],key=lambda x:x["w"]):
            if o["up"] != up:
                continue
            now = o["w"]+o["sec"]
            if now<=last:
                raise ValueError("Order sequence")
            last=now
            if bank is not None:
                bank += sum(profit for end,amount,profit in open_bets if end<=now)
            open_bets = [x for x in open_bets if x[0]>now]
            lock = sum(amount for end,amount,profit in open_bets)
            signals += 1
            cap = charge(o["cap"])
            if bank is not None and bank-lock < cap-1e-8:
                blocked += 1
                continue
            peak_lock = max(peak_lock,lock+cap)
            expire = o["w"]+600
            b = o["fills"].get(str(delay))
            if not b or (mode=="volume" and b["volume"]<10):
                missed+=1
                open_bets.append((expire,cap,0))
                continue
            if o["result"] is None:
                pending+=1
                open_bets.append((float('inf'),cap,0))
                continue
            p = o["cap"] if mode=="limit" else b["price"]
            paid = charge(p)
            win = int(o["result"]==up)
            profit = 10*win-paid
            open_bets.append((expire,cap,profit))
            buys+=1
            wins+=win
            turnover+=paid
            fees+=paid-10*p
            net+=profit
            daily[day]+=profit
            peak=max(peak,net)
            dd=max(dd,peak-net)
    return dict(signals=signals,blocked=blocked,missed=missed,pending=pending,buys=buys,
                wins=wins,cost=turnover,fees=fees,net=net,dd=dd,peak_lock=peak_lock,
                no_best=net-max(daily.values(),default=0),last=last,daily=dict(daily))
