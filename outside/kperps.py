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


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "scan"
    {"docs": docs, "scan": scan, "fetch": fetch}[cmd](*sys.argv[2:])
