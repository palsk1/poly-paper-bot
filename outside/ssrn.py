"""peek"""
import sys, urllib.request, re, os
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60) as r: return r.status,r.read()
O="bt_cache/out_ssrn"; os.makedirs(O,exist_ok=True)
for u in ["https://trading-commodity.com/robots.txt","https://trading-commodity.com/download/historical-futures-data","https://trading-commodity.com/download/us",
  "https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Time-Series-Momentum-Factors-Monthly.xlsx",
  "https://api.nasdaq.com/api/quote/SPY/historical?assetclass=etf&fromdate=2007-01-01&todate=2026-12-26&limit=9999",
  "https://query1.finance.yahoo.com/v8/finance/chart/SPY?period1=0&period2=1798300000&interval=1d&events=div",
  "https://stooq.com/q/d/l/?s=spy.us&i=d",
  "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTB3"]:
    try:
        s,b=get(u); print("==",u,s,len(b)); 
        t=b.decode("utf8","replace")
        if "trading-comm" in u and "robots" not in u: print(sorted(set(re.findall(r'(?:href|action|data-[a-z]+|src)="([^"]+)"',t)))[:150])
        else: print(t[:700] if b[:2]!=b"PK" else "xlsx")
        if b[:2]==b"PK": open(O+"/aqr_tsmom.xlsx","wb").write(b)
    except Exception as e: print("==",u,"ERR",str(e)[:200])
