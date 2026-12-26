"""Public historical data only. Standalone replay, with no account credentials."""
import datetime as dt
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path
from .account import ROOT, STATE, due, read, thin

RELEASE = "palsk1/poly-paper-bot/releases"


def get(url):
    return json.loads(subprocess.check_output(["curl","--retry","1","--max-time","20","-fsSL",url]))


def asset(day):
    key = day.replace("-","")
    meta = get("https://api.github.com/repos/"+RELEASE+"/tags/speed-data")
    return next(x for x in meta["assets"] if x["name"]=="speed-"+key+".jsonl.gz")


def recording(day, folder, info):
    key=dt.date.fromisoformat(day).strftime("%Y%m%d")
    def verified(file):
        return file.is_file() and "sha256:"+hashlib.sha256(file.read_bytes()).hexdigest()==info["digest"]
    reuse=ROOT.parent/"btc_eth_15m"/"days"/(key+".json.gz")
    if verified(reuse):
        return reuse
    dest=Path(folder)/(key+".json.gz")
    url="https://github.com/"+RELEASE+"/download/speed-data/speed-"+key+".jsonl.gz"
    subprocess.run(["curl","--max-time","70","--retry","1","-fsSL",url,"-o",str(dest)],check=True)
    if not verified(dest):
        raise ValueError("Unverified recording")
    return dest


def extract(file,day):
    key = day.replace("-","")
    raw=json.loads(subprocess.check_output(["node","--max-old-space-size=3000",str(ROOT/"replay.js"),str(file),key]))
    start=int(dt.datetime.fromisoformat(day).replace(tzinfo=dt.timezone.utc).timestamp())
    if not raw["rounds"] or not start<=raw["latest"]/1000<start+86400:
        raise ValueError("Empty or misdated recording")
    seen=set()
    for o in raw["orders"]:
        w=o["w"]
        if not (w%300==0 and start<=w<start+86400 and w not in seen):
            raise ValueError("Invalid window")
        seen.add(w)
    return raw


def fallback(w):
    slug=f"btc-updown-5m-{w}"
    r=get("https://gamma-api.polymarket.com/markets/slug/"+slug)
    if r.get("slug")!=slug or not r.get("closed"):
        return None
    p=float(json.loads(r["outcomePrices"])[json.loads(r["outcomes"]).index("Up")])
    return bool(p) if p in (0.,1.) else None


def score(raw, repair=True):
    attempts=0
    orders=[]
    for o in raw["orders"]:
        won=raw["outcomes"].get(str(o["w"]))
        if o["fills"] and won is None and repair and attempts<5:
            attempts+=1
            try:
                won=fallback(o["w"])
            except Exception:
                pass
        orders.append(dict(o,result=won))
    return dict(rounds=raw["rounds"],coverage=raw["coverage"],orders=orders)


def replay(day):
    info=asset(day)
    with tempfile.TemporaryDirectory() as td:
        result=score(extract(recording(day,td,info),day))
    return dict(result,digest=info["digest"])


def refresh(today,path=STATE):
    dates=due(today)
    if not dates or today>dt.date(2027,1,26):
        return
    db=read(path)
    days=db["days"]
    missing=[d for d in reversed(dates) if d not in days]
    fixes=missing[1:]+[d for d in dates if d in days and thin(days[d])]
    if len(dates)>1 and dates[-2] in days and dates[-2] not in fixes and today<=dt.date(2027,1,21):
        fixes.append(dates[-2])
    if fixes:
        i=today.toordinal()%len(fixes)
        fixes=fixes[i:]+fixes[:i]
    for day in (missing[:1]+fixes)[:2]:
        try:
            row=replay(day)
            old=days.get(day)
            if old and (row["coverage"]<old["coverage"] or (not thin(old) and thin(row))):
                raise ValueError("Refusing to replace better data")
            days[day]=row
            tmp=path.with_suffix(".tmp")
            tmp.write_text(json.dumps(db,sort_keys=True,indent=1)+"\n")
            tmp.replace(path)
        except Exception as exc:
            print(f"::warning::Down paper day {day} skipped ({exc})")


if __name__=="__main__":
    refresh(dt.datetime.now(dt.timezone.utc).date())
