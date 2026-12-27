"""peek"""
import sys, urllib.request, re, os
UA={"User-Agent":"Mozilla/5.0"}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30) as r: return r.status,r.read()
B="https://trading-commodity.com"
for u in ["/terms/","/learn/using-the-csv-downloads/","/learn/contract-rolls-and-continuous-futures/","/assets/js/dl_static.js?v=785fd84f9b","/data/bars/GC.r.json","/data/bars/gc.r.json","/data/bars/GC.daily.r.json"]:
    try:
        s,b=get(B+u); t=b.decode("utf8","replace")
        if "<html" in t[:300].lower(): t=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",re.sub(r"(?s)<(script|style).*?</\1>"," ",t)))
        print("==",u,s,len(b)); print(t[:9000 if "js" in u and "json" not in u else 6000 if "data" not in u else 1200])
    except Exception as e: print("==",u,"ERR",str(e)[:200])
