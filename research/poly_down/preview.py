"""Intraday observations only. Never write into a scored account."""
import datetime as dt
import json
import subprocess
import tempfile
from pathlib import Path
from .account import PREVIEW, ROOT, START, account
from .collect import asset, extract, get, recording, score
from ..btc_eth_15m import paper
from ..btc60 import model


def summary(signals,buys,pending,net,cost):
    return dict(signals=signals,buys=buys,pending=pending,net=round(net,5),cost=round(cost,5))


def replay(day, file, digest):
    # Reuse the production signal and price functions. No previous balance
    # or scores are read. Kalshi results can arrive after the recording.
    raw=extract(file,day)
    labels=raw["outcomes"]
    start=int(dt.datetime.fromisoformat(day).replace(tzinfo=dt.timezone.utc).timestamp())
    for coin in ("BTC","ETH"):
        try:
            data=get("https://api.elections.kalshi.com/trade-api/v2/markets?"
                     f"series_ticker=KX{coin}15M&min_close_ts={start}&max_close_ts={start+86401}&limit=200")
            for m in data["markets"]:
                if m.get("result") in ("yes","no"):
                    labels[m["ticker"]]=m["result"]
        except Exception as exc:
            print(f"::warning::Using recorded settlements only for {coin} ({type(exc).__name__})")
    key=day.replace("-","")
    data=score(raw,repair=False)
    down=account({day:data})
    rows={"down":summary(down["signals"],down["buys"],down["pending"],down["net"],down["cost"])}
    usd=json.loads(subprocess.check_output(["node",str(model.ROOT/"extract.js"),str(file),key]))
    u=model.score(usd,labels,[],lambda *_:None)
    trades=list(model.trades(u))
    pend=sum(1 for o in u["orders"] if "2" in o["prices"] and not o["result"])
    rows["btc60"]=summary(len(u["orders"]),len(trades),pend,sum(x["net"] for x in trades),
                          sum(10*x["price"]+x["fee"] for x in trades))
    subprocess.run(["node",str(paper.root/"extract.js"),str(file)],check=True)
    obs=json.loads(file.with_suffix("").read_bytes())["rows"]
    for name in ("ML","gaussian"):
        attempts=buys=pend=net=cost=0
        for r in obs:
            for s in paper.signals(r):
                if s["model"]!=name:
                    continue
                attempts+=1
                fill=paper.execute(r,s,2,10,False)
                if not fill:
                    continue
                if s["ticker"] not in labels:
                    pend+=1
                    continue
                paid=10*fill[0]+fill[1]
                buys+=1
                cost+=paid
                net+=10*(labels[s["ticker"]]==s["side"])-paid
        rows[name]=summary(attempts,buys,pend,net,cost)
    return dict(day=day,latest=raw["latest"],digest=digest,rows=rows)


def refresh(today,path=PREVIEW):
    if not START-dt.timedelta(days=1)<=today<START+dt.timedelta(days=30):
        return
    day=today.isoformat()
    old=json.loads(path.read_bytes()) if path.exists() else {}
    try:
        info=asset(day)
    except StopIteration:
        print(f"No recording for {day} yet, nothing to preview")  # just after midnight UTC
        return
    if info["digest"]==old.get("digest"):
        return
    with tempfile.TemporaryDirectory() as td:
        file=recording(day,td,info)
        if file.parent!=Path(td):
            raise ValueError("Preview needs an isolated workspace")
        result=replay(day,file,info["digest"])
    if old.get("latest",0)>=result["latest"]:
        return
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(result,sort_keys=True,indent=1)+"\n")
    tmp.replace(path)


if __name__=="__main__":
    refresh(dt.datetime.now(dt.timezone.utc).date())
