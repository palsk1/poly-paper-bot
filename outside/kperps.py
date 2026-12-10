"""Kalshi perps ("Invest" page, the /margin/ API): what is public, how it works, and what the prices did.
Run on Actions: probe out_kperps_<cmd>. Paper research only, no key, no orders."""
import gzip, json, os, re, sys, time, urllib.request, urllib.error
BASE = "https://external-api.kalshi.com/trade-api/v2/margin"
ALT = "https://api.elections.kalshi.com/trade-api/v2/margin"
D = "bt_cache/out_kperps"
UA = {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}


def get(url, raw=False, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                b = r.read()
                return b.decode("utf-8", "replace") if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code == 429 and i < tries - 1:
                time.sleep(2 + 2 * i); continue
            return {"_err": e.code, "_body": e.read(300).decode("utf-8", "replace")}
        except Exception as e:
            if i == tries - 1:
                return {"_err": str(e)[:200]}
            time.sleep(1)


def docs():
    """Print the perps API paths straight from Kalshi's own docs."""
    for u in ["https://docs.kalshi.com/perps_openapi.yaml", "https://docs.kalshi.com/llms.txt"]:
        t = get(u, raw=True)
        if isinstance(t, dict):
            print(u, t); continue
        print("=====", u, len(t))
        if u.endswith("yaml"):
            os.makedirs(D, exist_ok=True)
            open(D + "/perps_openapi.yaml", "w").write(t)
            print(t[:200000])
        else:
            for ln in t.splitlines():
                if "margin" in ln.lower() or "perp" in ln.lower():
                    print(ln)


def scan():
    """Which endpoints answer without a key."""
    for base in (BASE, ALT):
        for p in ["/markets", "/markets?limit=5", "/markets/KXBTCPERP", "/risk_parameters", "/funding_rates/estimate?ticker=KXBTCPERP",
                  "/markets/KXBTCPERP/orderbook", "/markets/trades?ticker=KXBTCPERP&limit=3", "/funding_rates?ticker=KXBTCPERP&limit=3",
                  "/funding_rates/historical?ticker=KXBTCPERP&limit=3", "/fees/tiers", "/fee_tiers", "/exchange/status"]:
            r = get(base + p, raw=True)
            print(base.split("//")[1][:22], p, "->", (r if isinstance(r, dict) else r[:1500]))
            time.sleep(0.3)


def save(name, obj):
    os.makedirs(D, exist_ok=True)
    with gzip.open(f"{D}/{name}.json.gz", "wt") as f:
        json.dump(obj, f)


def load(name):
    with gzip.open(f"{D}/{name}.json.gz", "rt") as f:
        return json.load(f)


MIN1 = ["KXBTCPERP", "KXETHPERP", "KXSOLPERP", "KXGOLDPERP", "KXSILVERPERP", "KXEURUSDPERP", "KXUSDJPYPERP", "KXUSDCADPERP",
        "KXGBPUSDPERP", "KXAUDUSDPERP", "KXNVDAPERP", "KXUSTECH100PERP", "KXUS500PERP"]


def candles(t, per, t0, t1, step):
    out = []
    a = t0
    while a < t1:
        b = min(a + step, t1)
        r = get(f"{BASE}/markets/{t}/candlesticks?start_ts={a}&end_ts={b}&period_interval={per}")
        if "_err" in r:
            print("candles", t, per, a, r); time.sleep(1)
        else:
            out += r.get("candlesticks", [])
        a = b; time.sleep(0.12)
    seen = {}
    for c in out:
        seen[c["end_period_ts"]] = c
    return [seen[k] for k in sorted(seen)]


def fetch(days1m="5"):
    """Everything public: markets, risk numbers, books, funding history, hourly candles, 1-minute candles, trades."""
    now = int(time.time())
    mk = get(BASE + "/markets")["markets"]
    save("markets", {"ts": now, "markets": mk}); print("markets", len(mk))
    save("risk", get(BASE + "/risk_parameters"))
    tick = [m["ticker"] for m in mk]
    books = {}
    for i in range(0, len(tick), 50):
        r = get(BASE + "/markets/orderbooks?tickers=" + ",".join(tick[i:i + 50]))
        if "_err" in r:
            print("books", r)
            for t in tick[i:i + 50]:
                books[t] = get(f"{BASE}/markets/{t}/orderbook"); time.sleep(0.1)
        else:
            print("books keys", list(r)[:5], str(r)[:300])
            books["_raw%d" % i] = r
    save("books", {"ts": int(time.time()), "books": books})
    sch = {}
    for i in range(0, len(tick), 50):
        sch["%d" % i] = get(BASE + "/markets/schedules?tickers=" + ",".join(tick[i:i + 50]))
    save("schedules", sch)
    fund = {}
    for t in tick:
        r = get(f"{BASE}/funding_rates/historical?ticker={t}")
        fund[t] = r.get("funding_rates", r) if isinstance(r, dict) else r
        time.sleep(0.1)
    save("funding", fund); print("funding rows", sum(len(v) for v in fund.values() if isinstance(v, list)))
    t0 = 1777593600  # 1 May 2026
    hc = {}
    for t in tick:
        hc[t] = candles(t, 60, t0, now, 30 * 86400)
        print("hourly", t, len(hc[t]), flush=True)
    save("hourly", hc)
    m1 = {}
    for t in MIN1:
        if t in tick:
            m1[t] = candles(t, 1, now - int(days1m) * 86400, now, 6 * 3600)
            print("1m", t, len(m1[t]), flush=True)
    save("min1", m1)
    tr = {}
    for t in MIN1:
        if t not in tick:
            continue
        rows, cur = [], ""
        for _ in range(5):
            r = get(f"{BASE}/trades?ticker={t}&limit=1000" + (f"&cursor={cur}" if cur else ""))
            rows += r.get("trades", []); cur = r.get("cursor") or ""
            if not cur:
                break
            time.sleep(0.15)
        tr[t] = rows; print("trades", t, len(rows), flush=True)
    save("trades", tr)
    prem = {}
    for t in MIN1:
        if t not in tick:
            continue
        pts = []
        for h in range(12, 0, -1):
            r = get(f"{BASE}/funding_rates/premium_index?ticker={t}&start_ts={now - h * 3600}&end_ts={now - (h - 1) * 3600}")
            pts += r.get("points", []) if isinstance(r, dict) else []
            time.sleep(0.12)
        prem[t] = pts; print("prem", t, len(pts), flush=True)
    save("prem", prem)
    print(json.dumps(mk[0])[:3000])
    print(json.dumps(load("risk"))[:300], [k for k in load("risk")])
    r = load("risk"); print({k: v for k, v in r.items() if k != "initial_margin_multiplier"}, set(r["initial_margin_multiplier"].values()))
    for t in ("KXBTCPERP", "KXEURUSDPERP", "KXGOLDPERP"):
        print(t, json.dumps(hc.get(t, [])[-2:])[:900]); print(json.dumps(fund.get(t, [])[:3])); print(json.dumps(tr.get(t, [])[:3]))


def report():
    """Tables behind backtest/kperps.md: sizes and gaps, funding, knock-out odds, perp-vs-index gap, pairs, carry."""
    import bisect, collections, datetime as dt, math, statistics as st
    L = load
    mk=L("markets")["markets"]; fund=L("funding")
    by=collections.defaultdict(list)
    for m in mk: by[m["asset_class"]].append(m)
    print("class n  lev(min-max)  vol24h$M  OI$M  spread c/$100 (median)  topsize$ median")
    for c,ms in by.items():
        sp=[];top=[]
        for m in ms:
            b,a=float(m["bid"]),float(m["ask"])
            if float(m.get("bid_size_fp",0) or 0)>0 and float(m.get("ask_size_fp",0) or 0)>0 and a<1e6 and b>0:
                sp.append((a-b)/((a+b)/2)*1e4); top.append(min(float(m["bid_size_fp"])*b,float(m["ask_size_fp"])*a))
        lv=[m["leverage_estimate"] for m in ms]
        print(c,len(ms),"%.1f-%.1f"%(min(lv),max(lv)),"%.0f"%(sum(float(m.get("volume_24h_notional_value_dollars",0)) for m in ms)/1e6),"%.1f"%(sum(float(m.get("open_interest_notional_value_dollars",0)) for m in ms)/1e6),"%.1f"%st.median(sp) if sp else "-", "%.0f"%st.median(top) if top else "-", "status",collections.Counter(m["status"] for m in ms), "dead",set(m["funding_deadband"] for m in ms),"cap",set(m["funding_cap"] for m in ms))
    print()
    rows=[]
    for m in mk:
        t=m["ticker"]; f=fund.get(t,[])
        if not isinstance(f,list): f=[]
        b,a=float(m["bid"]),float(m["ask"]); sp=(a-b)/((a+b)/2)*1e4 if b>0 and a<1e6 else None
        if f:
            ts=sorted(dt.datetime.fromisoformat(x["funding_time"].replace("Z","+00:00")) for x in f)
            days=(ts[-1]-ts[0]).total_seconds()/86400+ (1 if len(ts)>1 else 1)
            gaps=collections.Counter(round((ts[i+1]-ts[i]).total_seconds()/3600) for i in range(len(ts)-1)).most_common(1)
            tot=sum(x["funding_rate"] for x in f); 
            z=sum(1 for x in f if x["funding_rate"]==0); neg=sum(1 for x in f if x["funding_rate"]<0)
            rows.append((m["asset_class"],t,m["leverage_estimate"],float(m.get("volume_24h_notional_value_dollars",0))/1e6,float(m.get("open_interest_notional_value_dollars",0))/1e6,sp,len(f),ts[0].date(),gaps[0][0] if gaps else None,tot*1e4,tot*1e4/days,z/len(f),neg/len(f),max(x["funding_rate"] for x in f)*1e4,min(x["funding_rate"] for x in f)*1e4))
        else: rows.append((m["asset_class"],t,m["leverage_estimate"],float(m.get("volume_24h_notional_value_dollars",0))/1e6,float(m.get("open_interest_notional_value_dollars",0))/1e6,sp,0,None,None,0,0,0,0,0,0))
    rows.sort(key=lambda r:(r[0],-r[3]))
    print("class ticker lev vol24M OIM spread_c n first gap_h total_c/100 perday_c zero neg max min")
    for r in rows:
        if r[3]>3 or r[0] in("FX","Currencies","Metals","Energy","Commodities","Indices"):
            print(r[0][:6],r[1][2:-4],"%.1f"%r[2],"%.0f"%r[3],"%.1f"%r[4],"%.1f"%r[5] if r[5] else "-",r[6],r[7],r[8],"%.1f"%r[9],"%.2f"%r[10],"%.2f"%r[11],"%.2f"%r[12],"%.1f"%r[13],"%.1f"%r[14])

    mk={m["ticker"]:m for m in mk}; hc=L("hourly"); prem=L("prem"); tr=L("trades")
    print("== funding by month, cents per $100 per day (shorts get +)")
    for t in ["KXBTCPERP","KXETHPERP","KXXRPPERP","KXGOLDPERP","KXSILVERPERP","KXUS500PERP","KXUSTECH100PERP"]:
        bym=collections.defaultdict(float); days=collections.defaultdict(set)
        for x in fund[t]:
            k=x["funding_time"][:7]; bym[k]+=x["funding_rate"]*1e4; days[k].add(x["funding_time"][:10])
        print(t[2:-4]," ".join("%s %.2f"%(k[5:],bym[k]/len(days[k])) for k in sorted(bym)))
    print("== liquidation: at top leverage, share of random hourly entries knocked out within 24h / 7d (long | short)")
    for t in ["KXBTCPERP","KXETHPERP","KXSOLPERP","KXGOLDPERP","KXSILVERPERP","KXEURUSDPERP","KXUSDJPYPERP","KXNVDAPERP","KXTSLAPERP","KXUS500PERP","KXUSTECH100PERP","KXWTIFUTURE"]:
        c=hc.get(t) or []
        c=[x for x in c if x["price"].get("close")]
        if len(c)<50: print(t,"few",len(c)); continue
        m=mk[t]; Ll=m["long_leverage_estimates"]["1000"]; Ls=m["short_leverage_estimates"]["1000"]
        out=[]
        for lev,side in ((Ll,1),(Ls,-1)):
            im=1/lev; mm=im/1.3; move=im-mm   # equity falls to maintenance
            for H in (24,168):
                k=n=0
                for i in range(len(c)-1):
                    p=float(c[i]["price"]["close"]); t0=c[i]["end_period_ts"]; hit=False; ok=False
                    for j in range(i+1,len(c)):
                        if c[j]["end_period_ts"]-t0>H*3600: ok=True;break
                        lo=float(c[j]["price"]["low"] or c[j]["price"]["close"]); hi=float(c[j]["price"]["high"] or c[j]["price"]["close"])
                        if (side==1 and lo<=p*(1-move)) or (side==-1 and hi>=p*(1+move)): hit=True;break
                    if hit or ok: n+=1; k+=hit
                out.append("%d/100 (n%d)"%(round(100*k/max(n,1)),n))
        print(t[2:-4],"lev %.1f/%.1f"%(Ll,Ls),"move to liq long %.2f%% short %.2f%%"%(100*(1/Ll)*(1-1/1.3),100*(1/Ls)*(1-1/1.3)),"| long 24h %s 7d %s | short 24h %s 7d %s"%tuple(out), "since",dt.datetime.utcfromtimestamp(c[0]["end_period_ts"]).date())
    print("== premium (perp vs index), last 12h by the second, in cents per $100")
    for t,p in prem.items():
        v=sorted(float(x["premium_index"])*1e4 for x in p if float(x["premium_index"])!=0)
        if not v: print(t,"none",len(p)); continue
        q=lambda f:v[int(f*(len(v)-1))]
        print(t[2:-4],len(v),"p1 %.1f p10 %.1f med %.1f p90 %.1f p99 %.1f"%(q(.01),q(.1),q(.5),q(.9),q(.99)),"share |x|>12c: %.3f >24c: %.3f"%(sum(abs(x)>12 for x in v)/len(v),sum(abs(x)>24 for x in v)/len(v)))
    print("== trades: size of a typical trade in $, trades per minute")
    for t,rows in tr.items():
        if not rows: continue
        cs=1
        sz=sorted(float(r["count"])*float(r["price"]) for r in rows)
        t0=dt.datetime.fromisoformat(rows[-1]["created_time"].replace("Z","+00:00")[:19]+"+00:00"); t1=dt.datetime.fromisoformat(rows[0]["created_time"][:19]+"+00:00")
        mins=max((t1-t0).total_seconds()/60,0.01)
        print(t[2:-4],len(rows),"median $%.0f p90 $%.0f, %.1f trades/min over %.0f min"%(sz[len(sz)//2],sz[int(.9*len(sz))],len(rows)/mins,mins))

    def series(t):
        c=[(x["end_period_ts"],float(x["price"]["close"])) for x in hc.get(t,[]) if x["price"].get("close")]
        return [a for a,b in c],[b for a,b in c]
    def px(ts,ps,t):
        i=bisect.bisect_right(ts,t)-1
        return ps[i] if i>=0 and t-ts[i]<4*3600 else None
    ep=lambda s:int(dt.datetime.fromisoformat(s.replace("Z","+00:00")).timestamp())
    # 1. after a funding print, perp return to the next print, by sign (direction idea), cents per $100, before 24c fees
    print("== next-interval perp move after funding sign (c per $100, long), by class")
    res=collections.defaultdict(list)
    for t,f in fund.items():
        if not isinstance(f,list) or len(f)<10: continue
        ts,ps=series(t); f=sorted(f,key=lambda x:x["funding_time"])
        for a,b in zip(f,f[1:]):
            p0,p1=px(ts,ps,ep(a["funding_time"])),px(ts,ps,ep(b["funding_time"]))
            if not p0 or not p1: continue
            r=(p1/p0-1)*1e4; s="pos" if a["funding_rate"]>0 else "neg" if a["funding_rate"]<0 else "zero"
            res[(mk[t]["asset_class"],s)].append(r - b["funding_rate"]*1e4)  # long pays next funding
    for k in sorted(res):
        v=res[k]; print(k,len(v),"mean %.1f  se %.1f"%(st.mean(v),st.pstdev(v)/math.sqrt(len(v))))
    # 2. pairs inside Kalshi: short A long B, daily funding difference and price drift
    print("== pairs: short A / long B per $100 each side")
    for A,B in [("KXUSTECH100PERP","KXQQQPERP"),("KXUS500PERP","KXSPYPERP"),("KXBRENTFUTURE","KXWTIFUTURE"),("KXGOLDPERP","KXSILVERPERP")]:
        if A not in fund or B not in fund: print(A,B,"missing"); continue
        fa={x["funding_time"][:10]:x["funding_rate"] for x in fund[A]}; fb={x["funding_time"][:10]:x["funding_rate"] for x in fund[B]}
        days=sorted(set(fa)&set(fb))
        d=[(fa[k]-fb[k])*1e4 for k in days]
        ta,pa=series(A); tb,pb=series(B)
        rr=[]
        for k0,k1 in zip(days,days[1:]):
            e0=ep(k0+"T21:00:00Z"); e1=ep(k1+"T21:00:00Z")
            a0,a1,b0,b1=px(ta,pa,e0),px(ta,pa,e1),px(tb,pb,e0),px(tb,pb,e1)
            if all((a0,a1,b0,b1)): rr.append((-(a1/a0-1)+(b1/b0-1))*1e4)
        print(A[2:-4],B[2:-4],"days",len(days),"funding collected total %.1fc, per day %.2fc, days negative %d | daily price wobble sd %.0fc, total price drift %.0fc"%(sum(d),st.mean(d) if d else 0,sum(x<0 for x in d),st.pstdev(rr) if rr else 0,sum(rr)))
    # 3. plain carry: short $150 perp, hedged elsewhere (assume perfect hedge): funding - fees
    print("== short $150 perp, perfectly hedged elsewhere: dollars")
    for t in ["KXBTCPERP","KXXRPPERP","KXGOLDPERP","KXSILVERPERP","KXUS500PERP"]:
        f=fund[t]; days=len(set(x["funding_time"][:10] for x in f)); tot=sum(x["funding_rate"] for x in f)*150
        daily=collections.defaultdict(float)
        for x in f: daily[x["funding_time"][:10]]+=x["funding_rate"]*150
        ts,ps=series(t); rets=[abs(ps[i+24]/ps[i]-1)*150 for i in range(0,len(ps)-24,24)]
        print(t[2:-4],"days",days,"funding $%.2f (%.1fc a day), Kalshi fees in+out $%.2f, typical daily swing of an unhedged $150: $%.2f, worst day $%.2f"%(tot,100*tot/days,150*0.0012*2,st.median(rets),max(rets)))

    # the shared exam: one line each in backtest/ledger.md
    sys.path.insert(0, ".")
    import exam
    f = fund["KXBTCPERP"]; daily = collections.defaultdict(float)
    for x in f:
        daily[x["funding_time"][:10]] += x["funding_rate"] * 150
    ds = sorted(daily); fee = (150 * 0.0012 * 2 + 150 * 0.004 * 2) / len(ds)   # Kalshi in+out, Kraken coin in+out
    bets = [{"cost": 300, "pay": 300 + daily[d] - fee, "t": ep(d + "T12:00:00Z"), "ev": d} for d in ds]
    exam.score(bets, "Kalshi BTC perp funding: short $150 perp + $150 coin elsewhere, per day, Jun-Dec 2026", tries=12,
               src="outside/kperps.py report, backtest/kperps.md", note="hedge assumed perfect; before Swedish tax")


FX = ["KXEURUSDPERP", "KXUSDJPYPERP", "KXUSDCADPERP", "KXGBPUSDPERP", "KXAUDUSDPERP"]


def fx():
    """10 Dec: the currency perps only, one week in. Fetch everything public for the 5 pairs and print the report.
    Funding (does it carry the interest gap like real FX?), price gap vs Kalshi's own reference price by the second,
    gap and fee vs a normal move, knock-out odds, Sunday reopen, simple fade / follow rules at real fees."""
    import bisect, collections, datetime as dt, math, statistics as st
    now = int(time.time())
    mk = {m["ticker"]: m for m in get(BASE + "/markets")["markets"]}
    fxm = {t: mk[t] for t in mk if t in FX or (mk[t].get("asset_class") or "").lower() in ("fx", "currencies", "currency", "forex")}
    print("currency tickers", list(fxm))
    print(json.dumps(fxm.get("KXEURUSDPERP", {}))[:2500])
    risk = get(BASE + "/risk_parameters"); print("risk keys", list(risk)[:10] if isinstance(risk, dict) else risk)
    for k, v in (risk.items() if isinstance(risk, dict) else []):
        if isinstance(v, dict):
            print(k, {t: v.get(t) for t in fxm})
    for u in ["https://docs.kalshi.com/perps_openapi.yaml"]:
        t = get(u, raw=True)
        if isinstance(t, str):
            for i, ln in enumerate(t.splitlines()):
                if re.search(r"interest|funding rate is|premium|impact|clamp|deadband", ln, re.I):
                    print("doc:", ln.strip()[:300])
    data = {"ts": now, "markets": fxm}
    for t in fxm:
        f = get(f"{BASE}/funding_rates/historical?ticker={t}")
        data.setdefault("fund", {})[t] = f.get("funding_rates", f) if isinstance(f, dict) else f
        data.setdefault("est", {})[t] = get(f"{BASE}/funding_rates/estimate?ticker={t}")
        t0 = now - 14 * 86400
        data.setdefault("m1", {})[t] = candles(t, 1, t0, now, 6 * 3600)
        rows, cur = [], ""
        for _ in range(10):
            r = get(f"{BASE}/trades?ticker={t}&limit=1000" + (f"&cursor={cur}" if cur else ""))
            rows += r.get("trades", []); cur = r.get("cursor") or ""
            if not cur:
                break
            time.sleep(0.15)
        data.setdefault("trades", {})[t] = rows
        pts = []
        for h in range(24, 0, -1):
            r = get(f"{BASE}/funding_rates/premium_index?ticker={t}&start_ts={now - h * 3600}&end_ts={now - (h - 1) * 3600}")
            pts += r.get("points", []) if isinstance(r, dict) else []
            time.sleep(0.12)
        data.setdefault("prem", {})[t] = pts
        data.setdefault("book", {})[t] = get(f"{BASE}/markets/{t}/orderbook")
        print(t, "funding", len(data["fund"][t]) if isinstance(data["fund"][t], list) else data["fund"][t], "1m", len(data["m1"][t]),
              "trades", len(rows), "prem", len(pts), flush=True)
    save("fx", data)
    print("sample candle", json.dumps(data["m1"]["KXEURUSDPERP"][-1:])[:800])
    print("sample prem", json.dumps(data["prem"]["KXEURUSDPERP"][:2])[:400])
    print("sample fund", json.dumps(data["fund"]["KXEURUSDPERP"][:3])[:600])
    print("estimate", json.dumps(data["est"])[:1200])
    print("sample book", json.dumps(data["book"]["KXEURUSDPERP"])[:1200])
    fxreport(data)


def fxreport(data=None):
    import collections, datetime as dt, math, statistics as st
    data = data or load("fx")
    FEE_T, FEE_M = 12, 5   # cents per $100 of the whole bet, each way (Kalshi PDF fee list)
    for t, m in data["markets"].items():
        b, a = float(m["bid"]), float(m["ask"]); mid = (a + b) / 2
        L = m.get("leverage_estimate")
        if not mid or not L:
            print("\n=====", t, "no prices yet"); continue
        c = [x for x in data["m1"][t] if x["price"].get("close")]
        print("\n=====", t[2:-4], "lev %.1f" % L, "price %.5f" % mid, "gap %.2fc per $100" % ((a - b) / mid * 1e4),
              "vol24h $%.0f" % float(m.get("volume_24h_notional_value_dollars", 0)), "OI $%.0f" % float(m.get("open_interest_notional_value_dollars", 0)),
              "1m bars", len(c), "from", dt.datetime.utcfromtimestamp(c[0]["end_period_ts"]) if c else None)
        f = data["fund"][t] if isinstance(data["fund"][t], list) else []
        if f:
            fr = [x["funding_rate"] * 1e4 for x in sorted(f, key=lambda x: x["funding_time"])]
            print(" funding, cents per $100 per payment (longs pay +):", " ".join("%.2f" % x for x in fr[-20:]),
                  "| n %d mean %.3f, zero %d" % (len(fr), st.mean(fr), sum(1 for x in fr if x == 0)),
                  "| as a yearly rate %.2f points (5 payments a week, 52 weeks)" % (st.mean(fr) * 260 / 100))
        if len(c) < 200:
            continue
        ts = [x["end_period_ts"] for x in c]; px = [float(x["price"]["close"]) for x in c]
        def move(h):
            out = []
            for i in range(len(c)):
                j = bisect_left(ts, ts[i] + h * 60)
                if j < len(c) and ts[j] - ts[i] < h * 60 + 120:
                    out.append(abs(px[j] / px[i] - 1) * 1e4)
            return out
        for h in (5, 15, 60, 240, 1440):
            v = sorted(move(h))
            if v:
                print(" move in %4d min: median %.1fc, 9 in 10 under %.1fc per $100 (round trip taking costs 24c + gap)" % (h, v[len(v) // 2], v[int(.9 * len(v))]))
        # knock-out at top leverage: entry each minute, how long until the price moves far enough
        lev = L; move_liq = (1 / lev) * (1 - 1 / 1.3) * 1e4
        for side in (1, -1):
            hit = {24: [0, 0], 72: [0, 0]}
            for i in range(0, len(c), 30):
                p = px[i]
                for H in (24, 72):
                    end = ts[i] + H * 3600
                    if end > ts[-1]:
                        continue
                    k = i; got = False
                    while k < len(c) and ts[k] <= end:
                        lo = float(c[k]["price"].get("low") or px[k]); hi = float(c[k]["price"].get("high") or px[k])
                        if (side == 1 and (p - lo) / p * 1e4 >= move_liq) or (side == -1 and (hi - p) / p * 1e4 >= move_liq):
                            got = True; break
                        k += 1
                    hit[H][0] += got; hit[H][1] += 1
            print(" top leverage %.0fx is closed out by a %.0fc move per $100. %s: closed within 1 day %s, within 3 days %s" % (
                lev, move_liq, "buy" if side == 1 else "short", "%d/%d" % tuple(hit[24]), "%d/%d" % tuple(hit[72])))
        # simple rules at real fees: fade / follow a 15-min move of X, hold 60 min
        for X in (10, 20, 40):
            for kind in ("fade", "follow"):
                r = []
                i = 15
                while i < len(c):
                    j0 = bisect_left(ts, ts[i] - 15 * 60)
                    if ts[i] - ts[j0] > 17 * 60:
                        i += 1; continue
                    mv = (px[i] / px[j0] - 1) * 1e4
                    if abs(mv) >= X:
                        j = bisect_left(ts, ts[i] + 60 * 60)
                        if j < len(c) and ts[j] - ts[i] < 62 * 60:
                            d = (px[j] / px[i] - 1) * 1e4 * (1 if mv > 0 else -1) * (1 if kind == "follow" else -1)
                            r.append(d - 2 * FEE_T - (float(data["markets"][t]["ask"]) - float(data["markets"][t]["bid"])) / px[i] * 1e4)
                            i = j; continue
                    i += 1
                if r:
                    print(" %s a 15-min move of %dc+, hold 1 h, after fees+gap: %d bets, average %.1fc per $100 of bet, won %d" % (kind, X, len(r), st.mean(r), sum(x > 0 for x in r)))
        # weekend: Friday last price vs Sunday first
        wk = []
        for i in range(1, len(c)):
            if ts[i] - ts[i - 1] > 20 * 3600:
                wk.append((dt.datetime.utcfromtimestamp(ts[i - 1]).strftime("%a %d %H:%M"), dt.datetime.utcfromtimestamp(ts[i]).strftime("%a %d %H:%M"), (px[i] / px[i - 1] - 1) * 1e4))
        print(" closed stretches (last bar -> first bar, jump c per $100):", wk)
        p = [x for x in data["prem"].get(t, [])]
        v = sorted(float(x["premium_index"]) * 1e4 for x in p)
        if v:
            q = lambda f: v[int(f * (len(v) - 1))]
            print(" perp vs real price, last 24h (%d seconds): 1 in 100 below %.1fc, median %.1fc, 99 in 100 below %.1fc; beyond 24c: %d" % (
                len(v), q(.01), q(.5), q(.99), sum(abs(x) > 24 for x in v)))
        tr = data["trades"].get(t, [])
        if tr:
            sz = sorted(float(r["count"]) * float(r["price"]) for r in tr)
            print(" trades kept: %d, median $%.0f, 9 in 10 under $%.0f, newest %s oldest %s" % (len(tr), sz[len(sz) // 2], sz[int(.9 * len(sz))], tr[0]["created_time"][:16], tr[-1]["created_time"][:16]))


from bisect import bisect_left


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "scan"
    {"docs": docs, "scan": scan, "fetch": fetch, "report": report, "fx": fx, "fxreport": fxreport}[cmd](*sys.argv[2:])
