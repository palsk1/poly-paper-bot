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


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "scan"
    {"docs": docs, "scan": scan}[cmd]()
