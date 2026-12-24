#!/usr/bin/env python3
"""Morning check: which pairs, metals and coins should the real Kalshi bots skip today? (14 Dec, Jan: "You should check
each morning if any currency or metal should be turned off for the day based on news and market volatility ... Same
goes with crypto and an easy way for me to fast say yes or no to your recommendation.")

PAPER ONLY. Reads public data, never trades. Runs in GitHub Actions (probe nfx_skipcheck), because Kalshi, Binance and
the news calendar can't be read from Claude's workspace.

    python3 skipcheck.py              # the table + one line "SKIPCHECK_JSON {...}" for the morning task
    python3 skipcheck.py score FILE   # FILE = skip/history.jsonl from the private repo's skip-proposals branch:
                                      # what the skipped series did on paper on each suggested day

The rule (fixed 14 Dec, before any live use; changing it resets the scorecard):
  1. Jumpy yesterday: the last 24 trading hours moved at least 1.2 times as much as normal for that series
     (normal = median day of 1 Oct-27 Nov for fx / metals, the 14 days before for coins). History check, fx and metals,
     1 Oct-27 Nov, kc_maker_fxmetal_core replay: after a calm day 1 loss in 100-200 bids (+$301), after a 1.2x+ day
     1 in 72 (+$24 on 943 bids). Skipping those days takes away 12 of 45 losses and about all of their small profit:
     safer, about the same money. Coins: not history-tested.
  2. Big news for that currency today (high-impact item on the calendar for EUR, GBP, JPY, CAD, AUD or CNY->AUD):
     skip that pair. Not history-tested. US news (it moves every pair at once) is listed, never a skip by itself:
     the 3 Dec dig (backtest/fxloss.md) found skipping US data times costs more wins than it saves.
The morning task may drop or add one with a plain reason; Jan says yes or no on the phone.
"""
import datetime as dt
import json
import math
import sys
import urllib.request
from zoneinfo import ZoneInfo

import bot

NY = ZoneInfo("America/New_York")
UTC = dt.timezone.utc
FX = {"KXEURUSD15M": "EUR/USD", "KXGBPUSD15M": "GBP/USD", "KXUSDJPY15M": "USD/JPY", "KXUSDCAD15M": "USD/CAD",
      "KXAUDUSD15M": "AUD/USD", "KXGOLD15M": "gold", "KXSILVER15M": "silver"}
# median / 80th-percentile day of 1-minute moves (basis points) of Kalshi's own number, 1 Oct-27 Nov (k15x cache)
FX_NORMAL = {"KXEURUSD15M": 0.927, "KXGBPUSD15M": 0.87, "KXUSDJPY15M": 0.929, "KXUSDCAD15M": 0.723,
             "KXAUDUSD15M": 1.149, "KXGOLD15M": 3.461, "KXSILVER15M": 6.64}
COINS = {"KXBTC15M": "BTCUSDT", "KXETH15M": "ETHUSDT", "KXSOL15M": "SOLUSDT", "KXXRP15M": "XRPUSDT",
         "KXDOGE15M": "DOGEUSDT", "KXBNB15M": "BNBUSDT", "KXHYPE15M": "HYPEUSDT",
         "KXNEAR15M": "NEARUSDT", "KXZEC15M": "ZECUSDT"}   # NEAR / Zcash: in the real bot since 24 Dec
PLAIN = {**FX, "KXBTC15M": "Bitcoin", "KXETH15M": "ETH", "KXSOL15M": "SOL", "KXXRP15M": "XRP", "KXDOGE15M": "DOGE",
         "KXBNB15M": "BNB", "KXHYPE15M": "HYPE", "KXNEAR15M": "NEAR", "KXZEC15M": "Zcash"}
CCY = {"EUR": ["KXEURUSD15M"], "GBP": ["KXGBPUSD15M"], "JPY": ["KXUSDJPY15M"], "CAD": ["KXUSDCAD15M"],
       "AUD": ["KXAUDUSD15M"], "CNY": ["KXAUDUSD15M"]}
JUMPY = 1.2
CAL = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"


def ev_ticker(series, close):
    return f"{series}-{close.astimezone(NY).strftime('%y%b%d%H%M').upper()}"


def fx_jump(series, now):
    """sd of 1-minute moves (bp) over the newest 24 hours that have data (weekends skipped), from Kalshi's number."""
    mins, hours, h = {}, 0, now.replace(minute=0, second=0, microsecond=0)
    for _ in range(96):
        if hours >= 24:
            break
        try:
            res = bot.kalshi_get(f"/live_data/events/{ev_ticker(series, h)}")
            ts = (((res or {}).get("live_data") or {}).get("details") or {}).get("timeseries") or []
        except Exception:
            ts = []
        got = 0
        for p in ts:
            t, v = int(bot.fnum(p.get("t"), 0)) // 1000, bot.fnum(p.get("v"), None)
            if v and t % 60 == 0 and h.timestamp() - 3600 <= t < h.timestamp():
                mins[t] = v
                got += 1
        hours += got >= 30
        h -= dt.timedelta(hours=1)
    rets = [math.log(mins[t] / mins[t - 60]) for t in mins if t - 60 in mins]
    return (math.sqrt(sum(r * r for r in rets) / len(rets)) * 1e4, hours) if len(rets) > 200 else (None, hours)


def coin_jump(symbol, now):
    """sd of 1-minute moves (bp): last 24 h and the 14 days before, Binance spot."""
    end = int(now.timestamp() * 1000)
    closes = {}
    start = end - 15 * 86400 * 1000
    while start < end:
        try:
            rows = bot.http_json(f"{bot.BINANCE}/klines", {"symbol": symbol, "interval": "1m", "startTime": start,
                                                          "limit": 1000})
        except Exception:
            return None, None
        if not rows:
            break
        for r in rows:
            closes[int(r[0]) // 1000] = float(r[4])
        start = int(rows[-1][0]) + 60000
    ks = sorted(closes)
    cut = now.timestamp() - 86400

    def sd(keys):
        rets = [math.log(closes[k] / closes[k - 60]) for k in keys if k - 60 in closes and closes[k - 60]]
        return math.sqrt(sum(r * r for r in rets) / len(rets)) * 1e4 if len(rets) > 200 else None
    last = sd([k for k in ks if k >= cut])
    days = []
    for d in range(1, 15):
        days.append(sd([k for k in ks if cut - d * 86400 <= k < cut - (d - 1) * 86400]))
    days = sorted(x for x in days if x)
    return last, (days[len(days) // 2] if days else None)


def calendar(now):
    """Today's (UTC day) high-impact calendar items: [(time UTC, currency, title)]."""
    try:
        req = urllib.request.Request(CAL, headers={"User-Agent": "poly-paper-bot morning check"})
        with urllib.request.urlopen(req, timeout=20) as r:
            items = json.loads(r.read().decode())
    except Exception as e:
        print(f"calendar not readable: {e}")
        return None
    out = []
    for it in items:
        if str(it.get("impact")) != "High":
            continue
        try:
            t = dt.datetime.fromisoformat(str(it.get("date"))).astimezone(UTC)
        except ValueError:
            continue
        if t.date() == now.date() and t >= now - dt.timedelta(hours=1):
            out.append((t.strftime("%H:%M"), str(it.get("country")), str(it.get("title"))))
    return sorted(out)


def paper_recent(now):
    """Per series: [bids, lost, $] on the paper twins over the last 24 h (fx: kc_maker_fxmetal, coins: kc_maker_safe_usd,
    NEAR / Zcash: kc_maker_safe_usd_new)."""
    try:
        t = json.load(open("state/tracks.json"))
        t = t.get("tracks", t)
    except Exception:
        return {}
    out = {}
    cut = (now - dt.timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M")
    for card in ("kc_maker_fxmetal", "kc_maker_safe_usd", "kc_maker_safe_usd_new"):
        for c in t.get(card, {}).get("closed", []):
            if c.get("placed", "") >= cut:
                x = out.setdefault(c.get("series"), [0, 0, 0.0])
                x[0] += 1
                x[1] += c.get("pnl", 0) < 0
                x[2] += c.get("pnl", 0)
    return out


def check():
    now = dt.datetime.now(UTC)
    rows, suggest = [], {}
    cal = calendar(now)
    news = {}
    for tm, ccy, title in cal or []:
        for s in CCY.get(ccy, []):
            news.setdefault(s, []).append(f"{tm} UTC {ccy} {title}")
    paper = paper_recent(now)
    for s in FX:
        j, hours = fx_jump(s, now)
        ratio = j / FX_NORMAL[s] if j else None
        why = []
        if ratio and ratio >= JUMPY:
            why.append(f"yesterday {ratio:.1f}x as jumpy as normal")
        if s in news:
            why.append("big news today: " + "; ".join(news[s]))
        if why:
            suggest[s] = why
        rows.append((s, ratio, hours, paper.get(s)))
    for s, sym in COINS.items():
        last, normal = coin_jump(sym, now)
        ratio = last / normal if last and normal else None
        if ratio and ratio >= JUMPY:
            suggest[s] = [f"yesterday {ratio:.1f}x as jumpy as its last 2 weeks"]
        rows.append((s, ratio, 24 if last else 0, paper.get(s)))
    print(f"Morning check {now.strftime('%Y-%m-%d %H:%M')} UTC (rule: skip at {JUMPY}x normal jumpiness, or big news "
          f"for that currency today)\n")
    print("| Pair / coin | Last 24 h vs normal | Paper last 24 h (bids / lost / $) | Suggest skip? |")
    print("|---|---|---|---|")
    for s, ratio, hours, pp in rows:
        pp_s = f"{pp[0]} / {pp[1]} / {pp[2]:+.2f}" if pp else "-"
        r_s = f"{ratio:.2f}x" if ratio else f"no data ({hours} h)"
        print(f"| {PLAIN[s]} | {r_s} | {pp_s} | {'YES: ' + '; '.join(suggest[s]) if s in suggest else 'no'} |")
    print("\nHigh-impact news today (UTC):" if cal else "\nNews calendar: " + ("nothing high-impact today" if cal == []
                                                                              else "not readable"))
    for tm, ccy, title in cal or []:
        print(f"  {tm} {ccy} {title}" + ("  (US: moves every pair at once; listed, not a skip by itself)"
                                         if ccy == "USD" else ""))
    print("SKIPCHECK_JSON " + json.dumps({
        "at": now.isoformat(timespec="seconds"), "day": now.strftime("%Y-%m-%d"), "rule": f"jumpy {JUMPY}x or own news",
        "suggest": {s: w for s, w in suggest.items()},
        "jumpiness": {s: (round(r, 2) if r else None) for s, r, _, _ in rows},
        "news": cal}))


def score(path):
    """What the suggested series did on the paper twins on each suggested day (UTC), split by Jan's answer."""
    t = json.load(open("state/tracks.json"))
    t = t.get("tracks", t)
    pnl = {}
    for card in ("kc_maker_fxmetal", "kc_maker_safe_usd", "kc_maker_safe_usd_new"):
        for c in t.get(card, {}).get("closed", []):
            k = (c.get("series"), c.get("placed", "")[:10])
            x = pnl.setdefault(k, [0, 0, 0.0])
            x[0] += 1
            x[1] += c.get("pnl", 0) < 0
            x[2] += c.get("pnl", 0)
    tot = [0, 0, 0.0]
    print("| Day | Suggested | Paper bids / lost / $ on them that day (a minus = the skip saved money) |")
    print("|---|---|---|")
    for ln in open(path):
        try:
            p = json.loads(ln)
        except ValueError:
            continue
        cells = []
        for s in p.get("series", []):
            x = pnl.get((s, p.get("day")), [0, 0, 0.0])
            cells.append(f"{PLAIN.get(s, s)} {x[0]}/{x[1]}/{x[2]:+.2f}")
            tot = [tot[0] + x[0], tot[1] + x[1], tot[2] + x[2]]
        print(f"| {p.get('day')} | {', '.join(PLAIN.get(s, s) for s in p.get('series', [])) or 'nothing'} | "
              f"{'; '.join(cells) or '-'} |")
    print(f"\nAll suggested series-days together: {tot[0]} paper bids, {tot[1]} lost, {tot[2]:+.2f} at $10 bids "
          "(minus = skipping them saved that much).")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "score":
        score(sys.argv[2])
    else:
        check()
