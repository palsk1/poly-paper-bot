"""Replay completed public days. The two three-minute accounts are read-only."""
import datetime as dt
import hashlib
import json
import re
import subprocess
import tempfile
import time
import urllib.parse
from pathlib import Path

if __package__:
    from .model import ROOT, score
else:
    from model import ROOT, score

START = dt.date(2026, 12, 21)
VERSION = "btc60-usd-v1"
STATE = ROOT.parents[1] / "state" / "btc60.json"
API = "https://api.elections.kalshi.com/trade-api/v2/markets"
RELEASE = "palsk1/poly-paper-bot/releases"


def due(today):
    return [(START+dt.timedelta(days=i)).isoformat() for i in range(min(30,(today-START).days))]


def fetch(url):
    return json.loads(subprocess.check_output(["curl","-fsSL","--retry","1","--max-time","15",url]))


def volume(ticker, d):
    if not re.fullmatch(r"KXBTC15M-[0-9A-Z]+-[0-9]+",ticker):
        raise ValueError("Unexpected market")
    rows = {}
    cursor = ""
    for _ in range(10):
        time.sleep(.8)
        params = dict(ticker=ticker, min_ts=d+3, max_ts=d+7, limit=1000, cursor=cursor)
        data = fetch(API+"/trades?"+urllib.parse.urlencode(params))
        for r in data["trades"]:
            if r["ticker"] != ticker or r["taker_side"] not in ("yes","no"):
                raise ValueError("Unexpected print")
            ms = int(dt.datetime.fromisoformat(r["created_time"]).timestamp()*1000) - 1000*d
            rows[r["trade_id"]] = (ms, float(r["yes_price_dollars"]), float(r["count_fp"]), r["taker_side"])
        cursor = data.get("cursor")
        if not cursor:
            return list(rows.values())
    return None


def replay(day):
    date = dt.date.fromisoformat(day)
    key = date.strftime("%Y%m%d")
    start = int(dt.datetime.combine(date,dt.time(),tzinfo=dt.timezone.utc).timestamp())
    name = "speed-"+key+".jsonl.gz"
    assets = fetch("https://api.github.com/repos/"+RELEASE+"/tags/speed-data")["assets"]
    digest = next(a["digest"] for a in assets if a["name"]==name)
    def verified(file):
        return file.is_file() and "sha256:"+hashlib.sha256(file.read_bytes()).hexdigest()==digest
    with tempfile.TemporaryDirectory() as td:
        file = ROOT.parent/"btc_eth_15m"/"days"/(key+".json.gz")
        if not verified(file):
            file = Path(td)/name
            url = "https://github.com/"+RELEASE+"/download/speed-data/"+name
            subprocess.run(["curl","--max-time","65","--retry","1","-fsSL",url,"-o",str(file)],check=True)
            if not verified(file):
                raise ValueError("Unverified recording")
        raw = json.loads(subprocess.check_output(["node",str(ROOT/"extract.js"),str(file),key]))
    if not raw["rows"] or any(not start<=r["d"]<start+86400 for r in raw["rows"]):
        raise ValueError("Empty or misdated data")
    # Include the last round closing at next midnight. Skip the first round by design.
    params = dict(series_ticker="KXBTC15M",limit=200,min_close_ts=start,max_close_ts=start+86401)
    data = fetch(API+"?"+urllib.parse.urlencode(params))
    if data.get("cursor"):
        raise ValueError("Incomplete market list")
    labels = {m["ticker"]:m.get("result") for m in data["markets"]
              if start+900 < dt.datetime.fromisoformat(m["close_time"]).timestamp() <= start+86400}
    if not labels:
        raise ValueError("No matching listings")
    def get_tape(t,d):
        try:
            return volume(t,d)
        except Exception as exc:
            print(f"::warning::BTC60 volume unavailable for {t} ({type(exc).__name__})")
            return None
    result = score(raw,labels,labels,get_tape)
    return dict(result, digest=digest)


def incomplete(row):
    return (row["covered"]<.9*row["expected"] or not row["usable"] or
            any((o["prices"] and not o["result"]) or ("5" in o["prices"] and "volume" not in o)
                for o in row["orders"]))


def read(path):
    db = json.loads(path.read_bytes()) if path.exists() else dict(version=VERSION,days={})
    if db["version"] != VERSION:
        raise ValueError("Incompatible BTC60 state")
    return db


def refresh(today, path=STATE):
    if today > dt.date(2027,1,26) or not due(today):
        return
    db = read(path)
    days = db["days"]
    dates = due(today)
    new = [d for d in reversed(dates) if d not in days]
    fixes = new[1:] + [d for d in dates if d in days and incomplete(days[d])]
    if len(dates)>1 and today<=dt.date(2027,1,21) and dates[-2] in days and dates[-2] not in fixes:
        fixes.append(dates[-2])
    if fixes:
        i = today.toordinal()%len(fixes)
        fixes = fixes[i:]+fixes[:i]
    for day in (new[:1]+fixes)[:2]:
        try:
            result = replay(day)
            old = days.get(day)
            if old and (old["covered"]>result["covered"] or
                        (not incomplete(old) and incomplete(result))):
                raise ValueError("Refusing to replace better data")
            days[day] = result
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps(db,sort_keys=True,indent=1)+"\n")
            tmp.replace(path)
        except Exception as exc:
            print(f"::warning::BTC60 skipped {day} ({exc})")


if __name__=="__main__":
    refresh(dt.datetime.now(dt.timezone.utc).date())
