"""feed race prototype"""
import asyncio, json, sys, time, urllib.request, collections
UA="poly-paper-bot copywatch (paper research)"
def ms(): return time.time_ns()//1_000_000
def http(url, body=None, timeout=15):
    d=json.dumps(body).encode() if body is not None else None
    r=urllib.request.Request(url,data=d,headers={"User-Agent":UA,"Accept":"application/json","Content-Type":"application/json"})
    return json.loads(urllib.request.urlopen(r,timeout=timeout).read())
seen=collections.defaultdict(dict)   # tx -> feed -> ms
info={}
stat=collections.Counter()
async def rtds(ws,W):
    while True:
        try:
            async with ws.connect("wss://ws-live-data.polymarket.com",ping_interval=None,max_size=2**23) as c:
                await c.send(json.dumps({"action":"subscribe","subscriptions":[{"topic":"activity","type":"*"}]}))
                async def ping():
                    while True:
                        await asyncio.sleep(5); await c.send("ping")
                t=asyncio.create_task(ping()); n=0
                async for raw in c:
                    r=ms()
                    try: m=json.loads(raw)
                    except ValueError: continue
                    p=m.get("payload") or {}; stat["rtds"]+=1; n+=1
                    if n<=2: print("RTDS sample",raw[:900],flush=True)
                    w=str(p.get("proxyWallet","")).lower(); tx=p.get("transactionHash")
                    if tx:
                        seen[tx].setdefault("rtds",r); info.setdefault(tx,(w,p.get("timestamp"),p.get("side"),p.get("size"),p.get("price"),p.get("slug")))
        except Exception as e: print("rtds",type(e).__name__,str(e)[:200],flush=True); await asyncio.sleep(3)
async def chain(ws,W,url):
    nm=url.split("/")[2]; pad=["0x"+"0"*24+w[2:] for w in W]
    for _ in range(4):
        try:
            async with ws.connect(url,max_size=2**24) as c:
                for i,tp in enumerate(([None,None,pad],[None,None,None,pad],[None,pad])):
                    await c.send(json.dumps({"jsonrpc":"2.0","id":i+1,"method":"eth_subscribe","params":["logs",{"topics":tp}]}))
                await c.send(json.dumps({"jsonrpc":"2.0","id":9,"method":"eth_subscribe","params":["newHeads"]}))
                n=0
                async for raw in c:
                    r=ms(); m=json.loads(raw)
                    if "id" in m: print(nm,raw[:200],flush=True); continue
                    x=m["params"]["result"]
                    if "parentHash" in x:
                        stat[nm+" heads"]+=1; stat[nm+" headlag"]+=r-int(x["timestamp"],16)*1000; continue
                    stat[nm+" logs"]+=1; n+=1
                    if n<=3: print(nm,"LOG",json.dumps(x)[:1100],flush=True)
                    seen[x["transactionHash"]].setdefault(nm,r)
        except Exception as e: print(nm,type(e).__name__,str(e)[:200],flush=True); await asyncio.sleep(3)
async def pending(ws,W,url):
    nm="pend "+url.split("/")[2]; keys=[w[2:] for w in W]
    try:
        async with ws.connect(url,max_size=2**24) as c:
            await c.send(json.dumps({"jsonrpc":"2.0","id":1,"method":"eth_subscribe","params":["newPendingTransactions",True]}))
            async for raw in c:
                r=ms(); stat[nm]+=1
                if stat[nm]<=2: print(nm,raw[:300],flush=True)
                if '"input"' in raw:
                    m=json.loads(raw)["params"]["result"]; inp=m["input"].lower()
                    if any(k in inp for k in keys): stat[nm+" hit"]+=1; seen[m["hash"]].setdefault(nm,r)
                    to=(m.get("to") or "").lower(); stat["to "+to]+=1
    except Exception as e: print(nm,type(e).__name__,str(e)[:200],flush=True)
async def poll(w):
    lp=asyncio.get_running_loop(); first=True
    while True:
        try:
            q=await lp.run_in_executor(None,http,f"https://data-api.polymarket.com/v2/activity?user={w}&limit=20")
            r=ms()
            for x in q.get("data",[]):
                if x["type"]!="TRADE": continue
                if first: seen[x["transaction_hash"]]["old"]=1
                seen[x["transaction_hash"]].setdefault("poll",r); info.setdefault(x["transaction_hash"],(w,x["timestamp"],x["side"],x["size"],x["price"],x["slug"]))
            first=False; stat["poll"]+=1
        except Exception as e: stat["poll err "+str(e)[:60]]+=1
        await asyncio.sleep(1)
async def race(mins):
    import websockets as ws
    L=json.load(open("backtest/topwallets_list.json")); print({k:type(v).__name__ for k,v in L.items()})
    W=[x[0].lower() for x in L["week"]]+[x[0].lower() for x in L.get("all",[])]
    g=http("https://data-api.polymarket.com/v2/trades?limit=200"); 
    busy=[a for a,_ in collections.Counter(x.get("proxy_wallet","").lower() for x in g.get("data",[])).most_common(5) if a]
    W+=busy; print(len(W),"wallets, busy",busy)
    U=["wss://polygon-bor-rpc.publicnode.com","wss://polygon.drpc.org","wss://polygon-mainnet.public.blastapi.io","wss://polygon.gateway.tenderly.co"]
    T=[rtds(ws,W)]+[chain(ws,W,u) for u in U]+[pending(ws,W,u) for u in U]+[poll(w) for w in busy[:3]]
    ts=[asyncio.create_task(t) for t in T]; await asyncio.sleep(mins*60)
    S=set(W); print(dict((k,v) for k,v in stat.items() if not k.startswith("to "))); print([x for x in stat.most_common(40) if x[0].startswith("to ")][:8])
    lag=collections.defaultdict(list); n=0
    for tx,f in seen.items():
        if "old" in f or tx not in info or info[tx][0] not in S: continue
        n+=1; t=int(info[tx][1]); t=t*1000 if t<1e12 else t
        for k,v in f.items(): lag[k].append(v-t)
        if n<=12: print(tx[:12],info[tx],{k:v-t for k,v in f.items()})
    for k,v in lag.items(): v.sort(); print(k,len(v),"ms after the trade's own second: median",v[len(v)//2],"p10",v[len(v)//10],"p90",v[len(v)*9//10])
if __name__=="__main__": asyncio.run(race(float(sys.argv[2]) if len(sys.argv)>2 else 3))
